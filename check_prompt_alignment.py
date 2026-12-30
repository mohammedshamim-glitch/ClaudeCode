#!/usr/bin/env python3
"""Stage 4 gate: check 04-image-prompts.txt against 03-narration-script-clean.txt.

A matching COUNT is not a matching SEQUENCE. On the debt episode (30 Dec 2026) one beat
was illustrated twice (scene 62) and another never got a prompt (scene 122); the two
cancelled out, the file still held 131 prompts for 131 scenes, and every image from 62
to 121 showed the previous line. This script catches that class of fault and the
currency fault from the same episode.

Usage:
    python3 check_prompt_alignment.py <clean_script.txt> <image_prompts.txt> [--side-by-side OUT]

Exit 0 = all hard checks pass. Exit 1 = a hard failure; do not hand the file to Sham.
The side-by-side file is for READING, scene by scene, before handoff. The checks below
catch the common faults mechanically, but only reading every pair proves alignment.
"""
import re
import sys

NUMWORDS = {"one": "1", "two": "2", "three": "3", "four": "4", "five": "5",
            "six": "6", "seven": "7", "eight": "8", "nine": "9", "ten": "10"}
# A numbered-item scene ("Six: the cost of your money") must land on a prompt that draws that numeral.
ANCHOR = re.compile(r"^(?:option |step )?(one|two|three|four|five|six|seven|eight|nine|ten)\s*:", re.I)
CURRENCY_CLAUSE = "british pounds"
# Money objects Flow will draw in a currency of its own choosing unless told otherwise.
MONEY_WORDS = re.compile(r"\b(banknotes?|bank notes?|cash|coins?|money bags?|wallets?|price tags?|fees?)\b", re.I)
# A number left for the model to invent ("a bold black figure written above...") - the 30 Dec '$100,000'.
VAGUE_NUM = re.compile(r"\b(figures?|numbers?|amounts?|totals?|sums?)\s+(written|drawn|hand-written|hand-drawn|in bold)", re.I)


def paragraphs(path):
    txt = open(path, encoding="utf-8").read().lstrip("\ufeff")
    return [p.strip() for p in re.split(r"\n\s*\n", txt) if p.strip()]


def prompts(path):
    txt = open(path, encoding="utf-8").read().lstrip("\ufeff")
    if "=" * 20 in txt:                      # skip the Flow instruction header
        txt = txt.split("=" * 20, 1)[1].lstrip("=")
    out = {}
    for block in re.split(r"\n\s*\n", txt):
        m = re.match(r"\s*(\d+)\s+(.*)", block.strip(), re.S)
        if m:
            out.setdefault(int(m.group(1)), []).append(m.group(2).strip())
    return out


def scene_body(p):
    # the part after the mandatory opener, i.e. what this scene actually shows
    return p.split("landscape composition.", 1)[-1].strip()


def main():
    args = sys.argv[1:]
    side = None
    if "--side-by-side" in args:
        i = args.index("--side-by-side")
        side = args[i + 1]
        del args[i:i + 2]
    if len(args) != 2:
        sys.exit(__doc__)
    narr = paragraphs(args[0])
    pr = prompts(args[1])
    fails, warns = [], []

    # 1. numbering: contiguous, no duplicates, same length as the script
    dup = sorted(n for n, v in pr.items() if len(v) > 1)
    if dup:
        fails.append(f"duplicate prompt numbers: {dup}")
    nums = sorted(pr)
    missing = [n for n in range(1, len(narr) + 1) if n not in pr]
    extra = [n for n in nums if n > len(narr)]
    if missing:
        fails.append(f"no prompt for scene(s): {missing}")
    if extra:
        fails.append(f"prompt(s) beyond the last scene: {extra}")
    if len(pr) != len(narr):
        fails.append(f"count: {len(pr)} prompts vs {len(narr)} scenes. Find the duplicated or missing BEAT by reading "
                     f"the side-by-side file. Never delete or add a prompt just to make the number match.")

    # 2. anchors: every numbered-item scene must show its numeral. This is the check that
    #    would have caught the 30 Dec drift ("Five:" and "Six:" were each a scene late).
    for n, line in enumerate(narr, 1):
        m = ANCHOR.match(line)
        if not m or n not in pr:
            continue
        digit, word = NUMWORDS[m.group(1).lower()], m.group(1).lower()
        body = scene_body(pr[n][0]).lower()
        if f"'{digit}'" not in body and f"'{word}'" not in body and f" {digit} " not in body:
            fails.append(f"ANCHOR scene {n} says '{m.group(0)}' but its prompt draws no '{digit}'. Likely drift: "
                         f"check the prompts either side of it.")

    # 3. currency: no $ or EUR in any scene, and the sterling clause on every prompt
    for n in nums:
        body = scene_body(pr[n][0])
        if "$" in body or "€" in body:
            fails.append(f"scene {n}: contains a $ or € sign")
        if CURRENCY_CLAUSE not in body.lower():
            fails.append(f"scene {n}: missing the closing currency clause (British pounds only)")
        # vague money with no literal pound string is how Flow invented '$100,000'.
        # Judge the scene text only: the closing clause itself contains '£'.
        # Judge only what the scene asks Flow to draw: drop the closer, any "Nothing else on the canvas: no
        # coins..." exclusion, and the quoted on-canvas text (that is literal and already checked above).
        scene_only = re.split(r"(?i)any money shown|nothing else on the canvas", body)[0]
        unquoted = re.sub(r"'[^']*'", "", scene_only)
        # Run on the quote-KEPT text, so "the figure '£100,000' written" (literal given) does not match, and
        # skip scenes that already spell out a quoted £ amount somewhere.
        gives_pounds = re.search(r"'[^']*£[^']*\d[^']*'", scene_only)
        if VAGUE_NUM.search(scene_only) and not gives_pounds:
            warns.append(f"scene {n}: a number is left for the model to invent ('{VAGUE_NUM.search(scene_only).group(0)}')"
                         f" - write the literal text in quotes")
        elif MONEY_WORDS.search(unquoted) and "£" not in scene_only:
            warns.append(f"scene {n}: draws '{MONEY_WORDS.search(unquoted).group(0)}' but names no '£' - say what "
                         f"is on them (e.g. 'multicoloured £20 notes') or remove them")

    if side:
        with open(side, "w", encoding="utf-8") as f:
            for n, line in enumerate(narr, 1):
                f.write(f"{n:>3} NARRATION: {line}\n")
                f.write(f"    PROMPT   : {scene_body(pr[n][0]) if n in pr else '!!! NO PROMPT !!!'}\n\n")
        print(f"side-by-side written: {side}  ({len(narr)} pairs) - READ IT before handoff")

    for w in warns:
        print("WARN ", w)
    for x in fails:
        print("FAIL ", x)
    print(f"scenes {len(narr)} | prompts {len(pr)} | hard failures {len(fails)} | warnings {len(warns)}")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
