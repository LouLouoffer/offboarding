"""Compose the squishy menu: a sticker-sheet cover, two menu pages, and single cards.

usage: python3 build_menu.py [out_dir]
All text is English. Every picture is built from washi-tape pieces (see tape.py).
"""
import os
import random
import sys

from PIL import Image, ImageDraw, ImageFont

import stickers as st
from motifs import MENU
from tape import paper, place

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "output")
os.makedirs(os.path.join(OUT, "cards"), exist_ok=True)

FONTS = os.path.join(HERE, "fonts")
TITLE = os.path.join(FONTS, "fredoka-latin-600.ttf")
HAND = os.path.join(FONTS, "gochi-hand-latin-400.ttf")
SCRIPT = os.path.join(FONTS, "caveat-latin-700.ttf")
NOTE = os.path.join(FONTS, "patrick-hand-latin-400.ttf")
TYPE = os.path.join(FONTS, "special-elite-latin-400.ttf")

INK = (52, 48, 46)
SOFT = (112, 102, 96)
NAVY = (66, 92, 150)
BERRY = (176, 64, 76)
PLUM = (96, 80, 150)

W, H = 1600, 2360
_cache = {}


def f(path, size):
    key = (path, size)
    if key not in _cache:
        _cache[key] = ImageFont.truetype(path, size)
    return _cache[key]


def ctext(d, cx, cy, text, font, fill):
    """Draw text centred on (cx, cy)."""
    l, t, r, b = d.textbbox((0, 0), text, font=font)
    d.text((cx - (r - l) / 2 - l, cy - (b - t) / 2 - t), text, font=font, fill=fill)


def fit(d, text, path, size, max_w):
    font = f(path, size)
    while d.textlength(text, font=font) > max_w and size > 10:
        size -= 1
        font = f(path, size)
    return font


def label(page, motif, box, text, font, fill, dy=0):
    ox, oy, w, h, _ = place(page, motif, box)
    ctext(ImageDraw.Draw(page), ox + w / 2, oy + h / 2 + dy, text, font, fill)


def strip_under(page, motif, x, y, width):
    bb = motif.getchannel("A").getbbox()
    m = motif.crop(bb)
    m = m.resize((int(width), max(1, int(m.height * width / m.width))), Image.LANCZOS)
    page.alpha_composite(m, (int(x), int(y)))


# ---------------------------------------------------------------- render all pieces once
print("rendering tape pieces ...")
dish = {key: fn() for key, fn, *_ in MENU}
S = {name: getattr(st, name)() for name in [
    "cardigan", "gingham_heart", "teddy", "cherry_cake", "baguette", "heart_cake", "cake_slice",
    "rocking_horse", "lace_label", "pear_plate", "jam_jar", "white_cat_yarn", "black_cat", "baguette_bag",
    "cutlery", "necklace", "storybook", "flower_buds", "doll_girl", "teapot", "plaque", "brioche_board",
    "wicker_basket", "crown_bread", "tulips", "cherries", "teacup", "gingham_ribbon"]}
S["floral_label"] = st.floral_label(900, 210)
S["footer_label"] = st.floral_label(940, 150)
S["section_lace"] = st.lace_label(400, 120)
S["heart_red"] = st.little_heart(st.RED, -12, 401)
S["heart_blue"] = st.little_heart(st.BLUE, 10, 402)
S["heart_pink"] = st.little_heart(st.ROSE, -4, 403)
S["tag_blue"] = st.tag(st.PALEBLUE, st.WHITE, 404)
S["tag_pink"] = st.tag((244, 204, 210), st.WHITE, 405)
S["line_blue"] = st.strip(st.PALEBLUE, "stripe", st.WHITE, 406)
S["line_pink"] = st.strip((240, 190, 198), "stripe", st.WHITE, 407)

for key, m in dish.items():
    m.save(os.path.join(OUT, "cards", f"{key}_motif.png"))


