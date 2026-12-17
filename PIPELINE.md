# Monkey See Money — Video Production Pipeline

Full process from topic idea to published YouTube video + Short.

---

## Quick Reference

| What you need | Where to find it |
|---|---|
| Drive root folder | `1N0fFEokv69CVVMbSFbIi_FFDsab3kadR` |
| Completed episodes | `1cDd34RWgXFKzpLZ--d5JfUIocu5pZJGR` |
| All secrets | `token.json` (local, gitignored) |
| YouTube channel | Monkey See Money (Brand Account) |

---

## Stage Overview

| # | Stage | Output files |
|---|---|---|
| 1 | Trend research | `01-trend-report.md` |
| **2** | **Packaging gate — title + thumbnail (BEFORE the script)** | approved title + `07-thumbnail-prompt.txt` + `thumbnail` |
| 3 | Script writing | `02-narration-script-structured.txt` + `03-narration-script-clean.txt` |
| 4 | Image prompts | `04-image-prompts.txt` |
| 5 | TTS audio | `narration.mp3` |
| 6 | Timings + the rest of the SEO package | `audio_timings_new.csv` + `06-seo-metadata.txt` (description, tags, chapters, pinned comment, community post) |
| 7 | Video assembly | `<episode-title>.mp4` |
| 8 | YouTube upload | Published/scheduled video |
| 9 | YouTube Short | `short_preview_v1.mp4` → YouTube Short |
| 10 | Wrap up | Go-live comment auto-post + folder moved to Completed |
| 11 | Analytics review | `09-analytics-review.md` |

---

## Stage 1 — Trend Research

**Goal:** Find the best topic for the next video.

Run Claude Code and invoke `/mf-1-trends` — it will:
- Pull live data from Wealth Logic (the source channel) via the **YouTube Data API** — yt-dlp is SSL-blocked on this server
- Search for trending and evergreen finance topics
- Score each opportunity and recommend the top pick

**Output:** `01-trend-report.md` saved to the episode Drive folder.

**Approval gate:** Confirm the topic before moving to Stage 2.

---

## Stage 2 — Packaging Gate (title + thumbnail) ⚠️ BEFORE THE SCRIPT

**Goal:** Decide and approve the title and thumbnail *before a word of script is written.*

Invoke `/mf-5-seo` (run 1 of 2) with the approved topic. It produces:
- Title variants, with the exact-match search phrase in the first 40 characters (Doctrine 3)
- The thumbnail brief and `07-thumbnail-prompt.txt`, on the v4 packed-white Wealth Logic layout
- The live `thumbnail` file in the episode folder

**Why this is first:** our analytics say retention is a strength and **distribution is the
bottleneck** — so packaging gates the episode. Locking the title first also means the script is
written to deliver *that* promise rather than being retrofitted to it.

**This is a KILL GATE.** If no title and thumbnail worth clicking can be written for the topic,
drop the topic here. That costs one conversation instead of 2,000 words, ~120 images and a
12-minute render.

*Caveat: at 15 subs, CTR cannot be measured — this gate is discipline, not a measurable test.*

**Output:** approved title + `07-thumbnail-prompt.txt` + `thumbnail`.

**Approval gate:** Sham approves the title AND the thumbnail before Stage 3 begins.

---

## Stage 3 — Script Writing

**Goal:** Write the full narration script (1,900–2,100 words; one visual beat per scene, ~5–29 words, no fixed target).

Invoke `/mf-2-script` with the approved topic and content brief.

The scriptwriter will:
- Write a 1,900–2,100 word narration using the 4-pass method
- Break it into scenes at visual-beat boundaries — one visual beat per scene, ~5–29 words, no fixed target; numbered items (One:, Two:, Three:…) always start a new scene
- Save the structured script as `02-narration-script-structured.txt`
- Save the clean TTS-ready script as `03-narration-script-clean.txt`

**Approval gate:** Review the script. Request any edits before proceeding.

> **Note:** For comparison/character episodes, create `00b-character-references.txt` immediately after script approval — one image prompt per character (4-pose reference sheet), colour identity, signature prop, scenes they appear in.

---

## Stage 4 — Image Prompts

**Goal:** Generate one image prompt per narration scene (1:1 — no merging, no re-splitting, no sub-scenes).

Invoke `/mf-3-images` pointing at the clean narration script.

Rules:
- One prompt per scene — no merging, no grouping
- Every prompt: `2D colourful whiteboard animation style. Clean white background. All critical elements within the central 60% of the frame — minimum 20% clear margin on all edges. 16:9 widescreen aspect ratio, landscape composition.`
- Monkey in ~60–80% of scenes — always mid-action with a prop, never just standing
- Write just "Monkey" — never a suit colour (the generator keeps the look consistent)
- Every stat/number must be drawn on the canvas in the prompt
- Named characters must appear in scenes that reference them

