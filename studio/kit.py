"""Props and sets for the stickman comedy (all flat colour with ink outlines)."""
import math

import numpy as np
import skia

import stick as S
from stick import C, INK, WHITE, clamp, fill, lerp, line, oval, rrect, shape, stroke, text

WALL = '#efe8f6'
WALL_D = '#ddd2ec'
FLOOR = '#d9b58c'
FLOOR_L = '#c79d70'


# ------------------------------------------------------------------------------------------------- rooms
def room(c, ground=1560, ceiling=None, x0=-600, x1=1700, wall=WALL, floor=FLOOR, plank=FLOOR_L, base='#ffffff'):
    c.drawRect(skia.Rect.MakeLTRB(x0, -900, x1, ground), fill(wall))
    if ceiling is not None:
        c.drawRect(skia.Rect.MakeLTRB(x0, -900, x1, ceiling), fill(WALL_D))
        c.drawRect(skia.Rect.MakeLTRB(x0, ceiling, x1, ceiling + 26), fill('#ffffff'))
        line(c, x0, ceiling, x1, ceiling, 7)
        line(c, x0, ceiling + 26, x1, ceiling + 26, 5)
    c.drawRect(skia.Rect.MakeLTRB(x0, ground, x1, ground + 900), fill(floor))
    for k in range(1, 9):
        y = ground + k * k * 9 + 18 * k
        line(c, x0, y, x1, y, 4, plank)
    c.drawRect(skia.Rect.MakeLTRB(x0, ground - 34, x1, ground), fill(base))
    line(c, x0, ground - 34, x1, ground - 34, 5)
    line(c, x0, ground, x1, ground, 7)


def window(c, x, y, w, h, sky='#bfe6ff', sun=True, curtains='#ff9fc0', night=False):
    rrect(c, x - 14, y - 14, w + 28, h + 28, 10, '#ffffff', 7)
    c.drawRect(skia.Rect.MakeXYWH(x, y, w, h), fill('#2c3560' if night else sky))
    if sun and not night:
        c.drawCircle(x + w * 0.7, y + h * 0.3, min(w, h) * 0.16, fill('#ffd84a'))
        for k in range(2):
            oval(c, x + w * (0.25 + 0.4 * k), y + h * (0.62 - 0.2 * k), w * 0.14, h * 0.05, '#ffffff', 0)
    if night:
        c.drawCircle(x + w * 0.7, y + h * 0.3, min(w, h) * 0.12, fill('#f4f1d0'))
    line(c, x + w / 2, y, x + w / 2, y + h, 7)
    line(c, x, y + h / 2, x + w, y + h / 2, 7)
    c.drawRect(skia.Rect.MakeXYWH(x, y, w, h), stroke(INK, 7))
    if curtains:
        for sx in (0, 1):
            cx = x - 40 if sx == 0 else x + w - 30
            shape(c, [(cx, y - 30), (cx + 70, y - 30), (cx + 58 - sx * 0, y + h * 0.5), (cx + 70, y + h + 20),
                      (cx, y + h + 20)], curtains, 6, smooth_k=0.0)
        line(c, x - 70, y - 30, x + w + 70, y - 30, 9)


def frame_pic(c, x, y, w, h, kind=0):
    rrect(c, x, y, w, h, 6, '#ffffff', 7)
    c.drawRect(skia.Rect.MakeXYWH(x + 14, y + 14, w - 28, h - 28), fill(['#9fd8b8', '#ffd0a0', '#b9c8ff'][kind % 3]))
    if kind % 3 == 0:
        shape(c, [(x + 14, y + h - 14), (x + w * 0.4, y + h * 0.4), (x + w * 0.62, y + h * 0.62),
                  (x + w * 0.75, y + h * 0.5), (x + w - 14, y + h - 14)], '#5fae7e', 4)
    elif kind % 3 == 1:
        c.drawCircle(x + w / 2, y + h / 2, min(w, h) * 0.22, fill('#ff7a59'))
    else:
        S.heart(c, x + w / 2, y + h / 2, min(w, h) * 0.18, '#ff5d8f', 4)
    c.drawRect(skia.Rect.MakeXYWH(x + 14, y + 14, w - 28, h - 28), stroke(INK, 5))


def plant(c, x, ground, s=1.0):
    for k, (a, ln) in enumerate(((-30, 150), (-8, 190), (14, 170), (36, 130), (-50, 110))):
        r = math.radians(a)
        tip = (x + math.sin(r) * ln * s, ground - 120 * s - math.cos(r) * ln * s)
        shape(c, [(x, ground - 110 * s), (tip[0] - 26 * s, (ground - 110 * s + tip[1]) / 2), tip,
                  (tip[0] + 26 * s, (ground - 110 * s + tip[1]) / 2)], '#4fb07a', 5 * s, smooth_k=0.2)
    shape(c, [(x - 60 * s, ground - 120 * s), (x + 60 * s, ground - 120 * s), (x + 46 * s, ground),
              (x - 46 * s, ground)], '#e07a4f', 6 * s)


