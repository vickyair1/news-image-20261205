#!/usr/bin/env python3
"""Render the Saturday 5 December 2026 broadsheet.

Layout, top to bottom: navy masthead with the date and a deck
naming the day; a six-cell numbers strip; three lead stories
with tall illustrated panels; a 4x3 grid of smaller pictured
stories; a pinned world map beside sixteen one-line stories;
a red DATE CHECK fence for earlier news. Deterministic: no
clock, no randomness, no network.
"""
import math
import sys

from PIL import Image, ImageDraw, ImageFont

import data

W = H = 1024
PAPER = (251, 247, 236)
INK = (17, 17, 19)
RED = (170, 22, 42)
NAVY = (15, 33, 61)
BLUE = (28, 78, 138)
GREY = (104, 104, 104)
GOLD = (214, 176, 56)
CREAM = (247, 239, 219)
WHITE = (255, 255, 255)
GREEN = (21, 126, 72)
ORANGE = (241, 129, 39)
SKY = (198, 224, 239)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS_I = "/usr/share/fonts/truetype/liberation/LiberationSans-Italic.ttf"

CHIP_COLOUR = {"OFFICIAL": NAVY, "CONFIRMED": GREEN, "REPORTED": (197, 115, 27), "CLAIM": RED}


def font(path, size):
    return ImageFont.truetype(path, size)


def lines_for(d, text, fnt, width, limit, tag):
    words = text.split()
    rows, row = [], ""
    for word in words:
        cand = word if row == "" else row + " " + word
        if d.textlength(cand, font=fnt) <= width:
            row = cand
        else:
            rows.append(row)
            row = word
    if row:
        rows.append(row)
    if len(rows) > limit:
        raise SystemExit(f"OVERFLOW {tag}: {len(rows)}>{limit} '{text[:60]}'")
    return rows


def draw_rows(d, rows, x, y, fnt, colour, step):
    for i, row in enumerate(rows):
        d.text((x, y + i * step), row, font=fnt, fill=colour)
    return y + step * len(rows)


def chip(d, x, y, label):
    fnt = font(SANS_B, 9)
    w = int(d.textlength(label, font=fnt)) + 12
    d.rounded_rectangle([x, y, x + w, y + 15], radius=3, fill=CHIP_COLOUR[label])
    d.text((x + 6, y + 3), label, font=fnt, fill=WHITE)
    return w


def number_disc(d, x, y, num, r=12):
    d.ellipse([x, y, x + 2 * r, y + 2 * r], fill=RED, outline=WHITE)
    s = str(num)
    tw = d.textlength(s, font=font(SANS_B, 12))
    d.text((x + r - tw / 2, y + r - 7), s, font=font(SANS_B, 12), fill=WHITE)


def ribbon(d, x_right, y_bottom, label, big=False):
    fnt = font(SANS_B, 16 if big else 11)
    w = int(d.textlength(label, font=fnt)) + 16
    hgt = 27 if big else 19
    d.rectangle([x_right - w, y_bottom - hgt, x_right, y_bottom], fill=RED)
    d.text((x_right - w + 8, y_bottom - hgt + (5 if big else 3)), label, font=fnt, fill=WHITE)


def corner_tag(d, x, y, label):
    fnt = font(SANS_B, 11)
    w = int(d.textlength(label, font=fnt)) + 14
    d.rectangle([x, y, x + w, y + 18], fill=NAVY)
    d.text((x + 7, y + 3), label, font=fnt, fill=WHITE)


def box(d, x0, y0, x1, y1, fill, outline=None):
    d.rectangle([x0, y0, x1, y1], fill=fill, outline=outline)


def oval(d, cx, cy, rx, ry, fill, outline=None):
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=fill, outline=outline)


