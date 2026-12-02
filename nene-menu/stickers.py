"""Cute decorative stickers, built from the same washi-tape pieces as the dishes.

Each function returns a transparent RGBA motif in a 1000x1000 box.
Text that sits on a label is added later by the page compositor.
"""
import math

from tape import Collage, R, E, HEART, STRIP
from motifs import BERRY_SHAPE, WHITE, CREAM, PINK, DARK, CHOCO

RED = (204, 70, 70)
CHERRY = (196, 52, 58)
PALEBLUE = (184, 208, 234)
BLUE = (104, 140, 198)
NAVY = (66, 92, 150)
BUTTERCREAM = (248, 232, 182)
LEAF = (128, 166, 104)
STEM = (112, 130, 80)
KRAFT = (218, 190, 146)
BREAD = (224, 168, 92)
CRUST = (190, 122, 62)
TAN = (202, 148, 98)
MUZZLE = (238, 214, 176)
CAT = (48, 42, 44)
CATPAW = (66, 58, 60)
EYE = (126, 176, 224)
METAL = (206, 206, 210)
CORAL = (232, 128, 118)
ROSE = (236, 158, 168)


def ROT(pts, deg, cx=500, cy=500):
    a = math.radians(deg)
    ca, sa = math.cos(a), math.sin(a)
    return [(cx + (x - cx) * ca - (y - cy) * sa, cy + (x - cx) * sa + (y - cy) * ca) for x, y in pts]


def LACE(cx, cy, rx, ry, bumps=40, depth=0.05, n=360):
    """Oval with a scalloped (lace) edge."""
    out = []
    for i in range(n):
        t = 2 * math.pi * i / n
        k = 1 + depth * abs(math.sin(bumps * t / 2))
        out.append((cx + rx * k * math.cos(t), cy + ry * k * math.sin(t)))
    return out


def ROUND(cx, cy, rx, ry, p=0.3, n=120):
    """Rounded rectangle as a superellipse (p small = squarer)."""
    out = []
    for i in range(n):
        t = 2 * math.pi * i / n
        c, s = math.cos(t), math.sin(t)
        out.append((cx + rx * math.copysign(abs(c) ** p, c), cy + ry * math.copysign(abs(s) ** p, s)))
    return out


def ARC(cx, cy, r_out, r_in, a0, a1, n=40):
    """Thick curved strip (handles, tails)."""
    pts = []
    for i in range(n + 1):
        a = math.radians(a0 + (a1 - a0) * i / n)
        pts.append((cx + r_out * math.cos(a), cy + r_out * math.sin(a)))
    for i in range(n, -1, -1):
        a = math.radians(a0 + (a1 - a0) * i / n)
        pts.append((cx + r_in * math.cos(a), cy + r_in * math.sin(a)))
    return pts


def gingham(c, pts, base=RED, period=44, **kw):
    c.tape(pts, base, kw.pop("alpha", 0.92), pat="check", pcol=WHITE, pperiod=period, **kw)


# ---------------------------------------------------------------- stickers
def gingham_heart():
    c = Collage(301)
    c.tape(HEART(500, 500, 330), WHITE, 0.95, torn="all", pat="dot", pcol=RED, pperiod=30, pwidth=0.3)
    gingham(c, HEART(500, 494, 272), torn="all", crease=True)
    return c.image()


def little_heart(color=RED, rot=-10, seed=302):
    c = Collage(seed)
    c.tape(HEART(500, 480, 300, rot=rot), color, 0.92, torn="all")
    return c.image()


def lace_label(rx=420, ry=150):
    c = Collage(303)
    c.tape(LACE(500, 500, rx, ry, bumps=46, depth=0.06), PALEBLUE, 0.92, torn="all",
           pat="dot", pcol=WHITE, pperiod=26, pwidth=0.4)
    c.tape(E(500, 500, rx * 0.86, ry * 0.76, n=90), BUTTERCREAM, 0.95, torn="all")
    return c.image()


def floral_label(w=900, h=200):
    c = Collage(304)
    c.tape(R(500, 500, w, h), WHITE, 0.95, torn=[0, 2])
    inset, bw = 34, 30
    x0, x1, y0, y1 = 500 - w / 2 + inset, 500 + w / 2 - inset, 500 - h / 2 + inset, 500 + h / 2 - inset
    for (ax, ay, bx, by) in [(x0, y0, x1, y0), (x0, y1, x1, y1), (x0, y0, x0, y1), (x1, y0, x1, y1)]:
        c.tape(STRIP(ax, ay, bx, by, bw), CREAM, 0.9, pat="dot", pcol=RED, pperiod=28, pwidth=0.36,
               shadow=0.08)
    c.tape(R(500, 500, w - 2 * inset - bw - 8, h - 2 * inset - bw - 8), (251, 246, 232), 0.95, shadow=0.06)
    return c.image()


def tag(color=PALEBLUE, dot=WHITE, seed=305):
    c = Collage(seed)
    c.tape(R(500, 500, 620, 250), color, 0.94, torn=[1, 3], pat="dot", pcol=dot, pperiod=34, pwidth=0.3)
    return c.image()


