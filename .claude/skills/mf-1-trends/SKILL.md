---
name: mf-1-trends
description: >
  Full YouTube Growth Strategist + SEO Expert skill for the Monkey Finance channel.
  Use this skill whenever Sham asks about trending finance topics, what video to make next,
  YouTube SEO research, content ideas, trend reports, competitor analysis, keyword research,
  or anything related to growing the Monkey Finance channel through data-driven content planning.
  Also trigger when he says "run a trend report", "what should I make next", "find me trending topics",
  "SEO research", "content ideas", "what's performing well", "gap analysis", or mentions wanting
  to plan upcoming videos for the finance channel. Always consult this skill before doing any
  YouTube trend or SEO research for Monkey Finance.
---

# 📊 Monkey Finance — Trends & SEO Skill

This skill turns you into a full YouTube Growth Strategist. Four steps. No fluff. Every recommendation backed by a real signal.

All execution detail is in the `references/` folder:
- **`references/RESEARCH.md`** — step-by-step research process for all 4 steps
- **`references/SCORING.md`** — opportunity scoring matrix and how to rank ideas
- **`references/BRIEF_TEMPLATE.md`** — full content brief format per video idea

**Always read `references/RESEARCH.md` first before starting any trend run.**

---

## Workflow at a Glance

```
Step 1: Competitor Intelligence  → Data API: Wealth Logic first, vs their median — recent uploads + top metadata + hidden tags
Step 2: Trend & Gap Sweep        → web search: what's hot now + gap analysis vs competitors simultaneously
Step 3: SEO + Audience Research  → keyword data + emotional triggers per shortlisted topic
Step 4: Score, Brief & Differentiate → Gemini transcripts + scoring + full content brief
```

---

## Competitor Data — use the YouTube Data API ⚠️ yt-dlp does NOT work here

**`yt-dlp` is SSL-blocked on this server and will fail. Never use it.** Every reference to it
below is historical. Pull competitor data with the YouTube Data API, authenticated with
`youtube_refresh_token` from `token.json`.

### Step 1 — Competitor Channel Sweep
**Wealth Logic (`UCZ-H-n8fa7NqReTRKe7ByEg`) is the source channel** — start there every time.
Do not web search for competitor numbers, and do not research Damien Talks Money (Sham,
16 Dec 2026).

```
# channel + its uploads playlist
GET /youtube/v3/channels?part=snippet,statistics,contentDetails&id=CHANNEL_ID
# walk the uploads playlist, then batch 50 ids at a time
GET /youtube/v3/playlistItems?part=contentDetails&playlistId=UPLOADS_ID&maxResults=50
GET /youtube/v3/videos?part=snippet,statistics,contentDetails&id=ID1,ID2,...
```
Extract: title, viewCount, publishedAt, duration, tags.

**🏆 PICK BY RAW POPULARITY FIRST (Sham, 30 Dec 2026: "Why are you using median? We need the most popular").** Rank Wealth Logic's uploads by VIEWS, show Sham the top of that list with what we have already made marked against it, and recommend the highest-ranked one we have NOT made that has real UK demand. Never lead with a mid-table video because its multiple looks good. The median below is context only.

**Always compute their MEDIAN views and judge every video against it** — a raw view count means
nothing without it. (Wealth Logic's median is ~11,450, so their 658k salary video is 57× median,
and that multiple is the signal, not the 658k.)

Also pull `tags` from the top 2–3 videos per shortlisted topic — these feed the SEO package.
Note that the biggest UK performers often ship with ZERO tags, so treat tags as a long-tail
catch, not a ranking lever.

### Step 4 — Transcript Analysis (winning topic only)
Transcripts come from **Gemini** (`gemini_tts_api_key`), which reads YouTube URLs natively —
yt-dlp and youtube-transcript-api are both blocked. See the `mf-2-script` skill for the exact
call. For the top-ranked topic, analyse the 2 best-performing competitor videos:
```
→ Download: auto-generated or manual subtitles (strip timestamps → clean text)
→ Analyse: hook structure (first 60s), section breakdown, analogies used, what they missed
```
Output a "competitive differentiation" note in the content brief: what angle they took, what they missed, what angle we take instead. Never copy their structure — use it to find the gap.

