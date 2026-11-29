#!/usr/bin/env python3
"""Draw the 29 November 2026 world-news front page (entry.png).

A newspaper front page: masthead with the date, one lead story, six
picture stories and twenty one-line briefs -- 27 stories from Sunday
29 November 2026, all first reported that day. Drawn from scratch with
Pillow; every glyph is vector text, so it stays legible when the judge
reads it small. Run: python3 draw_front.py  (writes entry.png beside it)
"""

import math

from PIL import Image, ImageDraw, ImageFont

PAGE = (1024, 1024)
EDGE = 20                     # page margin
GAP = 10                      # gap between cards

PAPER = (248, 244, 235)
INK = (16, 16, 16)
SOFT = (58, 55, 48)
FAINT = (96, 92, 84)
RED = (176, 32, 32)
NAVY = (26, 50, 86)
GREEN = (36, 92, 62)
BROWN = (122, 84, 48)
CARD_LINE = (152, 147, 134)
STRIP = (237, 232, 221)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
SERIF_BOLD = FONT_DIR + "DejaVuSerif-Bold.ttf"
SERIF = FONT_DIR + "DejaVuSerif.ttf"
SANS_BOLD = FONT_DIR + "DejaVuSans-Bold.ttf"
SANS = FONT_DIR + "DejaVuSans.ttf"


def face(path, size):
    return ImageFont.truetype(path, size)


def fit_text(draw, text, fnt, width):
    """Greedy wrap of `text` into lines no wider than `width` pixels."""
    words = text.split()
    lines = []
    current = ""
    for word in words:
        trial = word if not current else current + " " + word
        if draw.textlength(trial, font=fnt) <= width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def para(draw, x, y, lines, fnt, fill, step):
    """Draw lines top to bottom; return the y just below the last one."""
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += step
    return y


def hline(draw, x0, x1, y, weight=2, fill=INK):
    draw.line([(x0, y), (x1, y)], fill=fill, width=weight)


def centre(draw, y, text, fnt, fill):
    w = draw.textlength(text, font=fnt)
    draw.text(((PAGE[0] - w) / 2, y), text, font=fnt, fill=fill)


# ------------------------------------------------------------------ pictures
def art_taiwan(d, x, y, w, h):
    """Ballot box under a red atom: Taiwan votes, and votes nuclear back."""
    d.rectangle([x, y, x + w, y + h], fill=(213, 230, 222))
    # atom: nucleus + two tilted orbits, top right
    cx, cy = x + w - 42, y + 36
    d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=RED)
    for rx, ry in ((30, 12), (12, 30)):
        d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], outline=NAVY, width=3)
    # ballot box
    d.rectangle([x + 30, y + 66, x + 108, y + h - 20], fill=NAVY)
    d.rectangle([x + 26, y + 56, x + 112, y + 66], fill=(18, 36, 64))
    d.rectangle([x + 58, y + 58, x + 80, y + 63], fill=PAPER)
    d.polygon([(x + 60, y + 16), (x + 84, y + 16), (x + 78, y + 56), (x + 66, y + 56)],
              fill=(255, 255, 255), outline=(130, 130, 130))
    d.line([(x + 64, y + 28), (x + 80, y + 28)], fill=RED, width=2)
    d.line([(x + 64, y + 38), (x + 80, y + 38)], fill=RED, width=2)
    # green tick across the box front
    d.line([(x + 40, y + h - 44), (x + 54, y + h - 28), (x + 76, y + h - 58)],
           fill=(46, 160, 70), width=6, joint="curve")


def art_spain(d, x, y, w, h):
    """Spanish flag stripes over a ballot box."""
    d.rectangle([x, y, x + w, y + h], fill=(244, 238, 214))
    d.rectangle([x, y, x + w, y + 26], fill=(170, 21, 27))
    d.rectangle([x, y + 26, x + w, y + 52], fill=(241, 191, 0))
    d.rectangle([x, y + 52, x + w, y + 78], fill=(170, 21, 27))
    d.rectangle([x + 34, y + 88, x + 100, y + h - 14], fill=(52, 52, 52))
    d.rectangle([x + 30, y + 80, x + 104, y + 88], fill=(30, 30, 30))
    d.rectangle([x + 60, y + 82, x + 74, y + 86], fill=PAPER)
    d.polygon([(x + 62, y + 56), (x + 80, y + 56), (x + 76, y + 80), (x + 66, y + 80)],
              fill=(255, 255, 255), outline=(130, 130, 130))


