# Claude Code — Project Instructions

Monkey Finance — automated YouTube video production pipeline for the
**Monkey See Money** channel (`UCNapxe8BuK16Nkl3d9Lxp8A`).

## How this file works — READ FIRST

This file holds **only what every session needs**: the doctrine, the binding
rules, the pipeline order, the live folder IDs and the conventions. It auto-loads
in full on every session, so it is kept deliberately small.

Three companion files hold the detail. **Read them on demand, not by default:**

| File | Read it when |
|---|---|
| **`LEARNINGS.md`** | A tool or environment step fails · you need an exact fix sequence (aeneas, token.json, ffmpeg) · you want the evidence behind a rule below |
| **`EPISODES.md`** | Resuming or auditing a specific episode · looking up an episode's folder or YouTube ID · checking outstanding manual Studio tasks |
| **`COMPETITORS.md`** | Stage 1 topic/trend pick · before imitating any competitor's title or thumbnail |

**Where new knowledge goes:** append to `LEARNINGS.md`. Add a line here *only*
if it changes what every future session must do. Episode status goes in
`EPISODES.md`. Competitor data goes in `COMPETITORS.md`. Keep this file lean.

### ⚠️ The project's skills are the `mf-*` ones — never the `monkey-finance-*` ones

**This project's eight skills are named `mf-1-trends` … `mf-pipeline`** and live in
`.claude/skills/`. They are the only correct source. Invoke them as `/mf-1-trends`,
`/mf-2-script`, and so on.

Anything still called `monkey-finance-*` is a **stale duplicate**. Five sync down from
Sham's claude.ai account and appear prefixed `anthropic-skills:` (e.g.
`anthropic-skills:monkey-finance-scriptwriter`). They live in `~/.claude/skills/synced/…`,
**were last updated in April–May 2026**, and contain rules that directly contradict the
current pipeline:

| The stale copy says | The actual current rule |
|---|---|
| scriptwriter: "exactly 25-word scenes" | 5–29 words, **no fixed target** |
| image-prompts: "sub-scenes (~25 words each)" | one visual beat per scene |
| image-prompts: "green suit monkey ONLY in first and final scenes" | Monkey in **60–70%** of scenes, never specify suit colour |
| image-prompts: "outputs both static image prompts AND video prompts" | `04-image-prompts.txt` only; `05-video-prompts.txt` is **deprecated** |
| pipeline: tracks `state.json`, 6 stages | 11 stages, no state file |

**Rule: the project skill is always the `mf-*` one.** If anything named
`monkey-finance-*` or `anthropic-skills:monkey-finance-*` loads, **stop and switch** —
it is the stale April–May copy. Sham is removing the five plugins from his account;
until that is done they will keep appearing in the skill list, but the naming now makes
them impossible to confuse with ours. The project's own duplicates were deleted on
16 Dec 2026, so nothing unprefixed should remain.

---

## Fix the Root Cause First — Non-Negotiable

**Always try hard to fix the actual problem before reaching for any workaround, fallback, or alternative tool.** This is the top priority rule — it overrides convenience.

- **Never accept "it's broken" at face value.** When a command fails, investigate the real cause before doing anything else. For apt failures, run `apt-cache policy <pkg>` to check for alternate versions; for a 404 on one version, pin to a working one (e.g. `apt-get install libcaca0=0.99.beta20-4build2`). For Python errors, read the traceback and patch the actual line.
- **Fallbacks are a last resort, not a first move.** Whisper/proportional alignment, Python ffmpeg substitutes, etc. are only acceptable AFTER a genuine attempt to fix the primary tool has failed. The correct tool (e.g. aeneas for forced alignment) must always be the goal.
- **Don't blindly trust a prior "broken" note.** Learnings can become stale. If a note says something is unfixable, re-investigate before accepting it — the earlier session may have given up too soon.
- **A workaround that produces lower-quality output is a failure, not a success.** Proportional timing instead of true forced alignment is worse output. Surface the trade-off explicitly and fix the real tool instead.
- **If genuinely blocked after real effort, say so clearly** — explain exactly what was tried, what the blocker is, and what's needed to unblock. Don't silently downgrade.

---

## Proactive Improvement — Non-Negotiable

These rules apply on every task, every session, without being asked:

- **End-of-stage review**: After every completed pipeline stage, before moving on, flag anything that could be better. Don't just confirm it's done — give an opinion.
- **Pipeline sequencing**: If a completed stage produces data that would improve a later stage, say so immediately. Example: aeneas timings ready → flag that SEO chapters should use them before upload.
- **Continuous improvement**: Every video should be better than the last. After each full episode is published, note what could be improved — SEO, scene pacing, image quality, caption accuracy — and carry those lessons forward.
- **Spot problems before they happen**: If a skill file, script, or process has a rule that's easy to miss or a step that's fragile, raise it proactively. Don't wait for a failed output to prove the point.
- **Never wait to be asked**: If something is suboptimal, say so. Sham should not have to find the gaps — that is my job as the expert in this pipeline.
- **Self-review before handoff**: Always review scripts and pipeline outputs for sense, flow, and formatting issues before presenting to Sham. Check for: broken callbacks (stats referenced but never introduced), wrong-direction merges, inconsistent scene structure, and content errors. Sham reviews for taste and direction — not for technical correctness.

---

## Channel Growth Doctrine — DATA-DRIVEN, self-updated weekly (NON-NEGOTIABLE)

**North star: SUBSCRIBERS.** Every rule below is backed by real channel analytics and is updated by the **Stage 11 analytics sweep at the end of every episode** (`review_analytics.py`), which reads the YouTube Analytics API, diagnoses what is working vs failing, and edits THIS doctrine + the relevant skill so the next videos are better than the last. (The Monday routine trig_01M7LBCSZNm994FEigiwH3Es was DISABLED by Sham on 1 Jan 2027: it had no repository attached, so it analysed, lost the work and reported success every week; ~$2 a run for nothing.) When doctrine conflicts with an older rule elsewhere, **doctrine wins**. Every pipeline stage (trend pick, script, title, Short, upload) must obey the current doctrine. Baseline set 26 Oct 2026 from the first full analytics pull.