# ---------------------------------------------------------------- cover (sticker sheet)
def cover():
    rnd = random.Random(3)
    pg = paper(W, H, seed=99).convert("RGBA")
    d = ImageDraw.Draw(pg)
    ctext(d, W / 2, 128, "Squishy Bakery", f(TITLE, 132), INK)
    ctext(d, W / 2, 252, "a little menu of squeezable treats", f(SCRIPT, 50), NAVY)
    strip_under(pg, S["gingham_ribbon"], W / 2 - 330, 300, 660)

    cw, ch, x0, y0 = 360, 360, 80, 385
    grid = [
        ["cardigan", "gingham_heart", ("floral_label", "Fresh start"), "teddy"],
        [("cherry_cake", "friendship"), "baguette", ("heart_cake", "love you"), "cake_slice"],
        ["rocking_horse", ("lace_label", "little things"), None, "pear_plate"],
        ["white_cat_yarn", "jam_jar", "doll_girl", "black_cat"],
        ["baguette_bag", "cutlery", "teapot", "wicker_basket"],
    ]
    for r, row in enumerate(grid):
        for c, item in enumerate(row):
            if item is None:
                continue
            x, y = x0 + c * cw, y0 + r * ch
            pad = 34
            box = (x + pad, y + pad, cw - 2 * pad, ch - 2 * pad)
            if isinstance(item, tuple):
                name, text = item
                if name == "lace_label":  # spans two cells
                    box = (x + 20, y + 90, 2 * cw - 40, ch - 180)
                    label(pg, S[name], box, text, f(SCRIPT, 76), NAVY, dy=-4)
                elif name == "floral_label":
                    box = (x + 22, y + 120, cw - 44, ch - 240)
                    label(pg, S[name], box, text, f(HAND, 48), PLUM)
                else:
                    _, _, _, _, to_page = place(pg, S[name], box)
                    dd = ImageDraw.Draw(pg)
                    if name == "cherry_cake":
                        ctext(dd, *to_page(500, 650), text, f(SCRIPT, 44), NAVY)
                    else:
                        ctext(dd, *to_page(470, 470), text, f(SCRIPT, 40), BERRY)
            else:
                place(pg, S[item], box, rot=rnd.uniform(-6, 6))
    # tiny hearts sprinkled in the gaps, like a sticker sheet
    for name, (x, y, s) in [("heart_blue", (70, 1490, 54)), ("heart_red", (1110, 1820, 58)),
                            ("heart_pink", (760, 400, 46)), ("heart_red", (1490, 1095, 46)),
                            ("heart_blue", (400, 2080, 46))]:
        place(pg, S[name], (x, y, s, s), shadow=True)
    ctext(d, W / 2, H - 92, "15 TREATS  ·  2 PAGES  ·  SQUEEZE GENTLY", f(TYPE, 26), SOFT)
    return pg


# ---------------------------------------------------------------- menu pages
PAGES = {
    1: dict(section=("section_lace", "cakes & sweets"), left=("gingham_heart", (150, 40, 200, 180), -8),
            right=("teddy", (1255, 18, 215, 245), 5),
            accents=["cherries", "cake_slice", "necklace", "tulips"],
            hearts=[("heart_blue", (785, 1240, 44, 44)), ("heart_red", (1530, 1660, 46, 46)),
                    ("heart_pink", (40, 820, 40, 40))],
            foot_left=("teacup", (130, 2150, 230, 160), -4), foot_right=("jam_jar", (1290, 2120, 170, 205), 5)),
    2: dict(section=("plaque", "bakes & bites"), left=("baguette_bag", (150, 20, 190, 245), -6),
            right=("teapot", (1250, 50, 240, 200), 4),
            accents=["crown_bread", "brioche_board", "flower_buds", "storybook"],
            hearts=[("heart_pink", (785, 1240, 44, 44)), ("heart_blue", (1530, 800, 40, 40))],
            corner=[("black_cat", (870, 1745, 230, 330), 0), ("doll_girl", (1135, 1780, 150, 290), 3),
                    ("heart_red", (1320, 1765, 60, 60), 0), ("pear_plate", (1300, 1945, 215, 150), -4)],
            foot_left=("cutlery", (150, 2120, 190, 210), -8),
            foot_right=("wicker_basket", (1280, 2135, 190, 190), 4)),
}