# ------------------------------------------------------------------------------------------------ bedroom
def bed(c, x0=30, x1=600, ground=1560, blanket='#7fa8ff', with_blanket=True, blanket_top=None):
    """Side-on bed: headboard on the left. Returns the mattress top y."""
    top = ground - 230
    rrect(c, x0, ground - 430, 56, 430, 14, '#a8744c', 7)
    rrect(c, x1 - 40, ground - 270, 40, 270, 12, '#a8744c', 7)
    rrect(c, x0 + 40, top + 70, x1 - x0 - 60, 90, 10, '#c48d5f', 7)
    rrect(c, x0 + 46, top, x1 - x0 - 80, 84, 26, '#ffffff', 7)
    for lx in (x0 + 70, x1 - 70):
        rrect(c, lx - 14, ground - 72, 28, 72, 6, '#8d5e3b', 6)
    return top


def pillow(c, x, y, w=190, h=84):
    shape(c, [(x, y + h * 0.5), (x + w * 0.12, y + 4), (x + w * 0.5, y - 6), (x + w * 0.88, y + 4), (x + w, y + h * 0.5),
              (x + w * 0.88, y + h - 2), (x + w * 0.5, y + h + 6), (x + w * 0.12, y + h - 2)], '#fff6d8', 7, smooth_k=0.18)


def blanket(c, x0, x1, top, lump=0.0, col='#7fa8ff', folded=0.0):
    """Blanket over the mattress; lump = body bump height."""
    if folded > 0:
        x0 = lerp(x0, x1 - 140, folded)
    pts = [(x0, top + 70), (x0, top + 18 - lump * 0.6), (lerp(x0, x1, 0.25), top - lump), (lerp(x0, x1, 0.5), top - lump * 0.7),
           (lerp(x0, x1, 0.8), top - lump * 0.45), (x1, top + 10 - lump * 0.2), (x1 + 6, top + 100), (x0, top + 100)]
    shape(c, pts, col, 7, smooth_k=0.12)
    for k in range(3):
        xx = lerp(x0, x1, 0.25 + 0.25 * k)
        S.sparkle(c, xx, top + 50 - lump * 0.3, 11, '#ffffff', 0.9)


def mirror(c, x, y, w, h, ground=1560):
    """Standing mirror: frame (x, y, w, h); returns the glass rect."""
    for sx in (x + 30, x + w - 30):
        line(c, sx, y + h - 20, sx + (-40 if sx < x + w / 2 else 40), ground, 12, '#8a5a3a')
        line(c, sx, y + h - 20, sx + (-40 if sx < x + w / 2 else 40), ground, 5, '#b07a52')
    rrect(c, x, y, w, h, 40, '#b07a52', 8)
    g = (x + 22, y + 22, w - 44, h - 44)
    rrect(c, *g, 28, '#dff1fb', 5)
    return g


def mirror_shine(c, g):
    x, y, w, h = g
    c.save()
    cl = skia.Path()
    cl.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(*g), 28, 28))
    c.clipPath(cl, skia.ClipOp.kIntersect, True)
    for k, (o, wd) in enumerate(((0.15, 26), (0.28, 12))):
        x0 = x + w * o
        c.drawLine(x0, y + h * 0.15, x0 + w * 0.5, y - h * 0.1, stroke('#ffffff', wd, 0.55))
    c.restore()
    rrect(c, *g, 28, None, 6)


def hair_dryer(c, x, y, ang=0.0, s=1.0, on=False, t=0.0):
    """Hand grip at (x, y); the nozzle points along ang (0 = left)."""
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    shape(c, [(-10 * s, 0), (12 * s, 0), (20 * s, -80 * s), (-4 * s, -80 * s)], '#ff5d9e', 5 * s)
    rrect(c, -40 * s, -130 * s, 110 * s, 64 * s, 30 * s, '#ff5d9e', 6 * s)
    rrect(c, -86 * s, -116 * s, 56 * s, 36 * s, 8 * s, '#ff86b6', 5 * s)
    c.drawCircle(46 * s, -98 * s, 18 * s, fill('#ffffff'))
    c.drawCircle(46 * s, -98 * s, 18 * s, stroke(INK, 4 * s))
    if on:
        a = t * 40
        for k in range(3):
            aa = a + k * 2.09
            c.drawLine(46 * s, -98 * s, 46 * s + math.cos(aa) * 14 * s, -98 * s + math.sin(aa) * 14 * s,
                       stroke(INK, 3 * s))
    c.restore()


def air_lines(c, x0, y0, x1, y1, t, n=5, spread=70, col='#9ad7ff'):
    for k in range(n):
        u = ((t * 2.4 + k / n) % 1.0)
        o = (k - (n - 1) / 2) / max(1, n - 1) * spread
        dx, dy = x1 - x0, y1 - y0
        dl = max(1.0, math.hypot(dx, dy))
        px, py = -dy / dl * o, dx / dl * o
        a0 = (x0 + dx * u + px * u, y0 + dy * u + py * u)
        a1 = (x0 + dx * min(1, u + 0.22) + px * u, y0 + dy * min(1, u + 0.22) + py * u)
        wav = math.sin(u * 12 + k) * 8
        c.drawLine(a0[0], a0[1] + wav, a1[0], a1[1] - wav, stroke(col, 7, 1 - u))


