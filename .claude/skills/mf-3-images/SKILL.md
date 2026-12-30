---
name: mf-3-images
description: >
  State-of-the-art image prompt generator for Monkey Finance whiteboard animation videos.
  Generates one eye-catching, narrative-aligned prompt per narration scene, ready for Grok text-to-image generation (Stage 6 of the pipeline).
  Outputs static image prompts only (04-image-prompts.txt). Each prompt ties 
  directly to the script moment, extracts statistics for on-canvas visualisation, and respects 
  strict character and style rules (the monkey mascot appears in 60–70% of scenes; write just "Monkey", never a suit colour).
  Use this skill whenever Sham asks to generate image prompts, create scene visuals,
  turn a script into animation prompts, run Stage 6 of the pipeline, or says anything like
  "generate the image prompts", "create the scene visuals", "what does scene X look like",
  "make the prompts for Grok", or "image prompt generation".
  Always consult this skill before writing a single image prompt for Monkey Finance — never
  guess the rules, never skip this skill.
---

# 🎨 Monkey Finance — Image Prompt Generator

One job. One standard. **Every scene should stop a viewer mid-scroll if it were a still image.**

Each prompt produced by this skill is engineered across three dimensions simultaneously:
- **Narrative alignment** — the visual directly reflects what the narrator is saying
- **Emotional punch** — the composition, character, and colour communicate the feeling
- **Brand consistency** — every scene fits the Monkey Finance visual identity

---

## Read Before Writing Anything

| File | What it covers | When to read |
|---|---|---|
| `references/VISUAL-RULES.md` | Full brand visual rules, character specs, colour palette, composition principles | Always — read first |
| `references/SCENE-TYPES.md` | Scene classification system, monkey usage rules, prompt formulas by type | Always — read second |
| `references/PROMPT-EXAMPLES.md` | 15 annotated example prompts across all scene types | Read when in doubt |

**Do not write a single prompt until all three are loaded.**

---

## Inputs

| Input | Source | Notes |
|---|---|---|
| `narration_script.txt` | Pipeline Stage 3 output / Drive | Plain text, scenes separated by blank lines |
| `content_brief` | Drive or conversation | Used for emotional arc and topic context |
| `scene_count` | Calculated from narration | Must match narration scene count exactly — 1 prompt per scene (typically 80–120 for a full episode) |

---

## Before Starting — Check for Named Characters

If the episode has named characters, read `00b-character-references.txt` from the episode Drive folder before writing a single prompt. It tells you:
- Which characters appear in this episode
- Which scenes each character appears in
- Their colour identity (for consistent scene composition)

If the episode is monkey-only, skip this step.

---

## The 1:1 Scene Method

**One image prompt per narration scene. No grouping. No merging.**

The narration script uses scenes of varying length — one visual beat per scene, typically 5–29 words. There is no fixed word-count target. Short sentences that share the same visual moment may appear grouped on one line in the script; honour those boundaries exactly. Sham edits scene boundaries in the V2 Google Doc — always reverse-engineer the structured script from his edited clean script, never re-split by word count. Numbered items (One:, Two:, Three:, Option one: etc.) always start a new scene. Every narration scene gets its own image prompt — label with CONSECUTIVE scene numbers (1, 2, 3 … straight through to the end), matching the structured script. A 107-scene script produces 107 image prompts numbered 1–107. Never use section-based numbers like 3.12 or 4.5.

### Pass 1 — Parse & Map (The Director)
For each narration scene, identify:
- **What specific moment** is being narrated
- **What emotion** this specific moment creates
- **What visual** best represents this exact moment
- **Whether a stat/number** appears — if so, it MUST be drawn on the canvas
- **Whether a monkey** adds value — present / none (write just "Monkey" — never specify a suit colour)

### Pass 2 — Write the Image Prompts File (The Artist)
Generate one output file:
1. **Image prompts** (`04-image-prompts.txt`) — static scenes for Grok text-to-image, with central 60% / 20% border rule in every prompt

**Note: `05-video-prompts.txt` is deprecated and no longer generated.** Image prompts only.

