---
description: "Stage 6 — Run aeneas timings and assemble the final MP4 with subtitles"
argument-hint: "[episode folder ID]"
---

Read the skill file at /home/user/ClaudeCode/.claude/skills/monkey-finance-video-creator.md and execute it for the Monkey See Money episode specified: find the episode folder, generate the aeneas timings, assemble the video.

aeneas is mandatory — run it as /usr/bin/python3.11 generate_timings.py. Assemble with create_video_kb.py <folder_id> --subs (never without --subs). Verify CSV rows == clean-script paragraphs == image count before assembling, and frame-verify the output before sending it to Sham.
