#!/usr/bin/env python3
"""Render the cover for 'The World Today - Sunday 29 November 2026'.

Deterministic: fixed layout, fixed colours, no timestamps, no randomness.
Two runs produce byte-identical entry.png.

Run:  python3 build_image.py   (writes entry.png next to this file)
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
CREAM = (246, 241, 227)
RED = (178, 28, 28)
DARK = (24, 24, 24)
NAVY = (18, 38, 66)
WHITE = (255, 255, 255)
GREY = (70, 70, 70)
INK = (30, 30, 30)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap into lines that fit max_w pixels."""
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


def draw_text_block(draw, x, y, lines, fnt, fill, leading):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def tanker(draw, x, y, w, h, hull=(150, 40, 30), deck=(90, 25, 18)):
    """Simple tanker silhouette: hull, deck cabins, funnel, sea."""
    draw.polygon([(x, y + h * 0.55), (x + w, y + h * 0.55),
                  (x + w * 0.92, y + h), (x + w * 0.08, y + h)], fill=hull)
    draw.rectangle([x + w * 0.14, y + h * 0.18, x + w * 0.30, y + h * 0.55],
                   fill=WHITE)
    draw.rectangle([x + w * 0.62, y + h * 0.30, x + w * 0.74, y + h * 0.55],
                   fill=(200, 200, 200))
    draw.rectangle([x + w * 0.78, y + h * 0.12, x + w * 0.88, y + h * 0.55],
                   fill=deck)
    draw.line([(x, y + h + 4), (x + w, y + h + 4)], fill=(60, 120, 160), width=3)


def flame(draw, cx, cy, s, inner=(255, 200, 40), outer=(230, 90, 20)):
    """Stylised flame above (cx, cy) with size s."""
    draw.polygon([(cx - s, cy), (cx - s * 0.55, cy - s * 0.9),
                  (cx - s * 0.15, cy - s * 0.35), (cx + s * 0.25, cy - s * 1.25),
                  (cx + s * 0.55, cy - s * 0.45), (cx + s, cy),
                  (cx + s * 0.45, cy + s * 0.25), (cx - s * 0.45, cy + s * 0.25)],
                 fill=outer)
    draw.polygon([(cx - s * 0.45, cy), (cx - s * 0.2, cy - s * 0.55),
                  (cx + s * 0.15, cy - s * 0.75), (cx + s * 0.45, cy),
                  (cx, cy + s * 0.18)], fill=inner)


def icon_ballot(draw, x, y, s):
    draw.rectangle([x, y + s * 0.35, x + s, y + s * 0.95], fill=(178, 28, 28))
    draw.rectangle([x + s * 0.08, y + s * 0.35, x + s * 0.92, y + s * 0.52],
                   fill=(255, 210, 60))
    draw.rectangle([x + s * 0.36, y + s * 0.02, x + s * 0.64, y + s * 0.42],
                   fill=WHITE, outline=DARK, width=2)
    draw.line([(x + s * 0.15, y + s * 0.12), (x + s * 0.85, y + s * 0.12)],
              fill=DARK, width=4)


def icon_island(draw, x, y, s):
    # Green disc with a bold white check: an election win.
    draw.ellipse([x, y, x + s, y + s], fill=(40, 140, 80))
    draw.line([(x + s * 0.22, y + s * 0.52), (x + s * 0.42, y + s * 0.72),
               (x + s * 0.80, y + s * 0.28)], fill=WHITE, width=9)


def icon_star(draw, x, y, s):
    up = [(x + s * 0.5, y), (x + s * 0.95, y + s * 0.85),
          (x + s * 0.05, y + s * 0.85)]
    dn = [(x + s * 0.5, y + s), (x + s * 0.95, y + s * 0.15),
          (x + s * 0.05, y + s * 0.15)]
    draw.polygon(up, outline=(20, 60, 160), width=4)
    draw.polygon(dn, outline=(20, 60, 160), width=4)


def icon_school(draw, x, y, s):
    draw.polygon([(x, y + s * 0.45), (x + s * 0.5, y + s * 0.05),
                  (x + s, y + s * 0.45)], fill=(150, 40, 30))
    draw.rectangle([x + s * 0.12, y + s * 0.45, x + s * 0.88, y + s * 0.95],
                   fill=(230, 220, 200), outline=DARK, width=2)
    draw.rectangle([x + s * 0.42, y + s * 0.65, x + s * 0.58, y + s * 0.95],
                   fill=DARK)
    draw.polygon([(x + s * 0.5, y + s * 0.18), (x + s * 0.72, y + s * 0.5),
                  (x + s * 0.28, y + s * 0.5)], fill=(255, 200, 40))
    draw.text((x + s * 0.46, y + s * 0.30), "!", font=SANS_B(16),
              fill=DARK)


