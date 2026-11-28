#!/usr/bin/env python3
"""Koran 28 — The World in One Page.

Draws the 28 November 2026 front page as a flat editorial newspaper
illustration (1024x1024 PNG) with PIL only. No network, no randomness,
no external assets: every pixel is drawn from the verified stories
listed in notes.md. Run: python3 build.py  ->  entry.png
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 40

PAPER = (247, 241, 229)
INK = (26, 26, 26)
RED = (176, 30, 36)
BLUE = (24, 84, 160)
GREY = (96, 92, 84)
CARD = (255, 253, 247)
LINE = (201, 194, 178)
NAVY = (29, 43, 69)
ORANGE = (214, 104, 24)
YELLOW = (250, 204, 21)
GREEN = (26, 128, 84)

SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SERIF_BOLD = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF_ITALIC = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_width):
    lines = []
    for paragraph in text.split("\n"):
        words = paragraph.split()
        cur = ""
        for word in words:
            trial = (cur + " " + word).strip()
            if draw.textlength(trial, font=fnt) <= max_width:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = word
        if cur:
            lines.append(cur)
    return lines


def draw_lines(draw, lines, x, y, fnt, fill, leading):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def centered(draw, text, y, fnt, fill, cx=W // 2, tracking=0):
    if tracking == 0:
        draw.text((cx - draw.textlength(text, font=fnt) / 2, y),
                  text, font=fnt, fill=fill)
        return
    widths = [draw.textlength(ch, font=fnt) for ch in text]
    total = sum(widths) + tracking * (len(text) - 1)
    x = cx - total / 2
    for ch, w in zip(text, widths):
        draw.text((x, y), ch, font=fnt, fill=fill)
        x += w + tracking


def blast(draw, cx, cy, r):
    """Flat explosion starburst: orange spikes, yellow core."""
    pts = []
    import math
    for i in range(16):
        ang = math.pi * i / 8
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    draw.polygon(pts, fill=ORANGE)
    pts2 = []
    for i in range(12):
        ang = math.pi * i / 6
        rr = r * 0.55 if i % 2 == 0 else r * 0.28
        pts2.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    draw.polygon(pts2, fill=YELLOW)


def drone(draw, x, y, size):
    """Small quadcopter drone silhouette: body + two rotor bars."""
    draw.line([(x, y + size * 0.18), (x + size, y + size * 0.18)],
              fill=INK, width=4)
    draw.line([(x, y + size * 0.82), (x + size, y + size * 0.82)],
              fill=INK, width=4)
    draw.line([(x + size * 0.2, y + size * 0.18),
               (x + size * 0.35, y + size * 0.5)], fill=INK, width=3)
    draw.line([(x + size * 0.8, y + size * 0.18),
               (x + size * 0.65, y + size * 0.5)], fill=INK, width=3)
    draw.line([(x + size * 0.2, y + size * 0.82),
               (x + size * 0.35, y + size * 0.5)], fill=INK, width=3)
    draw.line([(x + size * 0.8, y + size * 0.82),
               (x + size * 0.65, y + size * 0.5)], fill=INK, width=3)
    draw.ellipse([x + size * 0.3, y + size * 0.35,
                  x + size * 0.7, y + size * 0.65], fill=INK)


def shield(draw, x, y, size):
    """Shield with a white check mark."""
    pts = [(x + size * 0.5, y), (x + size, y + size * 0.25),
           (x + size * 0.88, y + size * 0.75), (x + size * 0.5, y + size),
           (x + size * 0.12, y + size * 0.75), (x, y + size * 0.25)]
    draw.polygon(pts, fill=BLUE)
    check = [(x + size * 0.22, y + size * 0.52),
             (x + size * 0.42, y + size * 0.72),
             (x + size * 0.80, y + size * 0.30),
             (x + size * 0.80, y + size * 0.44),
             (x + size * 0.44, y + size * 0.86),
             (x + size * 0.22, y + size * 0.66)]
    draw.polygon(check, fill=(255, 255, 255))


def cross(draw, x, y, size, fill=RED):
    """Medical cross in a circle."""
    draw.ellipse([x, y, x + size, y + size], fill=fill)
    w = size * 0.22
    draw.rectangle([x + size * 0.5 - w / 2, y + size * 0.18,
                    x + size * 0.5 + w / 2, y + size * 0.82],
                   fill=(255, 255, 255))
    draw.rectangle([x + size * 0.18, y + size * 0.5 - w / 2,
                    x + size * 0.82, y + size * 0.5 + w / 2],
                   fill=(255, 255, 255))


def ballot(draw, x, y, size, fill=BLUE):
    draw.rectangle([x, y, x + size, y + size], fill=fill)
    draw.rectangle([x + size * 0.18, y - size * 0.28,
                    x + size * 0.82, y - size * 0.10], fill=fill)
    check = [(x + size * 0.16, y + size * 0.55),
             (x + size * 0.38, y + size * 0.78),
             (x + size * 0.86, y + size * 0.22),
             (x + size * 0.86, y + size * 0.38),
             (x + size * 0.40, y + size * 0.94),
             (x + size * 0.16, y + size * 0.70)]
    draw.polygon(check, fill=(255, 255, 255))


def blast_panel(img, x, y, w, h):
    """Flat illustration: mountains, school, mine-depot blast, smoke.

    Drawn on its own canvas so shapes are clipped to the panel.
    """
    panel = Image.new("RGB", (w, h), NAVY)
    p = ImageDraw.Draw(panel)
    # Mountains.
    p.polygon([(0, h), (70, 60), (150, h)], fill=(46, 61, 92))
    p.polygon([(110, h), (220, 40), (330, h)], fill=(38, 52, 80))
    # School building silhouette.
    p.rectangle([18, h - 78, 128, h], fill=(58, 74, 106))
    p.rectangle([30, h - 92, 116, h - 78], fill=(58, 74, 106))
    for wx in (34, 58, 82, 104):
        p.rectangle([wx, h - 66, wx + 12, h - 48], fill=YELLOW)
    # Blast above the depot, right side.
    blast(p, w - 95, 92, 58)
    # Smoke puffs.
    for cx, cy, r in [(w - 170, 60, 22), (w - 130, 38, 26),
                      (w - 70, 34, 20), (w - 200, 92, 16)]:
        p.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(120, 124, 140))
    p.text((14, h - 30), "ASADABAD, KUNAR",
           font=font(SANS_BOLD, 15), fill=(255, 255, 255))
    img.paste(panel, (x, y))


def story_card(draw, x, y, w, h, bar, icon, kicker, kicker_color,
               headline, deck):
    draw.rectangle([x, y, x + w, y + h], fill=CARD, outline=LINE, width=1)
    draw.rectangle([x, y, x + 8, y + h], fill=bar)
    tx = x + 66
    tw = w - 66 - 16
    icon(draw, x + 18, y + 26)
    draw.text((tx, y + 12), kicker, font=font(SANS_BOLD, 18),
              fill=kicker_color)
    hl = wrap(draw, headline, font(SERIF_BOLD, 28), tw)
    cy = draw_lines(draw, hl, tx, y + 36, font(SERIF_BOLD, 28), INK, 33)
    dk = wrap(draw, deck, font(SERIF, 18), tw)
    draw_lines(draw, dk, tx, cy + 5, font(SERIF, 18), (58, 56, 50), 23)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Top red bar.
    d.rectangle([0, 0, W, 14], fill=RED)

    # Masthead.
    centered(d, "THE WORLD", 26, font(SERIF_BOLD, 112), INK)
    d.line([(MARGIN, 152), (W - MARGIN, 152)], fill=INK, width=3)
    d.line([(MARGIN, 159), (W - MARGIN, 159)], fill=INK, width=1)
    centered(d, "SATURDAY, 28 NOVEMBER 2026", 172, font(SANS_BOLD, 29),
             RED, tracking=6)
    centered(d, "Eight stories that defined the day — in one page", 210,
             font(SERIF_ITALIC, 24), GREY)
    d.line([(MARGIN, 246), (W - MARGIN, 246)], fill=INK, width=3)

    # ---- Lead story: Kunar blast ----
    lx, lw = MARGIN, 556
    ly = 260
    d.text((lx, ly), "AFGHANISTAN  •  KUNAR", font=font(SANS_BOLD, 21),
           fill=RED)
    hl = wrap(d, "Blast at mine depot kills seven pupils",
              font(SERIF_BOLD, 52), lw)
    cy = draw_lines(d, hl, lx, ly + 30, font(SERIF_BOLD, 52), INK, 58)
    deck = ("An explosion at a mine explosives depot beside a secondary "
            "school in Asadabad kills seven students and injures about "
            "99 on Saturday morning.")
    cy = draw_lines(d, wrap(d, deck, font(SERIF, 23), lw), lx, cy + 8,
                    font(SERIF, 23), (58, 56, 50), 29)
    d.text((lx, cy + 10), "7 pupils killed  •  about 99 injured",
           font=font(SANS_BOLD, 20), fill=BLUE)

    # Blast illustration panel, right of the lead.
    px, pw = 640, W - MARGIN - 640
    blast_panel(img, px, ly, pw, 252)

    d.line([(MARGIN, 540), (W - MARGIN, 540)], fill=INK, width=2)

    # ---- Four-story grid ----
    grid_y, card_h = 556, 150
    col_w = (W - 2 * MARGIN - 20) // 2
    story_card(d, MARGIN, grid_y, col_w, card_h, RED,
               lambda dr, x, y: drone(dr, x, y + 2, 40),
               "UKRAINE", RED,
               "Russia claims 1,246 drones downed in record night",
               "Kyiv says Moscow fired 162 drones; Ukraine offers a "
               "Black Sea ceasefire to keep grain moving.")
    story_card(d, MARGIN + col_w + 20, grid_y, col_w, card_h, BLUE,
               lambda dr, x, y: shield(dr, x + 2, y + 4, 38),
               "SAUDI ARABIA", BLUE,
               "Saudi downs Houthi missile over Riyadh",
               "Third type of weapon fired at the kingdom in 72 hours, "
               "officials say.")
    story_card(d, MARGIN, grid_y + card_h + 14, col_w, card_h, RED,
               lambda dr, x, y: cross(dr, x + 2, y + 6, 38),
               "GAZA", RED,
               "Strike kills two MSF staff in Gaza City",
               "Two aid workers killed outside a clinic; 17 MSF staff "
               "have now died in Gaza.")
    story_card(d, MARGIN + col_w + 20, grid_y + card_h + 14, col_w, card_h,
               GREEN,
               lambda dr, x, y: ballot(dr, x + 2, y + 14, 36, GREEN),
               "AUSTRALIA", (22, 110, 70),
               "Liberals end 12 years of Labor in Victoria",
               "Jess Wilson becomes the first woman premier elected "
               "by voters in Victoria.")

    # ---- Also strip ----
    sy = grid_y + 2 * card_h + 14 + 12
    d.line([(MARGIN, sy), (W - MARGIN, sy)], fill=INK, width=2)
    d.text((MARGIN, sy + 12), "ALSO", font=font(SANS_BOLD, 20), fill=RED)
    also = ("Taiwan votes as China sends 33 jets and 8 warships  •  "
            "Kenya cult leader guilty over 123 deaths  •  Peru army "
            "helicopter crash kills eight")
    aw = wrap(d, also, font(SERIF, 20), W - 2 * MARGIN - 78)
    draw_lines(d, aw, MARGIN + 78, sy + 11, font(SERIF, 20), INK, 22)
    strip_h = max(44, len(aw) * 22 + 16)
    d.line([(MARGIN, sy + strip_h), (W - MARGIN, sy + strip_h)],
           fill=INK, width=2)

    # ---- Footer ----
    centered(d, "Sources: AP  •  Reuters  •  BBC  •  Al Jazeera  •  "
                "The Guardian", sy + strip_h + 12,
             font(SERIF_ITALIC, 19), GREY)
    centered(d, "Compiled on 28 November 2026  •  The World in One Page",
             sy + strip_h + 36, font(SERIF_ITALIC, 19), GREY)

    img.save("entry.png", format="PNG")
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