# ------------------------------------------------------------------------------------------------- props
def phone(c, x, y, ang=0.0, s=1.0, cracked=0, screen='#4b8bff'):
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    rrect(c, -22 * s, -40 * s, 44 * s, 80 * s, 9 * s, '#23232b', 5 * s)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-16 * s, -33 * s, 32 * s, 64 * s), 5 * s, 5 * s), fill(screen))
    if cracked:
        segs = [((-9, -24), (4, -6)), ((4, -6), (-8, 10)), ((4, -6), (13, 16)), ((-8, 10), (-12, 27)), ((4, -6), (14, -18))]
        if cracked > 1:
            segs += [((-14, -6), (2, 4)), ((2, 4), (10, 28)), ((-4, -30), (-14, -14))]
        for a, b in segs:
            c.drawLine(a[0] * s, a[1] * s, b[0] * s, b[1] * s, stroke('#ffffff', 2.6 * s))
    c.restore()


def keys(c, x, y, ang=0.0, s=1.0):
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    c.drawCircle(0, 0, 15 * s, stroke('#9aa3ad', 6 * s))
    rrect(c, 8 * s, -6 * s, 44 * s, 12 * s, 4 * s, '#ffc233', 4 * s)
    for k in range(3):
        c.drawLine((30 + k * 7) * s, 6 * s, (30 + k * 7) * s, 12 * s, stroke(INK, 3 * s))
    c.restore()


def wallet(c, x, y, ang=0.0, s=1.0):
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    rrect(c, -34 * s, -24 * s, 68 * s, 48 * s, 8 * s, '#8a5a3b', 5 * s)
    c.drawLine(-34 * s, -6 * s, 34 * s, -6 * s, stroke(INK, 3 * s))
    c.restore()


def bottle(c, x, y, ang=0.0, s=1.0):
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    rrect(c, -18 * s, -40 * s, 36 * s, 80 * s, 12 * s, '#7fd1ff', 5 * s)
    rrect(c, -10 * s, -54 * s, 20 * s, 16 * s, 4 * s, '#2f8fd6', 4 * s)
    c.drawRect(skia.Rect.MakeXYWH(-18 * s, -10 * s, 36 * s, 22 * s), fill('#ffffff', 0.8))
    c.restore()


def shades(c, x, y, ang=0.0, s=1.0):
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    for sx in (-1, 1):
        oval(c, sx * 20 * s, 0, 17 * s, 12 * s, '#2b2b33', 4 * s)
    c.drawLine(-4 * s, -3 * s, 4 * s, -3 * s, stroke(INK, 4 * s))
    c.restore()


def lipstick(c, x, y, ang=0.0, s=1.0):
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    rrect(c, -10 * s, -6 * s, 20 * s, 34 * s, 4 * s, '#d9a441', 4 * s)
    shape(c, [(-8 * s, -6 * s), (8 * s, -6 * s), (8 * s, -24 * s), (-2 * s, -32 * s), (-8 * s, -24 * s)], '#e5243b', 4 * s)
    c.restore()


def purse(c, x, y, s=1.0, open_=0.0, col='#b06cff', glow=0.0, t=0.0, eyes=0.0):
    """Tiny handbag; (x, y) = middle of the top edge (strap above). open_ 0..1 opens the flap."""
    w, h = 96 * s, 70 * s
    c.save()
    c.translate(x, y)
    pa = skia.Path()
    pa.moveTo(-w * 0.32, 0)
    pa.cubicTo(-w * 0.3, -62 * s, w * 0.3, -62 * s, w * 0.32, 0)
    c.drawPath(pa, stroke(INK, 8 * s))
    c.drawPath(pa, stroke('#7a3fd0', 4 * s))
    if open_ > 0.01:
        mh = 26 * s * open_
        oval(c, 0, 0, w * 0.46, mh, '#140b2e', 5 * s)
        if glow > 0:
            c.save()
            cl = skia.Path()
            cl.addOval(skia.Rect.MakeLTRB(-w * 0.46, -mh, w * 0.46, mh))
            c.clipPath(cl, skia.ClipOp.kIntersect, True)
            rng = np.random.default_rng(5)
            for k in range(14):
                a = t * 1.5 + k * 0.7
                rr = (k * 7 % 40) * s
                S.sparkle(c, math.cos(a) * rr * 1.6, math.sin(a) * rr * 0.5, (4 + k % 3 * 2) * s, '#fff6a8', glow)
            c.restore()
        if eyes > 0:
            for sx in (-1, 1):
                ex, ey = sx * w * 0.16, -2 * s
                oval(c, ex, ey, 13 * s, 13 * s * eyes, '#ffffff', 3 * s)
                c.drawCircle(ex + 2 * s, ey, 6 * s * eyes, fill(INK))
    rrect(c, -w / 2, 0, w, h, 16 * s, col, 6 * s)
    flap = 1 - open_
    if flap > 0.02:
        shape(c, [(-w / 2, 2 * s), (w / 2, 2 * s), (w / 2 - 8 * s, h * 0.45 * flap + 4 * s), (0, h * 0.62 * flap + 6 * s),
                  (-w / 2 + 8 * s, h * 0.45 * flap + 4 * s)], '#9a52f0', 5 * s)
        c.drawCircle(0, h * 0.55 * flap + 4 * s, 7 * s, fill('#ffd23f'))
        c.drawCircle(0, h * 0.55 * flap + 4 * s, 7 * s, stroke(INK, 3 * s))
    c.restore()


