#!/usr/bin/env python3
"""
Upload a Monkey Finance episode to YouTube with full SEO metadata.

1. Downloads video and 06-seo-metadata.txt from the episode Drive folder
2. Parses title, description, tags, and chapters from the SEO package
3. Renames video file to title slug (SEO best practice)
4. Uploads video + thumbnail to YouTube via resumable upload
5. Schedules publish for next Wednesday 4pm UK time, min 2 days from upload
6. Sets language to en-GB (YouTube auto-generates captions)

Usage:
    python3 upload_youtube.py <episode_folder_id>
"""

import json, os, re, sys, tempfile, shutil, requests, time
from datetime import datetime, timedelta, timezone, date

_PROGRESS_SEEN = {}

def _progress(label, done, total):
    """Print transfer progress sparingly.

    On a terminal this behaves as before: one line rewritten in place with \r.
    When stdout is CAPTURED (a log file, or an agent session reading the output)
    \r does nothing, so every update became its own line -- the solar upload
    emitted several hundred of them, which is noise in a log and real token cost
    in a Claude session. Captured output therefore gets one line per 25%.
    """
    if not total:
        return
    pct = int(done / total * 100)
    mb = f"{done // 1024 // 1024}MB/{total // 1024 // 1024}MB"
    if sys.stdout.isatty():
        if _PROGRESS_SEEN.get(label) == pct:
            return
        _PROGRESS_SEEN[label] = pct
        print(f"\r  {label}... {pct}% ({mb})", end="", flush=True)
    else:
        step = pct - pct % 25
        if _PROGRESS_SEEN.get(label) == step:
            return
        _PROGRESS_SEEN[label] = step
        print(f"  {label}... {step}% ({mb})", flush=True)




TOKEN_FILE        = "/home/user/ClaudeCode/token.json"
VIDEO_MIME        = "video/mp4"
YT_CATEGORY       = "27"   # Education
YT_LANGUAGE       = "en-GB"
PUBLISH_HOUR_UK   = 16     # 4:00pm UK time
MIN_DAYS_BUFFER   = 2      # minimum days between upload and publish
PUBLISH_WEEKDAYS  = (2, 5)  # Wednesday and Saturday (Mon=0 … Sun=6).
                           # Two long-forms a week since 26 Dec 2026; the
                           # soonest of the two is chosen, not always Wednesday.

# The ONLY channel this script may ever upload to. Checked against the live API
# before a single byte is sent — a stale or re-authorised token pointing at any
# other channel aborts the run. See verify_channel().
EXPECTED_CHANNEL  = "Monkey See Money"
# The 3-playlist category system (16 Dec 2026). Mirrors Wealth Logic's approach:
# a video sits in SEVERAL playlists, not one, because each membership is another
# surface it can be found on. Their 234 videos hold 919 playlist memberships.
#   * every main video ALWAYS joins The Real Math (UK) — the flagship/catch-all
#   * plus ONE topic list, chosen with --topic
# Shorts join the topic list only, never The Real Math — pass --short.
PLAYLIST_REAL_MATH   = "PLWBCBsmk0mFM"
PLAYLIST_INVESTING   = "PL1tiFvtxzWKNzL9L4EPrXt4M9ytEmv-KZ"  # renamed from "Investments"; id kept stable
PLAYLIST_PROPERTY    = "PLM1B23emIJg0"
TOPIC_PLAYLISTS = {
    "invest":   ("Investing, ISAs & Pensions (UK)", PLAYLIST_INVESTING),
    "property": ("Property, Cars & Tax (UK)",       PLAYLIST_PROPERTY),
}
# Back-compat alias — older notes and scripts refer to this name.
PLAYLIST_INVESTMENTS = PLAYLIST_INVESTING


