#!/usr/bin/env python3
"""draw.py — The World in One Day, Sunday 29 November 2026 (fourth edition).

A clean white four-column newspaper broadsheet: 40 verified stories
across 10 regions, 12 large illustrated headlines (each with a number
badge, a dateline, a verification tag, a headline, a two-line summary
and a WHY IT MATTERS line), a full-width lead story, a Taiwan
seat-chart data box, a story-locator map, a UTC timeline, a DATE CHECK
box, a HOW SURE source column, a stats strip, and an "Also on Sunday"
index of the remaining 28 stories.

All 12 feature pictures are AI-generated illustrations in assets/
(scene-01.png … scene-12.png), pasted in by this script; every word
on the page is drawn here with Pillow. Nothing on the page was
invented: every story, number and time comes from SOURCES.md.

Usage: python3 draw.py   (writes entry.png, 1024x1024, in this folder)
"""

import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1024, 1024
M = 12                      # outer margin
CW = W - 2 * M              # content width: 1000

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
INK = (20, 20, 20)
GREY = (110, 110, 110)
LIGHT_GREY = (200, 200, 200)
RED = (176, 0, 0)
GREEN = (27, 122, 61)
ORANGE = (199, 106, 0)
BLUE = (29, 79, 163)
OCEAN = (214, 232, 245)
LAND = (201, 220, 194)
LAND_LINE = (140, 150, 135)
KMT_BLUE = (46, 90, 172)
DPP_GREEN = (27, 158, 75)
IND_GREY = (154, 160, 166)
BAR_GREY = (107, 124, 147)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def crop_to(img, w, h):
    """Centre-crop img to the w:h aspect, then resize to (w, h)."""
    iw, ih = img.size
    target = w / h
    have = iw / ih
    if have > target:  # too wide: trim sides
        nw = int(ih * target)
        x0 = (iw - nw) // 2
        img = img.crop((x0, 0, x0 + nw, ih))
    else:              # too tall: trim top/bottom
        nh = int(iw / target)
        y0 = (ih - nh) // 2
        img = img.crop((0, y0, iw, y0 + nh))
    return img.resize((w, h), Image.LANCZOS)


def tag_chip(draw, x, y, tag):
    """Small coloured tag chip; returns its width."""
    color = {"OFFICIAL": GREEN, "CLAIM": ORANGE, "REPORT": BLUE}[tag]
    fnt = font(SANS_B, 9)
    tw = int(draw.textlength(tag, font=fnt)) + 10
    th = 14
    draw.rounded_rectangle([x, y, x + tw, y + th], radius=3, fill=color)
    draw.text((x + 5, y + 2), tag, font=fnt, fill=WHITE)
    return tw


def num_badge(draw, x, y, n, r=9):
    """Red circle with a white number, centred on (x, y)."""
    draw.ellipse([x - r, y - r, x + r, y + r], fill=RED)
    fnt = font(SANS_B, 11 if r >= 9 else 9)
    t = str(n)
    tw = draw.textlength(t, font=fnt)
    th = fnt.getbbox(t)[3]
    draw.text((x - tw / 2, y - th / 2 - 1), t, font=fnt, fill=WHITE)


# ---------------------------------------------------------------- data

