#!/usr/bin/env python3
"""Render the Dec 5, 2026 world-news front page (1024x1024 PNG) with PIL only.
Fresh work for the make.fun news-image-20261205 entry. No network, no downloads.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

NAVY = (20, 33, 61)
NAVY2 = (28, 48, 88)
GOLD = (212, 175, 55)
PAPER = (247, 243, 234)
INK = (24, 24, 24)
RED = (178, 34, 34)
TEAL = (0, 110, 110)
GREY = (90, 90, 90)
CARD = (255, 255, 255)
LINE = (200, 192, 172)

def F(path, size):
    return ImageFont.truetype(path, size)

def wrap(draw, text, font, width):
    lines = []
    for raw in text.split("\n"):
        words = raw.split()
        cur = ""
        for w in words:
            t = (cur + " " + w).strip()
            if draw.textlength(t, font=font) <= width:
                cur = t
            else:
                if cur:
                    lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)
    return lines

def draw_text_block(draw, x, y, lines, font, fill, leading=None):
    if leading is None:
        leading = int(font.size * 1.25)
    for ln in lines:
        draw.text((x, y), ln, font=font, fill=fill)
        y += leading
    return y

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---------- masthead ----------
d.rectangle([0, 0, W, 140], fill=NAVY)
d.rectangle([0, 140, W, 146], fill=GOLD)
d.text((24, 10), "WORLD NEWS", font=F(SERIF_B, 72), fill=(255, 255, 255))
d.text((24, 92), "SATURDAY, DECEMBER 5, 2026", font=F(SANS_B, 32), fill=GOLD)
d.text((700, 24), "ONE DAY.", font=F(SANS_B, 28), fill=(255, 255, 255))
d.text((700, 58), "ONE PICTURE.", font=F(SANS_B, 28), fill=(255, 255, 255))
d.text((700, 94), "THE WORLD TODAY.", font=F(SANS, 21), fill=(200, 205, 220))

# ---------- lead story ----------
LX, LY, LW, LH = 24, 158, 976, 242
d.rectangle([LX, LY, LX + LW, LY + LH], fill=CARD, outline=LINE, width=2)
# illustration: sky + sea + jet + drone boat
ix, iy, iw, ih = LX + 14, LY + 14, 400, LH - 28
d.rectangle([ix, iy, ix + iw, iy + ih], fill=(135, 190, 220))
d.ellipse([ix + iw - 70, iy + 18, ix + iw - 22, iy + 66], fill=(255, 214, 90))
d.rectangle([ix, iy + ih - 70, ix + iw, iy + ih], fill=(18, 80, 130))
for k in range(4):
    y0 = iy + ih - 62 + k * 16
    for x0 in range(ix + 8, ix + iw - 30, 46):
        d.arc([x0, y0, x0 + 34, y0 + 16], 180, 360, fill=(190, 225, 245), width=3)
# jet silhouette (nose right)
jx, jy = ix + 55, iy + 62
d.polygon([(jx + 10, jy + 26), (jx + 150, jy + 20), (jx + 205, jy + 28),
           (jx + 150, jy + 34), (jx + 120, jy + 30)], fill=(40, 44, 54))
d.polygon([(jx + 80, jy + 26), (jx + 140, jy + 26), (jx + 105, jy + 56),
           (jx + 85, jy + 40)], fill=(40, 44, 54))
d.polygon([(jx + 22, jy + 26), (jx + 44, jy + 6), (jx + 60, jy + 26)], fill=(40, 44, 54))
# drone boat
bx, by = ix + 230, iy + ih - 46
d.polygon([(bx, by), (bx + 110, by), (bx + 96, by + 18), (bx + 14, by + 18)], fill=(230, 120, 40))
d.rectangle([bx + 40, by - 16, bx + 70, by], fill=(230, 120, 40))
d.line([bx + 55, by - 34, bx + 55, by - 16], fill=(60, 60, 60), width=3)
d.ellipse([bx + 50, by - 40, bx + 60, by - 30], fill=(255, 60, 60))
# label pill
d.rectangle([ix + 10, iy + ih - 28, ix + 178, iy + ih - 6], fill=(10, 45, 75))
d.text((ix + 18, iy + ih - 26), "STRAIT OF HORMUZ", font=F(SANS_B, 14), fill=(255, 255, 255))

tx = LX + 440
d.text((tx, LY + 14), "LEAD STORY", font=F(SANS_B, 20), fill=RED)
y = draw_text_block(d, tx, LY + 42, wrap(d, "F-16 DOWN IN THE GULF", F(SANS_B, 34), 500), F(SANS_B, 34), INK)
y = draw_text_block(d, tx, y + 6, wrap(d, "US fighter jet goes down near the Strait of Hormuz; pilot rescued by a US drone boat.", F(SANS, 23), 500), F(SANS, 23), (50, 50, 50))
draw_text_block(d, tx, y + 8, wrap(d, "US forces also destroy a second Iranian sea drone suspected of laying mines. — CENTCOM", F(SANS_B, 20), 500), F(SANS_B, 20), NAVY2)

# ---------- story cards ----------
cards = [
    ("PAPUA UNREST", "A week of unrest in Indonesia's Papua region kills at least 62, police say.", "flame"),
    ("BLAST AT SAROV", "Fire and blast at Russia's nuclear research centre kill five staff.", "atom"),
    ("LAGARDE TO LEAD WEF", "Christine Lagarde elected chair of the World Economic Forum.", "globe"),
    ("OECD: 3.2% GROWTH", "OECD projects global economic growth of 3.2% in 2026.", "chart"),
    ("SPACE WEAPON TEST", "China fired a satellite weapon at a missile in an unprecedented space test.", "sat"),
    ("NVIDIA GRILLED", "Senate grills Nvidia chief Jensen Huang; firm admits control failures and delays its quarterly filing.", "chip"),
]
CX, CY = 24, 412
CW, CH, GX, GY = 482, 124, 12, 10

def icon_flame(d, x, y, s):
    d.polygon([(x + s*0.5, y), (x + s*0.85, y + s*0.45), (x + s*0.7, y + s*0.45),
               (x + s*0.95, y + s*0.8), (x + s*0.5, y + s), (x + s*0.05, y + s*0.8),
               (x + s*0.3, y + s*0.45), (x + s*0.15, y + s*0.45)], fill=(220, 70, 30))
    d.polygon([(x + s*0.5, y + s*0.4), (x + s*0.68, y + s*0.62), (x + s*0.5, y + s*0.85),
               (x + s*0.32, y + s*0.62)], fill=(255, 190, 40))

def icon_atom(d, x, y, s):
    cx, cy = x + s/2, y + s/2
    d.ellipse([x, y + s*0.22, x + s, y + s*0.78], outline=TEAL, width=3)
    d.ellipse([x + s*0.22, y, x + s*0.78, y + s], outline=TEAL, width=3)
    tmp = Image.new("RGBA", (int(s), int(s)), (0, 0, 0, 0))
    td = ImageDraw.Draw(tmp)
    td.ellipse([0, int(s*0.22), int(s), int(s*0.78)], outline=TEAL + (255,), width=3)
    tmp = tmp.rotate(45, resample=Image.BICUBIC, expand=False)
    img.paste(tmp, (int(x), int(y)), tmp)
    d.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=RED)

def icon_globe(d, x, y, s):
    cx, cy = x + s/2, y + s/2
    d.ellipse([x, y, x + s, y + s], outline=NAVY2, width=4)
    d.ellipse([x + s*0.18, y + s*0.12, x + s*0.82, y + s*0.88], outline=NAVY2, width=2)
    d.line([x, cy, x + s, cy], fill=NAVY2, width=2)
    d.arc([x + s*0.1, y + s*0.25, x + s*0.9, y + s*0.75], 200, 340, fill=NAVY2, width=2)

def icon_chart(d, x, y, s):
    bars = [0.4, 0.65, 0.55, 1.0]
    bw = s / 5
    for i, h in enumerate(bars):
        bx = x + i * (bw + 6)
        d.rectangle([bx, y + s - h * s, bx + bw, y + s], fill=TEAL if i < 3 else GOLD)
    d.line([x, y + s, x + s, y + s], fill=INK, width=2)

def icon_sat(d, x, y, s):
    d.rectangle([x + s*0.1, y + s*0.35, x + s*0.32, y + s*0.65], fill=NAVY2)
    d.rectangle([x + s*0.42, y + s*0.42, x + s*0.75, y + s*0.58], fill=(120, 140, 170))
    d.rectangle([x + s*0.78, y + s*0.42, x + s*0.92, y + s*0.58], fill=(120, 140, 170))
    d.line([x + s*0.32, y + s*0.5, x + s*0.42, y + s*0.5], fill=NAVY2, width=3)
    for i in range(5):
        d.ellipse([x + s*0.55 + i * 8, y + s*0.12 - i * 3, x + s*0.55 + i * 8 + 5, y + s*0.12 - i * 3 + 5], fill=RED)

def icon_chip(d, x, y, s):
    d.rectangle([x + s*0.15, y + s*0.15, x + s*0.85, y + s*0.85], fill=(30, 30, 34))
    d.rectangle([x + s*0.35, y + s*0.35, x + s*0.65, y + s*0.65], outline=GOLD, width=3)
    for i in range(4):
        px = x + s*0.25 + i * s*0.16
        d.line([px, y + s*0.05, px, y + s*0.15], fill=(30, 30, 34), width=3)
        d.line([px, y + s*0.85, px, y + s*0.95], fill=(30, 30, 34), width=3)

ICONS = {"flame": icon_flame, "atom": icon_atom, "globe": icon_globe,
         "chart": icon_chart, "sat": icon_sat, "chip": icon_chip}

for i, (head, body, kind) in enumerate(cards):
    cx = CX + (i % 2) * (CW + GX)
    cy = CY + (i // 2) * (CH + GY)
    d.rectangle([cx, cy, cx + CW, cy + CH], fill=CARD, outline=LINE, width=2)
    d.rectangle([cx, cy, cx + 6, cy + CH], fill=RED if i % 2 == 0 else NAVY2)
    ICONS[kind](d, cx + 22, cy + 26, 72)
    tx = cx + 112
    d.text((tx, cy + 12), head, font=F(SANS_B, 24), fill=INK)
    draw_text_block(d, tx, cy + 44, wrap(d, body, F(SANS, 19), CW - 128), F(SANS, 19), (60, 60, 60), leading=24)

# ---------- also today strip ----------
AY = 816
d.rectangle([24, AY, 1000, AY + 170], fill=NAVY)
d.text((40, AY + 10), "ALSO TODAY  —  SATURDAY, DECEMBER 5, 2026", font=F(SANS_B, 22), fill=GOLD)
strip_left = [
    "US envoys head to Moscow and Dublin after Abu Dhabi Ukraine talks end without a breakthrough.",
    "Britain and France deny a purported call over Ukraine.",
    "US reports nearly 7,000 measles cases in 2026 — CDC.",
    "Ebola tops 12,500 cases, 6,166 deaths — Africa CDC.",
    "Hong Kong court convicts three in the Abby Choi murder.",
]
strip_right = [
    "Putin to skip the Trump-hosted G20 summit in Florida.",
    "Venezuela opposition leader Edmundo González returns from exile.",
    "At least 23 migrants die as a boat sinks off Tunisia.",
    "US November jobs miss expectations ahead of the Fed meeting.",
]

def draw_strip_column(x, items, y0):
    y = y0
    for t in items:
        lines = wrap(d, "•  " + t, F(SANS, 15), 452)
        y = draw_text_block(d, x, y, lines, F(SANS, 15), (235, 238, 245), leading=18)
        y += 3
    return y

draw_strip_column(40, strip_left, AY + 40)
draw_strip_column(520, strip_right, AY + 40)

# ---------- footer ----------
FY = AY + 170 + 8
d.text((24, FY), "Saturday, December 5, 2026 — the day in world news.", font=F(SANS_B, 19), fill=INK)
d.text((700, FY), "WORLD NEWS  •  5 DEC 2026", font=F(SANS_B, 19), fill=GREY)

img.save("/home/hatch/workspace/makefun/news-image-20261205/entry.png", "PNG", optimize=True)
print("saved")
