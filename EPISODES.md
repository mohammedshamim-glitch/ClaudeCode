# Monkey Finance — Episode History

Per-episode Drive folder IDs, YouTube IDs and full build status. Split out of
`CLAUDE.md` on 16 Dec 2026 — it was 36 KB of the 137 KB that loaded on every
session, and it is only needed when working on, resuming or auditing a
specific episode.

**Read this file when:** resuming a parked episode, checking what a previous
episode did, or looking up an episode's folder/video ID. Not needed for a
fresh episode.

**Live infrastructure folder IDs stay in `CLAUDE.md`** (root, Character
References, Completed archive) — they are needed every session.

## 2027-01-09 — How The Rich Use Debt UK (Sat 9 Jan slot)

- **Folder:** `1xNTOdVq0YDcTXLexGwN6QkhHz7DW6tew`
- **Stage 1 DONE (29 Dec), topic approved by Sham.**
  Source: Wealth Logic `rCHYttyvaw8` "6 Ways Rich People Make Money With Debt" — 343,984 views
  = **30.0x their median** (11,483 across 245 videos). They revisited the subject with
  `oXzx2nH3vxo` at 205,321 (17.9x), so it is proven twice on their channel.
  Demand (vidIQ GB): "how the rich use debt" 28,482/mo **+113.9%**, competition 49;
  "good debt vs bad debt" 28,663/mo +50.8%.
- **Rejected on data:** hybrid-after-10-years (19.5x but GB demand ~0, car-shopping intent from
  IN/PK) and BONDS (their #1 at 67.6x, but "bonds explained uk", "uk government bonds" and
  "how to buy gilts" are all under 750/mo; generic "bonds" is competition 60 and unwinnable at
  16 subs; COMPETITORS.md also shows they copied it from Lock Stock, who did 3.2M first).
- ⚠️ **Honest deviation flagged to Sham:** the search phrase is NOT UK-specific, which bends
  Doctrine 2. Accepted because 80% of our audience is non-UK, but it is a deviation.
- ⚠️ **Capacity risk:** second episode in 8 days, ~130 Flow images by hand, Gemini API out of credit.
- **TITLE (Sham, 30 Dec):** he first chose Wealth Logic's exact title, then switched to the
  recommendation: **"How The Rich Use Debt — 6 Ways (UK)"** — their listicle promise, opening on
  the phrase 28,482 people a month actually search. Their own title "6 Ways Rich People Make Money
  With Debt" is NOT a searched phrase ("rich people debt" is under 750/mo); it works for them
  because they get Browse traffic and we get none.
- ⚠️ **ENVIRONMENT FAULT HIT HERE — small text files were silently not persisting.** `open(...,'w')`
  and `cat > f` reported success, then the file was gone; `os.path.exists` returned True in the
  parent while a subprocess got FileNotFoundError on the same path. `sync` after writing, or
  `printf '%s' "$VAR" > f; sync; sleep 1`, makes it stick. **Do not pass `/dev/stdin` to
  `gen_images_api.py`** — it reads the prompt file TWICE (`parse_prompts()` then a plain `open()`),
  so a pipe is consumed by the first read and the model silently receives an EMPTY prompt and
  invents an unrelated thumbnail. Two Pro generations were wasted proving this.
- **Stage 2 in progress.** `00-source-thumbnail-wealth-logic.jpg` = `1M6OXMDwRqOGq97SWsLKFiNCBccppcWKi`.
  **The source thumbnail DIFFERS from our v4 standard** — reported, not silently followed:
  (1) title sits in a BLACK TOP BAR in white caps, with no red box anywhere;
  (2) there is NO host figure, only a suited hand dropping a coin;
  (3) THREE curved red arrows, not one.
  Its strength is a left-to-right labelled chain (LOAN -> house -> shop -> bank, captioned
  BORROW / CONTROL / CASH OUT), which satisfies our "two thirds must carry real words" rule.

## 2027-01-06 — Average Savings By Age UK (Wed slot) — STAGE 2 DONE

- **Folder:** `1NELZtfaXiiIDyaHfFPlKNFYrTXoZEyLC` — `2026-12-29 — Average Savings By Age UK`
- **Title (approved):** `Average Savings By Age UK — Are You Behind?` — search phrase in the first 25 chars.
  Deliberately NOT "How Do You Compare?", which is word-for-word the salary episode 12 days earlier.
- **Stage 1 evidence:** "average savings by age uk" 3,813/mo at competition 24; head term "savings by
  age" 64,470/mo and **+58.3%**, GB 15%. Beat Premium Bonds (3,672/mo, competition 42, head term
  **-73.2%**, Martin Lewis at 163k). Ranking format is our own best long-form (salary 357 views).
- **Topics RULED OUT — already cloned in the UK:** Wealth Logic's Toyota Hybrid After 10 Years
  (207,723) was taken by UK Finance Simplified on 27 Dec → **18,330 views in 2 days**; Tesla After
  8 Years taken by British Finance with Jack on 13 Dec → 23,506. The clone farm localises their hits
  within ~5 days, so any US-generic subject is a race we lose. **Our edge is UK-only subjects.**
- **SOURCE VIDEO:** `A3SnyjiuMLE` "How Wealthy Are You Compared to Most?" (149,947, 13x) — the wealth
  ranking, not the salary one. ⚠️ **Layout comes from the SALARY thumbnail (`2Bq_--kHwuM`, 748k, 65x)
  instead**, because the wealth video's own thumbnail is a 4-tier pyramid of unlabelled clip-art that
  breaks our subject-density rule and performs 5x worse. Sham compared both and chose the salary layout.
  Source image saved as `00-source-thumbnail-wealth-logic.jpg`.
- **FLAG: Sham reinstated the Union Jack (29 Dec)**, reversing his own 24 Dec ⛔ NO FLAG rule. He was
  told it reverses that rule and chose it anyway. `PROMPTS.md` still bans it — **resolve before the
  next thumbnail** rather than leaving the contradiction.
- **✅ SHAM CHOSE v1 AS THE LIVE THUMBNAIL (29 Dec).** It is now the file named exactly `thumbnail`;
  v3 was demoted to `thumbnail-variant-c-no-silhouette.jpg` and `07-thumbnail-prompt.txt` was restored
  to the prompt that actually produced v1. He was shown that v1 breaks two of his own 24 Dec rules —
  the Parliament silhouette passes behind "BRITS" (no-overlap) and Monkey's head is ~34% of frame
  height (ceiling is 25%) — and chose it anyway on taste. **Do not "fix" it.** Note v1's stack heights
  are factually correct, so nothing misleading ships. ⚠️ **Two 24 Dec hard rules are now overridden by
  Sham's own later choices (flag, overlap). `PROMPTS.md` contradicts the live thumbnail on both —
  settle it before the next episode's Stage 2 instead of leaving a doc that the shipped work disproves.**
- **Thumbnail took 3 rolls** (~pennies): v1 had the Parliament silhouette running behind "BRITS"
  (breaks the no-overlap rule) and Monkey's head at ~34% frame height; v2 fixed both but flattened the
  55+ stack, which is factually wrong (£33,420 vs £13,379). v3 is live as `thumbnail`; the other two
  are `thumbnail-variant-a/b`. **Lesson: state relative heights numerically in the prompt** — "rising
  left to right" is not enough when the real data is not a clean staircase.
- **DATA (Finder/Censuswide, 2,000 GB adults, 12-14 Jan 2026):** 18-24 £2,699 · 25-34 £11,023 ·
  35-44 £13,379 · 45-54 **£12,452 (DIPS)** · 55+ £33,420. All-adult mean £19,214; 16% have nothing.
  The 45-54 dip is the hook. ⚠️ GB not UK, and a survey not ONS — ONS WAS (2020-22) gives a £10,400
  median household financial wealth on a different definition. **Verify and state the definition in
  the script.**
- **✅ STAGE 3 DONE (29 Dec).** `02-narration-script-structured.txt` + `03-narration-script-clean.txt`:
  **2,008 words, 130 scenes**, clean-script paragraphs == structured scene count == 130 (gate clear).
  Longest scene 25 words, shortest 7. Source transcript saved (2,967 words).
- ⚠️ **ONE NAMED CHARACTER, NOT FOUR — the source forced this and it overrode the plan.** The brief
  said 4 characters (Tom/Emma/James/Aisha as age waypoints). The transcript says in its own words
  *"we're going to follow one person's numbers the entire way through"* — Tyler, 34, carried from hook
  to final scenario. The 24 Dec source-fidelity rule binds on **how many people it follows**, so the
  script follows **Emma, 38** alone. This also agrees with doctrine's "single journey gets 0 or 1".
  **Sham was told the plan changed and why.**
