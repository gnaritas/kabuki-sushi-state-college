#!/usr/bin/env python3
"""make_og.py — og.png 1200x630 for Kabuki Sushi demo host (t_b78e6b29, 2026-12-02).
Lane painter pattern (awe-so-sweet lineage): hard text column (measured lines end
<= TEXT_RIGHT), art geometry >= ART_LEFT, asserted before save. Copy = card facts only.
No CJK glyphs in the art (PIL carries no font fallback — tofu risk); the hexagon
kumichi motif stands in for the 歌舞伎 mark on the site itself."""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "public", "og.png")
W, H = 1200, 630
TEXT_RIGHT = 742
ART_LEFT = 780
fails = []

SUMI_HI = (29, 38, 52)   # #1d2634
SUMI_LO = (12, 17, 25)   # #0c1119
PAPER = (245, 241, 230)  # #f5f1e6
CRIMSON = (193, 39, 45)  # #c1272d
CRIMSON_HI = (226, 80, 92)
WAVE = (138, 162, 186)   # #8aa2ba
WAVE_DIM = (97, 116, 138)

def F(size, bold=False):
    for cand in (
        "/System/Library/Fonts/Supplemental/Avenir Next Heavy.ttc" if bold else "/System/Library/Fonts/Supplemental/Avenir Next.ttc",
        "/System/Library/Fonts/Supplemental/Arial Black.ttf" if bold else "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
        "/System/Library/Fonts/Helvetica.ttc",
    ):
        if os.path.exists(cand):
            try:
                return ImageFont.truetype(cand, size, index=(2 if bold else 0) if "Avenir" in cand else 0)
            except Exception:
                continue
    return ImageFont.load_default()

def SERIF(size):
    for cand in (
        "/System/Library/Fonts/Supplemental/Times New Roman Bold.ttf" if size >= 40 else "/System/Library/Fonts/Supplemental/Times New Roman.ttf",
        "/System/Library/Fonts/Times.ttc",
    ):
        if cand and os.path.exists(cand):
            try:
                return ImageFont.truetype(cand, size, index=0)
            except Exception:
                continue
    return ImageFont.load_default()

img = Image.new("RGB", (W, H))
d = ImageDraw.Draw(img)
for y in range(H):
    t = y / H
    r = int(SUMI_HI[0] + (SUMI_LO[0] - SUMI_HI[0]) * t)
    g = int(SUMI_HI[1] + (SUMI_LO[1] - SUMI_HI[1]) * t)
    b = int(SUMI_HI[2] + (SUMI_LO[2] - SUMI_HI[2]) * t)
    d.line([(0, y), (W, y)], fill=(r, g, b))
# crimson rules top + bottom (kumadori band)
d.rectangle([0, 0, W, 10], fill=CRIMSON)
d.rectangle([0, H - 10, W, H], fill=CRIMSON)

def wrap(text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        trial = (cur + " " + w_).strip()
        if d.textlength(trial, font=font) <= maxw:
            cur = trial
        else:
            lines.append(cur); cur = w_
    if cur: lines.append(cur)
    return lines

X0 = 64
y = 62
k = F(21, True)
kick = "NOW OPEN  \u00b7  STATE COLLEGE, PA"
if X0 + d.textlength(kick, font=k) > TEXT_RIGHT: fails.append("kick too wide")
d.text((X0, y), kick, font=k, fill=CRIMSON_HI)
y += 50

wm = SERIF(92)
word = "KABUKI"
wm_w = d.textlength(word, font=wm)
if X0 + wm_w > TEXT_RIGHT: fails.append(f"wordmark {X0+wm_w} > {TEXT_RIGHT}")
d.text((X0, y), word, font=wm, fill=PAPER)
y += 112

big = SERIF(56)
for ln in wrap("All-you-can-eat sushi.", big, TEXT_RIGHT - X0):
    wln = d.textlength(ln, font=big)
    if X0 + wln > TEXT_RIGHT: fails.append(f"big line too wide: {ln!r} ends {X0+wln}")
    d.text((X0, y), ln, font=big, fill=PAPER)
    y += 68
y += 10

m = F(26, True)
for ln in ["Two hours at the table \u00b7 lunch & dinner pricing",
           "Order plate after plate until you call it done."]:
    wln = d.textlength(ln, font=m)
    if X0 + wln > TEXT_RIGHT: fails.append(f"mid line too wide: {ln!r} ends {X0+wln}")
    d.text((X0, y), ln, font=m, fill=(207, 216, 226))
    y += 40
y += 16

s = F(21)
nap = "244 W College Ave \u00b7 (814) 599-7188"
wsn = d.textlength(nap, font=s)
if X0 + wsn > TEXT_RIGHT: fails.append(f"nap line too wide ends {X0+wsn}")
d.text((X0, y), nap, font=s, fill=WAVE)

# ---------------- art column: kumichi hexagon cluster + seigaiha ----------------
def hex_pts(cx, cy, r):
    import math
    return [(cx + r * math.sin(a), cy - r * math.cos(a)) for a in
            [i * math.pi / 3 for i in range(6)]]

# big outlined hexagon
d.polygon(hex_pts(965, 250, 118), outline=CRIMSON, width=7)
d.polygon(hex_pts(965, 250, 96), outline=CRIMSON_HI, width=2)
# medium filled hexagon (offset cluster)
d.polygon(hex_pts(1075, 355, 62), fill=CRIMSON)
d.polygon(hex_pts(848, 372, 44), outline=WAVE, width=3)
d.polygon(hex_pts(1105, 168, 34), outline=WAVE_DIM, width=3)
# center dot echo (matches favicon)
d.ellipse([965 - 16, 250 - 16, 965 + 16, 250 + 16], fill=CRIMSON_HI)
# check nothing crosses into the text column
for cx, cy, r in [(965, 250, 118), (1075, 355, 62), (848, 372, 44), (1105, 168, 34)]:
    if cx - r < ART_LEFT: fails.append(f"art hex crosses ART_LEFT at ({cx},{cy},r={r})")

# seigaiha fan bottom-right
def arc(cx, cy, r, color, w=3):
    d.arc([cx - r, cy - r, cx + r, cy + r], 180, 360, fill=color, width=w)
for cx in (1030, 1090, 1150):
    for i, r in enumerate((96, 76, 56, 36, 16)):
        arc(cx, 600, r, CRIMSON_HI if i == 0 else (WAVE if i % 2 else WAVE_DIM), 3 if i == 0 else 2)

if fails:
    print("FAILS:"); [print(" ", f) for f in fails]; raise SystemExit(1)
img.save(OUT, "PNG", optimize=True)
print("saved", OUT, os.path.getsize(OUT), "bytes")
