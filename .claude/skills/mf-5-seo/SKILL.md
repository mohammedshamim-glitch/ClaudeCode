---
name: mf-5-seo
description: >
  World-class YouTube SEO + Thumbnail skill for the Monkey Finance channel.
  Produces a complete click-optimisation package: SEO-engineered title, full video
  description, tags, hashtags, chapter timestamps, and a detailed AI image generation
  prompt for a high-CTR thumbnail — all tuned for the UK personal finance audience.
  Automatically saves the complete SEO package to Google Drive and displays it for
  immediate copy-paste use in YouTube Studio.
  Use this skill whenever Sham asks for SEO, a title, a description, tags, a thumbnail
  brief, a thumbnail prompt, "make it clickable", "optimise this for YouTube", "write
  the metadata", "generate a thumbnail prompt", or any combination of the above.
  Always use this skill before writing YouTube metadata or thumbnail directions —
  never guess, never wing it. A great video nobody clicks is a wasted video.
---

# 🎯 Monkey Finance — SEO & Thumbnail Skill

One principle above all others: **the best video in the world is worthless if nobody clicks it.**

This skill produces a complete click-optimisation package for every Monkey Finance video — engineered to win the impression, earn the click, and signal quality to the YouTube algorithm.

---

## What This Skill Produces

Every run outputs a complete **Click Package** containing:

| Output | What it is |
|---|---|
| **Title (Primary)** | SEO-engineered, CTR-optimised, under 60 chars |
| **Title (Alt A & B)** | Two A/B test variants with different emotional hooks |
| **Description** | 300–500 words, front-loaded, keyword-rich, human-first |
| **Tags** | 10–12 researched tags, broad to specific |
| **Hashtags** | 3–5 targeted hashtags for the description |
| **Chapters** | Timestamped sections for watch time and search visibility |
| **Upload timing** | Best day and time to publish for maximum launch-window impact |
| **Pinned comment** | Ready-to-post comment — paste within 60 minutes of going live |
| **Community post** | 3–4 sentence YouTube Community post — hook + teaser + video link placeholder + question. Post in Studio → Community on publish day. |
| **Caption note** | YouTube auto-generates captions — no SRT needed. Language set to en-GB on upload. |
| **Thumbnail Brief** | Visual concept, emotional trigger, layout direction |
| **AI Image Prompt** | Ready-to-paste Grok/Midjourney prompt for the thumbnail |

---

## Reference Files — Read All Three Before Starting

| File | What it covers |
|---|---|
| `references/SEO.md` | Title engineering, description architecture, tags, hashtags, chapters |
| `references/THUMBNAIL.md` | CTR psychology, visual hierarchy, Monkey Finance design system, brief format |
| `references/PROMPTS.md` | AI image generation prompt templates and formulas for Grok |

---

## When to Run This Skill — Pipeline Position

**⚠️ THIS SKILL RUNS TWICE (Sham, 16 Dec 2026). Packaging comes BEFORE the script.**

| Run | When | Produces |
|---|---|---|
| **1 — Stage 2, the PACKAGING GATE** | straight after the topic is picked, **before a word of script** | **title variants + the thumbnail brief + `07-thumbnail-prompt.txt`** |
| **2 — Stage 5** | alongside aeneas timings, before assembly | description, tags, hashtags, **chapters**, pinned comment, community post → `06-seo-metadata.txt` |

**Run 1 is a kill gate.** If no title and thumbnail worth clicking can be written for this
topic, say so and drop the topic — that costs one conversation instead of 2,000 words, 120
images and a 12-minute render. Nothing proceeds to Stage 3 until Sham approves the title.

**Why packaging leads:** our own analytics say retention is a STRENGTH and **distribution is
the bottleneck** — so the thing that gates distribution should gate the episode. Doctrine 3
also makes the title the exact-match search phrase, so locking it first means the script is
written to deliver *that* promise rather than being retrofitted to it. (On the salary episode
the title changed after the thumbnail was made, and the thumbnail ended up repeating the title
instead of adding a hook — exactly what this ordering prevents.)

*Honest caveat, state it once: at 15 subs and 6–47 views per long-form, CTR cannot be measured.
This gate is discipline and judgement, not a measurable test.*

**Why the rest stays at Stage 5:**
- Chapter timestamps must come from the REAL `audio_timings_new.csv` — never estimated
- Description and tags read better against the finished script
- Everything still ships in one upload session, thumbnail included — no Studio step

The full pipeline: 1 Trend → **2 Packaging gate (run 1)** → 3 Script → 4 Image prompts →
4 TTS → 5 timings + metadata (run 2) → 6 assembly → 7 upload.

---

## Input

This skill works from any of:
- A completed script + `audio_timings_new.csv` (best — exact timestamps available)
- A completed script only (chapters estimated from word counts — less accurate)
- A content brief from the trend report
- A topic title + key talking points
- A topic title only (skill infers the rest — confirm angle before proceeding)

---

## Process

