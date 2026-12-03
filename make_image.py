#!/usr/bin/env python3
"""Generate entry.png for news-image-20261203.

Newspaper front-page infographic: six verified stories from
Thursday 3 December 2026. Deterministic output (fixed layout, no
randomness, no timestamps inside the image).
"""
import math
import os
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
M = 34  # outer margin
FONT_DIR = "/usr/share/fonts/truetype/noto"

SERIF_BLACK = os.path.join(FONT_DIR, "NotoSerif-Black.ttf")
SERIF_BOLD = os.path.join(FONT_DIR, "NotoSerif-Bold.ttf")
SANS_BLACK = os.path.join(FONT_DIR, "NotoSans-Black.ttf")
SANS_BOLD = os.path.join(FONT_DIR, "NotoSans-Bold.ttf")
SANS = os.path.join(FONT_DIR, "NotoSans-Regular.ttf")
SANS_SEMI = os.path.join(FONT_DIR, "NotoSans-SemiBold.ttf")


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def starburst(d, cx, cy, r_out, r_in, n, fill):
    pts = []
    for i in range(2 * n):
        r = r_out if i % 2 == 0 else r_in
        a = math.pi * i / n - math.pi / 2
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    d.polygon(pts, fill=fill)


def draw_icon(d, kind, x, y, w, h):
    """Draw a flat pictogram inside box (x, y, w, h)."""
    cx, cy = x + w // 2, y + h // 2
    if kind == "ukraine":
        # skyline + explosion starburst, blue/yellow
        base = y + h - 12
        for bx, bw, bh in [(x + 8, 26, 34), (x + 38, 20, 48), (x + 62, 24, 30)]:
            d.rectangle([bx, base - bh, bx + bw, base], fill="#2f5d8a")
        d.rectangle([x + 8, base - 34, x + 34, base - 30], fill="#2f5d8a")
        starburst(d, cx + 18, cy - 8, 26, 11, 8, "#f2b705")
        starburst(d, cx + 18, cy - 8, 14, 6, 8, "#e4572e")
        d.rectangle([x + w - 34, base - 26, x + w - 10, base], fill="#f2c200")
        d.rectangle([x + w - 34, base - 26, x + w - 10, base - 13], fill="#2f6fb2")
    elif kind == "climate":
        # thermometer, mercury to the top
        d.ellipse([cx - 20, y + h - 34, cx + 20, y + h + 4], fill="#c0392b")
        d.rounded_rectangle([cx - 11, y + 8, cx + 11, y + h - 16], 11, fill="#ffffff", outline="#8a8a8a", width=2)
        d.rounded_rectangle([cx - 7, y + 14, cx + 7, y + h - 22], 7, fill="#c0392b")
        d.ellipse([cx - 14, y + h - 30, cx + 14, y + h - 2], fill="#c0392b")
        # sun
        sx, sy = x + 34, y + 14
        d.ellipse([sx - 9, sy - 9, sx + 9, sy + 9], fill="#f2b705")
        for a in range(0, 360, 45):
            r = math.radians(a)
            d.line([sx + 13 * math.cos(r), sy + 13 * math.sin(r),
                    sx + 19 * math.cos(r), sy + 19 * math.sin(r)], fill="#f2b705", width=3)
    elif kind == "flags":
        # China flag + North Korea flag on poles
        d.line([x + 26, y + 4, x + 26, y + h - 6], fill="#5a4632", width=3)
        d.line([x + w - 26, y + 4, x + w - 26, y + h - 6], fill="#5a4632", width=3)
        d.rectangle([x + 28, y + 6, x + 28 + 46, y + 34], fill="#de2910")
        d.ellipse([x + 33, y + 11, x + 41, y + 19], fill="#ffde00")
        for sx, sy in [(46, 12), (50, 18), (46, 24), (40, 20)]:
            d.ellipse([x + sx, y + sy, x + sx + 4, y + sy + 4], fill="#ffde00")
        fx = x + w - 72
        d.rectangle([fx, y + 6, fx + 44, y + 34], fill="#ffffff", outline="#8a8a8a")
        d.rectangle([fx, y + 6, fx + 44, y + 12], fill="#024fa2")
        d.rectangle([fx, y + 28, fx + 44, y + 34], fill="#024fa2")
        d.rectangle([fx, y + 12, fx + 44, y + 28], fill="#ed1c27")
        d.ellipse([fx + 14, y + 11, fx + 30, y + 29], fill="#ffffff")
        starburst(d, fx + 22, y + 20, 7, 3, 5, "#ed1c27")
    elif kind == "nato":
        # shield with four-point star
        pts = [(cx, y + 4), (cx + 26, y + 12), (cx + 26, y + 34),
               (cx, y + h - 6), (cx - 26, y + 34), (cx - 26, y + 12)]
        d.polygon(pts, fill="#1f3a93", outline="#ffffff")
        starburst(d, cx, cy - 2, 20, 6, 4, "#ffffff")
    elif kind == "israel":
        # parliament building: pediment, columns, dome
        d.polygon([(cx - 34, y + 30), (cx + 34, y + 30), (cx, y + 12)], fill="#7a6a53")
        d.rectangle([cx - 36, y + 30, cx + 36, y + 34], fill="#7a6a53")
        for i in range(-2, 3):
            px = cx + i * 14
            d.rectangle([px - 4, y + 34, px + 4, y + h - 12], fill="#9c8b74")
        d.rectangle([cx - 38, y + h - 12, cx + 38, y + h - 8], fill="#7a6a53")
        d.arc([cx - 12, y - 2, cx + 12, y + 16], 180, 360, fill="#2e6f8e", width=4)
    elif kind == "chip":
        # AI chip with pins
        d.rounded_rectangle([cx - 26, cy - 26, cx + 26, cy + 26], 6, fill="#1a7f37")
        d.rounded_rectangle([cx - 15, cy - 15, cx + 15, cy + 15], 3, fill="#ffffff")
        f = font(SANS_BLACK, 22)
        d.text((cx, cy), "AI", font=f, fill="#1a7f37", anchor="mm")
        for i in range(3):
            off = -16 + i * 16
            d.line([cx + off, cy - 26, cx + off, cy - 34], fill="#555555", width=3)
            d.line([cx + off, cy + 26, cx + off, cy + 34], fill="#555555", width=3)
            d.line([cx - 26, cy + off, cx - 34, cy + off], fill="#555555", width=3)
            d.line([cx + 26, cy + off, cx + 34, cy + off], fill="#555555", width=3)


