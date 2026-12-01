"""Procedural washi-tape collage renderer (follows sherlyryn/make-tape-collage style rules).

Each motif is a list of tape pieces drawn onto a transparent RGBA layer:
translucent fibrous tape, hand-torn + clean edges, narrow contact shadows,
overlap darkening, simple washi patterns (stripe / dot / grid / check).
No drawn outlines: structure comes only from tape planes and overlaps.
"""
import math
import random

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

SIZE = 1000  # motif canvas (square, transparent)
SS = 2       # supersampling for polygon masks


# ---------------------------------------------------------------- shapes
def R(cx, cy, w, h, rot=0):
    a = math.radians(rot)
    ca, sa = math.cos(a), math.sin(a)
    pts = [(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)]
    return [(cx + x * ca - y * sa, cy + x * sa + y * ca) for x, y in pts]


def E(cx, cy, rx, ry=None, rot=0, n=36, wobble=0.0, seed=None):
    ry = rx if ry is None else ry
    rnd = random.Random(seed)
    a = math.radians(rot)
    ca, sa = math.cos(a), math.sin(a)
    out = []
    ph = rnd.random() * 6.28
    for i in range(n):
        t = 2 * math.pi * i / n
        k = 1 + wobble * math.sin(3 * t + ph) * 0.5 + wobble * (rnd.random() - 0.5) * 0.3
        x, y = rx * math.cos(t) * k, ry * math.sin(t) * k
        out.append((cx + x * ca - y * sa, cy + x * sa + y * ca))
    return out


def SCALLOP(cx, cy, rx, ry, bumps=14, depth=0.06, n=180):
    out = []
    for i in range(n):
        t = 2 * math.pi * i / n
        k = 1 + depth * abs(math.sin(bumps * t / 2))
        # rounded-rect superellipse
        c, s = math.cos(t), math.sin(t)
        x = rx * k * np.sign(c) * abs(c) ** 0.45
        y = ry * k * np.sign(s) * abs(s) ** 0.45
        out.append((cx + x, cy + y))
    return out


def HEART(cx, cy, s, rot=0):
    a = math.radians(rot)
    ca, sa = math.cos(a), math.sin(a)
    out = []
    for i in range(48):
        t = 2 * math.pi * i / 48
        x = 16 * math.sin(t) ** 3
        y = -(13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t))
        x, y = x * s / 16, y * s / 16
        out.append((cx + x * ca - y * sa, cy + x * sa + y * ca))
    return out


def STRIP(x1, y1, x2, y2, w):
    """Narrow tape strip between two points."""
    dx, dy = x2 - x1, y2 - y1
    L = math.hypot(dx, dy) or 1
    nx, ny = -dy / L * w / 2, dx / L * w / 2
    return [(x1 + nx, y1 + ny), (x2 + nx, y2 + ny), (x2 - nx, y2 - ny), (x1 - nx, y1 - ny)]


