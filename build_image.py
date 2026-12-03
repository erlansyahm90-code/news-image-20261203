#!/usr/bin/env python3
"""Render the one-page world-news front page for Thursday 3 December 2026.

The format follows the deep specification distilled from the whole
prize field of the two finished editions (see
~/workspace/makefun/SPESIFIKASI-JUARA-NEWS-IMAGE.md): the champions of
news-image-20261118 (@saputra-perlindungan, 51 stories) and
news-image-20261129 (@mals620, 45 stories) and all 20 top-10 entries
share one format -- a numbered, illustrated, status-marked front page.

This page: 55 date-checked stories from 27 regions, 16 of them drawn
as illustrated cards (a big lead with a data bar and a WHY IT MATTERS
line, plus 15 cards), a world map whose pins are the card numbers, a
numbered ALSO ON list (17-55) with the outlet of every story, a UTC
strip of real event times, and a DATE CHECK panel naming the stories
thrown out for not being Thursday's news.

Every story carries a status from the printed taxonomy -- OFFICIAL
(an authority's own word or count), CONFIRMED (two or more outlets),
REPORTED (one outlet or monitor), CLAIM (one side's word, unverified)
-- and prints its sources. See NOTES.md for the source, date and
status basis of each numbered story. The Buffett card is the day's
tribute wave -- the death itself was Tuesday 1 December, and the DATE
CHECK panel says so.

Output: a 1024x1024 PNG, well under the 1 MiB limit, byte-identical
on every run.
"""

import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONT_DIR = "/usr/share/fonts/truetype/dejavu"

W = 1024
H = 1024
OUT = os.path.join(HERE, "entry.png")

# ---- palette ---------------------------------------------------------
PAPER = (247, 243, 236)      # warm newsprint
CARD = (255, 255, 255)       # cards
INK = (22, 22, 22)           # body text
MUTED = (96, 92, 84)         # secondary text
RULE = (196, 188, 172)       # hairlines
RED = (165, 32, 32)          # accents / claim
DARK = (26, 26, 30)          # dark bands
CREAM = (247, 243, 236)      # text on dark
NAVY = (27, 42, 74)          # OFFICIAL chip / top band
GREEN = (22, 101, 52)        # CONFIRMED chip
AMBER = (198, 106, 8)        # REPORTED chip
SEA = (168, 198, 214)
SKY = (216, 228, 236)
SUN = (233, 186, 76)

STATUS_COLORS = {
    "OFFICIAL": NAVY,
    "CONFIRMED": GREEN,
    "REPORTED": AMBER,
    "CLAIM": (185, 28, 28),
}

# ---- fonts -----------------------------------------------------------

def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)

F_TOP = font("DejaVuSans-Bold.ttf", 12)
F_TOPR = font("DejaVuSans.ttf", 11)
F_DATE = font("DejaVuSerif-Bold.ttf", 49)
F_SUB = font("DejaVuSerif.ttf", 15)
F_TICK = font("DejaVuSans-Bold.ttf", 10)
F_KICK = font("DejaVuSans-Bold.ttf", 9)
F_LEAD_HEAD = font("DejaVuSans-Bold.ttf", 21)
F_HEAD = font("DejaVuSans-Bold.ttf", 11)
F_DET = font("DejaVuSans.ttf", 9)
F_SRC = font("DejaVuSans.ttf", 9)
F_CHIP = font("DejaVuSans-Bold.ttf", 9)
F_CHIP_S = font("DejaVuSans-Bold.ttf", 8)
F_BADGE = font("DejaVuSans-Bold.ttf", 10)
F_BADGE_S = font("DejaVuSans-Bold.ttf", 9)
F_BAR = font("DejaVuSans-Bold.ttf", 10)
F_WHY = font("DejaVuSans.ttf", 10)
F_WHY_B = font("DejaVuSans-Bold.ttf", 10)
F_ALSO_H = font("DejaVuSans-Bold.ttf", 13)
F_ALSO = font("DejaVuSans.ttf", 10)
F_ALSO_B = font("DejaVuSans-Bold.ttf", 10)
F_DC = font("DejaVuSans.ttf", 10)
F_DC_B = font("DejaVuSans-Bold.ttf", 10)
F_LEG = font("DejaVuSans.ttf", 9)
F_MAP_T = font("DejaVuSans-Bold.ttf", 10)
F_MAP_R = font("DejaVuSans.ttf", 9)

# ---- the day's news, numbered as printed ------------------------------
# Card: (num, status, stat tab, region line, headline, detail,
#        source line, scene key). Statuses follow NOTES.md: CONFIRMED =
# two or more outlets; REPORTED = one outlet; OFFICIAL = an authority's
# own count (the SMMT registration count for Britain's car sales).

LEAD = (1, "CONFIRMED", None, "KYIV · EUROPE · WAR",
        "Russian strikes kill at least 24; German embassy "
        "damaged in Kyiv",
        None,
        "Thu 3 Dec · BBC · Al Jazeera (BBC counts 25 dead)",
        "kyiv")

