"""Tape-built motifs, one per squishy (捏捏). Coordinates live in a 1000x1000 box."""
import math
from tape import Collage, R, E, SCALLOP, HEART, STRIP


def BERRY_SHAPE(cx, cy, s, rot=0):
    """Rounded strawberry: wide shoulders, soft point at the bottom."""
    a = math.radians(rot)
    ca, sa = math.cos(a), math.sin(a)
    out = []
    for i in range(40):
        t = 2 * math.pi * i / 40
        x = math.cos(t) * (0.78 - 0.32 * math.sin(t)) * s
        y = math.sin(t) * 0.9 * s + 0.12 * s
        out.append((cx + x * ca - y * sa, cy + x * sa + y * ca))
    return out

# muted, low-saturation tape palette
CREAM = (247, 241, 226)
WHITE = (252, 250, 245)
SHADE = (226, 222, 214)
BUTTER = (241, 214, 132)
YOLK = (238, 184, 70)
ORANGE = (230, 152, 86)
CARAMEL = (198, 132, 76)
TOAST = (176, 106, 58)
BROWN = (124, 82, 56)
CHOCO = (90, 58, 46)
DARK = (58, 40, 36)
PINK = (236, 168, 178)
PALEPINK = (245, 214, 216)
RED = (206, 76, 74)
BERRY = (214, 96, 100)
MINT = (186, 212, 168)
MATCHA = (150, 176, 118)
LAV = (190, 176, 210)
TAUPE = (160, 140, 150)
BLUE = (146, 182, 220)
PALEBLUE = (214, 228, 240)
BAG = (206, 214, 222)   # echo of the clear packaging bag
GREY = (196, 192, 186)


def bag(c, x=500, y=520, w=760, h=640, rot=-2):
    """Quiet source-derived echo: the clear zip bag each squishy lives in."""
    c.tape(R(x, y, w, h, rot), BAG, alpha=0.20, torn=[1, 3], shadow=0.0, pat="grid",
           pcol=(232, 236, 240), pperiod=70, pwidth=0.12)


def madeleine():
    c = Collage(11)
    bag(c, 500, 520, 700, 600, 3)
    c.tape(E(505, 560, 300, 215, rot=-8, wobble=0.05, seed=1), CHOCO, 0.92, torn="all")
    c.tape(E(490, 515, 285, 200, rot=-8, wobble=0.04, seed=2), BUTTER, 0.92, torn="all", crease=True)
    for i, ang in enumerate([-50, -28, -8, 12, 32, 52]):
        a = math.radians(ang - 90 - 8)
        x1, y1 = 470 + math.cos(a) * 40, 650 + math.sin(a) * 40
        x2, y2 = 470 + math.cos(a) * 300, 650 + math.sin(a) * 300
        c.tape(STRIP(x1, y1, x2, y2, 30 - abs(ang) * 0.15), ORANGE, 0.78, torn=[1])
    c.tape(E(455, 470, 120, 60, rot=-20, seed=3), CREAM, 0.45, shadow=0.05)
    c.tape(E(460, 680, 70, 30, rot=-8, seed=4), YOLK, 0.7, torn="all")
    return c.image()


def yolk_sponge():
    c = Collage(12)
    bag(c, 500, 510, 720, 640, -3)
    c.tape([(300, 330), (350, 300), (370, 690), (318, 712)], CREAM, 0.95, torn=[0])  # cream side
    c.tape([(350, 300), (660, 280), (630, 312), (345, 330)], WHITE, 0.95, torn=[0])   # cream top
    c.tape([(345, 330), (630, 312), (645, 560), (600, 575), (575, 640), (600, 672), (370, 690)],
           YOLK, 0.93, torn=[2, 3, 4], pat="speck", pcol=(250, 222, 120), pperiod=16, pwidth=0.9)
    c.tape([(345, 330), (630, 312), (634, 352), (348, 372)], BUTTER, 0.55, shadow=0.05)
    c.tape(STRIP(375, 700, 600, 680, 22), WHITE, 0.9)  # cream base
    c.tape(E(690, 330, 58, 52, seed=6), ORANGE, 0.88, torn="all")
    c.tape(E(672, 315, 22, 16, seed=7), (250, 214, 150), 0.7, shadow=0)
    c.tape(E(640, 360, 26, 48, rot=10, seed=8), YOLK, 0.75)
    return c.image()