def art_tanker(d, x, y, w, h):
    """A tanker on a dark sea, a mine burst above it."""
    d.rectangle([x, y, x + w, y + h], fill=(30, 44, 74))
    d.rectangle([x, y + h - 46, x + w, y + h], fill=(18, 60, 96))
    d.rectangle([x, y + h - 42, x + w, y + h - 38], fill=(70, 140, 180))
    # hull + containers
    d.polygon([(x + 12, y + h - 66), (x + w - 12, y + h - 66),
               (x + w - 22, y + h - 46), (x + 22, y + h - 46)], fill=(40, 40, 44))
    for i, col in enumerate(((198, 90, 40), (70, 130, 90), (190, 160, 60))):
        d.rectangle([x + 26 + i * 30, y + h - 92, x + 52 + i * 30, y + h - 66], fill=col)
    d.rectangle([x + w - 34, y + h - 96, x + w - 14, y + h - 66], fill=(220, 220, 220))
    # burst top left
    bx, by = x + 34, y + 28
    for ang in range(0, 360, 45):
        a = math.radians(ang)
        d.line([(bx + int(10 * math.cos(a)), by + int(10 * math.sin(a))),
                (bx + int(24 * math.cos(a)), by + int(24 * math.sin(a)))],
               fill=(240, 150, 40), width=4)
    d.ellipse([bx - 9, by - 9, bx + 9, by + 9], fill=(250, 200, 80))
    # mines: spiked dots on the water
    for mx, my in ((x + w - 30, y + h - 30), (x + 56, y + h - 26)):
        d.ellipse([mx - 4, my - 4, mx + 4, my + 4], fill=(20, 20, 20))


def art_quake(d, x, y, w, h):
    """Skyline at dusk with a crack and a seismograph strip."""
    d.rectangle([x, y, x + w, y + h], fill=(88, 70, 110))
    d.rectangle([x, y + h - 34, x + w, y + h], fill=(245, 240, 228))
    for bx, bw, bh in ((10, 24, 56), (40, 20, 80), (66, 26, 48), (98, 20, 70)):
        d.rectangle([x + bx, y + h - 34 - bh, x + bx + bw, y + h - 34], fill=(40, 34, 58))
        for wy in range(y + h - 34 - bh + 8, y + h - 40, 12):
            d.rectangle([x + bx + 4, wy, x + bx + 10, wy + 6], fill=(240, 200, 90))
    # crack down the tallest tower
    cx = x + 50
    d.line([(cx, y + h - 114), (cx + 6, y + h - 96), (cx - 4, y + h - 78),
            (cx + 4, y + h - 60), (cx, y + h - 40)], fill=(255, 240, 200), width=3)
    # seismograph zigzag along the bottom strip
    pts = []
    px = x + 8
    py = y + h - 17
    for i in range(14):
        pts.append((px, py + (-9 if i % 2 else 9)))
        px += 9
    d.line(pts, fill=RED, width=2, joint="curve")


def art_riyadh(d, x, y, w, h):
    """Night skyline, an interceptor arc and a burst over the city."""
    d.rectangle([x, y, x + w, y + h], fill=(22, 30, 58))
    for bx, bw, bh in ((8, 20, 50), (34, 16, 72), (56, 24, 42), (86, 18, 64), (110, 14, 36)):
        d.rectangle([x + bx, y + h - bh, x + bx + bw, y + h], fill=(14, 20, 40))
        for wy in range(y + h - bh + 8, y + h - 6, 12):
            d.rectangle([x + bx + 4, wy, x + bx + 10, wy + 6], fill=(240, 200, 90))
    # interceptor arc rising to the burst
    pts = [(x + 12, y + 30), (x + 44, y + 14), (x + 76, y + 12), (x + 106, y + 26)]
    d.line(pts, fill=(255, 255, 255), width=4, joint="curve")
    d.ellipse([x + 100, y + 20, x + 114, y + 34], fill=(255, 220, 90))
    d.ellipse([x + 104, y + 24, x + 110, y + 30], fill=(255, 255, 255))


