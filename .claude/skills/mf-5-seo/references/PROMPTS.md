# PROMPTS.md — AI Thumbnail Prompt System (LOCKED TEMPLATE)

## ⚠️ v4 — PACKED-WHITE WEALTH LOGIC LAYOUT IS NOW THE DEFAULT (Sham, 15 Dec 2026)

**This supersedes the v3 "FULL-BLEED DARK — NEVER white" template below. Use v4 for every new thumbnail unless Sham asks for dark on that specific episode.**

Why it changed: I pulled and VIEWED the actual thumbnails of the biggest performers on our topic. **Wealth Logic's 640,227-view salary-ranking winner is WHITE-background.** The v3 claim that white was a proven CTR killer was inferred from our own 1.3–2.7% CTR measured at near-zero impressions, which cannot support it. The real variable is **frame fill and text size**, not colour — his white is almost entirely covered. (Honest caveat, stated once: Damien's 477k UK version of the same topic is dark with no text at all, so dark clearly also works. Sham's direction is to copy Wealth Logic, so v4 is the default.)

### The v4 locked composition
- **Pure white background, but the frame is PACKED edge to edge** — huge type across the top, character floor-to-ceiling on one side, illustrated band across the bottom. **Leave NO large bare areas.** Empty white is the killer, not white.
- **Text fills roughly the TOP 45%, edge to edge:** setup line in MASSIVE solid **BLACK** condensed block-caps; punch line in **WHITE** caps inside a **solid bright RED rectangle**. Impact/Anton poster type, never hand-drawn. Our old thumbnails' text was about half the size his is — go bigger than feels right.
- **⛔ HARD RULE — MONKEY IS ONE FIXED CHARACTER (added 24 Dec 2026).** He must look like **the same character in every thumbnail**: rounded head, soft mid-brown fur, broad pale tan muzzle and brow ridge, small low-set rounded ears, dark almond eyes, sage-green suit with green tie and a single gold 'M', soft hand-drawn shading. **Only pose and expression may change.** *Why: Sham spotted that Monkey looked like a different mascot in every image. The anchor was being sent — the prompt was overriding it. Never write "bold 2D cartoon poster style", "clean bold black line art" or any other styling words **about Monkey**; those apply to the TYPE and the background furniture, not to him. Styling words beat a loosely-held reference image every time.*
- **Monkey down one third** of the frame, green suit + gold 'M', one strong expression, whole head in frame.
- **⛔ HARD RULE — MONKEY SIZE (added 24 Dec 2026).** Monkey occupies **at most one third of the frame width**, drawn roughly waist-up so the suit and gold 'M' read. **Never a giant head or face filling half the frame.** ⚠️ **The "head under a quarter of the frame height" ceiling was REMOVED by Sham on 29 Dec 2026** after he chose a thumbnail whose head is ~34% and said to drop the row. The width limit and waist-up framing still bind; head height is now a judgement call. *Why: Sham put our thumbnails beside Wealth Logic's. Their host figure is small, calm and down one side; on `xMNH7IbnieQ` and `lB5opl7lE_w` a vast Monkey head ate ~45% of the frame and pushed the actual subject into two scraps of clip-art.*
- **⛔ HARD RULE — SUBJECT DENSITY (added 24 Dec 2026).** The other two thirds carries **large, specific, recognisable objects from the episode's own subject, with REAL WORDS OR NUMBERS written on them** — price tags, SOLD signs, labelled plates, figures on banknote stacks, named stages on a chart. A viewer should read **three or four concrete facts from the picture before the title**. **Never generic unlabelled clip-art** (a plain toy house, a bare coin pile, an empty jar) and never a mostly-empty area beside Monkey. *Why: every Wealth Logic thumbnail is dense with labelled real objects — houses tagged SOLD / PRICE CUT / FORECLOSED, a curve labelled RUSH → PEAK → DENIAL. That density, not the repetition, is what makes them work.*
- **⛔ HARD RULE — NOTHING OVERLAPS THE TEXT (added 24 Dec 2026, Sham).** No illustration may overlap, cross, touch or pass **behind** any lettering — not Monkey, not his head or hands, not a building, arrow, flag or background silhouette. **The top type band is reserved for type alone**; all artwork sits strictly below it and Monkey's head stops below the lettering. Every letter needs clean empty background directly behind it. *Why: on the first rent-vs-buy roll the terraced houses ran up behind the title and the red box, and Monkey's head crowded the punch line.*
- **A LABELLED bottom band** — this is the part we kept missing. Whatever device the episode uses (a ranking ladder, two options, a timeline), **give it real labels on dark navy plates**, e.g. `BOTTOM 10% / LOWER 25% / MEDIAN / UPPER 25% / TOP 10%`. Generic unlabelled silhouettes communicate nothing; his labels let a viewer place themselves in under a second.
- **ONE thick curved red arrow** pointing at the beat that matters.
- **⛔ NO FLAG, and no decorative UK furniture (added 24 Dec 2026, Sham: "why do we need a british flag for?").** He was right and this reverses the old advice. A small Union Jack is **generic unlabelled clip-art**, which the subject-density rule above bans — it contradicted itself. It is never readable at thumbnail size, it signals nothing a viewer acts on, and it occupies space that should carry a fact. **Wealth Logic never uses one.** Signal the UK through the subject instead: a British brick semi, a terraced street, an estate-agent board, £ on a price tag. A pale grey landmark silhouette is allowed only where it fills otherwise-dead background, never as the "UK signal".
- **Numbers: label plates carry WORDS/percentages only; the single £ figure lives in the red box.** This sidesteps the model's multi-number scrambling entirely.
- Say **"plain generic banknotes showing only a £ symbol and no portrait of any person"** or the model draws the monarch on them.
- £ only, never $/€. No company/person names. Never spoil which option wins.