def onigiri():
    c = Collage(13)
    bag(c, 500, 520, 720, 620, 2)
    c.tape([(495, 220), (800, 690), (720, 780), (260, 770), (200, 650)],
           WHITE, 0.95, torn="all", pat="speck", pcol=SHADE, pperiod=13, pwidth=1.0)
    c.tape([(520, 285), (745, 660), (360, 600)], ORANGE, 0.85, torn=[1])
    c.tape([(525, 330), (700, 640), (410, 590)], TOAST, 0.80, torn=[0, 1], crease=True)
    pts = [(560, 360), (470, 420), (600, 440), (470, 500), (640, 510), (480, 570), (660, 590)]
    for p, q in zip(pts, pts[1:]):
        c.tape(STRIP(p[0], p[1], q[0], q[1], 13), (250, 236, 168), 0.92, shadow=0.15)
    c.tape(R(500, 790, 520, 40, -3), GREY, 0.45, torn=[0, 2], shadow=0)
    return c.image()


def choco_duo():
    c = Collage(14)
    bag(c, 500, 520, 760, 580, -2)
    c.tape([(220, 370), (500, 350), (510, 680), (230, 690)], DARK, 0.94, torn=[3], crease=True,
           pat="speck", pcol=CHOCO, pperiod=18, pwidth=0.8)
    c.tape([(500, 350), (750, 360), (770, 650), (510, 680)], WHITE, 0.95, torn=[1],
           pat="speck", pcol=BROWN, pperiod=34, pwidth=0.55)
    c.tape([(230, 690), (510, 680), (512, 712), (240, 720)], CHOCO, 0.9)
    c.tape([(510, 680), (770, 650), (765, 690), (512, 712)], SHADE, 0.9)
    c.tape(HEART(340, 500, 70, rot=-12), RED, 0.9, torn="all")
    c.tape(E(790, 600, 46, 56, rot=20, seed=9), BERRY, 0.9, torn="all", pat="dot",
           pcol=(244, 200, 180), pperiod=16, pwidth=0.35)
    c.tape([(770, 545), (810, 535), (795, 560)], MATCHA, 0.85)
    return c.image()


def strawberry_tart():
    c = Collage(15)
    bag(c, 500, 510, 600, 760, 2)
    c.tape(SCALLOP(505, 515, 215, 315, bumps=30, depth=0.04), CARAMEL, 0.9, torn="all")
    c.tape(SCALLOP(500, 505, 205, 305, bumps=30, depth=0.04), BUTTER, 0.9, torn="all",
           pat="speck", pcol=(232, 196, 120), pperiod=30, pwidth=0.7)
    c.tape(E(500, 505, 160, 250, seed=10, wobble=0.08), WHITE, 0.95, torn="all", crease=2)
    for i, y in enumerate([395, 505, 615]):
        x = 505 - (i % 2) * 16
        c.tape(BERRY_SHAPE(x, y, 70, rot=(i - 1) * 8), BERRY, 0.9, torn="all",
               pat="dot", pcol=(246, 210, 190), pperiod=17, pwidth=0.28)
        c.tape(E(x - 22, y - 50, 24, 10, rot=-25, seed=200 + i), MATCHA, 0.88)
        c.tape(E(x + 22, y - 50, 24, 10, rot=25, seed=210 + i), MATCHA, 0.88)
    c.tape(E(470, 470, 30, 14, rot=-30, seed=11), WHITE, 0.5, shadow=0)
    return c.image()


def pink_cookie_cube():
    c = Collage(16)
    bag(c, 500, 510, 640, 720, -3)
    c.tape(SCALLOP(330, 500, 55, 290, bumps=22, depth=0.1), PALEBLUE, 0.9, torn="all")
    c.tape([(355, 220), (680, 240), (700, 790), (365, 790)], PALEPINK, 0.93, torn=[0])
    c.tape([(355, 220), (680, 240), (690, 300), (360, 290)], WHITE, 0.75, shadow=0.08)
    for y in (330, 560):
        c.tape(R(530, y + 70, 220, 170, 3), PINK, 0.9, pat="dot", pcol=(226, 140, 156), pperiod=40, pwidth=0.2)
        c.tape(R(530, y + 70, 180, 130, 3), (244, 190, 198), 0.7, shadow=0.06, torn="all")
    c.tape(STRIP(365, 795, 700, 790, 26), CREAM, 0.9, torn=[0])
    return c.image()