def get_scheduled_publish_time(override_date=None):
    """
    Returns the next Wednesday at 4:00pm UK time, at least MIN_DAYS_BUFFER days
    from now. Accounts for BST (UTC+1, last Sun Mar – last Sun Oct) vs GMT (UTC+0).

    override_date: optional "YYYY-MM-DD" to publish on that date at 4:00pm UK
    instead of the computed Wednesday. Added 17 Dec 2026 because the automatic
    slot collided with an already-scheduled episode — two videos launching in the
    same minute split the launch window, and a description that cross-links the
    other episode needs that one live FIRST, not simultaneously. Always check
    EPISODES.md for an already-scheduled go-live before accepting the default.
    """
    if override_date:
        y, mo, d = (int(x) for x in override_date.split("-"))
        pd = date(y, mo, d)
        off = 0
        if not (pd.month == 10 and pd.day >= 26) and not (pd.month == 3 and pd.day < 29):
            off = 1 if 4 <= pd.month <= 10 else 0
        pub = datetime(pd.year, pd.month, pd.day, PUBLISH_HOUR_UK - off, 0, 0,
                       tzinfo=timezone.utc)
        if pub <= datetime.now(timezone.utc):
            raise SystemExit(f"ERROR: --publish={override_date} is not in the future.")
        return pub

    # Determine the UK UTC offset for the target date.
    # This used to hardcode 2026's clock-change dates ("month == 10 and day >= 26"),
    # which silently goes wrong in every other year: measured against the real
    # boundaries it gets 9 days wrong in each of 2027, 2028 and 2029 (e.g. 26-30
    # Oct 2027 are still BST but were treated as GMT). An episode published on one
    # of those days would go live an hour off. Compute the real boundaries instead:
    # BST runs from the last Sunday of March to the last Sunday of October.
    def _last_sunday(year, month):
        d = date(year, month, 31)
        while d.weekday() != 6:
            d -= timedelta(days=1)
        return d

    def uk_utc_offset(d):
        return 1 if _last_sunday(d.year, 3) <= d < _last_sunday(d.year, 10) else 0

    today = datetime.now(timezone.utc).date()
    earliest = today + timedelta(days=MIN_DAYS_BUFFER)

    # Find the SOONEST publishing slot on or after `earliest`. With two slots a
    # week this must not default to Wednesday: when Saturday comes first, an
    # episode uploaded on a Thursday would otherwise sit idle for five days.
    days_ahead = min((wd - earliest.weekday()) % 7 for wd in PUBLISH_WEEKDAYS)
    publish_date = earliest + timedelta(days=days_ahead)

    offset = uk_utc_offset(publish_date)
    publish_utc = datetime(
        publish_date.year, publish_date.month, publish_date.day,
        PUBLISH_HOUR_UK - offset, 0, 0, tzinfo=timezone.utc
    )
    return publish_utc

# ── Auth ──────────────────────────────────────────────────────────────────────
def load_tokens():
    with open(TOKEN_FILE) as f:
        return json.load(f)

def save_tokens(tokens):
    with open(TOKEN_FILE, "w") as f:
        json.dump(tokens, f, indent=2)

def get_drive_token():
    tokens = load_tokens()
    r = requests.get(
        "https://www.googleapis.com/oauth2/v1/tokeninfo",
        params={"access_token": tokens.get("access_token", "")}
    )
    if r.ok and r.json().get("expires_in", 0) > 60:
        return tokens["access_token"]
    r = requests.post("https://oauth2.googleapis.com/token", data={
        "client_id":     tokens["client_id"],
        "client_secret": tokens["client_secret"],
        "refresh_token": tokens["refresh_token"],
        "grant_type":    "refresh_token",
    })
    r.raise_for_status()
    tokens["access_token"] = r.json()["access_token"]
    save_tokens(tokens)
    return tokens["access_token"]

def get_youtube_token():
    tokens = load_tokens()
    if not tokens.get("youtube_refresh_token"):
        print("ERROR: YouTube not authenticated. Run: python3 setup_youtube_auth.py")
        sys.exit(1)
    r = requests.post("https://oauth2.googleapis.com/token", data={
        "client_id":     tokens["client_id"],
        "client_secret": tokens["client_secret"],
        "refresh_token": tokens["youtube_refresh_token"],
        "grant_type":    "refresh_token",
    })
    r.raise_for_status()
    tokens["youtube_access_token"] = r.json()["access_token"]
    save_tokens(tokens)
    return tokens["youtube_access_token"]

