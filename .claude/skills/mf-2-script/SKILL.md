---
name: mf-2-script
description: >
  Elite scriptwriting skill for the Monkey Finance YouTube channel. Produces
  fully-written, broadcast-ready narration scripts engineered for maximum retention,
  built on storytelling psychology, dopamine loop architecture, and the Monkey Finance
  brand voice — punchy, relatable, conversational, and UK-first. Breaks content into
  one-visual-beat-per-scene scenes (5–29 words, no fixed target) and outputs two files: structured script with section headers
  and clean narration-only file for TTS audio generation.
  Use this skill whenever Sham asks to write a script, draft a video, create narration,
  or says anything like "write the script", "script this up", "write me a video",
  "turn this into a script", "draft the narration", "write episode X", or "write the next one".
  Also trigger automatically when a content brief or approved topic is in context and
  the next logical step is a script. Never write Monkey Finance narration without this skill.
---

# ✍️ Monkey Finance — Elite Scriptwriter

One job. One standard. **A script so good viewers forget they're watching a finance video.**

Every script produced by this skill is engineered across three dimensions simultaneously:
- **Retention psychology** — dopamine loops, curiosity gaps, value escalation
- **Storytelling craft** — narrative spine, emotional arc, character and analogy
- **Monkey Finance voice** — punchy, warm, UK-first, occasionally playful

---

## Reference Files — Read ALL FOUR before writing a single word

| File | What it covers | When to read |
|---|---|---|
| `references/VOICE.md` | Brand voice, tone, UK language rules, monkey theme, analogy craft | Always — read first |
| `references/STRUCTURE.md` | Script blueprint, section jobs, word counts, pacing, value escalation | Always — read second |
| `references/RETENTION.md` | Dopamine loop architecture, curiosity gap science, hook formulas, the 4-pass writing method | Always — read third |
| `references/CHARACTERS.md` | Fixed 5-character roster (Emma, Tom, Sarah, James, Aisha), one-liner prompts, selection rules | Read when episode uses named characters |

**Do not write until all required files are loaded. The references are the craft. This file is the process.**

---

## Input Modes — Adapt to What You're Given

| Input | Action |
|---|---|
| **Full content brief** (from trend report) | Maximum quality mode. Use every element — hook angle, audience signals, SEO data, emotional trigger. No guessing needed. |
| **Competitor adaptation** (brief flags a source video) | Follow the Competitor Adaptation Workflow below — extract transcript first, then adapt. Never write from scratch when a proven source exists. |
| **Topic + bullet points** | Expand into full narrative. Identify the Grand Payoff first (the single most satisfying moment the viewer clicked to see). Confirm with Sham before writing. |
| **Topic title only** | Research the topic. Determine the best angle, audience level, and emotional hook. State your approach and get Sham's sign-off before writing. |

---

## Competitor Adaptation Workflow

Use this whenever the content brief references a specific competitor video to adapt (e.g. "adapt Wealth Logic's Leasing vs Buying video"). This workflow produces better scripts than writing from scratch because the structure and emotional beats are already proven.

**Step 1 — Find the video ID**
Use the YouTube Data API to search for the video:
```
GET https://www.googleapis.com/youtube/v3/search?part=snippet&q=QUERY&type=video
Authorization: Bearer {youtube_access_token}
```
Get the video ID from the result. If the access token is expired, refresh it using `youtube_refresh_token` from `token.json`.

**Step 2 — Extract the transcript via Gemini**
yt-dlp and youtube-transcript-api are both 403-blocked from this server. Use Gemini instead:
```
POST https://generativelanguage.googleapis.com/v1beta/models/gemini-flash-latest:generateContent?key={gemini_key}

Body:
{
  "contents": [{
    "parts": [
      {"text": "Please provide a full word-for-word transcript of this YouTube video."},
      {"file_data": {"mime_type": "video/*", "file_uri": "https://www.youtube.com/watch?v=VIDEO_ID"}}
    ]
  }]
}
```
Gemini reads YouTube URLs natively and returns the full transcript.

**Step 3 — Save the source transcript to Drive**
Save as `00-source-transcript-[channel-name]-original.txt` in the episode folder. Prefix `00-` so it sorts to the top. Include a word count in the header.

**Step 4 — Analyse before adapting**
Read the transcript and identify:
- Hook structure (first 60 seconds) — what makes it work?
- Section breakdown and pacing
- Emotional arc and key turning points
- Analogies, examples, and characters used
- The Grand Payoff moment — what did the viewer come to see?