def flame(d, cx, base_y, tall, wide=11):
    d.polygon([(cx - wide, base_y), (cx, base_y - tall), (cx + wide, base_y)], fill=ORANGE)
    d.polygon([(cx - wide // 2, base_y), (cx, base_y - tall * 3 // 5), (cx + wide // 2, base_y)], fill=(251, 201, 81))


def flag(d, x, top, hgt, stripes, canton=None):
    d.line([x, top, x, top + hgt + 16], fill=INK, width=2)
    band = hgt // len(stripes)
    for i, col in enumerate(stripes):
        box(d, x, top + i * band, x + 30, top + (i + 1) * band, col)
    if canton is not None:
        box(d, x, top, x + 9, top + hgt, canton)


def starburst(d, cx, cy, r, fill):
    pts = []
    for i in range(16):
        ang = i * math.pi / 8
        rr = r if i % 2 == 0 else r // 3
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    d.polygon(pts, fill=fill)


# -------------------------------------------------------------- scenes
def scene_kyiv(d, x, y, w, h):
    box(d, x, y, x + w, y + h, (30, 34, 52))
    oval(d, x + 36, y + 24, 14, 14, CREAM)
    g = y + h - 30
    bx, bw, bh = x + 70, 210, 96
    box(d, bx, g - bh, bx + bw, g, (204, 196, 174))
    box(d, bx - 8, g - bh - 8, bx + bw + 8, g - bh, (88, 82, 68))
    for r in range(3):
        for c in range(7):
            wx, wy = bx + 12 + c * 28, g - bh + 12 + r * 28
            box(d, wx, wy, wx + 19, wy + 19, (50, 52, 58) if (r + c) % 3 else (152, 178, 202))
    flame(d, bx + 52, g - bh - 8, 44, 27)
    flame(d, bx + 158, g - bh - 8, 30, 20)
    for i in range(5):
        oval(d, bx + 60 + i * 32, g - bh - 36 - i * 3, 17, 8, (148, 148, 156))
    d.line([x + 34, y + 12, x + 86, y + 24], fill=(231, 89, 69), width=3)
    starburst(d, x + 96, y + 24, 16, (251, 201, 81))
    starburst(d, x + 96, y + 24, 9, ORANGE)
    box(d, x + 18, g - 66, x + 48, g - 38, (35, 71, 149))
    d.text((x + 25, g - 61), "M", font=font(SANS_B, 16), fill=WHITE)
    d.line([x + 33, g - 38, x + 33, g], fill=WHITE, width=3)
    box(d, x, g, x + w, y + h, (54, 54, 60))
    for i in range(6):
        cx = x + 110 + i * 36
        box(d, cx - 4, g + 13, cx + 4, g + 24, (241, 237, 221))
        oval(d, cx, g + 8, 2, 5, (251, 191, 71))
    corner_tag(d, x + 8, y + h - 26, "KYIV")


def scene_forthood(d, x, y, w, h):
    box(d, x, y, x + w, y + h, (238, 228, 202))
    d.text((x + 14, y + 10), "1961", font=font(SERIF_B, 34), fill=NAVY)
    d.text((x + 16, y + 50), "last military execution", font=font(SANS_B, 10), fill=GREY)
    d.text((x + 16, y + 66), "firing squad: first since 1945", font=font(SANS, 10), fill=GREY)
    g = y + h - 30
    box(d, x, g, x + w, y + h, (150, 138, 108))
    px = x + w - 96
    box(d, px, g - 84, px + 12, g, (96, 74, 48))
    box(d, px - 16, g - 92, px + 28, g - 84, (96, 74, 48))
    for i in range(5):
        sx = x + 22 + i * 26
        oval(d, sx, g - 30, 5, 5, (70, 56, 44))
        box(d, sx - 5, g - 25, sx + 5, g - 2, (52, 58, 78))
        d.line([sx + 5, g - 22, sx + 18, g - 30], fill=INK, width=2)
    flag(d, x + w - 52, y + 10, 20, [(206, 32, 40), WHITE, (206, 32, 40), WHITE, (206, 32, 40)], canton=(35, 55, 110))
    d.text((x + w - 118, g - 116), "1 PM CT", font=font(SANS_B, 13), fill=RED)
    corner_tag(d, x + 8, y + h - 26, "FORT HOOD · SATURDAY")


def scene_pilgrim(d, x, y, w, h):
    box(d, x, y, x + w, y + h, SKY)
    oval(d, x + w - 44, y + 26, 18, 18, (251, 211, 91))
    g = y + h - 30
    sx = x + 150
    box(d, sx, g - 78, sx + 110, g, (240, 236, 220))
    d.polygon([(sx - 10, g - 78), (sx + 120, g - 78), (sx + 55, g - 108)], fill=(170, 130, 84))
    box(d, sx + 46, g - 124, sx + 64, g - 100, (240, 236, 220))
    d.line([sx + 55, g - 138, sx + 55, g - 122], fill=INK, width=3)
    d.line([sx + 48, g - 131, sx + 62, g - 131], fill=INK, width=3)
    box(d, sx + 44, g - 40, sx + 66, g, (110, 84, 54))
    flag(d, x + 22, y + 14, 22, [(251, 211, 60), (29, 79, 159), (206, 32, 40)])
    box(d, x, g, x + w, y + h, (110, 140, 100))
    for i in range(9):
        cx = x + 24 + i * 30
        oval(d, cx, g + 8, 5, 5, (70, 56, 44))
        d.line([cx, g + 13, cx, g + 24], fill=(70, 56, 44), width=2)
    d.text((x + 14, y + 52), "GUANARE", font=font(SANS_B, 13), fill=NAVY)
    corner_tag(d, x + 8, y + h - 26, "COROMOTO")


def scene_bitcoin(d, x, y, w, h):
    box(d, x, y, x + w, y + h, (250, 246, 235))
    cx, cy = x + 48, y + h // 2
    oval(d, cx, cy, 23, 23, (248, 148, 27), outline=(201, 111, 11))
    d.text((cx - 8, cy - 13), "B", font=font(SERIF_B, 24), fill=WHITE)
    pts = [(x + 88, y + 10), (x + 126, y + 20), (x + 156, y + 15), (x + 192, y + 38), (x + w - 16, y + h - 12)]
    d.line(pts, fill=RED, width=4)
    d.polygon([(x + w - 16, y + h - 12), (x + w - 32, y + h - 14), (x + w - 22, y + h - 26)], fill=RED)
    d.line([x + 84, y + h - 8, x + w - 10, y + h - 8], fill=INK, width=2)
    d.text((x + 96, y + 26), "$48k", font=font(SANS_B, 11), fill=GREY)


def scene_papua(d, x, y, w, h):
    box(d, x, y, x + w, y + h, (197, 209, 221))
    d.polygon([(x, y + 36), (x + 52, y + 8), (x + 104, y + 36)], fill=(91, 111, 97))
    d.polygon([(x + 76, y + 36), (x + 142, y + 4), (x + 208, y + 36)], fill=(71, 95, 83))
    d.polygon([(x + 168, y + 36), (x + 214, y + 14), (x + w, y + 36)], fill=(91, 111, 97))
    box(d, x, y + 36, x + w, y + h, (151, 141, 111))
    for tx in (x + 10, x + 52, x + 94, x + 136):
        d.polygon([(tx, y + 54), (tx + 15, y + 40), (tx + 30, y + 54)], fill=(233, 227, 207), outline=(121, 111, 85))
    d.text((x + 30, y + 3), "11,111 DISPLACED", font=font(SANS_B, 9), fill=NAVY)
    d.text((x + w - 86, y + 40), "+1,900", font=font(SANS_B, 12), fill=RED)


def scene_chess(d, x, y, w, h):
    box(d, x, y, x + w, y + h, (239, 233, 215))
    bx, by, sq = x + 62, y + 8, 13
    for r in range(4):
        for c in range(8):
            box(d, bx + c * sq, by + r * sq, bx + (c + 1) * sq, by + (r + 1) * sq,
                (241, 239, 227) if (r + c) % 2 else (121, 91, 61))
    box(d, bx - 3, by - 3, bx + 8 * sq + 3, by + 4 * sq + 3, None, outline=INK)
    kx, ky = x + 22, y + 14
    d.polygon([(kx, ky + 30), (kx + 22, ky + 30), (kx + 18, ky + 12), (kx + 26, ky + 2), (kx + 12, ky), (kx + 4, ky + 12)], fill=(29, 29, 33))
    wx = x + w - 42
    box(d, wx, ky + 22, wx + 20, ky + 30, WHITE, outline=INK)
    d.polygon([(wx + 2, ky + 22), (wx + 10, ky + 4), (wx + 18, ky + 22)], fill=WHITE, outline=INK)
    d.text((x + 14, y + h - 16), "REST DAY", font=font(SANS_B, 10), fill=RED)


def scene_sydney(d, x, y, w, h):
    box(d, x, y, x + w, y + h, (226, 238, 244))
    oval(d, x + 40, y + 22, 15, 15, (248, 148, 27))
    d.arc([x + 66, y + 16, x + 184, y + h + 28], start=180, end=360, fill=(91, 91, 101), width=4)
    d.line([x + 66, y + h - 16, x + 184, y + h - 16], fill=(91, 91, 101), width=3)
    for i in range(5):
        d.line([x + 82 + i * 21, y + 28 + (6 if i in (0, 4) else 0), x + 82 + i * 21, y + h - 16], fill=(91, 91, 101), width=2)
    tx = x + w - 42
    d.rounded_rectangle([tx, y + 8, tx + 20, y + h - 22], radius=9, outline=INK, width=2)
    box(d, tx + 5, y + 22, tx + 15, y + h - 26, (60, 140, 200))
    oval(d, tx + 10, y + h - 14, 13, 13, (60, 140, 200), outline=INK)
    d.text((tx - 52, y + 10), "20sC", font=font(SANS_B, 12), fill=BLUE)


def scene_beirut(d, x, y, w, h):
    box(d, x, y, x + w, y + h, (232, 220, 196))
    g = y + h - 10
    box(d, x, g - 4, x + w, y + h, (120, 110, 96))
    box(d, x + 18, g - 44, x + 120, g, (206, 196, 170))
    box(d, x + 138, g - 34, x + 210, g, (190, 178, 150))
    for i in range(4):
        box(d, x + 28 + i * 24, g - 36, x + 40 + i * 24, g - 24, (90, 100, 120))
    starburst(d, x + 160, g - 22, 18, (251, 201, 81))
    starburst(d, x + 160, g - 22, 10, ORANGE)
    for i in range(3):
        sx = x + 26 + i * 22
        oval(d, sx, g - 14, 4, 4, (70, 56, 44))
        box(d, sx - 4, g - 10, sx + 4, g - 1, (60, 90, 60))
    d.text((x + w - 92, y + 8), "AIRPORT RD", font=font(SANS_B, 9), fill=RED)


def scene_sarov(d, x, y, w, h):
    box(d, x, y, x + w, y + h, (210, 218, 226))
    g = y + h - 10
    box(d, x, g, x + w, y + h, (140, 140, 136))
    box(d, x + 40, g - 34, x + 170, g, (196, 190, 176))
    d.polygon([(x + 32, g - 34), (x + 178, g - 34), (x + 105, g - 52)], fill=(120, 110, 96))
    flame(d, x + 105, g - 48, 22, 12)
    for i in range(3):
        oval(d, x + 112 + i * 6, g - 72 - i * 6, 9 - i, 6, (140, 142, 146))
    oval(d, x + w - 44, y + 24, 16, 16, (251, 211, 91), outline=(180, 140, 40))
    for a in range(3):
        ang = math.radians(90 + a * 120)
        d.polygon([(x + w - 44, y + 24),
                   (x + w - 44 + 13 * math.cos(ang - 0.4), y + 24 + 13 * math.sin(ang - 0.4)),
                   (x + w - 44 + 13 * math.cos(ang + 0.4), y + 24 + 13 * math.sin(ang + 0.4))], fill=INK)
    d.text((x + 34, y + 8), "SAROV", font=font(SANS_B, 11), fill=NAVY)


def scene_gaza(d, x, y, w, h):
    box(d, x, y, x + w, y + h, (151, 169, 189))
    box(d, x, y + h - 16, x + w, y + h, (71, 111, 151))
    for i in range(9):
        rx = x + 14 + i * 26
        d.line([rx, y + 6, rx - 6, y + 22], fill=(221, 233, 246), width=2)
    for tx in (x + 18, x + 84, x + 150):
        ty = y + h - 34
        d.polygon([(tx, ty + 18), (tx + 26, ty), (tx + 52, ty + 18)], fill=(233, 227, 207))
        d.polygon([(tx + 20, ty + 18), (tx + 26, ty + 8), (tx + 32, ty + 18)], fill=(91, 81, 61))
    for i in range(4):
        d.arc([x + 10 + i * 56, y + h - 14, x + 40 + i * 56, y + h - 2], start=180, end=360, fill=(181, 211, 236), width=2)


def scene_gulf(d, x, y, w, h):
    box(d, x, y, x + w, y + h, (22, 42, 72))
    sea = y + h - 20
    box(d, x, sea, x + w, y + h, (29, 83, 129))
    hx, hy = x + 30, sea - 16
    d.polygon([(hx, hy), (hx + 150, hy), (hx + 136, hy + 14), (hx + 12, hy + 14)], fill=(39, 45, 55))
    box(d, hx + 12, hy - 10, hx + 76, hy, (149, 59, 43))
    box(d, hx + 124, hy - 20, hx + 146, hy, WHITE)
    for i in range(3):
        oval(d, x + 190 + i * 24, y + 20, 9, 9, GOLD)
        d.line([x + 190 + i * 24, y + 29, x + 190 + i * 24, y + 40], fill=GOLD, width=2)
    d.line([x + 20, y + 14, x + 160, y + 14], fill=CREAM, width=2)
    d.text((x + w - 104, y + 34), "HORMUZ SHUT", font=font(SANS_B, 10), fill=(255, 170, 160))


def scene_cricket(d, x, y, w, h):
    box(d, x, y, x + w, y + h, (196, 222, 238))
    g = y + h - 12
    box(d, x, g, x + w, y + h, (70, 140, 80))
    for i in range(3):
        sx = x + 92 + i * 12
        box(d, sx, g - 26, sx + 4, g, GOLD)
    d.line([x + 40, g - 30, x + 58, g - 4], fill=(150, 110, 60), width=5)
    oval(d, x + 66, g - 34, 6, 6, (206, 32, 40))
    d.text((x + 140, y + 10), "204/5", font=font(SERIF_B, 18), fill=NAVY)
    d.text((x + 142, y + 32), "chase v Punjab", font=font(SANS_B, 8), fill=GREY)
    d.text((x + 34, y + 8), "NAGPUR", font=font(SANS_B, 10), fill=RED)


def scene_delhi(d, x, y, w, h):
    box(d, x, y, x + w, y + h, (238, 232, 214))
    g = y + h - 10
    box(d, x + 20, g - 30, x + 180, g, (222, 210, 182))
    oval(d, x + 100, g - 38, 26, 12, (170, 150, 115))
    for i in range(6):
        box(d, x + 30 + i * 26, g - 24, x + 38 + i * 26, g - 4, (170, 150, 115))
    flag(d, x + w - 52, y + 8, 20, [(247, 148, 27), WHITE, (21, 126, 72)])
    d.text((x + w - 150, g - 26), "33%", font=font(SERIF_B, 20), fill=RED)


def scene_huang(d, x, y, w, h):
    box(d, x, y, x + w, y + h, (230, 220, 198))
    box(d, x + 14, y + 8, x + w - 14, y + 28, (110, 84, 54))
    for i in range(7):
        oval(d, x + 36 + i * 30, y + 18, 7, 7, (70, 56, 44))
    cx = x + 110
    oval(d, cx, y + 44, 8, 8, (70, 56, 44))
    d.polygon([(cx - 13, y + h - 4), (cx, y + 50), (cx + 13, y + h - 4)], fill=(52, 58, 78))
    gx, gy = x + w - 112, y + 34
    box(d, gx, gy, gx + 40, gy + 20, (28, 60, 40), outline=GOLD)
    d.text((gx + 6, gy + 3), "GPU", font=font(SANS_B, 11), fill=(140, 230, 160))
    box(d, x + 14, y + 36, x + 96, y + 56, None, outline=RED)
    d.text((x + 21, y + 40), "SMUGGLED", font=font(SANS_B, 10), fill=RED)


def scene_horn(d, x, y, w, h):
    box(d, x, y, x + w, y + h, (232, 214, 178))
    g = y + h - 10
    box(d, x, g, x + w, y + h, (190, 150, 96))
    oval(d, x + 46, y + 20, 16, 16, (248, 148, 27))
    for i in range(4):
        tx = x + 90 + i * 36
        d.polygon([(tx, g - 2), (tx + 16, g - 20), (tx + 32, g - 2)], fill=(233, 227, 207), outline=(121, 111, 85))
    flag(d, x + w - 46, y + 8, 20, [(30, 100, 180)])
    d.text((x + w - 42, y + 12), "UN", font=font(SANS_B, 9), fill=WHITE)
    d.text((x + 14, y + 40), "$2.8BN", font=font(SERIF_B, 16), fill=NAVY)


SCENES = {
    "kyivnight": scene_kyiv, "forthood": scene_forthood, "pilgrim": scene_pilgrim,
    "btcsat": scene_bitcoin, "papuasat": scene_papua, "chessrest": scene_chess,
    "sydneycool": scene_sydney, "beirut": scene_beirut, "sarov": scene_sarov,
    "gazastorm": scene_gaza, "gulfchannel": scene_gulf,
    "cricketfinal": scene_cricket, "delhi": scene_delhi, "huang": scene_huang,
    "hornappeal": scene_horn,
}

LAND = [
    [(0.02, 0.30), (0.10, 0.16), (0.24, 0.12), (0.32, 0.20), (0.30, 0.34), (0.24, 0.44), (0.16, 0.48), (0.08, 0.42), (0.03, 0.36)],
    [(0.20, 0.54), (0.28, 0.54), (0.31, 0.64), (0.27, 0.80), (0.22, 0.86), (0.19, 0.70)],
    [(0.44, 0.24), (0.52, 0.18), (0.58, 0.22), (0.57, 0.32), (0.50, 0.36), (0.45, 0.32)],
    [(0.44, 0.42), (0.56, 0.40), (0.60, 0.50), (0.56, 0.70), (0.50, 0.76), (0.45, 0.60)],
    [(0.58, 0.18), (0.78, 0.12), (0.90, 0.22), (0.86, 0.36), (0.74, 0.44), (0.66, 0.52), (0.60, 0.42), (0.58, 0.30)],
    [(0.70, 0.56), (0.82, 0.56), (0.84, 0.62), (0.72, 0.63)],
    [(0.80, 0.68), (0.90, 0.68), (0.91, 0.78), (0.81, 0.79)],
]


def draw_map(d, x, y, w, h):
    box(d, x, y, x + w, y + h, (232, 238, 242), outline=INK)
    d.text((x + 8, y + 5), "WHERE IT HAPPENED — PINS 1–15", font=font(SANS_B, 10), fill=INK)
    mx, my, mw, mh = x + 8, y + 22, w - 16, h - 42
    for poly in LAND:
        pts = [(mx + fx * mw, my + fy * mh) for fx, fy in poly]
        d.polygon(pts, fill=(196, 188, 164), outline=(150, 142, 118))
    for num, (fx, fy) in data.PINS.items():
        px, py = mx + fx * mw, my + fy * mh
        oval(d, px, py, 8, 8, RED, outline=WHITE)
        label = str(num)
        tw = d.textlength(label, font=font(SANS_B, 8))
        d.text((px - tw / 2, py - 5), label, font=font(SANS_B, 8), fill=WHITE)
    d.text((x + 8, y + h - 16), "4 is global markets (no pin).", font=font(SANS_I, 8), fill=GREY)


def lead_story(d, x, y, w, hgt, p):
    SCENES[p["scene"]](d, x, y, w, 168)
    number_disc(d, x + 7, y + 7, p["num"])
    ribbon(d, x + w - 7, y + 161, p["badge"], big=True)
    box(d, x, y, x + w, y + 168, None, outline=INK)
    yy = y + 173
    d.text((x, yy), p["kicker"], font=font(SANS_B, 11), fill=RED)
    yy += 15
    head = lines_for(d, p["headline"], font(SERIF_B, 20), w, 2, f"hero{p['num']} head")
    yy = draw_rows(d, head, x, yy, font(SERIF_B, 20), INK, 22) + 3
    body = lines_for(d, p["body"], font(SANS, 11), w, 2, f"hero{p['num']} body")
    yy = draw_rows(d, body, x, yy, font(SANS, 11), INK, 13) + 3
    d.text((x, yy), "WHY IT MATTERS", font=font(SANS_B, 10), fill=RED)
    wx = x + d.textlength("WHY IT MATTERS  ", font=font(SANS_B, 10))
    why = lines_for(d, p["why"], font(SANS, 10), x + w - wx, 1, f"hero{p['num']} why")
    d.text((wx, yy), why[0], font=font(SANS, 10), fill=INK)
    fy = y + hgt - 14
    d.text((x, fy), p["source"], font=font(SANS, 9), fill=GREY)
    cw = int(d.textlength(p["chip"], font=font(SANS_B, 9))) + 12
    chip(d, x + w - cw, fy - 2, p["chip"])


def small_story(d, x, y, w, hgt, p):
    SCENES[p["scene"]](d, x, y, w, 60)
    number_disc(d, x + 5, y + 5, p["num"], r=11)
    ribbon(d, x + w - 5, y + 55, p["label"])
    box(d, x, y, x + w, y + 60, None, outline=INK)
    yy = y + 63
    kick = lines_for(d, p["kicker"], font(SANS_B, 8), w, 1, f"card{p['num']} kick")
    yy = draw_rows(d, kick, x, yy, font(SANS_B, 8), RED, 10) + 1
    head = lines_for(d, p["headline"], font(SERIF_B, 13), w, 2, f"card{p['num']} head")
    yy = draw_rows(d, head, x, yy, font(SERIF_B, 13), INK, 13) + 2
    body = lines_for(d, p["body"], font(SANS, 10), w, 2, f"card{p['num']} body")
    draw_rows(d, body, x, yy, font(SANS, 10), INK, 10)
    fy = y + hgt - 12
    src = lines_for(d, p["source"], font(SANS, 8), w - 80, 1, f"card{p['num']} src")
    d.text((x, fy + 1), src[0], font=font(SANS, 8), fill=GREY)
    cw = int(d.textlength(p["chip"], font=font(SANS_B, 9))) + 12
    chip(d, x + w - cw, fy - 2, p["chip"])


def render(out):
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    box(d, 4, 4, W - 5, H - 5, None, outline=INK)

    box(d, 8, 8, 1016, 94, NAVY)
    d.text((18, 12), "THE WORLD IN ONE DAY", font=font(SANS_B, 12), fill=GOLD)
    meta1 = "31 SOURCED STORIES · 15 DRAWN · 6 CONTINENTS"
    meta2 = "SOURCES ON EVERY STORY · TIMES UTC"
    d.text((1016 - 10 - d.textlength(meta1, font=font(SANS_B, 10)), 12), meta1, font=font(SANS_B, 10), fill=WHITE)
    d.text((1016 - 10 - d.textlength(meta2, font=font(SANS, 9)), 26), meta2, font=font(SANS, 9), fill=CREAM)
    d.text((18, 26), "Saturday 5 December 2026", font=font(SERIF_B, 42), fill=WHITE)
    dl = lines_for(d, data.DECK, font(SANS_B, 12), 990, 1, "deck")
    d.text((18, 76), dl[0], font=font(SANS_B, 12), fill=GOLD)

    by = 98
    box(d, 8, by, 1016, by + 54, NAVY)
    d.text((16, by + 8), "SATURDAY", font=font(SANS_B, 12), fill=GOLD)
    d.text((16, by + 24), "IN NUMBERS", font=font(SANS_B, 12), fill=WHITE)
    cell = (1016 - 118) / 6
    for i, (num, label) in enumerate(data.NUMBERS):
        cx = 118 + i * cell
        size = 28 if len(num) <= 5 else 22
        nw = d.textlength(num, font=font(SERIF_B, size))
        d.text((cx + (cell - nw) / 2, by + 3), num, font=font(SERIF_B, size), fill=WHITE)
        lw = d.textlength(label, font=font(SANS, 8))
        d.text((cx + (cell - lw) / 2, by + 39), label, font=font(SANS, 8), fill=CREAM)
        if i:
            d.line([cx, by + 6, cx, by + 48], fill=(70, 90, 130), width=1)
    by += 58

    hy, hh = by, 288
    for i, p in enumerate(data.HEROES):
        lead_story(d, 8 + i * 338, hy, 328, hh, p)
    d.line([8, hy + hh + 4, 1016, hy + hh + 4], fill=INK, width=1)

    cy = hy + hh + 6
    ch = 138
    for r in range(3):
        for c in range(4):
            small_story(d, 8 + c * 253, cy + r * (ch + 5), 245, ch, data.CARDS[r * 4 + c])
    by = cy + 3 * ch + 10

    draw_map(d, 8, by, 300, 88)
    ax = 318
    d.text((ax, by), "ALSO ON SATURDAY — STORIES 16–31", font=font(SANS_B, 11), fill=INK)
    d.text((1016 - d.textlength("every item names its source", font=font(SANS_I, 9)), by + 2),
           "every item names its source", font=font(SANS_I, 9), fill=GREY)
    d.line([ax, by + 16, 1016, by + 16], fill=RED, width=1)
    colw = 344
    for ci in range(2):
        cx = ax + ci * (colw + 10)
        for ri in range(8):
            idx = ci * 8 + ri
            if idx >= len(data.ALSO):
                break
            num, text, src = data.ALSO[idx]
            yy = by + 20 + ri * 10
            d.text((cx, yy), str(num), font=font(SANS_B, 8), fill=RED)
            full = f"{text} ({src})"
            rows = lines_for(d, full, font(SANS, 8), colw - 24, 1, f"also{num}")
            d.text((cx + 24, yy), rows[0], font=font(SANS, 8), fill=INK)

    fy = by + 92
    assert fy + 48 <= 1018, f"page overflow fy={fy}"
    box(d, 8, fy, 1016, fy + 48, (250, 240, 238), outline=RED)
    box(d, 8, fy, 84, fy + 48, RED)
    d.text((16, fy + 6), "DATE", font=font(SANS_B, 10), fill=WHITE)
    d.text((16, fy + 20), "CHECK", font=font(SANS_B, 10), fill=WHITE)
    dcl = lines_for(d, data.DATE_CHECK, font(SANS, 9), 920, 2, "datecheck")
    draw_rows(d, dcl, 92, fy + 4, font(SANS, 9), INK, 11)
    fl = lines_for(d, data.FOOTER, font(SANS, 8), 920, 2, "footer")
    draw_rows(d, fl, 92, fy + 28, font(SANS, 8), GREY, 10)

    img.save(out, "PNG")
    print(f"wrote {out}")


if __name__ == "__main__":
    render(sys.argv[1] if len(sys.argv) > 1 else "entry.png")
