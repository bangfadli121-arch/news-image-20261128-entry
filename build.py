#!/usr/bin/env python3
"""Render the Koran 28 front page: one 1024x1024 newspaper image.

Pure Python + Pillow. No network, no randomness, no timestamps, so
running this script twice produces a byte-identical entry.png.

Layout, from top to bottom: red top bar, THE WORLD masthead, date
line, italic subtitle, lead story (Afghanistan) with an illustration
panel on the right, a 2x2 grid of story cards, an ALSO strip, and a
sources footer.
"""

import math
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_PATH = os.path.join(HERE, "entry.png")

PAGE_W = 1024
PAGE_H = 1024
MARGIN = 40
RIGHT = PAGE_W - MARGIN

PAPER = (247, 241, 229)
INK = (26, 26, 26)
DECK = (58, 56, 50)
RED = (176, 30, 36)
BLUE = (24, 84, 160)
GREY = (96, 92, 84)
CARD_FILL = (255, 253, 247)
CARD_EDGE = (201, 194, 178)
NAVY = (29, 43, 69)
NAVY_DARK = (20, 31, 52)
GREEN = (26, 128, 84)
ORANGE = (214, 104, 24)
YELLOW = (250, 204, 21)
WHITE = (255, 255, 255)
SMOKE = (112, 122, 145)

FONT_DIR = "/usr/share/fonts/truetype"

SERIF = "liberation/LiberationSerif-Regular.ttf"
SERIF_BOLD = "liberation/LiberationSerif-Bold.ttf"
SERIF_ITALIC = "liberation/LiberationSerif-Italic.ttf"
SANS_BOLD = "dejavu/DejaVuSans-Bold.ttf"

_font_cache = {}


def font(name, size):
    key = (name, size)
    if key not in _font_cache:
        _font_cache[key] = ImageFont.truetype(
            os.path.join(FONT_DIR, name), size
        )
    return _font_cache[key]


def text_w(fnt, text):
    return fnt.getlength(text)


def wrap_lines(text, fnt, max_w):
    """Greedy word wrap: pack words left to right, break when full."""
    lines = []
    current = ""
    for word in text.split():
        trial = word if not current else current + " " + word
        if text_w(fnt, trial) <= max_w or not current:
            current = trial
        else:
            lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def draw_centred(draw, cx, y, text, fnt, fill):
    draw.text((cx - text_w(fnt, text) / 2, y), text, font=fnt, fill=fill)


def draw_tracked_centred(draw, cx, y, text, fnt, fill, tracking):
    """Centre text with extra space between every pair of letters."""
    widths = [text_w(fnt, ch) for ch in text]
    total = sum(widths) + tracking * max(0, len(text) - 1)
    x = cx - total / 2
    for ch, w in zip(text, widths):
        draw.text((x, y), ch, font=fnt, fill=fill)
        x += w + tracking


def hrule(draw, y, thickness, x0=MARGIN, x1=RIGHT):
    draw.rectangle([x0, y, x1, y + thickness - 1], fill=INK)


# ---------------------------------------------------------------- stories

LEAD = {
    "kicker": "AFGHANISTAN \u2022 KUNAR",
    "headline": "Blast at mine depot kills seven pupils",
    "deck": (
        "An explosion at a mine explosives depot beside a secondary "
        "school in Asadabad kills seven students and injures about 99 "
        "on Saturday morning."
    ),
    "fact": "7 pupils killed \u2022 about 99 injured",
}

CARDS = [
    {
        "colour": RED,
        "icon": "drone",
        "kicker": "UKRAINE",
        "headline": "Russia claims 1,246 drones downed in record night",
        "deck": (
            "Kyiv says Moscow fired 162 drones; Ukraine offers a Black "
            "Sea ceasefire to keep grain moving."
        ),
    },
    {
        "colour": BLUE,
        "icon": "shield",
        "kicker": "SAUDI ARABIA",
        "headline": "Saudi downs Houthi missile over Riyadh",
        "deck": (
            "Third type of weapon fired at the kingdom in 72 hours, "
            "officials say."
        ),
    },
    {
        "colour": RED,
        "icon": "cross",
        "kicker": "GAZA",
        "headline": "Strike kills two MSF staff in Gaza City",
        "deck": (
            "Two aid workers killed outside a clinic; 17 MSF staff "
            "have now died in Gaza."
        ),
    },
    {
        "colour": GREEN,
        "icon": "ballot",
        "kicker": "AUSTRALIA",
        "headline": "Liberals end 12 years of Labor in Victoria",
        "deck": (
            "Jess Wilson becomes the first woman premier elected by "
            "voters in Victoria."
        ),
    },
]

