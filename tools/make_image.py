#!/usr/bin/env python3
"""Build entry.png for make.fun news-image-20261204.

Draws a newspaper front page summing up Friday 4 December 2026:
India's Parliament passes the women's reservation bills; the UN seeks
$2.8bn against famine in the Horn of Africa; the UAE quits the Quad on
Sudan; a 5.5 quake hits Turkey; Nepal's flood toll rises to 5,366; and
Gukesh draws game seven of the World Chess Championship.

Build-time tool only: it runs here on my machine, never in the grader.
The graded program is main.py, which copies the PNG this makes.
Run:  python3 tools/make_image.py   (writes entry.png next to main.py)
"""
from PIL import Image, ImageDraw, ImageFont
import os

W, H = 1024, 1024
PAPER = (247, 241, 227)      # warm newsprint
INK = (20, 20, 20)
NAVY = (27, 42, 74)
RED = (179, 38, 30)
WHITE = (255, 255, 255)
GREY = (90, 86, 76)
TEAL = (15, 102, 96)
OCHRE = (176, 116, 28)
SLATE = (70, 90, 110)

FDIR = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(FDIR + name, size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)
SANS_OB = lambda s: font("DejaVuSerif.ttf", s)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap of `text` to lines fitting max_w pixels."""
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


def para(draw, xy, lines, fnt, fill, leading):
    x, y = xy
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def centred(draw, y, text, fnt, fill, cx=W // 2):
    w = draw.textlength(text, font=fnt)
    draw.text((cx - w / 2, y), text, font=fnt, fill=fill)
    return y + fnt.size


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---- frame ------------------------------------------------------------
d.rectangle([14, 14, 1009, 1009], outline=NAVY, width=4)
d.rectangle([22, 22, 1001, 1001], outline=RED, width=1)

# ---- masthead ---------------------------------------------------------
centred(d, 36, "THE WORLD IN ONE PICTURE", SERIF_B(52), NAVY)
d.line([(40, 108), (984, 108)], fill=RED, width=5)
centred(d, 122, "FRIDAY, 4 DECEMBER 2026", SANS_B(40), RED)
d.line([(40, 176), (984, 176)], fill=NAVY, width=2)


def panel(x, y, w, h, accent):
    d.rectangle([x, y, x + w, y + h], fill=WHITE, outline=NAVY, width=2)
    d.rectangle([x, y, x + w, y + 8], fill=accent)


def kicker(x, y, text, color):
    d.text((x, y), text, font=SANS_B(20), fill=color)


def headline(x, y, text, max_w, size=27):
    fnt = SANS_B(size)
    lines = wrap(d, text, fnt, max_w)[:2]
    return para(d, (x, y), lines, fnt, NAVY, size + 6)


def deck(x, y, text, max_w, size=19):
    fnt = SANS(size)
    lines = wrap(d, text, fnt, max_w)[:3]
    return para(d, (x, y), lines, fnt, INK, size + 7)


# ---- icons (simple flat pictograms, drawn with PIL primitives) --------
def icon_parliament(cx, cy, s, color):
    # dome + pediment + columns
    d.pieslice([cx - s * 0.42, cy - s * 0.95, cx + s * 0.42, cy - s * 0.1],
               180, 360, fill=color)
    d.polygon([(cx - s * 0.62, cy - s * 0.18), (cx + s * 0.62, cy - s * 0.18),
               (cx, cy - s * 0.48)], fill=color)
    for i in range(-2, 3):
        x0 = cx + i * s * 0.22 - s * 0.05
        d.rectangle([x0, cy - s * 0.14, x0 + s * 0.1, cy + s * 0.5], fill=color)
    d.rectangle([cx - s * 0.68, cy + s * 0.5, cx + s * 0.68, cy + s * 0.62],
                fill=color)


def icon_bowl(cx, cy, s, color):
    # aid bowl with steam
    for i, dx in enumerate((-0.28, 0.0, 0.28)):
        x = cx + dx * s
        d.line([(x, cy - s * 0.55), (x - s * 0.08, cy - s * 0.75),
                (x + s * 0.08, cy - s * 0.95)], fill=color, width=5)
    d.pieslice([cx - s * 0.55, cy - s * 0.35, cx + s * 0.55, cy + s * 0.45],
               0, 180, fill=color)
    d.rectangle([cx - s * 0.68, cy - s * 0.38, cx + s * 0.68, cy - s * 0.26],
                fill=color)


def icon_dunes(cx, cy, s, color):
    d.ellipse([cx + s * 0.18, cy - s * 0.72, cx + s * 0.72, cy - s * 0.18],
              fill=(232, 164, 62))
    d.arc([cx - s * 0.75, cy - s * 0.25, cx + s * 0.75, cy + s * 0.75],
          200, 340, fill=color, width=7)
    d.arc([cx - s * 0.6, cy + s * 0.05, cx + s * 0.9, cy + s * 0.95],
          200, 340, fill=color, width=7)


def icon_quake(cx, cy, s, color):
    pts = [(cx - s * 0.7, cy), (cx - s * 0.45, cy - s * 0.3),
           (cx - s * 0.2, cy + s * 0.28), (cx + s * 0.05, cy - s * 0.42),
           (cx + s * 0.3, cy + s * 0.18), (cx + s * 0.55, cy - s * 0.2),
           (cx + s * 0.7, cy + s * 0.05)]
    d.line(pts, fill=color, width=6, joint="curve")
    d.line([(cx - s * 0.7, cy + s * 0.55), (cx + s * 0.7, cy + s * 0.55)],
           fill=color, width=5)


def icon_flood(cx, cy, s, color):
    d.polygon([(cx - s * 0.7, cy + s * 0.1), (cx - s * 0.25, cy - s * 0.6),
               (cx + s * 0.2, cy + s * 0.1)], fill=color)
    d.polygon([(cx - s * 0.15, cy + s * 0.1), (cx + s * 0.3, cy - s * 0.45),
               (cx + s * 0.75, cy + s * 0.1)], fill=(120, 140, 160))
    for i, yy in enumerate((0.28, 0.48)):
        y = cy + s * yy
        d.arc([cx - s * 0.7, y - s * 0.14, cx - s * 0.1, y + s * 0.14],
              0, 180, fill=TEAL, width=5)
        d.arc([cx - s * 0.05, y - s * 0.14, cx + s * 0.55, y + s * 0.14],
              0, 180, fill=TEAL, width=5)


def icon_chess(cx, cy, s):
    cell = s * 0.24
    x0, y0 = cx - 2 * cell, cy - 2 * cell
    for r in range(4):
        for c in range(4):
            if (r + c) % 2 == 0:
                d.rectangle([x0 + c * cell, y0 + r * cell,
                             x0 + (c + 1) * cell, y0 + (r + 1) * cell],
                            fill=NAVY)
    d.rectangle([x0, y0, x0 + 4 * cell, y0 + 4 * cell], outline=NAVY, width=3)

# ---- lead story: India ------------------------------------------------
LX, LY, LW, LH = 40, 192, 944, 208
panel(LX, LY, LW, LH, RED)
kicker(LX + 22, LY + 22, "INDIA  •  PARLIAMENT", RED)
headline(LX + 22, LY + 52,
         "Parliament passes women's reservation bills", 620, size=40)
deck(LX + 22, LY + 146,
     "Both Houses clear the amendment and delimitation bills, paving "
     "the way for reserved seats for women.",
     620, size=20)
icon_parliament(LX + 800, LY + 108, 130, NAVY)

# ---- grid: four stories ----------------------------------------------
GX, GY, GW, GH, GAP = 40, 416, 466, 200, 12
stories = [
    ("AFRICA  •  UNITED NATIONS", TEAL,
     "UN seeks $2.8bn to fight hunger",
     "Guterres appeals for aid as famine threatens the Horn of Africa.",
     icon_bowl),
    ("SUDAN  •  DIPLOMACY", OCHRE,
     "UAE quits the Quad on Sudan",
     "Abu Dhabi leaves the mediation group, citing differences over "
     "how to end the war.",
     icon_dunes),
    ("TURKEY  •  EARTHQUAKE", SLATE,
     "Quake shakes central Turkey",
     "A magnitude 5.5 tremor strikes Çorum province, disaster "
     "officials say.",
     icon_quake),
    ("NEPAL  •  FLOODS", NAVY,
     "Nepal flood toll rises to 5,366",
     "Thousands missing in August's floods are declared dead, "
     "officials say.",
     icon_flood),
]
for i, (kick, color, head, body, icon) in enumerate(stories):
    x = GX + (i % 2) * (GW + GAP)
    y = GY + (i // 2) * (GH + GAP)
    panel(x, y, GW, GH, color)
    kicker(x + 18, y + 20, kick, color)
    headline(x + 18, y + 48, head, GW - 120, size=26)
    deck(x + 18, y + 118, body, GW - 140, size=18)
    icon(x + GW - 58, y + GH - 46, 56, color)

# ---- chess strip -------------------------------------------------------
CX, CY, CW, CH = 40, 836, 944, 80
panel(CX, CY, CW, CH, NAVY)
icon_chess(CX + 52, CY + 40, 58)
d.text((CX + 108, CY + 12), "CHESS  •  WORLD CHAMPIONSHIP, GENEVA",
       font=SANS_B(18), fill=RED)
d.text((CX + 108, CY + 38),
       "Gukesh draws game seven against Sindarov",
       font=SANS_B(25), fill=NAVY)

# ---- also today --------------------------------------------------------
d.text((40, 930), "ALSO TODAY:", font=SANS_B(17), fill=RED)
d.text((182, 930),
       "Strongest El Niño on record set to peak, UN says  •  Nvidia chief "
       "grilled by US Senate",
       font=SANS(17), fill=INK)
d.text((182, 952), "Gagan Narang to lead India's Olympic body",
       font=SANS(17), fill=INK)

# ---- footer ------------------------------------------------------------
centred(d, 978, "The world's news of Friday, 4 December 2026 — one image.",
        SANS_OB(15), GREY)

img.save(os.path.join(os.path.dirname(os.path.abspath(__file__)), os.pardir,
                       "entry.png"), optimize=True)
print("saved entry.png", img.size)