**Step 1 — Read ONLY what this run needs (token rule, overrides "read everything")**
- **Run 1 (packaging gate):** `THUMBNAIL.md` + `PROMPTS.md`. Skip `SEO.md` except the title section.
- **Run 2 (Stage 5):** `SEO.md` only — and `grep` it for the description template, tag pyramid and
  chapter rules rather than reading all 371 lines. Never open `THUMBNAIL.md`/`PROMPTS.md` on run 2;
  the thumbnail is already done.
- **Before writing `06-seo-metadata.txt`, read the LAST shipped episode's copy first** and match its
  format exactly. It is `[SECTION]` bracket style because that is what `parse_seo_metadata()` in
  `upload_youtube.py` reliably parses — `====` headers silently return an empty title and turn the
  research notes into tags. Checking first costs one small read; getting it wrong costs a full rewrite.

**Step 2 — Identify the video's core promise**
One sentence: what does the viewer get from watching this? This becomes the spine of both the title and thumbnail.

**Step 3 — Determine the emotional trigger**
Choose the dominant emotion for this video's packaging:

| Trigger | When to use | Title/thumbnail signal |
|---|---|---|
| 😨 Fear / Warning | Tax changes, rule changes, risks | "Warning", "Cost you", "Before it's too late" |
| 🤑 Aspiration | Investing, growing wealth, savings wins | "How to", number-based gains, upward visuals |
| 😮 Shock / Surprise | Counterintuitive insights, surprising stats | Bold stat, "Nobody tells you", "The truth about" |
| 🧐 Curiosity | Gap-based topics, hidden rules | "The secret", "Why most people", question format |
| 😅 Relief / Urgency | Deadlines, windows closing, easy fixes | "Before [date]", "Still time to", "Here's what to do" |

**Step 4 — Engineer the title** (see `SEO.md`)

**Step 5 — Write the description** (see `SEO.md`)

**Step 6 — Pull competitor tags via YouTube Data API, then generate tags, hashtags, chapters**

Before writing the tag list, use the YouTube Data API to extract hidden tags from the top 3–5 competitor videos on the same topic. yt-dlp is SSL-blocked on this server — always use the API instead:

```
GET https://www.googleapis.com/youtube/v3/videos?part=snippet&id=VIDEO_ID
Authorization: Bearer {youtube_access_token}
→ Extract: tags array, description, view count from snippet
```

Use a YouTube Data API search first to find the video IDs:
```
GET https://www.googleapis.com/youtube/v3/search?part=snippet&q=QUERY&type=video
Authorization: Bearer {youtube_access_token}
```

Use the competitor tags to:
- Identify the terms that top-performing videos rank for
- Include the strongest ones in our tag list where relevant
- Spot gaps — tags they're not using that we should own

Then generate tags, hashtags, and chapters per `SEO.md`. Tag list should blend competitor-validated terms with channel-specific long-tails.

**Step 7 — Build the thumbnail brief and AI prompt** (see `THUMBNAIL.md` and `PROMPTS.md`)

**Step 8 — Deliver the full Click Package** 

Output the complete Click Package in clean, labelled sections. Then automatically:

> **Description link rule — non-negotiable:**
> Every description must end with the Monkey See Money subscribe link:
> `Subscribe: https://www.youtube.com/@MonkeySeeMoney`
> Never copy subscribe links from competitor videos. Never include any external channel links. Only the Monkey See Money channel URL goes in the description.

> **Trading 212 referral block — MANDATORY in every LONG-FORM description (standing rule, Sham 22 Oct 2026):**
> Every long-form episode description must include this exact block, placed just before the "Not financial advice" line (and before the subscribe link):
> ```
> 👉 Want to start? I use Trading 212 — it offers both a Cash ISA and a Stocks & Shares ISA with no account fee, so more of your money keeps compounding. Sign up with my link and we both get a free fractional share (worth up to £100) when you deposit at least £1: https://www.trading212.com/invite/4DuUBHsi26P
> (Referral link — if you sign up I may receive a free share, at no extra cost to you.)
> ```
> This is Sham's own referral link. Keep the referral-disclosure line — it's required by YouTube/ASA. Shorts do NOT get this block (long-form only). If Sham ever supplies a branded Bitly short link, swap the raw invite URL for it.

1. **Save the SEO package** to Google Drive in the run's project folder as `06-seo-metadata.txt` — title variants, description, tags, hashtags, chapters, pinned comment, community post draft, thumbnail brief, and AI thumbnail prompt. Community post goes under a `COMMUNITY POST` section — 3–4 sentences, hook + teaser + `[video URL]` placeholder + engagement question.

2. **Save the thumbnail prompt alone** as `07-thumbnail-prompt.txt` — the AI image generation prompt only, nothing else. No labels, no headers, no brief. Just the raw prompt text ready to paste directly into Grok.

3. **Thumbnail naming reminder**: When Sham saves the generated thumbnail to Drive, it must be named `thumbnail` in the episode folder. `upload_youtube.py` finds it by that name and uploads it automatically alongside the video.

4. **Display the package** on-screen in copy-paste ready format for immediate use in YouTube Studio and Grok.