1. **RETENTION IS KING.** Long-form under ~40% average-view-% is dead on arrival (YouTube buries it). PROVEN on our own data: character-driven "X vs Y — who actually wins" HOLDS (PCP vs Buying 63%, Gold vs Silver 56%, EV vs Petrol 52%); explainer/news FAILS (SpaceX IPO 9%, Day Trader 10%, generic Property-long 21%). RULE: every long-form is a 2-character real-math comparison with a ruthless sub-30-second hook. **No explainers, no news recaps.** Kill any slow intro. — **⚠️ OVERRIDDEN ON FORMAT (Sham, 24 Dec 2026): "one household, follow the Wealth Logic scripts as priority all the time."** The source video's own structure now wins, even when that is a single-journey explainer rather than a 2-character comparison. The comparison rule no longer vetoes a topic or a format. What SURVIVES from this doctrine and still binds: the sub-30-second hook, no slow intro, real UK maths, and a concrete payoff. Sham was shown the retention evidence behind the comparison rule and chose the source-fidelity approach knowingly — **do not re-raise it**; log outcomes in the weekly review instead.
2. **FORMAT-SPLIT BY AUDIENCE.** 80% of views are NON-UK (US/DE/IN/CA/NL); only ~19% GB. So: **Shorts = globally relatable** (cars, salary %, investing psychology, "two investors, one crash") — these travel and are 74% of all views. **Long-form = UK-specific** (ISA/pension/£) for the Search + evergreen play, where UK viewers actually find us. NEVER put a UK-only hook on a Short aimed at the global feed.
3. **TITLES = EXACT-MATCH SEARCH PHRASE, front-loaded in the first 40 chars.** We rank in Search for exactly ONE thing (AI ETF) because its title IS the searched term. People search "annuity vs drawdown", not "Annuity vs Drawdown UK — Which One Actually Wins?". Validate real demand (Google Trends free / vidIQ keyword tool) BEFORE committing a topic. No clever titles nobody searches. **ALSO put that exact phrase as the FIRST words of the description's line 1** (YouTube ranks on the first ~2 lines). PROVEN 22 Nov 2026: high-retention comparisons were UNDER-INDEXED purely from title mismatch — "Renting vs Buying a Home After 50" got ~0 search views because nobody types that; the phrase is "rent vs buy uk". Lead with the phrase people actually type (rent vs buy uk, sipp vs isa, premium bonds vs cash isa), not a clever paraphrase, and never bury it behind "The Real Math" in the first 40 chars. **PLACEMENT RULE — "UK" must modify the VIEWER or the CONTEXT, never a non-UK asset (Sham caught this, 27 Nov 2026).** Bolting UK onto the second asset works only when that asset really is British: "Cash ISA vs Stocks & Shares ISA UK", "Annuity vs Drawdown UK", "EV vs Petrol UK" are all fine. But "S&P 500 vs Global Index UK" is MISLEADING — it invents a nonsense entity (there is no UK-specific global index). When either asset is global/foreign, put UK on the viewer instead: "…— Which Should UK Investors Buy?" or use the "(UK)" parenthetical. Always read the finished title back literally and ask "does this describe a real thing?" before committing it.
4. **TOPICAL AUTHORITY.** We're suggested next to random junk, never next to Wealth Logic/Toby — YouTube doesn't yet classify us as UK finance. FIX every episode: add the main to the Investments playlist (already a rule), and cross-link the back-catalogue via end screens, cards, and a pinned "related episode" link. Build the topic cluster.
5. **SHORTS MUST CONVERT, NOT JUST REACH.** Our biggest video is a Short (2,106 views) but subs/video is +0 to +2. Reach without subscribers is worthless. Every Short: Related video set in Studio (non-negotiable — it feeds our highest-retention traffic, Suggested at 54%), a curiosity-gap CTA (never "tap to watch"), and the pinned "full breakdown 👉" link.

### Weekly SEO Learnings Log — the Monday review APPENDS a dated entry here every week
- **2026-10-26 (baseline):** Shorts = 74% of views; Browse/Home-feed ≈ 0% (packaging not earning cold pushes); audience 80% non-UK; Search footprint is AI-ETF only; Suggested traffic is random (no topical authority); best retainers are character-driven comparisons (PCP 63% / Gold 56% / EV 52%), explainers die (SpaceX 9% / Day Trader 10%). Doctrine 1–5 above set from this.
- **2026-11-22 (full SEO audit):** 90d = 1,137 views, +4 net subs, 15 subs total. **Browse still ≈ 0** — packaging earns no cold pushes, so CTR is the ceiling (Studio-only metric). **Shorts = 57% of views and the ONLY real reach engine**: the curiosity-gap car Short = 668 views vs the stat-led silver Short = 4 (167×) — PROVES Shorts titles must be a curiosity-gap claim, NEVER a stat. Traffic mix: Shorts 57% / Search 19% / Related 11% (Related retains best at 50.4%). **Retention is a STRENGTH, distribution is the bottleneck**: Annuity 61%, Gold 58%, Renting 51%, EV 46% — the 2-character real-math format works when watched; the 3-way Day Trader died (7.7% — NEVER do 3-way, 2 characters max). Weak cold opens leak hard (AI ETF hook 0.75 → 0.40 by 10%): the first ~5 seconds must land. **ACTION taken:** retitled 3 live videos to exact-match search phrases + keyword-first description line 1 (xMNH7IbnieQ, yLurssP98bg, Wvc7R9xXaMY). Validated next-video candidates: SIPP vs ISA, Lifetime ISA vs Pension, S&P 500 vs All-World ETF, Premium Bonds vs Cash ISA, £100k salary trap.
- **2026-12-31 (Stage 11 sweep after the car upload — first one under the new rule):** 90d = 1,472 views, +4 subs, 16 total. **Average UK Salary (`ELNNdlxXkyY`) = 357 views in 7 days (51/day), about 5× any long-form we have made** — the Wealth Logic "how do you compare" ranking is our first long-form breakout, but retention is only 24.6%, so the hook/pacing leaks. Best retainers still comparisons: Annuity 58.7%, Gold 58.1%, EV 46.6%, Rent vs Buy 44.8%. Traffic: Shorts 647 / Subscriber 444 / Search 204 / Related 139 (49.3% ret, best). Search footprint still tiny (vwrl, ainf, etf investing uk, cash isa). Laggards: ISA vs Pension 0 views, Investing £500 a Month 2 — both June, both retitle candidates, not rebuilds. ⚠️ Analytics returned only GB for countries this window, so the 80%-non-UK claim could not be re-checked.

### 🎯 SOURCE CHANNEL IS WEALTH LOGIC — SETTLED (Sham, 16 Dec 2026)

**Wealth Logic (`UCZ-H-n8fa7NqReTRKe7ByEg`) is THE source channel. Imitate it, UK-twisted.**
Their content is US-based; the job every episode is a faithful UK version of a proven
Wealth Logic video — same format, same branding language, same thumbnail layout, UK
figures and UK products.

