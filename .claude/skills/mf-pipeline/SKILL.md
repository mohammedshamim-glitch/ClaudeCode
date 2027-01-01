---
name: mf-pipeline
description: >
  Full end-to-end video production orchestrator for the Monkey Finance channel.
  Runs all 11 pipeline stages in order — from trend research to finished MP4 — with
  a human approval gate after each stage so nothing moves forward without sign-off.
  Can also start from any stage if earlier work is already done.
  Use this skill whenever Sham says "run the pipeline", "make a new video", "start the
  pipeline", "full pipeline", "end to end", "produce the video", or "start from Stage X".
  This is the master skill — it delegates to all individual skills in order.
  Never run the full pipeline without this skill.
---

# 🎬 Monkey Finance — Full Production Pipeline

One skill. Ten stages. One finished video.

Every Monkey Finance video flows through these stages in order:

| Stage | Skill | Input | Drive Output |
|---|---|---|---|
| **1** | `mf-1-trends` | Topic idea or blank | `01-trend-report.md` |
| **2** | `mf-5-seo` (run 1) | Approved topic | **approved title + `07-thumbnail-prompt.txt` + the live `thumbnail`** |
| **3** | `mf-2-script` | Content brief **+ the locked title** | `02-narration-script-structured.txt` + `03-narration-script-clean.txt` |
| **4** | `mf-3-images` | Clean narration script | `04-image-prompts.txt` + `00b-character-references.txt` (if named chars) |
| **5** | `mf-4-tts` | `03-narration-script-clean.txt` | `narration.mp3` |
| **6** | `mf-5-seo` (run 2) | `narration.mp3` + script | `audio_timings_new.csv` + `06-seo-metadata.txt` (description, tags, **chapters from real timings**, pinned comment) |
| **7** | `mf-6-video` | Images + `narration.mp3` + `audio_timings_new.csv` | `<episode-title>.mp4` |
| **8** | `mf-7-upload` | MP4 + `06-seo-metadata.txt` + thumbnail | Published/scheduled YouTube video |
| **9** | Bespoke Short | Short script + vertical images + Short TTS/timings | `short_preview_vX.mp4` → scheduled YouTube Short |
| **10** | Wrap Up | Main + Short scheduled | Go-live comment auto-post task set up → folder moved to Completed → **cleanup sweep** (zip trashed, counts re-verified, scheduled tasks audited) |
| **11** | Analytics review | YouTube Studio data | `09-analytics-review.md` |

> **Stage 5 = timings + SEO (the old "5a"); Stage 7 = video assembly (the old "5b").** The old 5a/5b split is retired, and as of 17 Dec 2026 the whole pipeline is a clean sequential 1–11 with packaging as Stage 2: upload 8, Short 9, wrap-up 10, analytics 11.
>
> **⚠️ `mf-5-seo` RUNS TWICE (Sham, 16 Dec 2026).** Run 1 is **Stage 2, the packaging gate** —
> title and thumbnail only, straight after the topic is approved and **before any script**. Run 2
> is Stage 5 — description, tags, chapters, pinned comment, community post, which need the
> finished script and the real aeneas timings. **Stage 2 is a kill gate:** if no title and
> thumbnail worth clicking can be written, drop the topic there rather than spend 2,000 words,
> ~120 images and a 12-minute render on it. Never run Stage 3 before the title is approved.

**yt-dlp is used at Stage 1** — pulling live YouTube data during trend research. Competitor tags for SEO are pulled via the YouTube Data API at Stage 5 (yt-dlp is SSL-blocked on this server).

---

## How to Start

### Full pipeline from scratch
> "Run the full pipeline" / "Make a new video" / "Start the pipeline"

Ask Sham: *"Do you have a topic in mind, or shall I run a trend sweep to find the best one?"*

- If he has a topic → skip Stage 1, go to **Stage 2 (packaging gate: title + thumbnail)** with the topic as input — never straight to Stage 3, the title must be locked first
- If no topic → run Stage 1 first

### Starting from a specific stage
> "Start from Stage 4" / "I already have a script, go to the voiceover"

Jump directly to that stage. Confirm what Drive assets already exist before proceeding.

---

## Drive Folder Setup

The episode folder is created **automatically after the topic is approved** at the end of Stage 1 (or immediately if Sham provides a topic directly and skips Stage 1).