ALSO_TEXT = (
    "Taiwan votes as China sends 33 jets and 8 warships \u2022 Kenya "
    "cult leader guilty over 123 deaths \u2022 Peru army helicopter "
    "crash kills eight"
)

SOURCES_LINE = "Sources: AP \u2022 Reuters \u2022 BBC \u2022 Al Jazeera \u2022 The Guardian"
COMPILED_LINE = "Compiled on 28 November 2026 \u2022 The World in One Page"


# ------------------------------------------------------- illustration panel

def star_points(cx, cy, outer, inner, spikes):
    """Alternate outer/inner radius around a circle -> star polygon."""
    pts = []
    for i in range(spikes * 2):
        ang = math.pi * i / spikes - math.pi / 2
        r = outer if i % 2 == 0 else inner
        pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    return pts


def make_panel(w, h):
    """The Asadabad illustration: school, smoke and blast on navy."""
    panel = Image.new("RGB", (w, h), NAVY)
    d = ImageDraw.Draw(panel)

    # Distant ridge on the right, darker navy, behind the blast.
    d.polygon([(w * 0.52, h), (w * 0.86, h * 0.18), (w, h * 0.55), (w, h)],
              fill=NAVY_DARK)

    # Smoke puffs drifting up at the top right.
    smoke = [(150, 44, 20), (180, 28, 15), (200, 54, 12), (126, 68, 11)]
    for cx, cy, r in smoke:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=SMOKE)

    # School building, bottom left: triangle roof over a body block.
    d.polygon([(24, 140), (76, 78), (128, 140)], fill=NAVY_DARK)
    d.rectangle([30, 140, 122, 215], fill=NAVY_DARK)
    for i in range(4):
        wx = 40 + i * 22
        d.rectangle([wx, 165, wx + 12, 181], fill=YELLOW)

    # Explosion starburst on the right: orange star, yellow core.
    d.polygon(star_points(242, 116, 58, 28, 10), fill=ORANGE)
    d.polygon(star_points(242, 116, 32, 15, 10), fill=YELLOW)

    # Caption, bottom left of the panel.
    d.text((14, h - 30), "ASADABAD, KUNAR",
           font=font(SANS_BOLD, 14), fill=WHITE)
    return panel


# ------------------------------------------------------------------- icons

def draw_icon(d, kind, x, y, colour):
    """Flat 40x40 glyph for a story card, drawn at (x, y)."""
    if kind == "drone":
        # Top-view drone: two rotor bars with a body between them.
        d.rectangle([x, y + 4, x + 40, y + 8], fill=INK)
        d.rectangle([x, y + 32, x + 40, y + 36], fill=INK)
        d.rectangle([x + 8, y + 8, x + 11, y + 32], fill=INK)
        d.rectangle([x + 29, y + 8, x + 32, y + 32], fill=INK)
        d.rectangle([x + 12, y + 14, x + 28, y + 26], fill=INK)
    elif kind == "shield":
        d.polygon([(x + 2, y + 4), (x + 38, y + 4), (x + 38, y + 20),
                   (x + 20, y + 40), (x + 2, y + 20)], fill=colour)
        d.line([(x + 11, y + 20), (x + 18, y + 27), (x + 30, y + 12)],
               fill=WHITE, width=4)
    elif kind == "cross":
        d.ellipse([x + 1, y + 1, x + 39, y + 39], fill=colour)
        d.rectangle([x + 9, y + 17, x + 31, y + 23], fill=WHITE)
        d.rectangle([x + 17, y + 9, x + 23, y + 31], fill=WHITE)
    elif kind == "ballot":
        # Ballot box: lid slightly wider than the box, white tick.
        d.rectangle([x + 1, y + 4, x + 39, y + 12], fill=colour)
        d.rectangle([x + 4, y + 12, x + 36, y + 40], fill=colour)
        d.line([(x + 12, y + 26), (x + 18, y + 32), (x + 29, y + 18)],
               fill=WHITE, width=4)


# -------------------------------------------------------------------- cards