# (number, headline, tag, dateline, summary, why, scene file)
FEATURES = [
    (1, "Spain votes in snap election", "REPORT", "MADRID",
     "Polls tip a right-wing coalition with the far right in sight of power — voting runs 09:00 to 20:00.",
     "The vote that could move Spain right — and reshape Europe's balance.",
     "scene-01.png"),
    (2, "Taiwan votes: DPP flips six seats", "OFFICIAL", "TAIPEI",
     "KMT 11, DPP 10, independent 1 — DPP takes Taichung, five more.",
     "A midterm verdict on the ruling party.",
     "scene-02.png"),
    (3, "Saudi, Houthis trade strikes on capitals", "REPORT", "RIYADH / SANAA",
     "Houthis claim five attacks; coalition says four missiles downed.",
     "The Gulf war now reaches both capitals.",
     "scene-03.png"),
    (4, "Netanyahu offers unity deal, Eisenkot first as PM", "REPORT", "JERUSALEM",
     "The PM proposes a unity government; the rival takes the top job first.",
     "An offer to end the deadlock.",
     "scene-04.png"),
    (5, "Quake rattles Los Angeles", "REPORT", "LOS ANGELES",
     "M5.0 off Manhattan Beach; aftershocks shake the city Saturday morning.",
     "Strong shake under a metro of 13 million.",
     "scene-05.png"),
    (6, "Macy's parade gets a second chance", "REPORT", "NEW YORK",
     "The postponed 100th parade is restaged on Sunday, a day late.",
     "A century-old ritual, saved from the storm.",
     "scene-06.png"),
    (7, "Russia says it downed 1,200 Ukraine drones", "CLAIM", "MOSCOW",
     "Moscow claims a record interception night; Kyiv has not confirmed it.",
     "A claim, not a fact, in the numbers war.",
     "scene-07.png"),
    (8, "Taiwan nuclear referendum passes", "OFFICIAL", "TAIPEI",
     "7.43m yes to 4.55m no — clearing the threshold to restart nuclear.",
     "Voters backed nuclear power.",
     "scene-08.png"),
    (9, "Taipei mayor Chiang wins second term", "REPORT", "TAIPEI",
     "Chiang Wan-an takes 53.7% against Puma Shen in the capital.",
     "The KMT holds its biggest prize.",
     "scene-09.png"),
    (10, "Thailand bans mining chemical exports", "REPORT", "BANGKOK",
     "PM Anutin moves to stop smelting chemicals reaching Myanmar's mines.",
     "Bangkok acts on pollution at its border.",
     "scene-10.png"),
    (11, "Alcaraz sends Spain into Davis Cup final", "REPORT", "DAVIS CUP",
     "A 2–0 win over Britain puts Spain one tie from the title.",
     "The world No. 1 delivers again.",
     "scene-11.png"),
    (12, "Russell beats champion Antonelli to Qatar pole", "REPORT", "DOHA",
     "George Russell takes pole ahead of the champion in Doha.",
     "The season's last poles are up for grabs.",
     "scene-12.png"),
]

# Index: the 28 remaining stories, in master-list order (number, short title)
INDEX = [
    (3, "Trump defies Putin G20 critics"),
    (4, "Press secretary out after five days"),
    (6, "US strikes Iran blockade runner"),
    (7, "Egypt backs Saudi vs Houthis"),
    (9, "Musk tech in student deaths"),
    (10, "Cargo ship seized off Yemen"),
    (12, "Russia, Ukraine hit energy sites"),
    (14, "Drone fire hits St Petersburg"),
    (15, "Putin meets Trump envoy"),
    (16, "Milan protesters clash with police"),
    (20, "Seoul watches for Kim China visit"),
    (21, "China puffer-jacket push stalls"),
    (22, "India cracks down on bottled water"),
    (23, "Delhi protest leaders detained"),
    (25, "Fire guts old church in Vietnam"),
    (26, "Pattaya fireworks end, Bt1bn spent"),
    (27, "Sarawak: 29 unopposed wins"),
    (28, "All Blacks take third place"),
    (29, "Euthanasia deaths surge 243%"),
    (30, "Ethiopia–Tigray fighting grows"),
    (31, "Somalia sets presidential vote date"),
    (32, "Argentina bid to stop UK oil fails"),
    (33, "El Niño floods swamp Peru cities"),
    (34, "Peru helicopter crash kills eight"),
    (36, "Gukesh–Sindarov Game 4 drawn"),
    (38, "Brentford thrash Man Utd"),
    (39, "Von Dellingshausen wins PGA"),
    (40, "Kipchoge runs Bangkok marathon"),
]

TIMELINE = [
    ("16:23", "Taiwan count (CEC)"),
    ("21:12", "Alcaraz beats Britain, 2–0"),
    ("22:40", "Gulf strikes claim reported"),
    ("00:48", "Russell takes Qatar pole"),
    ("08:00", "Spain polls open"),
    ("19:00", "Spain polls close"),
]

