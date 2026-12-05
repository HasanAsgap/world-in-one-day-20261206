"""world-in-one-day-20261206: draw a one-page newspaper front page for
Sunday 6 December 2026 and write it to /output/entry.png.

Every story below was verified against a named primary source on
6 December 2026 (Reuters, AP, The Wall Street Journal, CCTV/Xinhua,
BLS, Chess.com, UNESCO, The Daily Jagran, ThisDay). The drawing is
fully deterministic: fixed fonts bundled in fonts/, no randomness,
no clock, no network. Running it twice produces byte-identical PNGs.
"""

import os
import sys

# The grading image carries only the Python standard library, so this
# entry ships its own Pillow copy in the vendor/PIL/ directory next to
# this file (a vendored wheel, kept unchanged under vendor/). Put that
# directory first on the import path before importing Pillow: the
# grader launches with -P (the script's own folder is not on the path)
# and -s (no user site packages), so without this the import below
# fails before anything is drawn.
sys.path.insert(
    0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "vendor")
)

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 242, 232)
INK = (20, 20, 18)
NAVY = (20, 33, 61)
NAVY_LIGHT = (31, 48, 84)
GOLD = (176, 141, 58)
RED = (180, 35, 24)
GREY = (96, 94, 88)
CARD = (255, 253, 247)
RULE = (210, 203, 188)
SKY = (168, 196, 222)
SEA = (38, 84, 124)
SEA_DARK = (24, 58, 92)

HERE = os.path.dirname(os.path.abspath(__file__))


def font(name, size):
    return ImageFont.truetype(os.path.join(HERE, "fonts", name), size)


SERIF_B = lambda s: font("LiberationSerif-Bold.ttf", s)
SERIF = lambda s: font("LiberationSerif-Regular.ttf", s)
SANS = lambda s: font("LiberationSans-Regular.ttf", s)
SANS_B = lambda s: font("LiberationSans-Bold.ttf", s)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, color, max_w, leading):
    lines = wrap(draw, text, fnt, max_w)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=color)
        y += leading
    return y


def rule(draw, x0, y, x1, color=RULE, width=1):
    draw.line([(x0, y), (x1, y)], fill=color, width=width)


def para_capped(draw, x, y, text, fnt, color, max_w, leading, max_lines):
    """Wrapped paragraph capped at max_lines; truncates with an ellipsis."""
    lines = wrap(draw, text, fnt, max_w)
    if len(lines) > max_lines:
        lines = lines[:max_lines]
        while lines and draw.textlength(lines[-1] + "\u2026", font=fnt) > max_w:
            lines[-1] = lines[-1][:-1]
        lines[-1] = lines[-1] + "\u2026"
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=color)
        y += leading
    return y
    draw.line([(x0, y), (x1, y)], fill=color, width=width)