def matcha_wreath():
    c = Collage(17)
    bag(c, 500, 520, 700, 720, 2)
    c.tape(E(500, 530, 270, 280, seed=12, wobble=0.1), MINT, 0.85, torn="all")
    cols = [LAV, TAUPE, LAV, MATCHA, TAUPE, LAV, (200, 186, 160)]
    for i, col in enumerate(cols):
        a = 2 * math.pi * i / len(cols) + 0.3
        c.tape(E(500 + 175 * math.cos(a), 530 + 175 * math.sin(a), 105, 95, rot=i * 30, seed=20 + i, wobble=0.15),
               col, 0.82, torn="all", pat="stripe", pcol=(238, 232, 236), pangle=i * 50, pperiod=26, pwidth=0.22)
    c.tape(E(500, 530, 110, 105, seed=30, wobble=0.12), TAUPE, 0.8, torn="all", crease=True)
    c.tape(E(420, 420, 30, seed=31), BUTTER, 0.85)
    c.tape(E(560, 650, 26, seed=32), PINK, 0.8)
    # gingham ribbon bow
    for pts in ([(620, 330), (720, 260), (730, 370)], [(620, 330), (560, 240), (510, 320)]):
        c.tape(pts, MATCHA, 0.9, pat="check", pcol=(238, 242, 228), pperiod=16)
    c.tape(R(622, 330, 40, 40, 20), (120, 150, 100), 0.9)
    c.tape(STRIP(622, 345, 680, 440, 22), MATCHA, 0.85, pat="check", pcol=(238, 242, 228), pperiod=16, torn=[1])
    return c.image()


def marble_milk():
    c = Collage(18)
    bag(c, 500, 520, 720, 640, 3)
    c.tape([(300, 360), (360, 300), (370, 700), (310, 740)], SHADE, 0.95, torn=[3])
    c.tape([(360, 300), (690, 320), (700, 690), (370, 700)], (240, 234, 212), 0.95, torn=[1],
           pat="speck", pcol=(110, 100, 96), pperiod=40, pwidth=0.35)
    for x1, y1, x2, y2 in [(380, 380, 560, 700), (470, 320, 690, 610), (600, 330, 690, 430), (380, 560, 450, 700)]:
        c.tape(STRIP(x1, y1, x2, y2, 20), BROWN, 0.72, torn=[0, 2])
    c.tape(STRIP(430, 330, 680, 560, 12), (160, 130, 150), 0.6)
    c.tape(R(510, 440, 170, 120, -12), WHITE, 0.95, pat="grid", pcol=SHADE, pperiod=42, pwidth=0.5, crease=True)
    c.tape([(430, 470), (590, 436), (595, 452), (434, 488)], SHADE, 0.8)
    return c.image()


def spring_cream():
    c = Collage(19)
    bag(c, 500, 520, 700, 640, -2)
    c.tape([(250, 560), (750, 520), (770, 760), (270, 780)], MINT, 0.9, torn=[2],
           pat="stripe", pcol=(208, 226, 190), pangle=90, pperiod=34, pwidth=0.3)
    c.tape([(250, 560), (750, 520), (752, 560), (252, 600)], BUTTER, 0.6, shadow=0.05)
    blobs = [(400, 470, PALEPINK), (560, 440, MINT), (480, 380, LAV), (640, 500, (250, 236, 176)),
             (340, 540, WHITE), (520, 520, PINK), (600, 360, WHITE), (420, 360, (236, 228, 200))]
    for i, (x, y, col) in enumerate(blobs):
        c.tape(E(x, y, 120, 100, rot=i * 25, seed=40 + i, wobble=0.18), col, 0.72, torn="all",
               crease=(i == 2))
    return c.image()


def cookie_brownie():
    c = Collage(20)
    bag(c, 500, 520, 640, 640, 3)
    c.tape([(310, 410), (370, 350), (380, 720), (320, 760)], DARK, 0.95, torn=[3])
    c.tape([(370, 350), (680, 360), (690, 720), (380, 720)], CHOCO, 0.94, torn=[1, 2],
           pat="speck", pcol=DARK, pperiod=26, pwidth=0.7, crease=True)
    c.tape([(370, 350), (680, 360), (650, 420), (390, 420)], BROWN, 0.6, shadow=0.05)
    c.tape(STRIP(420, 470, 630, 640, 26), (150, 110, 96), 0.6, torn=[0, 2])
    c.tape(E(600, 370, 75, 70, seed=50, wobble=0.1), CARAMEL, 0.92, torn="all",
           pat="speck", pcol=CHOCO, pperiod=36, pwidth=0.9)
    c.tape([(530, 400), (580, 330), (600, 340), (560, 420)], BUTTER, 0.4, shadow=0)
    return c.image()