Format image prompts: `1 2D colourful whiteboard animation style. Clean white background that fills the entire frame edge to edge, with no whiteboard frame, border, edge, tray, marker rail or rounded corners. All critical elements within the central 60% of the frame — minimum 20% clear margin on all edges. 16:9 widescreen aspect ratio, landscape composition. [scene description] Bold colourful hand-drawn illustration. Any money shown is British pounds (£) only — never a dollar sign, a euro sign or green American banknotes.`

The 60% border + 16:9 instruction is always the **second sentence** — immediately after "Clean white background that fills the entire frame edge to edge, with no whiteboard frame, border, edge, tray, marker rail or rounded corners." and before any scene description. Never at the end.

Example — monkey with prop:
`1 2D colourful whiteboard animation style. Clean white background that fills the entire frame edge to edge, with no whiteboard frame, border, edge, tray, marker rail or rounded corners. All critical elements within the central 60% of the frame — minimum 20% clear margin on all edges. 16:9 widescreen aspect ratio, landscape composition. A monkey pulling back a large curtain to reveal a bold question mark drawn on the canvas behind it, expression curious and wide-eyed. Bold colourful hand-drawn illustration. Any money shown is British pounds (£) only — never a dollar sign, a euro sign or green American banknotes.`

Example — stat scene (no monkey):
`2 2D colourful whiteboard animation style. Clean white background that fills the entire frame edge to edge, with no whiteboard frame, border, edge, tray, marker rail or rounded corners. All critical elements within the central 60% of the frame — minimum 20% clear margin on all edges. 16:9 widescreen aspect ratio, landscape composition. Bold hand-drawn text reading '£4,500' in thick red marker, underlined once. A small hand-drawn house sketch beside it with an arrow pointing to the number. Bold colourful hand-drawn illustration. Any money shown is British pounds (£) only — never a dollar sign, a euro sign or green American banknotes.`

### Pass 3 — Quality Edit (The Director Again)
Read all prompts as a sequence. Check:
- [ ] **Run `check_prompt_alignment.py` and READ the side-by-side file, every pair** (see "Stage 6 gate" below). A matching count is NOT a matching sequence.
- [ ] **Every figure, label and price is a literal quoted string** — never "a figure", "a number", "a bundle of banknotes"
- [ ] Visual variety across adjacent prompts
- [ ] Emotional arc flows naturally
- [ ] Every stat has the number explicitly written on canvas
- [ ] Monkey written as just "Monkey" — no suit colour specified
- [ ] Scene numbers at start of each line, all content in one paragraph
- [ ] Central 60% / 20% border instruction present in every image prompt
- [ ] **Policy sweep (Flow refuses prompts silently-ish — do this BEFORE handoff)**: regex the finished file for TORSO/ANATOMY words on a person (stomach, chest, belly, waist, torso, thigh, hip, skin, bare, body), objects held or aimed AT a person (mirror/anything 'up toward her'), depictions of children ('child figures' -> a labelled family icon), and distress words (crying, tears, dead, blood). Express emotion through FACE and HANDS only; point props at OBJECTS, never at a person's face. Reword even harmless hits ('dead centre', 'tears a payslip') — a naive keyword filter does not read context.
- [ ] **Character expressions**: every named character scene has a contextually appropriate facial expression — anxious/worried for setbacks, confident/relieved for wins, surprised for reveals, thoughtful for realisations

---

## 🔒 Stage 6 gate — the alignment check (BINDING, added 30 Dec 2026)