HOW_SURE = [
    ("OFFICIAL", "CEC vote counts — Taiwan"),
    ("OFFICIAL", "Referendum totals — Taiwan"),
    ("CLAIM", "Moscow's 1,200 drones"),
    ("CLAIM", "Musk tech in student deaths"),
    ("REPORT", "AFP / BBC / Reuters wires"),
    ("REPORT", "29 Nov roundups"),
]

DATE_CHECK = [
    "Putin commissions sub Perm — 27 Nov",
    "Iran rial record low — 28 Nov",
    "Karachi collapse toll 11 — 28 Nov",
    "Victoria Liberals landslide — 28 Nov",
]


# ---------------------------------------------------------------- drawing

def draw_feature_card(draw, img, x, y, w, h, feat):
    n, headline, tag, dateline, summary, why, scene = feat
    # picture with badges overlaid (number top-left, tag bottom-left,
    # dateline chip top-right)
    pic = Image.open(os.path.join(HERE, "assets", scene)).convert("RGB")
    img.paste(crop_to(pic, w, 98), (x, y))
    draw.rectangle([x, y, x + w - 1, y + 97], outline=BLACK, width=1)
    num_badge(draw, x + 12, y + 12, n, r=9)
    tag_chip(draw, x + 6, y + 98 - 20, tag)
    f_date = font(SANS_B, 8)
    dw = int(draw.textlength(dateline, font=f_date)) + 10
    draw.rounded_rectangle([x + w - 6 - dw, y + 6, x + w - 6, y + 19],
                           radius=3, fill=BLACK)
    draw.text((x + w - 6 - dw + 5, y + 8), dateline, font=f_date, fill=WHITE)
    f_head = font(SERIF, 13)
    lines = wrap(draw, headline, f_head, w)[:2]
    ty = y + 102
    for ln in lines:
        draw.text((x, ty), ln, font=f_head, fill=INK)
        ty += 15
    f_sum = font(SANS, 10)
    lines = wrap(draw, summary, f_sum, w)[:2]
    ty = y + 134
    for ln in lines:
        draw.text((x, ty), ln, font=f_sum, fill=INK)
        ty += 11
    draw.text((x, y + 158), "WHY IT MATTERS", font=font(SANS_B, 8), fill=RED)
    draw.text((x, y + 168), why, font=font(SANS, 9), fill=INK)