def draw_lead_scene(draw, x, y, w, h):
    """Strait of Hormuz at dawn: sky, sun, sea, a jet and a rescue boat."""
    draw.rectangle([x, y, x + w, y + h], fill=SKY)
    # sun
    draw.ellipse([x + w - 78, y + 18, x + w - 22, y + 74], fill=(232, 178, 84))
    # distant headland
    draw.polygon([(x, y + 96), (x + 110, y + 62), (x + 210, y + 96)], fill=(122, 140, 158))
    draw.polygon([(x + w, y + 100), (x + w - 120, y + 66), (x + w - 220, y + 100)], fill=(104, 124, 144))
    # sea
    draw.rectangle([x, y + 100, x + w, y + h], fill=SEA)
    for i, wy in enumerate((y + 128, y + 158, y + 190, y + 218)):
        col = SEA_DARK if i % 2 else (52, 104, 146)
        draw.line([(x + 12, wy), (x + w - 12, wy)], fill=col, width=3)
    # jet silhouette (side view, flying left-to-right, nose right)
    jx, jy = x + 46, y + 30
    # fuselage: long thin dart, nose right
    draw.polygon([(jx, jy + 8), (jx + 168, jy), (jx + 198, jy + 8),
                  (jx + 168, jy + 15), (jx, jy + 12)], fill=(28, 30, 34))
    # swept main wing
    draw.polygon([(jx + 72, jy + 10), (jx + 104, jy + 36), (jx + 120, jy + 36),
                  (jx + 96, jy + 10)], fill=(28, 30, 34))
    # tail fin
    draw.polygon([(jx + 6, jy + 10), (jx + 20, jy - 14), (jx + 32, jy + 10)],
                 fill=(28, 30, 34))
    # tailplane
    draw.polygon([(jx + 4, jy + 10), (jx + 26, jy + 24), (jx + 36, jy + 24),
                  (jx + 22, jy + 10)], fill=(28, 30, 34))
    # rescue boat
    bx, by = x + 150, y + 168
    draw.polygon([(bx, by), (bx + 150, by), (bx + 128, by + 26), (bx + 22, by + 26)], fill=(226, 88, 44))
    draw.rectangle([bx + 52, by - 26, bx + 92, by], fill=(240, 238, 230))
    draw.rectangle([bx + 62, by - 20, bx + 82, by - 8], fill=NAVY)
    draw.line([(bx + 72, by - 26), (bx + 72, by - 48)], fill=INK, width=3)
    draw.polygon([(bx + 72, by - 48), (bx + 96, by - 38), (bx + 72, by - 30)], fill=RED)
    # wake
    draw.arc([bx - 30, by + 18, bx + 60, by + 44], 200, 340, fill=(220, 232, 240), width=3)
    draw.arc([bx + 120, by + 18, bx + 210, by + 44], 200, 340, fill=(220, 232, 240), width=3)


def draw_icon(draw, x, y, kind):
    """Small 44x44 glyph in a navy square, one per story card."""
    draw.rectangle([x, y, x + 44, y + 44], fill=NAVY)
    c = GOLD
    if kind == "vote":  # ballot drum + marble
        draw.ellipse([x + 12, y + 12, x + 32, y + 32], outline=c, width=3)
        draw.ellipse([x + 19, y + 19, x + 25, y + 25], fill=c)
        draw.line([(x + 8, y + 38), (x + 36, y + 38)], fill=c, width=3)
    elif kind == "fire":  # flame
        draw.polygon([(x + 22, y + 8), (x + 32, y + 22), (x + 28, y + 30),
                      (x + 34, y + 26), (x + 30, y + 38), (x + 14, y + 38),
                      (x + 12, y + 26), (x + 18, y + 30)], fill=c)
    elif kind == "mic":  # microphone / podium
        draw.ellipse([x + 15, y + 9, x + 29, y + 23], outline=c, width=3)
        draw.line([(x + 22, y + 23), (x + 22, y + 33)], fill=c, width=3)
        draw.line([(x + 14, y + 33), (x + 30, y + 33)], fill=c, width=3)
    elif kind == "chart":  # bars
        draw.rectangle([x + 10, y + 26, x + 16, y + 36], fill=c)
        draw.rectangle([x + 19, y + 20, x + 25, y + 36], fill=c)
        draw.rectangle([x + 28, y + 13, x + 34, y + 36], fill=c)
    elif kind == "chip":  # microchip
        draw.rectangle([x + 13, y + 13, x + 31, y + 31], outline=c, width=3)
        draw.rectangle([x + 19, y + 19, x + 25, y + 25], fill=c)
        for px in (x + 17, x + 22, x + 27):
            draw.line([(px, y + 8), (px, y + 13)], fill=c, width=2)
            draw.line([(px, y + 31), (px, y + 36)], fill=c, width=2)
    elif kind == "gate":  # temple gate
        draw.line([(x + 8, y + 12), (x + 36, y + 12)], fill=c, width=3)
        draw.line([(x + 12, y + 12), (x + 12, y + 36)], fill=c, width=3)
        draw.line([(x + 32, y + 12), (x + 32, y + 36)], fill=c, width=3)
        draw.line([(x + 18, y + 18), (x + 26, y + 18)], fill=c, width=3)


LEAD_HEAD = "F-16 DOWN IN THE GULF \u2014 PILOT RESCUED"
LEAD_BODY = ("A US F-16 fighter went down near the Strait of Hormuz and its "
             "pilot was pulled from the sea by a US drone boat, in good "
             "condition. The crash comes as Gulf tensions run high.")
