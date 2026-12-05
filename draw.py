# Deterministic front-page renderer: same data in, same PNG bytes out.
# Pure PIL vector scenes (no photos, no randomness, no timestamps).
from PIL import Image, ImageDraw, ImageFont

import data as D

W = H = 1024
NAVY = (13, 33, 64)
GOLD = (201, 162, 39)
CREAM = (250, 246, 236)
INK = (26, 26, 26)
RED = (178, 34, 34)
GREEN = (22, 101, 52)
GREY = (90, 90, 90)
LINE = (180, 172, 150)

SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANSB = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def chip(draw, x, y, label):
    f = font(SANSB, 10)
    w = int(draw.textlength(label, font=f)) + 12
    draw.rounded_rectangle([x - w, y, x, y + 16], 4, fill=GREEN)
    draw.text((x - w / 2, y + 8), label, font=f, fill=(255, 255, 255), anchor="mm")
    return w


def badge(draw, box, label):
    f = font(SANSB, 12)
    w = int(draw.textlength(label, font=f)) + 14
    x1 = box[2] - 6
    draw.rounded_rectangle([x1 - w, box[1] + 6, x1, box[1] + 26], 4, fill=RED)
    draw.text((x1 - w / 2, box[1] + 16), label, font=f, fill=(255, 255, 255), anchor="mm")


def numdot(draw, box, n):
    cx, cy, r = box[0] + 16, box[1] + 16, 12
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RED, outline=(255, 255, 255), width=2)
    draw.text((cx, cy), str(n), font=font(SANSB, 13), fill=(255, 255, 255), anchor="mm")


# ---- scene painters: each fills `box` with a bold, readable illustration ----
def art_gambia(d, b):
    d.rectangle(b, fill=(247, 197, 84))
    d.rectangle([b[0], b[1] + 34, b[2], b[1] + 48], fill=(206, 17, 38))
    d.rectangle([b[0], b[1] + 48, b[2], b[1] + 62], fill=(12, 27, 100))
    d.rectangle([b[0], b[1] + 62, b[2], b[1] + 76], fill=(58, 117, 196))
    d.rectangle([b[0], b[1] + 76, b[2], b[1] + 90], fill=(255, 255, 255))
    d.rectangle([b[0], b[1] + 90, b[2], b[3]], fill=(0, 122, 61))
    for i in range(5):
        cx = b[0] + 60 + i * 62
        d.ellipse([cx - 13, b[3] - 34, cx + 13, b[3] - 8], fill=(40, 40, 40))
        d.ellipse([cx - 5, b[3] - 44, cx + 5, b[3] - 34], fill=(245, 245, 245))


def art_riyadh(d, b):
    d.rectangle(b, fill=(16, 24, 52))
    for i, h in enumerate((46, 66, 38, 74, 52, 62)):
        x = b[0] + 24 + i * 52
        d.rectangle([x, b[3] - h, x + 34, b[3]], fill=(8, 12, 30))
        for wy in range(b[3] - h + 8, b[3] - 8, 14):
            d.rectangle([x + 6, wy, x + 12, wy + 6], fill=(250, 210, 110))
    d.line([(b[0] + 20, b[3] - 20), (b[2] - 70, b[1] + 26)], fill=(250, 200, 90), width=4)
    sx, sy = b[2] - 62, b[1] + 30
    for a in range(8):
        import math
        d.line([(sx, sy), (sx + 18 * math.cos(a * 0.785), sy + 18 * math.sin(a * 0.785))],
               fill=(255, 220, 120), width=3)
    d.ellipse([sx - 6, sy - 6, sx + 6, sy + 6], fill=(255, 240, 180))