def verify_channel(yt_token):
    """Abort unless the authenticated channel is EXPECTED_CHANNEL.

    MANDATORY pre-upload gate. This was a standing manual rule from October 2026
    — the operator was expected to remember to run the check by hand before every
    upload. Automated here so it cannot be skipped: a token that has been
    re-authorised against a different Google account would otherwise publish this
    episode to the wrong channel, and an upload cannot be moved afterwards.

    Returns the channel title on success; exits non-zero on any mismatch, and on
    any failure to confirm the identity at all. Never assume success on an error:
    an unverified channel is a hard stop, not a warning.
    """
    try:
        r = requests.get(
            "https://www.googleapis.com/youtube/v3/channels",
            params={"part": "snippet", "mine": "true"},
            headers={"Authorization": f"Bearer {yt_token}"},
            timeout=30,
        )
    except Exception as e:
        print(f"ERROR: Could not reach the YouTube API to verify the channel: {e}")
        print("       Refusing to upload without confirming the destination channel.")
        sys.exit(1)

    if not r.ok:
        print(f"ERROR: Channel verification failed ({r.status_code}): {r.text[:200]}")
        print("       Refusing to upload without confirming the destination channel.")
        sys.exit(1)

    items = r.json().get("items", [])
    if not items:
        print("ERROR: The authenticated account has no YouTube channel.")
        print("       Re-authenticate with: python3 setup_youtube_auth.py")
        sys.exit(1)

    title = items[0]["snippet"]["title"]
    if title.strip() != EXPECTED_CHANNEL:
        print(f"ERROR: Wrong channel — authenticated as {title!r}, expected {EXPECTED_CHANNEL!r}.")
        print("       STOPPING. Re-authenticate with: python3 setup_youtube_auth.py")
        sys.exit(1)
    return title

def add_to_playlist(yt_token, video_id, playlist_id):
    """Add the uploaded video to a playlist, skipping it if it is already there.

    upload_youtube.py historically did not do this, so every episode since
    October 2026 needed a manual playlistItems.insert afterwards. Idempotent, so
    a re-run will not create a duplicate entry.
    """
    try:
        r = requests.get(
            "https://www.googleapis.com/youtube/v3/playlistItems",
            params={"part": "snippet", "playlistId": playlist_id,
                    "videoId": video_id, "maxResults": 1},
            headers={"Authorization": f"Bearer {yt_token}"}, timeout=30,
        )
        if r.ok and r.json().get("items"):
            print(f"  ✓ Already in playlist — nothing to do")
            return True
    except Exception:
        pass   # the insert below is the real check

    try:
        r = requests.post(
            "https://www.googleapis.com/youtube/v3/playlistItems",
            params={"part": "snippet"},
            headers={"Authorization": f"Bearer {yt_token}",
                     "Content-Type": "application/json"},
            json={"snippet": {"playlistId": playlist_id,
                              "resourceId": {"kind": "youtube#video", "videoId": video_id}}},
            timeout=30,
        )
    except Exception as e:
        print(f"  ⚠ Playlist insert failed: {e}")
        print(f"     ACTION NEEDED: add the video to the playlist manually in Studio")
        return False

    if r.ok:
        print(f"  ✓ Added to playlist {playlist_id}")
        return True
    print(f"  ⚠ Playlist insert failed ({r.status_code}): {r.text[:160]}")
    print(f"     ACTION NEEDED: add the video to the playlist manually in Studio")
    return False

# ── Drive helpers ─────────────────────────────────────────────────────────────
def drive_list_all(token, folder_id):
    files, page_token = [], None
    while True:
        params = {
            "q": f"'{folder_id}' in parents and trashed=false",
            "fields": "nextPageToken,files(id,name,mimeType)",
            "pageSize": 100,
        }
        if page_token:
            params["pageToken"] = page_token
        r = requests.get(
            "https://www.googleapis.com/drive/v3/files",
            headers={"Authorization": f"Bearer {token}"},
            params=params,
        )
        r.raise_for_status()
        data = r.json()
        files.extend(data.get("files", []))
        page_token = data.get("nextPageToken")
        if not page_token:
            break
    return files

def drive_get_name(token, file_id):
    r = requests.get(
        f"https://www.googleapis.com/drive/v3/files/{file_id}",
        headers={"Authorization": f"Bearer {token}"},
        params={"fields": "name"},
    )
    r.raise_for_status()
    return r.json()["name"]

