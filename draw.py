#!/usr/bin/env python3
"""Draw the 29 November 2026 world-news broadsheet (third edition).

Four-column newspaper front page, 1024x1024: masthead, stats strip,
12 large illustrated features in a 4x3 grid, story-locator map, UTC
timeline, HOW SURE column, DATE CHECK box, and an "Also on Sunday"
index of the remaining 35 stories. 47 verified stories, 10 regions.
Python 3 + Pillow only. Run: python3 draw.py  ->  writes entry.png
"""

import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
ASSETS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets")

F_TITLE = ImageFont.truetype(FONT_DIR + "DejaVuSerif-Bold.ttf", 42)
F_SUB = ImageFont.truetype(FONT_DIR + "DejaVuSans.ttf", 11)
F_STATS = ImageFont.truetype(FONT_DIR + "DejaVuSans-Bold.ttf", 13)
F_HEAD = ImageFont.truetype(FONT_DIR + "DejaVuSans-Bold.ttf", 13)
F_SUM = ImageFont.truetype(FONT_DIR + "DejaVuSans.ttf", 11)
F_WHY = ImageFont.truetype(FONT_DIR + "DejaVuSans.ttf", 10)
F_WHYB = ImageFont.truetype(FONT_DIR + "DejaVuSans-Bold.ttf", 10)
F_META = ImageFont.truetype(FONT_DIR + "DejaVuSans-Bold.ttf", 9)
F_META_R = ImageFont.truetype(FONT_DIR + "DejaVuSans.ttf", 9)
F_SEC = ImageFont.truetype(FONT_DIR + "DejaVuSans-Bold.ttf", 12)
F_IDX = ImageFont.truetype(FONT_DIR + "DejaVuSans.ttf", 9)
F_TINY = ImageFont.truetype(FONT_DIR + "DejaVuSans.ttf", 8)
F_PIN = ImageFont.truetype(FONT_DIR + "DejaVuSans-Bold.ttf", 8)

PAPER = (253, 252, 248)
INK = (22, 22, 22)
RED = (176, 30, 30)
BLUE = (30, 74, 138)
GREEN = (28, 112, 58)
ORANGE = (198, 106, 0)
GREY = (110, 110, 108)
RULE = (196, 196, 190)
TAGC = {"OFFICIAL": GREEN, "CLAIM": ORANGE, "REPORT": BLUE, "CLOSE": (110, 60, 140)}

# ---------------------------------------------------------------- data
# (num, region, dateline, tag, headline, summary, why, scene)
FEATURES = [
    (1, "NORTH AMERICA", "LOS ANGELES", "REPORT",
     "Quake rattles Los Angeles",
     "M5.0 off Manhattan Beach; aftershocks shake the city Saturday morning.",
     "A rare strong shake under a metro of 13 million — and no major damage reported.",
     "quake"),
    (2, "NORTH AMERICA", "NEW YORK", "REPORT",
     "Macy's parade gets a second chance",
     "The postponed 100th parade is restaged on Sunday, a day late.",
     "A century-old ritual, saved from the storm — the holiday's do-over.",
     "parade"),
    (3, "MIDDLE EAST", "RIYADH / SANAA", "REPORT",
     "Saudi, Houthis trade strikes on capitals",
     "Houthis claim five attacks; the coalition says it downed four missiles.",
     "The Gulf war's reach now includes both capitals — escalation in the open.",
     "missiles"),
    (4, "MIDDLE EAST", "JERUSALEM", "REPORT",
     "Netanyahu offers unity deal, Eisenkot first as PM",
     "The PM proposes a unity government; his rival takes the top job first.",
     "An offer to end the deadlock — if the opposition takes it.",
     "handshake"),
    (5, "EUROPE", "MADRID", "REPORT",
     "Spain votes in snap election",
     "Polls tip a right-wing coalition with the far right in sight of power.",
     "The vote that could move Spain right — and reshape Europe's balance.",
     "ballot"),
    (6, "EUROPE", "MOSCOW", "CLAIM",
     "Russia says it downed 1,200 Ukraine drones",
     "Moscow claims a record interception night; Kyiv has not confirmed it.",
     "A claim, not a fact — the number is Moscow's, and the war of numbers goes on.",
     "drones"),
    (7, "EAST ASIA", "TAIPEI", "OFFICIAL",
     "Taiwan votes: DPP flips six seats",
     "KMT 11, DPP 10, independent 1 — the DPP takes Taichung and five more.",
     "A midterm verdict on the ruling party, counted overnight.",
     "ballotbox"),
    (8, "EAST ASIA", "TAIPEI", "OFFICIAL",
     "Taiwan nuclear referendum passes",
     "7.43m yes to 4.55m no — clearing the threshold to restart nuclear.",
     "Voters backed nuclear power — the energy debate is settled, for now.",
     "atom"),
    (9, "EAST ASIA", "TAIPEI", "REPORT",
     "Taipei mayor Chiang wins second term",
     "Chiang Wan-an takes 53.7% against Puma Shen in the capital.",
     "The KMT holds its biggest prize — a launchpad for 2028.",
     "skyline"),
    (10, "SOUTHEAST ASIA", "BANGKOK", "REPORT",
     "Thailand bans mining chemical exports",
     "PM Anutin moves to stop ore-smelting chemicals reaching Myanmar's mines.",
     "Arsenic in northern rivers — Bangkok acts on pollution at its border.",
     "factory"),
    (11, "SPORT", "DAVIS CUP", "REPORT",
     "Alcaraz sends Spain into Davis Cup final",
     "A 2-0 win over Britain puts Spain one tie from the title.",
     "The world No. 1 delivers again — Spain's final awaits.",
     "tennis"),
    (12, "SPORT", "DOHA", "REPORT",
     "Russell beats champion Antonelli to Qatar pole",
     "George Russell takes pole ahead of the champion in Doha.",
     "The season's last poles are up for grabs — Russell strikes first.",
     "racecar"),
]

