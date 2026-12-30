#!/usr/bin/env python3
"""Post-Flow image review: tile every scene image with its own narration line under it.

Run once the Flow images are in a local folder, BEFORE assembly. Then read every sheet
by eye. Each tile answers two questions at once:
  1. Does this picture show what THIS line says? (catches drift a count check cannot)
  2. Is any money on it in pounds? (catches stray $ signs; OCR missed 9 of 10 on 30 Dec 2026)

Usage:
    python3 -I review_image_sheets.py <images_dir> <clean_script.txt> <out_dir> [first last]

Images must be named with a leading scene number (001_debt_xxx.jpg). 9 tiles per sheet.
"""
import os
import re
import sys
import textwrap

from PIL import Image, ImageDraw, ImageFont

FONT = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
TW, TH, CAP, COLS, PER = 640, 360, 92, 3, 9


def main():
    if len(sys.argv) not in (4, 6):
        sys.exit(__doc__)
    img_dir, script, out = sys.argv[1:4]
    txt = open(script, encoding="utf-8").read().lstrip("\ufeff")
    narr = [p.strip() for p in re.split(r"\n\s*\n", txt) if p.strip()]
    files = {}
    for f in os.listdir(img_dir):
        m = re.match(r"0*(\d+)[_\-.]", f)
        if m and f.lower().endswith((".jpg", ".jpeg", ".png", ".webp")):
            files.setdefault(int(m.group(1)), []).append(f)
    dup = {k: v for k, v in files.items() if len(v) > 1}
    if dup:
        sys.exit(f"duplicate scene numbers, fix before reviewing: {dup}")
    first, last = (int(sys.argv[4]), int(sys.argv[5])) if len(sys.argv) == 6 else (1, len(narr))
    scenes = list(range(first, last + 1))
    missing = [n for n in scenes if n not in files]
    if missing:
        print("MISSING images for scenes:", missing)
    font = ImageFont.truetype(FONT, 19)
    os.makedirs(out, exist_ok=True)
    made = []
    for k in range(0, len(scenes), PER):
        grp = scenes[k:k + PER]
        rows = (len(grp) + COLS - 1) // COLS
        sheet = Image.new("RGB", (TW * COLS, (TH + CAP) * rows), "white")
        d = ImageDraw.Draw(sheet)
        for i, n in enumerate(grp):
            x, y = (i % COLS) * TW, (i // COLS) * (TH + CAP)
            if n in files:
                sheet.paste(Image.open(os.path.join(img_dir, files[n][0])).convert("RGB").resize((TW, TH)), (x, y))
            else:
                d.text((x + 20, y + 160), "NO IMAGE", font=font, fill=(200, 0, 0))
            d.rectangle([x, y + TH, x + TW - 1, y + TH + CAP - 1], fill=(20, 20, 60))
            line = narr[n - 1] if n <= len(narr) else "!!! NO NARRATION FOR THIS SCENE !!!"
            for j, l in enumerate(textwrap.wrap(f"{n}: {line}", 62)[:4]):
                d.text((x + 8, y + TH + 4 + j * 22), l, font=font, fill="white")
            d.rectangle([x, y, x + TW - 1, y + TH + CAP - 1], outline=(200, 0, 0), width=2)
        p = os.path.join(out, f"review_{grp[0]:03d}-{grp[-1]:03d}.jpg")
        sheet.save(p, quality=85)
        made.append(p)
    print(f"{len(made)} sheets for scenes {first}-{last}:")
    for p in made:
        print("  ", p)


if __name__ == "__main__":
    main()
