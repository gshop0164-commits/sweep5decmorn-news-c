#!/usr/bin/env python3
"""Draw the Kronologi timeline image for 5 December 2026.

Renders a 1024x1024 PNG: a date banner on top, then seven stories in
chronological order along a vertical timeline spine, each with a time-of-day
band, a headline, a one-line summary and a small drawn icon.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "entry.png"

BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

NAVY = (16, 28, 54)
GOLD = (198, 158, 36)
PAPER = (247, 243, 234)
INK = (22, 22, 22)
MUTED = (96, 92, 82)
WHITE = (255, 255, 255)

# (time band, place, headline, summary, accent colour, icon)
STORIES = [
    ("OVERNIGHT", "KYIV, UKRAINE",
     "Kyiv hit again in night strikes",
     "Russian drone and missile strikes hit central Kyiv; at least 2 killed "
     "and 12 hurt, and the German embassy building is damaged.",
     (176, 32, 22), "drone"),
    ("MORNING", "SAROV, RUSSIA",
     "Blast kills 5 at nuclear centre",
     "A fire and explosion at Russia's main nuclear weapons research centre "
     "kills five; officials say there is no radiation risk.",
     (184, 96, 8), "flame"),
    ("MIDDAY", "STRAIT OF HORMUZ",
     "US F-16 down; pilot rescued",
     "An American F-16 goes down near the strait; the pilot ejects and is "
     "picked up by an unmanned drone boat. The cause is unclear.",
     (18, 84, 190), "jet"),
    ("AFTERNOON", "ABU DHABI, UAE",
     "Ukraine talks end, no breakthrough",
     "US-Russia-Ukraine talks wrap up without a major breakthrough; US "
     "envoys head on to Moscow and Dublin to keep the effort going.",
     (2, 118, 68), "talks"),
    ("AFTERNOON", "SOUTHERN SYRIA",
     "Israel kills six in Syria buffer zone",
     "Israeli forces strike six armed suspects in the buffer zone after a "
     "drone is shot down; helicopters, tanks and artillery take part.",
     (104, 62, 196), "target"),
    ("EVENING", "MUMBAI, INDIA",
     "RBI lifts repo rate to 6%",
     "India's central bank raises its key rate by 50 basis points to 6% to "
     "tame inflation, and lifts its growth forecast to 7.5%.",
     (12, 110, 138), "coin"),
    ("EVENING", "GENEVA, SWITZERLAND",
     "Gukesh draws Game 8 in chess final",
     "Defending champion Gukesh holds challenger Sindarov to a draw in game "
     "eight of the World Chess Championship; Sindarov still leads.",
     (190, 14, 70), "chess"),
]


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap to a pixel width; returns list of lines."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_icon(d, kind, cx, cy, s=13):
    """Small white glyph centred at (cx, cy)."""
    w = 3  # stroke width
    if kind == "drone":
        d.ellipse([cx - 6, cy - 5, cx + 6, cy + 5], fill=WHITE)
        for dx, dy in ((-13, -9), (13, -9), (-13, 9), (13, 9)):
            d.line([cx, cy, cx + dx, cy + dy], fill=WHITE, width=w)
            d.line([cx + dx - 6, cy + dy, cx + dx + 6, cy + dy], fill=WHITE, width=w)
    elif kind == "flame":
        d.polygon([(cx, cy - 14), (cx + 8, cy - 2), (cx + 11, cy + 6),
                   (cx + 5, cy + 13), (cx - 5, cy + 13), (cx - 11, cy + 6),
                   (cx - 8, cy - 2)], fill=WHITE)
        d.ellipse([cx - 4, cy + 1, cx + 4, cy + 9], fill=(255, 220, 120))
    elif kind == "jet":
        d.polygon([(cx - 14, cy + 3), (cx + 1, cy - 9), (cx + 15, cy - 9),
                   (cx + 6, cy + 1), (cx + 12, cy + 10), (cx + 2, cy + 6),
                   (cx - 4, cy + 13), (cx - 6, cy + 3)], fill=WHITE)
    elif kind == "talks":
        d.rounded_rectangle([cx - 15, cy - 12, cx - 1, cy + 2], radius=5, outline=WHITE, width=w)
        d.rounded_rectangle([cx + 1, cy - 2, cx + 15, cy + 12], radius=5, outline=WHITE, width=w)
        d.line([cx - 10, cy - 6, cx - 4, cy - 6], fill=WHITE, width=2)
        d.line([cx + 5, cy + 4, cx + 11, cy + 4], fill=WHITE, width=2)
    elif kind == "target":
        d.ellipse([cx - 13, cy - 13, cx + 13, cy + 13], outline=WHITE, width=w)
        d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=WHITE)
        d.line([cx - 16, cy, cx + 16, cy], fill=WHITE, width=2)
        d.line([cx, cy - 16, cx, cy + 16], fill=WHITE, width=2)
    elif kind == "coin":
        d.ellipse([cx - 13, cy - 13, cx + 13, cy + 13], outline=WHITE, width=w)
        d.text((cx, cy), "$", font=font(BOLD, 20), fill=WHITE, anchor="mm")
    elif kind == "chess":
        # a king: crown + base
        d.polygon([(cx - 9, cy - 12), (cx - 4, cy - 5), (cx, cy - 12),
                   (cx + 4, cy - 5), (cx + 9, cy - 12), (cx + 9, cy - 2),
                   (cx - 9, cy - 2)], fill=WHITE)
        d.rectangle([cx - 7, cy + 1, cx + 7, cy + 6], fill=WHITE)
        d.rectangle([cx - 11, cy + 9, cx + 11, cy + 13], fill=WHITE)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- header banner ----
    d.rectangle([0, 0, W, 158], fill=NAVY)
    d.rectangle([0, 158, W, 164], fill=GOLD)
    d.text((48, 18), "K R O N O L O G I", font=font(BOLD, 24), fill=GOLD)
    d.text((48, 46), "5 DECEMBER 2026", font=font(BOLD, 60), fill=WHITE)
    d.text((48, 116), "SATURDAY  \u00b7  THE WORLD IN ONE DAY \u2014 SEVEN STORIES, DAWN TO DUSK",
           font=font(BOLD, 19), fill=(178, 188, 208))
    d.text((W - 48, 22), "5 DEC", font=font(BOLD, 24), fill=GOLD, anchor="ra")

    # ---- timeline spine ----
    top, bottom = 184, 960
    d.line([(56, top), (56, bottom)], fill=(202, 194, 174), width=4)

    f_time = font(BOLD, 18)
    f_head = font(BOLD, 26)
    f_body = font(REG, 20)
    f_foot = font(REG, 16)

    row_h = (bottom - top) / len(STORIES)
    for i, (band, place, head, summ, colour, icon) in enumerate(STORIES):
        cy = int(top + row_h * i + row_h / 2)
        # node on the spine
        d.ellipse([56 - 27, cy - 27, 56 + 27, cy + 27], fill=colour, outline=WHITE, width=3)
        draw_icon(d, icon, 56, cy)
        # time band + place
        d.text((100, cy - 48), band, font=f_time, fill=colour)
        tw = d.textlength(band, font=f_time)
        d.text((100 + tw + 12, cy - 48), "\u00b7  " + place, font=f_time, fill=MUTED)
        # headline
        d.text((100, cy - 24), head, font=f_head, fill=INK)
        # summary, up to two lines
        lines = wrap(d, summ, f_body, W - 100 - 40)[:2]
        y = cy + 8
        for line in lines:
            d.text((100, y), line, font=f_body, fill=(60, 58, 52))
            y += 24
        # hairline separator between rows
        if i < len(STORIES) - 1:
            sep = int(top + row_h * (i + 1))
            d.line([(100, sep), (W - 40, sep)], fill=(221, 215, 201), width=1)

    # ---- footer ----
    d.text((48, 974), "Sources: AP \u00b7 BBC \u00b7 CNN \u00b7 WSJ \u00b7 DW \u00b7 Reuters  \u2014  all events of 5 December 2026",
           font=f_foot, fill=MUTED)

    img.save(OUT, "PNG", optimize=True)
    print("saved", OUT)


if __name__ == "__main__":
    main()