def marshmallow():
    c = Collage(21)
    bag(c, 500, 520, 700, 560, 2)
    c.tape(SCALLOP(515, 545, 225, 170, bumps=4, depth=0.0), SHADE, 0.95, torn="all")
    c.tape(SCALLOP(495, 520, 215, 160, bumps=4, depth=0.0), WHITE, 0.95, torn="all", crease=True)
    c.tape(E(430, 450, 90, 40, rot=-15, seed=60), (255, 255, 252), 0.6, shadow=0)
    for cx in (440, 560):
        c.tape(STRIP(cx - 16, 520, cx + 16, 548, 9), CHOCO, 0.92, shadow=0.1)
        c.tape(STRIP(cx - 16, 548, cx + 16, 520, 9), CHOCO, 0.92, shadow=0.1)
    c.tape(E(500, 560, 10, 7, seed=61), CHOCO, 0.9, shadow=0.1)
    c.tape(E(395, 580, 26, 14, seed=62), PALEPINK, 0.8, shadow=0)
    c.tape(E(605, 580, 26, 14, seed=63), PALEPINK, 0.8, shadow=0)
    return c.image()


def orange_muffin():
    c = Collage(22)
    bag(c, 500, 520, 620, 700, -3)
    c.tape([(310, 470), (700, 470), (640, 780), (370, 780)], ORANGE, 0.92, torn=[2],
           pat="stripe", pcol=CARAMEL, pangle=90, pperiod=30, pwidth=0.3)
    c.tape([(320, 480), (700, 470), (690, 520), (330, 525)], CARAMEL, 0.6, shadow=0.05)
    c.tape(E(505, 440, 230, 130, seed=70, wobble=0.08), BUTTER, 0.92, torn="all", crease=True)
    c.tape(E(450, 400, 140, 85, rot=-10, seed=71, wobble=0.1), WHITE, 0.92, torn="all")
    c.tape(E(430, 380, 60, 26, rot=-15, seed=72), (255, 255, 252), 0.55, shadow=0)
    c.tape(E(610, 460, 30, 22, seed=73), ORANGE, 0.8, torn="all")
    return c.image()


def cream_poodle():
    c = Collage(23)
    bag(c, 500, 520, 800, 620, 2)
    puffs = [(500, 560, 250, 170), (300, 470, 120, 150), (700, 470, 120, 150), (500, 420, 170, 140),
             (380, 340, 90, 80), (620, 340, 90, 80), (360, 640, 100, 80), (640, 640, 100, 80), (500, 680, 110, 70)]
    for i, (x, y, rx, ry) in enumerate(puffs):
        c.tape(E(x, y, rx, ry, rot=i * 17, seed=80 + i, wobble=0.22), WHITE if i % 2 == 0 else (244, 243, 238),
               0.9, torn="all", pat="stripe", pcol=(234, 234, 228), pangle=i * 40 + 20, pperiod=26, pwidth=0.14)
    for x in (465, 545):
        c.tape(E(x, 520, 14, 15, seed=90 + x), DARK, 0.95, shadow=0.15)
    c.tape(E(505, 565, 13, 10, seed=95), DARK, 0.95, shadow=0.15)
    c.tape(STRIP(490, 585, 505, 597, 6), CHOCO, 0.85, shadow=0)
    c.tape(STRIP(505, 597, 520, 585, 6), CHOCO, 0.85, shadow=0)
    c.tape([(640, 400), (690, 370), (680, 430)], BLUE, 0.9)
    c.tape([(640, 400), (600, 360), (605, 425)], BLUE, 0.9)
    return c.image()


def blue_danish():
    c = Collage(24)
    bag(c, 500, 520, 720, 640, -2)
    c.tape(SCALLOP(500, 520, 290, 250, bumps=6, depth=0.05), TOAST, 0.92, torn="all",
           pat="stripe", pcol=CARAMEL, pangle=25, pperiod=30, pwidth=0.3, crease=True)
    c.tape(SCALLOP(500, 520, 200, 175, bumps=6, depth=0.04), (214, 150, 88), 0.75, torn="all",
           pat="stripe", pcol=(232, 182, 112), pangle=-30, pperiod=24, pwidth=0.3)
    c.tape([(410, 640), (590, 640), (560, 470), (440, 470)], BLUE, 0.88, torn=[0],
           pat="stripe", pcol=(118, 156, 200), pangle=90, pperiod=26, pwidth=0.3)
    c.tape(E(500, 460, 85, 55, seed=100, wobble=0.25), WHITE, 0.95, torn="all")
    c.tape(E(500, 410, 55, 45, seed=101, wobble=0.25), WHITE, 0.95, torn="all")
    c.tape(E(505, 355, 38, 36, seed=102), RED, 0.92, torn="all")
    c.tape(E(492, 343, 12, 8, seed=103), (246, 180, 170), 0.7, shadow=0)
    return c.image()