def menu_page(no):
    cfg = PAGES[no]
    pg = paper(W, H, seed=100 + no).convert("RGBA")
    d = ImageDraw.Draw(pg)
    ctext(d, W / 2, 112, "Squishy Bakery", f(TITLE, 104), INK)
    strip_under(pg, S["gingham_ribbon"], W / 2 - 470, 196, 940)
    for name, box, rot in (cfg["left"], cfg["right"]):
        place(pg, S[name], box, rot=rot)
    sec, text = cfg["section"]
    if sec == "section_lace":
        label(pg, S[sec], (W / 2 - 240, 236, 480, 150), text, f(SCRIPT, 58), NAVY, dy=-3)
    else:
        label(pg, S[sec], (W / 2 - 250, 246, 500, 130), text, f(HAND, 50), (122, 88, 52), dy=-2)

    items = [m for m in MENU if m[5] == no]
    first = sum(1 for m in MENU if m[5] < no)
    col_x, cell_w, y0, row_h = [96, 836], 680, 430, 432
    accents = list(cfg["accents"])
    for i, (key, fn, name, tagline, notes, _) in enumerate(items):
        num = first + i + 1
        x, y = col_x[i % 2], y0 + (i // 2) * row_h
        blue = num % 2 == 1
        # number tag + dish name on one line
        ox, oy, tw, th, _ = place(pg, S["tag_blue" if blue else "tag_pink"], (x - 8, y - 6, 150, 62), rot=-4)
        ctext(d, ox + tw / 2, oy + th / 2 + 1, f"No.{num:02d}", f(TYPE, 27), NAVY if blue else BERRY)
        nf = fit(d, name, HAND, 50, cell_w - 165)
        l, t, r, bt = d.textbbox((0, 0), name, font=nf)
        d.text((x + 160 - l, y + 25 - (bt - t) / 2 - t), name, font=nf, fill=INK)
        # tape-collage illustration
        place(pg, dish[key], (x + 6, y + 72, 304, 304))
        # tagline, tape underline, notes
        tx = x + 342
        tf = f(TYPE, 21)
        d.text((tx, y + 112), tagline, font=tf, fill=SOFT)
        strip_under(pg, S["line_blue" if blue else "line_pink"], tx - 2, y + 146,
                    max(d.textlength(tagline, font=tf), 220) + 10)
        nfont = f(NOTE, 30)
        right = tx + d.textlength(tagline, font=tf)
        for j, n in enumerate(notes):
            d.text((tx, y + 172 + j * 42), n, font=nfont, fill=(92, 86, 82))
            if j == 2:
                right3 = tx + d.textlength(n, font=nfont)
        # a little sticker in the empty bottom-right corner of the cell, if there is room
        free_x = max(right3 + 18, x + 540)
        if accents and (x + cell_w) - free_x >= 100 and i % 2 == (no + i // 2) % 2:
            place(pg, S[accents.pop(0)], (free_x, y + 250, min(130, x + cell_w - free_x), 120),
                  rot=random.Random(num).uniform(-7, 7))

    for name, box in cfg["hearts"]:
        place(pg, S[name], box)
    for name, box, rot in cfg.get("corner", []):
        place(pg, S[name], box, rot=rot)
    if no == 2:
        ctext(d, 1185, 2112, "see you again soon!", f(SCRIPT, 46), NAVY)

    label(pg, S["footer_label"], (W / 2 - 430, 2170, 860, 140),
          "for squeezing only \u00b7 please don't eat!", f(HAND, 38), BERRY)
    for name, box, rot in (cfg["foot_left"], cfg["foot_right"]):
        place(pg, S[name], box, rot=rot)
    ctext(d, W / 2, H - 30, f"{no} / {len(PAGES)}", f(TYPE, 20), SOFT)
    return pg


print("composing pages ...")
cover().convert("RGB").save(os.path.join(OUT, "menu_cover.png"), optimize=True)
for no in PAGES:
    menu_page(no).convert("RGB").save(os.path.join(OUT, f"menu_page{no}.png"), optimize=True)

# single 3:4 cards: motif on warm-white journal paper + short typewriter title (make-tape-collage default)
CW, CH = 900, 1200
for key, fn, name, tagline, notes, _ in MENU:
    card = paper(CW, CH, seed=sum(map(ord, key))).convert("RGBA")
    ox, oy, mw, mh, _ = place(card, dish[key], (150, 260, 600, 600))
    d = ImageDraw.Draw(card)
    ctext(d, CW / 2, oy + mh + 70, name.upper(), fit(d, name.upper(), TYPE, 32, CW - 180), (78, 72, 68))
    card.convert("RGB").save(os.path.join(OUT, "cards", f"{key}.png"), optimize=True)

print("done ->", OUT)