def art_jerusalem(d, x, y, w, h):
    """A government hall: pediment, columns and a dome."""
    d.rectangle([x, y, x + w, y + h], fill=(238, 224, 196))
    d.polygon([(x + 18, y + 52), (x + 66, y + 22), (x + 114, y + 52)], fill=(176, 148, 108))
    d.ellipse([x + 52, y + 8, x + 80, y + 30], fill=(150, 120, 84))
    d.rectangle([x + 22, y + 52, x + 110, y + 60], fill=(160, 132, 96))
    for cx in (28, 52, 76, 100):
        d.rectangle([x + cx, y + 60, x + cx + 8, y + h - 30], fill=(196, 170, 128))
    d.rectangle([x + 18, y + h - 30, x + 114, y + h - 22], fill=(160, 132, 96))
    d.rectangle([x + 56, y + 84, x + 76, y + h - 30], fill=(90, 66, 44))


def art_kunar(d, x, y, w, h):
    """A schoolhouse with a tilted roof under a dust cloud."""
    d.rectangle([x, y, x + w, y + h], fill=(234, 198, 140))
    # dust cloud top right
    for ox, oy, r in ((92, 26, 18), (108, 36, 14), (78, 38, 12)):
        d.ellipse([x + ox - r, y + oy - r, x + ox + r, y + oy + r], fill=(200, 170, 130))
    d.rectangle([x, y + h - 24, x + w, y + h], fill=(198, 150, 86))
    # school: walls, tilted roof, door, windows
    d.polygon([(x + 16, y + 72), (x + 64, y + 44), (x + 88, y + 60), (x + 112, y + 72)],
              fill=(124, 56, 42))
    d.rectangle([x + 20, y + 72, x + 112, y + h - 24], fill=(241, 229, 206))
    d.rectangle([x + 58, y + 88, x + 74, y + h - 24], fill=(92, 62, 42))
    for wx in (28, 84):
        d.rectangle([x + wx, y + 80, x + wx + 14, y + 94], fill=(72, 112, 142))


# ------------------------------------------------------------------ cards
def story_card(d, x, y, w, h, art, tag, tint, head, body):
    d.rectangle([x, y, x + w, y + h], outline=CARD_LINE, width=1)
    pic_w = 122
    art(d, x, y, pic_w, h)
    tx = x + pic_w + 12
    tw = w - pic_w - 24
    d.text((tx, y + 8), tag, font=face(SANS_BOLD, 14), fill=tint)
    lines = fit_text(d, head, face(SERIF_BOLD, 20), tw)
    yy = para(d, tx, y + 28, lines[:2], face(SERIF_BOLD, 20), INK, 24)
    blines = fit_text(d, body, face(SANS, 15), tw)
    para(d, tx, yy + 4, blines[:2], face(SANS, 15), SOFT, 19)