**Step 5 — Adapt to UK**
Keep the proven structure and emotional beats intact. Change everything UK-specific:
- Swap $ for £ and US figures for UK equivalents
- Replace US products/laws with UK equivalents (ISA, SIPP, Section 24, CGT, Section 75, stamp duty, etc.)
- Select characters from the fixed roster in `references/CHARACTERS.md` (Emma, Tom, Sarah, James, Aisha) — **if the episode has exactly TWO named characters they must be one man (Tom, James) and one woman (Emma, Sarah, Aisha)** — **count set by format: 2 for a comparison (hard max), up to 4 for a ranking, 0–1 for an explainer; hard ceiling 4.** Never create new characters
- Replace US examples and analogies with UK ones
- Never copy sentences verbatim — rewrite in Monkey Finance voice

**Step 6 — Write the script**
Apply the 4-pass method as normal, using the analysed structure as your scaffold. The adaptation inherits the proven beats; the 4-pass ensures the voice, pacing, and UK context are right.

---

## Audience Calibration — Do This Before Anything Else

Assess the topic and set the level. Get it wrong and you lose the audience in the first two minutes.

| Level | Who they are | Language approach |
|---|---|---|
| **Beginner** | No investment experience, intimidated by finance | Zero jargon. Every term earns its place. Analogies for everything. Warm and reassuring. |
| **Everyday** | Aware of ISAs and pensions, not an expert | Light jargon with fast explanations. Practical and actionable. This is the default. |
| **Intermediate** | Knows the basics, wants nuance | Can assume SIPP, index fund, drawdown without defining fully. Respects their intelligence. |

**Default: Everyday.** Override only when the topic makes it obvious (e.g. "What is compound interest?" = Beginner; "Pension decumulation strategies" = Intermediate).

---

## The 4-Pass Writing Method

Never write start-to-finish in one pass. Use this method — it cuts time by 40% and produces dramatically better output.

### Pass 1 — The Artist (Idea Dump)
Brainstorm every possible angle, example, analogy, stat, and story you could use. Don't filter. The only goal: find the **Grand Payoff** — the single most satisfying moment the viewer clicked to see. If you can't name it, stop and find it before proceeding.

### Pass 2 — The Architect (Structure)
Map the script section by section using `STRUCTURE.md`. Assign your best material to the right sections. Confirm value escalates — each section more compelling than the last. Write the body first. **Write the hook last** — you can't sell a script that doesn't exist yet.

### Pass 3 — The Writer (Drafting)
Write the full narration. Follow the voice rules in `VOICE.md`. Every sentence should make the next one feel worth hearing. No filler. No padding. No "in this video we will..."

### Pass 4 — The Wizard (Retention Edit)
Read the full script aloud. Cut anything you wouldn't say in conversation. Check every section transition has a mini-hook. Verify curiosity gaps aren't closed too early. Confirm value escalates throughout. Run the final quality check below.

---

## Script Specifications

| Spec | Requirement |
|---|---|
| Length | 1,900–2,100 words (~11–12 min at the 170 wpm TTS ceiling — see STRUCTURE.md) |
| Format | Pure narration — no visual cues, no stage directions, no timestamps |
| Tone | Storytelling-led, conversational, punchy |
| Monkey theme | Light — 1–2 moments max, never forced |
| Geography | 100% UK — products, examples, legislation, currency |
| Output format | Labelled sections, clean delivery, ready to paste into pipeline |

---

## Final Quality Check — Clear All 9 Before Delivering

- [ ] **Grand Payoff identified** — there's one unmissable moment the whole script builds toward
- [ ] **Hook written last** — and it makes you want to keep reading immediately
- [ ] **No slow open** — zero warm-up lines, zero "welcome back", starts with impact
- [ ] **Value escalates** — each section is more compelling than the one before it
- [ ] **Every section ends with a mini-hook** — the viewer is always pulled forward
- [ ] **Curiosity gaps** — at least 2 open loops planted and paid off across the script
- [ ] **UK-first** — no American terms, products, or references
- [ ] **Word count 1,900–2,100** — not under, not over
- [ ] **Scene format** — one visual beat per scene; word count varies 5–29 words (no fixed target); numbered items (One:, Two:, Three:, Option one: etc.) always start a new scene; short sentences sharing the same visual moment may be grouped

