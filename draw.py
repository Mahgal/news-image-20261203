#!/usr/bin/env python3
"""Render assets/entry.png for news-image-20261203 (build-time only, Pillow)."""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

SIZE = 1024
MARGIN = 44
FONT_DIR = "/usr/share/fonts/truetype/dejavu"

PAPER = (247, 243, 232)
INK = (20, 22, 28)
MUTED = (92, 92, 100)
RED = (179, 35, 42)
NAVY = (22, 41, 77)
TEAL = (14, 90, 90)
GOLD = (176, 124, 18)
GOLD_LIGHT = (232, 184, 75)
CARD_BG = (255, 255, 255)
CARD_EDGE = (214, 208, 194)
DARK = (28, 30, 38)
WHITE = (255, 255, 255)
BODY_DARK = (52, 54, 62)
BODY_LIGHT = (222, 224, 230)


def font(name, size):
    return ImageFont.truetype(f"{FONT_DIR}/{name}", size)


SERIF_B = "DejaVuSerif-Bold.ttf"
SANS_B = "DejaVuSans-Bold.ttf"
SANS = "DejaVuSans.ttf"


def wrap_lines(draw, text, fnt, max_width):
    lines, current = [], ""
    for word in text.split():
        trial = word if not current else f"{current} {word}"
        if draw.textlength(trial, font=fnt) <= max_width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def text_block(draw, x, y, text, fnt, max_width, fill, leading=1.18):
    step = int(fnt.size * leading)
    for line in wrap_lines(draw, text, fnt, max_width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += step
    return y


def draw_flags(draw, x, y):
    # China flag: red field, one large star and four small stars (simplified).
    draw.rectangle([x, y, x + 150, y + 100], fill=(222, 41, 16), outline=WHITE, width=3)
    draw.ellipse([x + 16, y + 14, x + 44, y + 42], fill=(255, 222, 0))
    for dx, dy in ((58, 10), (66, 26), (66, 44), (58, 60)):
        draw.ellipse([x + dx, y + dy, x + dx + 12, y + dy + 12], fill=(255, 222, 0))
    # North Korea flag: white field, blue stripes, red band, red disc (simplified).
    y2 = y + 118
    draw.rectangle([x, y2, x + 150, y2 + 100], fill=WHITE, outline=WHITE, width=3)
    draw.rectangle([x, y2, x + 150, y2 + 16], fill=(2, 79, 154))
    draw.rectangle([x, y2 + 84, x + 150, y2 + 100], fill=(2, 79, 154))
    draw.rectangle([x, y2 + 30, x + 150, y2 + 70], fill=(237, 28, 39))
    draw.ellipse([x + 22, y2 + 32, x + 58, y2 + 68], fill=WHITE)
    draw.ellipse([x + 30, y2 + 40, x + 50, y2 + 60], fill=(237, 28, 39))


def draw_skyline(draw, x, y, width, color):
    heights = (26, 44, 34, 56, 30, 48, 38)
    step = width // len(heights)
    for i, h in enumerate(heights):
        draw.rectangle([x + i * step, y - h, x + i * step + step - 6, y], fill=color)
    draw.arc([x + 6, y - 78, x + width - 30, y - 6], start=200, end=330, fill=RED, width=4)


def draw_chart(draw, x, y, width):
    points = [(0, 30), (30, 24), (60, 27), (90, 16), (120, 19), (150, 8), (180, 12)]
    pts = [(x + dx, y + dy) for dx, dy in points]
    draw.line(pts, fill=TEAL, width=4)
    for px, py in pts[::3]:
        draw.ellipse([px - 4, py - 4, px + 4, py + 4], fill=TEAL)


def draw_cross(draw, x, y, color):
    draw.rectangle([x + 14, y, x + 30, y + 44], fill=color)
    draw.rectangle([x, y + 14, x + 44, y + 30], fill=color)


def draw_board(draw, x, y, cell=13):
    for r in range(4):
        for c in range(4):
            fill = WHITE if (r + c) % 2 == 0 else (70, 74, 88)
            draw.rectangle([x + c * cell, y + r * cell, x + (c + 1) * cell, y + (r + 1) * cell], fill=fill)


def main():
    img = Image.new("RGB", (SIZE, SIZE), PAPER)
    d = ImageDraw.Draw(img)

    # Masthead
    d.rectangle([0, 0, SIZE, 10], fill=RED)
    d.text((SIZE / 2, 28), "THE WORLD IN ONE DAY", font=font(SANS_B, 26), fill=MUTED, anchor="ma")
    d.text((SIZE / 2, 60), "Thursday 3 December 2026", font=font(SERIF_B, 56), fill=INK, anchor="ma")
    d.line([MARGIN, 134, SIZE - MARGIN, 134], fill=INK, width=3)
    d.line([MARGIN, 142, SIZE - MARGIN, 142], fill=INK, width=1)

    # Lead panel: Xi-Kim
    lx, ly, lw, lh = MARGIN, 158, SIZE - 2 * MARGIN, 292
    d.rounded_rectangle([lx, ly, lx + lw, ly + lh], radius=18, fill=NAVY)
    d.rectangle([lx, ly, lx + lw, ly + 12], fill=RED)
    d.text((lx + 34, ly + 30), "BEIJING  •  SEOUL", font=font(SANS_B, 24), fill=GOLD_LIGHT)
    d.text((lx + 34, ly + 66), "XI–KIM TIES DEEPEN", font=font(SERIF_B, 50), fill=WHITE)
    text_block(d, lx + 34, ly + 148, "Kim's state visit consolidates strategic ties, Seoul says.",
               font(SANS, 31), 560, WHITE)
    d.text((lx + 34, ly + 240), "No sign Beijing accepts North's nuclear status",
           font=font(SANS_B, 24), fill=GOLD_LIGHT)
    draw_flags(d, lx + lw - 196, ly + 36)

    # Three story cards
    cards = [
        ("RIYADH", RED, "Missile debris hits tower",
         "Coalition downs Houthi missile.", "skyline"),
        ("SEOUL", GOLD, "Ex-first lady loses appeal",
         "Court upholds Kim Keon Hee's 5-year term.", None),
        ("MARKETS", TEAL, "Asia rally reaches day 6",
         "Fed hike odds 91%; Nvidia weighs.", "chart"),
    ]
    cy, ch, gap = 474, 240, 22
    cw = (SIZE - 2 * MARGIN - 2 * gap) // 3
    for i, (place, color, head, body, art) in enumerate(cards):
        x = MARGIN + i * (cw + gap)
        d.rounded_rectangle([x, cy, x + cw, cy + ch], radius=16, fill=CARD_BG, outline=CARD_EDGE, width=2)
        d.rectangle([x, cy, x + cw, cy + 12], fill=color)
        d.text((x + 22, cy + 26), place, font=font(SANS_B, 22), fill=color)
        y = text_block(d, x + 22, cy + 58, head, font(SERIF_B, 32), cw - 44, INK, leading=1.12)
        y = text_block(d, x + 22, y + 6, body, font(SANS, 24), cw - 44, BODY_DARK, leading=1.2)
        if art == "skyline" and y + 64 < cy + ch:
            draw_skyline(d, x + 24, cy + ch - 18, cw - 48, (176, 178, 188))
        elif art == "chart" and y + 44 < cy + ch:
            draw_chart(d, x + 26, y + 8, cw - 52)

    # Bottom row
    by, bh = 734, 158
    bw = (SIZE - 2 * MARGIN - gap) // 2
    panels = [
        ("MYANMAR  •  REUTERS REPORT", "Hospitals under fire",
         "144 strikes on schools & hospitals.", "cross"),
        ("GENEVA  •  WORLD CHESS", "Game 8 today",
         "Sindarov leads Gukesh 4.5–2.5.", "board"),
    ]
    for i, (kicker, head, body, art) in enumerate(panels):
        x = MARGIN + i * (bw + gap)
        d.rounded_rectangle([x, by, x + bw, by + bh], radius=16, fill=DARK)
        d.text((x + 24, by + 18), kicker, font=font(SANS_B, 20), fill=GOLD_LIGHT)
        d.text((x + 24, by + 46), head, font=font(SERIF_B, 36), fill=WHITE)
        text_block(d, x + 24, by + 100, body, font(SANS, 24), bw - 110, BODY_LIGHT)
        if art == "cross":
            draw_cross(d, x + bw - 56, by + 102, RED)
        elif art == "board":
            draw_board(d, x + bw - 76, by + 48)

    # Footer
    d.line([MARGIN, 912, SIZE - MARGIN, 912], fill=INK, width=2)
    d.text((SIZE / 2, 926), "Also today: Hasina delays return to Bangladesh",
           font=font(SANS_B, 26), fill=INK, anchor="ma")
    d.text((SIZE / 2, 962), "Abu Dhabi Grand Prix finale weekend opens",
           font=font(SANS, 24), fill=MUTED, anchor="ma")

    out = Path(__file__).resolve().parent / "assets" / "entry.png"
    out.parent.mkdir(parents=True, exist_ok=True)
    img.save(out, "PNG", optimize=True)
    print(out, out.stat().st_size)


if __name__ == "__main__":
    main()