def main():
    img = Image.new("RGB", PAGE, PAPER)
    d = ImageDraw.Draw(img)
    left, right = EDGE, PAGE[0] - EDGE

    # ---- masthead
    hline(d, left, right, 14, 3)
    centre(d, 26, "THE WORLD IN ONE DAY", face(SERIF_BOLD, 54), INK)
    hline(d, left, right, 98, 1)
    centre(d, 108, "SUNDAY, 29 NOVEMBER 2026", face(SANS_BOLD, 25), RED)
    centre(d, 140, "7 LEADS  ·  27 STORIES  ·  8 REGIONS  —  THE DAY IN ONE PICTURE",
           face(SANS, 16), FAINT)

    # ---- lead story: Taiwan
    ly, lh = 168, 168
    d.rectangle([left, ly, right, ly + lh], outline=CARD_LINE, width=1)
    art_taiwan(d, left, ly, 250, lh)
    tx = left + 250 + 16
    tw = right - tx - 14
    d.text((tx, ly + 10), "TAIPEI  ·  TAIWAN", font=face(SANS_BOLD, 18), fill=RED)
    head = "KMT wins Taiwan's local polls 11–10; voters bring back nuclear power"
    hlines = fit_text(d, head, face(SERIF_BOLD, 30), tw)
    yy = para(d, tx, ly + 36, hlines, face(SERIF_BOLD, 30), INK, 35)
    body = ("Counting ends early Sunday: the KMT takes 11 of 22 mayor "
            "and county posts to the DPP's 10; referendum No. 22 passes 62% yes.")
    blines = fit_text(d, body, face(SANS, 18), tw)
    para(d, tx, yy + 8, blines, face(SANS, 18), SOFT, 24)

    # ---- six picture stories, 2 columns x 3 rows
    cw = (right - left - GAP) // 2
    ch = 132
    gy = ly + lh + GAP
    stories = [
        (art_spain, "MADRID  ·  SPAIN", NAVY,
         "Spain votes today in a snap election",
         "38.7m voters pick 350 Congress seats; polls open 09:00–20:00 CET."),
        (art_tanker, "STRAIT OF HORMUZ", RED,
         "Two tankers explode after hitting mines",
         "Iran's IRGC Navy says two more tankers caught fire near Khasab port."),
        (art_quake, "LOS ANGELES  ·  USA", NAVY,
         "Magnitude 5.0 quake rattles Los Angeles",
         "Tremors felt across the city; smoke rises at Chevron's El Segundo refinery."),
        (art_riyadh, "RIYADH  ·  SAUDI ARABIA", RED,
         "Saudi intercepts Houthi missiles",
         "Defences shoot down missiles the Houthis say targeted Riyadh airport."),
        (art_jerusalem, "JERUSALEM  ·  ISRAEL", BROWN,
         "Netanyahu offers rival first turn as PM",
         "He proposes ex-military chief Eisenkot serve first in a rotation deal."),
        (art_kunar, "KUNAR  ·  AFGHANISTAN", RED,
         "School blast toll rises to 10 dead",
         "110 are hurt, most of them children, in the blast at a depot in Asadabad."),
    ]
    for i, (art, tag, tint, head, body) in enumerate(stories):
        cx = left + (i % 2) * (cw + GAP)
        cy = gy + (i // 2) * (ch + GAP)
        story_card(d, cx, cy, cw, ch, art, tag, tint, head, body)

    # ---- briefs strip: twenty one-liners in two columns
    by = gy + 3 * ch + 2 * GAP + GAP
    d.rectangle([left, by, right, PAGE[1] - EDGE], fill=STRIP, outline=CARD_LINE)
    d.text((left + 14, by + 8), "ALSO TODAY — 20 MORE STORIES",
           font=face(SANS_BOLD, 16), fill=RED)
    briefs_left = [
        "Davis Cup: Spain 2–0 Britain, into final",
        "Chess: Gukesh–Sindarov 2–2; Game 5 today",
        "Myanmar strikes kill 35+ civilians",
        "Brazilians duped into fighting for Russia",
        "Far-right vigilantes inflamed France unrest",
        "Ukraine deep strikes grow across Russia",
        "India: 97 MPs' seats change in delimitation",
        "Pant passes Stokes for most Test sixes",
        "Lahore tops world pollution list, AQI 500+",
        "Pakistan: 4.0 quake near Afghan border",
    ]
    briefs_right = [
        "Pakistan: 7 die in tribal feud gunfight",
        "Sydney: A$24m in deposits vanish, 300 buyers hit",
        "Argentina loses Falklands drilling bid",
        "290,000 Canadians petition to oust US envoy",
        "AI firms hold 'bombshell' crypto findings",
        "Durov: outdated iPhones hacked by a visit",
        "Hera sees DART's stadium-sized crater",
        "Red giant seen devouring its companion",
        "Iowa: no lead in water after plant blast",
        "AI face match jailed her 6 months; she sues",
    ]
    bf = face(SANS, 14)
    col_w = (right - left - 28 - GAP) // 2
    for col, briefs in enumerate((briefs_left, briefs_right)):
        bx = left + 14 + col * (col_w + GAP)
        yy = by + 34
        for item in briefs:
            d.text((bx, yy), "•  " + item, font=bf, fill=SOFT)
            yy += 18
    foot = ("All stories first reported Sunday 29 November 2026  ·  Sources: Taiwan CEC, "
            "Reuters, BBC, NYT, The Hindu, Chess.com  ·  make.fun")
    ff = face(SANS, 12)
    centre(d, PAGE[1] - 16, foot, ff, FAINT)

    img.save("entry.png", optimize=True)
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