**Output:** `04-image-prompts.txt` saved to Drive.

**Approval gate:** Review prompts. **Do NOT generate the images yet** — image creation happens AFTER TTS (Stage 5) + timings + SEO (Stage 6), so those finish while Sham generates images. Stage 4 produces only the prompts.

---

## Stage 5 — Audio Generation (TTS)

**Goal:** Generate the narration audio from the clean script.

```bash
python3 /home/user/ClaudeCode/run_tts.py <narration_file_id> <episode_folder_id> narration.mp3
```

- Uses `gemini_tts_api_key` from `token.json` (separate from main Gemini key)
- Chunks are cached locally in `tts_chunks/` — re-run is safe if quota is hit
- Free tier quota: ~2,000 words/day — resets ~8am UK time
- Output: `narration.mp3` uploaded to Drive

**Approval gate:** Confirm audio sounds correct before timing generation.

---

## Stage 6 — Timings + the rest of the SEO package

> The title and thumbnail were already locked at **Stage 2**. This stage adds the
> description, tags, hashtags, chapters (from the REAL timings), pinned comment and
> community post. Do not re-open the title here without saying so deliberately.

### Timing alignment (aeneas)

**Goal:** Generate precise word-level timestamps for each narration scene.

```bash
python3 /home/user/ClaudeCode/generate_timings.py <episode_folder_id>
```

**Critical:** This MUST use aeneas forced alignment. Proportional and Whisper fallbacks are banned for final output — they drift up to 6 seconds vs aeneas.

**Environment setup (if aeneas not yet installed):**
```bash
apt-get install -y libcaca0=0.99.beta20-4build2
apt-get install -y libespeak-dev
pip install aeneas
# Patch numpy: edit /usr/local/lib/python3.11/dist-packages/aeneas/wavfile.py
# Line ~78: numpy.fromstring → numpy.frombuffer
```

**Output:** `audio_timings_new.csv` uploaded to Drive.

### SEO & thumbnail

**Goal:** Create the complete click package: titles, description, tags, chapters, thumbnail brief.

Invoke `/mf-5-seo` — it will:
- Engineer 3 title variants (primary + 2 A/B tests)
- Write the 300–500 word description (front-loaded, keyword-rich)
- Generate tags (10–12), hashtags (3–5), and chapters from `audio_timings_new.csv`
- Produce a thumbnail brief and Grok image generation prompt

**Output:**
- `06-seo-metadata.txt` — full SEO package
- `07-thumbnail-prompt.txt` — raw Grok prompt (paste directly into Grok)

**Before upload:** Save the generated thumbnail to Drive named exactly `thumbnail` — `upload_youtube.py` finds it by that name automatically.

**Approval gate:** Review title variants and thumbnail before upload.

---

## Stage 7 — Video Assembly

**Goal:** Assemble images + audio into the final MP4.

> **Image creation happens just before this stage** — Sham generates the scene images (Flow/Grok) and thumbnail only AFTER Stage 5 (TTS) + Stage 6 (timings + SEO) are complete, never before. Claude then renames them to `001_…N_` and runs this stage.

Images must be in Drive under an `Images` subfolder, numbered sequentially (1, 2, 3... matching narration scenes).

```bash
python3 /home/user/ClaudeCode/create_video_kb.py <episode_folder_id> --subs
```

This applies Ken Burns effects (zoom/pan) to every 2nd scene (50% of scenes, skipping scene 0), with crossfade transitions between scenes.

**Output:** `<episode-title>.mp4` uploaded to Drive.

> **Verify before running:** Confirm image count = scene count. If images have section-based numbering (e.g. 110, 210, 211) instead of sequential numbering, they must be renamed first or the video will be out of sync with the narration.

---

## Stage 8 — YouTube Upload

**Pre-upload channel check — mandatory every time:**

```bash
python3 /home/user/ClaudeCode/upload_youtube.py <episode_folder_id>
```

This will:
- Verify the authenticated channel is Monkey See Money before proceeding
- Parse `06-seo-metadata.txt` for title, description, tags, chapters
- Upload the MP4 via resumable upload
- Upload the `thumbnail` file from Drive
- Schedule publish for **next Wednesday at 4pm UK time** (minimum 2 days buffer)
- Set `defaultLanguage` and `defaultAudioLanguage` to `en-GB` (auto-captions)
- Print the YouTube video URL

**After upload:**
- Move the episode folder to Completed: parent → `1cDd34RWgXFKzpLZ--d5JfUIocu5pZJGR`
- Note the YouTube video ID for the Short

---

## Stage 9 — YouTube Short

**Goal:** Create a 55–60s vertical Short from the best moments of the episode.

```bash
python3 /home/user/ClaudeCode/create_short.py \
  <episode_folder_id> \
  <youtube_video_id> \
  "<Episode Title>" \
  "<Short Title>" \
  --schedule YYYY-MM-DDTHH:MM:SSZ
```

