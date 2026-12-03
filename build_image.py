#!/usr/bin/env python3
"""Render the one-page world-news front page for Thursday 3 December 2026.

Fresh design for this edition ("FRONT-PAGE LEDGER"): a cream newsprint
page with a serif masthead spelling the date out in full, a dark ticker,
three lead stories with small drawn scenes, a by-the-numbers strip, then
an asymmetric body -- a wide WORLD panel with two internal columns, a row
of POLITICS / ECONOMY / TECH panels, and a row of CULTURE / SPORT beside a
DATE CHECK panel that names the day's date traps. 41 stories in all: the
3 leads plus 38 stories in 6 sections, from 22 regions.

Every story happened on 3 December 2026 or was first reported that day
(any time zone); see NOTES.md for the source and date of each one. The
Buffett lead is the day's tribute wave -- the death itself was Tuesday
1 December, and the DATE CHECK panel says so.

Output: a 1024x1024 PNG, well under the 1 MiB limit.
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
CARD = (255, 255, 255)       # lead cards
INK = (22, 22, 22)           # body text
MUTED = (96, 92, 84)         # secondary text
RULE = (196, 188, 172)       # hairlines
RED = (165, 32, 32)          # masthead rule / accents
DARK = (26, 26, 30)          # ticker bar
CREAM = (247, 243, 236)      # text on dark
SEA = (168, 198, 214)        # lead scene: water
SKY = (216, 228, 236)        # lead scene: sky
SUN = (233, 186, 76)         # lead scene: burst

# ---- fonts -----------------------------------------------------------

def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)

F_SERIF_DATE = font("DejaVuSerif-Bold.ttf", 57)
F_SERIF_SUB = font("DejaVuSans.ttf", 15)
F_KICKER = font("DejaVuSans-Bold.ttf", 13)
F_TICKER = font("DejaVuSans-Bold.ttf", 14)
F_LEAD_HEAD = font("DejaVuSans-Bold.ttf", 19)
F_LEAD_DEK = font("DejaVuSans.ttf", 12)
F_NUM = font("DejaVuSans-Bold.ttf", 27)
F_NUM_CAP = font("DejaVuSans.ttf", 10)
F_SEC = font("DejaVuSans-Bold.ttf", 15)
F_TAG = font("DejaVuSans-Bold.ttf", 11)
F_LABEL = font("DejaVuSans.ttf", 11)
F_FOOT = font("DejaVuSans.ttf", 11)
F_FOOT_B = font("DejaVuSans-Bold.ttf", 11)

LH = 13  # body text line height

# ---- the day's news --------------------------------------------------
# Each story: (region tag, short label). The three leads lead the page;
# the 38 section stories follow. Sources and dates: NOTES.md.

LEADS = [
    ("UKRAINE", "kyiv",
     "RUSSIAN STRIKES KILL AT LEAST 24 IN UKRAINE",
     "German embassy damaged in Kyiv as missiles and drones hit "
     "cities across the country overnight"),
    ("MAURITANIA", "boat",
     "BOAT DISASTER: 220+ DEAD OFF MAURITANIA",
     "Hundreds more feared missing after a boat capsizes; officials "
     "give conflicting tolls"),
    ("WARREN BUFFETT", "chart",
     "THE WORLD MOURNS WARREN BUFFETT, 96",
     "Obama and Clinton lead the tributes; his $160bn fortune is "
     "pledged to charity"),
]

NUMBERS = [
    ("24", "killed in Ukraine strikes"),
    ("220+", "migrants dead off Mauritania"),
    ("20,000", "Gaza tents flooded"),
    ("704,000", "Fords recalled in the US"),
    ("122", "bodies found in Cape Town"),
    ("12 hrs", "Huang before Congress"),
]

WORLD = ("WORLD", (155, 34, 38), [
    ("GAZA", "Winter storm floods 20,000 tents; meningitis fears rise"),
    ("HORN OF AFRICA", "UN: famine warnings 'flashing red' in Somalia, South Sudan, Sudan"),
    ("ARABIAN SEA", "EU force boards a Russian 'shadow fleet' tanker"),
    ("LEBANON", "Ex-Assad adviser handed to France over 2013 sarin attacks"),
    ("SYRIA", "Trump clears Syria to receive US military assistance"),
    ("SOUTH AFRICA", "122 bodies found at Cape Town funeral parlour; fraud probe"),
    ("DR CONGO", "Thousands flee to Burundi as Kabila-led rebels advance"),
])

SECTIONS_B = [  # row of three panels
    ("POLITICS", (29, 53, 87), [
        ("UKRAINE TALKS", "Rubio warns the war risks spreading across the globe"),
        ("CHINA-N. KOREA", "Xi vows 'firm support' on Kim's first state visit"),
        ("ISRAEL", "Eisenkot says he is close to forming a government"),
        ("US SUPREME COURT", "Justices split over state bans on assault rifles"),
        ("US SENATE", "Epstein files bill passes, goes to Trump's desk"),
        ("MEXICO", "Lawmakers camp inside electoral authority; protests called"),
        ("WEST BANK", "Pope Leo, King Charles condemn settler church attacks"),
    ]),
    ("ECONOMY", (24, 96, 64), [
        ("MARKETS", "Dollar at a 19-month high; yen watch past 160"),
        ("JAPAN", "Services growth slows to a six-month low; PMI 50.9"),
        ("BRITAIN", "Electric cars take a record 34.3% of new-car sales"),
        ("TRADE", "Mexico seeks cuts to US auto and metals tariffs"),
        ("US AUTOS", "Ford recalls 704,000 vehicles over CO leak risk"),
        ("PARAGUAY", "Ex-first lady charged with laundering $350,000"),
    ]),
    ("TECH", (96, 48, 120), [
        ("NVIDIA", "Huang's 12-hour Congress grilling ends; probe widens"),
        ("CHIP WAR", "Tencent, Alibaba, ByteDance shift to local chips"),
        ("AI IN SCHOOLS", "US parents sue Google to remove Gemini from schools"),
        ("AI TEST", "OpenAI models beat UK watchdog's toughest cyber test"),
        ("ENCRYPTION", "Anthropic finds potential flaws in encryption tech"),
        ("CANADA", "Ottawa warns public sites may fall to AI cyber threats"),
    ]),
]

SECTIONS_C = [  # row of two panels + DATE CHECK
    ("CULTURE", (150, 96, 20), [
        ("UNESCO", "Chinese cuisine wins UNESCO cultural heritage status"),
        ("UNESCO", "Palestinian bread named intangible world heritage"),
        ("CHILE", "Judge frees French athletes held over geoglyph photo"),
        ("US AIRPORT", "Trump condemns plan to strip John Wayne's name"),
        ("LOS ANGELES", "World's largest wildlife crossing opens over freeway"),
        ("STREAMING", "Spotify Wrapped: Bad Bunny most-streamed, fifth year"),
    ]),
    ("SPORT", (30, 110, 140), [
        ("PREMIER LEAGUE", "Newcastle beat Manchester United 2-1"),
        ("PREMIER LEAGUE", "Arsenal's scoring woes continue despite striker change"),
        ("BASEBALL", "MLB owners lock out players in salary-cap fight"),
        ("GOLF", "Tiger Woods ready for comeback after injury and arrest"),
        ("CAF AWARDS", "Hakimi, Chawinga named African Players of the Year"),
        ("NHL CASE", "Driver pleads guilty in crash that killed Gaudreau brothers"),
    ]),
]

DATE_CHECK = [
    "Buffett died on Tuesday 1 Dec -- today brings the tributes",
    "Actor Michael Caine's death was reported on 1-2 Dec",
    "China's space-weapon test was reported on 1-2 Dec",
    "El Salvador's mass gang trial opened on 1 Dec",
    "Spain's general election was held on 29 Nov",
]

TIMELINE = [
    ("00:03", "UK EV record"),
    ("00:35", "Japan slows"),
    ("00:57", "Chile frees athletes"),
    ("04:42", "Mauritania toll in doubt"),
    ("05:09", "Kyiv embassy hit"),
]

TICKER = ("KYIV EMBASSY HIT  +++  220+ DEAD OFF MAURITANIA  +++  "
          "TRIBUTES FOR BUFFETT  +++  GAZA TENTS FLOODED")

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


def story_lines(draw, tag, label, w, color):
    """Lay out one story as flowing lines: the bold coloured tag starts
    the first line, the label follows and wraps. Returns a list of
    (segments, ) where each segment is (text, font, fill)."""
    tag_w = draw.textlength(tag + "  ", font=F_TAG)
    words = label.split()
    lines = []
    cur, cur_w = [], tag_w
    for w_ in words:
        ww = draw.textlength(w_ + " ", font=F_LABEL)
        if cur and cur_w + ww > w:
            lines.append(cur)
            cur, cur_w = [], 0
        cur.append(w_)
        cur_w += ww
    if cur:
        lines.append(cur)
    out = []
    for i, ln in enumerate(lines):
        segs = []
        if i == 0:
            segs.append((tag + "  ", F_TAG, color))
        segs.append((" ".join(ln), F_LABEL, INK))
        out.append(segs)
    return out


def draw_story(d, x, y, w, tag, label, color):
    """Draw one story; returns the y just below it."""
    for segs in story_lines(d, tag, label, w, color):
        cx = x
        for text, fnt, fill in segs:
            d.text((cx, y), text, font=fnt, fill=fill)
            cx += d.textlength(text, font=fnt)
        y += LH
    return y + 4


def panel_height(d, w, stories, cols=1):
    """Content height of a panel: header plus its story blocks."""
    if cols == 1:
        total = sum(len(story_lines(d, t, l, w - 20, None)) * LH + 4
                    for t, l in stories)
    else:
        col_w = (w - 30) // 2
        half = (len(stories) + 1) // 2
        total = max(
            sum(len(story_lines(d, t, l, col_w, None)) * LH + 4
                for t, l in group)
            for group in (stories[:half], stories[half:]))
    return 30 + total + 4


def draw_panel(d, x, y, w, h, title, color, stories, cols=1):
    d.rectangle([x, y, x + w, y + h], outline=RULE, width=1)
    d.rectangle([x, y, x + w, y + 4], fill=color)
    d.text((x + 10, y + 9), title, font=F_SEC, fill=color)
    inner_y = y + 30
    if cols == 1:
        for tag, label in stories:
            inner_y = draw_story(d, x + 10, inner_y, w - 20, tag, label, color)
    else:
        col_w = (w - 30) // 2
        half = (len(stories) + 1) // 2
        for cx, group in ((x + 10, stories[:half]),
                          (x + 20 + col_w, stories[half:])):
            cy = inner_y
            for tag, label in group:
                cy = draw_story(d, cx, cy, col_w, tag, label, color)


def scene_kyiv(d, x, y, w, h):
    """Skyline under a night sky, one burst over the rooftops."""
    d.rectangle([x, y, x + w, y + h], fill=(38, 44, 66))
    for sx, sy in [(18, 10), (70, 18), (150, 8), (230, 14), (285, 6)]:
        d.ellipse([x + sx, y + sy, x + sx + 3, y + sy + 3], fill=CREAM)
    bx, by = x + w - 56, y + 14
    for dx, dy in [(0, -8), (0, 8), (-8, 0), (8, 0), (-6, -6), (6, -6),
                   (-6, 6), (6, 6)]:
        d.line([bx, by, bx + dx, by + dy], fill=SUN, width=2)
    d.ellipse([bx - 4, by - 4, bx + 4, by + 4], fill=SUN)
    base = y + h
    for bw, bh, off in [(46, 26, 6), (34, 38, 58), (52, 20, 98),
                        (30, 32, 156), (58, 24, 192), (36, 28, 256)]:
        d.rectangle([x + off, base - bh, x + off + bw, base], fill=(16, 18, 28))
        for wy in range(base - bh + 5, base - 5, 9):
            d.point((x + off + 8, wy), fill=SUN)
            d.point((x + off + 20, wy), fill=SUN)


def scene_boat(d, x, y, w, h):
    """A small boat on heavy waves under a grey sky."""
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    sea_y = y + int(h * 0.52)
    d.rectangle([x, sea_y, x + w, y + h], fill=SEA)
    cx, cy = x + w // 2, sea_y - 4
    d.polygon([(cx - 46, cy), (cx + 46, cy), (cx + 30, cy + 13),
               (cx - 30, cy + 13)], fill=(90, 58, 32))
    d.line([cx, cy, cx, cy - 21], fill=INK, width=3)
    d.polygon([(cx, cy - 21), (cx, cy - 2), (cx + 22, cy - 2)],
              fill=(250, 248, 240))
    for wx in range(x + 8, x + w - 20, 44):
        for wy in (sea_y + 9, sea_y + 22):
            d.arc([wx, wy, wx + 26, wy + 11], 180, 350,
                  fill=(240, 246, 250), width=2)


def scene_chart(d, x, y, w, h):
    """A rising chart line and a big 96 -- a life in one graph."""
    d.rectangle([x, y, x + w, y + h], fill=(250, 247, 238))
    for gx in range(x + 14, x + w - 8, 40):
        d.line([gx, y + 5, gx, y + h - 6], fill=(226, 220, 204), width=1)
    pts = [(x + 14, y + h - 10), (x + 70, y + h - 20), (x + 120, y + h - 27),
           (x + 168, y + h - 44), (x + 214, y + h - 50), (x + 252, y + 12)]
    d.line(pts, fill=(24, 96, 64), width=4)
    d.text((x + w - 70, y + h - 46), "96", font=font("DejaVuSans-Bold.ttf", 36),
           fill=RED)


SCENES = {"kyiv": scene_kyiv, "boat": scene_boat, "chart": scene_chart}


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 18                      # page margin
    IW = W - 2 * M              # inner width

    # ---- masthead ----
    d.line([M, 14, W - M, 14], fill=INK, width=3)
    d.line([M, 19, W - M, 19], fill=INK, width=1)
    d.text((M, 26), "THE WORLD IN ONE PAGE", font=F_KICKER, fill=RED)
    right = "make.fun - picture of the day"
    d.text((W - M - d.textlength(right, font=F_KICKER), 26), right,
           font=F_KICKER, fill=MUTED)
    date = "THURSDAY 3 DECEMBER 2026"
    d.text(((W - d.textlength(date, font=F_SERIF_DATE)) / 2, 44), date,
           font=F_SERIF_DATE, fill=INK)
    sub = "41 stories - 6 sections - 22 regions - every story from this one day"
    d.text(((W - d.textlength(sub, font=F_SERIF_SUB)) / 2, 112), sub,
           font=F_SERIF_SUB, fill=MUTED)
    d.line([M, 132, W - M, 132], fill=RED, width=3)

    # ---- ticker ----
    d.rectangle([M, 138, W - M, 166], fill=DARK)
    d.text((M + 10, 145), TICKER, font=F_TICKER, fill=CREAM)

    # ---- leads ----
    ly, lh = 168, 156
    lw = (IW - 20) // 3
    for i, (tag, scene, head, dek) in enumerate(LEADS):
        x = M + i * (lw + 10)
        d.rectangle([x, ly, x + lw, ly + lh], fill=CARD, outline=RULE, width=1)
        SCENES[scene](d, x + 1, ly + 1, lw - 2, 50)
        d.text((x + 10, ly + 57), tag, font=F_TAG, fill=RED)
        yy = ly + 73
        for ln in wrap(d, head, F_LEAD_HEAD, lw - 20)[:3]:
            d.text((x + 10, yy), ln, font=F_LEAD_HEAD, fill=INK)
            yy += 23
        for ln in wrap(d, dek, F_LEAD_DEK, lw - 20)[:3]:
            d.text((x + 10, yy + 3), ln, font=F_LEAD_DEK, fill=MUTED)
            yy += 15

    # ---- numbers strip ----
    ny = ly + lh + 8
    d.line([M, ny, W - M, ny], fill=RULE, width=1)
    cw = IW // 6
    for i, (num, cap) in enumerate(NUMBERS):
        x = M + i * cw
        d.text((x + 4, ny + 6), num, font=F_NUM, fill=RED)
        d.text((x + 4, ny + 39), cap, font=F_NUM_CAP, fill=MUTED)
    d.line([M, ny + 52, W - M, ny + 52], fill=RULE, width=1)

    # ---- body panels (heights measured from content) ----
    by = ny + 56
    pw = (IW - 20) // 3
    h_a = panel_height(d, IW, WORLD[2], cols=2)
    draw_panel(d, M, by, IW, h_a, *WORLD, cols=2)
    by2 = by + h_a + 6
    h_b = max(panel_height(d, pw, sec[2]) for sec in SECTIONS_B)
    for i, sec in enumerate(SECTIONS_B):
        draw_panel(d, M + i * (pw + 10), by2, pw, h_b, *sec)
    by3 = by2 + h_b + 6
    h_c = max(panel_height(d, pw, sec[2]) for sec in SECTIONS_C)
    for i, sec in enumerate(SECTIONS_C):
        draw_panel(d, M + i * (pw + 10), by3, pw, h_c, *sec)
    # DATE CHECK panel
    x = M + 2 * (pw + 10)
    d.rectangle([x, by3, x + pw, by3 + h_c], outline=RULE, width=1)
    d.rectangle([x, by3, x + pw, by3 + 4], fill=RED)
    d.text((x + 10, by3 + 9), "DATE CHECK", font=F_SEC, fill=RED)
    d.text((x + 10, by3 + 32), "Not today -- kept off this page:",
           font=F_FOOT_B, fill=INK)
    yy = by3 + 52
    for item in DATE_CHECK:
        for ln in wrap(d, "- " + item, F_FOOT, pw - 20)[:2]:
            d.text((x + 10, yy), ln, font=F_FOOT, fill=MUTED)
            yy += LH
        yy += 4

    # ---- footer: UTC timeline + credit ----
    fy = by3 + h_c + 10
    assert fy + 40 <= H, f"layout overflow: footer at {fy}"
    d.line([M, fy, W - M, fy], fill=INK, width=2)
    parts = ["THE DAY IN UTC"]
    parts += [f"{t} {s}" for t, s in TIMELINE]
    d.text((M, fy + 7), "  ·  ".join(parts), font=F_FOOT_B, fill=INK)
    credit = ("Checked against the front pages of Reuters, AP, BBC and "
              "Al Jazeera - Thursday 3 December 2026, as reported at press time.")
    d.text((M, fy + 24), credit, font=F_FOOT, fill=MUTED)

    img.save(OUT)
    print(f"wrote {OUT} ({os.path.getsize(OUT)} bytes)")


if __name__ == "__main__":
    main()