---

## Quick Reference

| Item | Value |
|---|---|
| Channel | Monkey See Money (`UCNapxe8BuK16Nkl3d9Lxp8A`) |
| **Source channel** | **Wealth Logic (`UCZ-H-n8fa7NqReTRKe7ByEg`)** — every topic is a UK twist on a proven video of theirs |
| Channel scope | **UK personal finance.** Long-form is UK-specific (£/ISA/pension); Shorts are globally relatable |
| Target audience | Financially curious UK adults 25–45 |
| Video format | **2-character real-math comparison**, 10–12 min whiteboard animation, ruthless sub-30s hook |
| Tone | Plain English, relatable, no jargon unless explained |
| Upload cadence | Weekly |
| Monetisation focus | AdSense CPM (finance = high CPM niche) + Trading 212 affiliate |

> ⚠️ **This table was corrected on 16 Dec 2026.** It previously said the scope was "general
> finance — macro events, global markets, geopolitics" with a "~60% general/macro" content mix
> and a "10–12 min explainer" format. **Doctrine 1 bans explainers outright** — SpaceX IPO died
> at 9% retention and Day Trader at 10%, while character-driven comparisons hold 46–63%. Doctrine 2
> makes long-form UK-specific. If any part of this skill still suggests macro/geopolitics
> explainers, ignore it and follow the doctrine in `CLAUDE.md`.

---

## Step Summary

| # | Step | What happens | Output |
|---|---|---|---|
| 1 | **Competitor Intelligence** | Data API: Wealth Logic + competitors — uploads, top performers vs median, tags | Live view counts, gap classification, competitor tag list |
| 2 | **Trend & Gap Sweep** | Web search: what's trending + seasonal check + gap analysis vs Step 1 findings | Raw list of 10–15 candidate topics, gaps classified |
| 3 | **SEO + Audience Research** | Keyword research + title patterns + emotional triggers per shortlisted topic | SEO data and hook angles for top 5–8 topics |
| 4 | **Score, Brief & Differentiate** | Scoring matrix + Gemini transcript analysis on winner + full content brief | Ranked ideas + ready-to-use content brief |

---

## Opportunity Scoring Matrix (summary)

Each idea is scored out of 5 across these dimensions. Full rubric in `references/SCORING.md`.

| Dimension | What it measures |
|---|---|
| 🔍 Search Volume | How many people are searching for this topic |
| ⚔️ Competition Level | How hard it is to rank (lower = better for us) |
| 📈 Trend Velocity | Is this topic rising, peaking, or declining? |
| 💰 Monetisation Potential | CPM value, affiliate angle, product tie-in |
| 🎯 Channel Fit | Does it suit our format, tone, and audience? |

**Total score: X/25** — Top ideas score 18+. Anything under 12 is dropped.

---

## Evergreen Popular Topics

Always surface a set of **permanently popular finance topics** alongside trending ones. These generate steady views year-round with long shelf life.

Flag evergreen picks clearly as **EVERGREEN** and tag as **[MACRO]** or **[UK PERSONAL]** to keep the content mix balanced.

### General / Macro Finance — ⚠️ DEPRIORITISED (was "prioritise these" until 16 Dec 2026)

**Doctrine 1 bans explainers, and most of this section is explainer material.** Keep it only as
raw subject matter that might be reframed as a 2-character comparison; never pitch one of these
as a straight explainer. Evidence: SpaceX IPO 9% retention, Day Trader 10%.

| Category | Example angles |
|---|---|
| **Global markets** | Why markets crash, how recessions start, what a bear market means |
| **Central banks** | How the Fed/BoE sets rates, what quantitative easing actually is, money printing explained |
| **Geopolitics + money** | How wars move markets, oil price explained, petrodollar system, sanctions |
| **Trade & tariffs** | How tariffs work, who really pays them, trade war impact on everyday life |
| **Big business stories** | Company collapses, IPOs, hostile takeovers, short sellers explained |
| **Economic concepts** | Inflation explained simply, deflation, stagflation, GDP what it actually means |
| **Crypto & digital assets** | Bitcoin explained, stablecoins, why crypto crashes, CBDCs |
| **Banking system** | How banks create money, what happens when a bank fails, fractional reserve explained |
| **Wealth inequality** | Why the rich get richer, tax havens explained, billionaire economics |
| **Market mechanics** | Short selling, hedge funds, derivatives, dark pools explained simply |

