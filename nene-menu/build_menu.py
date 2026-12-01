"""Compose the 捏捏 menu pages + single tape-collage cards.

usage: python3 build_menu.py [out_dir]
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFont

from motifs import MENU
from tape import paper, place

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), "output")
os.makedirs(os.path.join(OUT, "cards"), exist_ok=True)

ZH = "/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc"
MONO = "/usr/share/fonts/truetype/freefont/FreeMono.ttf"
MONOB = "/usr/share/fonts/truetype/freefont/FreeMonoBold.ttf"
TITLE = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
INK = (52, 48, 46)
SOFT = (96, 90, 86)
BLUE = (72, 104, 160)


def f(path, size):
    return ImageFont.truetype(path, size)


def ctext(d, cx, y, text, font, fill, **kw):
    w = d.textlength(text, font=font)
    d.text((cx - w / 2, y), text, font=font, fill=fill, **kw)


W, H = 1600, 2240
PAGES = {1: ("甜品蛋糕", "CAKES & SWEETS"), 2: ("烘焙·小食", "BAKES & BITES")}

motifs = {}
for key, fn, *_ in MENU:
    motifs[key] = fn()
    motifs[key].save(os.path.join(OUT, "cards", f"{key}_motif.png"))

num = 0
for page_no, (zh_sec, en_sec) in PAGES.items():
    pg = paper(W, H, seed=100 + page_no).convert("RGBA")
    d = ImageDraw.Draw(pg)
    ctext(d, W / 2, 70, "nie nie", f(MONOB, 34), INK)
    ctext(d, W / 2, 106, "SQUISHY  BAKERY  &  CAFÉ", f(MONO, 15), SOFT)
    ctext(d, W / 2, 140, "Nie Nie Squishy Bakery", f(TITLE, 84), INK)
    d.line([(330, 252), (1270, 252)], fill=INK, width=3)
    d.line([(330, 262), (1270, 262)], fill=INK, width=1)
    ctext(d, W / 2, 292, "捏 捏 甜 品 屋  ·  " + zh_sec, f(ZH, 30), INK)
    ctext(d, W / 2, 336, en_sec, f(MONO, 18), SOFT)

    items = [m for m in MENU if m[5] == page_no]
    col_x = [110, 870]
    row_y0, row_h = 420, 445
    for i, (key, fn, zh, en, notes, _) in enumerate(items):
        num += 1
        x, y = col_x[i % 2], row_y0 + (i // 2) * row_h
        # number pill (like the price tag on a bakery menu)
        d.rounded_rectangle([x, y, x + 96, y + 36], radius=18, outline=BLUE, width=3)
        ctext(d, x + 48, y + 6, f"No.{num:02d}", f(MONOB, 20), BLUE)
        place(pg, motifs[key], (x + 10, y + 50, 330, 330))
        tx, ty = x + 375, y + 110
        zf = f(ZH, 38)
        while d.textlength(zh, font=zf) > (x + 730) - tx:
            zf = f(ZH, zf.size - 1)
        d.text((tx, ty), zh, font=zf, fill=INK, stroke_width=1, stroke_fill=INK)
        d.text((tx, ty + 52), en, font=f(MONO, 17), fill=SOFT)
        enw = d.textlength(en, font=f(MONO, 17))
        d.line([(tx, ty + 80), (tx + max(enw, 200), ty + 80)], fill=BLUE, width=3)
        for j, n in enumerate(notes):
            d.text((tx, ty + 102 + j * 36), n, font=f(ZH, 24), fill=SOFT)

    ctext(d, W / 2, H - 92, "— 所有甜品仅供捏捏，不可食用 · squeeze only, do not eat —", f(ZH, 22), SOFT)
    ctext(d, W / 2, H - 56, f"{page_no} / {len(PAGES)}", f(MONO, 18), SOFT)
    pg.convert("RGB").save(os.path.join(OUT, f"menu_page{page_no}.png"), optimize=True)

# single 3:4 cards: motif on warm-white journal paper + short English typewriter title
CW, CH = 900, 1200
for key, fn, zh, en, notes, _ in MENU:
    card = paper(CW, CH, seed=hash(key) % 1000).convert("RGBA")
    ox, oy, mw, mh = place(card, motifs[key], (150, 260, 600, 600))
    d = ImageDraw.Draw(card)
    title = en.upper()
    font = f(MONO, 30)
    while d.textlength(title, font=font) > CW - 2 * 90:
        font = f(MONO, font.size - 1)
    ctext(d, CW / 2, oy + mh + 50, title, font, (78, 72, 68))
    card.convert("RGB").save(os.path.join(OUT, "cards", f"{key}.png"), optimize=True)

print("done ->", OUT)