def strip(color=PALEBLUE, pat="stripe", pcol=WHITE, seed=306, w=40):
    c = Collage(seed)
    c.tape(STRIP(60, 500, 940, 500, w), color, 0.9, torn=[1, 3], pat=pat, pcol=pcol, pangle=60,
           pperiod=18, pwidth=0.4, shadow=0.08)
    return c.image()


def gingham_ribbon():
    c = Collage(307)
    gingham(c, STRIP(40, 500, 960, 500, 46), period=22, torn=[1, 3])
    return c.image()


def jam_jar():
    c = Collage(308)
    c.tape(ROUND(500, 600, 210, 240, p=0.35), WHITE, 0.95, torn="all")
    c.tape(ROUND(640, 610, 60, 225, p=0.4), (232, 228, 222), 0.7, shadow=0)
    gingham(c, LACE(500, 360, 270, 120, bumps=26, depth=0.07), torn="all", crease=True)
    c.tape(STRIP(250, 420, 750, 420, 26), RED, 0.9, torn=[1, 3])
    c.tape(R(500, 625, 290, 200, -2), CREAM, 0.95, torn=[1, 3])
    c.tape(BERRY_SHAPE(500, 630, 60), RED, 0.9, torn="all", pat="dot", pcol=(246, 210, 190), pperiod=15, pwidth=0.3)
    c.tape(E(482, 578, 22, 9, rot=-25, seed=1), LEAF, 0.9)
    c.tape(E(518, 578, 22, 9, rot=25, seed=2), LEAF, 0.9)
    return c.image()


def _fork(c, x, rot):
    parts = [STRIP(x + dx, 160, x + dx, 330, 12) for dx in (-27, -9, 9, 27)]
    parts.append([(x - 36, 320), (x + 36, 320), (x + 14, 430), (x - 14, 430)])
    for p in parts:
        c.tape(ROT(p, rot, x, 560), METAL, 0.95, shadow=0.12)
    gingham(c, ROT(ROUND(x, 640, 34, 210, p=0.5), rot, x, 560), period=26, torn=[0])


def cutlery():
    c = Collage(309)
    _fork(c, 400, -14)
    _fork(c, 500, -3)
    blade = [(600, 150), (640, 190), (636, 440), (598, 440)]
    c.tape(ROT(blade, 10, 610, 560), METAL, 0.95, shadow=0.12)
    gingham(c, ROT(ROUND(616, 650, 34, 210, p=0.5), 10, 610, 560), period=26)
    bow(c, 505, 560, 0.55, RED)
    return c.image()


def bow(c=None, x=500, y=480, s=1.0, color=(110, 56, 50)):
    own = c is None
    if own:
        c = Collage(310)
    c.tape(E(x - 125 * s, y, 125 * s, 72 * s, rot=18, seed=3), color, 0.92, torn="all", crease=own)
    c.tape(E(x + 125 * s, y, 125 * s, 72 * s, rot=-18, seed=4), color, 0.92, torn="all")
    c.tape([(x - 20 * s, y + 25 * s), (x - 95 * s, y + 230 * s), (x - 45 * s, y + 215 * s), (x + 8 * s, y + 35 * s)],
           color, 0.9, torn=[1])
    c.tape([(x + 20 * s, y + 25 * s), (x + 95 * s, y + 230 * s), (x + 45 * s, y + 215 * s), (x - 8 * s, y + 35 * s)],
           color, 0.9, torn=[1])
    c.tape(E(x, y + 5 * s, 42 * s, 48 * s, seed=5), tuple(int(v * 0.85) for v in color), 0.95)
    return c.image() if own else None


def baguette_bag():
    c = Collage(311)
    for i, (x, rot) in enumerate([(400, -14), (500, 0), (600, 13)]):
        c.tape(E(x, 370, 58, 200, rot=rot, seed=10 + i), BREAD, 0.95, torn="all")
        c.tape(E(x, 370, 58, 200, rot=rot, seed=10 + i, n=36)[20:34] + [(x, 370)], CRUST, 0.5, shadow=0)
        for k in range(3):
            yy = 250 + k * 70
            p = STRIP(x - 28, yy + 18, x + 28, yy - 18, 14)
            c.tape(ROT(p, rot, x, 370), (244, 214, 150), 0.85, shadow=0.05)
    gingham(c, [(285, 520), (715, 505), (560, 600), (430, 610)], period=30, torn=[0, 1])
    c.tape([(280, 540), (720, 530), (745, 880), (255, 885)], KRAFT, 1.0, torn=[0], crease=True)
    c.tape(STRIP(290, 560, 712, 552, 18), (200, 168, 124), 0.6, shadow=0)
    return c.image()


def teapot():
    c = Collage(312)
    c.tape([(300, 610), (190, 460), (150, 440), (172, 425), (232, 455), (330, 545)], WHITE, 0.95, torn=[1, 2])
    c.tape(ARC(720, 590, 150, 100, -75, 75), WHITE, 0.95)
    c.tape(E(500, 610, 235, 205, seed=20), WHITE, 0.96, torn="all", pat="speck", pcol=BLUE,
           pperiod=46, pwidth=0.9, crease=True)
    c.tape(STRIP(300, 500, 700, 500, 20), BLUE, 0.85, pat="dot", pcol=WHITE, pperiod=16, pwidth=0.35)
    c.tape(E(500, 420, 150, 44, seed=21), WHITE, 0.95)
    c.tape(STRIP(370, 432, 630, 432, 12), BLUE, 0.85, shadow=0.05)
    c.tape(E(500, 368, 34, 30, seed=22), WHITE, 0.95, pat="dot", pcol=BLUE, pperiod=20, pwidth=0.5)
    c.tape(STRIP(380, 805, 620, 805, 30), (236, 234, 230), 0.95, torn=[1, 3])
    return c.image()


