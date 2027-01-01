#!/usr/bin/env python3
"""
Monkey Finance Video Creator — Ken Burns Edition
Same as create_video.py but applies slow zoom/pan (Ken Burns) to each image.
Each scene gets a different effect, cycling through 6 styles.
"""

import csv, io, json, os, re, sys, subprocess, tempfile, shutil, requests
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

# ── Config ────────────────────────────────────────────────────────────────────
TOKEN_FILE      = "/home/user/ClaudeCode/token.json"
OUTPUT_VIDEO    = "/home/user/ClaudeCode/video_kb.mp4"
RESOLUTION_W    = 1920
RESOLUTION_H    = 1080
FPS             = 30
VIDEO_CRF            = 23
AUDIO_BITRATE        = "192k"
OUTPUT_FILENAME      = "video_kb.mp4"
LAST_SCENE_BONUS_SECONDS = 5   # extra hold time on the final scene after narration ends

# ── OAuth2 (shared) ───────────────────────────────────────────────────────────
def load_tokens():
    if not os.path.exists(TOKEN_FILE):
        print("ERROR: token.json not found. Run setup_auth.py first.")
        sys.exit(1)
    with open(TOKEN_FILE) as f:
        return json.load(f)

def save_tokens(tokens):
    with open(TOKEN_FILE, "w") as f:
        json.dump(tokens, f, indent=2)

def get_access_token():
    tokens = load_tokens()
    if "access_token" in tokens:
        r = requests.get(
            "https://www.googleapis.com/oauth2/v1/tokeninfo",
            params={"access_token": tokens["access_token"]}
        )
        # 900s, not 60s: a cached token with ~2 min left expired mid-download on 30 Dec 2026 (401 at scene 129)
        if r.ok and r.json().get("expires_in", 0) > 900:
            return tokens["access_token"]
    r = requests.post("https://oauth2.googleapis.com/token", data={
        "client_id":     tokens["client_id"],
        "client_secret": tokens["client_secret"],
        "refresh_token": tokens["refresh_token"],
        "grant_type":    "refresh_token",
    })
    if not r.ok:
        print(f"ERROR refreshing token: {r.text}")
        sys.exit(1)
    tokens["access_token"] = r.json()["access_token"]
    save_tokens(tokens)
    return tokens["access_token"]

# ── Google Drive helpers ──────────────────────────────────────────────────────
def drive_get_name(token, file_id):
    r = requests.get(
        f"https://www.googleapis.com/drive/v3/files/{file_id}",
        headers={"Authorization": f"Bearer {token}"},
        params={"fields": "name"}
    )
    r.raise_for_status()
    return r.json()["name"]

def drive_list_files(token, folder_id, mime_filter=None):
    files, page_token = [], None
    while True:
        params = {
            "q": f"'{folder_id}' in parents and trashed=false" + (f" and mimeType contains '{mime_filter}'" if mime_filter else ""),
            "fields": "nextPageToken,files(id,name,mimeType,modifiedTime)",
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

def drive_load_csv(token, file_id):
    """Download a CSV file and return rows as list of dicts."""
    r = requests.get(
        f"https://www.googleapis.com/drive/v3/files/{file_id}?alt=media",
        headers={"Authorization": f"Bearer {token}"},
    )
    r.raise_for_status()
    reader = csv.DictReader(io.StringIO(r.content.decode("utf-8")))
    return list(reader)

def drive_download_file(token, file_id, local_path):
    url = f"https://www.googleapis.com/drive/v3/files/{file_id}?alt=media"
    r = requests.get(url, headers={"Authorization": f"Bearer {token}"}, stream=True)
    if r.status_code == 401:  # token expired mid-run: refresh once and retry
        r = requests.get(url, headers={"Authorization": f"Bearer {get_access_token()}"}, stream=True)
    r.raise_for_status()
    with open(local_path, "wb") as f:
        for chunk in r.iter_content(chunk_size=8192):
            f.write(chunk)

def drive_delete_existing(token, filename, folder_id):
    """Delete any existing files with this name in the folder before uploading."""
    # Drive query strings are single-quoted, so a name containing an apostrophe has to be
    # escaped or the query is malformed and Drive answers 400. This bit the solar episode:
    # the folder is "... Who's Richer After 10 Years", so the whole render finished and then
    # the upload died at the very last step. Backslashes must be escaped before quotes.
    safe = filename.replace("\\", "\\\\").replace("'", "\\'")
    r = requests.get(
        "https://www.googleapis.com/drive/v3/files",
        headers={"Authorization": f"Bearer {token}"},
        params={
            "q": f"'{folder_id}' in parents and name='{safe}' and trashed=false",
            "fields": "files(id,name)",
        },
    )
    r.raise_for_status()
    for f in r.json().get("files", []):
        requests.delete(
            f"https://www.googleapis.com/drive/v3/files/{f['id']}",
            headers={"Authorization": f"Bearer {token}"},
        ).raise_for_status()
        print(f"  ✓ Deleted existing {f['name']}")

def drive_upload(token, local_path, filename, folder_id, mime="video/mp4"):
    with open(local_path, "rb") as f:
        data = f.read()
    metadata = json.dumps({"name": filename, "parents": [folder_id]}).encode()
    boundary = b"video_boundary_xyz"
    body = (
        b"--" + boundary + b"\r\n"
        b"Content-Type: application/json; charset=UTF-8\r\n\r\n" +
        metadata + b"\r\n"
        b"--" + boundary + b"\r\n" +
        f"Content-Type: {mime}\r\n\r\n".encode() +
        data + b"\r\n"
        b"--" + boundary + b"--"
    )
    r = requests.post(
        "https://www.googleapis.com/upload/drive/v3/files?uploadType=multipart&fields=id,name,webViewLink",
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": f"multipart/related; boundary={boundary.decode()}",
        },
        data=body,
    )
    if not r.ok:
        print(f"  Drive upload error {r.status_code}: {r.text}")
    r.raise_for_status()
    return r.json()