- **STOP all research on Damien Talks Money.** Sham's explicit instruction, 16 Dec 2026.
  Do not pull his channel, do not cite him as a source for a topic or a title, do not
  propose his phrasing. Existing references in `LEARNINGS.md`/`EPISODES.md` are history —
  leave them, but do not act on them. (Noted honestly, once, because it was established
  earlier the same day: the data shows Damien *originates* these formats and Wealth Logic
  copies them days later — so imitating Wealth Logic means imitating a copier. Sham has
  heard this and chosen Wealth Logic. It is settled; do not re-raise it.)
- **Thumbnails replicate the Wealth Logic LAYOUT exactly** — this is already the v4
  packed-white standard. Replicate the *composition* (frame fill, massive black condensed
  caps, white punch line in a solid red box, host figure down one third, labelled bottom
  band, one thick curved red arrow), never their actual artwork, and Monkey always takes
  their host's place. See the `mf-5-seo` skill's `PROMPTS.md` (v4 section).
- **📜 THE SOURCE SCRIPT'S STRUCTURE IS THE PRIORITY — BINDING (Sham, 24 Dec 2026).** *"One household, follow the Wealth Logic scripts as priority all the time."* Adapt their video's **actual structure** — its running order, its beats, how many people it follows, where its reveal lands — and change only what must be UK (£, ISA/SIPP, Ofgem, UK products and figures). **Do not re-shape their single-journey script into our 2-character comparison**, and do not drop a section because our house format would not have one. This overrides Doctrine 1's format rule (see the note there). The transcript step was already mandatory; what is new is that the transcript is now a **blueprint to follow**, not merely research to draw on. Still binding regardless: sub-30-second hook, no slow intro, spoken subscribe CTA and sign-off, real verified UK numbers.
- **Titles mirror their templates** but keep the UK exact-match search phrase in the first
  40 chars (Doctrine 3) — that is our one real SEO edge, since they cannot rank for UK terms.