def teacup():
    c = Collage(313)
    c.tape(E(500, 700, 330, 75, seed=30), WHITE, 0.95, torn="all")
    c.tape(STRIP(250, 715, 750, 715, 10), RED, 0.8, shadow=0)
    c.tape(ARC(730, 520, 100, 62, -80, 85), WHITE, 0.95)
    bowl = [(500 + 235 * math.cos(math.radians(a)), 440 + 230 * math.sin(math.radians(a))) for a in range(0, 181, 6)]
    c.tape(bowl, WHITE, 0.96, torn="all")
    c.tape(STRIP(270, 462, 730, 462, 18), RED, 0.88, torn=[1, 3])
    c.tape(STRIP(282, 500, 718, 500, 9), RED, 0.85, shadow=0.05)
    return c.image()


def black_cat():
    c = Collage(314)
    c.tape(ARC(720, 720, 150, 112, -40, 100), CAT, 0.94, torn=[0])          # tail
    c.tape(E(510, 660, 190, 220, seed=40), CAT, 0.95, torn="all")             # body
    c.tape(E(440, 865, 55, 30, seed=41), CATPAW, 0.95)
    c.tape(E(570, 865, 55, 30, seed=42), CATPAW, 0.95)
    c.tape(LACE(500, 380, 205, 190, bumps=30, depth=0.05), (244, 236, 214), 0.95, torn="all",
           pat="dot", pcol=BLUE, pperiod=46, pwidth=0.32)                      # polka-dot bonnet
    c.tape([(392, 330), (402, 215), (476, 285)], CAT, 0.95)                   # ears
    c.tape([(608, 330), (598, 215), (524, 285)], CAT, 0.95)
    c.tape(E(500, 395, 140, 124, seed=43), CAT, 0.96, torn="all")              # head
    for x in (450, 550):
        c.tape(E(x, 390, 24, 17, seed=x), EYE, 0.95, shadow=0.05)
        c.tape(E(x, 390, 6, 14, seed=x + 1), (30, 28, 36), 0.95, shadow=0)
    c.tape(E(500, 430, 10, 7, seed=44), (226, 150, 160), 0.95, shadow=0)
    for dy in (-6, 12):
        c.tape(STRIP(400, 432 + dy, 330, 420 + dy * 1.6, 4), (232, 230, 226), 0.85, shadow=0)
        c.tape(STRIP(600, 432 + dy, 670, 420 + dy * 1.6, 4), (232, 230, 226), 0.85, shadow=0)
    for sx in (-1, 1):
        c.tape(E(500 + sx * 55, 528, 58, 30, rot=-sx * 20, seed=45 + sx), (244, 236, 214), 0.95,
               pat="dot", pcol=BLUE, pperiod=22, pwidth=0.4)
    c.tape(E(500, 530, 20, 22, seed=47), BLUE, 0.95)
    return c.image()


def teddy():
    c = Collage(315)
    c.tape(E(500, 700, 200, 185, seed=50), TAN, 0.95, torn="all", crease=True)
    c.tape(E(395, 860, 82, 58, seed=51), TAN, 0.95, torn="all")
    c.tape(E(605, 860, 82, 58, seed=52), TAN, 0.95, torn="all")
    c.tape(E(395, 868, 40, 30, seed=53), MUZZLE, 0.9, shadow=0.05)
    c.tape(E(605, 868, 40, 30, seed=54), MUZZLE, 0.9, shadow=0.05)
    c.tape(LACE(500, 640, 150, 105, bumps=20, depth=0.07), PALEBLUE, 0.92, torn="all")   # bib
    c.tape(E(365, 268, 58, seed=55), TAN, 0.95)
    c.tape(E(635, 268, 58, seed=56), TAN, 0.95)
    c.tape(E(365, 272, 30, seed=57), MUZZLE, 0.9, shadow=0)
    c.tape(E(635, 272, 30, seed=58), MUZZLE, 0.9, shadow=0)
    c.tape(E(500, 400, 182, 160, seed=59), TAN, 0.96, torn="all")
    c.tape(E(500, 452, 80, 58, seed=60), MUZZLE, 0.95)
    c.tape(E(500, 428, 24, 16, seed=61), DARK, 0.95, shadow=0.08)
    c.tape(STRIP(500, 440, 500, 470, 6), CHOCO, 0.8, shadow=0)
    c.tape(E(438, 382, 13, seed=62), DARK, 0.95, shadow=0.08)
    c.tape(E(562, 382, 13, seed=63), DARK, 0.95, shadow=0.08)
    c.tape(E(420, 440, 22, 12, seed=64), ROSE, 0.6, shadow=0)
    c.tape(E(580, 440, 22, 12, seed=65), ROSE, 0.6, shadow=0)
    _baguette(c, 560, 600, 52, 270, 28, seed=69)                         # hugged baguette
    c.tape(E(370, 660, 58, 118, rot=-40, seed=66), TAN, 0.95, torn="all")  # arms over it
    c.tape(E(635, 690, 58, 118, rot=35, seed=67), TAN, 0.95, torn="all")
    return c.image()


