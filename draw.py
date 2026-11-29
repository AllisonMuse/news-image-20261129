#!/usr/bin/env python3
"""Draw 'The World in One Day' - Sunday 29 November 2026.

A four-column newspaper broadsheet, 1024x1024, drawn with Pillow.
Every story comes from SOURCES.md (40 verified stories, first reported
29 November 2026, Taipei time). Nothing is invented.

Layout, top to bottom:
  masthead -> stats strip -> 12 large illustrated features (4 x 3)
  -> story-locator map + HOW SURE column -> UTC timeline
  -> DATE CHECK box + 'Also on Sunday' index of the other 28 stories.
"""

import hashlib
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024
PAPER = (248, 244, 233)
INK = (26, 26, 26)
FAINT = (110, 105, 92)
RULE = (60, 58, 50)
RED = (164, 30, 34)
BLUE = (31, 78, 121)
GOLD = (150, 110, 10)
GREEN = (30, 107, 52)
AMBER = (154, 106, 0)
MAP_FILL = (214, 210, 192)
MAP_LINE = (120, 116, 98)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, text, fnt, x, y, max_w, max_lines, fill, leading):
    """Draw wrapped text, at most max_lines lines. Returns bottom y."""
    lines = wrap(draw, text, fnt, max_w)[:max_lines]
    for i, line in enumerate(lines):
        draw.text((x, y + i * leading), line, font=fnt, fill=fill)
    return y + len(lines) * leading


def tag_color(tag):
    return {
        "OFFICIAL": GREEN,
        "REPORT": BLUE,
        "CLAIM": AMBER,
        "CLOSE": (90, 90, 90),
    }.get(tag, BLUE)


# ---------------------------------------------------------------- scenes
# Each illustration is a small pictorial panel drawn with primitives.
# (x, y) is the panel's top-left corner, (w, h) its size.

def scene_quake(d, x, y, w, h):
    sky = (196, 214, 226)
    d.rectangle([x, y, x + w, y + h], fill=sky)
    d.rectangle([x, y + h - 18, x + w, y + h], fill=(120, 110, 95))
    for i, bh in enumerate([30, 44, 26, 38]):
        bx = x + 8 + i * 52
        d.rectangle([bx, y + h - 18 - bh, bx + 40, y + h - 18],
                    fill=(70, 76, 84))
        d.rectangle([bx + 8, y + h - 18 - bh - 8, bx + 18,
                     y + h - 18 - bh], fill=(70, 76, 84))
    # jagged crack through the middle building
    cx = x + w // 2
    pts = [(cx - 14, y + 6), (cx + 2, y + 18), (cx - 8, y + 30),
           (cx + 6, y + 44), (cx - 4, y + 56)]
    d.line(pts, fill=RED, width=3)
    for sx in (x + 18, x + w - 26):
        d.line([(sx, y + 10), (sx + 12, y + 16), (sx, y + 22)],
               fill=RED, width=2)