def umbrella(c, x, y, ang=0.0, s=1.0, open_=1.0, col='#ff5d5d'):
    """Handle grip at (x, y); canopy above."""
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    c.drawLine(0, 0, 0, -230 * s, stroke(INK, 7 * s))
    pa = skia.Path()
    pa.moveTo(0, 0)
    pa.quadTo(0, 26 * s, -22 * s, 22 * s)
    c.drawPath(pa, stroke(INK, 7 * s))
    if open_ > 0.05:
        wv = 190 * s * open_
        top = -230 * s
        pts = [(-wv, top + 80 * s)]
        for k in range(5):
            x0 = -wv + 2 * wv * k / 4
            pts.append((x0, top + 80 * s))
        pa = skia.Path()
        pa.moveTo(-wv, top + 80 * s)
        pa.cubicTo(-wv, top - 40 * s, wv, top - 40 * s, wv, top + 80 * s)
        for k in range(4, 0, -1):
            xa = -wv + 2 * wv * k / 4
            xb = -wv + 2 * wv * (k - 1) / 4
            pa.quadTo((xa + xb) / 2, top + 50 * s, xb, top + 80 * s)
        pa.close()
        c.drawPath(pa, fill(col))
        c.drawPath(pa, stroke(INK, 6 * s))
        for k in range(1, 4):
            xx = -wv + 2 * wv * k / 4
            pa2 = skia.Path()
            pa2.moveTo(0, top - 8 * s)
            pa2.quadTo(xx * 0.6, top + 10 * s, xx, top + 80 * s)
            c.drawPath(pa2, stroke(INK, 4 * s))
    else:
        shape(c, [(-14 * s, -60 * s), (14 * s, -60 * s), (4 * s, -230 * s), (-4 * s, -230 * s)], col, 5 * s)
    c.restore()


def chips(c, x, y, ang=0.0, s=1.0):
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    shape(c, [(-46 * s, -70 * s), (46 * s, -70 * s), (40 * s, 70 * s), (-40 * s, 70 * s)], '#ffb020', 6 * s, smooth_k=0.05)
    c.drawLine(-46 * s, -56 * s, 46 * s, -56 * s, stroke(INK, 4 * s))
    oval(c, 0, 4 * s, 26 * s, 20 * s, '#ff5d5d', 4 * s)
    c.restore()


def soda(c, x, y, ang=0.0, s=1.0):
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    rrect(c, -20 * s, -36 * s, 40 * s, 72 * s, 8 * s, '#e5243b', 5 * s)
    c.drawRect(skia.Rect.MakeXYWH(-20 * s, -6 * s, 40 * s, 14 * s), fill('#ffffff', 0.9))
    c.restore()


def chair(c, x, ground, s=1.0, col='#ffb347'):
    """Chair standing with its seat centre at x."""
    sy = ground - 150 * s
    for lx in (x - 60 * s, x + 50 * s):
        line(c, lx, sy + 10 * s, lx + (-8 * s if lx < x else 8 * s), ground, 12 * s, '#8d5e3b')
    rrect(c, x - 74 * s, sy - 8 * s, 148 * s, 26 * s, 8 * s, col, 6 * s)
    rrect(c, x + 46 * s, sy - 170 * s, 28 * s, 180 * s, 8 * s, col, 6 * s)


def couch(c, x, ground, s=1.0, col='#ff6f6f', squash=1.0):
    """Couch centred at x on the ground."""
    c.save()
    c.translate(x, ground)
    c.scale(1.0 + (1 - squash) * 0.6, squash)
    w = 420 * s
    rrect(c, -w / 2, -260 * s, w, 160 * s, 40 * s, col, 7 * s)
    rrect(c, -w / 2 - 20 * s, -130 * s, w + 40 * s, 110 * s, 30 * s, col, 7 * s)
    for k in (-1, 0, 1):
        rrect(c, k * w * 0.31 - w * 0.15, -150 * s, w * 0.3, 50 * s, 18 * s, '#ff8f8f', 6 * s)
    for sx in (-1, 1):
        rrect(c, sx * (w / 2 + 6 * s) - 44 * s, -190 * s, 88 * s, 140 * s, 36 * s, col, 7 * s)
        line(c, sx * (w / 2 - 20 * s), -20 * s, sx * (w / 2 - 20 * s), 0, 14 * s, '#8d5e3b')
    c.restore()


def heels_pair(c, x, y, s=1.0, col='#e5243b'):
    for k, dx in enumerate((-34, 30)):
        c.save()
        c.translate(x + dx * s, y)
        pts = [(-30 * s, -8 * s), (-10 * s, -26 * s), (6 * s, -26 * s), (34 * s, -6 * s), (34 * s, 0), (-30 * s, 0)]
        shape(c, pts, col, 4 * s)
        c.drawLine(-26 * s, -6 * s, -26 * s, 0, stroke(INK, 5 * s))
        c.drawLine(-28 * s, -22 * s, -28 * s, 0, stroke(INK, 5 * s))
        c.restore()