def _baguette(c, x, y, rx, ry, rot, seed=0):
    c.tape(E(x, y, rx, ry, rot=rot, seed=seed), BREAD, 0.95, torn="all")
    for k in (-0.55, -0.18, 0.2, 0.55):
        yy = y + k * ry
        p = STRIP(x - rx * 0.55, yy + rx * 0.4, x + rx * 0.55, yy - rx * 0.4, rx * 0.26)
        c.tape(ROT(p, rot, x, y), (176, 108, 54), 0.75, shadow=0.04)
        c.tape(ROT([(px + 4, py - 6) for px, py in p], rot, x, y), (246, 218, 160), 0.5, shadow=0)


def baguette():
    c = Collage(320)
    _baguette(c, 500, 500, 78, 360, 24, seed=1)
    return c.image()


def tulips():
    c = Collage(316)
    c.tape(STRIP(470, 880, 490, 430, 16), STEM, 0.9)
    c.tape(STRIP(560, 880, 610, 500, 16), STEM, 0.9)
    c.tape(E(420, 720, 38, 130, rot=-28, seed=70), LEAF, 0.9, torn="all")
    c.tape(E(640, 740, 38, 120, rot=26, seed=71), LEAF, 0.9, torn="all")
    for (x, y, col, seed) in [(490, 400, ROSE, 72), (612, 480, CORAL, 76)]:
        c.tape(E(x - 32, y, 52, 92, rot=-16, seed=seed), col, 0.88, torn="all")
        c.tape(E(x + 32, y, 52, 92, rot=16, seed=seed + 1), col, 0.88, torn="all")
        c.tape(E(x, y + 12, 48, 86, seed=seed + 2), tuple(min(255, v + 12) for v in col), 0.9, torn="all")
    return c.image()


def cherries():
    c = Collage(317)
    c.tape(STRIP(420, 560, 525, 290, 12), STEM, 0.9)
    c.tape(STRIP(590, 530, 525, 290, 12), STEM, 0.9)
    c.tape(E(600, 270, 95, 40, rot=-22, seed=80), LEAF, 0.9, torn="all")
    c.tape(E(420, 650, 95, seed=81), CHERRY, 0.93, torn="all")
    c.tape(E(595, 620, 95, seed=82), CHERRY, 0.93, torn="all")
    c.tape(E(395, 620, 26, 15, rot=-30, seed=83), (246, 196, 190), 0.75, shadow=0)
    c.tape(E(570, 590, 26, 15, rot=-30, seed=84), (246, 196, 190), 0.75, shadow=0)
    return c.image()


GOLD = (214, 176, 92)
PEAR = (226, 186, 88)
WOOD = (204, 158, 108)
SKIN = (246, 214, 190)
BEIGE = (222, 198, 152)
FROST = (242, 180, 192)
FROST2 = (226, 146, 162)
MINTDOT = (140, 186, 128)
LILAC = (206, 192, 226)


def cardigan():
    c = Collage(330)
    knit = (247, 238, 214)
    rib = dict(pat="stripe", pcol=(232, 220, 192), pangle=0, pperiod=14, pwidth=0.4)
    for sx in (-1, 1):  # sleeves
        c.tape([(500 + sx * 190, 255), (500 + sx * 330, 320), (500 + sx * 400, 700), (500 + sx * 300, 720),
                (500 + sx * 250, 420)], knit, 0.95, torn="all")
        c.tape(STRIP(500 + sx * 395, 700, 500 + sx * 302, 718, 52), knit, 0.95, **rib)
        c.tape(E(500 + sx * 320, 560, 38, 78, rot=sx * 12, seed=330 + sx), (150, 98, 60), 0.92, torn="all")
    c.tape([(310, 255), (690, 255), (700, 760), (300, 760)], knit, 0.96, torn=[1, 3], crease=True)
    c.tape(STRIP(305, 765, 695, 765, 50), knit, 0.95, **rib)
    c.tape(E(500, 255, 85, 30, seed=331), (236, 224, 196), 0.95, **rib)
    c.tape([(510, 282), (688, 272), (692, 380), (510, 388)], BLUE, 0.9, torn=[1])        # blue yoke
    c.tape(R(405, 470, 180, 110), BLUE, 0.9)                                             # blue panel
    for (x, y, s_) in [(560, 340, 1), (630, 330, 1), (360, 480, 1.3), (420, 485, 1.3), (470, 470, 1.3)]:
        c.tape(E(x, y, 22 * s_, 15 * s_, seed=int(x + y)), WHITE, 0.95, shadow=0.08)     # little geese
        c.tape(E(x + 16 * s_, y - 16 * s_, 9 * s_, seed=int(x)), WHITE, 0.95, shadow=0.05)
        c.tape(E(x + 26 * s_, y - 15 * s_, 6 * s_, 4 * s_, seed=int(y)), ORANGE_B, 0.9, shadow=0)
    for x in (340, 395, 450):
        c.tape(HEART(x, 335, 22), RED, 0.92, shadow=0.08)
    for x in (540, 580, 620, 660):
        c.tape(HEART(x, 430, 14), NAVY, 0.9, shadow=0.05)
    for x in (555, 615, 675):
        c.tape(E(x, 510, 20, seed=x), RED, 0.92, shadow=0.08)
        c.tape(E(x + 8, 486, 9, 5, rot=-30, seed=x + 1), LEAF, 0.9, shadow=0)
    c.tape(STRIP(312, 640, 690, 640, 46), knit, 0.92, pat="check", pcol=NAVY, pperiod=18)
    c.tape(STRIP(312, 590, 690, 590, 16), knit, 0.9, pat="dot", pcol=RED, pperiod=22, pwidth=0.45, shadow=0.05)
    c.tape(STRIP(500, 270, 500, 760, 6), (226, 214, 186), 0.8, shadow=0)
    for y in (320, 420, 520, 620, 710):
        c.tape(E(500, y, 10, seed=y), RED, 0.95, shadow=0.1)
    return c.image()