**What went wrong on the debt episode:** one beat got two prompts (scene 62 repeated 61's "Step one. Buy"), and scene 122 ("use the float") got none. The count check returned 132; it was "fixed" by removing a prompt to hit 131, and the wrong one went. The file then held 131 prompts for 131 scenes, so every gate passed, while **every image from 62 to 121 showed the line before it**. "Six: the cost of your money" played over the wrong picture. Separately, Flow drew dollar signs in 14 images, including a full-frame "$100,000", because prompts said things like "a bold black figure" and left the currency to the model.

**Before handing `04-image-prompts.txt` over, run:**
```
python3 check_prompt_alignment.py <03-narration-script-clean.txt> <04-image-prompts.txt> --side-by-side <scratchpad>/04-side-by-side.txt
```
- **Exit 1 = do not hand off.** It hard-fails on: count or numbering mismatch, duplicate numbers, any `$`/`€`, a prompt without the sterling closer, and any **numbered-item anchor** ("One:" … "Ten:", "Option two:", "Step three:") whose prompt does not draw that numeral. Run against the drifted debt file, the anchor check failed at exactly the three shifted cards (81, 95, 108) and passed the aligned ones. That is the check that would have caught it.
- **Then READ the side-by-side file, all of it**: each narration line directly above its prompt. Ask of every pair, "does this picture show THIS sentence, not the one before or after?" The anchor check only samples the numbered scenes; reading proves the rest.
- **Resolve every WARN.** A warning means a scene mentions money or figures without naming a literal `£` string. Write the exact text in quotes, e.g. `'£100,000'` or `'£1.50'`.
- **If the count is off, find the BEAT.** Locate the duplicated or missing beat in the side-by-side file and fix that. **Never delete or add a prompt just to make the number come out right**; that is exactly how the debt episode broke.

## 🖼️ After Flow returns — review every image by eye, before assembly (BINDING)

The prompts can be perfect and Flow can still drift or decorate: scenes 61, 83, 88 and 101 had no money in their prompts and came back with `$` signs anyway. So once the images are uploaded and before Stage 7:
```
python3 -I review_image_sheets.py <local_images_dir> <03-narration-script-clean.txt> <scratchpad>/review
```
It tiles all images, 9 to a sheet, each with **its own narration line printed underneath**. Read every sheet. For each tile, check it shows that line and any money on it is in pounds. About 15 sheets for a 130-scene episode.
- **OCR is not a substitute.** tesseract found 1 of 10 dollar signs on 30 Dec; hand-drawn marker defeats it.
- **Spot-checking 3 frames of the finished video is not a substitute either.** On 30 Dec all three sampled frames fell outside the drifted stretch and passed.
- List every failing scene with the reason, write corrected prompts for only those, and hand them to Sham as one re-run file.

---

## Mandatory Opener — Every Prompt Without Exception

Every image prompt must begin with these two statements in this exact order:

```
2D colourful whiteboard animation style. Clean white background that fills the entire frame edge to edge, with no whiteboard frame, border, edge, tray, marker rail or rounded corners. All critical elements within the central 60% of the frame — minimum 20% clear margin on all edges. 16:9 widescreen aspect ratio, landscape composition.
```

Statement 1: style + background. Statement 2: composition constraints + aspect ratio. Then the scene description. Then the closing style line. No exceptions. No variations.

**Mandatory closer — EVERY prompt, money in it or not (30 Dec 2026):**
```
Bold colourful hand-drawn illustration. Any money shown is British pounds (£) only — never a dollar sign, a euro sign or green American banknotes.
```
It goes on every prompt, not only the money scenes, because Flow adds decorative coins and notes to scenes that never asked for them (61, 83, 88 and 101 on the debt episode). A "£ only" line in the file header does **not** bind it; the clause must be in the prompt itself.

**On-canvas TEXT must be a SINGLE solid colour (Sham, 26 Oct 2026):** any words, numbers, labels or arrows written on the canvas must be bold BLACK by default (or bold RED only for a key stat/warning) — NEVER multicoloured, rainbow, or per-letter different colours (it looks gimmicky and childish). When a scene has text/stats, state the colour explicitly, e.g. "the stat '£440,000' hand-written large in bold black marker".

---

## Mandatory Rule — No Channel Branding Ever

**This rule applies to every single scene, including and especially the final scene.**

Never write any of the following on the canvas in any prompt:
- ❌ "Monkey Finance"
- ❌ "Monkey See Money"
- ❌ Any channel name, show name, or brand name
- ❌ Any URL, handle, or social media reference

The monkey in the final scene is the brand sign-off — the visual alone is the identifier. No text branding is ever needed or permitted. Write just "Monkey" — the recurring channel mascot — and never specify a suit colour; the generator keeps its appearance consistent. If you catch yourself writing a channel name into a prompt, delete it immediately.

---

## Named Character Rule — Non-Negotiable

**If a scene names a character, that character must appear in the image. The monkey never replaces a named character.**

In character-driven episodes (e.g. Sarah vs David, Jake vs Marcus), if a scene's narration references a named character by name, that character must be visually present in the prompt. The monkey may also appear in that scene as a narrator or guide — but it must be *alongside* the named characters, never *instead of* them.

**Examples:**
- Scene says "Sarah signs a PCP deal. David takes a personal loan." → Sarah AND David must both appear. Monkey may be present as a small narrator figure pointing at them — but monkey does not replace Sarah.
- Scene says "David makes his final payment." → David must appear. Monkey optional as narrator.
- Scene has no named character references → normal monkey/no-monkey rules apply.

---

## Monkey Action Rule — Non-Negotiable

**The monkey must always be DOING something. Never just standing.**

Every scene with a monkey requires an active physical action with a prop — pressing a button, holding an umbrella in a storm, looking through binoculars, assembling puzzle pieces, waving a flag, carrying a weight, pulling back a curtain, writing on a board. The monkey should look mid-action, not posed. A static standing monkey is a failed prompt — rewrite it before delivering.

Full action library is in `references/VISUAL-RULES.md`.

---

## Monkey Usage Rules — Strict

| Scene | Rule |
|---|---|
| **Scene 01** | Monkey — brand intro |
| **Final scene** | Monkey — brand sign-off |
| **Most scenes** | Monkey — present in **60–70%** of all scenes as guide, narrator, reactor |
| **Stat-heavy / diagram scenes** | No monkey — pure data/diagram visuals only (~20% of scenes) |

**Monkey threshold: 60–70% of scenes — NARROWED from 60–80% by Sham on 29 Dec 2026** after the savings episode came in at 78% and he asked why it was so high. **70% is a hard ceiling, not a target.** The monkey is the consistent visual narrator — always active, always doing something with a prop — but roughly a third of the video should now be monkey-free so the big statistics and diagrams dominate the frame on their own. **If in doubt, LEAVE HIM OUT** (this reverses the old "if in doubt, include the monkey"). Count the percentage before delivering and cut monkey from pure-stat scenes until it lands in band.

**Never use:**
- ❌ Specifying any suit colour on the monkey — write just "Monkey" and let the look stay consistent
- ❌ "cartoon monkey" — always just "monkey"
- ❌ A monkey in scenes where a stat must dominate the entire frame
- ❌ Logos of any kind
- ❌ A physical whiteboard object (frame, tray, eraser) — just clean white background
- ❌ Jungle settings, vines, tropical colours as primary environment
- ❌ 3D rendering, photorealism, cinematic lighting

---

## Stat & Number Rule — Non-Negotiable

Wherever the narration mentions a statistic, percentage, or number, the image prompt **MUST** explicitly instruct that number to be hand-written on the canvas in large, readable marker text.

**Examples:**
- Narration: *"inflation hit 9.1%"* → Prompt must say: *"bold red marker text reading '9.1%' hand-written large on the canvas"*
- Narration: *"the average increase is £34,000"* → Prompt must say: *"'£34,000' written in large bold red marker, underlined twice"*
- Narration: *"10,500 estates affected"* → Prompt must say: *"'10,500' hand-drawn in thick black marker, prominent on the left side of the canvas"*

---

## Composition Rules

**Rule 1 — Central 60% only. Always.**
All critical elements (stats, characters, key text, diagrams) must be positioned within the central 60% of the frame. Leave a minimum 20% clear margin on all four edges.

Add this exact instruction to every single image prompt, just before the closing style line:
> `All critical elements within the central 60% of the frame — minimum 20% clear margin on all edges.`

**Rule 2 — Sparse beats crowded.**
One dominant element with generous white space. Overcrowded compositions lose impact.

---

## Character Reference File — Create at Stage 6 (if named characters present)

If the episode uses named characters, create `00b-character-references.txt` and save it to the episode Drive folder alongside `04-image-prompts.txt`. This file is used by the TTS and image generation phases for consistent character identity.

**Format:**
```
# Character References — [Episode Title]

## Characters in this episode
[List each character, their colour identity, and which scenes they appear in]

## Standing-pose prompts (for Grok)
[Copy the exact one-liner from CHARACTERS.md for each character used]

## Usage notes
[Any episode-specific notes — e.g. Emma and Tom appear together in scenes 3.4–3.8]
```

One-liner prompts come verbatim from `references/CHARACTERS.md`. Each character gets exactly one standing-pose prompt — no action poses, no variants.

If the episode has no named characters, skip this file entirely.

### Image Prompts (`04-image-prompts.txt`)
```
1 2D colourful whiteboard animation style. Clean white background that fills the entire frame edge to edge, with no whiteboard frame, border, edge, tray, marker rail or rounded corners. All critical elements within the central 60% of the frame — minimum 20% clear margin on all edges. 16:9 widescreen aspect ratio, landscape composition. [full scene description] Bold colourful hand-drawn illustration. Any money shown is British pounds (£) only — never a dollar sign, a euro sign or green American banknotes.

2 2D colourful whiteboard animation style. Clean white background that fills the entire frame edge to edge, with no whiteboard frame, border, edge, tray, marker rail or rounded corners. All critical elements within the central 60% of the frame — minimum 20% clear margin on all edges. 16:9 widescreen aspect ratio, landscape composition. [full scene description] Bold colourful hand-drawn illustration. Any money shown is British pounds (£) only — never a dollar sign, a euro sign or green American banknotes.
```

**Critical formatting:**
- Scene number at start of every line
- Everything in one paragraph, blank line between scenes
- **Central 60% / 20% border + 16:9 instruction is always the second statement** — immediately after "Clean white background that fills the entire frame edge to edge, with no whiteboard frame, border, edge, tray, marker rail or rounded corners." Never at the end, never omitted
- **No section headers or dividers between prompts** — scene number and content only (the one exception is the mandatory Flow instruction header at the very top, below)

**MANDATORY Flow instruction header — always the first thing in the file (Sham, 23 Oct 2026):**
Every `04-image-prompts.txt` must begin with this block, followed by a divider line, then the prompts. (For the Short's `short-image-prompts.txt`, use the same block adapted to the scene count, `001_short…`, and "9:16 VERTICAL portrait".)
```
INSTRUCTIONS FOR FLOW (read first):
- Keep every character on-model and consistent across all scenes.
- Generate in BATCHES OF 20 scenes at a time, and KEEP GOING straight through every batch until all scenes are done. Do NOT stop and ask for approval between batches — no authorisation is needed to start the next one.
- After each batch, rename the generated images to match the scene number at the start of each prompt below (001, 002, 003 ...). Use a leading zero-padded number, e.g. 001_[slug], 002_[slug].
- All money shown must be in UK pounds (£) only. Never use $ or €.
- 16:9 landscape.
============================================================
```

**🔗 THE CHARACTER LINKS GO IN THE CHAT, NEVER IN `04-image-prompts.txt` (settled 29 Dec 2026 — retires the 27 Dec "links in the header" rule):**
No character section of any kind goes in the file — no links, no descriptions. Sham uploads the references
to Flow himself, and Flow cannot reach Drive. Post the links in your reply instead (next section).
**List Monkey ALWAYS, plus only the characters that actually appear in this episode.**
Listing a character who is not in the episode invites Flow to draw them.
Live ids in the Character References folder (`1ObdWnyzOsU6pOCvbd-I_bdDjShcC-yps`) — re-read them at
Stage 6 rather than trusting this table, because the Monkey anchor has already been replaced once:

| Character | File | Link |
|---|---|---|
| Monkey | `Monkey.png` | https://drive.google.com/file/d/1JPTyOPPI1bJsw_bX6K_O-DkurNpZ1IeM/view |
| Emma | `Emma.jpg` | https://drive.google.com/file/d/1XtvQFgJSI5ROYkk-gyiik7IDbT-1parh/view |
| Aisha | `Aisha.webp` | https://drive.google.com/file/d/1Fvds3YIKyEjqLQ-d6QA3p4mZ6eiIXe_H/view |
| Tom | `Tom.webp` | https://drive.google.com/file/d/1bdk91ZAd2YkFzv5SJAKAWa-Y0mLdrBGS/view |
| James | `James.webp` | https://drive.google.com/file/d/1IztxLoPEjStNSA4w5YEXxFxAfLhVkn6s/view |
| Sarah | `Sarah.webp` | https://drive.google.com/file/d/1SHZxcZz2j_7PKDcP4fie--ZJga5ZhIFP/view |

**💬 ALSO POST THE LINKS AS PLAIN TEXT IN THE CHAT — EVERY TIME (Sham, 29 Dec 2026):**
*"So every time you create the image prompts."* They never go in the file (above).
When you report Stage 6 complete, list Monkey and only that episode's characters in the reply itself,
each on its own line as `Name: https://drive.google.com/uc?export=download&id=<FILE_ID>` (a DIRECT-DOWNLOAD link labelled with the character's name, never a bare `/view` link — Sham, 30 Dec 2026), so he can tap them straight from the chat instead of
opening a Drive file to get at them. He asked for this three times before it was written here.

Save `04-image-prompts.txt` to Drive in the episode folder.
Total prompt count: matches the narration scene count exactly — typically 80–120 prompts.

---

## Final Quality Check — Clear All Before Delivering

**Image prompts:**
- [ ] **`check_prompt_alignment.py` exits 0** — count, numbering, anchors, currency all pass
- [ ] **Side-by-side file READ, every pair** — each prompt shows its own line, not a neighbour's
- [ ] **Every WARN resolved** — every figure, label and price is a literal quoted `£` string
- [ ] **Sterling closer on every prompt**
- [ ] **Prompt count matches narration scene count exactly** — 1 prompt per scene, no grouping (necessary, NOT sufficient)
- [ ] **Scene numbers match the structured script** — consecutive 1, 2, 3 … through to the end (never `X.Y`)
- [ ] **Every prompt starts** with `2D colourful whiteboard animation style. Clean white background that fills the entire frame edge to edge, with no whiteboard frame, border, edge, tray, marker rail or rounded corners.`
- [ ] **Monkey written as just "Monkey"** — no suit colour specified
- [ ] **Monkey in 60–70% of scenes** — count it; 70% is a ceiling, not a target
- [ ] **Every monkey scene** has the monkey performing an active action with a prop — never just standing
- [ ] **Named characters appear in scenes that reference them** — monkey never replaces a named character, only accompanies them
- [ ] **Every stat scene** has the number explicitly drawn on the canvas
- [ ] **No logos, no whiteboard object, no jungle** in any scene
- [ ] **No channel name, brand name, or text branding** of any kind
- [ ] **Visual variety** — no two adjacent scenes are compositionally identical
- [ ] **Central 60% / 20% border instruction** present in every image prompt
- [ ] **Named characters have scene-appropriate expressions** — never a neutral or generic pose
- [ ] **No headers or section labels** in output file

---

## Delivery

Save to Drive in the episode folder:
- `04-image-prompts.txt` — always
- `00b-character-references.txt` — only if named characters are present in this episode

Then confirm: *"Stage 6 complete — {scene_count} image prompts (1 per narration scene). [Character reference file created for Emma and Tom / No named characters — monkey only.] Saved to Drive. Ready for your review before Stage 4."*

---

*Visual rules & colour palette: `references/VISUAL-RULES.md` · Scene types & formulas: `references/SCENE-TYPES.md` · Annotated examples: `references/PROMPT-EXAMPLES.md`*

---

## ⚠️ Binding guardrails — these override anything above

One prompt per narration scene, 1:1, consecutively numbered — and **ALIGNED**: run `check_prompt_alignment.py`
and read the side-by-side file before handoff. **A count match is not alignment** (debt episode, 30 Dec 2026:
131 = 131, and 60 images were a scene late). If the count is off, find the duplicated or missing beat; never trim
or pad to hit the number.
**Every figure is a literal quoted string**, and **every prompt ends with the sterling closer**.
**After Flow returns, review every image against its own line** with `review_image_sheets.py`, before Stage 7.
Neither OCR nor a 3-frame spot check of the video counts as that review.
Only `04-image-prompts.txt` is produced — `05-video-prompts.txt` and `05-kb-movements.txt` are **DEPRECATED**;
do not generate them.
**£ only — never $ or €.** Single solid colour on-canvas text, never rainbow or per-letter colours.
Write **"Monkey"** — capital M, no article, and never a suit colour.
No real people's names, and no channel branding on canvas, ever, including the final scene.
Sweep the finished file for Flow policy triggers (torso/anatomy words, objects aimed at a person, children,
distress words) before handoff — a regex pass takes seconds and beats a refusal 53 images into a batch.
**Stage 6 runs AFTER TTS (4) and timings + SEO (5)** — moved there by Sham on 30 Dec 2026 so the prompts are written against the FINAL scene list (an aeneas N+1 merge at Stage 5 can no longer orphan a prompt). Once Sham approves the prompts, the Flow handoff follows straight away.