def broom(c, x, y, ang=0.0, s=1.0):
    """Grip at (x, y), handle pointing up along -ang."""
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    c.drawLine(0, -120 * s, 0, 180 * s, stroke('#8d5e3b', 12 * s))
    c.drawLine(0, -120 * s, 0, 180 * s, stroke(INK, 3 * s))
    shape(c, [(-16 * s, 170 * s), (16 * s, 170 * s), (46 * s, 260 * s), (-46 * s, 260 * s)], '#ffd23f', 5 * s)
    for k in range(-3, 4):
        c.drawLine(k * 11 * s, 200 * s, k * 14 * s, 258 * s, stroke(INK, 2.5 * s))
    c.restore()


def teacup(c, x, y, s=1.0, steam=0.0, t=0.0):
    rrect(c, x - 30 * s, y - 30 * s, 60 * s, 46 * s, 14 * s, '#ffffff', 5 * s)
    c.drawCircle(x + 36 * s, y - 8 * s, 13 * s, stroke(INK, 5 * s))
    oval(c, x, y + 18 * s, 46 * s, 8 * s, '#ffffff', 4 * s)
    if steam > 0:
        for k in range(3):
            xx = x - 16 * s + k * 16 * s
            pts = [(xx + math.sin(t * 5 + k + i * 0.9) * 6 * s, y - 40 * s - i * 14 * s) for i in range(5)]
            c.drawPath(S.path_of(pts, False, 0.2), stroke('#b8c2cc', 4 * s, steam))


def flower(c, x, y, s=1.0):
    c.drawLine(x, y, x, y - 70 * s, stroke('#3b9b5f', 6 * s))
    for k in range(5):
        a = 2 * math.pi * k / 5
        c.drawCircle(x + math.cos(a) * 14 * s, y - 80 * s + math.sin(a) * 14 * s, 11 * s, fill('#ff6fa8'))
        c.drawCircle(x + math.cos(a) * 14 * s, y - 80 * s + math.sin(a) * 14 * s, 11 * s, stroke(INK, 3 * s))
    c.drawCircle(x, y - 80 * s, 9 * s, fill('#ffd23f'))
    c.drawCircle(x, y - 80 * s, 9 * s, stroke(INK, 3 * s))


def score_card(c, x, y, s=1.0, txt='0/10', ang=0.0):
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    c.drawLine(0, 40 * s, 0, 200 * s, stroke('#8d5e3b', 14 * s))
    rrect(c, -120 * s, -90 * s, 240 * s, 150 * s, 16 * s, '#ffffff', 8 * s)
    text(c, txt, 0, 26 * s, 92 * s, '#e5243b', outline=0)
    c.restore()


# ------------------------------------------------------------------------------------------------ street
def street(c, ground=1600, x0=-700, x1=1800, t=0.0):
    sky = skia.Paint(AntiAlias=True)
    sky.setShader(skia.GradientShader.MakeLinear([skia.Point(0, -400), skia.Point(0, 1200)],
                                                 [C('#8fd3ff'), C('#e6f6ff')]))
    c.drawRect(skia.Rect.MakeLTRB(x0, -900, x1, ground), sky)
    for k in range(3):
        cx = x0 + 300 + k * 700 + (t * 12) % 700
        for dx, r in ((-60, 46), (0, 64), (64, 44)):
            c.drawCircle(cx + dx, 360 + k * 40 + (0 if dx else -16), r, fill('#ffffff'))
    cols = ['#f6c58f', '#c7b8f2', '#9fd8c5', '#f7a6a6', '#ffd98a', '#b8d8ff']
    bx = x0
    k = 0
    while bx < x1:
        w = 300 + (k * 97) % 140
        h = 620 + (k * 173) % 380
        top = ground - 150 - h
        rrect(c, bx, top, w - 16, h + 150, 6, cols[k % len(cols)], 7)
        for wy in range(int(top) + 60, ground - 260, 140):
            for wx in range(int(bx) + 40, int(bx + w - 70), 92):
                rrect(c, wx, wy, 52, 76, 6, '#ffffff', 5)
                c.drawRect(skia.Rect.MakeXYWH(wx + 6, wy + 6, 40, 30), fill('#cfeaff'))
        bx += w
        k += 1
    c.drawRect(skia.Rect.MakeLTRB(x0, ground - 160, x1, ground + 120), fill('#d7d2dc'))
    line(c, x0, ground - 160, x1, ground - 160, 7)
    for xx in range(int(x0), int(x1), 180):
        line(c, xx, ground - 160, xx - 60, ground + 120, 4, '#bdb6c6')
    c.drawRect(skia.Rect.MakeLTRB(x0, ground + 120, x1, ground + 160), fill('#a9a2b3'))
    line(c, x0, ground + 120, x1, ground + 120, 7)
    c.drawRect(skia.Rect.MakeLTRB(x0, ground + 160, x1, ground + 900), fill('#55535e'))
    for xx in range(int(x0), int(x1), 260):
        c.drawRect(skia.Rect.MakeXYWH(xx, ground + 330, 140, 18), fill('#f2f2f2'))