ORANGE_B = (236, 150, 70)


def cherry_cake():
    c = Collage(331)
    side = [(170, 450), (830, 450)] + [(500 + 330 * math.cos(math.radians(a)), 640 + 115 * math.sin(math.radians(a)))
                                       for a in range(0, 181, 6)]
    c.tape(side, (246, 206, 210), 0.95, torn="all")
    c.tape(LACE(500, 450, 350, 132, bumps=44, depth=0.06), FROST2, 0.92, torn="all")
    c.tape(E(500, 445, 315, 112, seed=2), FROST, 0.95, torn="all", crease=True)
    spots = [(330, 430), (420, 400), (520, 395), (620, 410), (690, 450), (380, 480), (480, 470), (590, 480)]
    for i, (x, y) in enumerate(spots):
        c.tape(E(x, y + 10, 38, 26, seed=10 + i), WHITE, 0.95, shadow=0.1)
        c.tape(STRIP(x + 4, y - 18, x + 14, y - 52, 5), (110, 70, 50), 0.85, shadow=0)
        c.tape(E(x, y - 10, 24, seed=20 + i), CHERRY, 0.95, shadow=0.1)
    return c.image()


def heart_cake():
    c = Collage(332)
    c.tape(E(500, 600, 380, 200, seed=1), WHITE, 0.95, torn="all", pat="dot", pcol=BLUE, pperiod=34, pwidth=0.3)
    c.tape(E(500, 590, 320, 160, seed=2), (251, 249, 244), 0.95, shadow=0.05)
    c.tape(HEART(500, 560, 255), FROST2, 0.95, torn="all")
    c.tape(HEART(500, 520, 255), FROST, 0.95, torn="all", crease=True)
    c.tape([(600, 470), (760, 430), (745, 560), (600, 520)], BUTTERCREAM, 0.95,
           pat="stripe", pcol=(240, 210, 120), pangle=90, pperiod=26, pwidth=0.4)       # cut slice
    for (x, y) in [(330, 390), (420, 360), (560, 370), (360, 520), (500, 640), (640, 590)]:
        c.tape(E(x, y, 22, seed=x + y), MINTDOT, 0.95, shadow=0.1)
        c.tape(E(x - 5, y - 6, 7, seed=x), WHITE, 0.8, shadow=0)
    return c.image()


def cake_slice():
    c = Collage(333)
    c.tape([(380, 610), (620, 570), (650, 700), (360, 730)], LILAC, 0.92, torn=[0])          # server blade
    c.tape(STRIP(630, 630, 930, 430, 40), LILAC, 0.92, torn=[1, 3])
    c.tape([(400, 440), (560, 455), (560, 640), (400, 640)], FROST, 0.95,
           pat="stripe", pcol=BUTTERCREAM, pangle=90, pperiod=48, pwidth=0.45)             # layers
    c.tape([(560, 455), (640, 400), (640, 600), (560, 640)], (248, 214, 220), 0.95)
    c.tape([(400, 440), (480, 390), (640, 400), (560, 455)], FROST2, 0.95)
    c.tape(E(520, 375, 34, seed=5), MINTDOT, 0.95, shadow=0.12)
    return c.image()


def rocking_horse():
    c = Collage(334)
    c.tape(ARC(500, 130, 68, 48, -90, 270, n=60), GOLD, 0.95)
    c.tape(STRIP(500, 195, 500, 300, 10), GOLD, 0.9, shadow=0.05)
    c.tape(ARC(500, 260, 470, 430, 52, 128), (244, 232, 210), 0.95, pat="dot", pcol=RED, pperiod=24, pwidth=0.4)
    mane = (170, 118, 104)
    c.tape(E(255, 470, 45, 100, rot=35, seed=1), mane, 0.9, torn="all")                      # tail
    for x1, x2 in ((330, 300), (390, 380), (560, 590), (620, 670)):
        c.tape(STRIP(x1, 470, x2, 680, 26), (244, 236, 222), 0.95)                            # legs
    c.tape(E(470, 460, 220, 88, seed=2), (246, 238, 224), 0.96, torn="all")                   # body
    c.tape([(600, 440), (690, 300), (750, 320), (680, 480)], (246, 238, 224), 0.96)           # neck
    c.tape(E(745, 310, 78, 46, rot=28, seed=3), (246, 238, 224), 0.96, torn="all")            # head
    c.tape([(700, 270), (712, 215), (735, 275)], (246, 238, 224), 0.95)
    for k in range(4):
        c.tape(E(640 + k * 22, 410 - k * 38, 26, 18, rot=-50, seed=10 + k), mane, 0.9)
    c.tape(R(470, 405, 120, 62, -3), RED, 0.92, torn=[2])                                     # saddle
    c.tape(E(470, 405, 18, seed=4), GOLD, 0.95, shadow=0.05)
    c.tape(STRIP(690, 300, 770, 330, 8), RED, 0.9, shadow=0.05)                               # bridle
    c.tape([(430, 650), (470, 560), (510, 650)], LEAF, 0.92)                                  # tiny tree
    c.tape(R(560, 625, 60, 50), RED, 0.92, shadow=0.1)                                        # tiny gift
    c.tape(STRIP(560, 600, 560, 650, 8), GOLD, 0.9, shadow=0)
    return c.image()