def art_forthood(d, b):
    d.rectangle(b, fill=(238, 230, 210))
    d.rectangle([b[0] + 90, b[1] + 38, b[2] - 90, b[3] - 14], fill=(250, 250, 248), outline=INK, width=2)
    d.polygon([(b[0] + 80, b[1] + 38), (b[2] - 80, b[1] + 38), ((b[0] + b[2]) / 2, b[1] + 12)], fill=(150, 60, 50))
    for i in range(5):
        x = b[0] + 112 + i * 34
        d.rectangle([x, b[1] + 48, x + 12, b[3] - 24], fill=(210, 210, 205), outline=INK)
    d.rectangle([b[2] - 64, b[1] + 10, b[2] - 12, b[1] + 38], fill=(179, 34, 52))
    d.rectangle([b[2] - 64, b[1] + 10, b[2] - 38, b[1] + 24], fill=(60, 59, 110))


def art_f16(d, b):
    d.rectangle(b, fill=(30, 42, 92))
    d.rectangle([b[0], b[3] - 16, b[2], b[3]], fill=(24, 90, 130))
    d.polygon([(b[0] + 30, b[1] + 26), (b[0] + 86, b[1] + 20), (b[0] + 60, b[1] + 36)], fill=(15, 15, 25))
    d.ellipse([b[2] - 44, b[1] + 8, b[2] - 20, b[1] + 32], fill=(250, 214, 110))
    d.rectangle([b[0] + 52, b[3] - 22, b[0] + 84, b[3] - 14], fill=(240, 240, 240))
    d.ellipse([b[0] + 96, b[3] - 20, b[0] + 108, b[3] - 8], outline=(250, 160, 60), width=3)


def art_ukraine(d, b):
    d.rectangle(b, fill=(12, 16, 36))
    d.line([(b[0] + 70, b[3] - 6), (b[0] + 96, b[1] + 8)], fill=(240, 240, 240), width=4)
    d.line([(b[0] + 122, b[3] - 6), (b[0] + 96, b[1] + 8)], fill=(240, 240, 240), width=4)
    d.line([(b[0] + 62, b[1] + 22), (b[0] + 130, b[1] + 22)], fill=(240, 240, 240), width=3)
    d.line([(b[0] + 96, b[1] + 16), (b[0] + 78, b[1] + 34)], fill=(250, 200, 60), width=4)
    d.line([(b[0] + 78, b[1] + 34), (b[0] + 96, b[1] + 34)], fill=(250, 200, 60), width=4)
    d.line([(b[0] + 96, b[1] + 34), (b[0] + 84, b[1] + 48)], fill=(250, 200, 60), width=4)


def art_doha(d, b):
    d.rectangle(b, fill=(245, 224, 178))
    d.rectangle([b[0] + 30, b[1] + 18, b[2] - 30, b[3] - 8], fill=(140, 40, 60))
    for i in range(4):
        x = b[0] + 48 + i * 36
        d.rectangle([x, b[1] + 28, x + 16, b[3] - 18], fill=(250, 246, 236))
    d.ellipse([b[0] + 14, b[1] + 8, b[0] + 34, b[1] + 28], fill=(250, 200, 80))


def art_bitcoin(d, b):
    d.rectangle(b, fill=(250, 246, 236))
    cx, cy = (b[0] + b[2]) / 2, (b[1] + b[3]) / 2
    d.ellipse([cx - 24, cy - 24, cx + 24, cy + 24], fill=(247, 147, 26), outline=INK, width=2)
    d.text((cx, cy), "B", font=font(SERIF, 34), fill=(255, 255, 255), anchor="mm")
    d.line([(b[0] + 14, b[1] + 14), (cx + 30, cy + 22), (b[2] - 14, b[3] - 10)], fill=RED, width=3)


def art_rekodiq(d, b):
    d.rectangle(b, fill=(196, 222, 238))
    d.polygon([(b[0] + 10, b[3] - 8), (b[0] + 70, b[1] + 12), (b[0] + 120, b[3] - 8)], fill=(150, 120, 90))
    d.polygon([(b[0] + 90, b[3] - 8), (b[2] - 16, b[1] + 18), (b[2] - 4, b[3] - 8)], fill=(170, 140, 105))
    d.rectangle([b[2] - 34, b[1] + 8, b[2] - 10, b[1] + 30], fill=RED)
    d.text((b[2] - 22, b[1] + 19), "!", font=font(SANSB, 18), fill=(255, 255, 255), anchor="mm")