def bench(c, x, ground, s=1.0):
    seat = ground - 120 * s
    for lx in (x - 130 * s, x + 130 * s):
        line(c, lx, seat, lx, ground, 14 * s, '#55535e')
    rrect(c, x - 170 * s, seat - 18 * s, 340 * s, 26 * s, 8 * s, '#c98b52', 6 * s)
    rrect(c, x - 170 * s, seat - 120 * s, 340 * s, 24 * s, 8 * s, '#c98b52', 6 * s)
    rrect(c, x - 170 * s, seat - 76 * s, 340 * s, 24 * s, 8 * s, '#c98b52', 6 * s)
    for lx in (x - 130 * s, x + 130 * s):
        line(c, lx, seat - 120 * s, lx, seat, 10 * s, '#55535e')
    return seat


def street_lamp(c, x, ground, h=760):
    line(c, x, ground, x, ground - h, 16, '#3d3b46')
    line(c, x, ground - h, x + 80, ground - h - 30, 12, '#3d3b46')
    rrect(c, x + 60, ground - h - 34, 70, 34, 10, '#ffe27a', 5)


def tree(c, x, ground, s=1.0):
    rrect(c, x - 24 * s, ground - 300 * s, 48 * s, 300 * s, 12 * s, '#a0683f', 6 * s)
    for dx, dy, r in ((-80, -340, 110), (70, -350, 120), (0, -450, 130), (-10, -300, 100)):
        c.drawCircle(x + dx * s, ground + dy * s, r * s, fill('#58b97c'))
        c.drawCircle(x + dx * s, ground + dy * s, r * s, stroke(INK, 6 * s))
    for dx, dy, r in ((-80, -340, 104), (70, -350, 114), (0, -450, 124), (-10, -300, 94)):
        c.drawCircle(x + dx * s, ground + dy * s, r * s, fill('#58b97c'))


# --------------------------------------------------------------------------------------------- living room
def living(c, ground=1560, x0=-600, x1=1700):
    room(c, ground, None, x0, x1, wall='#fdf0dc', floor='#cfa982', plank='#b88f66')
    window(c, 640, 560, 300, 360, curtains='#8fcf9f')
    frame_pic(c, 140, 600, 220, 170, 2)
    rrect(c, 160, ground - 34 - 8, 420, 16, 8, '#e8d2b6', 0)


def hallway(c, ground=1560, door=(380, 930, 320, 630)):
    """Hallway wall with an open bedroom door; returns the opening rect."""
    room(c, ground, None, -600, 1700, wall='#dff0e6', floor='#c9a37c', plank='#b48c63')
    frame_pic(c, 80, 640, 200, 160, 0)
    frame_pic(c, 800, 600, 180, 220, 1)
    return door


def door_interior(c, d):
    x, y, w, h = d
    c.drawRect(skia.Rect.MakeXYWH(x, y, w, h), fill('#cbbfe0'))
    c.drawRect(skia.Rect.MakeXYWH(x, y + h - 120, w, 120), fill('#b9966f'))
    line(c, x, y + h - 120, x + w, y + h - 120, 4, '#8e6d4c')
    window(c, x + w * 0.55, y + 90, w * 0.32, 150, curtains=None)


def door_frame(c, d, wall='#dff0e6', x0=-600, x1=1700, ground=1560, leaf=True):
    """Wall around the opening (drawn over things inside it) + the frame + an open door leaf."""
    x, y, w, h = d
    pa = skia.Path()
    pa.addRect(skia.Rect.MakeLTRB(x0, -900, x1, ground))
    pa.addRect(skia.Rect.MakeXYWH(x, y, w, h))
    pa.setFillType(skia.PathFillType.kEvenOdd)
    c.drawPath(pa, fill(wall))
    c.drawRect(skia.Rect.MakeLTRB(x0, ground - 34, x, ground), fill('#ffffff'))
    c.drawRect(skia.Rect.MakeLTRB(x + w, ground - 34, x1, ground), fill('#ffffff'))
    line(c, x0, ground - 34, x, ground - 34, 5)
    line(c, x + w, ground - 34, x1, ground - 34, 5)
    frame_pic(c, 80, 640, 200, 160, 0)
    frame_pic(c, 800, 600, 180, 220, 1)
    fw = 26
    for r in ((x - fw, y - fw, fw, h + fw), (x + w, y - fw, fw, h + fw), (x - fw, y - fw, w + 2 * fw, fw)):
        rrect(c, *r, 4, '#ffffff', 6)
    if leaf:
        shape(c, [(x + w + fw, y - 10), (x + w + fw + 120, y + 40), (x + w + fw + 120, y + h + 10), (x + w + fw, y + h)],
              '#c98b52', 6)
        c.drawCircle(x + w + fw + 96, y + h * 0.52, 9, fill('#ffd23f'))
        c.drawCircle(x + w + fw + 96, y + h * 0.52, 9, stroke(INK, 3))