### UK Personal Finance — ⭐ THE PRIMARY PILLAR (was "supporting" until 16 Dec 2026)

This is where long-form lives (Doctrine 2) and where our only real Search edge is. Pick from
here first, framed as a head-to-head comparison.

| Category | Example angles |
|---|---|
| **Investing vs Property** | S&P 500 vs buying a house, index funds vs buy-to-let, stocks vs bricks |
| **ISA strategy** | Stocks & Shares ISA explained, ISA vs pension, maximising your ISA allowance |
| **Pension basics** | How much do I need to retire, SIPP vs workplace pension, pension drawdown explained |
| **Compound interest** | The power of starting early, compound interest explained simply |
| **Index funds** | Index funds for beginners, why most fund managers lose to the index |
| **Tax efficiency** | Capital gains tax explained, income tax bands UK, salary sacrifice |
| **First-time investing** | How to start investing with £100, best beginner investment platforms UK |

---

## Output Format

Deliver a clean **Trend Report** structured as:

1. **Competitor Snapshot** — table of all channels: recent top video, view velocity, gap identified, gap type
2. **Market Snapshot** — 3–4 sentences on what's dominating finance YouTube right now
3. **Top Trending Opportunities** — ranked list of 3–5 trending video ideas with scores
4. **Top Evergreen Opportunities** — ranked list of 2–3 always-popular ideas with scores and "why now" angle
5. **Full Content Brief** — one per idea across both lists (use `references/BRIEF_TEMPLATE.md`)
6. **One Recommended Next Video** — the single best pick with confidence rating and shelf-life indicator

---

## Critical Rules

- **Always pull real numbers via the YouTube Data API first** — run Step 1 before any web search. yt-dlp is SSL-blocked; never use it. Real YouTube data beats inferred data every time, and always judge a view count against the channel MEDIAN.
- **Always use web search** — never rely on training data for trend research. Finance moves fast.
- **Prioritise recency** — focus on content published in the last 7–30 days unless researching evergreen.
- **Broad finance lens** — topics don't have to be UK-specific. Global macro, US markets, international events are all fair game.
- **UK relevance check** — for global topics, always note the UK angle where it exists.
- **Solo creator filter** — always check if big channels dominate. We need winnable ground.
- **No fluff** — every recommendation must be backed by a signal (search data, view count, trend graph, etc.)
- **Content mix** — long-form is UK personal finance, framed as a 2-character comparison (Doctrine 1 + 2). Macro/global subjects are only usable if they can be reframed that way; otherwise drop them. The old "~3 general/macro to ~2 UK" split is RETIRED (16 Dec 2026) — it produced our worst-retaining videos.
- **Pipeline-ready** — the winning topic from this report passes directly to Stage 3 (scriptwriting).

---

## How to Start a Trend Run

1. Read `references/RESEARCH.md` — follow the 4-step process.
2. Run all 4 steps in order.
3. Produce the full Trend Report at the end.
4. Ask Sham: *"Want to run the pipeline with the top pick?"*

---

*Research process: `references/RESEARCH.md`. Scoring rubric: `references/SCORING.md`. Brief format: `references/BRIEF_TEMPLATE.md`.*

---

## ⚠️ Binding guardrails — these override anything above

Read `COMPETITORS.md` first for the current competitor position — do not re-derive it.
Obey the Channel Growth Doctrine in `CLAUDE.md`; where doctrine and this skill disagree, **doctrine wins**.
Validate real search demand before committing a topic — no clever titles nobody searches.
**Wealth Logic is the source channel** — every topic is a UK twist on a proven Wealth Logic
video. Do not research or cite Damien Talks Money (Sham, 16 Dec 2026).
Stop at the recommendation. Do **NOT** start Stage 3 — the next step is **Stage 2, the
packaging gate** (`mf-5-seo` run 1: title + thumbnail), which must be approved before any
script is written.