CARDS = [
    (2, "REPORTED", "220+ DEAD", "WEST AFRICA · Mauritania",
     "Boat disaster: 220+ dead off Mauritania",
     "Hundreds missing; tolls conflict",
     "Thu 3 Dec · BBC", "boat"),
    (3, "CONFIRMED", "AGED 96", "USA · Omaha",
     "The world mourns Warren Buffett",
     "Obama and Clinton lead the tributes",
     "Thu 3 Dec · BBC · Al Jazeera · AP", "chart"),
    (4, "REPORTED", "20,000 TENTS", "MIDDLE EAST · Gaza",
     "Winter storm floods 20,000 Gaza tents",
     "Meningitis fears as shelters flood",
     "Thu 3 Dec · Al Jazeera", "tents"),
    (5, "CONFIRMED", "BOARDED", "ARABIAN SEA",
     "EU boards Russian 'shadow fleet' tanker",
     "'Tightening the net' on shadow fleet",
     "Thu 3 Dec · BBC · AP", "tanker"),
    (6, "REPORTED", "122 BODIES", "SOUTH AFRICA · Cape Town",
     "122 bodies found at funeral parlour",
     "Police open a fraud investigation",
     "Thu 3 Dec · BBC", "parlour"),
    (7, "REPORTED", "FUEL QUEUES", "AFRICA · Malawi",
     "Fuel crisis grips Malawi",
     "A week-long wait just to get fuel",
     "Thu 3 Dec · BBC", "fuel"),
    (8, "REPORTED", "PMI 50.9", "ASIA · Japan",
     "Services growth slows to 6-month low",
     "November PMI 50.9 as expansion cools",
     "Thu 3 Dec · Reuters", "factory"),
    (9, "OFFICIAL", "34.3%", "EUROPE · Britain",
     "Electric cars take record sales share",
     "55,104 electric cars registered",
     "Thu 3 Dec · SMMT count · Reuters", "car_ev"),
    (10, "CONFIRMED", "12 HOURS", "USA · Washington",
     "Huang's 12-hour Congress grilling ends",
     "Lawmakers frustrated; probe widens",
     "Thu 3 Dec · AP · BBC · Al Jazeera", "capitol"),
    (11, "CONFIRMED", "704,000", "USA · Detroit",
     "Ford recalls 704,000 US vehicles",
     "Carbon monoxide may leak into cabin",
     "Thu 3 Dec · AP · BBC", "car_warn"),
    (12, "REPORTED", "2-1", "ENGLAND · Newcastle",
     "Newcastle beat Man United 2-1",
     "United's relegation woes grow",
     "Thu 3 Dec · Al Jazeera", "pitch"),
    (13, "REPORTED", "6 CLEAR", "SPAIN · Barcelona",
     "Yamal stars as Barça beat Atlético",
     "Barça stay six points clear at top",
     "Thu 3 Dec · BBC Sport", "pitch_night"),
    (14, "REPORTED", "UN WARNING", "AFRICA · Horn of Africa",
     "Famine warnings 'flashing red'",
     "UN chief urges urgent action",
     "Thu 3 Dec · Al Jazeera", "drought"),
    (15, "OFFICIAL", None, "MIDDLE EAST · Syria",
     "Trump clears Syria for US military aid",
     "Cleared via the Federal Register",
     "Thu 3 Dec · Federal Register · Reuters", "truck"),
    (16, "CONFIRMED", None, "UKRAINE TALKS · NATO",
     "Rubio warns war risks spreading",
     "Warning as he heads to NATO talks",
     "Thu 3 Dec · BBC · Reuters · Al Jazeera", "podium"),
]

# ALSO ON list: (num, label, outlets, status). Chips print only for
# CLAIM and REPORTED, as on the champion pages; CONFIRMED and OFFICIAL
# items carry their outlets in brackets.
ALSO = [
    (17, "Lebanon hands ex-Assad aide to France", "Reuters · Al Jazeera", "CONFIRMED"),
    (18, "DR Congo: thousands flee to Burundi", "BBC", "REPORTED"),
    (19, "Tehran threatens regional energy hubs", "Al Jazeera", "CLAIM"),
    (20, "Cape Town: housing crisis bites", "Al Jazeera", "REPORTED"),
    (21, "UK: two arrested over Iran intelligence", "Al Jazeera", "REPORTED"),
    (22, "Beijing: Xi vows 'firm support' to Kim", "BBC · AP · Reuters", "CONFIRMED"),
    (23, "Israel: Eisenkot close to forming govt", "AP · Al Jazeera", "CONFIRMED"),
    (24, "US top court split on assault-rifle bans", "AP · BBC", "CONFIRMED"),
    (25, "US Senate passes Epstein files bill", "AP · BBC · Al Jazeera", "CONFIRMED"),
    (26, "Mexico: lawmakers camp in election HQ", "Reuters", "REPORTED"),
    (27, "West Bank: Pope, King condemn attacks", "BBC · Al Jazeera", "CONFIRMED"),
    (28, "US House: Jeffries sets the agenda", "Reuters", "REPORTED"),
    (29, "Judge dismisses Trump Maine sports case", "Al Jazeera", "REPORTED"),
    (30, "Seoul: record 2027 budget approved", "Reuters", "REPORTED"),
    (31, "Lutnick to testify at Senate hearing", "Al Jazeera", "REPORTED"),
    (32, "Markets: dollar at a 19-month high", "Reuters", "REPORTED"),
    (33, "Trade: Mexico seeks US tariff cuts", "Reuters", "REPORTED"),
    (34, "Paraguay: ex-first lady charged, $350k", "AP · BBC · Al Jazeera", "CONFIRMED"),
    (35, "Business Insider cuts 25% of staff", "Al Jazeera", "REPORTED"),
    (36, "Northern Star weighs $25.6bn gold bid", "Reuters", "REPORTED"),
    (37, "Asia stocks rise for a sixth day", "Reuters", "REPORTED"),
    (38, "Chip war: giants shift to local chips", "Reuters", "REPORTED"),
    (39, "AI in schools: parents sue Google", "Al Jazeera", "REPORTED"),
    (40, "AI test: OpenAI beats UK cyber test", "Al Jazeera", "REPORTED"),
    (41, "Encryption: Anthropic finds flaws", "BBC", "REPORTED"),
    (42, "Canada warns of AI threats to websites", "BBC", "REPORTED"),
    (43, "BBC Verify: real or fake storm video?", "BBC", "REPORTED"),
    (44, "UNESCO: Chinese cuisine wins heritage", "BBC", "REPORTED"),
    (45, "UNESCO: Palestinian bread honoured", "AP", "REPORTED"),
    (46, "Chile: French athletes freed in photo row", "BBC", "REPORTED"),
    (47, "US airport: Trump defends John Wayne name", "BBC", "REPORTED"),
    (48, "Los Angeles: wildlife crossing opens", "AP", "REPORTED"),
    (49, "Washington: 'People's Tree' lights up", "BBC", "REPORTED"),
    (50, "Streaming: Bad Bunny tops Spotify Wrapped", "AP", "REPORTED"),
    (51, "Arsenal: scoring woes continue", "BBC", "REPORTED"),
    (52, "Baseball: MLB owners lock out players", "AP", "REPORTED"),
    (53, "Golf: Woods says he is ready to return", "Al Jazeera", "CLAIM"),
    (54, "CAF: Hakimi, Chawinga players of year", "Al Jazeera", "REPORTED"),
    (55, "NHL: driver pleads guilty in fatal crash", "BBC", "REPORTED"),
]