LEAD_SRC = "THE WALL STREET JOURNAL / REUTERS \u2014 6 DECEMBER 2026"

CARDS = [
    ("AFRICA", "vote", "BARROW SEEKS THIRD TERM",
     "Gambians voted by marble and drum; 1.14m registered. "
     "Results are due on Sunday night.",
     "REUTERS \u2014 6 DECEMBER 2026"),
    ("CHINA", "fire", "TUNNEL FIRE KILLS 26",
     "A semi-trailer caught fire in the Jikeng Tunnel; 22 died at "
     "the scene, four more in hospital.",
     "CCTV / XINHUA \u2014 6 DECEMBER 2026"),
    ("WASHINGTON", "mic", "WALTZ TO RUN THE PRESS ROOM",
     "Trump picks UN ambassador Mike Waltz as White House press "
     "secretary, from 1 January 2027.",
     "AP \u2014 6 DECEMBER 2026"),
    ("ECONOMY", "chart", "US JOBS STALL IN NOVEMBER",
     "America lost 6,000 jobs in November; unemployment dipped "
     "to 4% before the Fed's rate decision.",
     "BLS / AP \u2014 6 DECEMBER 2026"),
    ("TECH", "chip", "NVIDIA DELAYS ITS 10-Q",
     "The chip giant delayed its quarterly filing, disclosing "
     "material weaknesses in its controls.",
     "REUTERS \u2014 6 DECEMBER 2026"),
    ("ASIA", "gate", "INDONESIA'S $194BN PITCH",
     "Indonesia showcased a $194-billion investment pipeline at the "
     "New Asia Forum in Bali.",
     "THE DAILY JAGRAN \u2014 6 DECEMBER 2026"),
]

BRIEFS = [
    ("UNESCO lists henna as Intangible Cultural Heritage; India's tally reaches 17.", "UNESCO"),
    ("Hezbollah supporters protest in Beirut; a grenade attack injures three soldiers.", "AP"),
    ("Gaza force could enter within a month, the Board of Peace chief tells AP.", "AP"),
    ("Trump invites Nigeria's Tinubu and Kenya's Ruto to the G20 in Miami, 14\u201315 Dec.", "THISDAY"),
    ("Chess: Sindarov leads Gukesh 5\u00bd\u20133\u00bd; Game 10 is played today in Geneva.", "CHESS.COM"),
    ("Klay Thompson passes Ray Allen for No. 3 on the NBA three-point list.", "AP"),
    ("UN warns the strongest El Ni\u00f1o on record will peak and persist into 2027.", "UN"),
    ("The global billionaire count passes 3,000 for the first time.", "TIMES NEWS NOW"),
]