def drive_download(token, file_id, local_path):
    r = requests.get(
        f"https://www.googleapis.com/drive/v3/files/{file_id}?alt=media",
        headers={"Authorization": f"Bearer {token}"}, stream=True,
    )
    r.raise_for_status()
    total = int(r.headers.get("Content-Length", 0))
    downloaded = 0
    with open(local_path, "wb") as f:
        for chunk in r.iter_content(65536):
            f.write(chunk)
            downloaded += len(chunk)
            _progress("Downloading", downloaded, total)
    print()

# ── SEO parser ────────────────────────────────────────────────────────────────
KNOWN_SECTIONS = {'TITLES', 'DESCRIPTION', 'TAGS', 'HASHTAGS', 'CHAPTERS', 'PINNED COMMENT', 'COMMUNITY POST', 'THUMBNAIL BRIEF', 'AI IMAGE PROMPT'}

def is_separator(line):
    stripped = line.strip()
    # Unicode box-drawing chars
    if len(stripped) >= 5 and all(c in '━═─' for c in stripped):
        return True
    # Plain hyphens/dashes
    if len(stripped) >= 3 and all(c in '-' for c in stripped):
        return True
    return False

def is_bare_section_header(line):
    """Detect bare uppercase section headers like TITLES, DESCRIPTION, TAGS etc."""
    stripped = line.strip()
    return stripped.upper() in KNOWN_SECTIONS and stripped == stripped.upper()

def parse_seo_metadata(text):
    """Parse 06-seo-metadata.txt — handles [SECTION], ━━━ separator, and bare header formats."""
    lines = text.split('\n')
    sections = {}
    current_section = None
    content_lines = []
    i = 0

    # Detect format: [SECTION] bracket style vs ━━━ separator style vs bare header style
    bracket_format = any(re.match(r'^\[([A-Z][A-Z\s]+)\]$', l.strip()) for l in lines)
    bare_format = not bracket_format and any(is_bare_section_header(l) for l in lines)

    if bracket_format:
        for line in lines:
            m = re.match(r'^\[([A-Z][A-Z0-9\s]+)\]$', line.strip())
            if m:
                if current_section and content_lines:
                    sections[current_section] = '\n'.join(content_lines).strip()
                current_section = m.group(1).strip().upper()
                content_lines = []
            elif current_section is not None:
                content_lines.append(line)
        if current_section and content_lines:
            sections[current_section] = '\n'.join(content_lines).strip()
    elif bare_format:
        for line in lines:
            if is_bare_section_header(line) and not is_separator(line):
                if current_section and content_lines:
                    sections[current_section] = '\n'.join(content_lines).strip()
                current_section = line.strip().upper()
                content_lines = []
            elif current_section is not None and not is_separator(line):
                content_lines.append(line)
        if current_section and content_lines:
            sections[current_section] = '\n'.join(content_lines).strip()
    else:
        while i < len(lines):
            line = lines[i]
            if is_separator(line):
                j = i + 1
                while j < len(lines) and lines[j].strip() == '':
                    j += 1
                if j < len(lines) and not is_separator(lines[j]):
                    name_line = lines[j].strip().upper()
                    k = j + 1
                    if k < len(lines) and is_separator(lines[k]):
                        if current_section and content_lines:
                            sections[current_section] = '\n'.join(content_lines).strip()
                        current_section = name_line
                        content_lines = []
                        i = k + 1
                        continue
            if current_section is not None:
                content_lines.append(line)
            i += 1
        if current_section and content_lines:
            sections[current_section] = '\n'.join(content_lines).strip()

    result = {"title": "", "description": "", "tags": []}

    titles_block = sections.get('TITLES', '')
    m = re.search(r'PRIMARY[^\n]*\n([^\n\[]+)', titles_block, re.IGNORECASE)
    if m:
        result["title"] = re.sub(r'\s*\[\d+ characters?\]', '', m.group(1)).strip()
    if not result["title"]:
        # Handle separate TITLE (PRIMARY) section format
        for key in sections:
            if 'TITLE' in key and 'PRIMARY' in key:
                result["title"] = sections[key].strip().split('\n')[0].strip()
                break

    desc_block = sections.get('DESCRIPTION', '')
    # Split only on an explicit --- divider. (Do NOT split on '\n#Word' — that was
    # silently truncating descriptions and stripping hashtags.)
    result["description"] = re.split(r'\n---\n', desc_block)[0].strip()

    for key in sections:
        if 'TAG' in key and 'HASHTAG' not in key:
            tags = [t.strip().lstrip('#') for t in re.split(r'[\n,]+', sections[key]) if t.strip()]
            result["tags"] = [t for t in tags if len(t) > 1]
            break

    for key in sections:
        if 'CHAPTER' in key:
            if result["description"]:
                result["description"] += "\n\n" + sections[key]
            break

    # Append up to 3 hashtags from the HASHTAGS section. The first 3 render as
    # clickable links above the title. Cap at 3 (YouTube ignores all if >15).
    for key in sections:
        if 'HASHTAG' in key:
            hs = []
            for h in re.split(r'[\n,\s]+', sections[key]):
                h = h.strip()
                if not h:
                    continue
                h = '#' + h.lstrip('#')
                if len(h) > 1:
                    hs.append(h)
            hs = hs[:3]
            if hs and result["description"]:
                result["description"] += "\n\n" + " ".join(hs)
            break

    return result

