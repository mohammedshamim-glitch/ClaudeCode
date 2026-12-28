# Character References

> ⚠️ **AUDITED AND CORRECTED 28 Dec 2026 — all five descriptions below were WRONG.**
> The text here had drifted from the actual reference artwork in Drive
> (`1ObdWnyzOsU6pOCvbd-I_bdDjShcC-yps`), and nobody had compared the two. Every
> description now matches the real image, verified by opening each file and looking at it.
> **This caused a real production defect:** on the 27 Dec retirement episode the text said
> Emma had dark hair (she is blonde) and Aisha had long straight black hair (she has dark
> curly hair). Flow was given both the images and the text, resolved the conflict in favour
> of the text, and **swapped the two characters through all 27 of their scenes.**
> **Rule: if you change a reference image, change the description in the same commit, and
> open the image to check. Never write a description from memory.**

# CHARACTERS.md — Fixed Character Roster

Five characters. **How many appear is set by the episode's FORMAT — see Selection Rules below.
2 for a comparison, up to 4 for a ranking, hard ceiling 4.** Rotate — never use the same
combination in consecutive episodes.

Copy the one-liner prompt directly into `00b-character-references.txt` for the episode.

---

## The Five Characters

### Emma
**Colour identity:** Navy & green
**Role:** Young professional, early starter, optimistic
**One-liner prompt:**
`Emma: 2D colourful whiteboard animation style. Clean white background. Emma standing, arms at sides, neutral expression, woman with long wavy blonde hair, wearing a navy cardigan over a rust-orange blouse, a long dark-green skirt and brown ankle boots. Bold colourful hand-drawn illustration.`

---

### Tom
**Colour identity:** Teal & denim
**Role:** Mid-career professional, late starter, relatable
**One-liner prompt:**
`Tom: 2D colourful whiteboard animation style. Clean white background. Tom standing, hands in pockets, neutral expression, man with short brown hair and a short beard, wearing a teal denim jacket over a navy t-shirt, dark blue jeans and brown trainers. Bold colourful hand-drawn illustration.`

---

### Sarah
**Colour identity:** Coral & teal
**Role:** Homeowner, property-focused, cautious decision-maker
**One-liner prompt:**
`Sarah: 2D colourful whiteboard animation style. Clean white background. Sarah standing, arms crossed loosely, neutral expression, woman with long wavy dark-brown hair, wearing a coral cardigan over a mustard top, teal trousers and brown ankle boots. Bold colourful hand-drawn illustration.`

---

### James
**Colour identity:** Grey & denim
**Role:** Experienced professional, higher earner, tax-aware
**One-liner prompt:**
`James: 2D colourful whiteboard animation style. Clean white background. James standing, arms at sides, neutral expression, man with short brown hair and a beard, wearing a grey hooded sweatshirt, blue jeans and grey trainers. Bold colourful hand-drawn illustration.`

---

### Aisha
**Colour identity:** Navy & olive
**Role:** First-time investor, career-focused, numbers-driven
**One-liner prompt:**
`Aisha: 2D colourful whiteboard animation style. Clean white background. Aisha standing, arms at sides, neutral expression, woman with brown skin and shoulder-length dark curly hair, wearing a navy blazer over a blue-and-white striped shirt, olive-green trousers and brown loafers. Bold colourful hand-drawn illustration.`

---

## 👥 Two named characters = one man and one woman (Sham, 28 Dec 2026) — BINDING

| | Characters |
|---|---|
| **Men** | Tom, James |
| **Women** | Emma, Sarah, Aisha |

**A 2-character episode takes ONE from each row.** Never two women, never two men.

Why: a man and a woman are impossible to mix up — on screen, in the narration, and in a
reference file. The 27 Dec retirement episode paired Emma with Aisha, Flow drew them as each
other across all 27 of their scenes, and it took a human spotting it to catch. With a mixed
pair that failure is visible in the first generated frame.

Applies to 2-character episodes only. A 3- or 4-character ranking can be any mix, because
ranking characters are waypoints on one scale rather than rival options the viewer must hold
apart.

## Selection Rules

**The count is decided by the FORMAT, never by preference. Hard ceiling: 4 in any episode.**

The number that matters is not how many people are on screen — it is **how many competing
answers the viewer is asked to hold at once.**

| Format | Characters | Why |
|---|---|---|
| **Comparison — X vs Y** | **2. Hard max.** | PROVEN: the 3-way Day Trader episode died at **7.7% retention**. A third rival option is a retention killer. Never add one. |
| **Ranking — "where do you rank?"** | **up to 4** | The characters are WAYPOINTS on one scale, not rival answers, so the load is far lower. The salary episode used 4 (Tom £28k · Emma £41k · Aisha £62.5k · James £105k) and held. |
| **Single person's journey** | 1 | e.g. Aisha starts investing |
| **Pure explainer / macro topic** | 0 — monkey only | That's fine, and common |

- A **4th character is only ever legitimate in a ranking format.** If the episode is a
  comparison and you find yourself wanting a third, the script is the problem, not the cap.
- One-beat illustrative figures that are never named in the narration do NOT count against
  the cap — but if the narration names them, they do.
- Never create new characters outside these five
- Avoid reusing the exact same combination in back-to-back episodes
- ⚠️ **Never Emma + Sarah in the same episode** until Sarah's reference image is redrawn to
  this file's spec (auburn curly hair + purple cardigan) — the two refs look near-identical.

**Default pairings by topic:**

| Topic | Pairing |
|---|---|
| Early vs late investing | Emma + Tom |
| Property vs stocks | Sarah + James |
| First-time investor journey | Aisha or Aisha + Tom |
| Tax / pension planning | James + Sarah |
| Savings / ISA decisions | Emma + Aisha |