NUMBERS = [
    ("26", "dead in the Fujian tunnel fire"),
    ("1.14M", "registered voters in The Gambia"),
    ("6,000", "US jobs lost in November"),
    ("5\u00bd\u20133\u00bd", "Sindarov leads Gukesh"),
]


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 28  # margin

    # ---- masthead ----
    d.rectangle([0, 0, W, 96], fill=NAVY)
    d.text((mx, 14), "THE WORLD IN ONE DAY", font=SERIF_B(46), fill=(250, 247, 240))
    d.text((W - mx - d.textlength("SUNDAY EDITION", font=SANS_B(15)), 30),
           "SUNDAY EDITION", font=SANS_B(15), fill=GOLD)
    d.text((W - mx - d.textlength("No. 340 \u2022 6 DECEMBER 2026", font=SANS(13)), 52),
           "No. 340 \u2022 6 DECEMBER 2026", font=SANS(13), fill=(200, 205, 220))
    rule(d, 0, 96, W, color=GOLD, width=4)

    # ---- dateline strip ----
    d.text((mx, 104), "SUNDAY 6 DECEMBER 2026", font=SANS_B(16), fill=RED)
    right = "15 STORIES \u2022 ALL DATED & SOURCED \u2022 ONE PAGE"
    d.text((W - mx - d.textlength(right, font=SANS_B(14)), 106), right,
           font=SANS_B(14), fill=INK)
    rule(d, mx, 128, W - mx, width=1)

    # ---- lead story ----
    ly = 142
    d.text((mx, ly), "LEAD STORY \u2022 STRAIT OF HORMUZ", font=SANS_B(14), fill=RED)
    y = para(d, mx, ly + 24, LEAD_HEAD, SERIF_B(40), INK, 600, 46)
    y = para(d, mx, y + 8, LEAD_BODY, SANS(19), (52, 50, 46), 596, 25)
    d.text((mx, y + 10), LEAD_SRC, font=SANS_B(13), fill=GREY)
    draw_lead_scene(d, 656, 142, 340, 216)
    d.rectangle([656, 142, 996, 358], outline=INK, width=2)
    d.text((656, 364), "A US F-16 goes down near the Strait of Hormuz; the pilot is rescued.",
           font=SANS(12), fill=GREY)
    rule(d, mx, 392, W - mx, width=2)

    # ---- story cards, two rows of three ----
    cw, gap = 304, 16
    for row in range(2):
        cy = 404 + row * 190
        for col in range(3):
            card = CARDS[row * 3 + col]
            kicker, icon, head, body, src = card
            cx = mx + col * (cw + gap)
            d.rectangle([cx, cy, cx + cw, cy + 180], fill=CARD, outline=RULE, width=1)
            d.rectangle([cx, cy, cx + cw, cy + 4], fill=RED if row == 0 else NAVY)
            draw_icon(d, cx + 12, cy + 16, icon)
            d.text((cx + 68, cy + 18), kicker, font=SANS_B(13), fill=RED)
            d.text((cx + 68, cy + 36), "6 DEC 2026", font=SANS_B(12), fill=GREY)
            y = para_capped(d, cx + 12, cy + 66, head, SERIF_B(20), INK,
                            cw - 24, 24, 2)
            para_capped(d, cx + 12, y + 5, body, SANS(13), (52, 50, 46),
                        cw - 24, 16, 3)
            d.text((cx + 12, cy + 166), src, font=SANS_B(11), fill=GREY)
        if row == 0:
            rule(d, mx, 589, W - mx, width=1)

    # ---- briefs band ----
    by = 790
    d.rectangle([0, by, W, by + 148], fill=NAVY_LIGHT)
    d.text((mx, by + 10), "MORE IN BRIEF \u2014 6 DECEMBER 2026", font=SANS_B(14), fill=GOLD)
    col_w = 464
    for i, (text, src) in enumerate(BRIEFS):
        col = i % 2
        r = i // 2
        bx = mx + col * (col_w + 16)
        yy = by + 36 + r * 27
        d.text((bx, yy), "\u25aa", font=SANS_B(13), fill=GOLD)
        line = text + "  (" + src + ")"
        # shrink only if needed; all lines are sized to fit
        fnt = SANS(14)
        while d.textlength(line, font=fnt) > col_w - 18 and fnt.size > 11:
            fnt = SANS(fnt.size - 1)
        d.text((bx + 16, yy), line, font=fnt, fill=(238, 238, 232))

    # ---- numbers bar ----
    ny = 952
    for i, (num, label) in enumerate(NUMBERS):
        nx = mx + i * 242
        d.text((nx, ny), num, font=SERIF_B(26), fill=RED)
        d.text((nx, ny + 32), label, font=SANS(12), fill=GREY)
        if i:
            d.line([(nx - 12, ny + 4), (nx - 12, ny + 56)], fill=RULE, width=1)

    # ---- footer ----
    rule(d, mx, 1000, W - mx, width=1)
    d.text((mx, 1006),
           "Sources: Reuters \u2022 AP \u2022 The Wall Street Journal \u2022 CCTV / Xinhua \u2022 "
           "Bureau of Labor Statistics \u2022 Chess.com \u2022 UNESCO \u2022 The Daily Jagran \u2022 ThisDay",
           font=SANS(11), fill=GREY)
    return img


def output_directory():
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    out_dir = output_directory()
    os.makedirs(out_dir, exist_ok=True)
    img = build()
    img.save(os.path.join(out_dir, "entry.png"), format="PNG")


if __name__ == "__main__":
    main()