def draw_data_box(draw, x, y, w, h):
    draw.rectangle([x, y, x + w - 1, y + h - 1], outline=BLACK, width=1)
    ix = x + 10
    iw = w - 20
    draw.text((ix, y + 8), "TAIWAN DECIDES", font=font(SANS_B, 13), fill=INK)
    draw.text((ix, y + 26), "Local elections — 22 races decided",
              font=font(SANS, 9), fill=GREY)
    # seat chart: 11 KMT, 10 DPP, 1 IND in two rows of 11
    seats = [KMT_BLUE] * 11 + [DPP_GREEN] * 10 + [IND_GREY]
    sq, gap = 16, 3
    sx, sy = ix, y + 44
    for i, col in enumerate(seats):
        cx = sx + (i % 11) * (sq + gap)
        cy = sy + (i // 11) * (sq + gap)
        draw.rectangle([cx, cy, cx + sq - 1, cy + sq - 1], fill=col)
    ly = sy + 2 * sq + gap + 4
    draw.text((ix, ly), "■ KMT 11      ■ DPP 10      ■ IND 1",
              font=font(SANS, 9), fill=INK)
    # referendum bars
    by = ly + 20
    draw.text((ix, by), "REFERENDUM — YES 7.43m vs NO 4.55m",
              font=font(SANS_B, 9), fill=INK)
    bw = 200
    draw.rectangle([ix, by + 16, ix + bw, by + 26], fill=DPP_GREEN)
    draw.text((ix + 6, by + 16), "YES 7.43m", font=font(SANS_B, 9), fill=WHITE)
    now = int(4.55 / 7.43 * bw)
    draw.rectangle([ix, by + 30, ix + now, by + 40], fill=BAR_GREY)
    draw.text((ix + 6, by + 30), "NO 4.55m", font=font(SANS_B, 9), fill=WHITE)
    # threshold tick at 5.01m
    tx = ix + int(5.01 / 7.43 * bw)
    draw.line([tx, by + 14, tx, by + 42], fill=RED, width=2)
    draw.text((tx + 3, by + 43), "threshold 5.01m", font=font(SANS, 8), fill=RED)
    draw.text((ix, by + 58), "Chiang 53.7% in Taipei",
              font=font(SANS_B, 10), fill=INK)


def draw_map(draw, x, y, w, h):
    draw.rectangle([x, y, x + w - 1, y + h - 1], fill=OCEAN, outline=BLACK, width=1)
    polys = [
        [(28, 28), (64, 12), (104, 20), (96, 48), (66, 54), (36, 50)],
        [(80, 58), (100, 58), (96, 90), (84, 86)],
        [(148, 20), (172, 14), (182, 30), (162, 40), (148, 34)],
        [(152, 44), (182, 44), (192, 72), (168, 88), (152, 68)],
        [(186, 14), (278, 10), (298, 34), (268, 62), (228, 68), (196, 48)],
        [(258, 74), (288, 74), (292, 88), (262, 88)],
    ]
    for poly in polys:
        pts = [(x + px, y + py) for px, py in poly]
        draw.polygon(pts, fill=LAND, outline=LAND_LINE)
    pins = {1: (156, 32), 2: (272, 52), 3: (216, 50), 4: (204, 40),
            5: (40, 38), 6: (88, 36), 7: (180, 24), 8: (280, 62),
            9: (258, 66), 10: (244, 54), 11: (166, 42), 12: (226, 58)}
    for n, (px, py) in pins.items():
        num_badge(draw, x + px, y + py, n, r=6)


def main():
    img = Image.new("RGB", (W, H), WHITE)
    draw = ImageDraw.Draw(img)

    # ---- masthead
    f_title = font(SERIF, 46)
    title = "THE WORLD IN ONE DAY"
    tw = draw.textlength(title, font=f_title)
    draw.text(((W - tw) / 2, 6), title, font=f_title, fill=BLACK)
    f_meta = font(SANS_B, 10)
    draw.text((M, 52), "SUNDAY 29 NOVEMBER 2026", font=f_meta, fill=INK)
    tagline = "— THE DAY'S VERIFIED NEWS, IN ONE PICTURE —"
    tw = draw.textlength(tagline, font=f_meta)
    draw.text(((W - tw) / 2, 52), tagline, font=f_meta, fill=INK)
    right = "FOURTH EDITION"
    draw.text((W - M - draw.textlength(right, font=f_meta), 52),
              right, font=f_meta, fill=INK)
    draw.line([M, 64, W - M, 64], fill=BLACK, width=2)

    # ---- stats strip
    draw.rectangle([M, 68, W - M, 90], fill=BLACK)
    stats = ["40 STORIES", "10 REGIONS", "12 BIG PICTURES", "28 MORE INSIDE"]
    f_stat = font(SANS_B, 13)
    seg = CW / len(stats)
    for i, s in enumerate(stats):
        tw = draw.textlength(s, font=f_stat)
        draw.text((M + i * seg + (seg - tw) / 2, 73), s, font=f_stat, fill=WHITE)

    # ---- lead story (feature 1: Spain)
    n, headline, tag, dateline, summary, why, scene = FEATURES[0]
    ly = 94
    pic = Image.open(os.path.join(HERE, "assets", scene)).convert("RGB")
    img.paste(crop_to(pic, 418, 164), (M, ly))
    draw.rectangle([M, ly, M + 417, ly + 163], outline=BLACK, width=1)
    tx = M + 430
    twd = 570
    num_badge(draw, tx + 10, ly + 12, n, r=10)
    tag_chip(draw, tx + 28, ly + 4, tag)
    f_date = font(SANS_B, 10)
    dw = draw.textlength(dateline, font=f_date)
    draw.text((tx + twd - dw, ly + 6), dateline, font=f_date, fill=GREY)
    f_head = font(SERIF, 26)
    draw.text((tx, ly + 26), headline, font=f_head, fill=INK)
    f_sum = font(SANS, 12)
    lines = wrap(draw, summary, f_sum, twd)[:2]
    ty = ly + 62
    for ln in lines:
        draw.text((tx, ty), ln, font=f_sum, fill=INK)
        ty += 16
    draw.text((tx, ty + 6), "WHY IT MATTERS", font=font(SANS_B, 10), fill=RED)
    f_why = font(SANS, 11)
    lines = wrap(draw, why, f_why, twd)[:2]
    ty = ty + 22
    for ln in lines:
        draw.text((tx, ty), ln, font=f_why, fill=INK)
        ty += 14
    draw.line([M, 262, W - M, 262], fill=BLACK, width=1)

    # ---- feature grid: rows of 4, features 2-9, then 10-12 + data box
    col_w, gap = 244, 8
    cols = [M + i * (col_w + gap) for i in range(4)]
    rows_y = [268, 452, 636]
    row_h = 178
    for r, y0 in enumerate(rows_y):
        for c in range(4):
            idx = 1 + r * 4 + c
            if idx <= 11:
                draw_feature_card(draw, img, cols[c], y0, col_w, row_h,
                                  FEATURES[idx])
            else:
                draw_data_box(draw, cols[c], y0, col_w, row_h)
    draw.line([M, 820, W - M, 820], fill=BLACK, width=1)

    # ---- bottom band
    by = 826
    # column A: map + UTC timeline
    ax, aw = M, 318
    draw.text((ax, by), "WHERE IT HAPPENED — 12 BIG STORIES",
              font=font(SANS_B, 10), fill=INK)
    draw_map(draw, ax, by + 14, aw, 90)
    draw.text((ax, by + 108), "AROUND THE CLOCK — UTC",
              font=font(SANS_B, 10), fill=INK)
    f_tl = font(SANS, 9)
    f_tlb = font(SANS_B, 9)
    ty = by + 122
    for t, label in TIMELINE:
        draw.text((ax, ty), t, font=f_tlb, fill=INK)
        draw.text((ax + 42, ty), label, font=f_tl, fill=INK)
        ty += 10
    # column B: HOW SURE + DATE CHECK
    bx, bw = 342, 218
    draw.text((bx, by), "HOW SURE ARE WE?", font=font(SANS_B, 10), fill=INK)
    ty = by + 16
    for tag, text in HOW_SURE:
        tag_chip(draw, bx, ty, tag)
        draw.text((bx + 66, ty + 1), text, font=font(SANS, 9), fill=INK)
        ty += 15
    draw.text((bx, by + 110), "DATE CHECK — LEFT OUT ON PURPOSE",
              font=font(SANS_B, 10), fill=INK)
    ty = by + 124
    for item in DATE_CHECK:
        draw.text((bx, ty), "× " + item, font=font(SANS, 9), fill=INK)
        ty += 12
    draw.text((bx, ty + 2), "None of these is 29 Nov news.",
              font=font(SANS, 8), fill=GREY)
    # column C: index
    cx, cw = 572, 440
    draw.text((cx, by), "ALSO ON SUNDAY — 28 MORE STORIES",
              font=font(SANS_B, 10), fill=INK)
    f_idx = font(SANS, 9)
    half = len(INDEX) // 2
    for col_i, part in enumerate([INDEX[:half], INDEX[half:]]):
        ix = cx + col_i * 222
        ty = by + 16
        for num, title in part:
            draw.text((ix, ty), f"{num}. {title}", font=f_idx, fill=INK)
            ty += 12
    # vertical separators
    draw.line([336, by, 336, by + 184], fill=LIGHT_GREY, width=1)
    draw.line([566, by, 566, by + 184], fill=LIGHT_GREY, width=1)

    # ---- footer
    foot = ("All 40 stories first reported 29 Nov 2026 · Sources: SOURCES.md · "
            "OFFICIAL = authority · CLAIM = unconfirmed · REPORT = press report")
    f_foot = font(SANS, 8)
    tw = draw.textlength(foot, font=f_foot)
    draw.text(((W - tw) / 2, 1012), foot, font=f_foot, fill=GREY)

    img.save(os.path.join(HERE, "entry.png"), optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