def _pear(c, x, y, s, seed):
    c.tape(E(x, y, 95 * s, 100 * s, seed=seed), PEAR, 0.94, torn="all")
    c.tape(E(x - 5 * s, y - 95 * s, 60 * s, 70 * s, seed=seed + 1), PEAR, 0.94, torn="all")
    c.tape(STRIP(x - 5 * s, y - 160 * s, x + 10 * s, y - 200 * s, 9 * s), (120, 86, 56), 0.9, shadow=0.05)
    c.tape(E(x - 30 * s, y - 20 * s, 26 * s, 40 * s, rot=-20, seed=seed + 2), (240, 214, 140), 0.6, shadow=0)


def pear_plate():
    c = Collage(335)
    c.tape(E(500, 560, 360, 250, seed=1), WHITE, 0.95, torn="all", pat="dot", pcol=RED, pperiod=36, pwidth=0.3)
    c.tape(E(500, 555, 290, 195, seed=2), (251, 249, 244), 0.95, shadow=0.05)
    _pear(c, 420, 560, 1.0, 10)
    _pear(c, 560, 500, 0.9, 20)
    c.tape(E(640, 640, 90, 105, rot=20, seed=30), PEAR, 0.94, torn="all")                     # pear half
    c.tape(E(645, 645, 70, 85, rot=20, seed=31), (250, 238, 204), 0.95)
    c.tape(E(650, 650, 14, 22, rot=20, seed=32), (150, 104, 64), 0.9, shadow=0.05)
    c.tape(R(760, 760, 250, 210, 14), NAVY, 0.9, pat="check", pcol=WHITE, pperiod=30, torn=[1, 2])  # napkin
    for dx in (-18, -6, 6, 18):
        c.tape(STRIP(230 + dx, 600, 250 + dx, 690, 7), METAL, 0.95, shadow=0.1)
    c.tape(STRIP(240, 690, 150, 850, 22), METAL, 0.95, shadow=0.1)
    return c.image()


def white_cat_yarn():
    c = Collage(336)
    fur = (250, 248, 244)
    tabby = (224, 178, 124)
    c.tape(E(800, 700, 125, 40, rot=18, seed=1), fur, 0.96, torn="all")                      # tail
    c.tape(E(850, 718, 34, 24, rot=18, seed=2), tabby, 0.85, shadow=0)
    c.tape(E(590, 620, 235, 135, rot=-6, seed=3), fur, 0.96, torn="all", crease=True)         # body
    c.tape(E(660, 575, 55, 38, seed=4), tabby, 0.75, shadow=0)                                # tabby patch
    c.tape(E(540, 455, 44, 66, rot=12, seed=5), fur, 0.96, torn="all")                        # raised paw
    c.tape(E(545, 422, 24, 17, seed=6), (214, 150, 140), 0.85, shadow=0)
    c.tape([(268, 470), (282, 360), (350, 440)], fur, 0.96)                                   # ears
    c.tape([(420, 445), (452, 345), (470, 455)], fur, 0.96)
    c.tape([(284, 452), (292, 392), (330, 440)], (238, 180, 186), 0.8, shadow=0)
    c.tape([(430, 440), (450, 382), (458, 446)], (238, 180, 186), 0.8, shadow=0)
    c.tape(E(370, 520, 125, 108, seed=7), fur, 0.97, torn="all")                              # head
    c.tape(E(420, 450, 48, 30, rot=-20, seed=11), tabby, 0.75, shadow=0)                      # head patch
    for x in (328, 412):
        c.tape(E(x, 515, 19, 15, seed=x), (126, 186, 176), 0.95, shadow=0.05)
        c.tape(E(x, 515, 5, 12, seed=x + 1), (40, 40, 46), 0.95, shadow=0)
    c.tape(E(370, 552, 10, 7, seed=8), (226, 150, 160), 0.95, shadow=0)
    for dy in (-4, 12):
        c.tape(STRIP(300, 560 + dy, 230, 548 + dy * 1.6, 4), (196, 192, 186), 0.8, shadow=0)
        c.tape(STRIP(440, 560 + dy, 510, 548 + dy * 1.6, 4), (196, 192, 186), 0.8, shadow=0)
    c.tape(E(300, 770, 135, seed=9), BLUE, 0.92, torn="all", pat="stripe", pcol=(176, 204, 236),
           pangle=35, pperiod=20, pwidth=0.35)                                                # yarn ball
    for p, q in [((400, 690), (530, 470)), ((530, 470), (640, 570)), ((640, 570), (700, 730)), ((700, 730), (630, 820))]:
        c.tape(STRIP(p[0], p[1], q[0], q[1], 8), BLUE, 0.9, shadow=0.08)
    return c.image()