The script auto-selects three segments from `audio_timings_new.csv`:
- **Hook** (~13s) — opening scenes
- **Reveal** (~19–22s) — the key payoff moment
- **Closure** (~21–23s) — a complete sentence that ends naturally

Schedule the Short for **Tuesday at 4pm** (the day before the main video).

**After upload — manual actions required:**
1. **Pin comment** once live: `"Full video here 👉 https://www.youtube.com/watch?v=<VIDEO_ID>"`
2. **Set Related Video** in Studio → Edit Short → Customisation → Related video → link to full video

---

## Stage 10 — Wrap Up

**Goal:** Land the go-live comments automatically and archive the episode.

**Set up the go-live comment auto-post task.** The YouTube Data API cannot comment on scheduled/private videos and cannot pin a comment. So schedule a task to run ~10 minutes after the main video's Wednesday 4pm go-live that, once the video is public:
- Posts the main video's pinned comment via the YouTube API
- Posts the Short's `"Full video here 👉 https://www.youtube.com/watch?v=<VIDEO_ID>"` comment via the YouTube API

Sham then pins both comments manually in Studio (the API cannot pin).

**Then move the episode folder to Completed:** reparent the episode Drive folder → `1cDd34RWgXFKzpLZ--d5JfUIocu5pZJGR`, and **read `parents` back to confirm it moved** (this step was silently skipped on the housing episode).

**Then run the CLEANUP SWEEP — mandatory, never wait to be asked (added 17 Dec 2026):**

1. **Trash the Flow export `.zip`** from `images/` once every image is extracted, uploaded and counted. Use `{"trashed": true}` — trash, not permanent delete, so it stays recoverable for 30 days. Then **re-count the folder** and confirm exactly N files, all images. Two episodes shipped with 54 MB and 129 MB archives left behind.
2. **Audit scheduled tasks** (`list_triggers`) if any skill name, file path or stage number changed during this episode. Task prompts store those as plain text and do NOT follow a rename — the 16 Dec rename broke the weekly kickoff and the weekly review, and neither would have been noticed until it misfired.
3. **Record it in `EPISODES.md`**: folder archived, zip trashed, counts verified.

---

## Post-Publication Checklist

- [ ] Pin comment on the Short (within 60 min of going live)
- [ ] Set Related Video on the Short in Studio
- [ ] Episode folder moved to Completed in Drive — **read `parents` back to confirm**
- [ ] Flow export `.zip` trashed from `images/`, image count re-verified
- [ ] Scheduled tasks audited if anything was renamed this episode
- [ ] `EPISODES.md` updated with the episode folder ID, YouTube ID and cleanup record

---

## Stage 11 — Analytics Review (7-Day)

Run 7 days after publish (and again at 14 days).

Check YouTube Studio manually:

| Metric | Target |
|---|---|
| Impressions CTR | 4–6% solid, 6%+ excellent |
| Average view duration | 50%+ of video length |
| Top traffic source | Search or Suggested |

Key questions:
1. Did the packaging work? (CTR)
2. Did the content work? (view duration)
3. Where did traffic come from?
4. Which A/B title won?

Save findings as `08-analytics-review.md` in the episode Drive folder and feed learnings into the next trend report.

---

## Scheduling Rules

| Video type | Schedule |
|---|---|
| Main video | Wednesday at 4pm UK time |
| YouTube Short | Tuesday at 4pm UK time (day before) |
| Minimum buffer | 2 days after upload date |
| Skip-a-Wednesday | Set `MIN_DAYS_BUFFER = 4` in `upload_youtube.py` before running, reset to `2` after |

---

## Common Fixes

**TTS quota hit** — Wait until ~8am UK (resets daily). Re-run the same command — chunks are cached, only missing ones regenerate.

**aeneas install fails** — Pin libcaca0 to `0.99.beta20-4build2` (the security update 404s). Then: `apt-get install -y libespeak-dev` → `pip install aeneas` → patch `wavfile.py` (`fromstring` → `frombuffer`).

**YouTube upload "could not parse title"** — Check `06-seo-metadata.txt` uses `[TITLES]` as section header with `Primary:` on its own line. The parser requires this exact format.

**Images out of sync with audio** — Check image count equals scene count. Check images are numbered sequentially (1, 2, 3...) not section-based (1.1, 1.2 → 11, 12). Rename if needed before running `create_video_kb.py`.

**Wrong YouTube channel** — Re-run `setup_youtube_auth.py` and select **Monkey See Money** (Brand Account), not the personal/Digital Fusion account.

**Drive refresh token expired** — Tokens expire every 7 days in Testing mode. Fix permanently: Google Cloud Console → OAuth consent screen → **Publish App**. Then re-run `setup_auth.py` once.