# ── YouTube upload ─────────────────────────────────────────────────────────────
def youtube_resumable_upload(yt_token, video_path, metadata, publish_at=None):
    """Upload video using YouTube resumable upload protocol.

    publish_at is passed in by the caller so the time PRINTED to the operator and
    the time actually SENT to YouTube are the same object. It used to be recomputed
    here, which silently diverged from the printed value whenever --publish was used
    or the run crossed midnight UTC.
    """
    file_size = os.path.getsize(video_path)

    # Step 1: Initiate resumable upload session
    if publish_at is None:
        publish_at = get_scheduled_publish_time()
    body = {
        "snippet": {
            "title":                 metadata["title"],
            "description":           metadata["description"],
            "tags":                  metadata["tags"],
            "categoryId":            YT_CATEGORY,
            "defaultLanguage":       YT_LANGUAGE,
            "defaultAudioLanguage":  YT_LANGUAGE,
        },
        "status": {
            "privacyStatus":           "private",
            "publishAt":               publish_at.strftime("%Y-%m-%dT%H:%M:%S.000Z"),
            "selfDeclaredMadeForKids": False,
            "embeddable":              True,
            "publicStatsViewable":     True,
        },
    }

    def create_session():
        nonlocal yt_token
        last = None
        for a in range(5):
            r = requests.post(
                "https://www.googleapis.com/upload/youtube/v3/videos"
                "?uploadType=resumable&part=snippet,status",
                headers={
                    "Authorization":       f"Bearer {yt_token}",
                    "Content-Type":        "application/json",
                    "X-Upload-Content-Type": VIDEO_MIME,
                    "X-Upload-Content-Length": str(file_size),
                },
                json=body,
            )
            if r.status_code in (200, 201):
                return r.headers["Location"]
            last = r
            if r.status_code in (401, 403):
                print(f"\n  Session create {r.status_code} (transient auth) — refreshing YouTube token, try {a+1}/5...")
                yt_token = get_youtube_token()
            else:
                print(f"\n  Session create {r.status_code} — retry {a+1}/5...")
            time.sleep(2 ** a)
        last.raise_for_status()
        return last.headers["Location"]

    chunk_size = 8 * 1024 * 1024  # 8MB chunks

    # Outer loop: a 404/410 means the resumable session was invalidated — we must
    # create a brand-new session and restart the upload from byte 0 (you cannot
    # resume a dead session). Retry the whole upload a few times.
    for session_attempt in range(4):
        upload_url = create_session()
        print(f"  ✓ Upload session created" + (f" (attempt {session_attempt+1})" if session_attempt else ""))
        uploaded = 0
        session_dead = False

        with open(video_path, "rb") as f:
            while uploaded < file_size:
                chunk = f.read(chunk_size)
                end = uploaded + len(chunk) - 1
                headers = {
                    "Authorization":  f"Bearer {yt_token}",
                    "Content-Type":   VIDEO_MIME,
                    "Content-Range":  f"bytes {uploaded}-{end}/{file_size}",
                    "Content-Length": str(len(chunk)),
                }
                r = None
                for attempt in range(4):
                    r = requests.put(upload_url, headers=headers, data=chunk, timeout=180)
                    if r.status_code in (200, 201, 308):
                        break
                    if r.status_code in (404, 410):
                        break  # session gone — stop retrying this chunk
                    if r.status_code in (401, 403):
                        yt_token = get_youtube_token()
                        headers["Authorization"] = f"Bearer {yt_token}"
                        print(f"\n  Chunk auth {r.status_code} — refreshed token, retrying...")
                        time.sleep(2 ** attempt)
                        continue
                    wait = 2 ** attempt
                    print(f"\n  Upload error {r.status_code}, retry in {wait}s...")
                    time.sleep(wait)

                if r.status_code in (404, 410):
                    print(f"\n  Session expired ({r.status_code}) — recreating session and restarting...")
                    session_dead = True
                    break
                if r.status_code not in (200, 201, 308):
                    print(f"\n  Chunk failed ({r.status_code}) after retries — recreating session and restarting...")
                    session_dead = True
                    break

                uploaded += len(chunk)
                _progress("Uploading", uploaded, file_size)

                if r.status_code in (200, 201):
                    print()
                    try:
                        return r.json()
                    except Exception:
                        print("  ⚠ Upload completed but response body was not JSON — treating as success without id")
                        return {}

        if not session_dead:
            # Loop ended without a 200/201 but no error flagged — shouldn't happen; retry
            print("\n  Upload ended without final response — recreating session and restarting...")
        time.sleep(3)

    raise RuntimeError("YouTube upload failed: the resumable session kept expiring after 4 full attempts")