### 🐒 IF PRO DRAWS AN OFF-MODEL MONKEY, FIX HIM ALONE ON FLASH (Sham, 30 Dec 2026: "the monkey doesn't look like ours... stop wasting credits")
On the car thumbnail Pro drew flat vector Monkey with a round gold PIN for the 'M'. Fix that cost one Flash call, not a Pro re-roll:
generate ONLY a waist-up Monkey on pure white with Flash + `Monkey.png`, with the RENDERING spelled out ("soft coloured-pencil and
crayon rendering with visible hatching on fur and suit, sage-green suit with yellow-green edging, SMALL GOLD LETTER M STITCHED on the
left chest, NOT a badge, NOT a pin, no circle; do not flatten into vector art"), then composite him into the left third with white
keyed to alpha. Model-drawn and waist-up, so it obeys the "never paste the full-body anchor" rule. Put that rendering sentence in
every thumbnail prompt from now on.

### 🔻 STEP ZERO — DOWNLOAD THE SOURCE THUMBNAIL FIRST, EVERY TIME (Sham, 27 Dec 2026)

**Before writing a single word of a thumbnail prompt, fetch the Wealth Logic source video's own thumbnail at full size, LOOK at it, and save it to the episode folder as `00-source-thumbnail-wealth-logic.jpg`.** Sham's instruction: *"can you download the thumbnail from wealth logic. Do this every time moving forward."*

Get it from the Data API (`videos?part=snippet`), take the largest entry in `snippet.thumbnails` (usually `maxres`, 1280x720) and read the file with the Read tool so you actually SEE the layout. Describing it from the title is not the same thing. Then build our composition from what is in front of you, not from memory of this document: their layouts vary between videos, and the differences are the point. **Report any difference between the source and the locked v4 composition below rather than silently following either one.**

### ✅ THE REFERENCE THUMBNAIL — match this (Sham-approved 24 Dec 2026)

The solar episode's `thumbnail` in folder `1VupaCjR5PstfVx5YJbej3Mu8anzIG8XY` is the approved
standard — *"this one what the best, whatever you did here was correct"*. Its prompt is that
folder's `07-thumbnail-prompt.txt`. **Open both before writing a new thumbnail prompt.**

What makes it right, in order of how easily each gets lost:
1. **Pure white ground.** Not a sky-and-grass scene. Mid-session I decided white was why we did not
   resemble Wealth Logic and allowed scene backgrounds; shown both, Sham picked white. Reverted.
2. **Our Monkey, soft-shaded, matching the reference** — NOT redrawn in Wealth Logic's flat-vector
   house style. **Copying their rendering is what makes the mascot look different every time**, which
   is the single thing he objects to most. We take their *composition*, never their art style.
3. **The type band is reserved** — three stacked lines, two black then one white-on-red, with all
   artwork strictly below. Monkey's head finishes clear of the red box.
4. **Monkey ≤ one third, waist-up**, holding a labelled prop (`YEAR 10`) and pointing at the subject.
5. **The subject carries readable labels** — a calendar reading `10 YEARS`, a meter with a bold `?`.
6. **No flag.**

### The v4 template (fill the `[CAPS]` slots)

⚠️ **The flag sentence was DELETED from this template on 27 Dec 2026.** The template still carried *"A small Union Jack flag on a pole stands at the far right edge, and a faint pale grey silhouette of [UK LANDMARK] sits behind"* three days after the ⛔ NO FLAG rule above banned exactly that. Anyone filling in the slots would have produced a flag while believing they were following the rules. If you find another contradiction between a hard rule and this template, the **hard rule wins** and the template is the thing to fix.

```
A YouTube thumbnail in bold 2D cartoon poster style on a pure white background, 16:9 landscape, with the frame packed edge to edge and no large empty areas. ACROSS THE TOP, filling roughly the top 45% of the frame edge to edge: the words '[SETUP LINE]' in MASSIVE bold condensed black block capitals on the first line, and directly beneath it the exact words '[PUNCH LINE]' spelled letter for letter in white block capitals inside a solid bright red highlight rectangle that spans the width of the text. ON THE LEFT, filling the left third of the frame and drawn from the waist up: Monkey, the green-suited mascot, drawn EXACTLY as he appears in the reference image — same face, same soft brown fur, same sage-green suit and gold 'M', same soft hand-drawn rendering, with only his pose and expression changed. Do NOT restyle him, do not flatten him into hard vector line art, and do not enlarge his head. [POSE], expression [EXPRESSION]. ACROSS THE BOTTOM, occupying the lower band of the frame: [LABELLED VISUAL DEVICE], each element sitting on a small dark navy label plate containing short white block-capital text reading in order '[LABEL 1]', '[LABEL 2]', '[LABEL 3]', '[LABEL 4]', '[LABEL 5]'. A single thick curved red arrow sweeps down from the text above and points at [TARGET]. Use plain generic British banknotes showing only a £ symbol and no portrait of any person. Do not write any other numbers anywhere on the image. Bold colourful hand-drawn illustration.
```

### Generating it
`python3 gen_images_api.py <prompts> <out> --slug X --thumbnail --anchors Monkey.png` — **`--thumbnail` is packed-white v4 and nothing else.** `--dark` was **retired on 24 Dec 2026** and now aborts the run with an explanatory error; `DARK_LINE`/`DARK_TEXT_LINE` are deleted from the generator. There is no supported way to produce a v3 dark thumbnail.

**Pro still occasionally drops a small word from a text string** (it rendered "COMPARED THE UK?" instead of "COMPARED TO THE UK?"). **READ every rendered word before shipping and re-roll on a typo** — a clean exit code is not a check.

### Naming — the uploader depends on it
The live thumbnail must be the Drive file named **exactly `thumbnail`**. Every other candidate is `thumbnail-variant-…`. `upload_youtube.py` prefers the exact name and only falls back to a contains-match.

---

## v3 (dark full-bleed) — ⛔ RETIRED 24 Dec 2026. DO NOT USE. Kept only as a record.

**Everything below this line is dead.** The generator can no longer produce it (`--dark` aborts),
and no new thumbnail may use it. It is retained because two live videos still carry v3 artwork
and because the reasoning below explains how the channel got there.

**Why it was retired:** Sham laid our thumbnails beside Wealth Logic's and the v3 ones were
visibly the odd ones out — dark grounds, an enormous Monkey head, and unlabelled clip-art where
Wealth Logic packs labelled, recognisable objects. The v4 salary thumbnail (`ELNNdlxXkyY`) hit
the target through the identical pipeline, so the template was the variable, not the renderer.
The "white vanishes against YouTube's white feed" claim below was inferred from 1.3–2.7% CTR
measured at near-zero impressions and never had the evidence to support it.

⚠️ The dark-background rule stated below is the OPPOSITE of the current standard. Read nothing
here as instruction.

## The one template — use it verbatim (Sham-approved, 30 Oct 2026)

Every thumbnail prompt is written from the **single locked template** below. It replicates the proven Wealth Logic layout with our monkey mascot as the host. **Do not invent new layouts, do not use the old "clean white background / hand-drawn marker" style, do not clutter the background.** Readability beats busyness — if a viewer can't read it in half a second in the feed, it loses.

The locked composition (what made the approved samples work):
- **Character on the LEFT** (~35–40% of frame): the Monkey mascot, big, upper-body, green suit + green tie + gold 'M' badge, ONE strong exaggerated expression matching the topic. **His ENTIRE head and face must be fully inside the frame with clear space above the head — never crop the top of the head, ears or chin.**
- **Two text lines, upper half, dominating:** setup line in solid **BLACK** heavy condensed block-caps, then the punch line in **WHITE** caps inside a **solid bright RED rectangle**. Typographic poster font (Impact/Anton), never hand-drawn/marker/outlined. Only these two text elements.
- **ONE simple clear visual** bottom-right: a single metaphor (two options / one object), **one bold £ number**, and **one thick RED arrow**. Nothing else.
- **Full-bleed DARK or saturated background — NEVER white.** Deep navy, charcoal, teal, maroon or purple, edge to edge. **NO gradient, sunburst, rays, comic-book burst, charts, graphs, grids, confetti or scattered currency symbols in the background.** (White thumbnails vanish against YouTube's white feed — PROVEN CTR killer: the channel's white thumbnails stuck at 1.3–2.7% CTR; the dark-contrast rebuild is the fix, 26 Nov 2026.)
- £ only, never $/€. No company/person names. Never spoil which option wins (both look equally appealing).

### The template (fill the four `[CAPS]` slots):

```
Bold high-CTR YouTube thumbnail, clean 2D cartoon vector illustration, 16:9 landscape, extreme contrast and punchy, easy to read at a glance. NO border, NO frame, NO whiteboard panel, NO rounded corners. BACKGROUND: FULL-BLEED single DARK or saturated solid colour edge to edge — deep navy, charcoal, teal, maroon or purple — absolutely NO white background, NO gradient, NO sunburst, NO rays, NO comic-book burst, and do NOT fill it with charts, grids or scattered currency symbols. CHARACTER (right side): the Monkey mascot drawn as a BIG close-up head-and-shoulders figure filling about 40-45% of the frame, wearing its signature bright GREEN business suit, green tie and gold 'M' lapel badge exactly matching the reference image, with a strong exaggerated [EXPRESSION] clearly reacting to the scene. CRITICAL FRAMING: the Monkey's ENTIRE head and face fully visible with clear space above the head — never crop the top of the head, the ears or the chin. TEXT (left side): clean BOLD HEAVY CONDENSED SANS-SERIF BLOCK CAPITALS (Impact / Anton poster font), crisp and typographic, NEVER hand-drawn, marker, sketchy or outlined. Two short stacked lines: the setup line '[SETUP LINE]' in solid WHITE caps, and below it the punch line '[PUNCH LINE]' in solid WHITE caps sitting inside a solid bright RED rectangle highlight bar. Only these two short text elements, large, dominating the upper-left. No other words anywhere. IMAGERY: ONE small simple relevant £ visual — [ONE VISUAL METAPHOR] — low on the left, nothing cluttering. Money shown ONLY in UK pounds with the £ symbol — never $ or €; all on-canvas text a single solid colour. Do NOT reveal which option wins; keep both options looking equally appealing. Clean, bold, readable, scroll-stopping finance thumbnail.
```

**The four slots:**
- `[EXPRESSION]` — see the Expression Guide below; match the topic's emotion.
- `[SETUP LINE]` — 3–4 words max, the hook setup (ADDS to the title, never repeats it).
- `[PUNCH LINE]` — 2–3 words max, the curiosity punch (a question or payoff).
- `[ONE VISUAL METAPHOR]` — a single clean metaphor with one £ number + one red arrow.

---

## Filled examples (all in the locked style)

### Comparison / versus (the default for "A vs B — Real Math" episodes)
```
...with a strong exaggerated thoughtful look — one hand stroking the chin, eyebrow raised, glancing between the two choices... Setup line reads 'PAY OFF THE MORTGAGE' in solid BLACK caps. Punch line reads 'OR INVEST?' in solid WHITE caps sitting inside a solid bright RED rectangle highlight bar... IMAGERY (right side): ONE single simple clear visual — on one side a hand-drawn house, on the other a rising green stock-market chart arrow, with a large bold black '£250,000' between them — drawn large and bold, with one thick RED arrow...
```

### Question / hook
```
...with a strong exaggerated worried, uncertain expression, looking back and forth between the two choices... Setup line reads 'RENT OR BUY' in solid BLACK caps. Punch line reads 'A HOUSE?' in solid WHITE caps sitting inside a solid bright RED rectangle highlight bar... IMAGERY (right side): ONE single simple clear visual — a small rented flat with a 'TO LET' sign on one side and a house with a 'SOLD' sign on the other, with a large bold black '£100,000' between them — drawn large and bold, with one thick RED arrow...
```

### Single big stat / warning
```
...with a strong exaggerated shocked expression, jaw dropped, one hand raised to the side of the face... Setup line reads 'YOUR PENSION' in solid BLACK caps. Punch line reads 'DEATH TAX?' in solid WHITE caps sitting inside a solid bright RED rectangle highlight bar... IMAGERY (right side): ONE single simple clear visual — a single large bold black '£40,000' with a red downward arrow beside a simple hand-drawn pension pot — drawn large and bold...
```

---

## Monkey Expression Guide — pick one, state it precisely

Always one clear expression, matched to the topic's emotion. Never neutral.

| Emotion | Expression to write |
|---|---|
| 🧐 Curiosity / weighing it up | thoughtful look, one hand stroking the chin, eyebrow raised, glancing between the choices |
| 😨 Fear / warning | shocked, jaw dropped, eyes wide, one hand raised to the side of the face |
| 😮 Shock / surprise | eyes wide, brows high, mouth open in an O, one hand on head |
| 🤑 Aspiration / excited | big smile, eyes lit up, one finger pointing upward |
| 😤 Serious / stern | furrowed brow, tight mouth, intense eyes, arms crossed or one finger pointing firmly |
| 😕 Uncertain / torn | worried, puzzled, looking back and forth between two choices |

---

## Who makes the thumbnail — Sham, in Flow (standard)

**The thumbnail is created by Sham in Flow.** Claude's only job is to write the prompt (`07-thumbnail-prompt.txt`) using the locked template above and hand it over. Do NOT generate the thumbnail via the API by default — same rule as scene images: API only if Sham explicitly asks in that message.

When Sham makes it in Flow:
1. **Attach `Monkey.png`** — the white-eyed anchor (Character References folder `1ObdWnyzOsU6pOCvbd-I_bdDjShcC-yps`) as the reference image so the mascot stays on-model (green suit, M badge).
2. **Set aspect ratio to 16:9.**
3. If a sunburst/gradient sneaks in, add `no sunburst, no rays, no gradient, no comic-book background` to the avoid/negative box. (The locked template's "FULL-BLEED single DARK solid colour" opener both prevents the sunburst AND fixes the white-feed-vanish problem.)
4. Save the finished thumbnail to the episode Drive folder named **`thumbnail`** so `upload_youtube.py` picks it up.

(Fallback only, and only when Sham explicitly asks: generate via the API with the **Pro** model `gemini-3-pro-image`, `generationConfig.imageConfig.aspectRatio="16:9"`, target 1280×720.)

---

## 07-thumbnail-prompt.txt output format

`07-thumbnail-prompt.txt` contains **only the raw filled prompt** — the locked template with the four slots filled for this episode. No headers, no labels, no brief, nothing else. Ready to paste straight into Flow.

---

## Prompt Quality Checklist

- [ ] Built from the locked template verbatim (no new layout invented)
- [ ] Monkey on the LEFT, green suit + M badge, ONE precise expression stated
- [ ] Setup line solid BLACK caps; punch line WHITE caps in a solid RED box
- [ ] Typographic poster font specified — NOT hand-drawn/marker/outlined
- [ ] Exactly ONE visual metaphor + ONE £ number + ONE red arrow
- [ ] Clean simple background — NO background charts/graphs/grids/scattered symbols
- [ ] £ only, no $/€; no company/person names; winner NOT spoiled
- [ ] Flow reminder present (attach Monkey.png, 16:9) where relevant
- [ ] No channel name or branding on the thumbnail

---

## Negative prompts (append if the model drifts)

```
no border, no frame, no whiteboard panel, no rounded corners,
no gradient background, no sunburst, no rays, no radial burst, no comic-book background,
no cropped head, no cut-off ears, no head touching the top edge,
no background charts, no graphs, no grids, no scattered currency symbols,
no hand-drawn or marker text, no outlined or glowing text, no rainbow text,
no $ or € symbols, no company or brand names, no photorealistic style,
no cluttered background, no small illegible text, no American references
```

### 🐒 STANDARD MONKEY SENTENCE FOR EVERY THUMBNAIL PROMPT (1 Jan 2027 — paste verbatim, do not re-describe him)
The `Monkey.png` anchor is ALWAYS sent by `gen_images_api.py --thumbnail`, but on the London episode the model still drew him
off-model (white shirt, gold coin badge, flat heavy-outline comic style, scowling realistic chimp) because the prompt's own
description was loose. Sham: "why aren't you using the monkey anchor template?" — this sentence IS the template. Use it as is:
> the Monkey mascot, drawn EXACTLY as in the reference image and in the same soft coloured-pencil-and-marker style as the rest of the picture (NOT a flat heavy-outlined comic style): a friendly cartoon monkey with a round light-tan face, large round white eyes with small dark pupils, big rounded ears and fluffy brown fur; a textured mid-green suit with lighter yellow-green edging on the lapels and cuffs, a LIGHT GREEN shirt (never white) and a darker green tie, and a small gold embroidered capital letter M stitched directly on the left breast of the jacket (a letter, never a coin or badge); brown furry monkey hands.
Then add only: size (about one third of frame width), waist-up and cropped by the bottom edge, the expression ("a friendly cartoon face, never a realistic or angry chimp") and the gesture/prop.
**Before spending a second generation, show Sham the first one.**