def draw_card(d, x, y, story):
    w = 462
    h = 150
    colour = story["colour"]
    d.rectangle([x, y, x + w - 1, y + h - 1], fill=CARD_FILL,
                outline=CARD_EDGE, width=1)
    # Solid colour bar along the left edge.
    d.rectangle([x, y, x + 7, y + h - 1], fill=colour)

    draw_icon(d, story["icon"], x + 18, y + 26, colour)

    tx = x + 66
    text_w_max = w - 66 - 16
    d.text((tx, y + 12), story["kicker"],
           font=font(SANS_BOLD, 18), fill=colour)

    head_fnt = font(SERIF_BOLD, 28)
    head_lines = wrap_lines(story["headline"], head_fnt, text_w_max)
    hy = y + 36
    for line in head_lines:
        d.text((tx, hy), line, font=head_fnt, fill=INK)
        hy += 33

    deck_fnt = font(SERIF, 18)
    deck_lines = wrap_lines(story["deck"], deck_fnt, text_w_max)
    dy = hy + 4
    for line in deck_lines:
        d.text((tx, dy), line, font=deck_fnt, fill=DECK)
        dy += 23


# --------------------------------------------------------------------- page

def build_page():
    page = Image.new("RGB", (PAGE_W, PAGE_H), PAPER)
    d = ImageDraw.Draw(page)

    # 1. Top red bar.
    d.rectangle([0, 0, PAGE_W - 1, 13], fill=RED)

    # 2. Masthead + double rule.
    draw_centred(d, PAGE_W // 2, 26, "THE WORLD",
                 font(SERIF_BOLD, 112), INK)
    hrule(d, 152, 3)
    hrule(d, 159, 1)

    # 3. Date line, letterspaced.
    draw_tracked_centred(d, PAGE_W // 2, 172,
                         "SATURDAY, 28 NOVEMBER 2026",
                         font(SANS_BOLD, 29), RED, 6)

    # 4. Subtitle.
    draw_centred(d, PAGE_W // 2, 210,
                 "Eight stories that defined the day \u2014 in one page",
                 font(SERIF_ITALIC, 24), GREY)

    # 5. Rule above the lead.
    hrule(d, 246, 3)

    # 6. Lead story, left column (text width 556).
    d.text((MARGIN, 260), LEAD["kicker"], font=font(SANS_BOLD, 21),
           fill=RED)
    head_fnt = font(SERIF_BOLD, 52)
    head_lines = wrap_lines(LEAD["headline"], head_fnt, 556)
    hy = 290
    for line in head_lines:
        d.text((MARGIN, hy), line, font=head_fnt, fill=INK)
        hy += 58
    deck_fnt = font(SERIF, 23)
    deck_lines = wrap_lines(LEAD["deck"], deck_fnt, 556)
    dy = hy + 6
    for line in deck_lines:
        d.text((MARGIN, dy), line, font=deck_fnt, fill=DECK)
        dy += 29
    d.text((MARGIN, dy + 6), LEAD["fact"], font=font(SANS_BOLD, 20),
           fill=BLUE)

    # 7. Lead illustration panel, right of the lead text.
    panel = make_panel(344, 252)
    page.paste(panel, (640, 260))

    # 8. Rule above the card grid.
    hrule(d, 540, 2)

    # 9. Story grid: two rows of two cards.
    positions = [(40, 556), (522, 556), (40, 720), (522, 720)]
    for story, (cx, cy) in zip(CARDS, positions):
        draw_card(d, cx, cy, story)

    # 10. ALSO strip, just below the second card row.
    also_y = 720 + 150 + 16
    hrule(d, also_y, 2)
    strip_y = also_y + 12
    d.text((MARGIN, strip_y), "ALSO", font=font(SANS_BOLD, 20),
           fill=RED)
    also_fnt = font(SERIF, 21)
    also_lines = wrap_lines(ALSO_TEXT, also_fnt, 852)
    ay = strip_y
    for line in also_lines:
        d.text((132, ay), line, font=also_fnt, fill=INK)
        ay += 27

    # 11. Footer: rule + two centred italic lines.
    foot_y = ay + 12
    hrule(d, foot_y, 2)
    fy = foot_y + 12
    draw_centred(d, PAGE_W // 2, fy, SOURCES_LINE,
                 font(SERIF_ITALIC, 19), GREY)
    draw_centred(d, PAGE_W // 2, fy + 25, COMPILED_LINE,
                 font(SERIF_ITALIC, 19), GREY)

    return page


def main():
    page = build_page()
    page.save(OUT_PATH, format="PNG")
    print("Wrote", OUT_PATH)


if __name__ == "__main__":
    main()