# ── Main ──────────────────────────────────────────────────────────────────────
def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    flags = {a for a in sys.argv[1:] if a.startswith("--")}
    if len(args) < 1:
        print("Usage: python3 upload_youtube.py <episode_folder_id> [--topic=invest|property]")
        print("                                 [--short] [--no-playlist]")
        print("  --topic=invest    also add to Investing, ISAs & Pensions (UK)")
        print("  --topic=property  also add to Property, Cars & Tax (UK)")
        print("  --short           a Short: topic list only, never The Real Math")
        print("  --no-playlist     skip every playlist insert")
        print("  --publish=YYYY-MM-DD  go live on that date at 4pm UK instead of the")
        print("                        next free Wednesday. CHECK EPISODES.md FIRST —")
        print("                        never schedule two episodes in the same slot.")
        sys.exit(1)

    folder_id = args[0]
    is_short  = "--short" in flags
    add_playlist = "--no-playlist" not in flags

    topic = next((f.split("=", 1)[1] for f in flags if f.startswith("--topic=")), None)
    if topic and topic not in TOPIC_PLAYLISTS:
        print(f"ERROR: unknown --topic={topic!r}. Choose one of: {', '.join(TOPIC_PLAYLISTS)}")
        sys.exit(1)

    # Build the target list: The Real Math for every main video, plus the topic list.
    targets = []
    if add_playlist:
        if not is_short:
            targets.append(("The Real Math (UK)", PLAYLIST_REAL_MATH))
        if topic:
            targets.append(TOPIC_PLAYLISTS[topic])
    if add_playlist and not topic:
        print("  ⚠ No --topic given — this video will go in The Real Math only.")
        print("    Pass --topic=invest or --topic=property for the second membership.")

    publish_override = next((f.split("=", 1)[1] for f in flags if f.startswith("--publish=")), None)
    publish_at = get_scheduled_publish_time(publish_override)
    # UK display time (match the scheduler's clock-change-aware offset)
    def _disp_off(d):
        if d.month == 10 and d.day >= 26: return 0
        if d.month == 3 and d.day < 29: return 0
        return 1 if 4 <= d.month <= 10 else 0
    uk_offset  = _disp_off(publish_at)
    uk_time    = publish_at + timedelta(hours=uk_offset)
    uk_label   = "BST" if uk_offset else "GMT"

    print("Authenticating...")
    drive_token = get_drive_token()
    yt_token    = get_youtube_token()

    # MANDATORY pre-upload gate — must pass before anything is uploaded.
    channel = verify_channel(yt_token)
    print(f"  ✓ Channel:   {channel}")

    folder_name = drive_get_name(drive_token, folder_id)
    print(f"  ✓ Episode:   {folder_name}")
    print(f"  ✓ Scheduled: {uk_time.strftime('%A %d %B %Y at %I:%M%p')} {uk_label}")

    print("Listing episode files...")
    items = drive_list_all(drive_token, folder_id)

    seo_file    = next((f for f in items if f["name"] == "06-seo-metadata.txt"), None)
    video_folder = next((f for f in items if f["name"].lower() == "video" and "folder" in f["mimeType"]), None)

    # Look for video in episode root first, then in Video subfolder
    # Exclude sample renders and short previews; among remainder pick the largest (final render)
    mp4s = [f for f in items if f["mimeType"] == "video/mp4"]
    main_mp4s = [f for f in mp4s if not re.match(r'^(sample|short_preview)', f["name"].lower())]
    if main_mp4s:
        video_file = max(main_mp4s, key=lambda f: int(f.get("fileSize", 0)))
    else:
        video_file = max(mp4s, key=lambda f: int(f.get("fileSize", 0))) if mp4s else None
    if not video_file and video_folder:
        sub_items  = drive_list_all(drive_token, video_folder["id"])
        video_file = next((f for f in sub_items if f["mimeType"] == "video/mp4"), None)

    if not video_file:
        print("ERROR: No .mp4 video file found in episode folder or Video subfolder")
        sys.exit(1)
    if not seo_file:
        print("ERROR: 06-seo-metadata.txt not found in episode folder")
        sys.exit(1)

    print(f"  ✓ Video: {video_file['name']}")
    print(f"  ✓ SEO:   {seo_file['name']}")

    tmpdir = tempfile.mkdtemp(prefix="mf_yt_")
    try:
        print("\nDownloading SEO metadata...")
        seo_path   = os.path.join(tmpdir, "seo.txt")
        video_path = os.path.join(tmpdir, "video.mp4")

        r = requests.get(
            f"https://www.googleapis.com/drive/v3/files/{seo_file['id']}?alt=media",
            headers={"Authorization": f"Bearer {drive_token}"}
        )
        r.raise_for_status()
        seo_text = r.content.decode('utf-8')
        print("  ✓ SEO metadata downloaded")

        metadata = parse_seo_metadata(seo_text)
        metadata["privacy"] = "private"

        if not metadata["title"]:
            print("ERROR: Could not parse title from 06-seo-metadata.txt")
            sys.exit(1)

        print(f"\n  Title:  {metadata['title']}")
        print(f"  Tags:   {len(metadata['tags'])} tags")
        print(f"  Desc:   {len(metadata['description'])} chars")

        # Rename video file to title slug (SEO best practice)
        title_slug = re.sub(r'[^\w\s-]', '', metadata["title"].lower())
        title_slug = re.sub(r'[\s_]+', '-', title_slug).strip('-')
        slugged_path = os.path.join(tmpdir, f"{title_slug}.mp4")
        print(f"  ✓ Filename:  {title_slug}.mp4")

        print(f"\nDownloading video ({video_file['name']})...")
        drive_download(drive_token, video_file["id"], slugged_path)
        video_path = slugged_path
        size_mb = os.path.getsize(video_path) / 1024 / 1024
        print(f"  ✓ {size_mb:.1f}MB downloaded")

        print("\nUploading to YouTube...")
        result = youtube_resumable_upload(yt_token, video_path, metadata, publish_at)

        video_id  = result.get("id", "unknown")
        yt_url    = f"https://www.youtube.com/watch?v={video_id}"
        yt_studio = f"https://studio.youtube.com/video/{video_id}/edit"

        # Add to every playlist that fits (see the TOPIC_PLAYLISTS note at the top).
        playlist_results = []
        if targets:
            print("\nAdding to playlists...")
            for pname, pid_ in targets:
                print(f"  {pname}:")
                playlist_results.append((pname, add_to_playlist(yt_token, video_id, pid_)))
        else:
            print("\n  → Playlists skipped (--no-playlist)")

        # Upload thumbnail if present in episode folder.
        # An episode folder normally holds SEVERAL thumbnails (the live one plus
        # Test & Compare variants: thumbnail-variant-b, -c, ...). A bare "contains
        # thumbnail" match picks whichever Drive happens to list first, so the wrong
        # variant could go live. The live thumbnail is the file named exactly
        # "thumbnail" (optionally with an extension) -- prefer that, and only fall
        # back to a contains-match when no exact-named file exists.
        images = [f for f in items if f["mimeType"].startswith("image/")]
        def _stem(n): return os.path.splitext(n.lower())[0].strip()
        thumb_file = (next((f for f in images if _stem(f["name"]) == "thumbnail"), None)
                      or next((f for f in images if "thumbnail" in f["name"].lower()), None))
        if thumb_file:
            print("\nUploading thumbnail...")
            thumb_ext  = ".png" if "png" in thumb_file.get("mimeType", "") else ".jpg"
            thumb_path = os.path.join(tmpdir, f"thumbnail{thumb_ext}")
            drive_download(drive_token, thumb_file["id"], thumb_path)
            # Compress to JPEG under 2MB (YouTube limit)
            try:
                from PIL import Image
                import io as _io
                img = Image.open(thumb_path).convert("RGB")
                img = img.resize((1280, 720), Image.LANCZOS)
                buf = _io.BytesIO()
                img.save(buf, format="JPEG", quality=85, optimize=True)
                thumb_data = buf.getvalue()
                thumb_mime = "image/jpeg"
                print(f"  ✓ Compressed to {len(thumb_data)/1024:.0f}KB")
            except Exception:
                thumb_data = open(thumb_path, "rb").read()
                thumb_mime = thumb_file.get("mimeType", "image/jpeg")
            r = requests.post(
                f"https://www.googleapis.com/upload/youtube/v3/thumbnails/set?videoId={video_id}&uploadType=media",
                headers={"Authorization": f"Bearer {yt_token}", "Content-Type": thumb_mime},
                data=thumb_data,
            )
            if r.ok:
                print(f"  ✓ Thumbnail uploaded")
            else:
                print(f"  ⚠ Thumbnail upload failed: {r.status_code} {r.text[:100]}")
        else:
            print("\n  ⚠ No thumbnail found in episode folder — upload manually in Studio")

        # Post pinned comment (requires youtube.force-ssl scope)
        pinned_comment = None
        for key in ["PINNED COMMENT", "PINNED_COMMENT"]:
            import re as _re
            m = _re.search(r'PINNED COMMENT\n━+\n\n(.+)', seo_text, _re.DOTALL)
            if m:
                pinned_comment = m.group(1).split('\n\n')[0].strip()
                break
        if pinned_comment:
            print("\nPosting pinned comment...")
            r = requests.post(
                "https://www.googleapis.com/youtube/v3/commentThreads?part=snippet",
                headers={"Authorization": f"Bearer {yt_token}", "Content-Type": "application/json"},
                json={"snippet": {"videoId": video_id, "topLevelComment": {"snippet": {"textOriginal": pinned_comment}}}},
            )
            if r.ok:
                print(f"  ✓ Comment posted — pin it in Studio (3 dots → Pin)")
                print(f"  ✓ Text: {pinned_comment[:80]}...")
            else:
                print(f"  ⚠ Comment post failed ({r.status_code}) — post manually in Studio")
                print(f"     Text: {pinned_comment}")

        print(f"\n{'='*60}")
        print(f"  ✓ Upload complete!")
        print(f"  ✓ Channel:     {channel}")
        print(f"  ✓ Video ID:    {video_id}")
        print(f"  ✓ Watch URL:   {yt_url}")
        print(f"  ✓ Studio URL:  {yt_studio}")
        print(f"  ✓ Scheduled:   {uk_time.strftime('%A %d %B %Y at %I:%M%p')} {uk_label}")
        if not playlist_results:
            print(f"  → Playlists:   skipped")
        for pname, ok in playlist_results:
            print(("  ✓ Playlist:    " if ok else "  ⚠ Playlist:    FAILED — add manually — ") + pname)
        print(f"\n  ACTION NEEDED: Go to Studio → Comments → pin the comment posted above")
        if is_short:
            print(f"  ACTION NEEDED: Studio → set the Related video on this Short (no API for it)")
        print(f"{'='*60}\n")

    finally:
        shutil.rmtree(tmpdir, ignore_errors=True)

if __name__ == "__main__":
    main()