def icon_quake(draw, x, y, s):
    draw.rectangle([x + s * 0.08, y + s * 0.15, x + s * 0.45, y + s * 0.85],
                   fill=(90, 90, 110))
    draw.rectangle([x + s * 0.55, y + s * 0.35, x + s * 0.92, y + s * 0.85],
                   fill=(120, 120, 135))
    pts = [(x, y + s * 0.95), (x + s * 0.25, y + s * 0.72),
           (x + s * 0.5, y + s * 0.95), (x + s * 0.75, y + s * 0.72),
           (x + s, y + s * 0.95)]
    draw.line(pts, fill=RED, width=4)


def icon_screen(draw, x, y, s):
    draw.rectangle([x, y + s * 0.08, x + s, y + s * 0.72], fill=(30, 60, 100),
                   outline=DARK, width=2)
    draw.line([(x + s * 0.4, y + s * 0.72), (x + s * 0.6, y + s * 0.72),
               (x + s * 0.7, y + s * 0.92), (x + s * 0.3, y + s * 0.92)],
              fill=DARK, width=3)
    draw.polygon([(x + s * 0.5, y + s * 0.18), (x + s * 0.72, y + s * 0.55),
                  (x + s * 0.28, y + s * 0.55)], fill=(255, 200, 40))
    draw.text((x + s * 0.45, y + s * 0.28), "!", font=SANS_B(15), fill=DARK)


def icon_bag(draw, x, y, s):
    draw.polygon([(x + s * 0.15, y + s * 0.3), (x + s * 0.85, y + s * 0.3),
                  (x + s * 0.75, y + s * 0.95), (x + s * 0.25, y + s * 0.95)],
                 fill=(178, 28, 28))
    draw.arc([x + s * 0.3, y, x + s * 0.7, y + s * 0.45], 180, 360,
             fill=DARK, width=4)
    draw.text((x + s * 0.38, y + s * 0.45), "$", font=SANS_B(26), fill=WHITE)


def icon_bitcoin(draw, x, y, s):
    draw.ellipse([x, y, x + s, y + s], fill=(247, 147, 26))
    draw.text((x + s * 0.28, y + s * 0.16), "B", font=SANS_B(44), fill=WHITE)


def icon_rain(draw, x, y, s):
    draw.ellipse([x + s * 0.05, y + s * 0.08, x + s * 0.55, y + s * 0.5],
                 fill=(120, 130, 145))
    draw.ellipse([x + s * 0.4, y + s * 0.02, x + s * 0.95, y + s * 0.5],
                 fill=(90, 100, 120))
    for i, dx in enumerate([0.15, 0.45, 0.75]):
        draw.line([(x + s * dx, y + s * (0.58 + 0.06 * (i % 2))),
                   (x + s * dx, y + s * (0.82 + 0.06 * (i % 2)))],
                  fill=(40, 110, 200), width=4)
    draw.line([(x, y + s * 0.95), (x + s, y + s * 0.95)], fill=(40, 110, 200),
              width=3)


def icon_truck(draw, x, y, s):
    draw.rounded_rectangle([x, y + s * 0.3, x + s * 0.62, y + s * 0.78],
                           radius=4, fill=(200, 200, 200), outline=DARK, width=2)
    draw.rectangle([x + s * 0.62, y + s * 0.45, x + s * 0.92, y + s * 0.78],
                   fill=(178, 28, 28))
    draw.ellipse([x + s * 0.15, y + s * 0.74, x + s * 0.35, y + s * 0.94],
                 fill=DARK)
    draw.ellipse([x + s * 0.68, y + s * 0.74, x + s * 0.88, y + s * 0.94],
                 fill=DARK)
    flame(draw, x + s * 0.31, y + s * 0.22, 10)