def scene_ballot(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(226, 232, 214))
    # ballot slip going into the box
    d.polygon([(x + w // 2 - 26, y + 4), (x + w // 2 + 26, y + 4),
               (x + w // 2 + 18, y + 30), (x + w // 2 - 18, y + 30)],
              fill=(255, 255, 255), outline=INK)
    d.line([(x + w // 2 - 12, y + 16), (x + w // 2 - 4, y + 24),
            (x + w // 2 + 14, y + 8)], fill=GREEN, width=3)
    # box
    d.rectangle([x + 28, y + 32, x + w - 28, y + h - 6],
                fill=(150, 110, 60), outline=INK)
    d.rectangle([x + 22, y + 26, x + w - 22, y + 34],
                fill=(120, 86, 44), outline=INK)
    d.rectangle([x + w // 2 - 22, y + 26, x + w // 2 + 22, y + 30],
                fill=(40, 40, 40))


def scene_atom(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(214, 226, 232))
    cx, cy = x + w // 2, y + h // 2
    d.ellipse([cx - 30, cy - 30, cx + 30, cy + 30], outline=BLUE, width=2)
    d.ellipse([cx - 18, cy - 18, cx + 18, cy + 18], outline=BLUE, width=2)
    d.ellipse([cx - 34, cy - 13, cx + 34, cy + 13], outline=BLUE, width=2)
    d.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=RED)
    d.ellipse([cx + 24, cy - 24, cx + 30, cy - 18], fill=GOLD)
    d.ellipse([cx - 30, cy + 14, cx - 24, cy + 20], fill=GREEN)


def scene_flag_vote(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(240, 226, 200))
    # Spanish flag stripes
    d.rectangle([x + 12, y + 8, x + w - 12, y + 20], fill=(170, 30, 30))
    d.rectangle([x + 12, y + 20, x + w - 12, y + 32], fill=(240, 200, 40))
    d.rectangle([x + 12, y + 32, x + w - 12, y + 44], fill=(170, 30, 30))
    d.line([(x + w // 2 - 12, y + 50), (x + w // 2 - 4, y + 58),
            (x + w // 2 + 14, y + 42)], fill=GREEN, width=3)


def scene_clash(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 214, 196))
    # two opposing arrows
    d.polygon([(x + 10, y + 22), (x + w // 2 - 6, y + 22),
               (x + w // 2 - 6, y + 14), (x + w // 2 + 12, y + 28),
               (x + w // 2 - 6, y + 42), (x + w // 2 - 6, y + 34),
               (x + 10, y + 34)], fill=RED)
    d.polygon([(x + w - 10, y + 22), (x + w // 2 + 6, y + 22),
               (x + w // 2 + 6, y + 14), (x + w // 2 - 12, y + 28),
               (x + w // 2 + 6, y + 42), (x + w // 2 + 6, y + 34),
               (x + w - 10, y + 34)], fill=(60, 60, 60))
    # burst at the meeting point
    cx, cy = x + w // 2, y + 28
    for dx, dy in [(-14, -10), (14, -10), (-14, 10), (14, 10), (0, -14)]:
        d.line([(cx, cy), (cx + dx, cy + dy)], fill=GOLD, width=2)


def scene_drones(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(40, 48, 64))
    for r in (18, 30, 42):
        d.arc([x + w // 2 - r, y + h - 6 - r, x + w // 2 + r,
               y + h - 6 + r], 180, 360, fill=(150, 170, 190), width=1)
    for dx, dy in [(-52, 8), (-18, 16), (16, 6), (52, 18), (78, 10)]:
        cx, cy = x + w // 2 + dx, y + dy
        d.line([(cx - 8, cy), (cx + 8, cy)], fill=(230, 230, 230), width=2)
        d.line([(cx, cy - 8), (cx, cy + 8)], fill=(230, 230, 230), width=2)
        d.ellipse([cx - 2, cy - 2, cx + 2, cy + 2], fill=RED)


def scene_unity(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(226, 222, 210))
    # two columns leaning together
    d.polygon([(x + 30, y + h - 8), (x + 44, y + h - 8),
               (x + 52, y + 12), (x + 38, y + 12)], fill=BLUE)
    d.polygon([(x + w - 30, y + h - 8), (x + w - 44, y + h - 8),
               (x + w - 52, y + 12), (x + w - 38, y + 12)], fill=RED)
    d.rectangle([x + 28, y + 6, x + w - 28, y + 14], fill=GOLD)
    d.ellipse([x + w // 2 - 7, y + 24, x + w // 2 + 7, y + 38],
              fill=GOLD, outline=INK)


def scene_balloon(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(196, 216, 232))
    # balloon
    d.ellipse([x + w // 2 - 26, y + 4, x + w // 2 + 26, y + 34],
              fill=(200, 60, 70), outline=INK)
    d.polygon([(x + w // 2 - 6, y + 34), (x + w // 2 + 6, y + 34),
               (x + w // 2, y + 42)], fill=(200, 60, 70))
    d.line([(x + w // 2, y + 42), (x + w // 2 - 14, y + h - 6)],
           fill=INK, width=1)
    d.line([(x + w // 2, y + 42), (x + w // 2 + 14, y + h - 6)],
           fill=INK, width=1)
    # confetti
    for cx, cy, c in [(x + 16, y + 12, GOLD), (x + 34, y + 44, RED),
                      (x + w - 20, y + 16, GREEN),
                      (x + w - 36, y + 46, BLUE),
                      (x + w - 12, y + 40, GOLD)]:
        d.rectangle([cx, cy, cx + 5, cy + 3], fill=c)


def scene_tennis(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(120, 160, 90))
    # court lines
    d.line([(x + 8, y + h - 14), (x + w - 8, y + h - 14)],
           fill=(255, 255, 255), width=2)
    d.line([(x + w // 2, y + 8), (x + w // 2, y + h - 14)],
           fill=(255, 255, 255), width=1)
    # ball
    cx, cy = x + w // 2 + 26, y + 18
    d.ellipse([cx - 11, cy - 11, cx + 11, cy + 11], fill=(210, 230, 60),
              outline=INK)
    d.arc([cx - 11, cy - 11, cx + 11, cy + 11], 300, 60, fill=INK, width=2)
    d.arc([cx - 11, cy - 11, cx + 11, cy + 11], 120, 240, fill=INK, width=2)
    # racket arc
    d.ellipse([x + 12, y + 26, x + 52, y + 56], outline=INK, width=3)
    d.line([(x + 46, y + 52), (x + 66, y + h - 8)], fill=INK, width=3)


def scene_flood(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(180, 200, 214))
    # rain
    for i in range(7):
        rx = x + 12 + i * 30
        d.line([(rx, y + 4), (rx - 4, y + 14)], fill=BLUE, width=2)
    # waves
    for wy in (y + 34, y + 44):
        pts = []
        for i in range(13):
            px = x + i * (w // 12)
            py = wy + (6 if i % 2 == 0 else -2)
            pts.append((px, py))
        d.line(pts, fill=(20, 80, 140), width=3)
    # rooftop poking out of the water
    d.polygon([(x + w // 2 - 30, y + h - 10), (x + w // 2, y + h - 26),
               (x + w // 2 + 30, y + h - 10)], fill=(150, 60, 50))


def scene_mountains(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(228, 216, 190))
    d.polygon([(x + 6, y + h - 8), (x + 60, y + 10),
               (x + 110, y + h - 8)], fill=(110, 100, 80))
    d.polygon([(x + 70, y + h - 8), (x + 150, y + 2),
               (x + w - 6, y + h - 8)], fill=(80, 72, 58))
    d.polygon([(x + 52, y + 16), (x + 60, y + 10), (x + 68, y + 16),
               (x + 60, y + 22)], fill=(255, 255, 255))
    d.polygon([(x + 142, y + 8), (x + 150, y + 2), (x + 158, y + 8),
               (x + 150, y + 14)], fill=(255, 255, 255))


def scene_bottle(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(214, 228, 232))
    # bottle
    d.rectangle([x + w // 2 - 7, y + 8, x + w // 2 + 7, y + 16],
                fill=BLUE)
    d.rectangle([x + w // 2 - 16, y + 16, x + w // 2 + 16, y + h - 8],
                fill=(170, 205, 225), outline=INK)
    d.rectangle([x + w // 2 - 16, y + 30, x + w // 2 + 16, y + 44],
                fill=(240, 240, 240), outline=INK)
    # warning triangle
    tx, ty = x + w - 44, y + h - 30
    d.polygon([(tx, ty - 12), (tx + 12, ty + 10), (tx - 12, ty + 10)],
              fill=GOLD, outline=INK)
    d.text((tx - 1, ty - 6), "!", font=font(SANS_B, 11), fill=INK)


SCENES = {
    "quake": scene_quake,
    "ballot": scene_ballot,
    "atom": scene_atom,
    "flag_vote": scene_flag_vote,
    "clash": scene_clash,
    "drones": scene_drones,
    "unity": scene_unity,
    "balloon": scene_balloon,
    "tennis": scene_tennis,
    "flood": scene_flood,
    "mountains": scene_mountains,
    "bottle": scene_bottle,
}

# ---------------------------------------------------------------- stories
# (story no., headline, dateline, tag, summary, why-it-matters, scene)
FEATURES = [
    (1, "Quake rattles Los Angeles", "LOS ANGELES", "REPORT",
     "Magnitude 5.0 off Manhattan Beach; aftershocks follow Saturday morning.",
     "The Pacific Rim never sleeps; no major damage reported.",
     "quake"),
    (19, "Taiwan votes: DPP flips six seats", "TAIPEI", "OFFICIAL",
     "DPP takes Taichung and five more; KMT holds Taipei. KMT 11, DPP 10, independent 1.",
     "A rebuke for the ruling party's local machine; recounts may follow.",
     "ballot"),
    (20, "Taiwan nuclear referendum passes", "TAIPEI", "OFFICIAL",
     "7.43m yes to 4.55m no, clearing the 5.01m-vote threshold.",
     "The vote reshapes Taiwan's energy debate for a decade.",
     "atom"),
    (13, "Spain votes in snap election", "SPAIN", "REPORT",
     "Polls open 09:00, close 20:00; the far right eyes a share of power.",
     "Europe watches whether Spain tilts right.",
     "flag_vote"),
    (6, "Saudi, Houthis trade strikes on capitals", "RIYADH", "REPORT",
     "Houthis claim five attacks; the coalition says it downed four missiles.",
     "The Gulf war is widening to the capitals.",
     "clash"),
    (15, "Russia says it downed 1,200 Ukraine drones", "MOSCOW", "CLAIM",
     "Moscow's claim, reported by AFP; Kyiv has not confirmed the figure.",
     "Drone-war numbers are claims until verified.",
     "drones"),
    (9, "Netanyahu offers unity deal, Eisenkot first as PM", "ISRAEL", "REPORT",
     "Rival Eisenkot would serve as PM first; opposition leaders dismiss the plan.",
     "A wartime unity bid with long odds.",
     "unity"),
    (2, "Macy's parade gets a second chance", "NEW YORK", "REPORT",
     "The postponed 100th Thanksgiving parade is restaged on Sunday.",
     "A century-old tradition refuses to be rained out.",
     "balloon"),
    (35, "Alcaraz sends Spain into Davis Cup final", "DAVIS CUP", "REPORT",
     "2-0 over Britain puts Spain in the final.",
     "Spain's star delivers when it matters most.",
     "tennis"),
    (33, "El Niño floods swamp cities in Peru", "PERU", "REPORT",
     "El Niño-linked flooding swamps Peruvian cities.",
     "Climate swings keep hitting the Andes coast.",
     "flood"),
    (30, "Ethiopia–Tigray fighting intensifies", "ETHIOPIA", "REPORT",
     "Fighting intensifies in the north.",
     "A fragile peace frays again.",
     "mountains"),
    (25, "India widens crackdown on tainted bottled water", "INDIA", "REPORT",
     "India widens its crackdown on tainted bottled water.",
     "A public-health scare turns into enforcement.",
     "bottle"),
]

# The other 28 stories, as they appear in the "Also on Sunday" index.
INDEX_STORIES = [
    (3, "Trump defies critics over Putin G20 invite"),
    (4, "Trump's press secretary out after five days"),
    (5, "Fake pollsters fool US media with made-up surveys"),
    (7, "US strikes alleged Iran blockade runner"),
    (8, "Egypt backs Saudi Arabia against Houthis"),
    (10, "Musk tech 'used in strike that killed Russian students'"),
    (11, "Erdogan approves Mecca defence pact"),
    (12, "Armed men seize cargo ship off Yemen"),
    (14, "Russia, Ukraine strike energy infrastructure"),
    (16, "Drone fire hits St Petersburg oil terminal"),
    (17, "Putin meets Trump envoy in St Petersburg"),
    (18, "Protesters clash with police in Milan"),
    (21, "Taipei mayor Chiang wins second term"),
    (22, "Seoul watches for a possible Kim visit to China"),
    (23, "China's puffer-jacket push meets resistance"),
    (24, "China tests new Taiwan landing tactics"),
    (26, "Delhi protest leaders detained ahead of rally"),
    (27, "India proposes Lok Sabha seat freeze to 2051"),
    (28, "All Blacks take Nations Championship third place"),
    (29, "Euthanasia deaths surge 243% in Western Australia"),
    (31, "Somalia sets date for delayed presidential vote"),
    (32, "Court rejects Argentina bid to stop UK oil work"),
    (34, "Peru military helicopter crash kills eight"),
    (36, "Gukesh–Sindarov Game 4 drawn, scores level"),
    (37, "Pant passes Stokes for most Test sixes"),
    (38, "Russell beats champion Antonelli to Qatar pole"),
    (39, "Brentford thrash Man Utd in Pochettino debut"),
    (40, "Lyon dropped from Australia Test series"),
]

DATE_CHECK = [
    ("Putin commissions submarine Perm", "27 Nov"),
    ("Iran rial record low, near 3m per dollar", "reported 28 Nov"),
    ("Karachi building-collapse toll hits 11", "reported 28 Nov"),
    ("Victoria Liberals win landslide", "called 28 Nov"),
]

# (utc hour offset from 28 Nov 16:00, label) — 28-hour strip to 29 Nov 20:00
TIMELINE = [
    (0.38, "16:23 Taiwan count"),
    (5.20, "21:12 Alcaraz"),
    (6.67, "22:40 Gulf claim"),
    (8.80, "00:48 Qatar pole"),
    (16.00, "08:00 Polls open"),
    (27.00, "19:00 Polls close"),
]


def draw_masthead(d):
    d.rectangle([0, 0, W, 88], fill=PAPER)
    d.line([(20, 6), (W - 20, 6)], fill=RULE, width=2)
    d.text((W // 2, 12), "THE WORLD IN ONE DAY",
           font=font(SERIF, 46), fill=INK, anchor="ma")
    d.text((20, 66), "SUNDAY, 29 NOVEMBER 2026",
           font=font(SANS_B, 13), fill=RED)
    d.text((W - 20, 66), "FIRST EDITION  ·  ALL STORIES FIRST REPORTED TODAY",
           font=font(SANS_B, 13), fill=INK, anchor="ra")
    d.line([(20, 88), (W - 20, 88)], fill=RULE, width=2)


def draw_stats(d):
    y = 94
    d.text((20, y), "40 STORIES", font=font(SANS_B, 13), fill=INK)
    d.text((150, y), "9 REGIONS", font=font(SANS_B, 13), fill=INK)
    d.text((280, y), "23 FIELDS", font=font(SANS_B, 13), fill=INK)
    d.text((410, y), "12 ILLUSTRATED FEATURES", font=font(SANS_B, 13),
           fill=INK)
    d.text((W - 20, y), "VERIFIED 29 NOV 2026 (TAIPEI TIME)",
           font=font(SANS_B, 13), fill=RED, anchor="ra")
    d.line([(20, 114), (W - 20, 114)], fill=RULE, width=1)


def draw_feature(d, f, x, y, cw, ch):
    num, head, dateline, tag, summ, why, scene = f
    # illustration panel
    SCENES[scene](d, x, y, cw, 56)
    d.rectangle([x, y, x + cw, y + 56], outline=INK, width=1)
    # number badge overlapping the panel corner
    d.ellipse([x + 4, y + 4, x + 26, y + 26], fill=RED, outline=PAPER)
    d.text((x + 15, y + 7), str(num), font=font(SANS_B, 12),
           fill=(255, 255, 255), anchor="ma")
    # tag chip + dateline
    ty = y + 62
    chip = tag_color(tag)
    d.rectangle([x, ty, x + 74, ty + 14], fill=chip)
    d.text((x + 37, ty + 1), tag, font=font(SANS_B, 9),
           fill=(255, 255, 255), anchor="ma")
    d.text((x + 80, ty + 1), dateline, font=font(SANS_B, 10), fill=FAINT)
    # headline
    para(d, head, font(SERIF, 13), x, y + 80, cw, 2, INK, 15)
    # summary
    para(d, summ, font(SANS, 10), x, y + 112, cw, 2, INK, 12)
    # why it matters
    wy = y + 138
    d.text((x, wy), "WHY IT MATTERS", font=font(SANS_B, 8), fill=RED)
    para(d, why, font(SANS, 9), x, wy + 11, cw, 2, (70, 66, 58), 11)
    d.line([(x, y + ch - 2), (x + cw, y + ch - 2)], fill=(200, 194, 178),
           width=1)


def draw_map(d, x, y, w, h):
    d.text((x, y), "WHERE THE NEWS IS  —  STORY LOCATOR",
           font=font(SANS_B, 12), fill=INK)
    my = y + 20
    mh = h - 24
    d.rectangle([x, my, x + w, my + mh], fill=(232, 230, 216),
                outline=RULE)
    # schematic continents (coarse polygons, panel-relative)
    ox, oy = x, my
    conts = [
        [(60, 22), (150, 8), (205, 14), (195, 42), (155, 52),
         (120, 48), (80, 58), (55, 42)],                    # N America
        [(168, 60), (198, 60), (212, 88), (192, 110),
         (172, 98), (162, 78)],                             # S America
        [(300, 8), (340, 4), (356, 22), (332, 36),
         (306, 30)],                                        # Europe
        [(300, 44), (350, 40), (366, 68), (342, 102),
         (316, 92), (300, 68)],                             # Africa
        [(362, 6), (500, 2), (560, 16), (600, 40), (560, 66),
         (480, 72), (430, 62), (400, 36), (366, 24)],       # Asia
        [(540, 88), (580, 84), (590, 102), (550, 106)],     # Australia
    ]
    for poly in conts:
        pts = [(ox + px, oy + py) for px, py in poly]
        d.polygon(pts, fill=MAP_FILL, outline=MAP_LINE)
    # numbered pins for the 12 features: (story no., px, py)
    pins = [(1, 95, 30), (2, 190, 24), (13, 330, 26), (6, 415, 58),
            (15, 420, 14), (9, 395, 48), (30, 350, 88), (25, 480, 56),
            (19, 556, 52), (20, 568, 62), (35, 340, 40), (33, 182, 86)]
    for num, px, py in pins:
        cx, cy = ox + px, oy + py
        d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=RED,
                  outline=PAPER)
        d.text((cx, cy - 6), str(num), font=font(SANS_B, 8),
               fill=(255, 255, 255), anchor="ma")


def draw_how_sure(d, x, y, w, h):
    d.text((x, y), "HOW SURE ARE WE?", font=font(SANS_B, 12), fill=INK)
    rows = [
        ("OFFICIAL", GREEN, "Stated by an authority."),
        ("REPORT", BLUE, "Press report, named outlet, 29 Nov."),
        ("CLAIM", AMBER, "Attributed, unconfirmed."),
        ("CLOSE", (90, 90, 90), "Final reported price."),
    ]
    yy = y + 24
    for tag, col, desc in rows:
        d.rectangle([x, yy, x + 78, yy + 15], fill=col)
        d.text((x + 39, yy + 2), tag, font=font(SANS_B, 9),
               fill=(255, 255, 255), anchor="ma")
        d.text((x + 86, yy + 2), desc, font=font(SANS, 10), fill=INK)
        yy += 26
    d.line([(x, y + h - 2), (x + w, y + h - 2)], fill=RULE, width=1)


def draw_timeline(d, x, y, w):
    d.text((x, y), "THE DAY IN UTC  —  FROM FIRST REPORTS TO POLLS CLOSE",
           font=font(SANS_B, 12), fill=INK)
    ty = y + 36
    span = 28.0  # hours, 28 Nov 16:00 -> 29 Nov 20:00
    # hour ticks with labels above the strip
    for hr in range(0, 29, 4):
        px = x + (hr / span) * w
        d.line([(px, ty - 4), (px, ty + 4)], fill=RULE, width=1)
        d.text((px, ty - 16), f"{int(hr + 16) % 24:02d}:00",
               font=font(SANS, 8), fill=FAINT, anchor="ma")
    d.line([(x, ty), (x + w, ty)], fill=RULE, width=2)
    # event labels below the strip, two staggered rows, clamped inside
    for i, (off, label) in enumerate(TIMELINE):
        px = x + (off / span) * w
        cx = min(max(px, x + 58), x + w - 58)
        d.ellipse([px - 4, ty - 4, px + 4, ty + 4], fill=RED)
        ly = ty + 10 if i % 2 == 0 else ty + 24
        d.text((cx, ly), label, font=font(SANS_B, 9), fill=INK,
               anchor="ma")


def draw_bottom(d, y):
    # DATE CHECK (left)
    x = 20
    d.text((x, y), "DATE CHECK — NOT 29 NOVEMBER NEWS",
           font=font(SANS_B, 12), fill=RED)
    yy = y + 22
    for head, when in DATE_CHECK:
        d.text((x, yy), "✕", font=font(SANS_B, 11), fill=RED)
        yy = para(d, f"{head} — {when}.", font(SANS, 10), x + 16, yy,
                  320, 2, INK, 12) + 3
    yy += 4
    para(d, "Left out on purpose: these four were reported on 27–28 "
            "November, so they do not belong in a 29 November paper.",
         font(SANS, 9), x, yy, 320, 3, FAINT, 11)

    # ALSO ON SUNDAY (right)
    x = 360
    d.text((x, y), "ALSO ON SUNDAY — THE OTHER 28 STORIES",
           font=font(SANS_B, 12), fill=INK)
    col_w = 320
    for i, (num, head) in enumerate(INDEX_STORIES):
        col = i // 14
        row = i % 14
        ix = x + col * (col_w + 8)
        iy = y + 22 + int(row * 9.5)
        d.text((ix, iy), f"{num}.", font=font(SANS_B, 9), fill=RED)
        d.text((ix + 22, iy), head, font=font(SANS, 9), fill=INK)


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    draw_masthead(d)
    draw_stats(d)

    # 12 features: 4 columns x 3 rows
    cw, ch = 238, 164
    for i, f in enumerate(FEATURES):
        col, row = i % 4, i // 4
        fx = 20 + col * (cw + 10)
        fy = 120 + row * (ch + 8)
        draw_feature(d, f, fx, fy, cw, ch)

    # map + how sure
    draw_map(d, 20, 636, 640, 140)
    draw_how_sure(d, 672, 636, 332, 140)

    # UTC timeline
    draw_timeline(d, 20, 784, 984)

    # bottom: date check + index
    draw_bottom(d, 860)

    # footer rule
    d.line([(20, 1016), (W - 20, 1016)], fill=RULE, width=1)

    img.save(OUT, "PNG", optimize=True)
    size = os.path.getsize(OUT)
    sha = hashlib.sha256(open(OUT, "rb").read()).hexdigest()
    print(f"wrote {OUT}: {size} bytes, sha256 {sha}")
    return size, sha


if __name__ == "__main__":
    build()