def bunny_toast():
    c = Collage(25)
    bag(c, 500, 520, 640, 700, 3)
    c.tape([(330, 300), (380, 250), (400, 770), (350, 800)], SHADE, 0.95, torn=[3])
    c.tape(SCALLOP(540, 520, 170, 270, bumps=2, depth=0.0), (242, 236, 206), 0.95, torn="all", crease=True)
    # pink bunny (top) and white bunny (below)
    c.tape(E(490, 330, 22, 40, rot=-15, seed=110), PINK, 0.9)
    c.tape(E(590, 330, 22, 40, rot=15, seed=111), PINK, 0.9)
    c.tape(E(540, 420, 92, 70, seed=112, wobble=0.05), PINK, 0.92, torn="all")
    c.tape(E(470, 500, 22, 40, rot=-15, seed=113), WHITE, 0.95)
    c.tape(E(610, 500, 22, 40, rot=15, seed=114), WHITE, 0.95)
    c.tape(E(540, 580, 100, 75, seed=115, wobble=0.05), WHITE, 0.95, torn="all")
    for y in (420, 580):
        for x in (510, 570):
            c.tape(E(x, y, 9, 10, seed=x + y), DARK, 0.95, shadow=0.1)
        c.tape(E(540, y + 22, 11, 7, seed=y), CHOCO, 0.85, shadow=0)
    return c.image()


MENU = [
    # (key, fn, name, tagline, notes, page)
    ("yolk", yolk_sponge, "Golden Yolk Sponge", "sunshine in a cube",
     ["fluffy egg sponge", "whipped cream trim", "one runny yolk"], 1),
    ("duo", choco_duo, "Choco Duo Heart Cake", "half dark, half sweet",
     ["dark cocoa sponge", "white choc chips", "jam heart & a berry"], 1),
    ("tart", strawberry_tart, "Strawberry Cream Tart", "three berries, one boat",
     ["scalloped butter crust", "whipped cream", "three whole berries"], 1),
    ("cookie", pink_cookie_cube, "Pink Cookie Cream Cube", "biscuits tucked in cream",
     ["strawberry cream", "lace piping", "two pink biscuits"], 1),
    ("wreath", matcha_wreath, "Matcha Taro Wreath", "a garden you can squeeze",
     ["taro cream rosettes", "matcha cream", "gingham ribbon"], 1),
    ("marble", marble_milk, "Marble Milk Choco", "swirled, never stirred",
     ["milk mousse", "cocoa marbling", "white choc square"], 1),
    ("spring", spring_cream, "Spring Rainbow Cream", "four colours of spring",
     ["matcha sponge", "four-colour buttercream", "cloud-soft"], 1),
    ("brownie", cookie_brownie, "Cookie Brownie", "fudgy, with a tiny hat",
     ["fudgy brownie", "cocoa crumbs", "one little cookie"], 1),
    ("madeleine", madeleine, "Orange Madeleine", "a seashell from the oven",
     ["brown-butter shell", "orange glaze stripes", "choc-dipped base"], 2),
    ("onigiri", onigiri, "Teriyaki Mayo Onigiri", "the savoury one",
     ["fluffy rice", "toasted teriyaki top", "mayo zigzag"], 2),
    ("danish", blue_danish, "Blue Jelly Danish", "a wobbly blue surprise",
     ["flaky pastry", "blue jelly", "cream & a cherry"], 2),
    ("muffin", orange_muffin, "Orange Cream Muffin", "in a pleated orange cup",
     ["pleated orange cup", "butter dome", "a dollop of cream"], 2),
    ("poodle", cream_poodle, "Whipped Cream Poodle", "good boy, all cream",
     ["all whipped cream", "cocoa-bean eyes", "little blue clip"], 2),
    ("bunny", bunny_toast, "Bunny Stack Toast", "two friends, one toast",
     ["milk toast", "pink bunny, white bunny", "stacked to share"], 2),
    ("marsh", marshmallow, "Dizzy Marshmallow", "squeezed a little too much",
     ["vanilla marshmallow", "x_x face", "bounces right back"], 2),
]