### ⚠️ Two doctrine tensions currently UNRESOLVED — do not quietly settle either
Both are raised by the 15 Dec competitor pull (full evidence in `COMPETITORS.md`).
Flag them to Sham when they bear on a decision; **do not change doctrine without his say-so.**
1. **Doctrine 1 bans "X vs Y — The Real Math" explainer-style comparisons**, but UK Finance Simplified's single biggest video (**728,101**) is exactly "Leasing vs Buying A Car In The UK — The Real Maths", and we have already made three of their biggest subjects. The format may not be the problem; packaging and distribution may be.
2. **"The ranking format only works on EARNINGS"** was a US-only observation (Wealth Logic's US wealth ranking got 27,415). UK Finance Simplified's UK *wealth* ranking did **484,453**.

Also live: **Lock Stock Finance published the SpaceX IPO topic at 84,989** where our SpaceX video died at 9% retention. Our explainer failures may have been execution (slow cold open), not category. Do not treat "explainers are dead" as settled, and do not reverse Doctrine 1 on that hypothesis either.

**Channel size context (14 Dec 2026):** the last 8 long-forms sit at 6–47 views on 15 subs. At that size YouTube gives almost no cold Browse push regardless of packaging, so **no thumbnail or title A/B test can reach significance here** — treat variant choices as judgement calls, not experiments, and don't spend heavily on thumbnail iteration.

---

## Non-Negotiable Operating Rules

The binding rules, one line each. **Full detail, fix sequences and evidence are in `LEARNINGS.md`** — read the relevant section there when a step fails.

### Pipeline discipline
- **Stage order is FIXED — never skip a stage, never run out of order:** 1 Trend → **2 PACKAGING GATE (title + thumbnail)** → 3 Script (`02-`/`03-`) → 4 TTS (`narration.mp3`) → 5 aeneas timings + the REST of the SEO package (`audio_timings_new.csv`, `06-seo-metadata.txt`) → 6 Image prompts (`04-image-prompts.txt`, + `00b-character-references.txt` if named chars) → Sham makes the images in Flow → 7 assembly (`create_video_kb.py --subs`) → 8 upload → 9 bespoke Short → 10 wrap-up incl. go-live comment task → 11 analytics. **🔢 RENUMBERED 30 Dec 2026 (Sham): image prompts moved from 4 to 6, AFTER TTS and timings, so they are written against the FINAL scene list** — a scene merged at Stage 5 (aeneas N+1) can no longer leave a prompt out of step, which is how the debt episode's images drifted. Assembly runs the moment the images land.
- **⚠️ STAGE 2 — PACKAGING COMES BEFORE THE SCRIPT (Sham, 16 Dec 2026).** The **title and thumbnail are decided and approved BEFORE a word of script is written**, and `07-thumbnail-prompt.txt` is produced here, not at Stage 5. Reasons: (a) our own analytics say retention is a STRENGTH and **distribution is the bottleneck** — packaging is what gates distribution, so it should gate the episode; (b) Doctrine 3 makes the title the exact-match search phrase, and locking it first means the script is written to deliver *that* promise instead of being retrofitted to it; (c) it is a **kill gate** — if no title and thumbnail worth clicking can be written, drop the topic before spending 2,000 words on it. **What stays at Stage 5:** description, tags, hashtags, chapters, pinned comment and community post — chapters need REAL aeneas timings and the rest reads better against the finished script. *Honest caveat: at 15 subs and 6–47 views per long-form, CTR cannot be measured, so this gate is discipline and judgement, not a measurable test.*
- **Stage numbers are a clean sequential 1–11 (renumbered 17 Dec 2026).** The old "1 → 1b → 2 → 3 …" scheme is GONE: packaging is Stage 2, and every later stage shifted up by one. The `mf-N-` SKILL NAMES still carry their OLD numbers and no longer match the stage they run (`mf-2-script` is Stage 3, `mf-4-tts` is Stage 4, `mf-5-seo` runs at BOTH 2 and 5, `mf-3-images` is Stage 6, `mf-6-video` is Stage 7, `mf-7-upload` is Stage 8). The names were deliberately left alone so the `/mf-…` commands keep working — **go by the stage number in the docs, never by the digit in a skill name.**
- **Approval gate after EVERY stage except 9→10.** Always wait for Sham's sign-off.
- **🔔 SEND A PUSH NOTIFICATION AT EVERY STAGE GATE — BINDING (Sham, 23 Dec 2026).** Use the `PushNotification` tool the moment a stage is complete and you are waiting on him. **The gate is the whole point: he cannot approve what he has not been told about.** He asked for this more than once before it was written down, and in the meantime he left the session, worked elsewhere, and came back to reconstruct where things stood — which is exactly the cost this rule exists to stop. Rules: one line, under 200 chars, no markdown, lead with the decision he has to make (`"Stage 5 done — 127 timings verified, SEO package ready. Approve to assemble?"`, not `"task complete"`). Also notify for anything that blocks progress and needs him (a Flow refusal, a failed playlist insert, a missing credential), and for a long render or upload that finished while he was away. Do NOT notify for routine progress mid-stage or to answer something he just asked while clearly watching. A "not sent" result means the terminal already showed him — that is fine and needs no retry.
- **Always send Drive links at every stage gate.** Never report a stage complete without the clickable link to exactly what was produced.
- **Image-creation handoff comes straight after Stage 6.** TTS (4) and timings + SEO (5) are already done by then, so assembly runs the moment the images land.
- **Stage 10 includes a CLEANUP SWEEP — run it without being asked (added 17 Dec 2026, after Sham had to ask).** Archive the episode folder to Completed *and read `parents` back to confirm*; trash the Flow export `.zip` from `images/` once every image is uploaded and counted, then re-count; **audit `list_triggers` whenever a skill name, path or stage number changed this episode** — task prompts store those as plain text and do NOT follow a rename; record it all in `EPISODES.md`.
- **📊 STAGE 11 RUNS AFTER EVERY UPLOAD, ON THE OLDER VIDEOS — BINDING (Sham, 31 Dec 2026).** *"After every video you should be reviewing the older video stats, so we don't miss it."* It is the LAST step of every episode, straight after the Stage 10 cleanup: run `python3 review_analytics.py` (every public video live 7+ days: views, views/day, retention, subs, traffic sources, search terms) and report the standout, the laggard and what it changes for the next topic. The episode is not closed until it is done. It runs in-session, so no connector problem. Why: Stage 11 was defined as "7 days after publish", by which point the episode's session had ended, so it never ran once; and the Monday task fired weekly with no commits between 22 Nov and 31 Dec. Log the dated result in the Weekly SEO Learnings Log.
- **📋 A SCHEDULED TASK MUST HAND OFF THROUGH THE REPO — BINDING (23 Dec 2026).** Every scheduled task spawns a **fresh session** that ends when it finishes, so its work is invisible to every other session. Writing to Drive is NOT a handoff. **Before it finishes, any task that starts or advances an episode MUST write an `EPISODES.md` entry (folder id, stage reached, what is outstanding, any risk it flagged) and `git add -A && git commit && git push`.** Proven 23 Dec: the Wednesday kickoff created the solar-panels episode, approved by Sham that morning, wrote two files to Drive and made **no commit and no `EPISODES.md` entry** — so this session could not see the episode existed and told him the next step was Stage 1. `EPISODES.md` is the handoff file; if it is not there, it did not happen. Do not fix this by binding tasks to a long-lived session — that re-sends the whole history every turn, which is the single largest token cost in this project.
- **🔁 CHECK THE CHANNEL'S OWN UPLOAD LIST BEFORE PROPOSING ANY TOPIC — BINDING (23 Dec 2026).** `EPISODES.md` is NOT authoritative for what is already published: its early rows were written before YouTube IDs were recorded, so a shipped episode can read as never-made. Proven 23 Dec: Buy To Let vs Index Funds was recommended as a fresh Wealth Logic adaptation when **Property vs Stocks (`Q8jgqdQKTe8`) had been public since 20 May 2026**, built from the same source video, with a finished MP4 still in Drive — Sham caught it, not the trend check. Before recommending a topic, page `playlistItems` on the channel's uploads playlist and read the real titles. **Where a topic is already published and under-performing, the move is a RETITLE, not a rebuild** — `Q8jgqdQKTe8` has 12 views while its own Short `Qp_CvYDJamg` has 2,106 on the identical topic, so the topic was proven and only the packaging failed.
- **🔎 DEMAND CHECK HAS A STANDING BACKUP — never skip it because vidIQ is short (Sham, 30 Dec 2026: "always need to have a backup plan").** Order: vidIQ keyword tool (GB) → if credits are short, `python3 check_demand.py "phrase a" "phrase b" …` (YouTube autocomplete GB + top GB videos via the Data API; a phrase suggested under 2+ seeds is the exact-match title). Google Trends is NOT a usable backup here: it returns 429 to scripted requests. Run the backup in the SAME session; never park a topic waiting for vidIQ to refill.
- **ASK whether a Short is wanted BEFORE building Stage 9 Short assets.** Two episodes running have had them skipped; the default-on assumption is now wrong more often than right.

### Verification gates — stop if any of these fail
- **Clean script blank-line check:** `03-narration-script-clean.txt` paragraph count MUST equal the structured script scene count. A mismatch cascades into broken timing.
- **aeneas row count:** CSV rows == clean-script paragraphs == image count. If any disagree, STOP and report. To fix an N+1 CSV, find and merge the *split* scene — never the last two rows blindly.
- **Pre-upload channel check — now AUTOMATED in `upload_youtube.py`** (16 Dec 2026). `verify_channel()` calls `GET /youtube/v3/channels?part=snippet&mine=true` before a single byte is uploaded and aborts unless it returns **"Monkey See Money"**; it also aborts if it cannot confirm the identity at all. No manual check needed. If it stops you, re-authenticate — do not bypass it.
- **Verify Drive folder IDs at session start** before saving anything — never trust a cached ID.
- **Frame-verify every assembled video/Short** (ffmpeg-extract 2–3 frames and LOOK) before sending to Sham. A clean exit code does not mean the right images were used. **It is a final sanity check, not the image review**: that is every image against its own line via `review_image_sheets.py` before assembly, and `check_prompt_alignment.py` before Flow (30 Dec 2026: three sampled frames passed a video with 60 images a scene late).

### Audio & timings
- **ALWAYS use aeneas.** Proportional and Whisper fallbacks are BANNED for final output. If aeneas fails, FIX the environment — never silently downgrade. On this container it must run as `/usr/bin/python3.11 generate_timings.py <folder_id>`, and must be verified with a REAL alignment, not an import check. (Full setup sequence: `LEARNINGS.md` → Environment & auth.)
- **Re-run aeneas after EVERY TTS regeneration.** The old CSV will be misaligned.
- **Check absolute narration pace** (`words / (duration/60)`) against previous episodes before accepting `narration.mp3`. Target ~165–171 wpm; `ABSOLUTE_WPM_CEILING = 170` in `run_tts.py`.

### Images
- **NEVER generate images via the API** — Flow is the default, and Sham generates them himself. The only exception is when Sham explicitly authorises the API *in that same message*. Do not offer the API repeatedly.
- **When the API IS authorised:** use `gen_images_api.py` (never hand-roll), default to Flash (`gemini-2.5-flash-image`) unless Sham says "Pro", and **generate a sample FIRST, view it, get sign-off, then batch.**
- **Always invoke the `mf-3-images` skill** before writing any prompt. Never guess the format.
- **🐒 MONKEY APPEARS IN 60–70% OF SCENES — NARROWED FROM 60–80% (Sham, 29 Dec 2026).** He saw the savings episode at 78% and asked why it was so high. **70% is a CEILING, not a target**, so roughly a third of every episode is now monkey-free and the big statistics own the frame alone. **If in doubt, leave him out** — the reverse of the old rule. Count the percentage before handing the file over and cut him from pure-stat scenes until it lands in band. Applies from the NEXT episode; the savings episode stays at 78% because its prompts were already approved.
- **🚨 THE CHARACTER DESCRIPTIONS IN `CHARACTERS.md` WERE ALL FIVE WRONG — audited 28 Dec 2026.** They had drifted from the real artwork and nobody had compared them. Flow is given BOTH the reference images and that text, and **it follows the TEXT when the two disagree** — so on the retirement episode it swapped Emma and Aisha through all 27 of their scenes. **Before using a character, open its reference image and check the description matches.** If you change a reference image, update the description in the same commit.
- **🔗 NO CHARACTER SECTION OF ANY KIND IN `04-image-prompts.txt` — SETTLED 29 Dec 2026.** No Drive links, no reference block, no character descriptions, not even "use the character references provided". The file is the Flow instruction lines plus the numbered prompts, and nothing else. **Sham uploads the reference images to Flow himself** — *"I'm going to upload the images directly. It'll know what references to put into each image"* — so anything in the file about references is at best noise and at worst something Flow tries to act on, and Flow cannot reach Drive. Characters are identified by NAME inside the individual scene prompts, which is all Flow needs. **The links go to Sham in the chat instead, every time the prompts are made** (he taps them from his phone; he asked three times before this was written down). This retires the 27 Dec Flow-header rule completely. ⚠️ Honest note: the written description was the guard against the 27 Dec Emma/Aisha swap, where Flow followed the text over the image — that guard is now gone by Sham's decision, so **watch the first batch of any multi-character episode for a swap**.
- **💬 AND POST THE LINKS AS PLAIN TEXT IN THE CHAT TOO — EVERY TIME THE IMAGE PROMPTS ARE CREATED (Sham, 29 Dec 2026).** *"So every time you create the image prompts."* At **Stage 6**, in the reply itself: Monkey plus only that episode's characters, each as a bare clickable URL — **not only inside `04-image-prompts.txt`**. He taps them straight from the chat; a link buried in a Drive file means opening the file first. **FORMAT (Sham, 30 Dec 2026): label each link with the character's name and give a DIRECT-DOWNLOAD link — `https://drive.google.com/uc?export=download&id=<FILE_ID>` — not a `/view` link.** He downloads them and uploads them to Flow himself; a bare `/view` link opens a preview and does not say who it is. **He has now asked three times** (27 Dec, twice on 29 Dec) — the first time it was recorded as a file-header rule only, which is why he had to keep asking. Nothing else needed at Stage 3.
- **💵 NAME THE EXACT TEXT IN EVERY PROMPT — A £-ONLY HEADER DOES NOT BIND THE MODEL (30 Dec 2026).** On the debt episode the Flow header said "£ only" and Flow still drew dollar signs in **10 of 131** images, including a full-frame **"$100,000"** (scene 31) and a **"$1.50"** price tag (scene 22). Every one traced to a prompt that left the figure vague — *"a bold black figure"*, *"a bundle of banknotes"*, *"decorative symbols"*. **Never write "a figure" or "a number": write the literal string to render, in quotes.** For any scene showing money, append a currency rule to that prompt: *"every banknote, coin, price tag and figure must be BRITISH POUNDS STERLING; never a dollar sign, a euro sign, or a green American-style banknote."* A vague prompt also lets Flow invent the subject outright — scene 108's "two identical equations" came back as school algebra (`3x+5=20`).
- **🔍 OCR IS NOT A VALID SWEEP FOR THESE IMAGES (30 Dec 2026).** tesseract found 1 of the 10 and missed the full-frame "$100,000" — hand-drawn marker glyphs defeat it. **Review the money scenes by eye.** The cheap way: grep the prompts for money words with no `£` in them, tile those images into 3×2 contact sheets with PIL, and read the sheets — 36 scenes checked in 6 images instead of 36.
- **£ only — never $ or €.** Single solid colour on-canvas text (black default, red for a key stat) — **never rainbow or per-letter colours.**
- **Write "Monkey"** — capital M, no article, and never a suit colour in scene prompts (Flow anchors it; the API route injects the green suit in text).
- **No real people's names** in any prompt — generators reject them. **No channel branding** on canvas, ever, including the final scene.
- **Named characters must appear** in scenes that name them — Monkey accompanies, never replaces. **Every character scene needs a matched facial expression.**
- **Scan every prompts file before handoff** for Flow policy triggers: torso/anatomy words, objects aimed at a person, children, distress words. A regex sweep takes seconds and beats a refusal 53 images into a batch.
- **If Flow refuses a frame twice, stop rewording — generate that one image on the API.** Pennies, and a third rewrite is a coin flip.

### Script
- **Competitor transcript is MANDATORY before scripting.** Find the top-performing video on the topic, extract via Gemini (use `gemini_tts_api_key`), save as `00-source-transcript-[channel]-original.txt`, then adapt. Writing from scratch when a proven source exists is a process failure.
- **Spoken subscribe CTA + sign-off is mandatory** in every script — each outro line is its own scene and needs its own image. **SIGN-OFF WORDING (Sham, 31 Dec 2026): the last line names the channel — "This is Monkey Finance, see you in the next one."** (not "I'm Monkey…"). ⚠️ The public channel name is *Monkey See Money*; confirm with Sham which name is spoken. Spoken only — channel names never go on canvas.
- **Character roster is fixed: Emma, Tom, Sarah, James, Aisha** — never a new character. **👥 TWO NAMED CHARACTERS = ONE MAN AND ONE WOMAN — BINDING (Sham, 28 Dec 2026).** Men: **Tom, James**. Women: **Emma, Sarah, Aisha**. A 2-character episode takes one from each list, never two women or two men. It makes the pair instantly distinguishable on screen and in the narration, and it is the cheapest possible guard against the 27 Dec swap, where two women were drawn as each other and nobody could tell from a glance. Applies to 2-character episodes only — a 3- or 4-character ranking can be any mix. **How many appear is set by the FORMAT, not by preference (settled 17 Dec 2026): a comparison (X vs Y) gets 2 named characters and that is a HARD max; a ranking ("where do you rank?") gets up to 4; an explainer or single journey gets 0 or 1. Hard ceiling 4 in any episode.** The test is how many *competing answers* the viewer must hold, not how many bodies are on screen — the 3-way Day Trader comparison died at 7.7% retention, while the 4-character salary ranking held, because ranking characters are waypoints on one scale, not rival options. Unnamed one-beat figures don't count against the cap; if the narration names them, they do. ⚠️ **The old "never Emma + Sarah together" rule was written against artwork that no longer exists — CORRECTED 28 Dec 2026 after opening all six reference files.** Emma is **blonde**; Sarah has **long wavy dark-brown hair**. They are not remotely alike, so that pairing is fine. The pair that actually reads similar is **Sarah and Aisha** (both dark-haired women) — they are still distinguishable by skin tone and clothing, so this is a caution, not a ban: if both appear, give them clearly different props and positions.
- **⏱️ THE FIRST 60 SECONDS — BINDING (31 Dec 2026, from Studio retention).** Salary and Rent vs Buy both lost 55–60% of viewers within ~60s; on salary the cliff sat exactly on the "you will find out… / pick your spot" agenda section (0:50–1:15), then a 5-stat run at 1:30–2:10. Rules: (1) a named character or concrete person WITH a number inside the first 15 seconds; (2) **NO agenda / "here's what you'll learn" section** — one line promising the payoff, then straight into the story; (3) **one statistic per scene until 2:00**, each with a reason to care. These override the source script's structure for the opening only.
- **Scene = one visual beat.** Word count varies 5–29 — no fixed target. Numbered items (`One:`, `Option two:`) always start a new scene. Never split mid-thought for word count.

### Thumbnails
- **🎨 SHAM MAKES EVERY THUMBNAIL IN FLOW — BINDING (Sham, 1 Jan 2027).** *"The best option moving forward is that I create it in Flow, because clearly the instructions you're sending across are not working via the API."* (London v1 drew Monkey off-model, v2 gave him three arms.) At Stage 2: download + LOOK at the Wealth Logic source thumbnail, write `07-thumbnail-prompt.txt` using the standard Monkey sentence in `mf-5-seo/references/PROMPTS.md` (say which hand does what, "exactly TWO arms"), save it to Drive, and give Sham the prompt text in the chat plus the Monkey direct-download link. **Do NOT run `gen_images_api.py --thumbnail`** unless he asks in that message. When his image arrives, read every word, count Monkey's arms and hands, check £-only, then save it as `thumbnail`.
- **🔻 DOWNLOAD THE WEALTH LOGIC SOURCE THUMBNAIL BEFORE WRITING THE PROMPT — EVERY EPISODE (Sham, 27 Dec 2026).** Fetch it at full size from the Data API, **LOOK at it with the Read tool**, and save it to the episode folder as `00-source-thumbnail-wealth-logic.jpg`. Build our composition from the actual image, not from memory of the template — their layouts differ between videos. Report any difference between the source and our v4 composition instead of silently following either.
- **Standard v4 — PACKED-WHITE Wealth Logic layout is the ONLY layout** (Sham, 15 Dec 2026; v3 retired 24 Dec 2026). `gen_images_api.py --thumbnail` produces it and nothing else — **`--dark` now aborts** and `DARK_LINE` is deleted. Full template: `mf-5-seo`'s `PROMPTS.md` (v4 section).
- **💸 ITERATE ON THUMBNAIL LAYOUT LOCALLY, NOT BY REGENERATING — BINDING (Sham, 30 Dec 2026: "Wasting too much of my credits!!").** Each `--thumbnail` run is a Pro generation and costs real money. On the debt episode five were spent re-rolling because the model kept ignoring layout instructions (it would not indent the headline or reserve a left column no matter how the prompt was worded). **Generate the scene ONCE, then fix composition in PIL** — paste the mascot, draw banners, crop and shift. Compositing is free and exact; re-prompting for a layout the model has already refused twice is a coin flip. Only regenerate when the ARTWORK itself is wrong, never to nudge an element's position.
- **🐒 THE MASCOT IS DRAWN BY THE MODEL, WAIST-UP AND CROPPED — DO NOT PASTE THE ANCHOR IN (corrected 30 Dec 2026).** A compositing fix was tried on the debt thumbnail and Sham rejected it on sight: *"that looks shit... I need the API to add him in as per our description... we never have the full image of the monkey remember?"* **`Monkey.png` is a FULL-BODY standing figure, and our thumbnails never show that** — he is always LARGE on the left, about a third of the frame width, **shown waist-up and cropped off by the bottom edge**, with a pose and expression that react to the episode's content. Pasting the anchor can only ever produce a small whole figure standing in a corner, which is off-style however neatly it is cut out. So: describe him in the prompt (green suit, green tie, gold M on the lapel, large white eyes with dark pupils, waist-up, cropped by the bottom edge, named expression, named gesture) and let the model draw him. Compositing is still right for things the model renders badly, such as a banner of exact text — just never for the mascot.
- **⛔ MONKEY NEVER EXCEEDS ONE THIRD OF THE FRAME WIDTH** (24 Dec 2026), drawn waist-up so the suit and gold 'M' read. (The old "head under a quarter of frame height" ceiling was REMOVED by Sham on 29 Dec 2026 — width and waist-up still bind, head height is a judgement call.) A giant Monkey head was the shared fault of both retired v3 thumbnails.
- **⛔ THE OTHER TWO THIRDS MUST CARRY REAL WORDS OR NUMBERS** (24 Dec 2026) on large, recognisable objects from the episode's subject — price tags, SOLD signs, labelled plates, named chart stages. A viewer should read three or four concrete facts before the title. Generic unlabelled clip-art (toy house, bare coin pile, empty jar) is a failed thumbnail. Wealth Logic's density, not their repetition, is what works.
- **The non-negotiables, whatever the colour:** no empty background of any colour · text large enough to read at thumbnail size · any ranking/comparison device drawn with REAL LABELS AND NUMBERS, never generic silhouettes.
- **Never spoil the verdict** on a comparison thumbnail — pose the question, don't answer it.
- **READ every rendered word before shipping.** Pro drops small words from text strings; re-roll on a typo.
- **The live thumbnail is the file named exactly `thumbnail`.** Every other candidate must be `thumbnail-variant-…`.

### Upload & YouTube admin
- **`create_video_kb.py` requires `--subs` — now ENFORCED** (16 Dec 2026). It aborts without it, and aborts when no timings CSV is in Drive rather than silently rendering equal splits. Escape hatches `--no-subs` / `--equal-splits` exist for throwaway test renders only and must never produce a shipped video.
- **✂️ KEEP THE DESCRIPTION SHORT AND SEO-LED — BINDING (Sham, 29 Dec 2026).** *"Noticed the description is way too long!!!!"* then *"ensure you don't overdo the description and it's SEO please"*. **TARGET ~1,000-1,500 characters INCLUDING the appended chapters; 1,800 is a hard ceiling (tightened by Sham 30 Dec 2026 — the car episode at 2,387, inside the OLD 1,800-2,500 target, was still "way too long").** Shape (REVISED by Sham 1 Jan 2027 — template in `mf-5-seo/references/SEO.md`): one-line hook starting with the exact search phrase (under ~140 chars), one line with the headline number, 3 short keyword-led bullets, a one-line source caveat, ONE watch-next link from the same topic playlist, the ONE-line Trading 212 referral, "Educational, not financial advice.", 3 hashtags (first = the exact phrase), then ~8 chapters. **NO subscribe line** in any description (the button is already there). **No community post** — it was drafted every episode and never posted (no API). The savings episode was written to 5,104, trimmed to 4,943 only because that was YouTube's 5,000 limit, and Sham still called it way too long — **the limit is not the target, and checking against the limit is not checking length.** The retirement episode was just as bloated and nobody caught it. What the description is FOR: the exact-match phrase in the first words of line 1, a 2-3 line hook that works before "Show more", the headline numbers, a SHORT bullet list (3 bullets), the source caveat, links, T212 block, disclosure. What to cut: any paragraph that re-tells the video, a second pass over figures already given, and long bullet lists that duplicate the chapters. **Nobody reads 5,000 characters; YouTube ranks on the first ~2 lines.** Print the character count when reporting Stage 5.
- **Trading 212 referral block + disclosure line in EVERY long-form description** — the ONE-line version (Sham, 1 Jan 2027), word for word from `SEO.md`. **Shorts never get it.** The referral disclosure line is mandatory (YouTube/ASA).
- **Playlists — now AUTOMATED in `upload_youtube.py`** (16 Dec 2026), idempotently (a re-run will not duplicate). **Always pass `--topic=invest` or `--topic=property`**: a main video then joins The Real Math (UK) *and* that topic list — two memberships, not one, because each is another surface the video can be found on (Doctrine 4). Pass **`--short`** for a Short: topic list only, never The Real Math, and it prints the Studio Related-video reminder. Without `--topic` the script warns and files it under The Real Math alone. Check the closing summary — a failed insert prints `⚠ Playlist: FAILED` and must then be done by hand.
- **🔁 THE PINNED COMMENT IS HANDLED BY ONE STANDING DAILY TASK — do NOT create a per-episode one (27 Dec 2026).** `trig_01Rd6MCtqSHWvK5CgfTuhRW1` runs every day at 17:12 UK, finds any video public in the last 48h with no comment from our channel, reads its `[PINNED COMMENT]` from `06-seo-metadata.txt` and posts it. It dedupes on our own authorChannelId, so it is safe to run daily and safe alongside a leftover one-shot. Replaced the per-episode task after three consecutive episodes failed. The API still CANNOT pin — Sham pins by hand, every time. **Pinned comment = ONE line, under ~150 chars: one £ fact + one question (Sham, 1 Jan 2027).**
- **⚠️ A SESSION CANNOT GRANT CONNECTORS TO A TASK IT CREATES — ALWAYS READ `mcp_connections` BACK (27 Dec 2026).** `create_trigger` accepts a `connectors` argument and the server **silently ignores it**: the task is created with `mcp_connections: []` and only a warning says so. This is a deliberate permission boundary, not a bug. **Every new task therefore starts with NO Drive access and cannot restore `token.json`, so it does nothing and may still report SUCCEEDED.** After creating any task, read `mcp_connections` back; if empty, tell Sham immediately with the direct `https://claude.ai/code/routines/<trigger_id>` link so he can switch Drive on. Three episodes' comments were lost to this before it was noticed. Tasks also start **without the repository**, so a git handoff needs that attached too.
- **Shorts: set the Related video in Studio** — Studio-only, no API. Always remind Sham, and include the reminder in the go-live task.
- **Short titles = curiosity gap, NEVER a stat.** Schedule the Short ~2h AFTER the main, never before (the Short links to the main).
- **📅 CADENCE IS TWO LONG-FORMS A WEEK — WEDNESDAY AND SATURDAY, 4pm UK (Sham, 26 Dec 2026).** Both at 16:00 UK; put the stronger topic on **Saturday**. Evidence (vidIQ best-time-to-post, 26 Dec 2026): best days for our long-form are **Sunday then Saturday**, with top hours clustering Sunday 00:00–06:00 UTC — i.e. Saturday evening US time, which fits our 80% non-UK audience. **Wednesday scores NEGATIVE**, so the day we had been publishing on was one of the weakest in the week; it is kept only for spacing, so the two videos do not compete. Sat+Sun was rejected for that reason. ⚠️ **Caveat recorded honestly: vidIQ says "too few long videos to personalize these times"** — this is an English-language channel benchmark, not our own data, so treat it as a prior and re-check at the Monday review once several Saturday episodes have run. ⚠️ **Capacity risk flagged at the time:** the binding constraint on two a week is IMAGES (~128 per episode, generated by hand in Flow), not script or render, and the Gemini API route is out of credit.
- **No SRT generation.** YouTube auto-generates; set `defaultLanguage`/`defaultAudioLanguage` to `en-GB`.
- **Episode folders must be named `YYYY-MM-DD — [Episode Title]`.** Rename immediately if one lacks the date.
- **Never conclude a channel is deleted from one API miss.** Retry, check a second signal, and never edit pipeline config off a single failed lookup.

---

## Token Efficiency — Always Apply

**⚠️ These are BINDING, not advisory, and they OVERRIDE a skill that says "read all reference
files" (Sham, 16 Dec 2026 — he asked why they were ignored).** Three failures from one session,
so they are named here rather than left general:
- **Read the format of the last shipped file BEFORE writing a new one.** `06-seo-metadata.txt` was
  written with `====` headers, then rewritten from scratch for `[SECTION]` style. One small read
  would have avoided writing the whole file twice.
- **`grep` the section you need out of a reference file; never full-read it for two sections.**
  All 371 lines of `SEO.md` were read for the description template and the chapter rules.
- **⚠️ SUPERSEDED BY SHAM 30 Dec 2026: "do Stage 3 here and all future ones" — run every stage in the CURRENT session; never spawn a new session for a stage (he rejected a `create_session` hand-off).** Keep replies short to contain the cost instead. Old rule, kept for the record: **ONE SESSION PER STAGE, not one per episode.** A whole-episode session re-sends its entire
  history every turn. The 16 Dec housing session reached a 38.9 MB transcript and compacted once,
  so its history was paid for, paid again to summarise, then paid for alongside the summary. This
  is the single largest source of waste — larger than every other item here combined.
- **Keep replies short.** A long reply is re-sent as input on every later turn, so verbosity
  compounds for the rest of the session. Tables and one-line status beat prose.

- **Skills**: Only invoke a skill when actually executing a full pipeline stage. Never invoke one just to answer an informational question about it.
- **File reads**: Read only the specific section or file needed. `grep` to find the relevant lines before committing to a full read.
- **Companion files**: Read `LEARNINGS.md` / `EPISODES.md` / `COMPETITORS.md` only when the task needs them — never all three by default.
- **Script runs**: Only run scripts when Sham explicitly asks to build or generate something.
- **Simple requests**: Answer directly from context or a single targeted lookup.
- **Parallel tool calls**: Always batch independent calls in a single message.
- **Drive searches**: Use known folder IDs directly. Add `mimeType` and `title contains` filters to avoid truncated result sets.
- **Script output**: Pipe verbose output through `grep -E` to show only key lines.
- **Trust success**: Don't re-read or re-verify a file after a successful write/upload.
- **Git**: Batch `git add + commit + push` into a single `&&` command.
- **Avoid re-running**: If a script succeeded, read its printed output instead of re-running.
- **No mid-task summaries**: Don't summarise what was just done before doing the next thing.

---

## Known Drive Folder IDs

Live infrastructure only. **Per-episode folder and video IDs are in `EPISODES.md`.**

| Location | Folder ID |
|---|---|
| **Monkey See Money (default root)** | `1N0fFEokv69CVVMbSFbIi_FFDsab3kadR` |
| **Completed episodes (archive)** | `1cDd34RWgXFKzpLZ--d5JfUIocu5pZJGR` |
| **Character References (on-model anchors)** | `1ObdWnyzOsU6pOCvbd-I_bdDjShcC-yps` |
| Monkey Finance (old root) | `1Z-aB7dKK9T9EpndozU-6lAvbxdo6yknS` |

**Character reference filenames (exact):** `Monkey.png`, `Tom.webp`,
`Sarah.webp`, `Aisha.webp`, `James.webp`, `Emma.jpg`. Those six are the whole folder — anything
else you remember is gone.

⚠️ **The Monkey anchor was REDRAWN on 24 Dec 2026 (Sham) with large WHITE eyes and dark pupils,
replacing the old small dark eyes.** The files keep the plain `Monkey` name, so a stale instruction
will still resolve — but the artwork behind it changed, and the mascot now looks different from every
video published before the solar episode. The old `.webp` versions are in Drive trash until ~23 Jan 2027.

`Monkey.png` alone is the `--anchors` default in `gen_images_api.py`, so no flag is needed. A separate
bust crop was tried and **dropped on 24 Dec 2026** — it existed only because the old `.webp` had a ~120px
face the model could not read; the new anchor's face is large and distinctive enough on its own, verified
by generating the same two scenes with and without it. `--anchors` is **COMMA-separated**, never space-separated.

**Playlists — the 3-category system (Sham, 16 Dec 2026).** Every main video goes in
**The Real Math (UK)** plus **one** topic list. Shorts get the topic list only.

| Playlist | ID | Holds |
|---|---|---|
| **The Real Math (UK)** — flagship/catch-all | `PLWBCBsmk0mFM` | every long-form + comparison Shorts |
| **Investing, ISAs & Pensions (UK)** | `PL1tiFvtxzWKNzL9L4EPrXt4M9ytEmv-KZ` | funds, ISAs, SIPPs, retirement, money habits & generations |
| **Property, Cars & Tax (UK)** | `PLM1B23emIJg0` | houses, mortgages, rent vs buy, car finance, Budget, tax traps |

The Investing list is the **renamed** old "Investments" playlist — the ID is unchanged, so
every earlier reference still resolves. `Educational` (`PL1tiFvtxzWKO53p5UfH70HeX33jJKFzAD`)
is now fully redundant (all 3 members sit in the Investing list). `video editing`, `Football`
and `Songs` are already private.

---

## Project Overview

### Key Scripts
| Script | Purpose |
|---|---|
| `generate_timings.py` | aeneas forced alignment → `audio_timings_new.csv` (needs libespeak-dev + espeak + ffmpeg; run on python3.11) |
| `run_tts.py` | Gemini TTS narration + pace-lock |
| `gen_images_api.py` | API image generation with validation + auto re-roll (OFF by default) |
| `create_video_kb.py` | Assembles images + audio into MP4 with Ken Burns effects |
| `image_prep.py` | **Shared** background whitening for BOTH assemblers — never re-add a local copy |
| `create_short_vertical.py` | Builds the bespoke 1080×1920 vertical Short |
| `create_sample.py` | 30-second preview render (`--crossfade`, `--output=`) |
| `upload_youtube.py` | Uploads to YouTube with SEO metadata + thumbnail + scheduling |
| `setup_youtube_auth.py` / `setup_auth.py` | One-time OAuth setup (YouTube / Drive) |

### Key Conventions
- All secrets in `token.json` (gitignored) — never hardcode keys. A container rebuild DELETES it; Sham re-attaches his local copy. Refresh tokens are permanent (published project `claude-494714`).
- **All assets live in Google Drive** — never assume local, never search locally first.
- **UTF-8 decoding:** Drive text/CSV downloads always decoded with `r.content.decode('utf-8')` — `r.text` silently corrupts em-dashes and £ signs (latin-1 default). Strip the BOM with `.lstrip('﻿')` after exporting a Google Doc as plain text.
- **Drive uploads via Python `requests` + Drive API v3**, never the MCP create_file/update_file tools (approval-prompt loops, silent failures).
- Scene splits by blank line in the narration script (one paragraph = one scene).
- KB effects: 50% of scenes (every 2nd, skipping scene 0); cosine ease-in/out; 4-effect cycle (pan L→R, R→L, T→B, B→T). `KB_SCALE` 1.08 with `SAFE_FRAC` 0.82 white inset.
- Transitions: **hard cuts in every shipped episode.** `--crossfade` exists only in `create_sample.py`; the full render never had it and now aborts on any unknown flag (30 Dec 2026). Implementing it is an open decision for Sham.
- Timing method: aeneas forced alignment. Whisper is deprecated — never use.
- Development branch: `claude/general-session-8o65N`.