# (icon, kicker, headline, sublabel) for the 2-column grid, top to bottom.
GRID = [
    (icon_ballot, "SPAIN VOTES TODAY",
     "Spain votes in general election",
     "38.6m eligible; Sanchez seeks to stay in power"),
    (icon_island, "TAIWAN",
     "DPP gains six local leaderships",
     "KMT holds on to Taipei in local elections"),
    (icon_star, "ISRAEL",
     "Netanyahu offers unity deal",
     "Rival Eisenkot offered first turn as PM"),
    (icon_school, "AFGHANISTAN",
     "Blast near school kills at least 10",
     "110 wounded in Kunar province"),
    (icon_quake, "LOS ANGELES",
     "Magnitude 5 quake shakes LA",
     "40+ aftershocks; LAX landing aborted"),
    (icon_screen, "BRITAIN",
     "Cyberattack hits DWP systems",
     "Pensions and benefits taken offline"),
    (icon_bag, "BLACK FRIDAY",
     "US online spending hits $13.1bn",
     "Record day, up 11% on last year"),
    (icon_bitcoin, "CRYPTO",
     "Bitcoin below $60,000 again",
     "Trump-backed token halves; record ETF outflows"),
    (icon_rain, "ECUADOR",
     "El Nino floods kill at least 34",
     "About 47,000 people affected"),
    (icon_truck, "CAIRO",
     "Tanker crash fire kills at least 31",
     "Blaze on the Cairo ring road"),
]


def main():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)

    # --- Masthead -------------------------------------------------------
    d.rectangle([0, 0, W, 98], fill=RED)
    d.text((W // 2, 50), "THE WORLD TODAY", font=SERIF_B(58), fill=WHITE,
           anchor="mm")
    d.line([(0, 98), (W, 98)], fill=DARK, width=3)

    # --- Date: huge and unmistakable ------------------------------------
    d.text((W // 2, 138), "SUNDAY 29 NOVEMBER 2026", font=SANS_B(46),
           fill=DARK, anchor="mm")
    d.line([(40, 172), (W - 40, 172)], fill=RED, width=4)

    # --- Lead story: Hormuz ---------------------------------------------
    d.rectangle([28, 188, W - 28, 402], fill=NAVY)
    d.rectangle([28, 188, W - 28, 402], outline=RED, width=3)
    # pictorial: tanker on fire at sea, left side
    tanker(d, 48, 258, 224, 86)
    flame(d, 232, 258, 30)
    d.line([(40, 352), (292, 352)], fill=(60, 120, 160), width=4)
    d.line([(40, 364), (292, 364)], fill=(60, 120, 160), width=3)
    d.text((300, 208), "LEAD  |  THE GULF", font=SANS_B(22), fill=(255, 200, 60))
    head = wrap(d, "HORMUZ \u201cWILL REMAIN CLOSED\u201d", SANS_B(40), 660)
    draw_text_block(d, 300, 240, head, SANS_B(40), WHITE, 48)
    sub = wrap(d, "Iran army chief: strait shut until demands met. "
                  "Tanker ablaze; fighting goes on in Yemen.",
               SANS(22), 660)
    draw_text_block(d, 300, 240 + 48 * len(head) + 6, sub, SANS(22),
                    (220, 225, 235), 28)

    # --- Grid: 2 columns x 5 rows ---------------------------------------
    gx, gy = 28, 418
    cw, ch = 474, 100
    gap_x, gap_y = 20, 8
    for i, (icon, kicker, head_text, sub_text) in enumerate(GRID):
        col, row = i % 2, i // 2
        x = gx + col * (cw + gap_x)
        y = gy + row * (ch + gap_y)
        d.rectangle([x, y, x + cw, y + ch], fill=WHITE, outline=(200, 190, 170),
                    width=2)
        icon(d, x + 12, y + 14, 72)
        tx = x + 98
        d.text((tx, y + 10), kicker, font=SANS_B(15), fill=RED)
        d.text((tx, y + 30), head_text, font=SANS_B(20), fill=INK)
        subs = wrap(d, sub_text, SANS(16), cw - 110)
        draw_text_block(d, tx, y + 56, subs[:2], SANS(16), GREY, 20)

    # --- Bottom strip: OPEC+ meets today, no decision yet ---------------
    by = 418 + 5 * 100 + 4 * 8  # 950
    d.rectangle([28, by, W - 28, by + 52], fill=RED)
    d.text((W // 2, by + 26),
           "OPEC+ MEETS TODAY ON 2027 QUOTAS \u2014 NO DECISION YET",
           font=SANS_B(22), fill=WHITE, anchor="mm")

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, format="PNG")
    print("wrote", out)


if __name__ == "__main__":
    main()