STORIES = [
    dict(num="1", kicker="UKRAINE · WAR", kind="ukraine", band="#8e2f26",
         head="Russian strikes kill 24 across Ukraine",
         body="Drones and missiles hit Kyiv and Kharkiv, damaging the German embassy and the National Opera; six died at a bus station."),
    dict(num="2", kicker="CLIMATE · RECORD HEAT", kind="climate", band="#b3541e",
         head="World passes 2°C warming for first time",
         body="November 2026 was the first month ever more than 2°C above pre-industrial levels — 2.05°C, a record, Copernicus data show."),
    dict(num="3", kicker="ASIA · DIPLOMACY", kind="flags", band="#a4123f",
         head="Kim makes first state visit to China",
         body="Kim Jong Un met Xi Jinping in Beijing. The two leaders pledged closer cooperation between China and North Korea."),
    dict(num="4", kicker="NATO · ALLIANCE SPLIT", kind="nato", band="#1f3a5f",
         head="Allies split on shooting down Russian missiles",
         body="Poland urged NATO to intercept missiles threatening allied land. The US warned the war could spill into NATO territory."),
    dict(num="5", kicker="ISRAEL · POLITICS", kind="israel", band="#2e6f5e",
         head="Eisenkot seals deals to replace Netanyahu",
         body="Gadi Eisenkot struck coalition deals with Bennett and allies and moved closer to forming a new Israeli government."),
    dict(num="6", kicker="TECH · CHIPS", kind="chip", band="#1a5c2e",
         head="Nvidia chief faces Senate over China chips",
         body="Jensen Huang testifies on how AI chips reached China. Lawmakers say his top lawyer's account contradicted his own."),
]

img = Image.new("RGB", (W, H), "#f6f1e3")
d = ImageDraw.Draw(img)

# outer double rule
d.rectangle([14, 14, W - 14, H - 14], outline="#1a1a1a", width=3)
d.rectangle([22, 22, W - 22, H - 22], outline="#1a1a1a", width=1)

# masthead
f_mast = font(SERIF_BLACK, 64)
d.text((W // 2, 78), "THE WORLD IN ONE PAGE", font=f_mast, fill="#111111", anchor="mm")
d.line([M, 118, W - M, 118], fill="#111111", width=3)
f_date = font(SANS_BOLD, 25)
d.text((W // 2, 143), "THURSDAY 3 DECEMBER 2026  ·  SIX STORIES", font=f_date, fill="#8e2f26", anchor="mm")

# grid: 2 cols x 3 rows
col_w = 460
gap = 16
row_h = 246
top = 168
for i, s in enumerate(STORIES):
    col, row = i % 2, i // 2
    x0 = M + col * (col_w + gap)
    y0 = top + row * (row_h + gap)
    x1, y1 = x0 + col_w, y0 + row_h
    d.rectangle([x0, y0, x1, y1], fill="#fffdf6", outline="#1a1a1a", width=2)
    # icon band
    band_h = 84
    d.rectangle([x0 + 2, y0 + 2, x1 - 2, y0 + band_h], fill=s["band"])
    draw_icon(d, s["kind"], x0 + 56, y0 + 2, 180, band_h)
    # number badge
    d.ellipse([x0 + 12, y0 + 12, x0 + 48, y0 + 48], fill="#ffffff")
    f_num = font(SANS_BLACK, 24)
    d.text((x0 + 30, y0 + 30), s["num"], font=f_num, fill="#111111", anchor="mm")
    # kicker on band, right side
    f_kick = font(SANS_BOLD, 19)
    d.text((x1 - 14, y0 + 30), s["kicker"], font=f_kick, fill="#ffffff", anchor="rm")
    # headline + body
    tx = x0 + 16
    tw = col_w - 32
    f_head = font(SANS_BOLD, 27)
    lines = wrap(d, s["head"], f_head, tw)[:2]
    y = y0 + band_h + 12
    for ln in lines:
        d.text((tx, y), ln, font=f_head, fill="#111111")
        y += 33
    f_body = font(SANS, 20)
    lines = wrap(d, s["body"], f_body, tw)[:3]
    y += 4
    for ln in lines:
        d.text((tx, y), ln, font=f_body, fill="#333333")
        y += 26

# footer
fy = top + 3 * row_h + 2 * gap + 12
f_foot = font(SANS_SEMI, 18)
d.text((W // 2, fy), "Sources: AFP · BBC · Reuters · Copernicus Climate Change Service · Al Jazeera · Haaretz",
       font=f_foot, fill="#555555", anchor="mm")
d.text((W // 2, fy + 26), "All six stories were reported on 3 December 2026.",
       font=f_foot, fill="#555555", anchor="mm")

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out, "PNG", optimize=True)
print("wrote", out, os.path.getsize(out), "bytes")