def art_spicejet(d, b):
    d.rectangle(b, fill=(200, 226, 244))
    d.rectangle([b[0] + 16, b[1] + 22, b[2] - 30, b[1] + 40], fill=(250, 250, 250), outline=INK, width=2)
    d.polygon([(b[2] - 30, b[1] + 22), (b[2] - 8, b[1] + 31), (b[2] - 30, b[1] + 40)], fill=(250, 250, 250), outline=INK)
    d.rectangle([b[0] + 16, b[1] + 22, b[0] + 44, b[1] + 40], fill=(220, 60, 40))
    for i in range(4):
        x = b[0] + 60 + i * 20
        d.rectangle([x, b[1] + 28, x + 10, b[1] + 34], fill=(90, 140, 180))
    d.rectangle([b[0] + 10, b[3] - 12, b[2] - 10, b[3] - 6], fill=(70, 70, 70))


def art_coromoto(d, b):
    d.rectangle(b, fill=(210, 232, 246))
    d.rectangle([b[0] + 55, b[1] + 24, b[2] - 55, b[3] - 8], fill=(252, 250, 242), outline=INK, width=2)
    d.polygon([(b[0] + 48, b[1] + 24), (b[2] - 48, b[1] + 24), ((b[0] + b[2]) / 2, b[1] + 6)], fill=(150, 90, 60))
    cx = (b[0] + b[2]) / 2
    d.line([(cx, b[1] + 2), (cx, b[1] + 16)], fill=INK, width=3)
    d.line([(cx - 6, b[1] + 8), (cx + 6, b[1] + 8)], fill=INK, width=3)
    d.rectangle([b[0] + 8, b[1] + 8, b[0] + 36, b[1] + 16], fill=(252, 209, 22))
    d.rectangle([b[0] + 8, b[1] + 16, b[0] + 36, b[1] + 24], fill=(0, 56, 147))
    d.rectangle([b[0] + 8, b[1] + 24, b[0] + 36, b[1] + 32], fill=(206, 17, 38))


def art_sydney(d, b):
    d.rectangle(b, fill=(250, 232, 200))
    d.ellipse([b[0] + 18, b[1] + 8, b[0] + 52, b[1] + 42], fill=(250, 170, 40), outline=(220, 120, 20), width=2)
    d.text((b[2] - 40, b[1] + 22), "20sC", font=font(SANSB, 20), fill=RED, anchor="mm")
    d.polygon([(b[0] + 60, b[3] - 8), (b[0] + 110, b[1] + 30), (b[2] - 20, b[3] - 8)], fill=(120, 160, 110))


def art_chess(d, b):
    d.rectangle(b, fill=(250, 246, 236))
    cell = 16
    for r in range(3):
        for c in range(8):
            x, y = b[0] + 30 + c * cell, b[1] + 6 + r * cell
            d.rectangle([x, y, x + cell, y + cell],
                        fill=(60, 60, 60) if (r + c) % 2 else (240, 235, 220), outline=LINE)
    d.text((b[0] + 34, b[3] - 10), "REST DAY", font=font(SANSB, 11), fill=INK, anchor="mm")


def art_papua(d, b):
    d.rectangle(b, fill=(206, 226, 240))
    d.polygon([(b[0] + 8, b[3] - 8), (b[0] + 80, b[1] + 14), (b[0] + 140, b[3] - 8)], fill=(90, 130, 90))
    for i in range(3):
        x = b[0] + 60 + i * 34
        d.rectangle([x, b[3] - 22, x + 24, b[3] - 8], fill=(180, 120, 70))
        d.polygon([(x - 3, b[3] - 22), (x + 27, b[3] - 22), (x + 12, b[3] - 32)], fill=(120, 70, 40))