---

## Delivery

**Scene format — non-negotiable:**

One visual beat = one scene. Word count varies 5–29 words — there is **no fixed target**. Write the narration naturally, then split at visual beat boundaries. Short consecutive sentences that belong to the same visual moment can be grouped on one scene line. Never split a scene mid-thought just to hit a word count.

**Numbered-item exception:** Any sentence beginning with `One:`, `Two:`, `Three:`, `Four:`, `Five:`, `Option one:`, `Option two:`, `Option three:`, `Option four:`, `Option five:` (any case) **always starts a new scene**, regardless of the current word count.

**How to apply:**
- Write the narration naturally first
- Then split into scenes: accumulate sentences until ~20 words, never exceeding 29
- Apply the numbered-item exception throughout
- Scene count will typically be 80–120 scenes for a 1,900–2,100 word script

**Important — narration scenes = images (1:1):**
Each narration scene gets exactly one image prompt at Stage 6. Stage 6 no longer groups or re-splits — it maps 1:1 to whatever scene boundaries are in the clean script. The scene boundaries you set here are the visual boundaries for the whole video. Get them right at script stage.

Then automatically:

1. **Save the structured script** to Google Drive in the run's project folder as `02-narration-script-structured.txt` — full script with a metadata header block at the top (`# Title`, `# Date`, `# Word count`, `# Scene count`), section labels ([HOOK], [THE PROBLEM], etc.) as headers, and CONSECUTIVE scene numbers (1, 2, 3 … straight through to the end — never section-based numbers like 3.12 or 4.5). Each scene = one sentence (or merged block). Blank line between each scene.

2. **Save the clean narration file** to the same Google Drive folder as `03-narration-script-clean.txt` — spoken words only, no scene numbers, no headers, no section labels. One sentence (or merged block) per line with a blank line between each. This is the file used by the TTS tool, image prompt generator, and aeneas forced alignment — it must be sentence-level, never multi-sentence blocks.

3. Once both files are saved, confirm with the Drive links and ask:
*"Stage 3 complete. Structured script and clean narration saved to Drive. Word count: [X]. Scene count: [X]. Want me to punch up any section, or shall we move to Stage 4 (voiceover)?"*

**Wait for Sham's explicit approval before proceeding to Stage 4.**

---

*Voice & tone: `references/VOICE.md` · Structure & pacing: `references/STRUCTURE.md` · Retention science: `references/RETENTION.md`*

---

## ⚠️ Binding guardrails — these override anything above

**The title is already LOCKED before you start** (Stage 2 packaging gate, 16 Dec 2026). Read it
from `07-thumbnail-prompt.txt` / the approved title in the episode folder and **write the script to
deliver exactly that promise** — the hook especially. Never silently drift from the locked title;
if the script wants a different angle, say so and get the title changed deliberately.

Extract the competitor transcript FIRST and save it as `00-source-transcript-[channel]-original.txt` —
this is **mandatory, not optional**. Writing from scratch when a proven source exists is a process failure.
**Wealth Logic is the source channel** — adapt their proven video, UK-twisted.
Output `02-narration-script-structured.txt` and `03-narration-script-clean.txt` (1,900–2,100 words).
**Verify the clean-script paragraph count equals the structured scene count before finishing** — a mismatch
cascades into broken timing at Stage 5.
Characters come from the fixed roster only (Emma, Tom, Sarah, James, Aisha), never a new one.
**Count is set by format — 2 for a comparison (HARD max), up to 4 for a ranking, 0–1 for an
explainer; hard ceiling 4.** Full rule in `references/CHARACTERS.md` → Selection Rules.
**Never Emma + Sarah in the same episode** until Sarah's reference is redrawn.
The spoken subscribe CTA and sign-off are mandatory — each outro line is its own scene.

**⏱️ FIRST 60 SECONDS (BINDING, 31 Dec 2026 — Studio retention):** named person + a number in the first 15s; NO agenda/"you will find out" section (salary lost ~20% of viewers on exactly that, 0:50–1:15); one statistic per scene until 2:00. Overrides the source structure for the opening only. See CLAUDE.md → Script.

**SIGN-OFF (Sham, 31 Dec 2026):** the final scene is the channel sign-off — "This is Monkey Finance, see you in the next one." Spoken only; never on canvas. See CLAUDE.md → Script.