# ---------------------------------------------------------------- noise
def smooth_noise(h, w, scale, rng):
    sh, sw = max(2, h // scale), max(2, w // scale)
    small = Image.fromarray((rng.random((sh, sw)) * 255).astype(np.uint8))
    big = small.resize((w, h), Image.BICUBIC).filter(ImageFilter.GaussianBlur(scale / 3))
    return np.asarray(big, dtype=np.float32) / 255.0 - 0.5


def fiber_layer(h, w, rng, count, length=(6, 30), width=1, blur=0.6):
    img = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(img)
    for _ in range(count):
        x, y = rng.random() * w, rng.random() * h
        a = rng.random() * math.pi
        L = rng.uniform(*length)
        pts = [(x, y)]
        for _ in range(3):
            a += rng.normal(0, 0.35)
            x += math.cos(a) * L / 3
            y += math.sin(a) * L / 3
            pts.append((x, y))
        d.line(pts, fill=int(rng.uniform(90, 255)), width=width)
    return np.asarray(img.filter(ImageFilter.GaussianBlur(blur)), dtype=np.float32) / 255.0


# ---------------------------------------------------------------- edges
def roughen(pts, torn, rng, amp=6.0, step=7.0):
    """Subdivide polygon; torn edges get a slowly-varying jagged contour."""
    out = []
    n = len(pts)
    many = n > 8  # curves: torn applies to whole outline lightly
    for i in range(n):
        p, q = pts[i], pts[(i + 1) % n]
        L = math.hypot(q[0] - p[0], q[1] - p[1])
        is_torn = (torn == "all") or (isinstance(torn, (list, tuple, set)) and i in torn)
        segs = max(1, int(L / step))
        nx, ny = (-(q[1] - p[1]) / (L or 1), (q[0] - p[0]) / (L or 1))
        phase = rng.random() * 10
        for s in range(segs):
            t = s / segs
            x, y = p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t
            if is_torn:
                a = amp * (0.25 if many else 1.0)
                off = a * (0.55 * math.sin(phase + t * L / 23) + 0.45 * rng.gauss(0, 0.6))
            else:
                off = rng.gauss(0, 0.35)
            out.append((x + nx * off, y + ny * off))
    return out


def poly_mask(pts, size=SIZE):
    img = Image.new("L", (size * SS, size * SS), 0)
    ImageDraw.Draw(img).polygon([(x * SS, y * SS) for x, y in pts], fill=255)
    img = img.resize((size, size), Image.LANCZOS)
    return np.asarray(img, dtype=np.float32) / 255.0


# ---------------------------------------------------------------- patterns
def pattern_mask(kind, h, w, rng, angle=0, period=22, width=0.35):
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    a = math.radians(angle)
    u = xx * math.cos(a) + yy * math.sin(a)
    v = -xx * math.sin(a) + yy * math.cos(a)
    if kind == "stripe":
        f = (u / period) % 1.0
        m = (f < width).astype(np.float32)
    elif kind == "dot":
        fu = (u / period) % 1.0 - 0.5
        fv = (v / period) % 1.0 - 0.5
        r = np.sqrt(fu ** 2 + fv ** 2)
        m = np.clip((width * 0.5 - r) * period * 0.9, 0, 1)
    elif kind == "grid":
        fu = (u / period) % 1.0
        fv = (v / period) % 1.0
        m = ((fu < width * 0.35) | (fv < width * 0.35)).astype(np.float32)
    elif kind == "check":
        fu = np.floor(u / period) % 2
        fv = np.floor(v / period) % 2
        m = 0.55 * fu + 0.55 * fv
        m = np.clip(m, 0, 1)
    elif kind == "speck":  # random crumbs / chips / grains
        img = Image.new("L", (w, h), 0)
        d = ImageDraw.Draw(img)
        for _ in range(int(w * h / (period * period))):
            x, y = rng.random() * w, rng.random() * h
            r = rng.uniform(width * 0.6, width * 1.3) * period * 0.25
            d.ellipse([x - r, y - r * rng.uniform(0.6, 1), x + r, y + r], fill=255)
        m = np.asarray(img.filter(ImageFilter.GaussianBlur(0.8)), dtype=np.float32) / 255.0
    else:
        m = np.zeros((h, w), np.float32)
    # hand-printed look: break up the pattern a little
    m = m * (0.8 + 0.4 * (smooth_noise(h, w, 40, rng) + 0.5))
    return np.clip(m, 0, 1)


# ---------------------------------------------------------------- canvas
class Collage:
    def __init__(self, seed=1):
        self.rng = np.random.default_rng(seed)
        self.prng = random.Random(seed)
        self.rgb = np.zeros((SIZE, SIZE, 3), np.float32)
        self.a = np.zeros((SIZE, SIZE), np.float32)

    def _over(self, col, alpha):
        """Composite col (HxWx3, 0-1) with alpha onto layer; overlap darkens slightly."""
        under = self.a[..., None]
        # translucent tape over tape: multiply-ish darkening where something lies beneath
        mixed = col * (1 - 0.10 * under) + col * self.rgb * 0.10 * under
        out_a = alpha + self.a * (1 - alpha)
        num = mixed * alpha[..., None] + self.rgb * self.a[..., None] * (1 - alpha[..., None])
        self.rgb = np.where(out_a[..., None] > 1e-5, num / np.maximum(out_a[..., None], 1e-5), 0)
        self.a = out_a

    def tape(self, pts, color, alpha=0.9, torn=(), pat=None, pcol=None, pangle=0,
             pperiod=22, pwidth=0.35, shadow=0.20, crease=False, fiber=1.0):
        rng = self.rng
        pts = roughen(pts, torn, self.prng)
        m = poly_mask(pts)
        ys, xs = np.nonzero(m > 0.01)
        if len(xs) == 0:
            return
        y0, y1 = max(0, ys.min() - 12), min(SIZE, ys.max() + 14)
        x0, x1 = max(0, xs.min() - 12), min(SIZE, xs.max() + 14)
        h, w = y1 - y0, x1 - x0
        mm = m[y0:y1, x0:x1]

        # edge fuzz: fibres poking out / translucent rim
        fuzz = fiber_layer(h, w, rng, int(h * w / 900), length=(3, 9), blur=0.5)
        edge = np.clip(np.asarray(Image.fromarray((mm * 255).astype(np.uint8))
                                  .filter(ImageFilter.GaussianBlur(2.2)), np.float32) / 255.0, 0, 1)
        rim = np.clip(1 - np.abs(edge - 0.5) * 2, 0, 1)
        mm = np.clip(mm * (1 - 0.35 * rim * (1 - fuzz)) + 0.25 * rim * fuzz, 0, 1)

        # contact shadow (narrow, soft, offset down-right)
        if shadow:
            sh = Image.fromarray((mm * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(3.0))
            sh = np.asarray(sh, np.float32) / 255.0
            sh = np.roll(np.roll(sh, 3, axis=0), 2, axis=1) * shadow
            sub_a = self.a[y0:y1, x0:x1]
            sub = self.rgb[y0:y1, x0:x1]
            dark = np.array([0.35, 0.30, 0.26], np.float32)
            na = sh + sub_a * (1 - sh)
            nc = (dark * sh[..., None] + sub * sub_a[..., None] * (1 - sh[..., None])) / np.maximum(na[..., None], 1e-5)
            self.rgb[y0:y1, x0:x1] = nc
            self.a[y0:y1, x0:x1] = na

        base = np.array(color, np.float32) / 255.0
        col = np.ones((h, w, 3), np.float32) * base
        # mild analog pigment variation + fibres
        var = smooth_noise(h, w, 60, rng) * 0.07 + smooth_noise(h, w, 12, rng) * 0.03
        col *= (1 + var)[..., None]
        fib = fiber_layer(h, w, rng, int(h * w / 260 * fiber), length=(5, 26), blur=0.7)
        col = col * (1 - 0.06 * fib[..., None]) + 0.06 * fib[..., None]  # pale fibres
        fib2 = fiber_layer(h, w, rng, int(h * w / 1400 * fiber), length=(8, 30), blur=0.6)
        col *= (1 - 0.05 * fib2)[..., None]

        if pat:
            pm = pattern_mask(pat, h, w, rng, pangle, pperiod, pwidth)
            pc = np.array(pcol, np.float32) / 255.0
            col = col * (1 - pm[..., None] * 0.85) + pc * pm[..., None] * 0.85

        if crease:
            img = Image.new("L", (w, h), 0)
            d = ImageDraw.Draw(img)
            for _ in range(crease if isinstance(crease, int) else 1):
                cx, cy = rng.uniform(0.25, 0.75) * w, rng.uniform(0.25, 0.75) * h
                a = rng.uniform(0, math.pi)
                L = rng.uniform(0.2, 0.45) * min(w, h)
                p1 = (cx - math.cos(a) * L, cy - math.sin(a) * L)
                p2 = (cx + math.cos(a) * L, cy + math.sin(a) * L)
                d.line([p1, p2], fill=255, width=2)
            cr = np.asarray(img.filter(ImageFilter.GaussianBlur(1.2)), np.float32) / 255.0
            hi = np.roll(cr, -2, axis=0)
            col = col * (1 - 0.10 * cr[..., None]) + 0.10 * hi[..., None]

        col = np.clip(col, 0, 1)
        al = mm * alpha * (0.94 + 0.06 * (fib > 0.3))
        # write into sub-window
        full_col = self.rgb.copy()
        full_a = np.zeros_like(self.a)
        full_col[y0:y1, x0:x1] = col
        full_a[y0:y1, x0:x1] = al
        sub = (slice(y0, y1), slice(x0, x1))
        under = self.a[sub][..., None]
        c = full_col[sub]
        mixed = c * (1 - 0.12 * under) + c * self.rgb[sub] * 0.12 * under
        A = full_a[sub]
        out_a = A + self.a[sub] * (1 - A)
        num = mixed * A[..., None] + self.rgb[sub] * self.a[sub][..., None] * (1 - A[..., None])
        self.rgb[sub] = np.where(out_a[..., None] > 1e-5, num / np.maximum(out_a[..., None], 1e-5), 0)
        self.a[sub] = out_a

    def image(self):
        rgba = np.dstack([np.clip(self.rgb, 0, 1), np.clip(self.a, 0, 1)])
        return Image.fromarray((rgba * 255).astype(np.uint8), "RGBA")


# ---------------------------------------------------------------- paper
def paper(w, h, seed=7):
    rng = np.random.default_rng(seed)
    base = np.array([250, 247, 240], np.float32) / 255.0
    img = np.ones((h, w, 3), np.float32) * base
    pulp = smooth_noise(h, w, 9, rng) * 0.022 + smooth_noise(h, w, 3, rng) * 0.016
    broad = smooth_noise(h, w, 300, rng) * 0.006
    img *= (1 + pulp + broad)[..., None]
    f1 = fiber_layer(h, w, rng, int(w * h / 900), length=(6, 22), blur=0.6)
    f2 = fiber_layer(h, w, rng, int(w * h / 26000), length=(40, 110), width=1, blur=1.0)
    img = img * (1 - 0.040 * f1[..., None]) + 0.0
    img = img * (1 - 0.030 * f2[..., None])
    light = fiber_layer(h, w, rng, int(w * h / 1600), length=(5, 18), blur=0.5)
    img = img * (1 - 0.02 * light[..., None]) + 0.02 * light[..., None]
    # sparse neutral inclusions
    inc = np.zeros((h, w), np.float32)
    for _ in range(int(w * h / 90000)):
        y, x = rng.integers(0, h), rng.integers(0, w)
        inc[y, x] = 1
    inc = np.asarray(Image.fromarray((inc * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.9)), np.float32) / 255.0
    img *= (1 - 0.5 * inc)[..., None]
    return Image.fromarray((np.clip(img, 0, 1) * 255).astype(np.uint8), "RGB")


def place(page, motif, box, shadow=True):
    """Fit motif's alpha bbox into box (x, y, w, h), keep aspect, add soft page contact shadow."""
    bb = motif.getchannel("A").point(lambda v: 255 if v > 8 else 0).getbbox()
    m = motif.crop(bb)
    x, y, w, h = box
    s = min(w / m.width, h / m.height)
    m = m.resize((max(1, int(m.width * s)), max(1, int(m.height * s))), Image.LANCZOS)
    ox, oy = x + (w - m.width) // 2, y + (h - m.height) // 2
    if shadow:
        a = m.getchannel("A")
        sh = Image.new("RGBA", m.size, (80, 66, 52, 0))
        sh.putalpha(a.point(lambda v: int(v * 0.16)).filter(ImageFilter.GaussianBlur(5)))
        page.alpha_composite(sh, (ox + 3, oy + 5))
    page.alpha_composite(m, (ox, oy))
    return ox, oy, m.width, m.height