def bowls():
    c = Collage(337)

    def bowl(cx, cy, rx, ry, rot, seed):
        pts = [(cx + rx * math.cos(math.radians(a)), cy + ry * math.sin(math.radians(a))) for a in range(0, 181, 6)]
        c.tape(ROT(pts, rot, cx, cy), WHITE, 0.96, torn="all")
        c.tape(ROT(STRIP(cx - rx + 18, cy + 22, cx + rx - 18, cy + 22, 16), rot, cx, cy), RED, 0.88, torn=[1, 3])
        c.tape(ROT(STRIP(cx - rx + 30, cy + 55, cx + rx - 30, cy + 55, 8), rot, cx, cy), RED, 0.85, shadow=0.05)

    bowl(500, 560, 250, 230, 0, 1)
    c.tape(E(500, 560, 250, 40, seed=5), (238, 234, 228), 0.9)
    bowl(510, 430, 230, 210, -8, 2)
    return c.image()


def necklace():
    c = Collage(338)
    pts = [(500 + 230 * math.sin(math.radians(a)), 180 + 470 * (1 - math.cos(math.radians(a * 0.5))))
           for a in range(-180, 181, 12)]
    for p, q in zip(pts, pts[1:]):
        c.tape(STRIP(p[0], p[1], q[0] - (q[0] - p[0]) * 0.25, q[1] - (q[1] - p[1]) * 0.25, 10), GOLD, 0.92, shadow=0.08)
    c.tape(E(500, 650, 20, seed=1), GOLD, 0.95)
    c.tape(HEART(500, 760, 110), (110, 168, 92), 0.94, torn="all")
    c.tape(E(470, 725, 22, 12, rot=-30, seed=2), (200, 230, 180), 0.7, shadow=0)
    return c.image()


def storybook():
    c = Collage(339)
    c.tape(R(510, 520, 420, 560, -4), (238, 232, 218), 0.95, torn=[1])                        # pages
    c.tape(R(495, 510, 420, 560, -4), RED, 0.95, torn=[2], crease=True)                       # cover
    c.tape(ROT(STRIP(300, 240, 300, 790, 26), -4, 495, 510), (172, 52, 52), 0.8, shadow=0)
    c.tape(R(500, 360, 300, 46, -4), (250, 236, 214), 0.9)                                    # title band
    c.tape(R(500, 560, 280, 250, -4), (250, 240, 216), 0.95)                                  # picture
    c.tape(R(500, 540, 230, 180, -4), (186, 212, 232), 0.9, shadow=0.05)
    c.tape(R(450, 560, 50, 120, -4), (244, 226, 160), 0.9, shadow=0.05)                       # little door
    c.tape([(540, 640), (580, 540), (620, 640)], RED, 0.92, shadow=0.08)                      # girl in red
    c.tape(E(580, 525, 22, seed=3), SKIN, 0.95, shadow=0.05)
    return c.image()


def flower_buds():
    c = Collage(340)
    for (x, y, col, stem_end, seed) in [(430, 330, ROSE, (470, 520), 1), (560, 620, CORAL, (600, 820), 5)]:
        c.tape(STRIP(x + 10, y + 60, stem_end[0], stem_end[1], 14), STEM, 0.9)
        c.tape(E((x + stem_end[0]) / 2 + 40, (y + stem_end[1]) / 2 + 20, 50, 22, rot=-30, seed=seed), LEAF, 0.9)
        c.tape(E(x, y, 105, 110, seed=seed + 1), col, 0.9, torn="all", crease=True)
        c.tape(E(x - 30, y + 10, 50, 80, rot=-20, seed=seed + 2), tuple(min(255, v + 14) for v in col), 0.8)
        c.tape([(x - 40, y + 80), (x + 10, y + 50), (x + 50, y + 85), (x, y + 110)], LEAF, 0.9)
    return c.image()


def doll_girl():
    c = Collage(341)
    c.tape(STRIP(450, 700, 445, 860, 46), SKIN, 0.95)                                         # legs
    c.tape(STRIP(550, 700, 555, 860, 46), SKIN, 0.95)
    c.tape(STRIP(445, 790, 445, 860, 50), WHITE, 0.95, pat="stripe", pcol=(230, 226, 218), pperiod=10)
    c.tape(STRIP(555, 790, 555, 860, 50), WHITE, 0.95, pat="stripe", pcol=(230, 226, 218), pperiod=10)
    c.tape(E(430, 885, 48, 22, seed=1), CAT, 0.95)
    c.tape(E(570, 885, 48, 22, seed=2), CAT, 0.95)
    c.tape(STRIP(410, 450, 330, 560, 38), SKIN, 0.95)                                         # arms
    c.tape(STRIP(590, 450, 650, 330, 38), SKIN, 0.95)                                         # waving
    c.tape(E(500, 470, 105, 110, seed=3), SKIN, 0.96)                                         # torso
    c.tape(R(500, 440, 190, 56), BEIGE, 0.95, pat="stripe", pcol=(206, 178, 128), pangle=90, pperiod=14)
    c.tape([(400, 560), (600, 560), (690, 730), (310, 730)], BEIGE, 0.95, torn=[2],
           pat="stripe", pcol=(208, 182, 134), pangle=90, pperiod=40, pwidth=0.2)             # skirt
    c.tape(E(500, 290, 100, 102, seed=4), SKIN, 0.96, torn="all")                             # head
    c.tape(LACE(500, 230, 110, 70, bumps=10, depth=0.08), (226, 194, 136), 0.95)              # hair
    c.tape(E(500, 160, 60, 50, seed=5), (226, 194, 136), 0.95)                                # bun
    bow(c, 500, 120, 0.42, BEIGE)
    for x in (465, 535):
        c.tape(E(x, 300, 9, 11, seed=x), CAT, 0.95, shadow=0.05)
    c.tape(E(445, 330, 18, 10, seed=6), ROSE, 0.6, shadow=0)
    c.tape(E(555, 330, 18, 10, seed=7), ROSE, 0.6, shadow=0)
    c.tape(E(500, 342, 10, 6, seed=8), (214, 110, 110), 0.9, shadow=0)
    return c.image()