- **Their beats, kept in order:** hook question → it is one number, not income → promise to walk the
  whole ladder → introduce the one person → define the metric → climb the tiers → **THE AGE REVEAL**
  (their mid-video twist) → re-rank the person honestly → three scenarios → callback → CTA.
  Our equivalent of their "age reveal" is **the mean is not the typical** (£19,214 average vs 43% of
  Emma's band holding ≤£1,000), because age IS our whole subject and could not also be the twist.
- **Every figure audited in-session:** £13,379−£12,452=£927 ✓ · £33,420−£27,949=£5,471 ✓ ·
  £13,379−£9,400=£3,979 ✓ · £150/mo = £34.62/wk ✓ · scenario 1 £9,400 → £6,994 real at 3% ✓ ·
  scenario 2 £36,101 = 2.90× band ✓ · scenario 3 £75,209 = 6.04× band ✓. No $/€, no US terms.
- **Added beyond the source:** a "where the money should actually sit" section (easy-access → Cash ISA
  → Premium Bonds, in that order) — UK-only product value the US original cannot have.
- ⚠️ **130 images is the most of any episode** (solar 128, retirement 116). Already merged 13 short
  scenes to get down from 142. Flag the Flow capacity cost at Stage 4.
- **✅ STAGE 4 DONE (29 Dec).** `04-image-prompts.txt` (130 prompts, 1:1, numbered 1-130 contiguous)
  + `00b-character-references.txt`. **Monkey 102/130 = 78%** (inside the 60-80% band — first build
  came out at 84% and seven pure-stat reveals were made character-free to bring it down).
  **Emma 22/130**, and every narration scene that names her has her in frame (checked by script).
- **Verified before handoff:** mandatory opener on all 130 ✓ · closing line on all 130 ✓ · no $ or €
  ✓ · no suit colour ✓ · no channel branding ✓ · **policy sweep CLEAN** after rewording two hits
  ("aimed at" → "indicating", "Monkey tears the report card" → "drops the report card into a bin").
  Both were harmless in context; reworded anyway because a keyword filter does not read context.
- **Children handled as labelled icons, never figures** — scene 40 is three cost cards
  (MORTGAGE/FAMILY/NURSERY FEES) and scene 48 is three price tags (UNIVERSITY/DRIVING LESSONS/FIRST
  CAR) with 'x3', so the teenager-cost beat lands with no child drawn anywhere.
- **💬 TWO LINKED RULE CHANGES (29 Dec), both from Sham:**
  1. The character links must be posted as **plain text in the chat every time image prompts are
     created** — he taps them from his phone. He asked three times before it was written down.
  2. The links must **NOT** go in `04-image-prompts.txt` at all. **Flow cannot reach Google Drive**,
     and he uploads the reference images to Flow by hand, so a Drive URL in the pasted file is dead
     text that can only confuse the model. The 27 Dec Flow-header rule that put them there is
     RETIRED. The file keeps the character names, scene counts and written descriptions — the
     description is what Flow actually obeys when image and text disagree.
  `04-image-prompts.txt` was rebuilt without the links and re-uploaded over the same file id.
- **(superseded note kept for history):** the character links must ALSO be posted as plain text in the chat
  every time image prompts are created — not only in the file. Sham asked three times before it was
  written down; the 27 Dec note covered the Flow header only, which is why it kept coming back.
  Added to `CLAUDE.md` and `mf-3-images/SKILL.md`.
- **Character links are in the Flow header** with the counts corrected to the real 102/22 (the first
  draft header carried placeholder counts of 84 and 33 — check these match before every handoff).
- ⚠️ **130 images is the largest batch yet** (solar 128, retirement 116). Flagged to Sham.
- **✅ STAGE 5 DONE (29 Dec).** `narration.mp3` — all 14 chunks generated in one run, **no quota hit**.
  **11m 53s / 2,008 words / 168.9 wpm absolute** (target 165-171, ceiling 170 — in band).
  Pace-lock slowed 9 of 14 chunks to 170; the fastest raw chunk was 193 wpm (chunk 13).
  https://drive.google.com/file/d/1Q1mSvRC_pmzxcHkbEIrrgeDSH8olRJZK/view
  Chunk WAVs preserved in `tts_chunks/` — do NOT delete until the episode is assembled and uploaded.
- **🐒 MONKEY BAND NARROWED TO 60-70% (Sham, 29 Dec)** after he saw this episode at 78% and asked why.
  70% is now a CEILING not a target, and "if in doubt LEAVE HIM OUT" replaces "if in doubt include".
  Changed in `CLAUDE.md`, `mf-3-images/SKILL.md` and `VISUAL-RULES.md`. **Applies from the NEXT
  episode** — this one stays at 78%, offered to Sham as a cheap rework and he did not take it up.
- **🧹 ALSO SETTLED 29 Dec:** `04-image-prompts.txt` carries **no character section at all** — no Drive
  links, no reference block, no descriptions. Sham uploads the references to Flow by hand and Flow
  cannot reach Drive. The links go to him **in the chat** every time the prompts are made.
- **✅ STAGE 6 DONE (29 Dec).** `audio_timings_new.csv` + `06-seo-metadata.txt`.
  **aeneas REAL forced alignment: 130 rows, total 713.08s vs audio 713.16s — 0.08s drift.**
  **Three-way gate CLEAR: 130 CSV rows == 130 clean paragraphs == 130 image prompts.**
  Scene durations 1.88s-9.92s. Run as `/usr/bin/python3.11 generate_timings.py <folder>`.
  CSV: https://drive.google.com/file/d/1qMmUR4MGHuNCnaBcjI1xhuDt4EwIFvAF/view
- **15 chapters from the REAL timings** (never word counts): 0:00, 0:50, 1:21, 2:08, 2:43, 3:22,
  3:56, 4:49, 5:44, 6:55, 8:09, 8:59, 9:35, 10:12, 11:00. A 16th at scene 102 (9:06) was dropped —
  it sat only 7s after the 8:59 chapter, under YouTube's 10s minimum.
- ⚠️ **CAUGHT BEFORE UPLOAD: the description came out at 5,104 chars, over YouTube's 5,000 limit.**
  Trimmed the redundant "three paths in full" paragraph to **4,943**. **Verified by actually running
  `parse_seo_metadata()` from `upload_youtube.py` over the file** — title, 12 tags, T212 block,
  subscribe link and the `Chapters:` line all parse. **Add the length check to every Stage 6**: the
  upload script appends the chapters section to the description, so the file can look fine and still
  bust the limit. Nothing in the pipeline was checking this before.
- **Watch-next ids verified against the live uploads playlist**, not guessed: ELNNdlxXkyY (356 views,
  our best long-form) and lB5opl7lE_w (Cash ISA vs S&S ISA).
- **✅ STAGE 7 + 8 DONE (29 Dec). SHIPPED.**
  MP4 11m53s, 1920x1080, 31MB, 2,009 karaoke events.
  https://drive.google.com/file/d/15QPVsluuzYlNqJK3cTTj4xHUC6iHulwl/view
  **Frame-verified at 0:55, 6:35 and 11:40** — Emma on-model (the reference image alone held her
  identity with no written description in the prompts file), right images in the right places,
  subtitles in sync.
  **YouTube `0vTEAYdeiY4` — scheduled Wednesday 6 January 2027, 16:00 GMT.** Channel gate returned
  "Monkey See Money". Both playlists inserted OK (The Real Math + Investing, ISAs & Pensions).
  Thumbnail compressed to 206KB and uploaded. Studio: https://studio.youtube.com/video/0vTEAYdeiY4/edit
- ⚠️ **DESCRIPTION WAS TOO LONG AND SHAM CAUGHT IT** — written to 5,104, trimmed to 4,943 against
  YouTube's limit, and he still called it "way too long". Cut to **2,806** before upload. New binding
  rule in `CLAUDE.md` + `mf-5-seo`: **target 1,800-2,500 chars, 3,000 hard ceiling, print the count**.
  The retirement episode shipped just as bloated; the limit was being treated as the target.
- **NO SHORT (Sham, 29 Dec)** — third episode running without one. Short assets not built.
- **NEXT:** Sham generates the 130 images in Flow, uploads them to an `images/` subfolder, then
  Stage 7 assembly (`create_video_kb.py <folder> --subs --crossfade`) and Stage 8 upload for
  **Wed 6 Jan 2027, 16:00 UK**. Everything else for this episode is DONE and in Drive. Pull the `A3SnyjiuMLE` transcript via Gemini first and follow its
  structure (source-fidelity rule). Ranking format → up to 4 named characters.

## Current state (16 Dec 2026)
- **⏳ IN FLIGHT — STAGE 2 (packaging gate), awaiting Sham's approval:**
  `2026-12-23 — Solar Panels UK vs No Solar — Who's Richer After 10 Years` →
  folder `1VupaCjR5PstfVx5YJbej3Mu8anzIG8XY`. **Created by the Wednesday kickoff
  (`trig_01NmJM7GJgyFiNsh8XonECFb`) at 08:16 on 23 Dec; topic approved by Sham the same
  morning.** Holds only `01-trend-report.md` (id `1kyFOtQ_GSCJS-TikcHCoY57Sq_lOsM_l`) and
  `07-thumbnail-prompt.txt` (id `1oj8h91sDTCzzlDVaKVCCm8vhY0PxQd6T`). **No thumbnail image
  generated, no title sign-off, no script.**
  Source: Wealth Logic `wkEIyR8bd90` "What Happens To Your Solar Panels After 10 Years?",
  305,958 views, 33× breakout. Title (vidIQ 95): *Solar Panels UK vs No Solar — Who's Richer
  After 10 Years?*
  ⚠️ **Three open risks flagged in the report itself, raised with Sham 23 Dec:**
  (a) the thumbnail's headline "WHO WASTED £10,000?" uses an **unverified** cost — real range
  is £6,500–£9,000 panels + £3,000–£5,000 battery, so verify before generating;
  (b) `COMPETITORS.md` records verbatim copies of this Wealth Logic solar video at
  **1,785 / 3,913 / 1,100 views** despite the 305k source — weaker signal than the breakout
  implies; (c) demand not cross-checked (Google Trends blocked); "solar panels uk" 18,715/mo
  is broad and not UK-intent, "are solar panels worth it uk" is under 750/mo.
  📌 **This entry was backfilled by hand on 23 Dec** — the kickoff wrote to Drive but made no
  commit and no EPISODES.md entry, so the next session was blind to the episode. See the
  scheduled-task handoff rule in `CLAUDE.md`.
- **SHIPPED 17 Dec 2026:** `2026-12-16 — UK House Prices vs Average Salary` →
  YT **`om5jt7uM9f8`**, scheduled **Wed 30 Dec 2026 16:00 UTC** (NOT 23 Dec — the
  automatic Wednesday slot collided with the salary episode's go-live, and this
  description cross-links that video, so it must be live first). In both
  The Real Math (UK) and Property, Cars & Tax (UK). Thumbnail = one-person version;
  `thumbnail-variant-couple` kept in the folder. Go-live comment task
  `trig_0155WcoYbaXvyywHvzkvv9n1` fires 30 Dec 16:10 UTC. Remaining manual step:
  **PIN the comment in Studio** once it posts. **Folder archived to Completed
  (`1cDd34RWgXFKzpLZ--d5JfUIocu5pZJGR`) on 17 Dec** — the folder id is unchanged.
  Sham's Flow export `Dec 16 - 16_23.zip` was trashed on 17 Dec once all 127
  images were confirmed uploaded individually (recoverable until ~16 Jan 2027);
  `images/` now holds exactly 127 files, all images.
- **Build record:** `2026-12-16 — UK House Prices vs Average Salary` →
  folder `11W-SzpgA45PWWaAkXoH9qNKoACtlXkfj`. UK adaptation of Wealth Logic
  `xRjVEdl9350` ("How Are Americans Affording $500,000 Homes on Average
  Salaries?", 262,740 views).
  **Title (locked, vidIQ 95/100):** *UK House Prices vs Average Salary — How Is
  Anyone Buying?*
  **Done:** packaging gate (title + `thumbnail`, £300K + SOLD board) · source
  transcript · script (2,099 words / 127 scenes) · 127 image prompts +
  `00b-character-references.txt` · `narration.mp3` · aeneas timings
  (`audio_timings_new.csv`, 127 rows, 825.48s vs 825.55s audio — gate PASS,
  127 rows == 127 scenes == 127 prompts) · `06-seo-metadata.txt`
  (`1GvqVrokEdQMmy8d2jvQbi_GzyvFpf1Mb`, 13 chapters off the real timings,
  12 tags, T212 block, validated against `parse_seo_metadata()`).
  · 127 Flow images (`1tDpVCZDNhmP_Yep-CAa389Jyp62KRSS6`, all 1344x756, no gaps)
  · assembled MP4 `1a-Yd1bAHy02Xl5131S60hAohXN7ZTrK5` (1920x1080, 30fps, 825.49s,
  34.4 MB, karaoke subs, crossfades; frame-verified at 0:05 / 7:30 / 13:43).
  **Not done:** upload (`--topic=property`).
  **NO SHORT** — Sham, 16 Dec. Stage 9 skipped. Third episode running without
  one; Shorts are 57–74% of all channel views, so long-form-only means the only
  proven reach engine is idle. Flagged once, his call.
  **Scheduling dependency:** the description links `ELNNdlxXkyY`, private until
  23 Dec 16:00Z. Schedule this episode after that or strip that line.
  **Characters:** Tom (single earner), James (two salaries), Emma (family money),
  Aisha (renter-investor). No Sarah.
  **Known deviations, both approved by Sham:** thumbnail says £300K while the
  script says £273,000 (ONS UK average; Lloyds Nov = £297,055) — *"that's
  absolutely fine, leave as is"*. Narration shipped at **152.6 wpm / 13:46**,
  below the 165–171 band — *"accept as is"*.
- **Last shipped:** `2026-12-14 — Average UK Salary 2026` → YT `ELNNdlxXkyY`,
  scheduled **Wed 23 Dec 2026 16:00Z**. Go-live comment task
  `trig_01E8rtYqgSKtYHz2vtMFAVvb` fires 23 Dec 16:10 UTC. Remaining manual
  step: **PIN the comment in Studio** once it posts.
- **Parked:** `2026-11-27 — S&P 500 vs Global Index` (Stages 1–6 done in
  Drive; 138 Flow images + assembly outstanding). Do not resume without asking.
- **Next episode:** topic not yet chosen.

## Outstanding manual Studio tasks
- PIN the go-live comment on `ELNNdlxXkyY` after 23 Dec 16:10 UTC.
- PIN the go-live comment on `om5jt7uM9f8` after 30 Dec 16:10 UTC.
- Backfill **Related video** on the EV (`G9HIE6Wy2RY`), Gold (`shuRaMnuEq8`),
  Annuity (`DKNmWm24kik`) and ISA (`RGBZtmd7Wz8`) Shorts.

## ⚠️ OUTSTANDING — needs Sham in the UI (added 24 Dec 2026)

**Two scheduled tasks cannot restore `token.json` and WILL fail silently.** Both have
`mcp_connections: []`. `update_trigger` cannot attach connectors, and `create_trigger`'s
`connectors` argument did **not** take from this session either (tried 24 Dec — the new task
still stored none). So this can only be fixed in the routines UI:

| Task | Fires | Add the Google Drive connector at |
|---|---|---|
| Housing go-live comment (`om5jt7uM9f8`) — now `trig_014RUPdobScPiDsHBwM7C9Tf` | 30 Dec 16:10 UTC | https://claude.ai/code/routines/trig_014RUPdobScPiDsHBwM7C9Tf |
| Weekly performance review `trig_01M7LBCSZNm994FEigiwH3Es` | Mondays 08:52 | https://claude.ai/code/routines/trig_01M7LBCSZNm994FEigiwH3Es |

**Proof this is real, not theoretical (23 Dec):** the salary go-live task
`trig_01E8rtYqgSKtYHz2vtMFAVvb` fired at 16:10:25 and finished at **16:10:37 — 12 seconds** —
and reported `SUCCEEDED`. The video was public with **zero comments**. The comment was posted
by hand from this session instead (`UgzlE_2pG-kWoSCuScF4AaABAg`). A `SUCCEEDED` status on these
tasks proves only that a session started and exited.

The old housing task `trig_0155WcoYbaXvyywHvzkvv9n1` was deleted on 24 Dec and replaced by
`trig_014RUPdobScPiDsHBwM7C9Tf`, whose prompt additionally checks for an existing comment
before posting and re-reads the thread afterwards to confirm the post landed.

**Also outstanding in Studio:** PIN the salary comment on `ELNNdlxXkyY`; set Related video on
Shorts `Qp_CvYDJamg` → `Q8jgqdQKTe8` (2,106 views, the channel's best funnel), plus
`G9HIE6Wy2RY` (668), `shuRaMnuEq8`, `DKNmWm24kik`, `RGBZtmd7Wz8`.

## Episode table

| Episode | Folder ID / status |
|---|---|
| S&P 500 vs Picking Your Own Stocks (53 scenes) | `1VSu4FuGUQhDxk6yC5HAjnze6YetAEecO` | YT: `s4dMYIyO-Ww` (published 10 May 2026) |
| S&P 500 All-Time High During War (51 scenes) | `1fFJnQTbnJ6hAKmD5sXDhVFdk77U_f52U` | YT: `TqMpgbq_6bA` (published 14 May 2026) |
| The Savings Tax Trap | `1lfFqd3FuqEXJx5DNMKP1YqnXTK1_W2dc` | YT: `3RaD5PQAI-s` (published 13 May 2026) |
| Car Finance — Leasing vs Buying: The Real Math (UK) | `1MFf07I2leM6_iyvB5bGXNyqRgYhv35SI` | YT: `AlBiKr1LkiE` (published 27 May 2026 as "PCP vs Buying a Car — The Real Maths") |
| Psychology of Gen X Money Habits UK | `1ziC-h6dbPrRtaGFUXS43lzIz4m_gpzrN` | YT: `PgmEjmZr7Og` (published 3 Jun 2026 as "Why Gen X Are Weirdly Good With Money") |
| The One Financial Mistake Every Generation Repeats (UK) | `1JemV1boJxO_IIDDw5cGfcj5txp8jICzI` | YT: `Xg-m1V6I5sE` |
| 10 Bad Money Habits | `1r4Ay0qa-Z8eBSioyXlwurUd_rt839EZj` | YT: `5PU4uyJBCRo` (published 28 May 2026) |
| Property vs Stocks — The Real Math | `14wJDYLxkPX2_ltbwxv8VS8b2kk4orMVq` | YT: `Q8jgqdQKTe8` (published 20 May 2026) | **⚠️ 12 VIEWS — but its Short `Qp_CvYDJamg` is the channel's BIGGEST video at 2,106. Topic proven, packaging failed: the title holds no searchable term. **RETITLED 23 Dec 2026** to *Buy To Let vs Stocks & Shares ISA — The Real Math (UK)* (54 chars) — two GB-dominant terms ("buy to let" 21,849; "stocks and shares isa" 27,981, GB 58%), and it matches what the video actually compares. Description line 1 now opens on the phrase. Was "Property vs Stocks — The Real Math" (unmeasurable). Supporting Shorts: `nLQsFGrzB3Q` 131, `a8GsFKhQuR8` 16.** |
| ISA vs Pension — Which One Will Make You More Money? (The Real Math) | `1E_dBFxc1Cn0XtqiVS4bu6k2oiEwtWZwb` | YT: `5VBrrgEGkWI` (published 24 Jun 2026) |
| SpaceX Just Went Public — And The Real Risk Starts Now | `13qgKco77jUIlKQPl-r8YViV5SctqR0U1` | YT: `y4T4QlSMqcM` (published 19 Jun 2026) |
| 2026-06-18 — What Happens When You Invest £500 Per Month (Year By Year) | `1EnDHYa0_U6NPh2vy9mai20Nj_fBh-gsM` |
| 2026-06-20 — AI Infrastructure ETF vs VWRL — The Real Math | `1c_03Efs1F11worlSyJzsZiW0EpeXRXI4` | YT: `JS3hdxDhQ4g` | **STATUS: UPLOADED — scheduled Wed 24 June 2026 4pm BST. Pin comment on go-live.** |
| 2026-06-20 — Your Cash ISA Is Being Cut — The Real Math | `120aR5J_0DrOA-FfWgFjs-YPOTMyktWln` | **STATUS: Stage 3 complete — awaiting Sham approval → Stage 4 image prompts** |
| 2026-07-06 — Day Trader vs Swing Trader vs Index Investor — The Real Math | `1qwBGyobfo-Xi0327WcNmIfXI9WTzgqU9` | YT: `rlgPaA-P43M` | **STATUS: UPLOADED — scheduled Wed 14 Oct 2026 4pm BST. Folder archived to Completed. Pin comment on go-live. Shorts skipped per Sham.** |
| 2026-10-07 — EV vs Hybrid vs Petrol — The Real Math | `1J19Z15vpaNMKP4fqC9HmpGzqZscfl5yk` | YT: `SSx1azBbc0c` | **STATUS: UPLOADED — scheduled Mon 19 Oct 2026 4pm BST (moved off the 14 Oct clash with Day Trader, per Sham). Folder archived to Completed. Pin comment on go-live. Chars: Tom/Sarah/Aisha. SHORT BACKFILLED (21 Oct) — bespoke vertical Short via API-Flash (9 scenes, Tom/Sarah/Aisha/Monkey refs, trim+centre), ev-hybrid-petrol-short.mp4 in Short/ subfolder (1KkWCnqIgP0kBRe_kP1jCcZNRiAMtA6RS). UPLOADED YT G9HIE6Wy2RY, scheduled Thu 22 Oct 6pm BST (main already live so link works). Go-live comment task trig_01GyEHT824t71zYZ2ufpMEkV fires 22 Oct 17:10 UTC. Cost ~30p.** |
| 2026-10-21 — Annuity vs Drawdown — The Real Math | `1KwkSaTQL7KZkWR5yh7Bkc2AHDBUDa5pX` | **STATUS: Stage 4 complete — 04-image-prompts.txt done (112 prompts, 1:1 with 112 scenes, 79% monkey, £-only). No 00b file (Sham has his own char refs). Script 1,917 words adapted from MeaningfulMoney (144k). Chars: Sarah (annuity, purple)/Tom (drawdown, amber). Timely hook: April 2027 pension-pot IHT change. Stage 5 TTS COMPLETE (narration.mp3 ~11:12, id 1hMJM6kjPBUH822TawBzZmHvhj3mXEE00). Stage 6 COMPLETE — aeneas timings (audio_timings_new.csv, 112 rows == 112 scenes == 112 prompts, id 1j3Av9KPi3aHd-3yrBQ4_F9b26WLO7SKo) + SEO (06-seo-metadata.txt id 1-KF9pck1najHjuRiTxU4crZaTN93JJp3, 07-thumbnail-prompt.txt id 1ZGoy5B7q7JNte3AY0-CgKMXRd0yjLxZB). Title primary "Annuity vs Drawdown UK — Which One Actually Wins?". IMAGES RECEIVED + CLEANED — 112 loose images 001_annuity..112_annuity in Images folder (1nCBpOvFrBAk2XazgE0x3jWKxA-zoXvC1), no gaps/dupes, first=001_ (passes assembler). Source was a zip with 136 files (110 Scene_N missing 89/96 + 26 descriptive); mapped 89←Sarah_and_Tom_facing_off, 96←Monkey_surfing_income_wave, dropped 24 duplicate regens. KNOWN MINOR ISSUE: scene 96 has decorative $ signs instead of £ (Sham deciding regen vs leave). Thumbnail done (thumbnail.jpg id 1f9dwwAq0KkEsRo8XulTdymvJNSTh7165, ANNUITY VS DRAWDOWN/WHICH ONE?). Stage 7 MAIN VIDEO ASSEMBLED (2026-10-21 — Annuity vs Drawdown — The Real Math.mp4, 112 scenes, subs, 45MB, id 1BQt4u0xURFSXSXmEGavGF-487q_spiIp). SHORT DONE — bespoke vertical 1080x1920 (annuity-vs-drawdown-short.mp4, ~57s, id 1vGpI84mgD8TJeqq8zcCwzgb96q5kvhjF) in Short/ subfolder (1H_0K-nvFT_GJ5kHV8mNzcKAWTObqPoCf); 9 Flash-API images (001-009_short) + short-narration.mp3 + short-audio-timings.csv; assembled via create_short_vertical.py (trim+centre). **UPLOADED + COMPLETE: main YT yLurssP98bg scheduled Wed 28 Oct 2026 4pm GMT (publishAt 16:00Z — CORRECTED 24 Oct from a 3pm BST-offset bug; thumbnail + SEO, Investments playlist); Short YT DKNmWm24kik scheduled Wed 28 Oct 6pm GMT (18:00Z — also corrected from 5pm; links to main). Go-live comment task trig_01AyPnwfuvxUpx7BZowSnBXu (fires 28 Oct 18:10 UTC — moved from 15:10, now includes Related-video reminder). Folder ARCHIVED to Completed. Pin both comments manually on go-live.** NEXT UP: Budget 2026 reaction video (Budget 28 Oct) for ~4 Nov.** |
| 2026-10-22 — Cash ISA vs Stocks and Shares ISA — The Real Math | `1EwzB0RsZQRW_-pd5gOBAwz0E00I8dX91` | **STATUS: Stage 3 complete — script 1,916 words / 124 scenes, adapted from Toby Newbatt "The £20,000 ISA Mistake" (350k, source transcript 00-...-toby-newbatt). Chars: Emma (Cash ISA)/James (S&S ISA). vidIQ-picked (low comp 34, +164% demand); Budget-safe evergreen. STAGE 3 COMPLETE — 04-image-prompts.txt (124 prompts, 1:1 with 124 scenes, 80% monkey, £-only, 0 currency violations, Emma 21/James 19, id 1MROzyFRCOI1cQ99j-hvmVSlOLD9l7Tv4). No 00b file (Sham uses his own char refs). STAGE 4 TTS COMPLETE — narration.mp3 (~11:21, 13 chunks, pace-locked 172 wpm, id 1yL0Sucmuplzj7PhyEo0-sEBtNmPH1t7W). STAGE 5 COMPLETE — aeneas timings (audio_timings_new.csv, 124 rows == 124 scenes == 124 prompts, range 1.64–9.48s, 680.92s, id 19e3XJNWo109_o2KyCCXOM7AsNHL0xyyz) + SEO (06-seo-metadata.txt id 1V-uD6GZ-hpVZIpLXacPxXP2HvsbsZCt7, 07-thumbnail-prompt.txt id 1s3zY7iMp73FN-YOxcds_JonrH77-QKgG; title primary "Cash ISA vs Stocks & Shares ISA UK — Which Wins?") + bespoke Short (Short/ subfolder 1Re6s9s6g7xNocV3clUA9b2PfyRJ-VVMd: short-script-clean.txt 9 scenes/127 words id 1ZeYnLxh-H_dHlhZTZ2DOoRrJTJz20Nv1, short-image-prompts.txt vertical id 17_djzw30uw6vtnB-jNiplGWz8aawcLrK). Chars Emma/James/Monkey. IMAGES RECEIVED (124 main 001_isa..124_isa in Images folder 1CMqtvB96IiqsTJw_LKhsJCxzwmuM6E7E + 9 short 001_short..009_short in Short/Images 15wg72uKv69qNXBx-4bsX4FP_xyCHNlp7). KNOWN ISSUE: images have a faint whiteboard frame/edge (Flow drew it from "whiteboard style"); Sham chose to SHIP AS-IS this episode (no crop). Prompt opener fixed going forward (explicit no-frame). STAGE 6 MAIN VIDEO ASSEMBLED — 2026-10-22 — Cash ISA vs Stocks and Shares ISA — The Real Math.mp4 (124 scenes, subs, 47MB, id 1_FatZcyrt3URgqP1Rq7fNGvqn9XL9Xbu). Thumbnail done (thumbnail.jpg id 1yFGU_dL4QfZ4Vq1S8qPI1TgK52k8TuD6, clean bold typographic CASH ISA OR S&S ISA / £30,000 GAP?, white bg). SHORT DONE — cash-isa-vs-stocks-short.mp4 (vertical 1080x1920, 9 scenes, ~49s, id 1uq7-rfNfRc5rOhcM84UdpmYILuAeeCZl; first build used wrong leftover EV images due to create_short_vertical bug — FIXED + rebuilt + frame-verified, bad build deleted). **UPLOADED + COMPLETE: main YT lB5opl7lE_w scheduled Mon 9 Nov 2026 4pm GMT (thumbnail + SEO applied, added to Investments playlist); Short YT RGBZtmd7Wz8 scheduled Mon 9 Nov 6pm GMT (title "Two friends, same £20,000 ISA… one ended up £30k richer 📈 #Shorts", links to main). Go-live comment auto-post task trig_01TXmRsdT5nYwkzcKmwJzgmu (fires 9 Nov 18:10 UTC). Folder ARCHIVED to Completed. Pin both comments manually on go-live.** Scheduled on a MONDAY (per Sham) to avoid the Wed 28 Oct Annuity + Wed 4 Nov Budget clashes. NOTE: Budget video is the OTHER priority — build it fast AFTER the 28 Oct Budget (reaction, not preempted).** |
| 2026-10-23 — AI Bubble - Sell or Stay Invested — The Real Math (UK) | `1FZMyHVma9fy3JVaJNhOZSA2XDlzYevEy` | **STATUS: Timely macro pick — AI-bubble/crash is the breakout theme this week (Sasha Yanshin 445k/2.8x, Toby 154k/2.7x, Wealth Logic "Sell Now or Stay Invested" 2.4x). Stage 1 done — source transcript 00-source-transcript-wealth-logic-original.txt (Wealth Logic POG6CfoKc0A, 3373 words, id 1HsQECHqWzOHZZfsNVetSdmU5_1raAYHL). STAGE 2 COMPLETE — 2-char binary Tom (panic-seller) vs Aisha (stays invested + spreads to equal-weight + keeps buying). Both £200k in S&P 500 index fund. Two-futures payoff (bubble pops vs doesn't); Aisha never finishes last either way; Tom's result rides on timing luck. UK twists: selling inside ISA is tax-free BUT withdrawing loses the wrapper (can't reload £200k, only £20k/yr); CGT in a GIA; equal-weight fund switch is tax-free in ISA/SIPP. 02-structured id 124txMThX5sSlFXeeRHMewjyQEqwlaT3g, 03-clean id 1kL1B076drcck_U9X_F01UdPMU2S9k0aD, 2,112 words / 111 scenes. STAGE 3 COMPLETE — 04-image-prompts.txt (111 prompts 1:1, slug aibubble, 79% monkey, Tom 29/Aisha 24, £-only, AI/chip as concepts only, no-frame opener, Flow header, id 1y-JPv4PjKYhA_aY1ETar-jfwqpA6itC6). No 00b (Sham's own refs). STAGE 4 TTS COMPLETE — narration.mp3 (~12:30, 15 chunks, id 1vcpj0YFVOKetcdoGDFaB03VmNCPDGdSL). STAGE 5 COMPLETE — aeneas (audio_timings_new.csv 111 rows==111 scenes==111 prompts, 749.6s, id 1fQipeVxVedN61s5cOcdtBXiCM_5drqTL) + SEO (06-seo-metadata.txt id 1cLC58xPBssEV_STVysh-kb0USaTqzAdI, 07-thumbnail-prompt.txt id 17vwKGW8t9oQ9TbC0PrnPYwO_ZeOxtjs5; primary title "AI Bubble: Sell or Stay Invested? — The Real Math (UK)") + bespoke Short (Short/ subfolder 1BFGJsIQP6s_-5bjnhelhCTT7LU_-hT5P: short-script-clean.txt 9 scenes/135 words id 1R8aG2RdEr488N8JUI-RTzp6-6NvVagEZ, short-image-prompts.txt vertical id 10gFoU_0ddnA9km16CHE5WMme9EmLXViS). IMAGES: Sham generated 106/111 in Flow; missing 107-111 + all 9 Short generated via API (Sham authorised, 24 Oct) — scenes on PRO (gemini-3-pro-image) + Tom/Aisha/Monkey anchors (sample-first approved), 9 short on Pro too (~$1.70 total). All 111 main loose in Images (1J6yCdoIoWRtnzeD649eg8y4DuMkDgAKu) + 9 short in Short/Images (1Z8oXTcLML2pV1dcdGr44_2pjsepI4lxA). Thumbnail via PRO (thumbnail.jpg id 1SNylUQ9jEq0FQV63zlfWK-cvQGx10PBZ, clean typographic SELL OR STAY?/AI BUBBLE red box, white bg). STAGE 6 MAIN ASSEMBLED (2026-10-23 — AI Bubble...mp4, 111 scenes, subs, 48MB, id 1GJpRQgWO-OI6WnX74_qe1PK22waXwCag, frame-verified). SHORT DONE (ai-bubble-short.mp4, vertical ~46s, id 13tDeZ9Pw-sDn6BcR6Y2XaQudPAC2_orD, frame-verified). **UPLOADED + COMPLETE: main YT YTO0TFZslmw scheduled Thu 29 Oct 2026 4pm GMT (publishAt 16:00Z verified, thumbnail+SEO, added to Investments playlist); Short YT reey04vpcO0 scheduled Thu 29 Oct 6pm GMT (links to main). Go-live comment task trig_01LjzAn5S4uwVKkbfpAHXfHo (fires 29 Oct 18:10 UTC) — posts pinned comment + short link AND reminds Sham to PIN + SET THE SHORT'S RELATED VIDEO in Studio. Folder ARCHIVED to Completed.** Fixed GMT/BST offset in upload_youtube.py (29 Oct is GMT; was publishing 1h early). NEXT: Budget 2026 reaction (Budget 28 Oct) for Fri 30 Oct / Mon 2 Nov.** |
| 2026-10-24 — How Much Should You Invest at Every Salary (UK) | `1CoTqbwG2bF_n97i_YD3M90EiYczENnzU` | **STATUS: Fresh evergreen pick (Damien "How to Invest at Every Salary" 382k/2.0x). Stage 1 done — source transcript 00-source-transcript-damien-talks-money-original.txt (Damien uobmt7BPCKg, 4981 words, id 1WAhDe46NNYeAQAiIK8kmkxgocF0wtoB0). STAGE 2 COMPLETE — 1 char SARAH climbs the salary ladder (£18k→£28k→£42k→£65k→£100k+) + Monkey guide. 4-question frame (how much/where/what/what-changes); foundation first (emergency fund + kill debt), % rule of thumb, qualifying-earnings band, salary sacrifice, Damage-by-Default fund choice, match-money-to-time, Lifetime ISA, global index fund, higher-rate relief claim, child benefit charge, the £100k 60% trap + pension clawback, taper/Premium Bonds. 02-structured id 15IJa6Cju2Ks5WDiKBiIclF3hEeG7lafi, 03-clean id 1mrVuKj4I488uNTyfVU_wAdkN2pxacE6E, 1,920 words / 106 scenes. STAGE 3 COMPLETE — 04-image-prompts.txt (106 prompts 1:1, slug salary, 79% monkey, Sarah 31 scenes, £-only, no-frame opener, id 1OIYyfsRr1ZI3-oK1mclz-y7MBeZczyfn). ALL IMAGES VIA API this episode (Sham authorised): Flash scenes (batches of 10 + 60s sleep) + Pro thumbnail; sample-first. **UPLOADED + COMPLETE: main YT nTTHaqtD2AI scheduled Mon 2 Nov 2026 4pm GMT (16:00Z; thumbnail+SEO, added to Investments playlist); Short YT Z-93wi9Z-fw scheduled Mon 2 Nov 6pm GMT (18:00Z; title "How much of your salary should you ACTUALLY invest? 🧐", links to main). Short rebuilt with the new whiten_bg() pass (uniform pure-white bg; old grey salary-short.mp4 trashed). Go-live comment task trig_013NUdgvCr6rUCBQgGpUZMsj (fires 2 Nov 18:10 UTC; posts pinned + short link, reminds Sham to PIN + set Related video). Folder ARCHIVED to Completed. KNOWN MINOR: 22 of 106 main images came back square (1024²) because imageConfig.aspectRatio wasn't passed on the main batch — assembler fit them to 16:9; cosmetic only, rule now committed to always pass imageConfig. Pin both comments manually on go-live.** |
| 2026-10-26 — Pay Off Mortgage or Invest — The Real Math (UK) | `1JmvdMChcfkuulXl00JWsP9Ir3JRizOq6` | **STATUS: COMPLETE — first episode built end-to-end under the Growth Doctrine + ALL images via API. Adapted from James Shack (9MfCVkRvjQs). Chars Tom (overpays)/Sarah (invests), 1,904 words/137 scenes. All 137 main + 9 Short + Pro thumbnail via gen_images_api.py (fast cadence, validated). Short 009 re-rolled (Flash hallucinated a character montage). UPLOADED: main YT 0zWlvgoJAZM scheduled Fri 30 Oct 2026 4pm GMT (16:00Z, thumbnail+SEO, Investments playlist); Short YT fHlbacYODJs scheduled Fri 30 Oct 6pm GMT (18:00Z, title "The richer friend might have made the worse money decision 🤔", links to main). Go-live comment task trig_01QxDKGfVsgB33kUxkRCDXgV (fires 30 Oct 18:10 UTC). Folder ARCHIVED to Completed. Pin both + set Short Related video on go-live. FIXES SHIPPED this episode: anchor filename (Monkey.webp), 10x faster image cadence, no-rainbow-text rule, green-suit-in-text reinforcement. KNOWN (shipped as-is per Sham): some rainbow text + some monkeys lost green suit (both fixed for next episode).** |
| 2026-10-10 — Gold vs Silver — The Real Math | `1GJN4omaw636j53tRGIfHLR9622biCIKd` | **STATUS: Stage 6 COMPLETE — aeneas timings (119 rows == 119 scenes, 10:46) + SEO (06-seo-metadata.txt, 07-thumbnail-prompt.txt) done. Stage 7 RE-DONE with Sham's consistent image regen (119/119, green-suit mascot). Final video re-uploaded WITH spoken subscribe outro added as scene 120 (120 scenes, 11:15, video id 1oBLT1FDl4nFFcVi3Nff_mLIrpwIf1t8T). Old trashed 'Images' folder replaced by new one (1usw2Gop); images 001_gold..119_gold. All Gold zips deleted. UPLOADED — YT Wvc7R9xXaMY, scheduled Wed 21 Oct 2026 4pm BST. Thumbnail (GOLD vs SILVER/VAT 20%) uploaded. Pin comment manually on go-live (scheduled video). Chars: Aisha (silver)/James (gold coins)/Emma (gold fund in ISA). UK angle: 20% VAT on silver, CGT-free British legal-tender coins, gold ETC in a Stocks & Shares ISA. SHORT: bespoke vertical 1080x1920 Short built + UPLOADED (YT shuRaMnuEq8), scheduled Wed 21 Oct 2026 9am BST (before main at 4pm). Title "The 20% tax that quietly kills silver in the UK 🥈 #Shorts", links to main video in description. Pin "full video here 👉" comment on go-live.** |
| 2026-10-30 — Invest £5 A Day — How Long To £1 Million (UK) | `1XDKXrn_fAMqP8fv1sPxTFyZ8PZWjlfYa` | **STATUS: COMPLETE. Evergreen/global-relatable pick (£5-a-day millionaire; demand validated via web since vidIQ credits were spent). Adapted from Larry Jones "$5 a day millionaire" (rL5sue-t4PU), rebuilt UK + honest. 3 chars: James (£5/day from 25 → £400k) / Aisha (waits to 35 → £185k, the £200k+ cost of waiting) / Emma (£10/day from 20 → £1.15m by 65, the real millionaire). 1,906 words / 104 scenes. ALL images via API (Flash, sample-first approved): 104 main `001_fiver..104_fiver` (Images 1-vORdmjzRo_8AmN1NZzsmMKvYqem67Lm) + 9 Short (Short/Images 1i8urgVj8O5QPS8wsitQWja-TCz5elZ1J). aeneas 104 rows==104 scenes==104 prompts (683s, id 10_djKl8hirSvSSTiP8KQMyKCkt0PV4YA). SEO 06 (1s70SIOgCxFJdF-6SpJxG_RYtIoFVUb8E) + 07 thumb prompt; title "Invest £5 A Day — How Long To £1 Million? (UK)". Thumbnail = Sham's Flow £5→£1m (shipped as-is; US-dollar cash pile known + accepted by Sham). Main assembled (36MB, subs, id 1a18bq_s9-apTo9Pl1qZdLdAn4P-dsW7F) + Short invest-5-a-day-short.mp4 (~58s, id 15P8aMGI062nYwi00oWWapmaElGMJmG94). **UPLOADED: main YT y4y3njyee3s scheduled Fri 6 Nov 2026 4pm GMT (16:00Z; thumbnail+SEO+Investments playlist); Short YT k0M61nshbOk scheduled Fri 6 Nov 6pm GMT (18:00Z; links to main). Go-live comment task trig_01KJJpq448dhkM4sL5WNUzZZ (fires 6 Nov 18:10 UTC). Pin both comments + set the Short's Related video on go-live.** FIXES SHIPPED this episode: gen_images_api start-cleanup (rmtree out_dir — caught a stale 137-`_mortgage` image near-miss); upload_youtube hashtag append (3 hashtags now land); short-audio-timings.csv 8-column fix; comment routine moved to fresh-session (trig_01CfXW5rP3ZuVEhEnFrvfacj).** |
| 2026-11-27 — S&P 500 vs Global Index — Which Should UK Investors Buy? | `1vmyGELx5JE4DWbOM7YvUKIQuHzl4Dldu` | **STATUS: ⏸️ PARKED 14 Dec 2026 by Sham — nothing deleted, resumable any time.** Stages 1–6 are complete in Drive (script, narration.mp3, aeneas timings, SEO, thumbnails); only the 138 Flow images and assembly remain. Parked for two reasons: (a) Sham rejected the script as too general — it never once names a fund, saying only "a global index fund" / "a typical tracker", while the tags target `vuag vs vwrp`; if resumed it needs VWRP/VWRL + VUAG/VUSA named, the MSCI World trap (developed-only, ~72% US, so the 65% payoff is wrong for anyone holding it) and UK platform fees (T212/InvestEngine 0% vs Vanguard 0.15% vs HL 0.45%, a bigger gap than the OCF difference the script agonises over); (b) the competitor data above shows this exact format is the weakest-performing one available. Four thumbnail variants were made and all rejected; the two best (C "MOSTLY AMERICAN" globe, D "GLOBAL?" + 65%) existed only in a scratchpad and were lost to a container rebuild — regenerate if resumed. Drive `thumbnail` still holds the original variant A. **Previously: Stage 4 complete.** Adapted from Damien Talks Money `-yLl-IBl_zo` (421k) — source transcript `00-source-transcript-damien-talks-money-original.txt` (2,339 words, id 1_4detYoz1fFXR6NyuvoTVpnTUjJ1I0dz). Chars: **Tom** (all-in S&P 500) vs **Aisha** (global index). Script 1,910 words / 138 scenes (02- id 1fOsHqjWDK3CASdOkoMmkwQTiiMFf4dfo, 03- id 1hn57jLeZwZZxF9goFxzN2JMKBNa13JSs). Grand payoff: a global fund is ALREADY ~65% American, so the real choice is 100% America vs 65% America + insurance; UK hook = Britain was 25% of the world market, now 4%. **Title LOCKED by vidIQ score (28 Nov): `S&P 500 vs Global Index — Which One Actually Wins? (UK)` = 92**, beating 'Which Should UK Investors Buy?' (89) and the reveal-led 'Your Global Fund Is 65% America' (87). UK as a parenthetical on the CONTEXT (Doctrine 3 placement rule). **KEYWORD REALITY (vidIQ, GB): this topic has almost NO search volume** — `s&p 500 vs global index` <750/mo (comp 25), `ftse all world vs s&p 500` (comp 11), `s&p 500 vs all world etf` (comp 14), `vuag vs vwrp` (comp 15) all <750. Damien's 421k / Toby's 248k came from BROWSE + SUGGESTED, not Search. So on this episode CTR is the whole game; the low-comp ticker phrases go in TAGS + description line 1, not the title. THUMBNAILS (v3 dark, Pro + Monkey.webp anchor, split US-flag/globe background per the Damien/Toby DNA note): **A = red box + shocked Monkey (`thumbnail`, id 12kBCEPE8dsXXUexN49gg-vg2RZZwDNCq); B = yellow box + thoughtful Monkey (`thumbnail-variant-b`, id 1sd22qQVyC_052ZQS9p3v-0UEbuYleHy9)** — both say 'YOUR GLOBAL FUND / 65% AMERICA' (adds the reveal, never spoils the winner). Run Studio Test & Compare on the pair; B tests Toby's proven yellow box against our red. **Stage 4: `04-image-prompts.txt` id 1YU2vhfAPRG_1dP05DdpjYjIu_8G1N0SH — 138 prompts 1:1 with 138 scenes, slug `sp500`, 80% monkey, Tom 27 / Aisha 18 scenes each with a matched facial expression, zero $/€, no-frame opener, Flow header.** No 00b file (Sham uses his own char refs). Buffett reference in scene 9 rendered as an anonymous investor silhouette (no real names rule). **STAGE 4 TTS COMPLETE** — narration.mp3 11:36 / 696.3s, 13 chunks, pace-lock applied to 6 (fastest 184 wpm → 171 ceiling), final ~165 wpm, id 1U0TMkmiYEc97KH0EXrCiLSpr5TfIjkyp; chunk WAVs in tts_chunks/. **STAGE 5 COMPLETE** — aeneas audio_timings_new.csv **138 rows == 138 scenes == 138 prompts**, range 1.60–9.80s, 696.24s vs 696.31s audio, id 1pmYS5PQjkce7J9mrbwaJ8Mf53Xnks4at. 06-seo-metadata.txt id 1Ck66nOiQrZLioRYgd-i2wqSekh83OhPo (parser-verified: [TITLES] + Primary regex returns the locked title; subscribe link + T212 block + disclosure present; zero $/€). 07-thumbnail-prompt.txt id 1EGWT1U8Kh3YF66NUKmrGEHArapmMD3Xk. Chapters taken from the real aeneas timings, not estimated. **NO SHORT THIS EPISODE (Sham, 28 Nov)** — Stage 9 skipped; no short-script/vertical prompts generated; the go-live comment task fires ~10 min after the MAIN publish time (no Short link, no Related-video reminder needed). **COMPETITOR TAG FINDING (YouTube Data API, 28 Nov): Damien (421k) and Toby (248k) both publish this topic with ZERO tags** — more evidence that packaging, not metadata, drives this topic; tags here only catch the tiny low-comp long-tail. NEXT: Flow handoff for the 138 main images → Stage 7 assembly (`create_video_kb.py <folder> --subs`) → Stage 8 upload (thumbnail A live, B into Test & Compare; add to Investments playlist). |
| 2026-12-14 — How Much Do You Earn Compared to the Rest of the UK | `1tWxoDFVuQHDRP2fxz3dnvaBZ2vJ9tcuB` | **STATUS: COMPLETE — uploaded as YT `ELNNdlxXkyY`, scheduled Wed 23 Dec 2026 4pm GMT, thumbnail + SEO applied, added to the Investments playlist, go-live comment task armed, folder archived to Completed. NO SHORT this episode. Remaining manual step: PIN the comment in Studio once it posts on 23 Dec.** Format pivot away from fund comparisons (see Competitor Format Intelligence above). Adapted from Wealth Logic `2Bq_--kHwuM` (627,751 views, 47× their median) — source transcript `00-source-transcript-wealth-logic-original.txt` id 1axQ56tXxouua6xQXkKEi4wOgiEk0BNHH. **TITLE (vidIQ 95): `Average UK Salary 2026 — How Much Do You Earn Compared to Everyone Else?`** — `average uk salary` = **8,164 searches/mo, competition 29**, the only phrase on this topic with real demand (everything else <750/mo), and it sits in the first 17 chars per Doctrine 3. Shorter alt scoring 94: `Average UK Salary 2026 — Where Do You Actually Rank?` (51 chars — use if length matters). **FOUR characters (Sham lifted the 3-cap, 14 Dec): Tom £28,000 · Emma £41,000 · Aisha £62,500 · James £105,000**, each landing on a real ONS percentile. Emma+Sarah collision avoided (Sarah unused). Script **1,916 words / 133 scenes** (02- id 1SFUgAQGOHXaQghZD3alPBU89h49tSi-I, 03- id 1RTGMN-bcUKPwMlwedh2u9UmU0uUuSqQC); clean paragraphs == structured scenes == 133, verified. **EVERY FIGURE VERIFIED AT PRIMARY SOURCE** — ONS ASHE Apr 2026 Tables 1.7a / 6.7a / 34.7a (downloaded and parsed from the actual spreadsheets, not aggregator sites) + gov.uk/income-tax-rates. All recorded in `01-research-and-verified-data.txt` (id 1LQsyWs1s96Oh8c0O9_CGKQCis_DY3mZc), including a "DO NOT USE WITHOUT CHECKING" section for the top-1% threshold, which could not be confirmed at HMRC. Key verified beats: three different "average salaries" £9k apart (all-employee median £34,229 / full-time median £40,911 / mean £42,926); higher-rate tax at £50,270 vs the 75th percentile at £50,457 — **£187 apart, so 40% tax ≈ the top quarter**; top 10% starts at £73,791 (all) / £82,680 (full-time); London £53,132 vs North East £36,460; pay peaks at 40–49 (£46,280) then falls; the £100k–£125,140 taper costing James 60p in the £. **NOTE: `www.ons.gov.uk` / `www.gov.uk` were added to the environment allowlist (14 Dec) so ONS/GOV.UK can be verified at source — keep them.** **THUMBNAILS DONE EARLY (14 Dec, Sham asked for title+thumbnail before Stage 4)** — three v3 dark full-bleed variants via `gen_images_api.py --thumbnail` (Pro + Monkey.webp anchor), prompts saved as `07-thumbnail-prompt.txt` (id 1YsxhZmEttDjqO8yvcg9tFx3JlgY2ATxS): **A `thumbnail` id 1M0dkbZ8CtSOHb_3-m3OvM0VO6lAYExpk** (navy, Monkey pointing at the viewer, five rising figures + red `?`, 'AVERAGE UK SALARY' / 'WHERE DO YOU RANK?' — the recommended lead, it copies the self-ranking device from their 627k winner); **B `thumbnail-variant-b` id 1n8n3mHe9bAau3R02aHRoAhlPm7BNkyPX** (charcoal, shocked Monkey, ladder + red arrow, 'UK TOP 10% STARTS AT' / '£73,791'); **C `thumbnail-variant-c` id 1GRav_HYPbTRbHLxvsn-QjTpAPVLL29Fz** (maroon, confused Monkey, three £ bars, '3 AVERAGE SALARIES' / '£9,000 APART' — weakest, abstract, drop it if only two are wanted). B was re-rolled once to stop the ladder being cropped by the bottom edge. ⚠️ **Studio Test & Compare will NOT resolve at this channel size** — the last 8 long-forms got 6–47 views, so there are nowhere near enough impressions for a CTR split to reach significance; treat the variant choice as a judgement call, not an experiment. **WHITE VARIANTS ADDED (15 Dec)** — Sham challenged the "never white" rule and was right (see the 15 Dec thumbnail correction above): Wealth Logic's 640k salary-ranking winner is white-background. Two packed-white variants were generated with the new `--light` mode, both on Pro + Monkey.webp: **D `thumbnail-variant-d-white-reveal` id 1MsgINBxWaHOMnyX0He9TTiW_0STsGA6s** ('THE UK TOP 10%' / red box '£73,791', arrow to the TOP 10% stack — reveal-led, ADDS a hook the title does not give) and **E `thumbnail-variant-e-white-most-brits` id 1XgAbDRSDoTvrlfVjWe6QD0NH1V6Yfbyr** ('WHAT'S YOUR SALARY' / red box 'COMPARED TO MOST BRITS', arrow to MEDIAN — a direct clone of the 640k layout, with Sham's 15 Dec wording change mirroring Wealth Logic's 'COMPARED TO MOST AMERICANS' almost exactly). E was regenerated twice: the first roll dropped the word 'TO' from the red box, the second took the Brits wording. Each regen PATCHed the same Drive id, so the id is stable. Both carry the labelled five-stack ladder that A lacks. **LIVE THUMBNAIL = VARIANT E (Sham, 15 Dec).** E's bytes were PATCHed over the file named `thumbnail` (id 1M0dkbZ8CtSOHb_3-m3OvM0VO6lAYExpk) and verified byte-for-byte against the generated file; the redundant standalone E file was trashed. Navy A was preserved first as `thumbnail-variant-a-navy` id 1dadoOWM2-a9fTBu5U9ebEpUajoAq-QbW (it had existed ONLY as `thumbnail`) and is the Test & Compare partner. Folder now holds: `thumbnail` (=E, live), `thumbnail-variant-a-navy`, `-b`, `-c`, `-d-white-reveal`. **THUMBNAIL A CHOSEN by Sham (14 Dec)** — variant A is already the Drive file named `thumbnail`, so it is upload-ready; B kept as a Test & Compare partner, C effectively discarded. **STAGE 3 COMPLETE** — `04-image-prompts.txt` id 1l0VSfF65nukynSyi2jfaWws9NWhakLwg: **133 prompts 1:1 with 133 scenes**, consecutive 1–133, slug `salaryrank`, Flow header + `===` divider, no-whiteboard-frame opener, single-solid-colour text line in the header. **99 monkey scenes (74%)**, every monkey mid-action with a prop (two static "stands…pointing" poses caught and rewritten); 34 monkey-free pure stat/diagram scenes. Tom 16 / Emma 14 / Aisha 18 / James 19, each with a matched facial expression (automated check: zero character scenes without one); Sarah 0. Zero `$`/`€` in the prompt body; all 47 required stats verified present on canvas. No 00b file (Sham uses his own char refs). **STAGE 4 TTS COMPLETE** — `narration.mp3` id 1wyGEgZOraSiXmozg2DyBUH7o5eks-AXj, **11:22 / 682.3s at 168.5 wpm**, 13 chunks, chunk WAVs backed up to the `tts_chunks/` subfolder in Drive. ⚠️ Flash returned a uniformly FAST batch (161–209 wpm, median 188) so pace_lock's median ceiling barely bit and the first render came out at **178.7 wpm — ~7% faster than every previous episode** (164.6 S&P / 167.4 £5-a-day / 168.8 Cash ISA / 171 Annuity), far too brisk for this script's density of £ figures. Repaired deterministically with a global pitch-preserving `ffmpeg atempo=0.9427` on narration.wav, re-encoded, and PATCHed over the same Drive file id (id unchanged). `run_tts.py` now caps the ceiling at `ABSOLUTE_WPM_CEILING = 170` so this cannot recur. **AENEAS ENVIRONMENT REBUILT for this container (see the updated setup note above)** — must be run as `/usr/bin/python3.11 generate_timings.py`, verified with a real two-fragment alignment, not just an import. **STAGE 5 COMPLETE** — aeneas `audio_timings_new.csv` id 1GZ7A2uIj5v9-fRKmJduYSi6OUpM99X-p, **133 rows == 133 scenes == 133 prompts**, range 1.68–8.92s, total 682.20s vs 682.30s audio, zero outliers. `06-seo-metadata.txt` id 1E8gSUuu2wlSpWpPPS_gs6KLh4T-GtH08 — parser-verified against upload_youtube.py (bracket format, 12 sections parsed, Primary regex returns the locked title, 12 tags, description 2,458 chars with keyword-first line 1 + subscribe link + T212 block + disclosure, zero $/€). **14 chapters taken from the REAL timings**, not estimated. **TITLE CHANGED by Sham (15 Dec) → Primary is now `Average UK Salary 2026 — How Do You Compare?`** (44 chars, keyword at char 0, Damien's proven phrasing — his UK version of it did 477k). The old 72-char vidIQ-95 title drops to Alt B; `Where Do You Actually Rank?` stays Alt A. Drive file updated in place (same id) and re-parsed to confirm upload_youtube.py returns the new title. ⚠️ **SIDE EFFECT TO SETTLE AT UPLOAD: thumbnail A reads 'WHERE DO YOU RANK?', which is now a near-synonym of the title — the thumbnail repeats the title instead of ADDING a hook.** Variant B ('UK TOP 10% STARTS AT / £73,791') now pairs better with this title: the title poses the question, the thumbnail supplies the reveal. Consider promoting B to the live thumbnail. **NO SHORT THIS EPISODE (Sham, 15 Dec) — Stage 9 SKIPPED.** The Short assets built at Stage 6 (`Short/` subfolder 10_bnwooWFZ7VSYSRLbhOrkF2Rxby7gUb — `short-script-clean.txt` 9 scenes/139 words id 1uP7n1r83XWruKbvVGR0ww8fQ32a9veFL + `short-image-prompts.txt` 9 vertical prompts id 1OcaV2imf2AGGcjc8I107mRYklmw7PnmJ) were TRASHED, recoverable from Drive trash for 30 days if he changes his mind. Consequence to accept knowingly: Shorts are 57% of channel views and the only working reach engine, so this episode ships with long-form distribution only. The go-live comment task therefore fires ~10 min after the MAIN publish time — no Short link, no Related-video reminder. **PROCESS NOTE for future episodes: ASK whether a Short is wanted BEFORE building the Stage 6 Short assets** — two episodes running (S&P, this one) have had them skipped, so the default-on assumption in the standing rule is now wrong more often than it is right. **COMPETITOR FINDING (YouTube Data API, 14 Dec) — THE FORMAT IS VALIDATED IN THE UK, NOT JUST THE US: Damien Talks Money "Average UK Salary By Age: How Do You Compare?" = 477,830 views, and his "Average UK Savings By Age" = 902,431.** Also in this lane: UK Finance Simplified "How Much Do You Earn Compared to Most Brits?" 189,180 · British Finance with Jack 175,150 · UK Finance With Harry 128,816 · Toby Newbatt 93,220 · Chris Palmer 67,962. So the ranking format is the most proven thing we have ever built, and the UK versions are NOT low-volume curiosities — but the lane is also more crowded than the 8,164/mo keyword suggested, so packaging still decides it. Every one of the big performers (Damien, Toby, Harry, Chris) ships with ZERO tags — tags here only catch the long-tail. **IMAGES (15 Dec): `Images` subfolder created — id 1itigLABZ_6oSvKvNrZ0sgR1oVKKcf0F2.** 132 of 133 generated cleanly in Flow; **scene 53 was refused by Flow's policy filter and could not be talked round.** Two rewrites failed: first removing the torso/aimed-object patterns ("one hand on her stomach", "holds a small mirror up toward her"), then stripping it to an object-led composition. Laughter was ruled out as the trigger — scene 4 is also "all mid-laugh" and passed — so the real cause is unknown and may be Flow's check on the OUTPUT image rather than the prompt. Sham authorised the API for this ONE frame: generated on Pro + Monkey.webp/Aisha.webp anchors via `gen_images_api.py --only 53` (~13p), validated, viewed, and uploaded as `053_salaryrank.jpg` id 1xy2bpi8-kSLKG5-D-xGjGcz_Kzzm3hXp. `04-image-prompts.txt` holds the matching object-led wording. **LESSON: when Flow refuses a single frame twice, stop rewording and generate that one image on the API — it costs pennies and a third rewrite is a coin flip.** ⚠️ **Scene 91 is the next likely refusal if it is ever regenerated** — "James stands cheerfully inside a large red bear trap drawn open around his feet" (a person inside a trap); it passed this time, but reword to the trap on the ground in front of him if it ever fails. **STAGE 6 COMPLETE (15 Dec)** — Sham delivered the Flow images as `Salary Rank.zip` (135 MB) dropped in the `Images` folder: 132 files named `NNN_salaryrank_<hash>.jpg`, scenes 1–133 with only 53 absent (the Flow refusal), no duplicates, all 16:9 at two resolutions (79 at 2720×1530, 53 at 1376×768). Extracted, renamed to plain `NNN_salaryrank.jpg` so the hash suffix cannot confuse the sort, and uploaded loose — **133 images in Drive == 133 CSV rows == 133 prompts, first sorted file `001_`**. ⚠️ **The grey-wash check caught 15 washed frames here and the main assembler had no whitening — see the separate learning above; `create_video_kb.py` was fixed before rendering**, and frame 116 (the worst, bg 227) verified clean white in the finished video. Assembled: **`2026-12-14 — How Much Do You Earn Compared to the Rest of the UK.mp4` id 1r4ZmajqynRtzFWn9RWz9eyWM0a2PFpPg, 36.9 MB, 682.23s vs 682.30s audio**, 133 scenes, karaoke subs (1,908 frames / 1,917 events). Frame-verified at 259.58s (scene 53, the API frame, subtitle "RICH AND SHE WILL LAUGH" in sync), 589.26s and 680.52s. **KNOWN COSMETIC: faint vertical ghost lines from Flow's whiteboard frame are visible at the extreme left/right edges on some scenes** — Flow drew a frame edge despite the no-frame opener; the KB crop hides it on panning scenes but not on static ones. Shipped as-is; the deterministic rescue if it ever matters is the ~5.5% edge crop noted in the no-frame learning. Sham's `Salary Rank.zip` was left in the `Images` folder (the assembler filters on mime type, so it was ignored) and **trashed on 17 Dec 2026** once all 133 images were confirmed uploaded individually — recoverable from Drive trash until ~16 Jan 2027. **STAGE 7 COMPLETE (15 Dec) — UPLOADED: YT `ELNNdlxXkyY`** (https://www.youtube.com/watch?v=ELNNdlxXkyY). Pre-upload channel check returned "Monkey See Money" before the run. Title `Average UK Salary 2026 — How Do You Compare?`, 12 tags, description 3,012 chars, filename slug `average-uk-salary-2026-how-do-you-compare.mp4`, thumbnail (variant E) compressed to 184KB and applied, `defaultLanguage`/`defaultAudioLanguage` both `en-GB`, **added to the Investments playlist** (the manual step `upload_youtube.py` still does not do). **PUBLISH DATE: Wednesday 23 December 2026, 16:00Z — SETTLED by Sham ("Keep", 15 Dec).** I flagged that UK finance viewing collapses over Christmas week, that this episode is evergreen with no time peg, and that early January (pay reviews, bonus season, "am I underpaid?") is the natural window for a salary-ranking video, recommending Wed 7 Jan; Sham chose to keep 23 December, so it stands. **LESSON TO WATCH: this is the channel's first Christmas-week drop — check its first-week views at the Monday review against a normal-week episode, because that comparison is the only real evidence on whether the dead-week effect matters at our size** (at 6–47 views per long-form it may well be noise). Go-live comment task **trig_01E8rtYqgSKtYHz2vtMFAVvb** fires 23 Dec 16:10 UTC (fresh session; verifies channel, waits for public, posts the pinned comment from `06-seo-metadata.txt`, reminds Sham to PIN; no Short link, no Related-video step) — **must be moved with the date if the date moves**. Thumbnail left as variant E per Sham's choice, despite its overlap with the new title. |

## Thumbnail rebuild — v3 retired (24 Dec 2026)

Sham compared our thumbnails with Wealth Logic's and found ours inconsistent. Two faults, both ours:
the v3 dark template (giant Monkey head, unlabelled clip-art), and a prompt that restyled the mascot.

| Video | ID | Old | New |
|---|---|---|---|
| Renting vs Buying a House | `xMNH7IbnieQ` | v3 teal, toy house + coin pile, no labels | v4 packed-white, TO LET / SOLD boards, DEPOSIT·RENT·MORTGAGE·25 YEARS band |
| Cash ISA vs S&S ISA | `lB5opl7lE_w` | v3 near-black, two unlabelled jars | v4 packed-white, equal stacks behind a red `?`, CASH ISA / STOCKS & SHARES + SAFE·INFLATION·GROWTH·20 YEARS |

Both pushed live and **verified by eye from the YouTube CDN**, not just from the API's success response.
Drive `thumbnail` files updated in both episode folders (`1Frm91YwsD_rZ6M9egsMeJg5tku30X0Jb`,
`1EwzB0RsZQRW_-pd5gOBAwz0E00I8dX91`) so a future re-upload cannot regress to the old art.

Three new binding rules in `CLAUDE.md` / `mf-5-seo` PROMPTS.md: Monkey ≤ one third width; the other
two thirds must carry labelled objects; nothing may overlap the text. `--dark` now aborts.
Root cause of the mascot drift is written up in `LEARNINGS.md`.

**Not done:** `ELNNdlxXkyY` (salary) was already correct v4 and was left alone. `om5jt7uM9f8` has no
maxres thumbnail and was not reviewed.

### Solar episode thumbnail — "YEAR 0" is INTENTIONAL, do not re-roll
24 Dec 2026. The live `thumbnail` in `1VupaCjR5PstfVx5YJbej3Mu8anzIG8XY` is the first render made
with the new `Monkey-bust.png` anchor. Monkey's thumb covers the "1" so the sheet reads **"YEAR 0"**
rather than "YEAR 10". This was flagged to Sham and he chose to keep it. **Do not re-roll it and do
not raise it again at upload.** The earlier clean version is kept as `thumbnail-variant-approved-24dec`
if he ever changes his mind.

### Solar episode — Stage 3 brief (settled 24 Dec 2026)
**Format: ONE HOUSEHOLD**, following the Wealth Logic source structure, per Sham's standing
instruction. Not a two-neighbour comparison. One named character max (roster: Emma, Tom, Sarah,
James, Aisha — never Emma + Sarah together).
- Source to follow as a blueprint: Wealth Logic `wkEIyR8bd90`, "What Happens To Your Solar Panels
  After 10 Years?" (311k in 2 weeks). Save the transcript as
  `00-source-transcript-wealth-logic-original.txt` BEFORE writing.
- ⚠️ `gemini-2.5-flash` is retired for new users — the transcript call must use `gemini-3.5-flash`.
- Verified figures to use: system ~£7,600 (EST; their myths page says £6,100), install costs down 7%
  in 2025/26 (DESNZ), payback 9–12 years, inverter ~£800 at 10–12 years, realistic SEG 12–13p/kWh
  (40p headline needs you to buy from that supplier; floor 3–4p). **The £10,000 in the 23 Dec
  kickoff draft is WRONG.**
- Grand Payoff: at year 10 the owner has roughly broken even — then is handed the ~£800 inverter bill.

**Stage 3 DONE (24 Dec 2026).** 2,098 words, 128 scenes, clean paragraphs == structured scenes.
Source transcript saved (`00-source-transcript-wealth-logic-original.txt`, 3,208 words, pulled with
`gemini-3.5-flash`). Structure follows Wealth Logic beat for beat: install day → the warranty folder's
three clocks → year-10 good news → car analogy → four clocks (inverter / installer / roof / tariff) →
year-10 total → was it worth it → the neighbour with microinverters → year-nine checklist → CTA.
UK swaps: no tax credit (0% VAT to 31 Mar 2027), Feed-in Tariff in place of net metering, SEG for new
installs, GivEnergy's April 2026 administration, and the Insurance-Backed Guarantee — which makes the
UK "installer vanished" outcome genuinely less bleak than the US original.
⚠️ **3 named characters (Tom, Emma, James) in a single-journey episode**, where the character rule says
0–1 for an explainer. Done deliberately to mirror the source (Curtis, Lisa, Sam) under Sham's
"follow the Wealth Logic scripts as priority" instruction. Within the hard ceiling of 4. Flagged to Sham.
Awaiting approval before Stage 4.

**Stage 4 DONE (24 Dec 2026).** 128 image prompts, 1:1 with the script's 128 scenes, consecutive 1–128.
Monkey in 85 scenes (66%, inside the 60–80% band), always mid-action with a prop. 43 stat-dominant scenes
carry no Monkey. `00b-character-references.txt` created — Tom (amber), Emma (teal), James (navy), with the
scene map and a note that James never shares a frame with Tom or Emma. Policy sweep clean: no anatomy or
distress words, no $ or €, no suit colour, no channel branding, no "a monkey". The car analogy deliberately
says "car shell"/"bodywork" rather than "body", which is a Flow trigger word.
Not yet handed to Sham for generation — that comes after Stages 5 and 6.

**Stage 5 DONE (24 Dec 2026).** `narration.mp3` — 12:24 (744.7s), 2,098 words, **169.0 wpm absolute**,
inside the 165–171 target. 14 chunks; batch median came in at 187 wpm so the 170 ceiling applied and 12 of
14 chunks were slowed. Chunks 6 (158 wpm) and 7 (169 wpm) were already at or under the ceiling and were
kept at natural pace, so there is a mild pace dip around those two — acceptable, and slow chunks are never
sped up by rule. Drive: 1ScciO7QS8eZglpCpun5048-8v-wQBV2n. Chunk WAVs preserved in `tts_chunks/`.
⚠️ **Doc inconsistency worth fixing:** `mf-2-script`'s STRUCTURE.md still says 1,900–2,100 words is
"14–16 min at ~130 wpm", but the real ceiling is 170 wpm, which puts 2,000 words at ~12 min. Every episode
will land ~3 minutes under what the script spec claims. Raised with Sham, not yet changed.

**Stage 6 DONE (24 Dec 2026).** aeneas forced alignment ran clean on python3.11 — **128 CSV rows == 128
clean-script paragraphs == 128 image prompts**, total 744.68s against 744.77s of audio, scene durations
2.08–11.32s. CSV: 1lfhIUV7c2WnOhG0QYqxkpc5QZ65AzqgO. SEO package `06-seo-metadata.txt`
(1s3bfH3KJUGKbSOvovFdqcOE-0et78Ap6): 574-word description opening on the exact-match phrase "solar panels
uk", 14 chapters from REAL timings (not word-count estimates), 12 tags, 3 hashtags, pinned comment and
community post. Playlist topic is **property** (house subject → Property, Cars & Tax + The Real Math).
**Short NOT built** — asked Sham first per the standing rule.

**Doc correction (24 Dec 2026).** `mf-2-script/references/STRUCTURE.md` and its `SKILL.md` claimed
1,900–2,100 words = "14–16 min at ~130 wpm". The real TTS ceiling is 170 wpm, so 2,000 words is ~11:45.
Corrected both, with a warning block telling future sessions NOT to pad a script to chase runtime. Evidence
used: our own long-forms — strong retainers cluster at 11–13 min (PCP 13:03 at 63%, Annuity 11:13 at 61%),
median long-form 11:21, and both retention failures (SpaceX 13:38 at 9%, Day Trader 11:46 at 7.7%) sit
mid-range, so length was never the cause. Honest caveat recorded: on absolute WATCH TIME longer still wins
(PCP 8.2 min, Rent vs Buy 15:33 at 51% = 7.9 min), so the case for ~12 min rests on retention percentage,
which is what drives YouTube's push — not on minutes watched.

**Solar episode — Stage 4 images, split API/Flow (24 Dec 2026).** Folder
`1VupaCjR5PstfVx5YJbej3Mu8anzIG8XY`, `Images` subfolder `1X1uzDs_JzI--65WSdKpR033NufG9uE5K`.
**74 of 128 generated on the API (Flash) and uploaded**; scenes 1–66, 76, 89, 104–106, 108, 110–111.
That covers **every Tom/Emma/James scene**, which were the ones at risk from the anchor bug.
The run stopped twice on the Gemini spend-cap throttle and finally on **HTTP 402, prepayment credits
depleted** — a funds problem, not a code fault. **Remaining 54 handed to Flow**:
`04-image-prompts-REMAINING.txt` id `1Vss6PODofPKh73OP4jBlXr7h3-qHA8wI`, scenes 67-75, 77-88, 90-103,
107, 109, 112-128, all Monkey-only, policy-swept clean. Its header was rewritten for a part-batch —
the standard header tells Flow to rename images `001, 002, 003…` in order, which on a non-consecutive
set would have silently desynced the whole video against the aeneas timings. NEXT: Flow images in,
then Stage 7 assembly.

**Solar images — 127/128 in Drive (26 Dec 2026).** The first Flow export silently contained only 38 of
the 54 requested; the images existed in the Flow project but did not make it into the zip. A second
export (`solar panel (2).zip`) held all 54. Both zips also carry the attached `Monkey_wearing_green_suit`
reference back out — discard it, it is not a scene. **Outstanding: scene 85 only**, rejected because
Flow invented a payback table in US dollars. **Known imperfections shipped-or-pending:** 93, 99 and 121
lack Tom and Emma (Flow was run from the prompt file before they were added, and the re-export returns
byte-identical images, so these need regenerating to fix); 117 and 118 render 'THREE' and 'FOUR' in
outlined gold while 115 renders 'TWO' in black, so the counted sequence is visually inconsistent; 96 has
a stray human hand holding a pen and a grey background (the grey is harmless — `image_prep.py` whitens
it during assembly).

**Solar episode UPLOADED (26 Dec 2026) — YT `GxssuctyEEM`** (https://www.youtube.com/watch?v=GxssuctyEEM). Folder `1VupaCjR5PstfVx5YJbej3Mu8anzIG8XY`. Title `Solar Panels UK — Worth It After 10 Years?`, 12 tags, description 3,859 chars, thumbnail applied (212KB), channel gate returned "Monkey See Money". Added to **The Real Math (UK)** and **Property, Cars & Tax (UK)**. MP4 `1NUcdM4KbeL8FZ8zo4rj8jMq_zV2LfCal`, 12:24.70 / 744.70s vs 744.68s audio, 128 scenes, karaoke subs, frame-verified. Images 128/128 after a split API(74)/Flow build; the first Flow export silently held 38 of 54 and a re-export fixed it. **PUBLISH: Monday 28 December 2026 16:00 GMT** — moved twice on 26 Dec: first Wed 6 Jan -> Sat 2 Jan when Sham set the two-a-week Wed+Sat cadence, then Sat 2 Jan -> Mon 28 Dec at his request. Monday is NOT a cadence slot; it was chosen to get the episode out sooner, and it lands two days before the housing episode on Wed 30 Dec. YouTube processing confirmed `succeeded`/`processed` before the move. **NO SHORT this episode.** ⚠️ **OUTSTANDING: there is NO go-live comment task** — Sham declined its creation, so the pinned comment in `06-seo-metadata.txt` must be posted BY HAND on 2 Jan, and pinned in Studio (the API cannot pin regardless). ⚠️ Known: the spoken sign-off says "Monkey Finance", not the channel name "Monkey See Money" — Sham chose to leave it rather than re-run TTS; it will recur in any episode reusing this outro.

**Solar episode — STAGE 10 CLEANUP DONE (26–27 Dec 2026).** Images re-counted at **128/128 before**
trashing anything; `solar panel (2).zip` (21 MB) trashed from the `Images` folder and the folder
re-counted at 128 with **zero non-image files left** (the earlier `solar panel.zip` was already gone).
Episode folder moved to **Completed** (`1cDd34RWgXFKzpLZ--d5JfUIocu5pZJGR`) and `parents` read back to
confirm. 49 MB of local build artifacts removed (128 `seg_*.mp4` + `video_kb.mp4`); none were tracked.

**⚠️ TRIGGER AUDIT (27 Dec 2026) — FOUR PROBLEMS FOUND, NONE FIXED, ALL NEED SHAM:**
1. **Solar go-live `trig_01Qyt7YNWjD3z4xPyaPeZRUn`** (Mon 28 Dec 16:10) — `mcp_connections: []`. Connectors
   were passed at creation and the server did not store them. Without Drive it cannot restore `token.json`,
   so it cannot authenticate. It will also start **without the repository**, so its `EPISODES.md` handoff
   cannot run either.
2. **Housing go-live `trig_014RUPdobScPiDsHBwM7C9Tf`** (Wed 30 Dec 16:10) — same: `mcp_connections: []`,
   **despite its own prompt asserting "this task HAS the Google Drive connector attached".** The prompt is
   wrong. It will fail exactly as the 23 Dec salary task did.
3. **Weekly review `trig_01M7LBCSZNm994FEigiwH3Es`** — still no connectors. Its 21 Dec run lasted **16
   seconds** and reported SUCCEEDED; no Learnings Log entry and no commit exist for December, so it has
   been a silent no-op. This is why the doctrine's evidence base is stale since October.
4. **Wednesday kickoff `trig_01NmJM7GJgyFiNsh8XonECFb`** — has connectors and works, but its stored prompt
   is **doctrinally stale on two counts**: it still orders "character-driven X vs Y … NO explainers", which
   the 24 Dec source-fidelity override replaced, and it is a **once-weekly** kickoff under a now
   **twice-weekly** cadence, so it will only ever feed one of the two slots.
Also noted: `trig_01AC35gDc3p92K4ysoWUWDrN` is a disabled duplicate of the growth-comments task, harmless
but dead. The live growth-comments task `trig_01CfXW5rP3ZuVEhEnFrvfacj` has its connectors and runs fine.
**Connectors cannot be added from a session — only Sham can, per task, in the claude.ai routines UI.**

**DAILY PINNED-COMMENT TASK CREATED (27 Dec 2026) — `trig_01Rd6MCtqSHWvK5CgfTuhRW1`**, every day 17:12 UK.
Replaces the per-episode go-live task, which failed on three consecutive episodes. Dedupes on our own
authorChannelId, so running it daily cannot double-post. **Created with `mcp_connections: []` as always —
Sham must switch Google Drive on once at https://claude.ai/code/routines/trig_01Rd6MCtqSHWvK5CgfTuhRW1
before it can do anything.** NOTHING WAS DELETED: the solar (`trig_01Qyt7YNWjD3z4xPyaPeZRUn`, Mon 28 Dec)
and housing (`trig_014RUPdobScPiDsHBwM7C9Tf`, Wed 30 Dec) one-shots were deliberately KEPT as a safety net,
because the daily task is inert until its connector is ticked and deleting them would have left those two
episodes with no comment at all. They are one-shots and disable themselves after firing. The disabled
duplicate `trig_01AC35gDc3p92K4ysoWUWDrN` was left alone: it is bound to this session as its persistent
session, and a session cannot delete the task bound to it — it is disabled and harmless.

**WEDNESDAY KICKOFF PROMPT UPDATED (27 Dec 2026) — `trig_01NmJM7GJgyFiNsh8XonECFb`.** Two stale rules
removed and one added. (1) It still ordered "character-driven X vs Y … NO explainers", which the 24 Dec
source-fidelity override replaced — it now says to adapt the Wealth Logic video's ACTUAL structure and
explicitly NOT to reject a single-journey or explainer format. (2) It asked for ONE topic a week; it now
asks for **TWO, one per slot (Wed + Sat)**, chosen as a non-cannibalising pair with the stronger topic on
Saturday, ideally one Investing and one Property so they file to different playlists. (3) Added a capacity
warning telling it to say so plainly if the week looks undeliverable, since images (~128/episode, by hand
in Flow) are the real constraint. Schedule unchanged (Wed 07:52 UK) and its three connectors (Drive,
Gmail, vidIQ) survived the edit — verified in the response. Next run Wed 30 Dec picks for Wed 6 + Sat 9 Jan.

**DEAD SCRIPTS DELETED (27 Dec 2026).** `create_video.py`, `create_video_from_clips.py`,
`generate_prompts_car_finance.py`, `generate_srt.py` — all recoverable from git history. Checked for
references first, which surfaced a worse problem: `mf-5-seo/references/SEO.md` carried a whole
"Closed Captions & SRT Files" section telling a session to RUN `generate_srt.py`, to calculate
timestamps **proportionally at ~130 wpm** (banned — aeneas only), and *"if the script doesn't exist
yet, create it as a next step"* — which would have had the next session rebuild the script we had just
deleted. Section replaced with an explicit do-not-generate note.

## ⏳ IN FLIGHT — How Much Do You Need To Retire UK? (Wed 6 Jan 2027, 16:00 UK)
**Folder:** `1kCihIBZxVv4xh4GqU1u5y4u6Lu8_SwBJ` · `01-trend-report.md` = `17K8xh74Xse-bPrk_-04ubn3ScZpXgAY5`
**Stage 1 complete and APPROVED by Sham 27 Dec 2026.** Next: **Stage 2, the packaging gate**
(title + thumbnail via `mf-5-seo`), which must be approved BEFORE any script.
- **Source video (blueprint):** Wealth Logic "You Can Stop Saving Once You Hit This Amount
  (Here's Why)!", 21 Aug 2026, 90,310 views = **7.9x their median of 11,462**. Single-journey
  explainer — follow its actual structure per the 24 Dec source-fidelity override, do NOT reshape
  it into a 2-character comparison. Transcript via Gemini is mandatory before Stage 3.
- **Demand (vidIQ, GB, 27 Dec):** "how much do you need to retire uk" volume 56, **competition 20**,
  5,672 searches/mo. Supporting: "retirement planning uk" 60/22/11,236; "how much do i need to
  retire uk" 53/16/3,430.
- **Rejected:** EV battery after 10 years — their hottest format (hybrid 14.3x, Tesla 9.2x) but
  "electric car battery replacement cost uk" is **under 750/mo**, and EV vs Petrol is already
  published. Net worth by age — under 750/mo for the UK phrase. Housing-crash stages — parked.
- ⚠️ **RISKS, both unresolved:** (1) adjacent to ISA vs Pension, Annuity vs Drawdown and Pension
  Tax 2027 — near ground, not new ground. (2) **A ranking may out-pull a target number** —
  Damien's "Average UK Savings By Age" did 902,447; it was passed over ONLY because the salary
  ranking shipped 23 Dec. **It is the strongest backlog item — give it a Saturday slot.**
- ⚠️ **Thumbnail blocker for Stage 2:** `gen_images_api.py --thumbnail` needs the Gemini API,
  which returns HTTP 402 (no credit). The thumbnail must come from Flow, or the project needs
  funding at https://aistudio.google.com/projects.
- ✅ **STAGE 3 COMPLETE 27 Dec 2026 — script written.** `02-narration-script-structured.txt` (`1cvADQ-DEJELQZOpfIoTEsFLhUog5mNaY`), `03-narration-script-clean.txt` (`1WAC7Ge5Y6KrRC_nZ45byfbIq0DVyCOuV`). **1,971 words, 116 scenes**, every scene 5-29 words, numbered steps each start their own scene, subscribe CTA and sign-off each their own scene. Transcript `00-source-transcript-wealth-logic-original.txt` = `1pkVLfRoh-D600voeHcJz_0FkTRL4EpG0` (2,879 words).
- **Characters: Emma (over-saver) and Aisha (stopped early)** — 2 named, the hard max for a comparison, and NOT Emma+Sarah. The source's own structure is a two-person story, so source fidelity and our character cap agree.
- **The source has a BUG we did not copy:** at its 75% mark it says *"This is where Marcus enters the picture: the one who ran the actual numbers"* and then never mentions Marcus again. A third character introduced and dropped. Following the source faithfully does NOT mean copying its mistakes.
- **UK maths — all computed, none estimated.** 5% real return (NOT the source's 7%, which is US equity history; 5% is the UK planning assumption and the conservative choice), 4% SWR. **The UK twist that carries the episode: the State Pension.** Full new rate 2026/27 = £241.30/wk = £12,548/yr, so a £32,700 moderate retirement (Pensions UK 2026) needs a pot of £503,800, not £817,500 — the target falls by £313,700. Coast multipliers at 5%: 40yr x3.55 / 30yr x5.78 / 20yr x9.42 / 10yr x15.35 / 5yr x19.59. Emma crosses at 37 (£125,779 vs £116,568 needed), is 39 now with a £30,655 surplus and £20,000 contributed past the line. Aisha is £39,505 short at 35; £2,500/yr (£208/mo) clears it.
- ✅ **STAGE 4 COMPLETE 27 Dec 2026 — 116 image prompts, 1:1.** `04-image-prompts.txt` = `1x38MCG49-fSXGDE2BCbQdv_sEv_bKq0s`, `00b-character-references.txt` = `1r5QiY-j5ppFqjn3q_YQumBDvP__mcaCa`. Verified: numbering 1-116 contiguous, mandatory opener and 60% rule on every prompt, Monkey in 71/116 (61%, target 60-80%), no £-to-$ slips inside the prompts, no suit colour, no branding, zero policy triggers, and no scene naming a character without that character in its prompt. Emma 16 scenes, Aisha 11.
- **Three defects caught in the Stage 4 self-check, not by Sham:** (1) a duplicated "COAST NUMBER name plate" description put every prompt from 45 onward ONE SCENE OUT OF STEP with the script — it would have mismatched roughly 70 images against the narration and the aeneas timings; (2) Monkey was at 45%, below the 60% floor, fixed by adding him as presenter to 20 stat-only scenes while leaving the biggest reveals (26, 34, 76, 87, 102) monkey-free so the number dominates; (3) scene 96 named Aisha without her in the frame. **The 1:1 alignment check is the one that matters — run it every episode.**
- ✅ **STAGES 5 + 6 COMPLETE 27 Dec 2026.** `narration.mp3` = `1ph-F5UHb9VPYjTWHybDZD1g-ncMz3vH8` (11:41, **168.6 wpm absolute**, inside the 165-171 target; 12 of 14 chunks were slowed to the 170 ceiling from 172-195 wpm, chunk 10 at 160 left natural). `audio_timings_new.csv` = `14lgOu7AgW3MU_rsLXSCGYxyVNAOzY3_i` - **REAL aeneas, 116 rows, total 701.40s vs audio 701.47s**. The three-way gate is clear: 116 CSV rows == 116 clean-script paragraphs == 116 image prompts. `06-seo-metadata.txt` = `1AoWrl5jIRBpUS7fMMk2jYZvma-PCKtc-` with 15 chapters off the real timings (a 16th at scene 87 was dropped - 11 seconds long, legal but useless). Watch-next: `yLurssP98bg` and `5VBrrgEGkWI`. Upload with `--topic=invest`.
- **Remaining before assembly: the 116 images.** Prompts and character links are ready in `04-image-prompts.txt`; Flow generation is Sham's step.
- ✅ **STAGE 7 COMPLETE 27 Dec 2026 — video assembled and frame-verified.** `2026-12-27 — How Much Do You Need To Retire UK.mp4` = `1YSheSygNBiDjp2z2f70rezIy2g9oEFk1`, 11:41, 1920x1080 H.264, 29.3 MB, karaoke subs (1,972 events), Ken Burns on every 2nd scene. Frame-verified at 0:12, 5:20 and 11:35 — each frame matches its narration line, so the image order is right.
- **Images: the Flow export arrived as a 42 MB ZIP, not loose files.** Extracted 119 files = 116 scenes + 3 of Flow's own character reference renders. Scenes 1-116 complete, no gaps, no duplicates. Uploaded individually to `1yMnFLS9JYbFundU4nyQXOZar0JZb6W8w`. **The zip is still in that folder — trash it at Stage 10 and re-count.**
- ✅ **STAGE 8 UPLOADED + STAGE 10 CLEANUP DONE 28 Dec 2026. EPISODE COMPLETE.** YouTube **`ySuood5l9II`** (https://www.youtube.com/watch?v=ySuood5l9II) — private, **scheduled Saturday 2 January 2027 16:00 GMT**, title `How Much Do You Need To Retire UK? (The Real Number)`, `defaultLanguage`/`defaultAudioLanguage` both `en-GB`, thumbnail compressed to 173KB and applied, channel gate returned "Monkey See Money" before any bytes moved. **Both playlists inserted:** The Real Math (UK) `PLWBCBsmk0mFM` + Investing, ISAs & Pensions (UK) `PL1tiFvtxzWKNzL9L4EPrXt4M9ytEmv-KZ`.
- **Slot choice:** Wed 30 Dec was taken by housing `om5jt7uM9f8`, so Sat 2 Jan was the next free slot — and doctrine puts the stronger topic on Saturday (Wednesday scores negative). A retirement-number video in the first week of January also catches the new-year planning wave.
- **Cleanup:** Flow zip `Dec 27, 10_41 pm (1).zip` trashed and the folder **re-counted at 116 files / 116 images, nothing but images left**. Episode folder archived to Completed and `parents` read back to confirm (`['1cDd34RWgXFKzpLZ--d5JfUIocu5pZJGR']`). ~213 MB of local artifacts removed (none tracked; every TTS chunk is in Drive). **Trigger audit: nothing renamed this episode, and the standing daily comment task `trig_01Rd6MCtqSHWvK5CgfTuhRW1` now HAS the Google Drive connector** (Sham switched it on) and last ran SUCCEEDED 27 Dec 17:12 — so the pinned comment will post itself within 48h of go-live.
- ⏳ **Outstanding manual step: PIN the comment in Studio** once it posts after 2 Jan (the API cannot pin). No Short this episode (Sham, 27 Dec), so no Related-video step.
- ✅ **DECISION 28 Dec 2026 — SHIPPING WITH EMMA AND AISHA THE OTHER WAY ROUND. This is deliberate; do NOT 'fix' it.** In this episode the over-saver (narrated as Emma) is drawn with **Aisha's** artwork and the one who stopped at 31 (narrated as Aisha) is drawn with **Emma's**. Weighed and rejected re-running TTS to swap the names: the narration never describes either woman's appearance, no image carries a name, and each character is consistent across all her own scenes — so **nothing is perceptible to anyone watching this video.** The only cost is disagreement with `ELNNdlxXkyY` (23 Dec), where both appear correctly, and at 15 subs the shared audience is ~nobody. **I initially pushed to re-run the audio and was over-weighting tidiness; Sham pushed back and was right.**
- 💡 **The `00b` file CAUSED this.** Episodes with no `00b` (salary ranking, S&P) were fine, because Flow had only the images. Adding a `00b` with wrong text gave Flow something to contradict them with. The file is only safe now that its text is verified against the artwork.
- 👥 **NEW BINDING RULE (Sham, 28 Dec): two named characters = one man and one woman.** Men Tom/James, women Emma/Sarah/Aisha. Written into `CLAUDE.md`, `CHARACTERS.md` and `mf-2-script`. A mixed pair makes this class of swap visible in the first generated frame.
- 🚨 **CHARACTERS SWAPPED — root cause found 28 Dec 2026, Sham spotted it.** Flow drew **Aisha in all 16 Emma scenes and Emma in all 11 Aisha scenes** (27 scenes). **Cause: every one of the five descriptions in `CHARACTERS.md` was wrong** — it said Emma had dark hair (she is blonde) and Aisha long straight black hair (she has dark curly hair and brown skin). Flow gets the images AND that text, and **follows the text when they conflict**, so it matched 'Emma = dark hair' to Aisha's picture. Tom, James and Sarah were wrong too. **My first diagnosis was wrong** — I called it 'Aisha drifting from her reference' and recommended re-pointing her reference, which would have cemented the swap. **Fixed:** all five one-liners rewritten from the actual artwork, colour identities corrected, `00b` regenerated, and the stale 'never Emma + Sarah' rule corrected (Emma is blonde and Sarah dark — the pair that actually reads alike is Sarah + Aisha).
- ⚠️ **116 images needed** — 12 fewer than solar, after merging short beats. Still the binding constraint.
- **Sat 9 Jan is still unfilled** — the Wednesday kickoff task fires 30 Dec 07:52 and will pick it.
- **STAGE 2 APPROVED 27 Dec 2026.** Title: **"How Much Do You Need To Retire UK? (The Real Number)"** — exact-match phrase in the first 33 chars, UK modifies the retiring viewer. Thumbnail prompt saved as `07-thumbnail-prompt.txt` (`1qmWLGNDzsFw9MV-z8ZGenAtaIbsSZKpN`), approved by Sham.
- **Source thumbnail pulled and VIEWED** (new standing rule, 27 Dec): `00-source-thumbnail-wealth-logic.jpg` = `1BSgAz95O4vgtQGNJY6LwdHxBvhQw1gzt`, from `AK_tJKaG8mI`. Two differences from our v4 template, both deliberate: their host sits on the RIGHT (mirrored, so Monkey is right here, not left) and their punch word is RED TEXT on white rather than white-in-a-red-box (we kept our red box, Sham's approved standard).
- ✅ **THUMBNAIL GENERATED ON THE API 27 Dec** — `thumbnail` = `1y_qAP0DrQTciZZHqyfHOngYBF1pUoCxD`, 1376x768, 263KB, `gemini-3-pro-image`, first attempt, no re-roll. All nine text elements read correctly (YOU CAN STOP / SAVING / AT THIS NUMBER / WORK OPTIONAL / COASTING / HALFWAY / START / YOU ARE HERE / RETIREMENT: 100%), no dropped words, £ notes with no portrait, no flag, nothing overlapping the type band. ⚠️ One rule bent: Monkey's head is ~31% of frame height against the 25% ceiling — far short of the 45% that caused the rule, so shipped rather than re-rolled.
- **Earlier the same day the API was DEPLETED** (402 RESOURCE_EXHAUSTED on both Pro and Flash, while `models.list` returned 200, so key valid / billing empty). Sham added funds and the retry succeeded. Both Gemini keys are byte-identical, so there is only ever ONE project's quota — when it empties, nothing falls back and Flow is the only route.

## 2027-01-09 — How The Rich Use Debt UK  (Saturday slot)
Folder `1xNTOdVq0YDcTXLexGwN6QkhHz7DW6tew` · publishes Sat 9 Jan 2027 16:00 UK
- **Stage 1 ✅** Source: Wealth Logic `rCHYttyvaw8` "6 Ways Rich People Make Money With Debt",
  343,984 views = 30.0x their median (11,483). Demand: "how the rich use debt" 28,482/mo GB, +113.9%, comp 49.
- **Stage 2 ✅** Title locked: **How The Rich Use Debt — 6 Ways (UK)**. Thumbnail live
  (`1R7PaaSOmSeggZH6x2M3DvMdeGFKe2KqI`), house style, Monkey drawn waist-up by the model.
  Source thumbnail saved as `00-source-thumbnail-wealth-logic.jpg`.
- **Stage 3 ✅** Transcript `1-qj3IoSvlfDr6vuBVPkJoT13Fu9CbkSv` (3,095 words) — pulled via **vidIQ captions,
  not Gemini: the Gemini project is over its monthly spend cap (HTTP 429)**. Script
  `02-` `1h90FrdvDeSTG0tXCha3Vj8rTRr62zxdU` / `03-` `1kMqMndsF9RxQQYrfxUbpFLI6UHFvmPvH`.
  **2,099 words / 131 scenes, gate verified 131 == 131. NO named characters** (the source uses none).
- **Stage 4 ✅** `04-image-prompts.txt` `10U7SQwTlaqgNy7AYnMYgq6L70qLIrrCk` — 131 prompts, 1:1 with scenes,
  numbering contiguous, Monkey in **85 of 131 = 64.9%** (inside the 60-70% band), policy sweep clean,
  £ only, no character section in the file (no named characters in this episode anyway).
  131 images to generate by hand in Flow — the capacity risk on two episodes in eight days.
- Images subfolder `14BexMprdXoJRZtOtihbv6YINDW3Zr49D` created 30 Dec, awaiting Sham's Flow output.
- Gemini cap was raised by Sham on 30 Dec; both the text and TTS endpoints returned 200 and Stage 5 ran.
- **Stage 5 ✅** `narration.mp3` `1AP4tCopf3lHIBO4Yp62pHNYBmhtovh2I` — 12m22s, **169.6 wpm** (target 165-171, ceiling 170). 14 chunks, 12 pace-locked, backed up in `tts_chunks/`.
- **Stage 6 ✅** `audio_timings_new.csv` `1n-P7hJOiz2TadJ_DrtYtGoQPCYteXzJH` — 131 rows, total 742.44s vs audio 742.51s (0.07s drift). `06-seo-metadata.txt` `1IchG4mQRpQ8PZXDHA2EQUMFWIK37n9YI`, **description 2,442 chars** incl. chapters (target 1,800-2,500).
- ⚠️ **`parse_seo_metadata()` needs `PRIMARY ...:` on its OWN line with the title on the NEXT line.** Writing `PRIMARY: <title>` on one line makes the regex capture the line BELOW, so the parser returned ALT A as the title. Caught by asserting the parsed title before upload - do that every episode.
- **Images ✅** 131 uploaded to `14BexMprdXoJRZtOtihbv6YINDW3Zr49D`, no gaps, no duplicates. Zip trashed and re-counted. Flow's export also held 2 stray `Cartoon_monkey_in_green_suit_*.jpg` reference files - excluded.
- **THREE-WAY GATE CLEAR: 131 CSV rows == 131 clean paragraphs == 131 images.** Frame-checked 43 and 131: on-model, £ only.
- **30 Dec — image QA after the first assembly (MP4 `1Ewc-YfYj8I229eRBgziZ69QWCw40We1P` is NOT shippable):**
  - **Drift:** images 62-121 each showed the PREVIOUS line. Prompt 62 duplicated 61's "Step one. Buy" beat and scene 122 ("use the float") never had a prompt; the 132-count had been "fixed" by trimming the wrong prompt. Fixed in Drive: surplus 062 trashed, 063-122 renamed down one, new 122 added. **All 131 now verified by eye against their own narration line.**
  - **Dollar signs:** 10 found in the first sweep (13, 22, 31, 61, 63->62, 92->91, 97->96, 119->118, 124, 126) - re-run in Flow and placed. 107 re-made with correct 3.1% arithmetic. **8 more found in the full review: 15, 26, 38, 51, 83, 88, 101, 109** (51 also showed invented figures) - re-run file `04d-image-prompts-RERUN-8.txt` (`1f6CKCdjroZdSbhiSqPDEi7IqNT_PehOm`), WAITING on Sham.
  - `04-image-prompts.txt` (`10U7SQwTlaqgNy7AYnMYgq6L70qLIrrCk`) overwritten with the corrected numbering; passes `check_prompt_alignment.py` with 0 hard failures.
- **30 Dec - 8 re-runs placed (NNN_debt_fix2.jpg), all clean. Re-assembled: MP4 `147PH5ENojHlDfARvd2919OlXcXNfrgqK` (1920x1080, 742.5s, 32.3 MB). Frame check at 51/62/81/95/101/108/122/124/131: every image matches its line. Awaiting Sham's approval to upload.** Note: output is 742.46s, so the +5s last-scene linger did not survive the subtitle composite - investigate.
- **30 Dec - UPLOADED: `vNB2RxYNVgM`, scheduled Mon 4 Jan 2027 16:00 UK** (Sham moved it off the Sat 9 Jan slot; shipped with the un-held ending by his choice). Playlists: The Real Math + Investing. Pinned comment: standing daily task; Sham pins by hand.
- Outstanding: Stage 10 cleanup (trash the Flow zips in Images/, archive folder to Completed). Sat 9 Jan slot is now FREE.
- ⚠️ **Gemini API is over its monthly spend cap** — blocks TTS (`run_tts.py`) and `gen_images_api.py`.
  Sham must raise the cap at aistudio.google.com/spend before Stage 5 can run.
- Corrections made to the brief's own figures: stamp duty surcharge is **5%** (not 3%, raised 31 Oct 2024);
  UK 0% balance transfers run to **36 months** (not the US 18-21).

## 30 Dec 2026 — weekly kickoff task DELETED (Sham)
- `trig_01NmJM7GJgyFiNsh8XonECFb` (Wed 07:52 Stage 1 kickoff) deleted at Sham's request: it ran without the repo or vidIQ credit, skipped the demand and upload-list checks, and left no handoff here. Topics are now picked in a live session.
- Its last run left two PROVISIONAL Stage 1 folders in the Drive root, NOT approved and NOT demand-checked:
  - `2027-01-13 — New Build vs Old House UK (PROVISIONAL)` `14-YIecx2_cMvSVfma5oB8KvBQ_7xRtlF` (source aaASR9ze0N0, 90,986 views, 12.75x)
  - `2027-01-16 — UK Gilts Explained (PROVISIONAL)` `1FT_KdAdMxQs3DKtdNXtKJaqgTOS1XFFe` (source qsOWmT7yVeI, 776,553 views, 17.71x)
- Still running: daily pinned-comment poster, Mon weekly review, Mon/Wed/Fri growth comments, morning brief, one-shot housing go-live comment (30 Dec 16:10).
- **30 Dec — Drive root tidied (Sham).** → Completed: Gold vs Silver, Invest £5 A Day, Renting vs Buying, Average Savings By Age (scheduled 6 Jan). → Archive (`1xTY0ksZH8JAKAWmX1Io5h-lJ0Z9c0LZn`): AI Bubble Cracked, Oil Above £101, Overpay Mortgage (drafts), S&P 500 vs Global (parked), New Build + UK Gilts (provisional). Empty Budget 2026 folder trashed. Root now holds only infrastructure folders; new episodes start there.

## 2027-01-03 — UK Government Bonds Explained  (Sunday 3 Jan — moved from Sat 9 Jan by Sham)
Folder `1zBsz4ATnwo0-yR3aRf3T9a46od-jX8lc` · `01-trend-report.md` `1fYUgWkJJz_1vwKkbgHOBA-kBD1efTqNw` · publishes Sat 9 Jan 2027 16:00 UK
- **Stage 1 ✅ APPROVED by Sham 30 Dec.** Folder renamed to `2027-01-09 — UK Government Bonds Explained`. Source: Wealth Logic `qsOWmT7yVeI` "If You Don't Understand Bonds, You Don't Understand Money", 776,967 views = **67.7x** their median (11,485 across 245 long-forms). Biggest WL hit not yet made by us (own uploads paged: 58 videos, nothing on gilts/bonds).
- Working title (Sham: lead with "UK government bonds", keep it short): **UK Government Bonds Explained (Gilts)** (37 chars). **Demand backed by `check_demand.py` 30 Dec:** YouTube GB autocomplete suggests "uk government bonds explained" under BOTH "uk government bonds" and "uk bonds" — exact match for the title. "gilts" alone pulls noise (giltspire, gilt sun sign). Volume still unmeasured (vidIQ out of credits).
- **Demand = PROXY only.** vidIQ had 3 credits (needs 5); Google Trends/autocomplete blocked by proxy. Evidence is UK videos on the subject: Mitch Shoesmith 160k (Sep 26), Martin Lewis 134k (Oct 26), PensionCraft 105k + 65k (1 Dec 26). Re-run vidIQ GB keyword check after midnight UTC before Stage 2.
- **Risks:** explainer format (our explainers died); clone-farm UK gilts video got only 10,077; Martin Lewis/PensionCraft own the terms; cash-ISA-limit status for Apr 2027 conflicts between sources — verify on GOV.UK at Stage 3.
- Rejected: New Build vs Old House (7.9x, UK subject taken at 198k), Hybrid After 10 Years (UK clone live 27 Dec), Leasing vs Buying (overlaps PCP `AlBiKr1LkiE` → retitle candidate).
- **Stage 2 drafted 30 Dec, AWAITING APPROVAL (nothing generated yet).** Titles: PRIMARY `UK Government Bonds Explained (Gilts)` · ALT A `UK Government Bonds Explained — Why Gilts Control Your Money` · ALT B `UK Government Bonds Explained: Are Gilts Better Than Cash?`. Thumbnail REVISED same day (Sham: WL source is one of their older thumbnails — keep its feel, make it look like OUR recent ones): UK GOVERNMENT BONDS / [CONTROL EVERYTHING], Monkey left waist-up with a knowing smirk beside a UK GILT certificate whose red puppet strings run to labelled MORTGAGES / SAVINGS / PENSIONS / STOCKS. Curtain dropped as dated; 'controls everything' idea kept via the strings.
- ✅ **Thumbnail GENERATED 30 Dec** — `thumbnail` = `1IM9KyboUygiVl3BIXY8z0Cruj7NK4r9d`, 1376x768, Pro, first attempt, no re-roll. All 7 text strings read correctly, £ only, no flag, nothing over the type. Nit: Monkey points at his own lapel rather than the certificate (he holds it in the other hand) — left as is. **Stage 2 ✅ APPROVED by Sham 30 Dec ("that thumbnail's banging").** Title locked: **UK Government Bonds Explained (Gilts)**. Next: Stage 3 script.
- **Stage 3 ✅ APPROVED by Sham 30 Dec.** Transcript `1T2HdIll3T7sAkdKvdukRRbK90Qn6KxXz` (Gemini, 2,768 words). `02-` `1TlhvgHVmSwp-6Q2NoQHoiJH7nEPsrWoy` / `03-` `1bQWvXDZ-fO4aE656OnIzeFbmbU3WhEa-`. **2,078 words / 132 scenes, gate 132 == 132.** Source's 16 beats followed in order; one named character, **Tom** (replaces 'Brian'). UK swaps: mortgage pricing via market rates tracking gilts (avg 2/5-yr fix ~6%, Moneyfacts start Dec), Tom's £250k/25yr maths, Jul 2021 2.52% → Jul 2023 6.86% (Moneyfacts), 2022 gilt funds -21.8% / index-linked -33.9% / 60-40 fund -10.5% (ii, to 16 Dec 2022), mini-budget (30-yr +1.3pts in 3 days, BoE £19.3bn), CGT-free gilt gains + low-coupon twist. Debt £3.1tn, interest £124bn (OBR Oct 2026). 10-yr gilt ~5.03% (21 Dec), Bank Rate 4%, 30-yr hit 6% in Oct (first since 1998).
- ⚠️ Script risks: the yield-curve recession record is AMERICAN (stated as such); the 'more than defence' line is not checked against a 2026 defence figure (huge margin, £124bn vs ~£60bn); cash ISA limit deliberately left out (status of the £12k cut is still legally unclear).
- **Image prompts drafted 30 Dec (written as the OLD Stage 4, before the renumber — now Stage 6), AWAITING APPROVAL.** `04-image-prompts.txt` `1rmdE450EvGLIBCQPd4VzOrR_jlCmSyzH` — 132 prompts, 1:1, `check_prompt_alignment.py` 0 failures / 0 warnings, side-by-side read in full. Monkey in **83/132 = 62.9%**. Tom in all 8 scenes that name him (38, 42, 44, 48, 50, 57, 113, 116) plus 39, 40, 45, 47, 52. One unnamed older woman (75). Policy sweep clean. No 00b file (single character; Sham uploads Tom.webp + Monkey.png to Flow himself). **Next under the NEW numbering: Stage 4 TTS → Stage 5 timings + SEO → re-check these prompts against the final scene list (fix any scene a merge changes) → Flow handoff.**
- **Sham, 30 Dec: run every stage in THIS session, never spawn a new one** — CLAUDE.md token rule updated. `07-thumbnail-prompt.txt` `1MPkLHhMlnJJ944j6K4Avt0-8l-pgqNSA`, source thumb `1cRHaYCDirfUY4oRnMTrm-U-NsOUiPNoT` (WL: one-line red+black headline, presenter centred at a curtain-revealed BONDS certificate, labelled objects in side columns, no red box/arrow/bottom band).
- Housekeeping: the debt folder `1xNTOdVq0YDcTXLexGwN6QkhHz7DW6tew` is still named "2027-01-09 — …" though it publishes 4 Jan — rename. The provisional `2027-01-16 — UK Gilts Explained (PROVISIONAL)` folder in Archive is superseded by this one.
- **30 Dec — pipeline RENUMBERED (Sham): 4 TTS, 5 timings + SEO, 6 image prompts (after timings).** Scheduled-task audit done: the 4 enabled tasks (daily pinned comment, growth comments Mon/Wed/Fri, Monday weekly review, morning brief) name NO stage 4/5/6 and only file names that did not change (`06-seo-metadata.txt`, `mf-3-images/`). Nothing to update.
- **Stage 4 (voiceover) ✅ APPROVED by Sham 30 Dec.** `narration.mp3` `1fmlWgqqZNe-1OFDY-nC1hwdwY57xJZhm`, 14 chunks in Drive `tts_chunks/`. **First run had a TRUNCATED chunk 7 (309 wpm raw: Gemini skipped words, and pace-lock slowed the gap into a fake 170).** Regenerated; chunk 7 now 174 wpm raw, 162 words. `run_tts.py` now rejects any chunk above 230 wpm raw (retries at generation; aborts the merge if a resumed chunk is bad).
- **Stage 5 ✅ APPROVED by Sham 30 Dec.** aeneas reinstalled on the rebuilt container (python3.11 sequence from LEARNINGS, verified on a real 2-line alignment). `audio_timings_new.csv` `1fd4xwVgSjS7roUlH3TCpTFwil7wrFlh5` — **132 rows == 132 paragraphs == 132 prompts**, 743.84s vs audio 743.90s. `06-seo-metadata.txt` uploaded (id in Drive), 17 chapters off real timings, **description 2,332 chars incl. chapters**, parser returns the locked title. Watch-next: vNB2RxYNVgM, 0vTEAYdeiY4, lB5opl7lE_w. Upload with `--topic=invest`. **Stage 6 (image prompts): already written and scene count unchanged at 132, so no prompt needs redoing → Flow handoff once Sham approves.**
- **Image prompts (Stage 6) approved with Stage 5; Flow handoff 30 Dec.** WAITING on Sham's 132 images. Next: upload to an `images/` subfolder, run `review_image_sheets.py` (every image vs its line, £ check), then Stage 7 assembly.
- **30 Dec — images back from Flow (Nano Banana 2.1 — Sham's 3 allowance was used up).** Zip `gov bonds.zip` held 131 numbered + scene 42 unnamed ('Worried man reading…', identified by eye) + 2 Flow reference renders (Tom, Monkey — excluded). **All 132 uploaded as `NNN_gilts.jpg` to Images `16xALZdwYH31sfTVNUJX3lNIF_peVpmSB`.** Full eye review via `review_image_sheets.py` (15 sheets): **zero $ or € anywhere**, Tom on-model in all his scenes, every image matches its line. **2 to re-run:** 48 (loan document reads 'AMOUNT: £5,000', Tom's loan is £250,000) and 93 (Monkey tiny in a mostly empty frame). File `04b-image-prompts-RERUN-2.txt` `1Ur0ohWk3k5q9RkmoeWNAGnMonUYdq8CN`. Optional cosmetic: 103 (stray second green arm), 130 (glowing-bulb face). Zip still in Images — trash at Stage 10.
- **30 Dec — 48 + 93 regenerated on the API (Sham authorised in his message), Flash, anchors Monkey.png + Tom.webp.** 93 first try. 48 needed a second Flash run: the first had the right £250,000 but **no Tom, although the line names him** — the original prompt only said "Tom's loan document", which passed the 'Tom' text check while drawing no Tom. Both swapped into Images; folder holds 132 unique `NNN_gilts.jpg` + the zip. **Ready for Stage 7 assembly.**
- **Stage 7 ✅ APPROVED by Sham 30 Dec.** MP4 `2027-01-09 — UK Government Bonds Explained.mp4` `1gZt_XyfWR9rbMRp_XP9lcpNPAIcgxG8x` — 1920x1080 H.264/AAC, 34.5 MB, **748.87s incl. the 5s end hold (survived this time)**, karaoke subs 2,079 events, KB every 2nd scene. Frame-verified at scenes 2, 48, 93, 125 and the end hold: all match. **First render died at scene 129 with a Drive 401** — `create_video_kb.py` reused a cached access token with >60s left; fixed to require >900s and to refresh-and-retry once on a 401.
- ✅ **STAGE 8 UPLOADED 30 Dec — `MlUe0bTldqk`** (https://www.youtube.com/watch?v=MlUe0bTldqk), private, **scheduled SUNDAY 3 January 2027 16:00 GMT** (Sham chose this Sunday over Sat 9 Jan; Sunday is vidIQ's best day, but it makes Sat 2 / Sun 3 / Mon 4 three days running). Channel gate passed, thumbnail 182KB, both playlists inserted (The Real Math + Investing). Drive folder renamed `2027-01-03 — UK Government Bonds Explained`. **Sat 9 Jan is FREE again.** Pinned comment: standing daily task posts it; Sham pins by hand. Outstanding: Short? (ask), Stage 10 cleanup (trash `gov bonds.zip`, archive folder), debt folder still misnamed `2027-01-09 — How The Rich Use Debt UK`.
- ✅ **STAGE 10 CLEANUP DONE 30 Dec. EPISODE COMPLETE.** No Short (Sham). `gov bonds.zip` trashed; Images re-counted at **132 files, all `NNN_gilts.jpg`, 132 unique**. Folder archived to Completed and `parents` read back (`['1cDd34RWgXFKzpLZ--d5JfUIocu5pZJGR']`). Debt folder renamed `2027-01-04 — How The Rich Use Debt UK` (already in Completed). ~104 MB of local artifacts removed (all backed up in Drive). Trigger audit already done after the renumber: nothing to change. ⏳ Outstanding manual step: **pin the comment in Studio** once the daily task posts it after Sun 3 Jan 16:00.

## 2027-01-09 — Don't Pay Cash For Your Next Car UK  (Saturday slot)
Folder `1WWVaA5kpKCR3i7oG34-UxSixM2a5-jMP` · `01-trend-report.md` `1x1Rq468vyqtWOdbxi6ZGTw63LwciZy_M` · publishes Sat 9 Jan 2027 16:00 UK
- **Stage 1 ✅ APPROVED by Sham 30 Dec.** Source Wealth Logic `XkViL3-sR84`, 613,678 views — their #5 and the most popular one we have not made (Sham: "we need the most popular"; dividends AR_PNdSLfDY 154k was dropped). Demand via check_demand.py: 'pay cash for a car' under 2 GB autocomplete seeds; UK clones 67k + 18k.
- Working title `Don't Pay Cash For Your Next Car (UK)`; `--topic=property`.
- ⚠️ Risks: overlap with our PCP vs Buying (`AlBiKr1LkiE`) — keep it cash vs CHEAP finance; clone farm owns the verbatim UK title; verify US dealer-kickback claims for the UK.
- **Lesson (Sham, 30 Dec): rank the source channel by RAW VIEWS and work down the list, skipping what we've made. Don't lead with the median multiple.**
- **Stage 2 drafted 30 Dec, AWAITING APPROVAL (nothing generated).** Source thumb `1kd-kazY6pF4rJIzNzdiRRN-ydXx83cqM` (WL: NEVER PAY / CASH in red text, arrow to a red sports car, host pushing back a cash stack). Our v4: NEVER PAY / [CASH], Monkey left waist-up with a stop palm at a £50 stack banded YOUR SAVINGS, red UK hatchback with £25,000 windscreen sticker + 0% FINANCE sign. Titles offered; **Sham chose ALT A: `Pay Cash For A Car Or Finance It? (UK)`**. Thumbnail: Pro draw had an OFF-MODEL Monkey (flat vector, gold M as a round pin); fixed with ONE Flash Monkey-only generation composited into the left third. Awaiting Sham's OK on the composite before saving as `thumbnail`. Car keeps a VW badge — Sham: "car is fine".
- **Stage 2 ✅ APPROVED 30 Dec.** Title **Pay Cash For A Car Or Finance It? (UK)**. `thumbnail` `1ESCI0h5O54aZtryhgMFB5SRMt3WRt3Q9` (Pro scene + Flash-drawn Monkey composited; VW badge left — Sham: car is fine).
- **Stage 3 ✅ APPROVED 30 Dec.** Transcript `1qFgAOcPN-cgCvYTs-HkF-q4b5F0j8KOo` (Gemini, 2,937 words). `02-` `1F2s0AWN3ImivZm1IZZ-BSJPu5x2IdmP5` / `03-` `1JfW4vXVKsa5El_WlI7uejE1S8llIA60r`. **1,922 words / 111 scenes, gate 111 == 111.** James (negotiator) + Emma (cash buyer). WL beats in order; UK swaps: dealer margin 5-7% new / 12-15% used (Car Dealer), manufacturer quarter/plate-month bonuses + pre-registration, F&I ~£1,350/car (Penske/Sytner via Autocar), 2021 FCA discretionary-commission ban, GAP commission 71% + scratch/dent 54% (FCA), paint protection £30-90 cost vs £200-500, **finance-only deposit contribution = the UK cash penalty**, ~9 in 10 private new cars on finance (FLA), early settlement keeps up to 58 days' interest (£20k @6.9% ≈ £220).
- ⚠️ Risks: James/Emma's £ figures are illustrative (say so in the description); Penske F&I figure's year unconfirmed; motor-finance redress scheme status conflicting — deliberately left out; some contributions may be clawed back on early settlement (script says check).
- **Stage 4 ✅ APPROVED 30 Dec.** `narration.mp3` `1dl5OECIDMqhPcChK7sQq2gyofYVppL26` — 11:18, **170.0 wpm absolute** (target 165-171). 13 chunks, raw 172-211 wpm, all pace-locked to 170. Chunks 5/9/10 (207-211 raw) were transcribed back with Gemini and compared word for word: **nothing dropped** (chunk 5's only 'gap' was £1,350 written as digits).
- **Stage 5 ✅ APPROVED 30 Dec.** `audio_timings_new.csv` `1jInzd_O-A2PFaxdRJIoaY2wc6ffUxA__` — **111 rows == 111 paragraphs**, 678.12s vs audio 678.22s. `06-seo-metadata.txt` `1iQUFPCDPw9XcuFf6-pW1xcaYVMUaG1wh`, **description cut 2,387 → 1,287 chars incl. chapters (Sham: way too long)** — 1-line hook, 3 bullets, 1 watch-next, 8 chapters, parser returns the locked title. Upload with `--topic=property --publish=2027-01-09`. Next: Stage 6 image prompts (111).
- **Gilts description trimmed 30 Dec (Sham): 2,332 → 1,398 chars, updated LIVE on `MlUe0bTldqk`** (title, tags, Sun 3 Jan schedule unchanged) and in Drive.
- **Stage 6 done 30 Dec, AWAITING APPROVAL.** `04-image-prompts.txt` (car folder) — 111 prompts, written AFTER timings (new order), `check_prompt_alignment.py` 0 failures (1 benign WARN: the word CASH in a speech bubble, prompt says no money drawn), all 111 pairs read. Monkey 68/111 = 61.3%. James is the subject in all 10 scenes naming him, Emma in all 8. Policy sweep clean. Then: Flow handoff (James.webp, Emma.jpg, Monkey.png).
- **Images reviewed 31 Dec.** Flow zip `car cash.zip` → 111 numbered images (+3 reference renders excluded), uploaded as `001_car.jpg`…`111_car.jpg` to Images `1Xv4VfMtroxrV1SdsaVfvVjMfbjaPDHKz`. All 13 `review_image_sheets.py` sheets read: every image matches its line, no `$`/`€`, James/Emma consistent (no swap). Faults: **109** drew a mechanical cut-away (engine/chassis) not profit layers; **57** invented on-the-road figures (£23,500/£650/£450). Re-run file `04b-image-prompts-RERUN-2.txt` `1dLAlG_7O-G1ppbHqv2spUnBnEMzGnNIe`. Minor, left: real VW/Ford/Toyota badges on several cars, scene 58 invented small fees. Sham chose to ship as is (no re-run).
- **Stage 7 done 31 Dec.** MP4 `1EoaJkmbux9dOT7WMzTdbloE5mvMFntdV` (683.2s incl. 5s hold, subs). Frame-verified at scenes 20/62/105, each matches its line. 
- **Stage 8 done 31 Dec.** YouTube `UBaneQWjQA0`, scheduled Sat 9 Jan 2027 16:00 GMT, channel verified, thumbnail set, in The Real Math (UK) + Property, Cars & Tax (UK). 
- **Stage 9 skipped (Sham: no Short). Stage 10 done 31 Dec:** `car cash.zip` trashed, Images re-counted 111/111; folder renamed `2027-01-09 — Pay Cash For A Car Or Finance It` and archived to Completed (parents read back). Triggers already audited this session after the stage renumber. **EPISODE COMPLETE.** Only outstanding: Sham pins the comment after go-live Sat 9 Jan (daily task posts it).

## 2027-01-13 — How To Start Investing In 2027 UK (Wed 13 Jan 2027, 16:00 UK)
- Folder `1HYfKLrKqQshTBxWCoPmsM9l04ZMOFlSC` (Monkey See Money root).
- **Stage 1 done 31 Dec, AWAITING APPROVAL.** `01-trend-report.txt` `10E_vHzUjnR7UiJMXmPRzMG0sU2YgdAmQ`. Picked by Sham on the vidIQ audit (start-investing-2027 breakout: Humphrey Yang 1.29M; small channels 121×/272×). Demand via check_demand.py: "how to start investing uk" and "how to start investing 2027" both autocompleted. ⚠️ Source is Humphrey Yang `pdsN6vcT7to`, NOT Wealth Logic (they have no such video) — Sham's call. First episode under the new first-60-seconds script rules. Next: Stage 2 packaging.
- **Stage 2 drafted 31 Dec, AWAITING APPROVAL.** Sham: replicate Humphrey Yang `pdsN6vcT7to` (1.29M, 26:40). Source thumbnail `00-source-thumbnail-humphrey-yang.jpg` `1Qm3QJWqLGfGfUlu_HFh5aNyIvwKhtPBE` (BORING / BUT IT WORKS. + portfolio card + arrow + host right). `07-thumbnail-prompt.txt` `1_EHfmHXbUGETQIRKVjCd4rcSOsfNqFK4` (not generated yet). Sham chose title A "How To Start Investing In 2027 (UK Beginner Guide)" and ~15 min (~2,500 words). Thumbnail: replicate his layout, Monkey on the RIGHT like his host, our text colours. Generation BLOCKED 31 Dec: Gemini monthly spend cap exceeded — retry after the 1 Jan reset or once Sham raises the cap.
- **Stage 3 done 31 Dec, AWAITING APPROVAL.** Transcript via vidIQ (Gemini capped) → `00-source-transcript-humphrey-yang-original.txt`. `02` `1Y-rNnIQIrFFQ0SSu1-TI6PQgm_Au1TSn`, `03` `1otVvJ6APXtT4CRyDV7C6BUARthK8GwoH` — **2,405 words / 172 scenes (~14.1 min)**, clean paragraphs == scenes. Emma only (single journey). First-60s rules applied. Thumbnail card figure changed to £1,146,941 (= the script's £500/month × 35y at 8%). Cash ISA £12,000 cut REMOVED from the script: reportedly scrapped in the Oct 2026 Budget (Revolut, Moneysupermarket). **Script APPROVED by Sham 31 Dec.** Thumbnail: Sham made it in Flow from the earlier prompt; ISA figure fixed locally to £1,146,941 / "£500 a month" → `thumbnail` `1Xvy2uAjNWHAPCuAudgXIFFNjpGNi_--c` (Flow original kept as `thumbnail-variant-flow-original.jpg`).
- **Stage 4 done 31 Dec, AWAITING APPROVAL** (Sham raised the Gemini cap). `narration.mp3` `1KKHIza6y6ZwD51et5rwtxCE-CivtkLFs` — 14:19, **168.1 wpm** absolute, 17 chunks, raw max 193 wpm; the truncation guard caught one chunk at 256 wpm and regenerated it. The 1 Jan reminder was deleted as no longer needed.
- **Stage 5 done 31 Dec, AWAITING APPROVAL.** `audio_timings_new.csv` `1AWAgpnplM-ygx-VBOz4Yo28n1Mmg1oAv` — **172 rows == 172 paragraphs**, 858.56s vs audio 858.65s. `06-seo-metadata.txt` `1YTiQVye_cMTpgBh12w05_Ja3yRNIIglV` — description 1,371 chars incl. 8 chapters, parser returns the locked title. Upload with `--topic=invest --publish=2027-01-13`.
- **Stage 6 done 31 Dec, AWAITING APPROVAL.** `04-image-prompts.txt` `17zFLWEqIIl6Xy9pPKjg-ce12OIJPCdPj` — 172 prompts, `check_prompt_alignment.py` 0 failures (1 benign WARN: scene 44 fee tag is a %), all 172 pairs read. Monkey 111/172 = 64.5%. Emma in every scene naming her. Brand/person names kept out of prompts (no Buffett, JP Morgan, company logos; generic sector tiles for scene 158). Images folder `1eGb-l43S3O109anTISdcsJvUahGYqEqn` (empty, for the Flow upload). Prompts APPROVED by Sham 31 Dec; he is generating in Flow. Next: review every image with review_image_sheets.py, then Stage 7 assembly.
- **Images reviewed 31 Dec.** Flow zip (`Dec 31, 11_05 am.zip`) → 172 numbered + 4 unnamed extras (excluded), uploaded as `001_invest.jpg`…`172_invest.jpg`. All 20 review sheets read: no `$`, Emma consistent. **Fault: 154** drew a phone product advert ('Great screen & camera… Only £349') instead of an order review. Optional: **155** shows 'AMOUNT £250' (script says £500). Re-run file `04b-image-prompts-RERUN.txt` `1DKlp_Jiwt6qkshGeBI8R_UJkBrV5UqCT`. Zip still in Images, trash at Stage 10. Sign-off rule changed for FUTURE scripts ("This is Monkey Finance, see you in the next one"); this episode keeps "I'm Monkey…" because its audio is final.
- **154/155 fixed locally 31 Dec** (Sham: 'fix locally and assemble'): 154 screen text replaced with CHECK ORDER / Amount £500 / Fund VWRP / Account ISA; 155 £250→£500. Drive files overwritten in place.
- **Stage 7 done 31 Dec.** MP4 `1E0e_llNKNdCy2NQ6UdYf_lmXt-by-SwO` (863.6s incl. 5s hold, subs). Frame-verified at 20/93/154.
- **Stage 8 done 31 Dec — BROUGHT FORWARD by Sham to New Year's Day.** YouTube `Wt9MNzCkdM8`, scheduled **Fri 1 Jan 2027 16:00 GMT**, channel verified, in The Real Math (UK) + Investing, ISAs & Pensions (UK). - **Stage 9 skipped (Sham: no Short). Stage 10 done 31 Dec:** Flow zip trashed, Images re-counted 172/172; folder renamed `2027-01-01 — How To Start Investing In 2027 UK` and archived to Completed (parents read back). No skill/stage renames this episode, so no trigger audit needed. **Stage 11 sweep run 31 Dec:** unchanged from this morning's sweep (Salary flat at 357 — stalled after day 3). **EPISODE COMPLETE.** Only outstanding: Sham pins the comment after go-live Fri 1 Jan 16:00. TTS also needs Gemini — blocked until the cap resets.

## 2027-01-13 — Better Off On Benefits UK (Wed 13 Jan 2027, 16:00 UK)
- Folder `1V6orlnH7LR5isYn40vDtxi1_LqEFrYC5`. Source: Wealth Logic `PJtTs-trsaA` "Are You Loosing For Going To Work In America?" (thumbnail "BETTER OFF ON WELFARE?"), 11,044 views = their median (1.0x), 20:45. Sham picked it 31 Dec.
- **Stage 1 done 31 Dec, AWAITING APPROVAL.** `01-trend-report.txt` `1PG4yXQarF3iLiejhcctl0xLBMLpMq3w-`; source thumbnail `00-source-thumbnail-wealth-logic.jpg` `1-vjNWSL6VsYaBypNnmaJ325AYQZiTuGw`. UK demand: "better off on benefits uk" autocompletes; Conservative Pulse "One in four workers would be better off on benefits" 467k (Jun 2026). Risk: politically charged — keep to UC maths (2026/27 rates, 55p taper, work allowance, housing element), no claimant stereotypes.
- **Stage 2 drafted 31 Dec, AWAITING APPROVAL.** Title (Sham agreed, after check_demand showed only "better off on benefits (uk)" autocompletes; Sham's "chavs" idea dropped for ad-safety/search reasons): **Better Off On Benefits? The UK Maths Nobody Shows You**. Thumbnail generated once (Pro): BETTER OFF ON / BENEFITS? red box, Monkey in hard hat + hi-vis holding '40 HOURS A WEEK' payslip, arrow to UNIVERSAL CREDIT envelope '0 HOURS' by an empty armchair, UK terraced street. `thumbnail` `1yb62mXQ8syB9GGvAsXdwgpcJxSTigGEq`, `07` `1vXsJgV3MKiAVYzpFcHRyinQoYr9WEOGb`. Sham: prefers WHITE background and wants the source's flashy man with medallion + car replicated; he'll generate it in Flow. `07` overwritten with the white-background prompt; street version renamed `thumbnail-variant-street.jpg`. Sham made it in Flow → `thumbnail` `1mvq2Wnk3M_niW9-4ui8gZ4XQqDRrlJ8Z` (white-ish, Monkey hi-vis '40 HOURS A WEEK', smug man with £ medallion in a black SUV). Words read correct. Minor: Monkey drawn with small dark eyes (old style, not the white-eyed anchor); SUV shows a partial 'RE…' badge. Badge painted out locally (same file id). **Stage 2 done.**
- **Stage 3 done 31 Dec, AWAITING APPROVAL.** Transcript (Gemini) `00-source-transcript-wealth-logic-original.txt` `1TRe0e-BKo_mqJ0ntQrILmqrZxaEAbxXQ` (3,217 words). `02` `1yaqXE9LMVYHMFjN7RPHWUBgma5LLJjRA`, `03` `1D8bdzB4rRgQ3jvieuPd4SwItgcz9zq-G` — **1,989 words / 108 scenes (~11.7 min)**, clean paragraphs == scenes. Follows the source's running order (two households, loaded rumour, rent-out, reality check, first job, squeeze, cliffs, ranked moves, limits). UK twists: NHS (no health premium), benefit cap £22,020 as the reality check, claimant commitment, Tom himself entitled to ~£945/mo UC, £60k/£100k cliffs. Tom (works, £40,911) + Aisha (out of work) = man + woman. All figures 2026/27 (UC £666.97 couple / £303.94 child / £427 work allowance / 55% taper; Central Manchester LHA £947/mo; NLW £12.71; CB £27.05/£17.90). First use of the new sign-off "This is Monkey Finance. See you in the next one." **Script APPROVED 31 Dec.**
- **Stage 4 done 31 Dec, AWAITING APPROVAL.** `narration.mp3` `1Niz4q3kVW7esmVg-9wHHrYADtatNM0ql`, 14 chunks, raw 166–199 wpm, pace-locked to 170. 11:44, 169.4 wpm absolute. **Approved.**
- **Stage 5 done 31 Dec, AWAITING APPROVAL.** `audio_timings_new.csv` `17V01-QIRoE1GCeA9UGj9J_tPyuKq76KH` — **108 rows == 108 paragraphs**, 704.24s vs 704.33s. `06-seo-metadata.txt` `1Lq6aPvNERbIE23XMmuNeAwuTistXIL03` — description 1,468 chars incl. 9 chapters, parser returns the locked title. Upload `--topic=property --publish=2027-01-13`. **Approved.**
- **Stage 6 done 31 Dec, AWAITING APPROVAL.** `04-image-prompts.txt` `1eWYmjOSKCf29MZ7HKVuUT3wvls6TxALW` — 108 prompts, `check_prompt_alignment.py` 0 failures / 0 warnings, anchors One–Four pass. Monkey 70/108 = 64.8%. Tom and Aisha in every scene naming them; Aisha's husband is **James** (Sham, 31 Dec: unnamed hoodie man rejected) — scenes 5, 43–45, 59, 61, 71, 72, 77, 79; narration unchanged (James never named aloud). `04` overwritten in place. No children drawn (family labelled 'FAMILY OF 4'). Images folder `1GD2PSM0I8dDIXUL3KHM96MkIyaM9XnJP`. Prompts APPROVED by Sham 31 Dec; he is generating in Flow. Next: review_image_sheets.py, then Stage 7.
- **Images reviewed 31 Dec.** `Benefits.zip` → 108 numbered (+9 refs/extras excluded), uploaded as `001_benefits.jpg`…`108_benefits.jpg`. All 12 sheets read: no `$`, every image matches its line. **Fault: Tom/James swapped** in 13 scenes (Tom in grey hoodie: 6, 10, 14, 18, 20, 72, 104; James in teal shirt: 5, 43, 44, 59, 68, 72) + 89 (invented list text). Re-run file `04b-image-prompts-RERUN-13.txt` `1ZB4sRDjR1-iQ_cAt_FFZNj2adgHWm0zX` with clothing written in. Zip still in Images (trash at Stage 10).
- **All 13 re-run scenes returned 31 Dec and replaced in place** (same file ids, `NNN_benefits.jpg`); all correct. Minor: 18 has multicoloured underlines under black figures, accepted.
- **Stage 7 done 31 Dec.** MP4 `1mZ0EguFxl0q9uJKxNvSLsf0stxyz5KWB`, 709.37s, subs on. Frames checked at scenes 10, 43, 68, 104 (fixed images in, subs in sync). Note: the first run was wrapped in `timeout 590` and would have been killed mid-render — a full render takes ~15 min, never time-box it under 900s.
- **Stage 8 done 31 Dec.** YouTube **`zbXuPxqs3AY`**, scheduled **Wed 13 Jan 2027 16:00 GMT**, playlists The Real Math (UK) + Property, Cars & Tax (UK), thumbnail uploaded, channel verified. **No Short** (Sham). Sham pins the comment after go-live (daily task posts it).
- **Stage 10 done 31 Dec.** `Benefits.zip` trashed; Images re-counted = 108. Folder archived to Completed, parents read back = `1cDd34RWgXFKzpLZ--d5JfUIocu5pZJGR`. No skill/stage renames this episode, so no trigger audit needed.
- **Stage 11 done 31 Dec** (second sweep today, same numbers as the morning log): standout Average UK Salary `ELNNdlxXkyY` 357 views / 44.6 a day; laggard ISA vs Pension `5VBrrgEGkWI` 0 views (retitle candidate). **EPISODE CLOSED.**

## 2027-01-20 — How Many Millionaires In The UK (Wed 20 Jan 2027, 16:00 UK — moved 16 Jan → 6 Jan → 20 Jan; the 6 Jan slot clashed with Savings By Age)
- Folder `1QrNa8leo_AXJ5lBaH9l56O2T0wQdmBmx`. Source Wealth Logic `aseZpZLhBAM` (23,823 views, 17:16). Single journey (one man takes his net worth apart layer by layer) = 1 named character.
- **Stage 1 done 1 Jan, AWAITING APPROVAL.** `01-trend-report.txt` `10HTBPvN_6YDVvJ5i4VuZuxoREwj1p3Qq`; `00-source-thumbnail-wealth-logic.jpg` `10xKRQoTQQoth2uIvVW_gPkD-jNUwghus`. Demand: "how many millionaires in the uk" autocompletes; Damien 164k, British Finance with J did the same UK twist at 47k (Apr 2026). No duplicate on our channel. RISK: UK has no public layer-by-layer table like the Fed SCF; Stage 3 must source each layer (ONS WAS Round 8, UBS GWR 2026) or label estimates.
- **Stage 2 drafted 1 Jan, AWAITING APPROVAL.** Title proposed: **How Many Millionaires In The UK? (Without The House)** (52 chars; exact phrase in first 31). Alts: "How Many Brits Are Millionaires Without Their Home?", "How Many Millionaires In The UK? The Real Number". Thumbnail generated once (Pro), all words read correct (REAL MILLIONAIRES? / WITHOUT THE HOUSE red box, Monkey waist-up with '£1M?' calculator, crossed-out UK semi on Union Jack wash, £ notes banded ISA, chart, gold PENSION pot, red arrow). `thumbnail` `1Om1Hg9Xxw_vyHIrCncdvkWBV_6y-zRdg`, `07` `1nJ7y1261y2D_HSwC6IQ1XVvBIs02QkDc`.
- Stage 2 **APPROVED** 1 Jan.
- **Stage 3 done 1 Jan, AWAITING APPROVAL.** Transcript `00-source-transcript-wealth-logic-original.txt` `1XYrUv8J0Un5HsvB00kjHI50qStxcKtoe` (2,973 words). `02` `1uUGosUyGPtXYBXlwx3kM8uH_0qxT_WwV`, `03` `1cInxiKv_LOty5fGGGz-agcgRq6nZBZwr` — **1,956 words / 134 scenes**, paragraphs == scenes. Follows the source's running order (starting line → house → rerun the man → who is left → retirement accounts → age ladder → three things → rank yourself). James (heating engineer) £1.355m: house equity £340k, pensions £560k, ISA £375k, cash £45k, vehicles £35k. UK data = ONS WAS Round 8 (downloaded `householdaggregatepercentilewealthround8.xlsx` + `totalwealthtables.xlsx`): 14% of GB households £1m+ (3.8m); top-10% threshold £1,200,500; median £293,700; top decile = property 38% / pension 36% / financial 19%; median net financial £10,400; net financial 99th pct £866k; £1m+ by age 6/6/17/29/22. **The ex-house count (~1 in 18, ~1.5m) is OUR ESTIMATE** (ONS publishes no such table) and the script says so aloud. Source's layers 2+3 collapsed into one because ONS counts no business assets.
- Stage 3 **APPROVED** 1 Jan.
- **Stage 4 done 1 Jan, AWAITING APPROVAL.** `narration.mp3` `1kaBJHEAFUF6ive0wuLnPTrwcYXawgHDz`, 14 chunks, no retries, raw 172–200 wpm pace-locked to 170. **11:37, 168.3 wpm absolute.** Last chunk 62 words / 21.9s (not truncated).
- Stage 4 **APPROVED** 1 Jan.
- **Stage 5 done 1 Jan, AWAITING APPROVAL.** `audio_timings_new.csv` `1Aq80IAhi_9eSmaD7uiglffVNX0bKdNHK` — **134 rows == 134 paragraphs**, 697.16s vs 697.22s. `06-seo-metadata.txt` `1As3ExfQPBlJAjNvHGkxckCLmQQBmspGb` — description 1,508 chars incl. 9 chapters, parser returns the locked title. Watch-next = ISA vs Pension `5VBrrgEGkWI` (cross-link). Upload `--topic=invest --publish=2027-01-16`.
- Stage 5 **APPROVED** 1 Jan.
- **Stage 6 done 1 Jan, AWAITING APPROVAL.** `04-image-prompts.txt` `1qgZhnPallTfwHTo-9P4DJRQ05T-41ONo` — 134 prompts, `check_prompt_alignment.py` 0 failures / 0 warnings, anchors One–Three pass, side-by-side read. Monkey 83/134 = 61.9%. Only named character James; his clothing (grey hoodie, blue jeans) written into every James prompt; 'the other James' scenes use name tags REAL JAMES / OTHER JAMES. Policy sweep clean (treasure 'chest' reworded). Images folder `1Hn7CqPV-nW2-J_HvqdVa9QZejXDs-Jaz`.
- Stage 6 **APPROVED** 1 Jan; Sham generated in Flow → `millionaire.zip` `1dQnNZChz0NgQxK_ce5XKwJDCudJWxCF4` (134 numbered + 2 refs).
- **Images reviewed 1 Jan** (15 sheets). 127 pass. **7 had invented figures contradicting the script, fixed locally in PIL** and approved by Sham from a before/after sheet: 35 (made-up pie slices removed), 38 ('£3.8M'→'3.8M'), 93 (made-up bars replaced with REAL ONS bars 6/6/17/29/22), 95 (made-up 18-34 bar removed, centred), 97 (made-up age labels removed), 99 ('COSTS BY AGE (£)'→'BY AGE', £ axis removed), 127 (made-up rungs → ONS £323k/£188k/£58k/£10,400). All 134 uploaded as `NNN_millionaires.jpg`. Minor, left: '£500' trophy (63), 'FIRST/SECOND LADDER' labels (125).
- **Moved to Wed 6 Jan 2027 16:00** by Sham (1 Jan); folder renamed `2027-01-06 — How Many Millionaires In The UK`.
- **Stage 7 done 1 Jan.** MP4 `1oILxGFlDK9UPFYlNoDw1gQI58eJMe54z` (renamed to the 6 Jan date), 702.17s, subs on. Frames checked at scenes 38, 93, 97, 127: corrected images in, subs in sync.
- **Stage 8 done 1 Jan.** YouTube **`7jJ6f8T1Tg8`**, scheduled **Wed 6 Jan 2027 16:00 GMT**, playlists The Real Math (UK) + Investing, ISAs & Pensions (UK), thumbnail uploaded, channel verified. **No Short** (Sham, 1 Jan: "I don't want any shorts").
- **Stage 10 done 1 Jan.** `millionaire.zip` trashed; Images re-counted = 134. Folder archived to Completed, parents read back = `1cDd34RWgXFKzpLZ--d5JfUIocu5pZJGR`. Subtitle test clips left in the folder. No skill/stage renames, no trigger audit needed.
- **Stage 11 done 1 Jan.** Salary `ELNNdlxXkyY` 361 views (only +4 in ~24h, 40/day average and falling: the breakout has stalled). Traffic unchanged: Shorts 647 / Subscriber 444 / Search 206. **EPISODE CLOSED.**
- **Subtitle speed test 1 Jan (Sham asked):** same 10s clip, current PIL overlay 7.3s vs ffmpeg ASS/libass burn-in 2.6s; look near-identical (ASS box has square corners, text a touch smaller). Script `scratchpad/subcmp/cmp.py`. Not adopted yet — Sham to decide.

## (was QUEUED NEXT, now started above)
- Wealth Logic `aseZpZLhBAM` "How Many Americans Are Actually Millionaires Without Counting Their Home? (New Fed Data)" — 23,823 views (~2x their median), 17:16, 25 Nov 2026. Sham: "This will be the next video!!!" UK twist: how many Brits are millionaires excluding their home (ONS Wealth and Assets Survey). Not started.

## ⚠️ NEXT EPISODE — ASS subtitles are ON PROBATION (Sham, 1 Jan 2027)
The faster ASS/libass subtitle burn-in is the default in `create_video_kb.py` but has only been tested on a 10s clip.
Sham wants it **thoroughly tested on the next full render before it is confirmed**. On that render:
1. Time the subtitle step and compare with the old ~5 min.
2. Extract frames at the start, ~25%, 50%, 75% and the last scene; check the green box sits on the word being spoken.
3. Check a long scene (25+ words), a scene with £ figures and a scene with punctuation/apostrophes render correctly, with no wrapping onto two lines.
4. Check the final length gate passes and audio is untouched.
5. Show Sham 3 frames next to the same moments from a `--pil-subs` render of 10s.
If anything is off, render with `--pil-subs` (the old method) and report. Only after Sham confirms, drop the probation note.

- **1 Jan 2027:** Monday weekly-review task `trig_01M7LBCSZNm994FEigiwH3Es` DISABLED (Sham). Root cause of its silent failure: no repository attached to the routine, so nothing could be committed. Stage 11 per episode replaces it. Daily pinned-comment task `trig_01Rd6MCtqSHWvK5CgfTuhRW1` checked: works without the repo, posted the investing comment on `Wt9MNzCkdM8` at 17:13 UK (`Ugxs8RrH3HOzrw85cJl4AaABAg`) — Sham to pin.

## 2027-01-16 — Moving Out Of London UK (Sat 16 Jan 2027, 16:00 UK) — PROPOSED
- Folder `1cSDDm-uq-KPbL4qutCbMZIBR8kW3dJL0`. Source: Wealth Logic `tmDfrDf-cHM` "Why Moving to a Cheaper State Is Backfiring on Americans (The Real Math)", 438,545 views (38x median), 19:43, 22 Nov 2026 — their highest-ranked video we have not made.
- **Stage 1 done 1 Jan, AWAITING APPROVAL.** `01-trend-report.txt` `10Q6BgT0bvHudkODjXfRnH1z25LdHAZiy`. Demand: "moving out of london" + "cheapest place to live in uk" autocomplete; Russell Howard 1.15m, no finance channel owns it. Runners-up: #14 high-yield savings (332k), #16 Toyota hybrid after 10 years (264k, copycats already, global). Risk: no UK state income tax — swap for regional pay + return-to-office.
- Stage 1 **APPROVED** 1 Jan.
- **Stage 2 drafted 1 Jan, AWAITING APPROVAL.** Source thumbnail `00-source-thumbnail-wealth-logic.jpg` `1DH8L_Nq-2_kPna70yslGIHBv9Eu8s5Nn` ("THE TEXAS / TRAP?", host with moving box, removal van, family, big house 'LOWER COST', faint US map). Ours, generated once (Pro), words read correct: LEAVING LONDON / THE TRAP? red box, Monkey waist-up with moving box, van leaving pale London skyline, adult couple + detached house 'LOWER COST', tags 'SEASON TICKET' + '2ND CAR', red arrow. `thumbnail` `1P60NkncB4JZWgptdgA-SrbMdqRYVtUAS`, `07` `1wvUpRVgIf9xVTX3hV7QW8zSv2MPLXiOK`. Title proposed: **Moving Out Of London — Is It Actually Cheaper?** Note: source follows TWO families (Jake & Kelsey; Josh & Amber) — cast decision needed at Stage 3.
- Thumbnail v1 drew Monkey off-model (white shirt, coin badge, flat comic style, scowl) though the anchor was sent; Sham flagged it. Regenerated once with an exact Monkey description → on-model. Live `thumbnail` now `16SUxlNlKMfE-QEU7bydp9k_ez0lkeGQZ`; v1 kept as `thumbnail-variant-offmodel-monkey.jpg`. Standard Monkey sentence saved in `mf-5-seo/references/PROMPTS.md`. 2 Pro generations spent.
- v2 then found to have THREE arms (Sham); demoted to `thumbnail-variant-three-arms.jpg`. **Sham made the thumbnail in Flow** from the fixed `07` → live `thumbnail` `1ZTa84IV73WQd0R6r8YgLqMsNR27w-oac`. Checked: every word correct (LEAVING LONDON / THE TRAP? / SEASON TICKET / 2ND CAR / LOWER COST), Monkey two arms (right hand on chin, left holding box), light green shirt, gold M, no $.
- Stage 2 **APPROVED** 1 Jan.
- **Stage 3 done 1 Jan, AWAITING APPROVAL.** Transcript `00-source-transcript-wealth-logic-original.txt` `1SSjEcotP2SQbtLlKLQYZZIhEQBu-vH10` (3,376 words). `02` `1p3r-bMfKus6S-A0NsN02jUp9s9xWrs3M`, `03` `1J8tazyV0sORVjO182GznmRVhgymvQcqt` — **1,922 words / 122 scenes**, paragraphs == scenes. Follows the source's running order (two families, running score, tax bill, mortgage, remote job recalled, lower local pay, the bill nobody counted = grandparent childcare, house-price gap + why you can't move back, the third family that invested the difference, five numbers). Cast: **Tom** (Wandsworth → Cornwall new build) + **Emma** (London flat → Milton Keynes); third family and grandparents unnamed. UK twist: Wandsworth has England's LOWEST council tax (£1,028 Band D) vs Cornwall £2,591, so the tax bill RISES on leaving London; estate charge £358 (CMA). Maths checked in Python: Tom planned +£2,340/yr, real -£27,191/yr; equity gap £69k even with the £98k cushion; move back needs £390k loan, £2,511/mo at 6%. Emma -£9,141/yr (mortgage +£2,305, season ticket £6,836). Index line labelled as 'averaged ~11% a year over 5 years' (Vanguard Global All Cap factsheet), not a measured 2022-26 return.
- Stage 3 **APPROVED** 1 Jan.
- **Stage 4 done 1 Jan, AWAITING APPROVAL.** `narration.mp3` `1t-BKL64UmXkChEDfzqXYNAYILMMTCx9N`, 13 chunks, no retries, raw 161–206 wpm pace-locked to 170. **11:21, 169.3 wpm absolute.** Last chunk 72 words / 26.8s (not truncated). Chunk 9 was slowed most (206→170, 0.82x) — listen for drag there.
- Stage 4 **APPROVED** 1 Jan.
- **Stage 5 done 1 Jan, AWAITING APPROVAL.** `audio_timings_new.csv` `195V1mc-yP4Rx1wpXoOR6KzzhsvoL_g_B` — **122 rows == 122 paragraphs**, 681.16s vs 681.26s. `06-seo-metadata.txt` `1U6N3NFMK-DmQZbsYLsCVSFAKehkomYZu` — description 1,474 chars incl. 9 chapters, parser returns the locked title. Watch-next = Rent vs Buy `xMNH7IbnieQ`. Upload `--topic=property --publish=2027-01-16`.

## 1 Jan 2027 — description refresh + SCHEDULE CLASH FOUND
- **New description format** (Sham): no subscribe line; ONE-line Trading 212 referral; disclosure "Educational, not financial advice."; template in `mf-5-seo/references/SEO.md`. Applied via API to 8 videos (7 scheduled + investing): ySuood5l9II, MlUe0bTldqk, vNB2RxYNVgM, 0vTEAYdeiY4, 7jJ6f8T1Tg8, UBaneQWjQA0, zbXuPxqs3AY, Wt9MNzCkdM8 — all 200, schedules preserved. Originals backed up in `backups/youtube-descriptions-before-2027-01-01.json`.
- **REAL schedule read from YouTube (not this log):** Fri 1 Investing (live) · Sat 2 Retire `ySuood5l9II` · Sun 3 Gilts `MlUe0bTldqk` · Mon 4 Rich Debt `vNB2RxYNVgM` · **Wed 6 Savings By Age `0vTEAYdeiY4` AND Millionaires `7jJ6f8T1Tg8` — SAME SLOT, CLASH** · Sat 9 Car · Wed 13 Benefits · Sat 16 London (not yet uploaded). The 6 Jan slot was wrongly called "free" because the schedule was built from EPISODES.md. **Rule: read scheduled slots from the YouTube API (status.publishAt) before proposing or changing any date.**
- **Clash resolved 1 Jan (Sham):** Millionaires `7jJ6f8T1Tg8` moved to **Wed 20 Jan 16:00** (API 200, read back); folder renamed `2027-01-20 — How Many Millionaires In The UK`. Live schedule now: 1 Investing · 2 Retire · 3 Gilts · 4 Rich Debt · 6 Savings · 9 Car · 13 Benefits · 16 London (to upload) · 20 Millionaires.
- **Schedule swap 1 Jan (Sham): Benefits `zbXuPxqs3AY` → Sun 3 Jan 16:00; Gilts `MlUe0bTldqk` → Wed 13 Jan 16:00** (API 200, read back). Live schedule: 1 Investing · 2 Retire · 3 Benefits · 4 Rich Debt · 6 Savings · 9 Car · 13 Gilts · 16 London (to upload) · 20 Millionaires. Folder names still carry old dates (Benefits `2027-01-13 — …`) — rename at next touch.
- **London Stage 6 done 1 Jan, AWAITING APPROVAL.** `04-image-prompts.txt` `1wLo9qC1m6-2th-5LbWLPO7BqcjRONnkr`: 122 prompts, alignment check 0 fails / 0 warns, side-by-side read in full, Monkey 75/122 = 61.5%, policy sweep clean. Images folder `1tNASZtdT32m1uoOXTaWS7J0rGMJZCNcd`. Refs for Flow: Monkey, Tom, Emma. Watch the first batch for Tom's partner / third couple drift (unnamed, described in text only).
- **Pinned comments shortened 1 Jan (Sham: "too long").** All 8 unposted `[PINNED COMMENT]` sections in Drive rewritten to one line (82–133 chars): Retire, Benefits, Rich Debt, Savings, Car, Gilts, London, Millionaires. Live Investing comment `Ugxs8RrH3HOzrw85cJl4AaABAg` edited via API (200). Rule added to CLAUDE.md + SEO.md.
- **London Stage 6 ✅ APPROVED 1 Jan (Sham) — Flow started.** Next: images into `1tNASZtdT32m1uoOXTaWS7J0rGMJZCNcd`, review sheets, Stage 7 render (first full ASS-subs probation test).
