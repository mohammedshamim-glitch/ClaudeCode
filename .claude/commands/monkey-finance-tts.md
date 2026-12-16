---
description: "Stage 4 — Generate narration.mp3 from the clean script (Gemini TTS)"
argument-hint: "[episode folder ID]"
---

Read the skill file at /home/user/ClaudeCode/.claude/skills/monkey-finance-tts.md and generate the narration audio for the Monkey See Money episode specified, uploading it back to the correct Drive folder as narration.mp3.

Check Drive for existing tts_chunks/ before generating. Measure the ABSOLUTE output pace (words / (duration/60)) against previous episodes before accepting the file — target ~165–171 wpm.