ART = {"gambia": art_gambia, "riyadh": art_riyadh, "forthood": art_forthood,
       "f16": art_f16, "ukraine": art_ukraine, "doha": art_doha,
       "bitcoin": art_bitcoin, "rekodiq": art_rekodiq, "spicejet": art_spicejet,
       "coromoto": art_coromoto, "sydney": art_sydney, "chess": art_chess,
       "papua": art_papua}


def hero_block(d, x, y, w, h, item):
    d.rectangle([x, y, x + w, y + h], fill=(255, 255, 255), outline=LINE, width=1)
    art_box = [x + 1, y + 1, x + w - 1, y + 118]
    ART[item["art"]](d, art_box)
    numdot(d, art_box, item["n"])
    badge(d, art_box, item["badge"])
    ty = y + 124
    d.text((x + 8, ty), item["region"], font=font(SANSB, 11), fill=RED)
    ty += 15
    for ln in wrap(d, item["head"], font(SERIF, 21), w - 16):
        d.text((x + 8, ty), ln, font=font(SERIF, 21), fill=INK)
        ty += 24
    for ln in wrap(d, item["body"], font(SANS, 12), w - 16):
        d.text((x + 8, ty), ln, font=font(SANS, 12), fill=INK)
        ty += 15
    ty += 2
    for ln in wrap(d, "WHY IT MATTERS  " + item["why"], font(SANS, 10), w - 16)[:2]:
        d.text((x + 8, ty), ln, font=font(SANS, 10), fill=(70, 70, 70))
        ty += 13
    d.text((x + 8, y + h - 18), item["src"], font=font(SANS, 10), fill=GREY)
    chip(d, x + w - 8, y + h - 20, item["chip"])


def card_block(d, x, y, w, h, item):
    d.rectangle([x, y, x + w, y + h], fill=(255, 255, 255), outline=LINE, width=1)
    art_box = [x + 1, y + 1, x + w - 1, y + 54]
    ART[item["art"]](d, art_box)
    numdot(d, art_box, item["n"])
    badge(d, art_box, item["badge"])
    ty = y + 58
    d.text((x + 6, ty), item["region"], font=font(SANSB, 9), fill=RED)
    ty += 12
    for ln in wrap(d, item["head"], font(SERIF, 14), w - 12)[:2]:
        d.text((x + 6, ty), ln, font=font(SERIF, 14), fill=INK)
        ty += 16
    for ln in wrap(d, item["body"], font(SANS, 10), w - 12)[:4]:
        d.text((x + 6, ty), ln, font=font(SANS, 10), fill=INK)
        ty += 12
    d.text((x + 6, y + h - 14), item["src"], font=font(SANS, 8), fill=GREY)
    chip(d, x + w - 6, y + h - 16, item["chip"])