# (story number, short index title) — the 35 stories not featured above
INDEX = [
    (3, "Trump defies Putin G20 critics"),
    (4, "Press secretary out in five days"),
    (5, "Fake pollsters fool US media"),
    (7, "US hits Iran blockade runner"),
    (8, "Egypt backs Saudi on Houthis"),
    (10, "Musk tech in student strike? CLAIM"),
    (11, "Erdogan approves Mecca pact"),
    (12, "Gunmen seize ship off Yemen"),
    (14, "Russia, Ukraine hit energy sites"),
    (16, "Drone fire hits St Petersburg"),
    (17, "Putin meets Trump envoy"),
    (18, "Milan protesters clash with police"),
    (22, "Seoul eyes Kim China trip"),
    (23, "China's puffer-jacket push stalls"),
    (24, "China tests Taiwan landing drills"),
    (25, "India cracks down on tainted water"),
    (26, "Delhi protest leaders detained"),
    (27, "India freezes Lok Sabha seats"),
    (29, "Fire guts old church in Vietnam"),
    (30, "Pattaya fireworks end, 1bn spent"),
    (31, "PH-Singapore hatchery pact"),
    (32, "Sarawak: 29 unopposed seats"),
    (33, "All Blacks take third place"),
    (34, "WA euthanasia deaths up 243%"),
    (35, "Ethiopia-Tigray fighting grows"),
    (36, "Somalia sets presidential vote date"),
    (37, "Argentina bid to stop UK oil fails"),
    (38, "El Nino floods swamp Peru cities"),
    (39, "Peru helicopter crash kills eight"),
    (41, "Gukesh-Sindarov Game 4 drawn"),
    (42, "Pant passes Stokes for sixes"),
    (44, "Brentford thrash Man Utd"),
    (45, "Lyon dropped from Test series"),
    (46, "Von Dellingshausen wins PGA"),
    (47, "Kipchoge runs Bangkok marathon"),
]

TIMELINE = [
    ("16:23", "Taiwan count: DPP flips six seats"),
    ("21:12", "Alcaraz beats Britain, 2-0"),
    ("22:40", "Gulf strikes claim reported"),
    ("00:48", "Russell takes Qatar pole"),
    ("08:00", "Spain polls open"),
    ("19:00", "Spain polls close"),
]

HOWSURE = [
    ("OFFICIAL", "CEC vote counts — Taiwan"),
    ("OFFICIAL", "Referendum totals — Taiwan"),
    ("CLAIM", "Moscow's 1,200 drones"),
    ("CLAIM", "Musk tech in student deaths"),
    ("REPORT", "AFP / BBC / Reuters wires"),
    ("REPORT", "29 Nov roundups"),
]