def blanket_body(c, x0, x1, top, col='#7fa8ff', chest=46, legs=30, feet=True):
    """Blanket over a person lying on their back: chest bump, legs, two toe bumps at the end."""
    pts = [(x0 - 6, top + 70), (x0 - 10, top - chest + 10), (x0 + 30, top - chest), (x0 + 110, top - chest + 6),
           (x0 + 170, top - legs - 4), (lerp(x0 + 170, x1 - 60, 0.5), top - legs + 4), (x1 - 70, top - legs)]
    if feet:
        pts += [(x1 - 52, top - legs - 22), (x1 - 40, top - legs - 6), (x1 - 26, top - legs - 24), (x1 - 12, top - legs)]
    pts += [(x1 + 4, top + 12), (x1 + 8, top + 100), (x0 - 6, top + 100)]
    shape(c, pts, col, 7, smooth_k=0.16)
    # folded cuff at the chest
    cuff = [(x0 - 10, top - chest + 12), (x0 + 26, top - chest + 2), (x0 + 30, top + 80), (x0 - 6, top + 80)]
    shape(c, cuff, '#ffffff', 6, smooth_k=0.1)
    for k in range(3):
        xx = lerp(x0 + 90, x1 - 90, k / 2)
        S.sparkle(c, xx, top + 30, 11, '#ffffff', 0.9)


def sticker(c, kind, x, y, r, rot=0.0, a=1.0):
    """Meme stickers drawn as vector art: skull, scream, cry-laugh, fire, eyes."""
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    if a < 1:
        c.saveLayerAlpha(None, int(255 * a))
    if kind == 'skull':
        shape(c, [(-r * 0.8, -r * 0.2), (-r * 0.75, -r * 0.75), (0, -r * 1.05), (r * 0.75, -r * 0.75), (r * 0.8, -r * 0.2),
                  (r * 0.55, r * 0.25), (r * 0.5, r * 0.75), (-r * 0.5, r * 0.75), (-r * 0.55, r * 0.25)], '#ffffff',
              r * 0.09, smooth_k=0.12)
        for sx in (-1, 1):
            oval(c, sx * r * 0.34, -r * 0.2, r * 0.24, r * 0.27, '#1d1d24', 0)
        shape(c, [(0, r * 0.08), (-r * 0.11, r * 0.3), (r * 0.11, r * 0.3)], '#1d1d24', 0)
        for k in range(-2, 3):
            c.drawLine(k * r * 0.16, r * 0.48, k * r * 0.16, r * 0.74, stroke(INK, r * 0.07))
    elif kind in ('scream', 'laugh', 'shock'):
        c.drawCircle(0, 0, r, fill('#ffd23f'))
        c.drawCircle(0, 0, r, stroke(INK, r * 0.09))
        if kind == 'scream':
            for sx in (-1, 1):
                oval(c, sx * r * 0.34, -r * 0.25, r * 0.16, r * 0.24, '#ffffff', r * 0.06)
                c.drawCircle(sx * r * 0.34, -r * 0.22, r * 0.06, fill(INK))
            oval(c, 0, r * 0.38, r * 0.22, r * 0.36, '#5b1a24', r * 0.07)
            for sx in (-1, 1):
                oval(c, sx * r * 0.85, r * 0.25, r * 0.22, r * 0.42, '#ffd23f', r * 0.07)
        elif kind == 'laugh':
            for sx in (-1, 1):
                pa = skia.Path()
                pa.moveTo(sx * r * 0.55, -r * 0.15)
                pa.quadTo(sx * r * 0.34, -r * 0.5, sx * r * 0.13, -r * 0.15)
                c.drawPath(pa, stroke(INK, r * 0.1))
                oval(c, sx * r * 0.62, r * 0.05, r * 0.12, r * 0.28, '#4fb3ff', r * 0.05)
            pa = skia.Path()
            pa.moveTo(-r * 0.5, r * 0.15)
            pa.lineTo(r * 0.5, r * 0.15)
            pa.quadTo(r * 0.45, r * 0.75, 0, r * 0.75)
            pa.quadTo(-r * 0.45, r * 0.75, -r * 0.5, r * 0.15)
            pa.close()
            c.drawPath(pa, fill('#5b1a24'))
            c.drawPath(pa, stroke(INK, r * 0.08))
        else:
            for sx in (-1, 1):
                c.drawCircle(sx * r * 0.34, -r * 0.2, r * 0.2, fill('#ffffff'))
                c.drawCircle(sx * r * 0.34, -r * 0.2, r * 0.2, stroke(INK, r * 0.06))
                c.drawCircle(sx * r * 0.34, -r * 0.2, r * 0.07, fill(INK))
            c.drawCircle(0, r * 0.45, r * 0.13, fill('#5b1a24'))
    elif kind == 'fire':
        pa = skia.Path()
        pa.moveTo(0, -r)
        pa.cubicTo(r * 0.9, -r * 0.2, r * 0.9, r * 0.9, 0, r * 0.9)
        pa.cubicTo(-r * 0.9, r * 0.9, -r * 0.9, -r * 0.1, -r * 0.2, -r * 0.45)
        pa.cubicTo(-r * 0.1, -r * 0.1, r * 0.1, -r * 0.3, 0, -r)
        pa.close()
        c.drawPath(pa, fill('#ff6a2a'))
        c.drawPath(pa, stroke(INK, r * 0.08))
        oval(c, 0, r * 0.45, r * 0.35, r * 0.4, '#ffd23f', 0)
    if a < 1:
        c.restore()
    c.restore()