# ── Ken Burns effects ─────────────────────────────────────────────────────────
# KB_SCALE 1.08 = 8% travel (was 1.2/20%, which cropped edge text/characters). Gentler
# + the white-inset safe margin below means the pan can never reach real content.
KB_SCALE        = 1.08  # 8% travel
KB_ZOOM_MAX_DUR = 8.0   # zoom-in only on scenes ≤ this duration; longer scenes get pan bottom→top
# Inset every image onto a white canvas so its content sits in the central SAFE_FRAC.
# Our images are white-background, so this margin is invisible — but it guarantees the
# Ken Burns crop (central ~85% always-visible at KB_SCALE 1.08) never slices content/text
# that the AI placed hard against an edge. This is the deterministic fix for edge-cropping.
SAFE_FRAC       = 0.82

# Background whitening is SHARED with create_short_vertical.py — see image_prep.py.
# Flow and the Gemini image models sometimes return an off-white background
# (measured as low as 208 on the salary episode). pad_white_safe() then insets that
# onto a PURE white canvas, so the frame renders as a visible grey box inside a white
# border. Do not re-add a local copy of this function: the two assemblers each having
# their own is exactly why the Short kept the bug after the main one was fixed.
from image_prep import whiten_bg_adaptive, measure_bg


def pad_white_safe(src, dst, w, h):
    """Inset the image onto a white w×h canvas at SAFE_FRAC (content centred, correct
    aspect). Returns dst. White margin is invisible on our white-background art."""
    from PIL import Image as _Img
    im = _Img.open(src).convert('RGB')
    im = whiten_bg_adaptive(im)   # kill any grey wash first, or the inset shows a grey box
    cw, ch = int(w * SAFE_FRAC), int(h * SAFE_FRAC)
    r = min(cw / im.width, ch / im.height)
    nw, nh = max(1, int(im.width * r)), max(1, int(im.height * r))
    im = im.resize((nw, nh), _Img.LANCZOS)
    canvas = _Img.new('RGB', (w, h), (255, 255, 255))
    canvas.paste(im, ((w - nw) // 2, (h - nh) // 2))
    canvas.save(dst, quality=94)
    return dst

# ── Karaoke subtitle config ───────────────────────────────────────────────────
SUB_FONT_PATH  = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SUB_FONT_SIZE  = 36
SUB_MARGIN_V   = 30          # pixels from bottom to glyph baseline
SUB_PHRASE_LEN = 5           # words per phrase group
BOX_PAD_H      = 14          # horizontal padding inside green box
BOX_PAD_V      = 7           # vertical padding inside green box
BOX_RADIUS     = 6           # rounded corner radius

EFFECT_NAMES = [
    "pan left → right",
    "pan right → left",
    "pan top → bottom",
    "pan bottom → top",
]

def get_kb_filter(idx, duration, w, h):
    """4 Ken Burns effects cycling on 50% of scenes (every 2nd, skipping scene 0)."""
    D  = duration
    LW = int(w * KB_SCALE)
    LH = int(h * KB_SCALE)
    px = LW - w
    py = LH - h
    cx = px // 2
    cy = py // 2
    P  = f"(1-cos(3.14159265*min(t/{D:.6f},1)))/2"

    effects = [
        # 0. Pan left → right
        (f"scale={LW}:{LH},"
         f"crop=w={w}:h={h}:x='{px}*{P}':y={cy},"
         f"scale={w}:{h},setsar=1"),
        # 1. Pan right → left
        (f"scale={LW}:{LH},"
         f"crop=w={w}:h={h}:x='{px}*(1-{P})':y={cy},"
         f"scale={w}:{h},setsar=1"),
        # 2. Pan top → bottom
        (f"scale={LW}:{LH},"
         f"crop=w={w}:h={h}:x={cx}:y='{py}*{P}',"
         f"scale={w}:{h},setsar=1"),
        # 3. Pan bottom → top
        (f"scale={LW}:{LH},"
         f"crop=w={w}:h={h}:x={cx}:y='{py}*(1-{P})',"
         f"scale={w}:{h},setsar=1"),
    ]
    return effects[idx % 4]


def movement_to_effect_idx(text):
    """
    Maps a KB label from 05-kb-movements.txt to one of the 4 effect indices:
      0 = pan left to right
      1 = pan right to left
      2 = pan top to bottom
      3 = pan bottom to top
    Returns None for unrecognised text (old-format descriptions) so the
    caller can fall back to cycling.
    """
    t = text.strip().lower()
    if t == "pan left to right":
        return 0
    if t == "pan right to left":
        return 1
    if t == "pan top to bottom":
        return 2
    if t == "pan bottom to top":
        return 3
    return None


def load_kb_movements(local_path):
    """
    Parses 05-kb-movements.txt into an ordered list of (scene_id, movement_text).
    Format: blank-line separated blocks, each starting with a scene number.
    """
    with open(local_path, encoding="utf-8") as f:
        content = f.read()
    movements = []
    for block in content.strip().split("\n\n"):
        block = block.strip()
        if not block:
            continue
        parts = block.split(" ", 1)
        scene_id = parts[0]
        text = parts[1].strip() if len(parts) > 1 else ""
        movements.append((scene_id, text))
    return movements

# ── Karaoke subtitle generation (PIL) ────────────────────────────────────────
def render_subtitle_frame(phrase_words, active_idx, font, w=RESOLUTION_W, h=RESOLUTION_H):
    """1920×1080 RGBA frame: phrase words in white, solid green box behind active word."""
    img  = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    word_bboxes = [font.getbbox(word) for word in phrase_words]
    word_widths = [bb[2] - bb[0] for bb in word_bboxes]
    space_w     = font.getbbox(" ")[2]
    total_w     = sum(word_widths) + space_w * (len(phrase_words) - 1)

    # Anchor so glyph bottom sits SUB_MARGIN_V from frame bottom
    max_bb3 = max(bb[3] for bb in word_bboxes)
    y_text  = h - SUB_MARGIN_V - max_bb3
    x_start = (w - total_w) // 2

    word_xs = []
    x = x_start
    for ww in word_widths:
        word_xs.append(x)
        x += ww + space_w

    # Green box tightly around active word's actual glyph
    abb = word_bboxes[active_idx]
    ax  = word_xs[active_idx]
    draw.rounded_rectangle(
        [ax + abb[0] - BOX_PAD_H, y_text + abb[1] - BOX_PAD_V,
         ax + abb[2] + BOX_PAD_H, y_text + abb[3] + BOX_PAD_V],
        radius=BOX_RADIUS, fill=(0, 200, 0, 255),
    )

    for word, wx in zip(phrase_words, word_xs):
        draw.text((wx, y_text), word, font=font,
                  fill=(255, 255, 255, 255), stroke_width=2, stroke_fill=(0, 0, 0, 255))
    return img

def build_subtitle_events(timing_rows):
    """Returns (events, font). Events: list of (t_start, t_end, phrase_words, active_idx)."""
    font   = ImageFont.truetype(SUB_FONT_PATH, SUB_FONT_SIZE)
    events = []
    for row in timing_rows:
        text = row.get("narration_excerpt", "").strip()
        if not text:
            continue
        try:
            start_s = float(row["start_seconds"])
            end_s   = float(row["end_seconds"])
        except (KeyError, ValueError):
            continue
        dur = end_s - start_s
        if dur <= 0:
            continue
        words    = text.upper().split()
        n        = len(words)
        word_dur = dur / n
        for phrase_start in range(0, n, SUB_PHRASE_LEN):
            phrase_words = words[phrase_start:min(phrase_start + SUB_PHRASE_LEN, n)]
            for local_i in range(len(phrase_words)):
                global_i = phrase_start + local_i
                t_start  = start_s + global_i * word_dur
                t_end    = (end_s if global_i == n - 1
                            else start_s + (global_i + 1) * word_dur)
                events.append((t_start, t_end, phrase_words, local_i))
    return events, font

def build_subtitle_overlay(events, font, tmpdir, total_duration):
    """Renders subtitle PNGs and returns path to a transparent RGBA MOV overlay."""
    blank = os.path.join(tmpdir, "sub_blank.png")
    Image.new("RGBA", (RESOLUTION_W, RESOLUTION_H), (0, 0, 0, 0)).save(blank)

    cache = {}
    def get_frame(phrase_words, active_idx):
        key = (tuple(phrase_words), active_idx)
        if key not in cache:
            path = os.path.join(tmpdir, f"subf_{len(cache):05d}.png")
            render_subtitle_frame(phrase_words, active_idx, font).save(path)
            cache[key] = path
        return cache[key]

    concat_entries = []
    cursor = 0.0
    for t_start, t_end, phrase_words, active_idx in events:
        if t_start > cursor + 0.001:
            concat_entries.append((blank, t_start - cursor))
        concat_entries.append((get_frame(phrase_words, active_idx), t_end - t_start))
        cursor = t_end
    if cursor < total_duration - 0.001:
        concat_entries.append((blank, total_duration - cursor))

    concat_path = os.path.join(tmpdir, "sub_concat.txt")
    with open(concat_path, "w") as f:
        for path, dur in concat_entries:
            f.write(f"file '{path}'\nduration {dur:.6f}\n")
        if concat_entries:
            f.write(f"file '{concat_entries[-1][0]}'\n")

    overlay = os.path.join(tmpdir, "subtitle_overlay.mov")
    result  = subprocess.run([
        "ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", concat_path,
        "-vf", f"fps={FPS}", "-c:v", "png", "-pix_fmt", "rgba", overlay,
    ], capture_output=True, text=True)
    if result.returncode != 0:
        print(f"  Subtitle overlay error:\n{result.stderr[-1500:]}")
        sys.exit(1)
    print(f"  ✓ Subtitle overlay: {len(cache)} unique frames, {len(concat_entries)} events")
    return overlay

SUB_ASS_FONT_SIZE = 40   # libass size that matches the old PIL 36px width (tested 1 Jan 2027)
SUB_ASS_BOX_PAD   = 7    # opaque-box padding around the active word

def burn_subtitles_ass(events, video_path, output_path, tmpdir):
    """DEFAULT since 1 Jan 2027 (Sham approved): writes the karaoke events as an ASS file and burns
    it in with ffmpeg/libass in one encode. Same look as the PIL overlay (white bold caps, black
    outline, active word on a solid green box) except the box corners are square. About 3x faster:
    10s test clip 7.3s (PIL) vs 2.6s (ASS). Two layers per event: layer 0 draws only the active
    word's green box (other words fully transparent), layer 1 draws the whole phrase on top."""
    def ts(x):
        return f"{int(x // 3600)}:{int(x % 3600 // 60):02d}:{x % 60:05.2f}"
    font = os.path.splitext(os.path.basename(SUB_FONT_PATH))[0].replace("-Bold", "").replace("Sans", " Sans")
    fmt = ("Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, "
           "Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, "
           "Shadow, Alignment, MarginL, MarginR, MarginV, Encoding")
    lines = ["[Script Info]", "ScriptType: v4.00+", f"PlayResX: {RESOLUTION_W}", f"PlayResY: {RESOLUTION_H}",
             "WrapStyle: 2", "", "[V4+ Styles]", fmt,
             f"Style: Txt,{font},{SUB_ASS_FONT_SIZE},&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,-1,0,0,0,100,100,0,0,1,2,0,2,10,10,{SUB_MARGIN_V},1",
             f"Style: Box,{font},{SUB_ASS_FONT_SIZE},&H00FFFFFF,&H00FFFFFF,&H0000C800,&H0000C800,-1,0,0,0,100,100,0,0,3,{SUB_ASS_BOX_PAD},0,2,10,10,{SUB_MARGIN_V},1",
             "", "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
    hide, show = r"{\1a&HFF&\3a&HFF&\4a&HFF&}", r"{\1a&H00&\3a&H00&\4a&H00&}"
    for t_start, t_end, words, ai in events:
        box = " ".join((show if i == ai else hide) + w for i, w in enumerate(words))
        lines.append(f"Dialogue: 0,{ts(t_start)},{ts(t_end)},Box,,0,0,0,,{box}")
        lines.append(f"Dialogue: 1,{ts(t_start)},{ts(t_end)},Txt,,0,0,0,,{' '.join(words)}")
    ass_path = os.path.join(tmpdir, "subs.ass")
    with open(ass_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    esc = ass_path.replace("\\", "/").replace(":", r"\:").replace("'", r"\'")
    result = subprocess.run([
        "ffmpeg", "-y", "-i", video_path, "-vf", f"ass='{esc}'",
        "-c:v", "libx264", "-preset", "fast", "-crf", str(VIDEO_CRF), "-c:a", "copy", output_path,
    ], capture_output=True, text=True)
    if result.returncode != 0:
        print(f"  ASS burn-in error:\n{result.stderr[-2000:]}")
        sys.exit(1)
    print(f"  ✓ Subtitles burned (ASS/libass): {len(events)} events")

def composite_subtitles(video_path, overlay_path, output_path):
    """Overlay transparent subtitle MOV on top of main video."""
    result = subprocess.run([
        "ffmpeg", "-y", "-i", video_path, "-i", overlay_path,
        "-filter_complex", "[0:v][1:v]overlay=0:0:shortest=1",
        "-c:v", "libx264", "-preset", "fast", "-crf", str(VIDEO_CRF),
        "-c:a", "copy", output_path,
    ], capture_output=True, text=True)
    if result.returncode != 0:
        print(f"  Composite error:\n{result.stderr[-2000:]}")
        sys.exit(1)

# ── Audio helpers ─────────────────────────────────────────────────────────────
def get_audio_duration(audio_path):
    result = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=noprint_wrappers=1:nokey=1", audio_path],
        capture_output=True, text=True, check=True
    )
    return float(result.stdout.strip())

# ── Video creation ────────────────────────────────────────────────────────────
def create_segment(image_path, segment_path, duration, vf, w, h):
    """Render one image into a video segment with Ken Burns effect."""
    cmd = [
        "ffmpeg", "-y",
        "-loop", "1", "-framerate", str(FPS), "-i", image_path,
        "-vf", vf,
        "-c:v", "libx264", "-preset", "fast", "-crf", str(VIDEO_CRF),
        "-pix_fmt", "yuv420p",
        "-r", str(FPS),
        "-t", f"{duration:.6f}",
        segment_path,
    ]
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        print(f"  ffmpeg error on {os.path.basename(image_path)}:\n{result.stderr[-1000:]}")
        sys.exit(1)

def create_video_kb(image_paths, audio_path, output_path, durations=None, use_kb=True, kb_movements=None):
    w, h           = RESOLUTION_W, RESOLUTION_H
    total_duration = get_audio_duration(audio_path)
    n              = len(image_paths)

    if durations is None:
        durations = [total_duration / n] * n
        print(f"  Timing          : equal split (no auto_timings.csv found)")
    else:
        print(f"  Timing          : from auto_timings.csv")

    kb_source = "off"
    if use_kb:
        kb_source = f"05-kb-movements.txt ({len(kb_movements)} entries)" if kb_movements else "cycling (no kb file found)"
    print(f"  Ken Burns       : {kb_source}")
    print(f"  Audio duration  : {total_duration:.2f}s")
    print(f"  Images          : {n}")
    print(f"  Duration range  : {min(durations):.2f}s – {max(durations):.2f}s per scene")

    # Private scratch dir: segments used to land in the repo folder (262 seg_/pad_ files left behind).
    tmpdir = tempfile.mkdtemp(prefix="mf_seg_")
    segments = []

    static_vf = (
        f"scale={w}:{h}:force_original_aspect_ratio=decrease,"
        f"pad={w}:{h}:(ow-iw)/2:(oh-ih)/2:color=white,setsar=1"
    )
    kb_cycle_idx = 0

    for i, img in enumerate(image_paths):
        seg = os.path.join(tmpdir, f"seg_{i:03d}.mp4")
        dur = durations[i]
        # Inset onto a white safe-margin canvas (content centred at SAFE_FRAC) so the Ken
        # Burns pan/zoom can NEVER crop content the AI placed against an edge — the 9% white
        # border this adds is wider than the 8% KB travel, so no gate is needed (the earlier
        # whitespace gate was redundant and suppressed nearly all motion — removed 10 Nov).
        img = pad_white_safe(img, os.path.join(tmpdir, f"pad_{i:03d}.jpg"), w, h)
        if use_kb and i > 0 and i % 2 == 1:
            if kb_movements and i < len(kb_movements):
                scene_id, movement_text = kb_movements[i]
                effect_idx = movement_to_effect_idx(movement_text)
                if effect_idx is None:
                    # Old-format description — cycle through all 6 effects
                    effect_idx = kb_cycle_idx % 4
                    kb_cycle_idx += 1
                label = f"{EFFECT_NAMES[effect_idx]} [{scene_id}]"
            else:
                effect_idx = kb_cycle_idx % 4
                label = f"{EFFECT_NAMES[effect_idx]} [cycle]"
                kb_cycle_idx += 1
            # Zoom-in on long scenes looks like a slow drift — swap to pan bottom→top
            if effect_idx == 1 and dur > KB_ZOOM_MAX_DUR:
                effect_idx = 3
                label = label.replace("zoom in", f"pan bottom → top [zoom skipped >{KB_ZOOM_MAX_DUR:.0f}s]")
            vf = get_kb_filter(effect_idx, dur, w, h)
            print(f"  Scene {i+1}/{n}: {dur:.2f}s  {label}")
        else:
            vf = static_vf
        create_segment(img, seg, dur, vf, w, h)
        segments.append(seg)

    # Concatenate segments (copy, no re-encode)
    concat_file = os.path.join(tmpdir, "concat.txt")
    with open(concat_file, "w") as f:
        for seg in segments:
            f.write(f"file '{seg}'\n")

    merged = os.path.join(tmpdir, "merged.mp4")
    subprocess.run(
        ["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", concat_file,
         "-c:v", "copy", merged],
        capture_output=True, check=True
    )

    # Mux with audio
    result = subprocess.run(
        ["ffmpeg", "-y", "-i", merged, "-i", audio_path,
         "-c:v", "copy", "-c:a", "aac", "-b:a", AUDIO_BITRATE,
         # NOT -shortest: that cut the video to the narration and silently dropped the
         # LAST_SCENE_BONUS hold on the final scene (found 30 Dec 2026). Pad audio with silence instead.
         "-af", "apad", "-t", f"{sum(durations):.3f}",
         "-movflags", "+faststart", output_path],
        capture_output=True, text=True
    )
    shutil.rmtree(tmpdir, ignore_errors=True)
    if result.returncode != 0:
        print(f"  Mux error:\n{result.stderr[-1000:]}")
        sys.exit(1)

# ── Main ──────────────────────────────────────────────────────────────────────
def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    flags = [a for a in sys.argv[1:] if a.startswith("--")]

    if not args:
        print("Usage: python3 create_video_kb.py <episode_folder_id> [output_filename] [--no-kb] [--subs]")
        print("  --no-kb          Render all scenes as static (no Ken Burns effects)")
        print("  --subs           Burn karaoke-style word-highlight subtitles (REQUIRED for final output)")
        print("  --equal-splits   Render without a timings CSV. BANNED for final output — test renders only.")
        sys.exit(1)

    folder_id  = args[0]
    KNOWN = {"--no-kb", "--subs", "--no-subs", "--equal-splits", "--pil-subs"}
    unknown = [f for f in flags if f not in KNOWN]
    if unknown:
        print(f"ERROR: unknown flag(s) {unknown}. Known: {sorted(KNOWN)}")
        if "--crossfade" in unknown:
            print("  Crossfades are NOT implemented in the full render (only create_sample.py has them).")
            print("  Every shipped episode so far has used hard cuts. Drop the flag.")
        sys.exit(1)
    use_kb     = "--no-kb" not in flags
    use_subs   = "--subs" in flags
    use_pil_subs = "--pil-subs" in flags   # legacy PIL overlay; default is ASS burn-in (1 Jan 2027)
    allow_equal_splits = "--equal-splits" in flags

    # --subs is non-negotiable for final output, but it used to be a silent
    # default-off: forgetting it rendered a complete, clean-exiting video with no
    # subtitles, and the only way to notice was to watch the file. Require an
    # explicit choice instead.
    if not use_subs and "--no-subs" not in flags:
        print("ERROR: --subs is required. Karaoke subtitles are mandatory on every")
        print("  episode, and omitting the flag silently renders a video without them.")
        print(f"  Run: python3 create_video_kb.py {folder_id} --subs")
        print("  Override for a throwaway test render only: --no-subs")
        sys.exit(1)

    print("Authenticating with Google Drive...")
    token = get_access_token()
    print("  ✓ Authenticated")

    # Use folder name as video filename (or override from argv)
    if len(args) > 1:
        out_name = args[1]
    else:
        folder_name = drive_get_name(token, folder_id)
        out_name = f"{folder_name}.mp4"
    print(f"  Output filename : {out_name}")

    # Find images subfolder
    print("Finding images subfolder...")
    subfolders = drive_list_files(token, folder_id)
    images_folder = next((f for f in subfolders if f["name"].lower() == "images" and "folder" in f["mimeType"]), None)
    if not images_folder:
        print("ERROR: No 'images' subfolder found.")
        sys.exit(1)
    print(f"  ✓ Found: {images_folder['id']}")

    # List and sort images: extract scene number after underscore (e.g. "image_3.jpg" → 3),
    # or before underscore (e.g. "3_scene.jpg" → 3), fall back to modifiedTime.
    print("Listing images...")
    image_files = drive_list_files(token, images_folder["id"], mime_filter="image/")
    image_files = [f for f in image_files if f["mimeType"].startswith("image/")]
    def sort_key(f):
        name = f["name"]
        # Leading number before underscore or hyphen — always try first (e.g. "001_scene.jpg" → 1)
        m = re.match(r'^(\d+)[_-]', name)
        if m:
            return (0, int(m.group(1)), "")
        # Trailing number fallback for legacy filenames (e.g. "grok_scene_7.png" → 7)
        m = re.search(r'_(\d+)\.[^.]+$', name)
        if m:
            return (0, int(m.group(1)), "")
        return (1, 0, f.get("modifiedTime", ""))
    image_files.sort(key=sort_key)
    if not image_files:
        print("ERROR: No images found.")
        sys.exit(1)
    has_leading = any(re.search(r'_\d+\.[^.]+$', f["name"]) or re.match(r'^(\d+)[_-]', f["name"]) for f in image_files)
    sort_method = "scene number in filename" if has_leading else "modifiedTime (creation order)"
    print(f"  ✓ {len(image_files)} images (sorted by {sort_method})")

    # Find narration.mp3, optional auto_timings.csv, optional 05-kb-movements.txt
    print("Finding narration.mp3...")
    all_files = drive_list_files(token, folder_id)
    audio_file   = next((f for f in all_files if f["name"] == "narration.mp3"), None)
    timings_file = (
        next((f for f in all_files if f["name"] == "audio_timings_new.csv"), None) or
        next((f for f in all_files if f["name"] == "auto_timings.csv"), None)
    )
    kb_file      = next((f for f in all_files if f["name"] == "05-kb-movements.txt"), None)
    if not audio_file:
        print("ERROR: narration.mp3 not found.")
        sys.exit(1)
    print(f"  ✓ Found narration.mp3")
    if timings_file:
        print(f"  ✓ Found {timings_file['name']} — will use per-scene durations")
    elif allow_equal_splits:
        print(f"  ⚠ No timings CSV found — EQUAL SPLITS, forced by --equal-splits")
        print(f"    This output is NOT shippable. Test renders only.")
    else:
        # Equal splits are a BANNED fallback: aeneas forced alignment is mandatory
        # for final output, and this path used to warn and then render anyway — a
        # silent quality downgrade, and it also skipped the whole sequencing
        # validation block below (which only runs `if timings_file:`), so a wrong
        # image count went unchecked too. Both failures were invisible in a clean
        # exit code. Hard stop instead.
        print(f"\nERROR: No timings CSV found (audio_timings_new.csv / auto_timings.csv).")
        print(f"  Equal splits are a BANNED fallback for final output — aeneas forced")
        print(f"  alignment is mandatory, and without the CSV the image/row count gate")
        print(f"  cannot run either.")
        print(f"  Fix: /usr/bin/python3.11 generate_timings.py {folder_id}")
        print(f"  Override for a throwaway test render only: --equal-splits")
        sys.exit(1)
    if kb_file:
        print(f"  ✓ Found 05-kb-movements.txt — KB effects will follow the file")
    else:
        print(f"  ⚠ 05-kb-movements.txt not found — KB effects will cycle automatically")

    # Download to temp dir
    tmpdir = tempfile.mkdtemp(prefix="mf_kb_")
    try:
        print(f"\nDownloading to {tmpdir}...")
        audio_path = os.path.join(tmpdir, "narration.mp3")
        drive_download_file(token, audio_file["id"], audio_path)
        print("  ✓ narration.mp3")

        image_paths = []
        for i, img in enumerate(image_files):
            ext = os.path.splitext(img["name"])[1] or ".jpg"
            local = os.path.join(tmpdir, f"scene_{i+1:03d}{ext}")
            drive_download_file(token, img["id"], local)
            image_paths.append(local)
            print(f"  ✓ scene_{i+1:03d}{ext}")

        # Load per-scene durations from CSV if available
        # ── Sequencing validation (mandatory before assembly) ─────────────────
        print("\nSequencing validation...")
        durations   = None
        timing_rows = []
        if timings_file:
            timing_rows = drive_load_csv(token, timings_file["id"])
            timing_rows.sort(key=lambda r: int(r["scene"]))
            n_imgs = len(image_paths)
            n_rows = len(timing_rows)
            print(f"  Images in Drive  : {n_imgs}")
            print(f"  CSV rows         : {n_rows}")
            print(f"  Sort method      : {sort_method}")
            print(f"  First 5 images   : {[f['name'] for f in image_files[:5]]}")
            if n_rows != n_imgs:
                print(f"\n  ✗ MISMATCH — {n_rows} CSV rows vs {n_imgs} images.")
                print(f"    Fix the mismatch before running video assembly.")
                print(f"    Likely causes: trashed image not excluded, extra image uploaded,")
                print(f"    or a scene was added/removed after timings were generated.")
                print(f"    Run: generate_timings.py <folder_id>  to regenerate the CSV.")
                sys.exit(1)
            # Verify first image sorts as scene 001 — catches filename sort bugs
            import re as _re
            first_name = image_files[0]["name"]
            m = _re.match(r'^0*1[_-]', first_name)
            if not m:
                print(f"\n  ✗ SORT ERROR — first image is '{first_name}' (expected 001_...)")
                print(f"    The image for scene 1 is not sorted first. Check filenames.")
                sys.exit(1)
            print(f"  ✓ Counts match — {n_imgs} images : {n_rows} CSV rows. Sequencing OK.")
            durations = [float(r["duration_seconds"]) for r in timing_rows]
            durations[-1] += LAST_SCENE_BONUS_SECONDS
            print(f"  ✓ Last scene extended by {LAST_SCENE_BONUS_SECONDS}s (lingers after narration ends)")
        else:
            print(f"  ⚠ No timings CSV — cannot validate sequencing. Run generate_timings.py first.")

        # Load KB movements from file if available
        kb_movements = None
        if kb_file:
            local_kb = os.path.join(tmpdir, "05-kb-movements.txt")
            drive_download_file(token, kb_file["id"], local_kb)
            kb_movements = load_kb_movements(local_kb)
            print(f"  ✓ Loaded {len(kb_movements)} KB movement entries")
            if len(kb_movements) != len(image_paths):
                print(f"  ⚠ KB file has {len(kb_movements)} entries but {len(image_paths)} images — index mismatch possible")

        mode = "Ken Burns" if use_kb else "static (no Ken Burns)"
        print(f"\nRendering video ({RESOLUTION_W}x{RESOLUTION_H} @ {FPS}fps) — {mode}...")
        create_video_kb(image_paths, audio_path, OUTPUT_VIDEO, durations, use_kb, kb_movements)
        size_mb = os.path.getsize(OUTPUT_VIDEO) / 1024 / 1024
        print(f"  ✓ Video created ({size_mb:.1f} MB)")

        # Burn karaoke subtitles if requested
        if use_subs:
            if timing_rows and "start_seconds" in timing_rows[0]:
                audio_dur = get_audio_duration(audio_path)
                events, font = build_subtitle_events(timing_rows)
                sub_video = os.path.join(tmpdir, "video_with_subs.mp4")
                if use_pil_subs:
                    # Legacy path (rounded box corners, ~3x slower). Kept behind --pil-subs.
                    print("\nGenerating karaoke subtitles (PIL, legacy)...")
                    overlay = build_subtitle_overlay(events, font, tmpdir, audio_dur + LAST_SCENE_BONUS_SECONDS)
                    print("  Compositing subtitles onto video...")
                    composite_subtitles(OUTPUT_VIDEO, overlay, sub_video)
                else:
                    print("\nBurning karaoke subtitles (ASS/libass)...")
                    burn_subtitles_ass(events, OUTPUT_VIDEO, sub_video, tmpdir)
                os.replace(sub_video, OUTPUT_VIDEO)
                size_mb = os.path.getsize(OUTPUT_VIDEO) / 1024 / 1024
                print(f"  ✓ Subtitles composited ({size_mb:.1f} MB)")
            else:
                print("\n  ⚠ --subs requested but timings CSV missing start_seconds column")
                print("    Re-run generate_timings.py to regenerate the CSV")

        # Length gate: the final file must cover narration + the last-scene hold.
        if durations:
            got, want = get_audio_duration(OUTPUT_VIDEO), sum(durations)
            if got < want - 0.5:
                print(f"\n  ✗ LENGTH ERROR — video is {got:.2f}s, expected {want:.2f}s (narration + {LAST_SCENE_BONUS_SECONDS}s hold).")
                sys.exit(1)
            print(f"  ✓ Length OK — {got:.2f}s (includes {LAST_SCENE_BONUS_SECONDS}s end hold)")

        print(f"\nUploading {out_name} to Drive...")
        token = get_access_token()
        drive_delete_existing(token, out_name, folder_id)
        result = drive_upload(token, OUTPUT_VIDEO, out_name, folder_id)
        print(f"  ✓ Uploaded: {result['name']}")
        print(f"  ✓ View: {result.get('webViewLink', 'n/a')}")

    finally:
        shutil.rmtree(tmpdir, ignore_errors=True)

if __name__ == "__main__":
    main()