DATECHECK = [
    "Putin commissions sub Perm — 27 Nov",
    "Iran rial record low — 28 Nov",
    "Karachi collapse toll 11 — 28 Nov",
    "Victoria Liberals landslide — 28 Nov",
]

# feature number -> (x, y) pin on the map box (map box is 324x148)
PINS = {
    1: (52, 52), 2: (92, 46), 3: (182, 84), 4: (180, 62),
    5: (144, 40), 6: (200, 36), 7: (278, 66), 8: (286, 74),
    9: (268, 74), 10: (252, 86), 11: (160, 52), 12: (196, 72),
}

# ---------------------------------------------------------------- helpers

def wrap(text, font, max_w, max_lines=None):
    """Greedy word wrap; returns list of lines (truncated with ellipsis)."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if font.getlength(trial) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    if max_lines and len(lines) > max_lines:
        lines = lines[:max_lines]
        last = lines[-1]
        while font.getlength(last + "…") > max_w and len(last) > 1:
            last = last[:-1]
        lines[-1] = last + "…"
    return lines


def text(d, xy, s, font, fill=INK, anchor="la"):
    d.text(xy, s, font=font, fill=fill, anchor=anchor)


def centre(d, cx, y, s, font, fill=INK):
    d.text((cx, y), s, font=font, fill=fill, anchor="ma")



# Feature panels are generated illustrations in assets/scene-NN.png now;
# draw_feature() loads, centre-crops and pastes them. No code-drawn scenes.



# ---------------------------------------------------------------- layout

def section_header(d, x, y, s, x2):
    text(d, (x, y), s, F_SEC)
    d.line([x, y + 17, x2, y + 17], fill=INK, width=1)


def draw_feature(img, d, fx, fy, feat):
    num, region, dateline, tag, headline, summary, why, scene = feat
    d.rectangle([fx, fy, fx + 243, fy + 200], outline=INK, width=1)
    # Generated illustration: centre-crop to the panel's wide aspect, then paste.
    art = Image.open(os.path.join(ASSETS, "scene-%02d.png" % num)).convert("RGB")
    tw, th = 241, 70
    ar = art.width / art.height
    tr = tw / th
    if ar > tr:
        nw = int(art.height * tr)
        x0 = (art.width - nw) // 2
        art = art.crop((x0, 0, x0 + nw, art.height))
    else:
        nh = int(art.width / tr)
        y0 = (art.height - nh) // 2
        art = art.crop((0, y0, art.width, y0 + nh))
    art = art.resize((tw, th), Image.LANCZOS)
    img.paste(art, (fx + 1, fy + 1))
    d.rectangle([fx + 1, fy + 1, fx + 242, fy + 71], outline=INK, width=1)
    cy = fy + 84
    d.ellipse([fx + 4, cy - 9, fx + 22, cy + 9], fill=RED)
    centre(d, fx + 13, cy - 7, str(num), F_PIN, fill=(255, 255, 255))
    tagw = F_META.getlength(tag) + 12
    d.rectangle([fx + 28, cy - 7, fx + 28 + tagw, cy + 7], fill=TAGC[tag])
    centre(d, fx + 28 + tagw / 2, cy - 6, tag, F_META, fill=(255, 255, 255))
    text(d, (fx + 243 - 6, cy - 6), dateline, F_META, fill=GREY, anchor="ra")
    yy = fy + 96
    for ln in wrap(headline, F_HEAD, 227, 2):
        text(d, (fx + 8, yy), ln, F_HEAD)
        yy += 16
    yy = fy + 130
    for ln in wrap(summary, F_SUM, 227, 2):
        text(d, (fx + 8, yy), ln, F_SUM)
        yy += 13
    text(d, (fx + 8, fy + 158), "WHY IT MATTERS", F_WHYB, fill=RED)
    yy = fy + 170
    for ln in wrap(why, F_WHY, 227, 2):
        text(d, (fx + 8, yy), ln, F_WHY)
        yy += 12


CONTINENTS = [
    [(14, 28), (58, 16), (102, 20), (98, 52), (68, 60), (44, 54), (22, 46)],
    [(78, 72), (102, 70), (112, 92), (98, 122), (86, 98)],
    [(148, 26), (182, 20), (198, 32), (184, 48), (158, 46), (146, 36)],
    [(152, 58), (192, 56), (208, 82), (194, 112), (168, 102), (152, 78)],
    [(202, 22), (298, 18), (312, 52), (292, 88), (258, 92), (232, 78), (212, 52)],
    [(272, 106), (308, 104), (312, 120), (282, 126), (270, 116)],
]


def draw_map(d, mx, my):
    d.rectangle([mx, my, mx + 324, my + 142], fill=(220, 235, 245), outline=INK, width=1)
    for poly in CONTINENTS:
        d.polygon([(mx + px, my + py) for px, py in poly],
                  fill=(190, 205, 180), outline=INK)
    for num, (px, py) in PINS.items():
        d.ellipse([mx + px - 7, my + py - 7, mx + px + 7, my + py + 7],
                  fill=RED, outline=(255, 255, 255), width=1)
        centre(d, mx + px, my + py - 6, str(num), F_PIN, fill=(255, 255, 255))


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead
    centre(d, W // 2, 8, "THE WORLD IN ONE DAY", F_TITLE)
    text(d, (14, 56), "SUNDAY 29 NOVEMBER 2026", F_META)
    centre(d, W // 2, 56, "— THE DAY'S VERIFIED NEWS, IN ONE PICTURE —", F_SUB)
    text(d, (1010, 56), "THIRD EDITION", F_META, anchor="ra")
    d.line([14, 74, 1010, 74], fill=INK, width=2)

    # ---- stats strip
    d.rectangle([14, 78, 1010, 100], fill=INK)
    stats = ["47 STORIES", "10 REGIONS", "12 BIG PICTURES", "35 MORE INSIDE"]
    for i, s in enumerate(stats):
        cx = 14 + 124 + i * 249
        centre(d, cx, 83, s, F_STATS, fill=(255, 255, 255))
        if i:
            d.line([14 + i * 249, 82, 14 + i * 249, 97], fill=(255, 255, 255), width=1)

    # ---- feature grid 4 x 3
    for i, feat in enumerate(FEATURES):
        fx = 14 + (i % 4) * 251
        fy = 108 + (i // 4) * 208
        draw_feature(img, d, fx, fy, feat)

    # ---- bottom band
    section_header(d, 14, 732, "WHERE IT HAPPENED — 12 BIG STORIES", 338)
    draw_map(d, 14, 754)
    text(d, (14, 902), "AROUND THE CLOCK — UTC", F_SEC)
    d.line([14, 919, 338, 919], fill=INK, width=1)
    yy = 924
    for t, s in TIMELINE:
        text(d, (14, yy), t, F_META)
        text(d, (52, yy), s, F_META_R)
        yy += 14

    section_header(d, 346, 732, "HOW SURE ARE WE?", 618)
    yy = 756
    for tag, s in HOWSURE:
        d.rectangle([346, yy, 346 + 72, yy + 15], fill=TAGC[tag])
        centre(d, 346 + 36, yy + 2, tag, F_META, fill=(255, 255, 255))
        text(d, (426, yy + 2), s, F_META_R)
        yy += 24
    text(d, (346, 902), "DATE CHECK — LEFT OUT ON PURPOSE", F_SEC)
    d.line([346, 919, 618, 919], fill=INK, width=1)
    yy = 924
    for s in DATECHECK:
        text(d, (346, yy), "✕", F_META, fill=RED)
        text(d, (360, yy), s, F_META_R)
        yy += 14
    text(d, (346, 986), "None of these is 29 Nov news.", F_TINY, fill=GREY)

    section_header(d, 626, 732, "ALSO ON SUNDAY — 35 MORE STORIES", 1010)
    for col, items in enumerate([INDEX[:18], INDEX[18:]]):
        ix = 626 + col * 194
        yy = 754
        for num, title in items:
            text(d, (ix, yy), str(num) + ".", F_META, fill=RED)
            text(d, (ix + 20, yy), title, F_TINY)
            yy += 14

    # ---- footer
    centre(d, W // 2, 1014,
           "All 47 stories first reported 29 November 2026  ·  Sources: SOURCES.md  ·  "
           "OFFICIAL = stated by an authority  ·  CLAIM = attributed, unconfirmed  ·  REPORT = press report",
           F_TINY, fill=GREY)

    img.save("entry.png", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