### Auto-create the folder
Use the Drive `create_file` tool with:
- `title`: `YYYY-MM-DD - <Episode Title>` (use today's date, format the title cleanly)
- `mimeType` (set as the file's mime type): `application/vnd.google-apps.folder`
- `parentId`: `1N0fFEokv69CVVMbSFbIi_FFDsab3kadR` (Monkey See Money root — default)

Example folder name: `2026-05-03 - S&P 500 vs Buying a House`

Confirm creation with: *"Drive folder created: `YYYY-MM-DD - <Episode Title>` — [folder link]. All pipeline files will be saved here."*

Store the returned folder ID — every subsequent stage saves its output files into this folder.

**Immediately after creating or locating the folder, update CLAUDE.md** — add or update the episode row in the Known Drive Folder IDs table with the exact folder ID returned by Drive. Do this before saving any pipeline files. This prevents wrong-folder errors in future sessions.

### If folder already exists
Search Drive first. If Sham says the folder is already there, get its ID before proceeding rather than creating a duplicate. Never rely on the folder ID cached in CLAUDE.md without confirming via a Drive search — folder IDs can be wrong if CLAUDE.md was not updated when the folder was created.

---

## Stage-by-Stage Process

### ▶ STAGE 1 — Topic Selection

**Always start by asking Sham which route he wants:**

> *"Two options for finding the next topic:*
> *1. Adapt a Wealth Logic video — find their best recent video, extract the transcript via Gemini, and adapt it to UK. Proven structure, faster turnaround.*
> *2. Full trend sweep — research what's performing across finance YouTube right now, score opportunities, and pick the best original angle.*
> *Which do you want to go with?"*

Wait for Sham's choice before doing anything else.

---

#### Route 1 — Wealth Logic Adaptation

1. Use the YouTube Data API to find Wealth Logic's most recent or best-performing videos:
```
GET https://www.googleapis.com/youtube/v3/search?part=snippet&channelId=CHANNEL_ID&order=viewCount&type=video
Authorization: Bearer {youtube_access_token}
```
2. Present the top 3–5 videos with view counts and titles. Ask Sham to pick one.
3. Extract the transcript via Gemini:
```
POST https://generativelanguage.googleapis.com/v1beta/models/gemini-flash-latest:generateContent?key={gemini_key}
Body: {"contents": [{"parts": [{"text": "Please provide a full word-for-word transcript of this YouTube video."}, {"file_data": {"mime_type": "video/*", "file_uri": "https://www.youtube.com/watch?v=VIDEO_ID"}}]}]}
```
4. Save transcript to Drive as `00-source-transcript-wealth-logic-original.txt`.
5. Analyse the transcript (hook structure, emotional arc, Grand Payoff, analogies).
6. Propose the UK-adapted angle and get Sham's sign-off before writing.
7. Create the Drive folder, update CLAUDE.md, then move to Stage 3.

**Approval gate:**
> *"Here are Wealth Logic's top videos: [list]. Which one do you want to adapt?"*
> Then after transcript analysis: *"Here's the UK angle I'd take: [summary]. Happy to proceed?"*

---

#### Route 2 — Full Trend Sweep
**Skill:** `mf-1-trends`

Run the full trend sweep: competitor channel research via YouTube Data API + web searches + competitor transcript analysis via Gemini. Produces scored opportunities and a full content brief with competitive differentiation note. Note: yt-dlp is SSL-blocked on this server — use the YouTube Data API for all competitor data.

**Approval gate:**
> *"Stage 1 complete. Top picks:*
> *1. [Topic A] — Score: [X/25] — [One-line reason]*
> *2. [Topic B] — Score: [X/25] — [One-line reason]*
> *3. [Topic C] — Score: [X/25] — [One-line reason]*
> 
> *My recommendation: Option [N] — confidence [Y/10]. Which one do you want to run with?"*

Wait for Sham's go-ahead. Once topic is confirmed:
1. **Create the Drive folder** (see Drive Folder Setup above)
2. **Save the full trend report** to the folder as `01-trend-report.md`
3. Confirm: *"Drive folder created and trend report saved — [folder link]. Moving to Stage 3."*

---

### ▶ STAGE 3 — Script Writing
**Skill:** `mf-2-script`

Write the full narration script using the approved topic/brief. 4-pass method. 1,900–2,100 words. One visual beat per scene — word count varies 5–29 words, no fixed target. Save both files to Drive.

**Approval gate:**
> *"Stage 3 complete. Script saved to Drive — [link]. Word count: [X]. Want to punch up any section, or shall we move to the voiceover?"*

Wait for Sham's approval (and any edits) before Stage 4.

---

### ▶ STAGE 4 — Audio Generation (TTS)
**Skill:** `mf-4-tts`

**Step 4a — Generate audio:**
```bash
python3 /home/user/ClaudeCode/run_tts.py <narration_file_id> <episode_folder_id> narration.mp3
```

No SRT generation needed — YouTube auto-generates en-GB captions when `defaultAudioLanguage` is set to `en-GB` on upload (handled automatically by `upload_youtube.py`).

**Approval gate:**
> *"Stage 4 complete. `narration.mp3` ([X]m [Y]s) uploaded to Drive. Ready to move to aeneas timings + SEO."*

Wait for Sham's approval before Stage 5.

---

### ▶ STAGE 5 — Timings + SEO + Community Post (run before video assembly)

**Step 1 — Run aeneas timings first (takes 2–3 minutes):**
```bash
python3 /home/user/ClaudeCode/generate_timings.py <episode_folder_id>
```
This produces `audio_timings_new.csv` — exact per-scene timestamps via aeneas forced alignment. Chapter markers in SEO must use these real timestamps, not estimates. Wait for the CSV before starting SEO.

**Step 2 — SEO + Community Post (once CSV is ready):**
Run `mf-5-seo` skill using the narration script and the real timestamps from `audio_timings_new.csv` for chapter markers.

Save `06-seo-metadata.txt` and `07-thumbnail-prompt.txt` to Drive.

**Community post — DROPPED 1 Jan 2027 (never posted; no API). Only draft one if Sham asks.**
Draft the YouTube Community post while writing the SEO package — both pull from the same script. Format:

```
[1–2 sentence hook — something counterintuitive or surprising from the video]

[1 sentence payoff or teaser — what the video reveals]

Full video is live now 👇 [video URL — add after upload]

[Engaging question tied to the topic]
```

Include the community post draft in `06-seo-metadata.txt` under a `COMMUNITY POST` section. Post manually in YouTube Studio → Community tab on the day the video goes live.

**Why TTS + timings + SEO run BEFORE image generation:** none of them need the images — they come only from the script. Running them first means they finish while Sham is generating images in Flow, so nothing idles and assembly can start the moment the images land.

**Approval gate + IMAGE-CREATION HANDOFF (this is the point where Sham makes the images):**
> *"Stage 5 complete — `narration.mp3`, `audio_timings_new.csv`, the SEO package and the community post are all done and saved to Drive. Ready to write the image prompts (Stage 6) against the final scene list?"*

Wait for Sham's images + thumbnail before Stage 7.

---

### ▶ STAGE 6 — Image Prompts (written AFTER timings, against the final scene list — Sham, 30 Dec 2026)
**Skill:** `mf-3-images`

Generate one image prompt per narration scene — 1:1, honouring the script's existing scene boundaries (no sub-scenes, no re-splitting, no merging). Save `04-image-prompts.txt` to Drive.

**Image prompt rules (non-negotiable):**
- Opening line: `2D colourful whiteboard animation style. Clean white background.`
- Second line: `All critical elements within the central 60% of the frame — minimum 20% clear margin on all edges.`
- Never specify monkey suit colour
- Never say "cartoon monkey" — always just "monkey"
- Every monkey scene must show the monkey mid-action with a prop — never just standing

**Approval gate:**
> *"Stage 6 complete. [X] image prompts saved to Drive — [link]. Review the prompts; once approved, generate the [X] images in Flow (character download links below)."*

Wait for Sham's approval, then hand off image generation to Sham. TTS, timings and SEO are already done at this point, so assembly runs the moment the images land.

---

### ▶ IMAGE GENERATION — Sham (Flow / Grok)
Not a Claude stage — Sham creates the [X] scene images and the thumbnail here, AFTER TTS + timings + SEO are complete (never before). Claude's job when they come back: rename the images to `001_…N_` in scene order, place them in the `images` subfolder, confirm the count matches the CSV/script, then proceed to Stage 7.

---

### ▶ STAGE 7 — Video Assembly
**Skill:** `mf-6-video`

`audio_timings_new.csv` is already in Drive from Stage 5 — do NOT re-run `generate_timings.py` here. Only re-run it if `narration.mp3` was regenerated after Stage 5.

**Step 1 — 30-second sample preview first (mandatory):**
```bash
python3 /home/user/ClaudeCode/create_sample.py <episode_folder_id> --crossfade --output=sample_crossfade.mp4
```
Share the Drive link with Sham. Wait for approval before running the full render. This catches KB motion, subtitle style, and transition issues before committing to a 10+ minute full render.

**Step 2 — Full video render (after sample is approved):**
```bash
python3 /home/user/ClaudeCode/create_video_kb.py <episode_folder_id> --subs
```
Always use `--subs` — omitting it produces a video with no karaoke subtitles.

This produces `<episode-title>.mp4` uploaded to Drive.

**KB effect rules:**
- Every 2nd scene (`i > 0 and i % 2 == 1`) — never scene 0
- Cosine ease-in/ease-out on all effects

**Approval gate:**
> *"Stage 7 complete. Video assembled and uploaded to Drive — [link]. SEO and thumbnail were generated at Stage 5 — confirm thumbnail is saved to Drive as 'thumbnail' and we'll go straight to upload."*

---

### ▶ STAGE 8 — YouTube Upload
**Skill:** `mf-7-upload`

**Pre-upload checklist — confirm all five before running:**
- [ ] Channel verified: `GET /youtube/v3/channels?part=snippet&mine=true` returns "Monkey See Money" — if not, re-authenticate before proceeding
- [ ] `06-seo-metadata.txt` in Drive ✓ (Stage 5)
- [ ] `07-thumbnail-prompt.txt` in Drive ✓ (Stage 5)
- [ ] Thumbnail generated in Grok and saved to Drive as `thumbnail` ✓
- [ ] Video assembled and in Drive ✓ (Stage 7)

If SEO wasn't done at Stage 5 for any reason, run `mf-5-seo` now before upload.

```bash
python3 /home/user/ClaudeCode/upload_youtube.py <episode_folder_id>
```

Auto-schedules for next Wednesday 4pm UK time (minimum 2 days after upload). Sets `defaultLanguage` and `defaultAudioLanguage` to `en-GB`. Uploads thumbnail automatically if named `thumbnail` in the episode folder.

**Approval gate:**
> *"Stage 8 complete. Video scheduled for [date] at 4pm UK. Moving to Short next."*

**Pinned comment — manual step required:** `upload_youtube.py` attempts to auto-post the pinned comment, but this only works on public/unlisted videos. Since we always schedule, the pinned comment will fail silently. Post it manually in YouTube Studio within 60 minutes of the video going live — 3 dots → Pin.

**Do NOT declare the pipeline complete here — Stages 9 and 10 still follow.**

---

### ▶ STAGE 9 — YouTube Short

Run immediately after the main video is uploaded. Always save to Drive for Sham's approval before pushing to YouTube.

**Goal:** 55–60s vertical Short (1080×1920) with intro + key reveal + strong closing line. Scheduled for the day before the main video drops (Tuesday if main video is Wednesday).

#### Process

**Step 1 — Build the Short using `create_short.py`:**

```bash
python3 /home/user/ClaudeCode/create_short.py <folder_id> <yt_video_id> "<episode_title>" "<short_title>" --schedule YYYY-MM-DDTHH:MM:SSZ
```

- Auto-picks hook (~13s), reveal (~19–22s), and closure (~21–23s) segments from `audio_timings_new.csv`
- Closure must end on a complete sentence — `create_short.py` handles this automatically
- Applies blur-background treatment (16:9 source → 9:16 vertical with blurred bg)
- Schedule for the day before the main video (Tuesday 4pm BST if main is Wednesday)
- Saves `short_preview_v1.mp4` to Drive for review before pushing to YouTube

**Step 3 — Review, then upload to YouTube:**
- **Title:** Curiosity-gap hook, emoji, `#Shorts` — under 60 chars
- **Description:** One teaser line + link to full video + relevant hashtags (no subscribe line — Sham, 1 Jan 2027)
- **Pinned comment:** Link to full video, posted immediately after upload. Pin manually in Studio within 60 min of going live.

**Approval gate (preview only):**
> *"Short saved to Drive — [link]. 55s. Hook: [X]s / Reveal: [X]s / Closure: [X]s. Happy with this or want me to adjust any segment?"*

Wait for Sham's go-ahead on the preview before uploading to YouTube. Once uploaded, move immediately to Stage 10 — no further gate.

---

### ▶ STAGE 10 — Wrap Up (runs immediately after Stage 9 — no approval gate)

**LAST — once the cleanup is done, run Stage 11 on the OLDER videos (BINDING, Sham 31 Dec 2026):** `python3 review_analytics.py`, report standout, laggard and what it changes for the next topic, and log it in CLAUDE.md's Weekly SEO Learnings Log. The episode is not closed until it is done.

Once the Short is uploaded to YouTube:

**Step 1 — Set up the go-live comment auto-post task (mandatory, every episode):**
The YouTube API cannot post a comment on a private/scheduled video (403), and cannot PIN at all (Studio-only). So create a one-shot scheduled task (`create_trigger`, `create_new_session_on_fire`, `run_once_at`) that fires ~10 min AFTER the latest go-live time (i.e. after the main video's 4pm BST publish). It auto-posts: the main video's PINNED COMMENT (from `06-seo-metadata.txt`) on the long-form, and a "Full breakdown here 👉 [main video URL]" comment on the Short — via the YouTube Data API (token.json → youtube_refresh_token → commentThreads.insert, channel verified as Monkey See Money first). Sham pins manually afterwards.

**Step 2 — Move the episode Drive folder into the Completed folder:**

```python
requests.patch(
    f"https://www.googleapis.com/drive/v3/files/{episode_folder_id}",
    params={"addParents": "1cDd34RWgXFKzpLZ--d5JfUIocu5pZJGR", "removeParents": "1N0fFEokv69CVVMbSFbIi_FFDsab3kadR"},
    headers={"Authorization": f"Bearer {drive_token}", "Content-Type": "application/json"},
)
```

**Step 3 — CLEANUP SWEEP (added 17 Dec 2026 — Sham had to ask for this, so it is now a step):**
Run all four, every episode, without being asked. None of it is optional and none of it needs a gate.

1. **Trash the Flow export archive.** Sham drops his images as a `.zip` into the `images/` folder.
   Once every image is extracted, uploaded individually AND the count is verified, trash the zip
   (`PATCH files/{id}` with `{"trashed": true}` — trash, never permanent delete, so it is recoverable
   for 30 days). Two episodes ran with 54 MB and 129 MB archives left sitting in Drive.
   **Re-count the images folder after trashing** and confirm it holds exactly N files, all images.
2. **Confirm the folder move actually happened** (Step 2 above) by reading back `parents`. It was
   skipped silently on the housing episode and only caught days later.
3. **Audit the scheduled tasks** (`list_triggers`) if ANY skill, file path or stage number changed
   during this episode. Task prompts store paths and skill names as plain text and do NOT follow a
   rename — the 16 Dec rename left the weekly kickoff pointing at `monkey-finance-pipeline` (which
   now resolves only to the stale April–May copy) and the weekly review pointing at three reference
   paths that no longer existed. Both would have misfired within the week. Fix with `update_trigger`.
4. **Record it in `EPISODES.md`** — folder archived, zip trashed, counts verified.

**Pipeline complete:**
> *"Pipeline complete. Video scheduled [date], Short scheduled [date-1], community post ready in 06-seo-metadata.txt — post in Studio → Community on Wednesday when the video goes live. Episode folder moved to Completed, Flow export trashed, image count re-verified, scheduled tasks checked. ✓"*

---

### ▶ STAGE 11 — Analytics Review (7–14 days after publish)

**When to run:** as the final step of EVERY episode, after the Stage 10 cleanup, across every video live 7+ days — `python3 review_analytics.py`. This replaces the old "7 days after publish" trigger, which never fired because the episode's session had already ended.

**Trigger:** Sham says "review the video performance", "check the analytics", "how did the video do", or 7+ days have passed since publish and he asks about the video.

**Goal:** Extract performance data, identify what worked and what didn't, and feed the learnings directly into the next trend report and script.

#### Metrics to Review

Ask Sham to share or check the following from YouTube Studio Analytics:

| Metric | Where to find | Target benchmark |
|---|---|---|
| **Impressions CTR** | Analytics → Reach | 4–6% solid, 6%+ excellent |
| **Average view duration** | Analytics → Engagement | 50%+ of video length |
| **Average % viewed** | Analytics → Engagement | 50%+ |
| **Top traffic source** | Analytics → Reach → Traffic source | Search, Suggested, or Browse |
| **A/B title winner** | Test & Compare results | Which variant won and by how much? |
| **Subscribers gained** | Analytics → Audience | Net new from this video |
| **Top drop-off point** | Analytics → Engagement → Key moments | Which timestamp lost viewers? |

#### Four Questions to Answer

1. **Did the packaging work?** (CTR above or below benchmark?)
   - Above 6% → packaging is strong, topic was right
   - 4–6% → acceptable, minor tweaks to thumbnail or title
   - Below 4% → packaging failed — the hook, thumbnail, or topic didn't land

2. **Did the content work?** (Average view duration above or below 50%?)
   - Above 50% → script held attention well
   - 40–50% → retention dipped — check the drop-off timestamp and identify which section lost viewers
   - Below 40% → script or pacing issue — flag for scriptwriter review

3. **Where did the traffic come from?**
   - High Search traffic → SEO is working, topic had real search demand
   - High Suggested traffic → algorithm liked it, thumbnail/title earned the push
   - High Browse traffic → existing subscribers watched, but the video didn't grow the channel

4. **What did the A/B title test reveal?**
   - Which emotional hook won? Record this — it tells you how your audience responds
   - Fear/warning, curiosity, or aspiration? Build this into the next video's packaging

#### Analytics Review Output

Save a brief `09-analytics-review.md` to the episode Drive folder with:

```markdown
# Analytics Review — [Episode Title]

**Review date:** [date] ([X] days after publish)

## Key Numbers
- CTR: [X]% ([above/below] benchmark)
- Avg view duration: [X]% ([above/below] 50% target)
- Top traffic source: [Search / Suggested / Browse]
- Subscribers gained: [X]
- A/B winner: [Primary / Alt A / Alt B] by [X]% CTR

## What Worked
- [1–2 sentences on what drove performance]

## What Didn't Work
- [1–2 sentences on what underperformed and why]

## Key Drop-Off Point
- [Timestamp] — [Which section of the script this corresponds to]

## Learnings for Next Video
- Packaging: [What to do differently or keep the same]
- Script: [Any structural changes based on drop-off data]
- Topic/SEO: [Did the traffic source match what we expected?]
- Emotional hook: [Which title hook won — apply to next packaging]
```

**After saving:** Feed the learnings summary into the next trend report as context. The channel that learns fastest from its own data wins.

---

## Approval Gate Rules

- **Never skip a gate** — every stage requires explicit confirmation before proceeding
- **Edits reset the downstream** — if Sham edits the script at Stage 3, image prompts (Stage 6) must be regenerated
- **Partial re-runs are fine** — if only one stage needs a redo, re-run just that stage and continue forward
- **Always show the Drive link** after each stage so Sham can review the file directly

---

## Quick Reference — Drive Folder IDs

| Channel | Drive Folder ID |
|---|---|
| **Monkey See Money (default)** | `1N0fFEokv69CVVMbSFbIi_FFDsab3kadR` |
| Monkey Finance (old) | `1Z-aB7dKK9T9EpndozU-6lAvbxdo6yknS` |

---

## Shortcut Entry Points

| What Sham says | Start at |
|---|---|
| "Run the pipeline" / "Make a video" | Stage 1 (or Stage 3 if topic given) |
| "I have a brief, write the script" | Stage 3 |
| "Script's done, make the image prompts" | Stage 6 |
| "Generate the audio" | Stage 4 |
| "Generate the SEO" / "timings" | Stage 5 |
| "Build the video" / "assemble" | Stage 7 |
| "Upload the video" | Stage 8 |
| "Make a Short" / "Create a Short" | Stage 9 |
| "Check the analytics" / "How did it do?" | Stage 11 (Analytics) |

---

*Individual skill docs: `mf-1-trends` · `mf-2-script` · `mf-3-images` · `mf-5-seo` · `mf-4-tts` · `mf-6-video`*

---

## ⚠️ Binding guardrails — these override anything above

Eleven stages, in this fixed order:
1 Trend research → **2 PACKAGING GATE (title + thumbnail)** → 3 Script → 4 Image prompts → 5 TTS →
6 aeneas timings + the rest of SEO → 7 Video assembly → 8 Upload → 9 Short → 10 Wrap-up → 11 Analytics.

**Approval gate after EVERY stage except 9→10.** Never skip a stage, never run them out of order.
**🔔 Send a `PushNotification` at EVERY gate** — one line, under 200 chars, leading with the decision Sham has to make. He cannot approve a stage he has not been told about, and he has walked away mid-pipeline and lost his place because this was missed. Also notify on anything that blocks and needs him.
**Send Sham the Drive link at every gate** — never report a stage complete without the clickable link.
Stages 4 and 5 depend only on the clean script and run BEFORE the image prompts (Stage 6), so the prompts are written against the final scene list; assembly runs
the moment images land.
There is **no `state.json`** — do not look for one or create one.
Can also start from any stage if the earlier work is already done.