# Real UTC times from NOTES.md (Reuters/BBC/Al Jazeera timestamps,
# 3 Dec 2026).
UTC_STRIP = [
    ("00:03", "EV record"),
    ("00:35", "Japan slows"),
    ("00:57", "Chile freed"),
    ("01:59", "Wayne row"),
    ("04:42", "Toll doubted"),
    ("05:09", "Kyiv hit"),
]

DATE_CHECK_TEXT = (
    "Not Thursday news, so left out: Tue 1 Dec — Buffett died (today: "
    "the tributes) · Caine death reported · El Salvador gang trial "
    "opens; 1-2 Dec — China space-weapon test; Sun 29 Nov — Spain "
    "election. Hour not proven: Mauritania capsize · Gaza storm start "
    "· Newcastle kick-off."
)

LEGEND = [
    ("OFFICIAL", "an authority's own word or count"),
    ("CONFIRMED", "two or more outlets"),
    ("REPORTED", "one outlet or monitor"),
    ("CLAIM", "one side's word, unverified"),
]

# ---- drawing helpers ---------------------------------------------------

def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns a list of lines fitting max_w."""
    words = text.split()
    lines, cur = [], ""
    for w_ in words:
        trial = (cur + " " + w_).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def chip(d, x, y, text, color, fnt=None):
    """Draw a status chip with its top-left at (x, y); return width."""
    fnt = fnt or F_CHIP
    tw = d.textlength(text, font=fnt)
    h = 15 if fnt is F_CHIP else 12
    d.rectangle([x, y, x + tw + 10, y + h], fill=color)
    d.text((x + 5, y + (2 if fnt is F_CHIP else 1)), text, font=fnt,
           fill=(255, 255, 255))
    return tw + 10


def badge(d, cx, cy, r, num):
    """White numbered circle, champion style."""
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 255),
              outline=INK, width=1)
    t = str(num)
    fnt = F_BADGE if r >= 10 else F_BADGE_S
    tw = d.textlength(t, font=fnt)
    d.text((cx - tw / 2, cy - (6 if r >= 10 else 5)), t, font=fnt, fill=INK)


# ---- scenes (all drawn in code, sized to their box) --------------------

def scene_kyiv(d, x, y, w, h):
    """Skyline under a night sky, one burst over the rooftops."""
    d.rectangle([x, y, x + w, y + h], fill=(38, 44, 66))
    for fx, fy in [(0.05, 0.12), (0.2, 0.2), (0.45, 0.08), (0.68, 0.16),
                   (0.85, 0.07), (0.33, 0.26)]:
        sx, sy = x + int(fx * w), y + int(fy * h)
        d.ellipse([sx, sy, sx + 3, sy + 3], fill=CREAM)
    bx, by = x + int(0.82 * w), y + int(0.24 * h)
    for dx, dy in [(0, -9), (0, 9), (-9, 0), (9, 0), (-7, -7), (7, -7),
                   (-7, 7), (7, 7)]:
        d.line([bx, by, bx + dx, by + dy], fill=SUN, width=2)
    d.ellipse([bx - 4, by - 4, bx + 4, by + 4], fill=SUN)
    base = y + h
    for fw, fh, fo in [(0.14, 0.36, 0.02), (0.1, 0.52, 0.18),
                       (0.16, 0.28, 0.3), (0.09, 0.44, 0.48),
                       (0.17, 0.33, 0.59), (0.11, 0.4, 0.79),
                       (0.12, 0.3, 0.92)]:
        bw, bh, off = int(fw * w), int(fh * h), int(fo * w)
        d.rectangle([x + off, base - bh, x + off + bw, base],
                    fill=(16, 18, 28))
        for wy in range(base - bh + 5, base - 5, 9):
            d.point((x + off + 7, wy), fill=SUN)
            d.point((x + off + 16, wy), fill=SUN)


def scene_boat(d, x, y, w, h):
    """A small boat on heavy waves under a grey sky."""
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    sea_y = y + int(h * 0.52)
    d.rectangle([x, sea_y, x + w, y + h], fill=SEA)
    cx, cy = x + w // 2, sea_y - 3
    s = min(w / 320.0, h / 44.0)
    hw = max(18, int(46 * s))
    d.polygon([(cx - hw, cy), (cx + hw, cy), (cx + int(hw * 0.65), cy + 9),
               (cx - int(hw * 0.65), cy + 9)], fill=(90, 58, 32))
    d.line([cx, cy, cx, cy - int(15 * s)], fill=INK, width=2)
    d.polygon([(cx, cy - int(15 * s)), (cx, cy - 2),
               (cx + int(16 * s), cy - 2)], fill=(250, 248, 240))
    for wx in range(x + 6, x + w - 24, 40):
        d.arc([wx, sea_y + 5, wx + 24, sea_y + 14], 180, 350,
              fill=(240, 246, 250), width=2)


def scene_chart(d, x, y, w, h):
    """A rising chart line and a big 96 -- a life in one graph."""
    d.rectangle([x, y, x + w, y + h], fill=(250, 247, 238))
    for fx in (0.15, 0.35, 0.55, 0.75):
        gx = x + int(fx * w)
        d.line([gx, y + 3, gx, y + h - 4], fill=(226, 220, 204), width=1)
    pts = [(x + 8, y + h - 6), (x + int(0.22 * w), y + h - 10),
           (x + int(0.4 * w), y + h - 13), (x + int(0.56 * w), y + 6),
           (x + int(0.68 * w), y + 8)]
    d.line(pts, fill=(24, 96, 64), width=3)
    fs = 24 if h >= 60 else 17
    d.text((x + w - (46 if h >= 60 else 34), y + h - fs - 7), "96",
           font=font("DejaVuSans-Bold.ttf", fs), fill=RED)


def scene_tents(d, x, y, w, h):
    """Rows of tents in the rain."""
    d.rectangle([x, y, x + w, y + h], fill=(120, 138, 152))
    for rx in range(x + 4, x + w - 4, 17):
        d.line([rx, y + 2, rx - 3, y + 11], fill=(225, 235, 242), width=1)
    gy = y + h - 8
    d.rectangle([x, gy, x + w, y + h], fill=(96, 104, 96))
    for i, (fx, fw) in enumerate([(0.04, 0.24), (0.32, 0.28), (0.64, 0.24),
                                  (0.14, 0.2), (0.5, 0.22), (0.78, 0.18)]):
        tx, tw = x + int(fx * w), int(fw * w)
        ty = gy - (14 if i < 3 else 10)
        col = (238, 234, 222) if i % 2 == 0 else (206, 200, 182)
        d.polygon([(tx, gy), (tx + tw // 2, ty), (tx + tw, gy)], fill=col)
        d.line([tx + tw // 2, ty, tx + tw // 2, gy], fill=MUTED, width=1)


def scene_tanker(d, x, y, w, h):
    """A tanker silhouette on a calm sea."""
    d.rectangle([x, y, x + w, y + h], fill=(198, 216, 226))
    sea_y = y + int(h * 0.62)
    d.rectangle([x, sea_y, x + w, y + h], fill=(70, 110, 140))
    hx, hy = x + int(0.1 * w), sea_y - 7
    hw = int(0.8 * w)
    d.polygon([(hx, hy), (hx + hw, hy), (hx + hw - 12, hy + 8),
               (hx + 10, hy + 8)], fill=(40, 40, 46))
    d.rectangle([hx + 14, hy - 6, hx + int(hw * 0.55), hy], fill=(150, 60, 40))
    d.rectangle([hx + hw - 26, hy - 12, hx + hw - 14, hy], fill=(40, 40, 46))
    d.line([hx + hw - 20, hy - 12, hx + hw - 20, hy - 16], fill=INK, width=2)


def scene_parlour(d, x, y, w, h):
    """A plain brick building with a dark door."""
    d.rectangle([x, y, x + w, y + h], fill=(226, 220, 206))
    bw, bh = int(0.56 * w), h - 7
    bx, by = x + (w - bw) // 2, y + 4
    d.rectangle([bx, by, bx + bw, by + bh], fill=(168, 128, 104))
    d.rectangle([bx - 4, by - 3, bx + bw + 4, by + 2], fill=(90, 70, 56))
    for r in range(2):
        for c in range(3):
            wx, wy = bx + 7 + c * (bw - 14) // 2, by + 6 + r * 10
            d.rectangle([wx, wy, wx + 9, wy + 6], fill=(240, 236, 210))
    d.rectangle([bx + bw // 2 - 5, by + bh - 12, bx + bw // 2 + 5, by + bh],
                fill=(40, 36, 32))


def scene_fuel(d, x, y, w, h):
    """A fuel pump and a jerrycan."""
    d.rectangle([x, y, x + w, y + h], fill=(232, 226, 208))
    px, py = x + int(0.36 * w), y + 4
    d.rectangle([px, py, px + 26, y + h - 4], fill=(178, 44, 36))
    d.rectangle([px + 4, py + 4, px + 22, py + 13], fill=(240, 244, 240))
    d.arc([px + 26, py + 10, px + 38, py + 26], 270, 90, fill=INK, width=2)
    jx, jy = x + int(0.6 * w), y + h - 18
    d.rectangle([jx, jy, jx + 17, jy + 14], fill=(214, 164, 32))
    d.rectangle([jx + 3, jy - 3, jx + 14, jy], fill=(160, 120, 20))
    d.line([jx + 4, jy + 3, jx + 13, jy + 11], fill=(160, 120, 20), width=2)
    d.line([jx + 13, jy + 3, jx + 4, jy + 11], fill=(160, 120, 20), width=2)


def scene_factory(d, x, y, w, h):
    """Factory blocks, chimneys, and a falling red line."""
    d.rectangle([x, y, x + w, y + h], fill=(214, 222, 228))
    base = y + h - 3
    d.rectangle([x + int(0.08 * w), base - 14, x + int(0.55 * w), base],
                fill=(96, 100, 108))
    for fx in (0.16, 0.3):
        cx = x + int(fx * w)
        d.rectangle([cx, base - 26, cx + 6, base - 14], fill=(80, 84, 92))
        d.ellipse([cx - 2, base - 31, cx + 9, base - 25], fill=(200, 204, 208))
    pts = [(x + int(0.6 * w), y + 7), (x + int(0.72 * w), y + 12),
           (x + int(0.83 * w), y + 19), (x + int(0.94 * w), y + 27)]
    d.line(pts, fill=RED, width=2)
    d.polygon([(pts[-1][0], pts[-1][1]), (pts[-1][0] - 6, pts[-1][1] - 1),
               (pts[-1][0] - 1, pts[-1][1] - 6)], fill=RED)


def _car(d, x, y, w, h, color):
    """A simple car side-on, centred in the box."""
    cx, cy = x + w // 2, y + h // 2 + 3
    hw = min(int(w * 0.36), 52)
    d.polygon([(cx - hw, cy + 5), (cx - hw + 6, cy - 3),
               (cx - int(hw * 0.45), cy - 4), (cx - int(hw * 0.3), cy - 11),
               (cx + int(hw * 0.32), cy - 11), (cx + int(hw * 0.52), cy - 4),
               (cx + hw, cy - 2), (cx + hw, cy + 5)], fill=color)
    d.rectangle([cx - int(hw * 0.26), cy - 10, cx - 2, cy - 4],
                fill=(210, 228, 238))
    d.rectangle([cx + 2, cy - 10, cx + int(hw * 0.28), cy - 4],
                fill=(210, 228, 238))
    for wx in (cx - int(hw * 0.55), cx + int(hw * 0.55)):
        d.ellipse([wx - 6, cy + 1, wx + 6, cy + 13], fill=(24, 24, 28))
        d.ellipse([wx - 2, cy + 5, wx + 2, cy + 9], fill=(170, 170, 170))


def scene_car_ev(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(206, 228, 214))
    _car(d, x, y, w, h, (30, 110, 80))
    bx, by = x + w - 30, y + 5
    d.polygon([(bx + 8, by), (bx, by + 12), (bx + 6, by + 12),
               (bx + 2, by + 22), (bx + 14, by + 9), (bx + 7, by + 9)],
              fill=(238, 180, 20))


def scene_car_warn(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 222, 200))
    _car(d, x, y, w, h, (60, 70, 90))
    tx, ty = x + w - 32, y + 4
    d.polygon([(tx + 9, ty), (tx, ty + 16), (tx + 18, ty + 16)],
              outline=RED, width=2)
    d.text((tx + 7, ty + 5), "!", font=F_CHIP, fill=RED)


def scene_capitol(d, x, y, w, h):
    """A domed capitol building."""
    d.rectangle([x, y, x + w, y + h], fill=(206, 218, 232))
    base = y + h - 3
    bw = int(w * 0.52)
    bx = x + (w - bw) // 2
    d.rectangle([bx, base - 12, bx + bw, base], fill=(238, 238, 240))
    for i in range(6):
        cx = bx + 6 + i * (bw - 10) // 5
        d.line([cx, base - 11, cx, base - 2], fill=(170, 174, 182), width=2)
    d.arc([bx + bw // 2 - 15, base - 30, bx + bw // 2 + 15, base - 6],
          180, 360, fill=(120, 140, 168), width=4)
    d.line([bx + bw // 2, base - 29, bx + bw // 2, base - 34],
           fill=(120, 140, 168), width=2)


def scene_pitch(d, x, y, w, h, night=False):
    """A football pitch from above."""
    d.rectangle([x, y, x + w, y + h],
                fill=(16, 60, 52) if night else (34, 120, 62))
    m = 5
    d.rectangle([x + m, y + m, x + w - m, y + h - m],
                outline=(245, 245, 245), width=1)
    d.line([x + w // 2, y + m, x + w // 2, y + h - m],
           fill=(245, 245, 245), width=1)
    d.ellipse([x + w // 2 - 8, y + h // 2 - 8, x + w // 2 + 8,
               y + h // 2 + 8], outline=(245, 245, 245), width=1)
    bx, by = x + int(w * 0.68), y + int(h * 0.3)
    d.ellipse([bx, by, bx + 7, by + 7], fill=(250, 250, 250))
    if night:
        for fx in (0.06, 0.94):
            sx = x + int(fx * w)
            d.polygon([(sx, y + 2), (sx + 4, y + 2), (sx + 2, y + 8)],
                      fill=SUN)


def scene_drought(d, x, y, w, h):
    """A hard sun over cracked dry earth."""
    d.rectangle([x, y, x + w, y + h], fill=(240, 214, 150))
    sx, sy = x + int(0.78 * w), y + 8
    d.ellipse([sx - 8, sy - 8, sx + 8, sy + 8], fill=(232, 150, 30))
    for dx, dy in [(-13, 0), (13, 0), (0, -13), (0, 13), (-9, -9), (9, -9),
                   (-9, 9), (9, 9)]:
        d.line([sx, sy, sx + dx, sy + dy], fill=(232, 150, 30), width=2)
    gy = y + h - 10
    d.rectangle([x, gy, x + w, y + h], fill=(178, 128, 72))
    for fx in (0.1, 0.3, 0.52, 0.74, 0.9):
        cx = x + int(fx * w)
        d.line([cx, gy + 1, cx + 5, gy + 5], fill=(120, 82, 40), width=1)
        d.line([cx + 5, gy + 5, cx + 2, gy + 9], fill=(120, 82, 40), width=1)
        d.line([cx + 5, gy + 5, cx + 11, gy + 6], fill=(120, 82, 40),
               width=1)


def scene_truck(d, x, y, w, h):
    """An aid truck side-on."""
    d.rectangle([x, y, x + w, y + h], fill=(214, 224, 214))
    base = y + h - 8
    bx = x + int(0.14 * w)
    bw = int(0.5 * w)
    d.rectangle([bx, base - 20, bx + bw, base - 4], fill=(240, 240, 238),
                outline=MUTED)
    d.rectangle([bx + 6, base - 16, bx + 20, base - 8], fill=RED)
    d.rectangle([bx + 13, base - 13, bx + 17, base - 11], fill=(255, 255, 255))
    d.rectangle([bx + 10, base - 16, bx + 14, base - 8], fill=(255, 255, 255))
    cx = bx + bw
    d.polygon([(cx, base - 14), (cx + 16, base - 14), (cx + 24, base - 7),
               (cx + 24, base - 4), (cx, base - 4)], fill=(70, 90, 120))
    d.rectangle([cx + 13, base - 13, cx + 21, base - 8],
                fill=(200, 220, 235))
    for wx in (bx + 14, bx + bw - 8, cx + 16):
        d.ellipse([wx - 5, base - 6, wx + 5, base + 4], fill=(24, 24, 28))
        d.ellipse([wx - 2, base - 3, wx + 2, base + 1], fill=(170, 170, 170))


def scene_podium(d, x, y, w, h):
    """A spokesman at a podium, flags behind."""
    d.rectangle([x, y, x + w, y + h], fill=(196, 206, 224))
    for i, col in enumerate([(40, 60, 140), (240, 240, 240), (170, 40, 40)]):
        fx = x + int((0.2 + 0.24 * i) * w)
        d.rectangle([fx, y + 3, fx + 16, y + h - 12], fill=col)
    cx = x + w // 2
    base = y + h - 3
    d.polygon([(cx - 13, base), (cx - 9, base - 13), (cx + 9, base - 13),
               (cx + 13, base)], fill=(50, 54, 66))
    d.ellipse([cx - 4, base - 22, cx + 4, base - 14], fill=(216, 178, 148))
    d.line([cx + 3, base - 16, cx + 11, base - 21], fill=INK, width=2)
    d.ellipse([cx + 10, base - 24, cx + 14, base - 20], fill=INK)


SCENES = {
    "kyiv": scene_kyiv, "boat": scene_boat, "chart": scene_chart,
    "tents": scene_tents, "tanker": scene_tanker, "parlour": scene_parlour,
    "fuel": scene_fuel, "factory": scene_factory, "car_ev": scene_car_ev,
    "car_warn": scene_car_warn, "capitol": scene_capitol,
    "pitch": scene_pitch, "pitch_night": lambda d, x, y, w, h:
        scene_pitch(d, x, y, w, h, night=True),
    "drought": scene_drought, "truck": scene_truck, "podium": scene_podium,
}

# ---- locator map -------------------------------------------------------
# Simplified world landmasses as (lon, lat) polygons -- a schematic
# locator map, not a survey. Projection: equirectangular, lon -180..180,
# lat +82..-58 (Antarctica cropped).

LAND = [
    # North America
    [(-165, 68), (-150, 70), (-140, 70), (-135, 69), (-125, 71),
     (-115, 72), (-105, 73), (-95, 79), (-90, 79), (-85, 75), (-82, 72),
     (-85, 69), (-90, 68), (-92, 66), (-88, 63), (-85, 60), (-80, 58),
     (-78, 54), (-70, 55), (-65, 52), (-60, 50), (-65, 47), (-68, 44),
     (-70, 42), (-73, 40), (-74, 38), (-76, 36), (-79, 33), (-81, 30),
     (-80, 27), (-82, 28), (-84, 30), (-87, 30), (-90, 29), (-94, 29),
     (-97, 27), (-97, 24), (-96, 20), (-94, 18), (-92, 16), (-90, 14),
     (-87, 13), (-85, 11), (-83, 9), (-80, 8), (-83, 10), (-87, 14),
     (-92, 15), (-97, 17), (-102, 18), (-105, 21), (-108, 24),
     (-112, 28), (-117, 33), (-122, 37), (-124, 42), (-124, 47),
     (-130, 54), (-140, 60), (-152, 60), (-160, 58), (-165, 62)],
    # Greenland
    [(-45, 60), (-38, 62), (-30, 68), (-22, 70), (-20, 74), (-25, 78),
     (-35, 80), (-50, 79), (-58, 75), (-55, 68), (-50, 62)],
    # South America
    [(-80, 9), (-75, 11), (-70, 12), (-64, 11), (-60, 9), (-55, 6),
     (-52, 5), (-50, 1), (-44, -3), (-38, -6), (-40, -10), (-42, -15),
     (-45, -20), (-48, -25), (-52, -30), (-56, -35), (-60, -39),
     (-64, -42), (-66, -46), (-68, -50), (-70, -53), (-72, -50),
     (-73, -44), (-73, -38), (-72, -32), (-70, -25), (-70, -19),
     (-75, -15), (-79, -10), (-81, -6), (-80, -2), (-78, 2), (-79, 6)],
    # Africa
    [(-17, 15), (-16, 19), (-15, 24), (-13, 28), (-10, 31), (-6, 34),
     (-2, 35), (3, 37), (10, 37), (11, 34), (15, 32), (20, 32),
     (25, 32), (30, 31), (32, 31), (34, 28), (35, 24), (37, 22),
     (39, 21), (41, 17), (43, 12), (48, 11), (51, 12), (49, 10),
     (46, 6), (42, 1), (40, -4), (39, -10), (37, -16), (36, -21),
     (34, -26), (32, -29), (28, -33), (24, -34), (20, -35), (18, -33),
     (17, -28), (15, -22), (13, -16), (12, -11), (13, -6), (10, -1),
     (9, 4), (6, 4), (0, 5), (-5, 5), (-10, 7), (-14, 9), (-17, 12)],
    # Eurasia (Europe + Asia as one landmass)
    [(-10, 36), (-9, 43), (-2, 44), (-4, 48), (0, 50), (4, 52),
     (7, 54), (8, 57), (6, 59), (5, 61), (10, 64), (16, 68), (24, 71),
     (35, 70), (45, 68), (55, 68), (65, 69), (75, 71), (90, 74),
     (105, 77), (120, 73), (135, 71), (150, 70), (160, 69), (170, 67),
     (178, 66), (178, 64), (170, 60), (162, 60), (158, 55), (155, 50),
     (150, 45), (142, 42), (140, 38), (135, 35), (130, 32), (126, 30),
     (122, 28), (120, 24), (118, 20), (115, 16), (110, 12), (108, 8),
     (106, 5), (103, 2), (101, 6), (99, 10), (97, 15), (94, 17),
     (92, 16), (90, 21), (88, 22), (86, 20), (83, 18), (80, 14),
     (78, 8), (76, 10), (74, 14), (72, 18), (70, 21), (68, 23),
     (66, 25), (61, 25), (57, 26), (54, 26), (52, 28), (50, 29),
     (48, 30), (50, 27), (54, 25), (57, 24), (59, 22), (58, 20),
     (55, 17), (52, 15), (48, 14), (45, 12), (43, 12), (42, 15),
     (40, 20), (38, 22), (36, 24), (35, 28), (34, 29), (36, 32),
     (36, 36), (33, 36), (30, 36), (27, 37), (23, 38), (20, 40),
     (18, 42), (16, 44), (13, 45), (10, 44), (7, 44), (3, 43),
     (0, 40), (-2, 37)],
    # Britain
    [(-5, 50), (-3, 53), (-4, 55), (-6, 57), (-4, 58), (-2, 56),
     (-1, 54), (-1, 51)],
    # Japan
    [(130, 31), (133, 34), (137, 35), (140, 36), (141, 40), (142, 44),
     (144, 44), (141, 45), (139, 39), (136, 34), (132, 33)],
    # Indonesia (schematic island chain)
    [(96, 5), (103, 1), (108, -1), (103, -4), (97, 2)],
    [(109, 0), (114, -2), (119, -1), (125, -2), (131, -3), (137, -3),
     (142, -4), (140, -7), (133, -5), (126, -4), (118, -3), (110, -2)],
    # Australia
    [(113, -22), (114, -28), (115, -33), (118, -35), (122, -34),
     (126, -32), (130, -32), (133, -32), (135, -35), (137, -35),
     (139, -37), (142, -38), (145, -38), (147, -38), (150, -37),
     (153, -30), (153, -26), (151, -22), (148, -19), (146, -16),
     (143, -13), (142, -11), (140, -14), (139, -17), (136, -15),
     (135, -12), (133, -11), (130, -12), (127, -14), (124, -16),
     (122, -18), (119, -20), (116, -21)],
]

# Map pins: (story num, lon, lat, badge dx, badge dy). Pins carry the
# same numbers as the cards; badges are nudged only where true
# positions would collide (a dot marks the true spot).
PINS = [
    (1, 30.5, 50.4, 0, -4),
    (2, -17.0, 16.0, -6, 0),
    (3, -96.0, 41.3, 0, 0),
    (4, 34.3, 31.4, 8, 7),
    (5, 58.0, 13.0, 0, 0),
    (6, 18.4, -33.9, 0, 0),
    (7, 33.8, -14.0, 4, 0),
    (8, 139.7, 35.7, 0, 0),
    (9, -0.1, 51.5, -8, 7),
    (10, -77.0, 38.9, 0, 0),
    (11, -83.1, 42.3, 0, -4),
    (12, -1.6, 55.0, -7, -11),
    (13, 2.2, 41.4, 9, 9),
    (14, 46.5, 4.5, 5, 0),
    (15, 36.3, 33.5, 10, -8),
    (16, 4.35, 50.85, 11, -7),
]

OCEAN = (219, 229, 236)
LANDC = (172, 192, 164)


def draw_map(d, x, y, w, h):
    """Schematic world map; pins are the card numbers."""
    d.text((x + 2, y), "WHERE IT HAPPENED", font=F_MAP_T, fill=INK)
    r = "pins = story numbers"
    d.text((x + w - d.textlength(r, font=F_MAP_R), y + 1), r,
           font=F_MAP_R, fill=MUTED)
    my, mh = y + 16, h - 16
    d.rectangle([x, my, x + w, my + mh], fill=OCEAN, outline=RULE, width=1)

    def proj(lon, lat):
        return (x + (lon + 180) / 360.0 * w,
                my + (82 - lat) / 140.0 * mh)

    for poly in LAND:
        d.polygon([proj(lon, lat) for lon, lat in poly], fill=LANDC)
    for num, lon, lat, dx, dy in PINS:
        px, py = proj(lon, lat)
        if dx or dy:
            d.ellipse([px - 2, py - 2, px + 2, py + 2], fill=RED)
        badge(d, px + dx, py + dy, 8, num)


# ---- page ----------------------------------------------------------------

def draw_subhead(img, d, text, y):
    """The red serif standfirst, sheared to an italic slant, centred."""
    tw = d.textlength(text, font=F_SUB)
    layer = Image.new("RGBA", (int(tw) + 8, 22), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    ld.text((4, 2), text, font=F_SUB, fill=RED + (255,))
    layer = layer.transform((layer.width + 6, 22), Image.AFFINE,
                            (1, 0.27, -3, 0, 1, 0))
    img.paste(layer, (int((W - layer.width) / 2), y), layer)


def draw_lead(d, x, y, w, h):
    num, status, _stat, region, head, _det, src, scene = LEAD
    d.rectangle([x, y, x + w, y + h], fill=CARD, outline=RULE, width=1)
    SCENES[scene](d, x + 1, y + 1, w - 2, 48)
    badge(d, x + 16, y + 16, 11, num)
    cw = d.textlength(status, font=F_CHIP) + 10
    chip(d, x + w - cw - 6, y + 6, status, STATUS_COLORS[status])
    d.text((x + 10, y + 56), region, font=F_KICK, fill=RED)
    yy = y + 68
    for ln in wrap(d, head, F_LEAD_HEAD, w - 20):
        d.text((x + 10, yy), ln, font=F_LEAD_HEAD, fill=INK)
        yy += 23
    # data bar: the dead, by place (Al Jazeera count)
    by = yy + 3
    d.text((x + 10, by), "AT LEAST 24 DEAD ACROSS UKRAINE",
           font=F_BAR, fill=INK)
    r = "Al Jazeera count"
    d.text((x + w - 10 - d.textlength(r, font=F_SRC), by + 1), r,
           font=F_SRC, fill=MUTED)
    by += 15
    bw = w - 20
    kw = int(bw * 10 / 24)
    d.rectangle([x + 10, by, x + 10 + kw, by + 18], fill=RED)
    d.text((x + 16, by + 4), "KYIV 10", font=F_BAR, fill=(255, 255, 255))
    d.rectangle([x + 10 + kw, by, x + 10 + bw, by + 18], fill=DARK)
    d.text((x + 16 + kw, by + 4), "REST OF UKRAINE 14+", font=F_BAR,
           fill=CREAM)
    # why it matters + sources
    wy = by + 24
    why = ("A NATO member's embassy was damaged in the capital, and "
           "Washington warns the war could spread.")
    lines = wrap(d, why, F_WHY, w - 20 - d.textlength("WHY IT MATTERS  ",
                                                      font=F_WHY_B))
    d.text((x + 10, wy), "WHY IT MATTERS", font=F_WHY_B, fill=RED)
    lx = x + 10 + d.textlength("WHY IT MATTERS  ", font=F_WHY_B)
    d.text((lx, wy), lines[0], font=F_WHY, fill=INK)
    for ln in lines[1:]:
        wy += 13
        d.text((x + 10, wy), ln, font=F_WHY, fill=INK)
    d.text((x + 10, wy + 14), src, font=F_SRC, fill=MUTED)
    assert wy + 23 <= y + h, "lead card overflow"


def draw_card(d, x, y, w, h, card):
    num, status, stat, region, head, det, src, scene = card
    d.rectangle([x, y, x + w, y + h], fill=CARD, outline=RULE, width=1)
    SCENES[scene](d, x + 1, y + 1, w - 2, 34)
    badge(d, x + 12, y + 12, 9, num)
    cw = d.textlength(status, font=F_CHIP_S) + 8
    chip(d, x + w - cw - 4, y + 4, status, STATUS_COLORS[status],
         fnt=F_CHIP_S)
    if stat:
        sw = d.textlength(stat, font=F_CHIP_S) + 8
        d.rectangle([x + w - sw - 4, y + 21, x + w - 4, y + 33],
                    fill=NAVY)
        d.text((x + w - sw, y + 23), stat, font=F_CHIP_S,
               fill=(255, 255, 255))
    d.text((x + 7, y + 39), region, font=F_KICK, fill=RED)
    yy = y + 52
    for ln in wrap(d, head, F_HEAD, w - 14)[:2]:
        d.text((x + 7, yy), ln, font=F_HEAD, fill=INK)
        yy += 13
    d.text((x + 7, y + h - 24), det, font=F_DET, fill=INK)
    d.text((x + 7, y + h - 13), src, font=F_SRC, fill=MUTED)


# ---- ALSO ON list --------------------------------------------------------

ALSO_LH = 11
ALSO_GAP = 3


def also_layout(d, w, label, outlet, status):
    """Plan one ALSO item: (label lines, tail on last line?, height)."""
    num_w = d.textlength("47  ", font=F_ALSO_B)
    lines = wrap(d, label, F_ALSO, w - num_w)
    tail_w = d.textlength(f" ({outlet})", font=F_ALSO)
    if status in ("CLAIM", "REPORTED"):
        tail_w += 6 + d.textlength(status, font=F_CHIP_S) + 8
    last_w = num_w + d.textlength(lines[-1], font=F_ALSO)
    tail_own = last_w + tail_w > w
    height = (len(lines) + (1 if tail_own else 0)) * ALSO_LH + ALSO_GAP
    return lines, tail_own, height


def draw_also_item(d, x, y, w, num, label, outlet, status):
    lines, tail_own, height = also_layout(d, w, label, outlet, status)
    num_w = d.textlength("47  ", font=F_ALSO_B)
    d.text((x, y), str(num), font=F_ALSO_B, fill=INK)
    for i, ln in enumerate(lines):
        d.text((x + num_w, y + i * ALSO_LH), ln, font=F_ALSO, fill=INK)
    tail = f"({outlet})"
    if tail_own:
        tx, ty = x + num_w, y + len(lines) * ALSO_LH
    else:
        tx = x + num_w + d.textlength(lines[-1], font=F_ALSO)
        ty = y + (len(lines) - 1) * ALSO_LH
    d.text((tx, ty), " " + tail, font=F_ALSO, fill=MUTED)
    if status in ("CLAIM", "REPORTED"):
        chip(d, tx + d.textlength(" " + tail, font=F_ALSO) + 4, ty,
             status, STATUS_COLORS[status], fnt=F_CHIP_S)
    return y + height


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 14
    IW = W - 2 * M

    # ---- top band ----
    d.rectangle([0, 0, W, 22], fill=NAVY)
    d.text((M, 5), "THE WORLD ON ONE PAGE", font=F_TOP, fill=CREAM)
    right = ("55 DATED STORIES · 27 REGIONS · 6 FIELDS · EVERY ONE "
             "FROM THURSDAY 3 DEC 2026, UTC")
    assert d.textlength(right, font=F_TOPR) <= IW - 200, "top band overflow"
    d.text((W - M - d.textlength(right, font=F_TOPR), 5), right,
           font=F_TOPR, fill=CREAM)

    # ---- masthead ----
    date = "Thursday 3 December 2026"
    d.text(((W - d.textlength(date, font=F_DATE)) / 2, 27), date,
           font=F_DATE, fill=INK)
    draw_subhead(img, d,
                 "Russian strikes kill at least 24 across Ukraine, "
                 "220+ migrants dead off Mauritania, Buffett tributes "
                 "led by Obama and Clinton", 82)
    d.line([M, 106, W - M, 106], fill=RED, width=3)

    # ---- UTC strip ----
    d.rectangle([M, 110, W - M, 132], fill=DARK)
    parts = [f"{t} {s}" for t, s in UTC_STRIP]
    strip = "THURSDAY IN UTC   " + "  ·  ".join(parts)
    assert d.textlength(strip, font=F_TICK) <= IW - 20, "UTC strip overflow"
    tx = M + 10
    d.text((tx, 115), "THURSDAY IN UTC", font=F_TICK, fill=SUN)
    tx += d.textlength("THURSDAY IN UTC   ", font=F_TICK)
    for i, seg in enumerate(parts):
        d.text((tx, 115), seg, font=F_TICK, fill=CREAM)
        tx += d.textlength(seg, font=F_TICK)
        if i < len(parts) - 1:
            d.text((tx + 3, 115), "·", font=F_TICK, fill=MUTED)
            tx += d.textlength("  ·  ", font=F_TICK)

    # ---- lead + map ----
    ly, lh = 138, 196
    draw_lead(d, M, ly, 556, lh)
    draw_map(d, M + 570, ly, IW - 570, lh)

    # ---- card grid: 3 rows x 5 ----
    gy = ly + lh + 6
    cw = (IW - 28) // 5
    ch = 112
    for i, card in enumerate(CARDS):
        cx = M + (i % 5) * (cw + 7)
        cy = gy + (i // 5) * (ch + 6)
        draw_card(d, cx, cy, cw, ch, card)
    ay = gy + 3 * ch + 2 * 6 + 6

    # ---- ALSO ON ----
    d.text((M, ay), "ALSO ON THURSDAY 3 DECEMBER", font=F_ALSO_H, fill=INK)
    r = "39 more dated stories, each with its outlet"
    d.text((W - M - d.textlength(r, font=F_ALSO), ay + 2), r,
           font=F_ALSO, fill=MUTED)
    d.line([M, ay + 18, W - M, ay + 18], fill=INK, width=1)
    iy = ay + 24
    col_w = (IW - 24) // 3
    heights = [also_layout(d, col_w, lab, out, st)[2]
               for _n, lab, out, st in ALSO]
    # choose two split points minimising the tallest column
    best = None
    for i in range(1, len(ALSO) - 1):
        for j in range(i + 1, len(ALSO)):
            cols = (sum(heights[:i]), sum(heights[i:j]), sum(heights[j:]))
            key = max(cols)
            if best is None or key < best[0]:
                best = (key, i, j)
    tallest, s1, s2 = best
    assert iy + tallest <= 946, f"ALSO overflow: {iy + tallest}"
    spans = [(0, s1), (s1, s2), (s2, len(ALSO))]
    for c, (a, b) in enumerate(spans):
        cy = iy
        for num, label, outlet, status in ALSO[a:b]:
            cy = draw_also_item(d, M + c * (col_w + 12), cy, col_w,
                                num, label, outlet, status)
    also_end = iy + tallest

    # ---- DATE CHECK ----
    dy = also_end + 8
    dc_lines = wrap(d, DATE_CHECK_TEXT, F_DC, IW - 108)
    dc_h = 10 + len(dc_lines) * 12
    d.rectangle([M, dy, W - M, dy + dc_h], outline=RED, width=1)
    d.rectangle([M, dy, M + 92, dy + dc_h], fill=RED)
    d.text((M + 8, dy + dc_h // 2 - 6), "DATE CHECK", font=F_DC_B,
           fill=(255, 255, 255))
    for i, ln in enumerate(dc_lines):
        d.text((M + 100, dy + 5 + i * 12), ln, font=F_DC, fill=INK)

    # ---- footer legend ----
    fy = dy + dc_h + 8
    assert fy + 16 <= H - 4, "footer overflow"
    lx = M
    for name, defi in LEGEND:
        wch = chip(d, lx, fy, name, STATUS_COLORS[name])
        d.text((lx + wch + 5, fy + 3), defi, font=F_LEG, fill=INK)
        lx += wch + 5 + d.textlength(defi + "   ", font=F_LEG)
    r = "times UTC · drawings made in code"
    d.text((W - M - d.textlength(r, font=F_LEG), fy + 3), r,
           font=F_LEG, fill=MUTED)

    img.save(OUT)
    print(f"wrote {OUT} ({os.path.getsize(OUT)} bytes)")


if __name__ == "__main__":
    main()
