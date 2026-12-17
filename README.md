# Monkey Finance — Automated YouTube Production Pipeline

Automated end-to-end video production system for the [Monkey See Money](https://www.youtube.com/@MonkeySeeMoney) YouTube channel. Takes a topic idea from research through to a finished, uploaded video — with human approval gates at each stage.

---

## Pipeline Overview

```
Trends → Script → Image Prompts → TTS → Timings + SEO → Assembly → Upload → Short → Wrap Up → Analytics
Stage 1   Stage 3    Stage 4      Stage 5    Stage 6       Stage 7   Stage 8  Stage 9  Stage 10   Stage 11
```

Each stage is a Claude Code skill, invokable as a slash command.

---

## Slash Commands

Type `/mf` to see them all. They are numbered in pipeline order.

| Skill | Stage | What it does |
|---|---|---|
| `/mf-1-trends` | 1 | Research trends and pick the next video topic |
| `/mf-2-script` | 3 | Write the narration script from a topic or competitor source |
| `/mf-3-images` | 4 | Generate the scene image prompts (`04-image-prompts.txt`) for Flow |
| `/mf-4-tts` | 5 | Generate `narration.mp3` from the clean script (Gemini TTS) |
| `/mf-5-seo` | 2 + 6 | Build the SEO package: title, description, tags, chapters, thumbnail prompt |
| `/mf-6-video` | 7 | Run aeneas timings and assemble the final MP4 with subtitles |
| `/mf-7-upload` | 8 | Upload to YouTube with SEO, thumbnail and scheduling |
| `/mf-pipeline` | all | Run the full 11-stage pipeline end to end, with an approval gate after each stage |

Stages 9–11 (bespoke Short, wrap-up, analytics) have no skill yet — ask for
them directly.

**These are skills, not wrapper commands.** Each entry above is a real skill
directory in `.claude/skills/<name>/SKILL.md`, holding the full instructions plus
its binding guardrails. They work two ways: type `/mf-2-script` to invoke one
deliberately, or just describe the task and the matching skill loads itself.

There is no `.claude/commands/` directory — the eight thin wrappers that used to
live there were deleted on 16 Dec 2026 and folded into the skills, so there is
exactly one entry per stage. **Anything named `monkey-finance-*` is a stale
duplicate** — see the guard section in `CLAUDE.md`.

---

## Key Scripts

| Script | Purpose |
|---|---|
| `generate_timings.py` | **aeneas** forced alignment → `audio_timings_new.csv` (run as `/usr/bin/python3.11`) |
| `create_video_kb.py` | Assemble images + audio into 1080p MP4 with Ken Burns effects (**always `--subs`**) |
| `create_short_vertical.py` | Build the bespoke 1080×1920 vertical Short |
| `image_prep.py` | Shared background whitening used by both assemblers — do not duplicate it |
| `run_tts.py` | Gemini TTS narration generation with pace-lock |
| `gen_images_api.py` | API image generation — **off by default**, only on explicit authorisation |
| `upload_youtube.py` | Upload finished video to YouTube with SEO metadata |
| `setup_youtube_auth.py` | One-time YouTube OAuth setup (full scope) |
| `setup_auth.py` | One-time Google Drive OAuth setup |

---

## Video Assembly

Scene timing is driven by aeneas forced alignment (Whisper is deprecated and banned for final output) — each scene lasts exactly as long as its narration requires, never equal splits.

**Ken Burns effects:** 4 directional pans (left→right, right→left, top→bottom, bottom→top), applied to 50% of scenes (every 2nd, skipping scene 0).

```bash
# Generate timings from narration audio
/usr/bin/python3.11 generate_timings.py <episode_folder_id>

# Build video with Ken Burns effects (--subs is NON-NEGOTIABLE, never omit it)
python3 create_video_kb.py <episode_folder_id> --subs

# Build video without Ken Burns
python3 create_video_kb.py <episode_folder_id> --subs --no-kb

# 30-second preview render
python3 create_sample.py <episode_folder_id> --crossfade
```

---

## Drive Structure

```
Episode Folder/
├── Images/                  ← Scene images, ordered by modifiedTime
├── narration_script.txt     ← Plain text narration (scenes separated by blank lines)
├── narration.mp3            ← TTS audio
├── audio_timings_new.csv    ← aeneas forced-alignment timings
└── <folder name>.mp4        ← Finished video
```

**Known episode folders:**

| Episode | Drive Folder ID |
|---|---|
| S&P 500 vs Picking Your Own Stocks | `1VSu4FuGUQhDxk6yC5HAjnze6YetAEecO` |
| S&P 500 All-Time High During War | `1fFJnQTbnJ6hAKmD5sXDhVFdk77U_f52U` |

---

## Auth Setup

All secrets live in `token.json` (gitignored). Run these once per environment:

```bash
python3 setup_auth.py          # Google Drive access
python3 setup_youtube_auth.py  # YouTube upload + subscriptions
```

---

## Tech Stack

- **Claude Code** — AI orchestration and skill execution
- **Google Drive API** — asset storage and retrieval
- **Gemini TTS** — narration audio generation
- **aeneas** — forced alignment for scene timings (needs libespeak-dev + espeak + ffmpeg; python3.11)
- **FFmpeg** — video assembly and Ken Burns effects
- **YouTube Data API v3** — video upload and metadata