5. Once saved, confirm with the Drive links and ask: *"SEO package complete. `06-seo-metadata.txt` and `07-thumbnail-prompt.txt` saved to Drive. Have you saved the thumbnail to Drive as 'thumbnail'? Once ready, we can upload everything in one go."*

---

## Quality Standards

Before delivering, verify:
- [ ] Primary keyword appears in title within first 40 characters
- [ ] Title is under 60 characters
- [ ] Title passes the "would I click this?" test at a glance
- [ ] Description first 2 lines work as a standalone hook (no "Show More" required)
- [ ] Description naturally uses primary + secondary keywords without stuffing
- [ ] Tags move from broad → specific → long-tail
- [ ] **Thumbnail style is v4 — PACKED-WHITE Wealth Logic layout (DEFAULT since 15 Dec 2026; supersedes the v3 dark rule on the next line).** Pure white background but the frame PACKED edge to edge with no large bare areas; MASSIVE black condensed caps filling the top ~45% with the punch line WHITE inside a solid RED box; Monkey floor-to-ceiling down one third, whole head in frame; a LABELLED bottom band on dark navy plates (unlabelled silhouettes communicate nothing — this is what our thumbnails kept missing); ONE thick curved red arrow; Union Jack + pale landmark silhouette; label plates carry words/percentages only, the single £ figure goes in the red box; £-only. Generate with `gen_images_api.py --thumbnail` (packed-white is now the default; `--dark` opts into v3). READ EVERY RENDERED WORD before shipping — Pro drops small words. Live thumbnail must be the Drive file named exactly `thumbnail`; others are `thumbnail-variant-…`.
- [ ] *(superseded)* **Thumbnail style is v3 — DARK full-bleed, white + red text** (see `references/PROMPTS.md`; supersedes the v2 "white-is-fine" wording). Background is a FULL-BLEED single DARK/saturated colour (deep navy, charcoal, teal, maroon, purple) — **NEVER white** (white thumbnails vanish against YouTube's white feed; PROVEN CTR killer at 1.3–2.7%, fixed 26 Nov 2026). Text is TWO short stacked lines of bold condensed caps, both in solid WHITE (setup) with the punch line in WHITE inside a solid RED box — NOT black (black is invisible on a dark background). The green-suit monkey must appear BIG (close-up head-and-shoulders, ~40–45% of frame) with an exaggerated expression matched to the video. One small £ visual only, £-only. If the AI prompt still says "white background", "black text", or a small/centred monkey, rewrite it before saving.
- [ ] Monkey has a specific expression AND a specific body action (never just standing) — both must be stated explicitly in the prompt
- [ ] Monkey is reacting TO the content (pointing at a stat, jaw dropped at a number, looking between two options) — not posing beside it
- [ ] Thumbnail brief and AI prompt are specific enough to produce a distinctive, clickable image
- [ ] All 3 title variants use different emotional hooks — not just word swaps
- [ ] Everything is UK-first — no American products, platforms, or terminology
- [ ] **Description contains `https://www.youtube.com/@MonkeySeeMoney`** — the channel subscribe link must be present in every description, no exceptions
- [ ] **No competitor channel links** — never copy subscribe links or URLs from reference videos into the description. Strip them out before saving.

---

*SEO architecture: `references/SEO.md` · Thumbnail design: `references/THUMBNAIL.md` · AI prompt formulas: `references/PROMPTS.md`*

---

## ⚠️ Binding guardrails — these override anything above

**DESCRIPTION LENGTH: target ~1,000-1,500 chars INCLUDING appended chapters, 1,800 hard ceiling (tightened by Sham 30 Dec 2026; was 1,800-2,500).** One-line hook (exact phrase first), 3 bullets, 1-line caveat, 1 watch-next link, ~8 chapters, then the fixed T212/disclosure/subscribe lines. YouTube's 5,000 limit is NOT the target. Keyword-first line 1, a 2-3 line hook that lands before "Show more", headline numbers, 4-6 bullets max, caveat, links, T212, disclosure. Cut anything that re-tells the video or repeats figures. Report the character count.
Take chapter timestamps from the REAL `audio_timings_new.csv`, never estimated.
**The `[CHAPTERS]` section ALWAYS starts with a literal `Chapters:` line, then the timestamps**
(Sham, 17 Dec 2026 — "keep the format consistent for all descriptions"). `upload_youtube.py`
appends that whole section verbatim to the end of the description, so without it the viewer sees
a bare list of times under the disclaimer with no heading. YouTube still detects the chapters
either way — this is for the human reading the description.
Put the exact-match search phrase in the first 40 characters of the title **and** as the first words of
description line 1 (Doctrine 3). Read the finished title back literally and check it describes a real thing —
never bolt "UK" onto a non-UK asset.
Include the Trading 212 referral block + disclosure line — **long-form only, never Shorts**.
Never spoil the verdict on a comparison thumbnail. Read every rendered word before shipping.
**Ask whether a Short is wanted BEFORE building the Short assets.**
Verify the file parses with `upload_youtube.py` before finishing.