def render(path="entry.png"):
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    m = 12
    # Masthead
    d.rectangle([0, 0, W, 86], fill=NAVY)
    d.text((m, 8), D.MASTHEAD_LEFT, font=font(SANSB, 13), fill=GOLD)
    d.text((W - m, 8), D.MASTHEAD_RIGHT, font=font(SANSB, 11), fill=(255, 255, 255), anchor="ra")
    d.text((W / 2, 52), D.TITLE, font=font(SERIF, 46), fill=(255, 255, 255), anchor="mm")
    d.rectangle([0, 86, W, 108], fill=(24, 48, 88))
    d.text((W / 2, 97), D.DECK, font=font(SANSB, 13), fill=GOLD, anchor="mm")
    # Numbers band
    ny = 112
    d.rectangle([m, ny, W - m, ny + 46], fill=(255, 255, 255), outline=LINE)
    cw = (W - 2 * m) / 6
    for i, (big, sup, small) in enumerate(D.NUMBERS):
        x = m + i * cw
        if i:
            d.line([(x, ny + 6), (x, ny + 40)], fill=LINE)
        d.text((x + cw / 2, ny + 15), big, font=font(SERIF, 20), fill=INK, anchor="mm")
        d.text((x + cw / 2, ny + 35), small, font=font(SANS, 9), fill=GREY, anchor="mm")
        d.text((x + cw - 10, ny + 6), sup, font=font(SANSB, 9), fill=RED)
    # Timeline
    ty = 162
    d.line([(m + 10, ty + 8), (W - m - 10, ty + 8)], fill=RED, width=2)
    tw = (W - 2 * m - 20) / 6
    for i, (t, label) in enumerate(D.TIMELINE):
        x = m + 10 + i * tw + tw / 2
        d.ellipse([x - 4, ty + 4, x + 4, ty + 12], fill=RED)
        d.text((x, ty + 20), t, font=font(SANSB, 10), fill=RED, anchor="mm")
        d.text((x, ty + 32), label, font=font(SANS, 8), fill=INK, anchor="mm")
    # Heroes
    hy, hh = 204, 252
    hw = (W - 2 * m - 16) / 3
    for i, item in enumerate(D.HEROES):
        hero_block(d, m + i * (hw + 8), hy, hw, hh, item)
    # Cards: 5 x 2
    cy, ch = 462, 160
    cwid = (W - 2 * m - 32) / 5
    for i, item in enumerate(D.CARDS):
        r, c = divmod(i, 5)
        card_block(d, m + c * (cwid + 8), cy + r * (ch + 6), cwid, ch, item)
    # Bottom: map + briefs
    by = 794
    d.rectangle([m, by, m + 330, by + 150], fill=(214, 230, 240), outline=LINE)
    d.text((m + 8, by + 6), "THE DAY ON THE MAP \u00b7 PINS 1\u201313", font=font(SANSB, 10), fill=NAVY)
    # crude continent blobs
    blobs = [(30, 40, 120, 90), (90, 95, 150, 145), (150, 35, 210, 80),
             (165, 80, 215, 135), (215, 30, 315, 95), (270, 105, 320, 140)]
    for (x0, y0, x1, y1) in blobs:
        d.ellipse([m + x0, by + y0, m + x1, by + y1], fill=(198, 214, 178), outline=(150, 170, 140))
    for n, (fx, fy) in D.PINS.items():
        px, py = m + 8 + fx * 314, by + 22 + fy * 124
        d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED, outline=(255, 255, 255), width=1)
        d.text((px, py), str(n), font=font(SANSB, 9), fill=(255, 255, 255), anchor="mm")
    bx = m + 342
    d.text((bx, by + 4), "ALSO ON SATURDAY 5 DECEMBER \u2014 22 MORE STORIES \u00b7 ALL SOURCED",
           font=font(SANSB, 11), fill=NAVY)
    for col, briefs in enumerate((D.BRIEFS_LEFT, D.BRIEFS_RIGHT)):
        x = bx + col * 332
        yy = by + 22
        for n, text, src in briefs:
            d.text((x, yy), str(n), font=font(SANSB, 9), fill=RED)
            d.text((x + 20, yy), text, font=font(SANS, 8), fill=INK)
            d.text((x + 322, yy), src, font=font(SANS, 7), fill=GREY, anchor="ra")
            yy += 12
    # Date check + footnote
    dy = 950
    d.rectangle([m, dy, W - m, dy + 24], fill=(255, 255, 255), outline=RED, width=1)
    d.text((W / 2, dy + 12), D.DATE_CHECK, font=font(SANSB, 10), fill=RED, anchor="mm")
    for i, ln in enumerate(wrap(d, D.FOOTNOTE, font(SANS, 9), W - 2 * m - 8)):
        d.text((W / 2, dy + 34 + i * 12), ln, font=font(SANS, 9), fill=GREY, anchor="mm")
    img.save(path, format="PNG")
    return path


if __name__ == "__main__":
    render()
    print("rendered entry.png")