def rubber_chicken(c, x, y, ang=0.0, s=1.0):
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    oval(c, 0, 0, 46 * s, 24 * s, '#ffe14d', 5 * s)
    c.drawLine(30 * s, -6 * s, 52 * s, -40 * s, stroke(INK, 14 * s))
    c.drawLine(30 * s, -6 * s, 52 * s, -40 * s, stroke('#ffe14d', 9 * s))
    c.drawCircle(56 * s, -46 * s, 14 * s, fill('#ffe14d'))
    c.drawCircle(56 * s, -46 * s, 14 * s, stroke(INK, 4 * s))
    shape(c, [(52 * s, -60 * s), (58 * s, -72 * s), (64 * s, -60 * s), (70 * s, -66 * s), (68 * s, -54 * s)], '#e5243b',
          3 * s)
    shape(c, [(68 * s, -46 * s), (84 * s, -42 * s), (68 * s, -38 * s)], '#ff9a2a', 3 * s)
    c.drawLine(52 * s, -50 * s, 60 * s, -42 * s, stroke(INK, 3 * s))
    c.drawLine(52 * s, -42 * s, 60 * s, -50 * s, stroke(INK, 3 * s))
    for lx in (-14, 10):
        c.drawLine(lx * s, 22 * s, lx * s, 40 * s, stroke('#ff9a2a', 5 * s))
    c.restore()


def cat(c, x, y, s=1.0, awake=0.0, look=0.0, t=0.0):
    """A cat on a surface at (x, y = surface). awake 0 = curled asleep, 1 = sitting up, startled."""
    col, dark = '#f2a25c', '#c97636'
    if awake < 0.5:
        oval(c, x, y - 34 * s, 70 * s, 36 * s, col, 5 * s)
        c.drawPath(S.path_of([(x + 60 * s, y - 20 * s), (x + 80 * s, y - 40 * s), (x + 40 * s, y - 64 * s)], False, 0.3),
                   stroke(INK, 16 * s))
        c.drawPath(S.path_of([(x + 60 * s, y - 20 * s), (x + 80 * s, y - 40 * s), (x + 40 * s, y - 64 * s)], False, 0.3),
                   stroke(col, 10 * s))
        hx, hy = x - 50 * s, y - 50 * s
        c.drawCircle(hx, hy, 30 * s, fill(col))
        c.drawCircle(hx, hy, 30 * s, stroke(INK, 5 * s))
        for sx in (-1, 1):
            shape(c, [(hx + sx * 10 * s, hy - 24 * s), (hx + sx * 26 * s, hy - 44 * s), (hx + sx * 28 * s, hy - 14 * s)],
                  col, 4 * s)
            pa = skia.Path()
            pa.moveTo(hx + sx * 15 * s - 7 * s, hy - 2 * s)
            pa.quadTo(hx + sx * 15 * s, hy + 5 * s, hx + sx * 15 * s + 7 * s, hy - 2 * s)
            c.drawPath(pa, stroke(INK, 3.5 * s))
        S.text(c, 'z', hx + 40 * s, hy - 40 * s - (t * 30 % 30) * s, 30 * s, '#7d8cff', outline=5 * s)
        return
    j = 1.0 + 0.15 * math.sin(min(1.0, (awake - 0.5) * 2) * math.pi)
    oval(c, x, y - 50 * s * j, 44 * s, 52 * s * j, col, 5 * s)
    c.drawPath(S.path_of([(x + 36 * s, y - 20 * s), (x + 76 * s, y - 60 * s), (x + 60 * s, y - 120 * s)], False, 0.3),
               stroke(INK, 16 * s))
    c.drawPath(S.path_of([(x + 36 * s, y - 20 * s), (x + 76 * s, y - 60 * s), (x + 60 * s, y - 120 * s)], False, 0.3),
               stroke(col, 10 * s))
    hx, hy = x + look * 6 * s, y - 118 * s * j
    c.drawCircle(hx, hy, 34 * s, fill(col))
    c.drawCircle(hx, hy, 34 * s, stroke(INK, 5 * s))
    for sx in (-1, 1):
        shape(c, [(hx + sx * 10 * s, hy - 28 * s), (hx + sx * 30 * s, hy - 56 * s), (hx + sx * 32 * s, hy - 16 * s)], col,
              4 * s)
        c.drawCircle(hx + sx * 13 * s, hy - 4 * s, 10 * s, fill('#ffffff'))
        c.drawCircle(hx + sx * 13 * s, hy - 4 * s, 10 * s, stroke(INK, 3 * s))
        c.drawCircle(hx + sx * 13 * s + look * 4 * s, hy - 4 * s, 4.5 * s, fill(INK))
        for k in (-1, 1):
            c.drawLine(hx + sx * 18 * s, hy + 10 * s + k * 4 * s, hx + sx * 44 * s, hy + 8 * s + k * 9 * s, stroke(INK, 2.5 * s))
    shape(c, [(hx - 5 * s, hy + 6 * s), (hx + 5 * s, hy + 6 * s), (hx, hy + 12 * s)], '#ff7a9a', 2.5 * s)
    oval(c, hx, hy + 20 * s, 6 * s, 7 * s, '#5b1a24', 2.5 * s)
