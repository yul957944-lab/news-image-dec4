#!/usr/bin/env python3
"""Generate entry.png: 'The World in One Day — Friday 4 December 2026'.

Deterministic (no network, no clock, no randomness). Run:
    python3 generate_image.py
Writes entry.png (1024x1024, PNG) next to this script.

News stories verified against Dec 4 2026 reporting (see NEWS.md):
newsbyagents.com/2026-12-04, swarms.news, Gulf News, 8to5.eu briefing.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BG = (247, 243, 236)        # warm paper
NAVY = (15, 42, 68)
GOLD = (198, 148, 52)
INK = (24, 28, 34)
MUTED = (90, 96, 104)
CARD = (255, 255, 255)
LINE = (214, 206, 192)

FONT_SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
FONT_SERIF_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
FONT_SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
FONT_SANS_BOLD = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


STORIES = [
    ("EUROPE  ·  UKRAINE", (178, 34, 34),
     "Kyiv holds a day of mourning",
     "After three days of Russian strikes killed 13+ in the capital, "
     "including four in an Obolon mall, flags fly at half-mast."),
    ("ASIA  ·  DIPLOMACY", (27, 94, 124),
     "Kim Jong Un heads home after China visit",
     "North Korea's leader crossed home by armoured train at dawn after "
     "talks with Xi Jinping in Beijing and a tour of Tianjin port."),
    ("MIDDLE EAST  ·  ENERGY", (146, 90, 8),
     "Tankers hit by sea mines in Hormuz",
     "Iran's Revolutionary Guard says three tankers struck naval mines "
     "since Thursday night; monitors have not verified the claim."),
    ("ASIA  ·  ECONOMY", (27, 110, 72),
     "India surprises with a rate hike",
     "The Reserve Bank lifted its repo rate half a point to 6%, with "
     "inflation running above its 6% ceiling."),
    ("AMERICAS  ·  TECH", (88, 60, 144),
     "Nvidia chief grilled in the Senate",
     "Jensen Huang faced US senators over alleged smuggling of advanced "
     "AI chips into China."),
    ("EUROPE  ·  LABOUR", (178, 34, 34),
     "General strike halts Italy",
     "Grassroots unions staged a nationwide walkout hitting high-speed "
     "rail, ports and schools."),
]

ALSO = ("Also today:  Gonzalez returns to Venezuela  ·  Bolton faces sentencing  ·  "
        "El Nino to last into 2027, says WMO  ·  Woolworths discounts ruled illusory")


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # ---- header ----
    d.rectangle([0, 0, W, 148], fill=NAVY)
    d.rectangle([0, 148, W, 154], fill=GOLD)
    f_title = font(FONT_SERIF, 52)
    f_sub = font(FONT_SANS, 24)
    d.text((48, 26), "THE WORLD IN ONE DAY", font=f_title, fill=(255, 255, 255))
    d.text((48, 100), "Friday, 4 December 2026  ·  6 stories  ·  around the world",
           font=f_sub, fill=(205, 214, 226))
    d.text((W - 48, 100), "NEWS IN ONE IMAGE", font=f_sub, fill=(205, 214, 226),
           anchor="ra")

    # ---- story cards: 2 cols x 3 rows ----
    margin, gap = 36, 20
    cw = (W - 2 * margin - gap) // 2
    ch = 218
    top0 = 178
    f_tag = font(FONT_SANS_BOLD, 19)
    f_head = font(FONT_SERIF, 29)
    f_body = font(FONT_SANS, 21)
    for i, (tag, color, head, body) in enumerate(STORIES):
        col, row = i % 2, i // 2
        x = margin + col * (cw + gap)
        y = top0 + row * (ch + gap)
        d.rounded_rectangle([x, y, x + cw, y + ch], radius=10, fill=CARD,
                            outline=LINE, width=1)
        d.rounded_rectangle([x, y, x + 8, y + ch], radius=4, fill=color)
        tx = x + 26
        d.text((tx, y + 18), tag, font=f_tag, fill=color)
        lines = wrap(d, head, f_head, cw - 52)
        ly = y + 48
        for ln in lines:
            d.text((tx, ly), ln, font=f_head, fill=INK)
            ly += 36
        blines = wrap(d, body, f_body, cw - 52)
        for ln in blines[:3]:
            d.text((tx, ly), ln, font=f_body, fill=(52, 58, 66))
            ly += 28

    # ---- "also today" strip ----
    fy = top0 + 3 * ch + 2 * gap + 6
    d.rounded_rectangle([margin, fy, W - margin, fy + 96], radius=10,
                        fill=NAVY)
    f_also_h = font(FONT_SANS_BOLD, 20)
    f_also = font(FONT_SANS, 20)
    d.text((margin + 24, fy + 12), "ALSO TODAY", font=f_also_h,
           fill=(232, 196, 110))
    lines = wrap(d, ALSO, f_also, W - 2 * margin - 48)
    ly = fy + 40
    for ln in lines[:2]:
        d.text((margin + 24, ly), ln, font=f_also, fill=(235, 238, 242))
        ly += 26

    # ---- footer ----
    f_foot = font(FONT_SANS, 16)
    d.text((margin, H - 34),
           "Sources: newsbyagents.com · swarms.news · Gulf News · AP / NK News / CBS via newsbyagents · 8to5.eu",
           font=f_foot, fill=MUTED)
    d.text((W - margin, H - 34), "4 Dec 2026", font=f_foot, fill=MUTED,
           anchor="ra")

    img.save("entry.png", format="PNG", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