def plaque(w=820, h=300):
    c = Collage(342)
    x0, x1, y0, y1 = 500 - w / 2, 500 + w / 2, 500 - h / 2, 500 + h / 2
    k = 46
    outer = [(x0 + k, y0), (x1 - k, y0), (x1, y0 + k), (x1, y1 - k), (x1 - k, y1), (x0 + k, y1), (x0, y1 - k), (x0, y0 + k)]
    c.tape(outer, (234, 214, 160), 0.95, torn="all")
    m = 26
    inner = [(x0 + k + m, y0 + m), (x1 - k - m, y0 + m), (x1 - m, y0 + k + m), (x1 - m, y1 - k - m),
             (x1 - k - m, y1 - m), (x0 + k + m, y1 - m), (x0 + m, y1 - k - m), (x0 + m, y0 + k + m)]
    c.tape(inner, (252, 246, 228), 0.96, shadow=0.08)
    for x in (x0 + 70, x1 - 70):
        c.tape(HEART(x, 500, 22), BLUE, 0.9, shadow=0.05)
    return c.image()


def brioche_board():
    c = Collage(343)
    c.tape(R(830, 650, 170, 56), WOOD, 0.95, torn=[1])                                        # handle
    c.tape(E(480, 650, 340, 140, seed=1), WOOD, 0.95, torn="all", pat="stripe", pcol=(190, 142, 94),
           pangle=4, pperiod=30, pwidth=0.15)
    c.tape(ROUND(400, 520, 170, 120, p=0.6), (176, 104, 56), 0.95, torn="all", crease=True)  # loaf
    c.tape(ROUND(400, 500, 150, 70, p=0.6), (206, 140, 78), 0.6, shadow=0)
    for i, x in enumerate((585, 640, 695)):
        c.tape(E(x, 600, 46, 92, rot=-12, seed=10 + i), (178, 108, 58), 0.95)
        c.tape(E(x + 4, 604, 36, 80, rot=-12, seed=20 + i), (248, 224, 168), 0.95, shadow=0.05)
    c.tape(R(700, 760, 120, 64, -4), (250, 228, 128), 0.95, torn=[0])                         # butter
    c.tape(STRIP(330, 830, 560, 850, 26), METAL, 0.95, shadow=0.12)                           # knife
    c.tape(STRIP(200, 818, 330, 830, 30), (176, 112, 62), 0.95, shadow=0.12)
    return c.image()


def wicker_basket():
    c = Collage(344)
    c.tape(ARC(500, 540, 235, 205, 180, 360), (200, 156, 90), 0.95, torn=[0])                 # handle
    c.tape([(240, 470), (430, 510), (330, 620)], WHITE, 0.95, torn=[0], pat="dot", pcol=RED, pperiod=22, pwidth=0.3)
    c.tape([(760, 470), (570, 510), (670, 620)], WHITE, 0.95, torn=[0], pat="dot", pcol=RED, pperiod=22, pwidth=0.3)
    c.tape([(280, 530), (720, 530), (680, 820), (320, 820)], (214, 174, 104), 0.95, torn=[2],
           pat="grid", pcol=(178, 132, 70), pperiod=34, pwidth=0.9, crease=True)
    c.tape(STRIP(282, 545, 718, 545, 30), (196, 152, 86), 0.92, pat="stripe", pcol=(222, 186, 120), pangle=60, pperiod=16)
    c.tape(R(500, 680, 150, 70, -3), (252, 246, 232), 0.95, torn=[1, 3])
    c.tape(HEART(500, 680, 22), RED, 0.9, shadow=0.05)
    return c.image()


def crown_bread():
    c = Collage(345)
    for i in range(10):
        a = 2 * math.pi * i / 10
        x, y = 500 + 210 * math.cos(a), 560 + 190 * math.sin(a)
        c.tape(E(x, y, 95, 75, rot=math.degrees(a) + 90, seed=i), (204, 128, 62) if i % 2 else (222, 150, 76),
               0.95, torn="all")
        c.tape(E(x - 10, y - 18, 34, 18, rot=math.degrees(a) + 90, seed=20 + i), (240, 196, 130), 0.6, shadow=0)
    bow(c, 500, 330, 0.75, (44, 36, 36))
    return c.image()
