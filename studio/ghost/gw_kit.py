"""IF I WERE A GHOST - the ghost world: sky, town, the ghost school (outside, classroom, the wall, the cafeteria,
picture day, the schoolyard), the ghosts who live there, and props. Same stickman look as the Girl video, with
Billionaire-level colour: deep purple night, a big warm moon, glowing windows and lanterns.
Only the hero is a NEW ghost (he still has his legs); ghosts born here have wispy tails."""
import math
import sys

sys.path.insert(0, '/home/claude/stick')
sys.path.insert(0, '/home/claude/stick/ghost')
sys.path.insert(0, '/home/claude/stick/cat')
import numpy as np  # noqa: E402
import skia  # noqa: E402

import ghost_kit as GK  # noqa: E402
import kit as K  # noqa: E402
import stick as S  # noqa: E402
from stick import C, INK, clamp, fill, lerp, stroke  # noqa: E402

P = GK.P
J = GK.J
G = 1600
FLOOR_Y = 1560
X0, X1 = -900, 2000
t_now = [0.0]          # the time of the frame being drawn (set by the shots), for the spirit lights indoors

# ------------------------------------------------------------------------------------------------- palette
SKY_TOP, SKY_MID, SKY_LOW = '#41338a', '#7253bd', '#63bcc4'
HILL_FAR, HILL_NEAR = '#4a3c8e', '#5a48a6'
HOUSE, ROOF, WIN = '#6d59b8', '#3d2e7e', '#ffd27a'
GRASS, GRASS_L = '#5a4a9c', '#7a67c8'
MOON = '#fff3c8'

# born ghosts (their colours are tinted pale; the tint is their ghost colour)
MINT, LAV, PEACH, SKYB = (0.84, 1.0, 0.92), (0.93, 0.88, 1.0), (1.0, 0.92, 0.86), (0.86, 0.94, 1.0)
KIDS = [
    (dict(hair='pony', hair_col='#6a3fa0', top='#ff8fb8', pants='#8a7ff0', pony=0.4), MINT, '#a8ffd8'),
    (dict(hair='boy', hair_col='#2a5b8f', top='#7ed37e', pants='#4f7fd0'), LAV, '#d7c2ff'),
    (dict(hair='girl', hair_col='#b0502a', top='#ffd23f', pants='#6aa0ff'), PEACH, '#ffd2b8'),
    (dict(hair='bun', hair_col='#3a3a8a', top='#6ec6ff', pants='#ff9f6b'), SKYB, '#bfe3ff'),
    (dict(hair='boy', hair_col='#7a4a1a', top='#ff7a5a', pants='#5a5a9a'), MINT, '#a8ffd8'),
]
HERO_TINT = (0.94, 0.98, 1.0)
TEACHER = dict(hair='boy', hair_col='#d9d9e6', hlen=0.35, top='#7a5ac8', pants='#3f3f6a')
LUNCH = dict(hair='bun', hair_col='#e2e2ee', top='#ffffff', pants='#8a8aa0')


def _blur(r):
    return skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, r)


def glow_dot(c, x, y, r, col, a=0.6):
    p = fill(col, a)
    p.setMaskFilter(_blur(r * 0.6))
    c.drawCircle(x, y, r, p)


# ------------------------------------------------------------------------------------------------- spirit lights
def spirits(c, t, x0=X0, x1=X1, y0=-300, y1=G, n=70, seed=21, a=1.0):
    """Little glowing spirit lights drifting up everywhere in the ghost world (they keep every frame alive)."""
    rng = np.random.default_rng(seed)
    span = y1 - y0
    for k in range(n):
        bx = rng.uniform(x0, x1)
        sp = rng.uniform(45, 110)
        ph = rng.uniform(0, span)
        r = rng.uniform(3.0, 7.5)
        y = y1 - ((ph + t * sp) % span)
        x = bx + 26 * math.sin(t * rng.uniform(1.0, 2.2) + k)
        tw = 0.55 + 0.45 * math.sin(t * 5 + k * 1.7)
        col = '#bff3ff' if k % 3 else '#ffe9a8'
        glow_dot(c, x, y, r * 3.2, col, 0.35 * tw * a)
        c.drawCircle(x, y, r, fill('#ffffff', 0.9 * tw * a))


# ------------------------------------------------------------------------------------------------- the sky
def sky(c, t, ground=G, x0=X0, x1=X1, moon=(820, 470), moon_r=150, stars=True):
    pa = skia.Paint(AntiAlias=True)
    pa.setShader(skia.GradientShader.MakeLinear([skia.Point(0, -700), skia.Point(0, ground - 120)],
                                                [C(SKY_TOP), C(SKY_MID), C(SKY_LOW)], [0.0, 0.58, 1.0]))
    c.drawRect(skia.Rect.MakeLTRB(x0, -1200, x1, ground + 40), pa)
    if stars:
        rng = np.random.default_rng(11)
        for k in range(70):
            x = rng.uniform(x0, x1)
            y = rng.uniform(-900, ground - 600)
            a = 0.35 + 0.65 * abs(math.sin(t * (1.2 + k % 5 * 0.4) + k))
            r = 2.5 + (k % 3) * 1.5
            c.drawCircle(x, y, r, fill('#ffffff', a))
            if k % 9 == 0:
                S.sparkle(c, x, y, 9 + 4 * math.sin(t * 3 + k), '#ffffff', a)
    if moon is not None:
        mx, my = moon
        glow_dot(c, mx, my, moon_r * 2.0, '#fff1b8', 0.28)
        glow_dot(c, mx, my, moon_r * 1.35, '#fff1b8', 0.35)
        c.drawCircle(mx, my, moon_r, fill(MOON))
        c.drawCircle(mx, my, moon_r, stroke(INK, 6))
        for dx, dy, r in ((-50, -30, 26), (40, 30, 18), (-10, 60, 14), (55, -55, 12)):
            c.drawCircle(mx + dx * moon_r / 150, my + dy * moon_r / 150, r * moon_r / 150, fill('#f1dfa2'))
    if stars:
        spirits(c, t, x0, x1, -300, ground, 60, 21)


def _hill_path(x0, x1, base, amp, k, phase):
    pts = [(x0, base + 600)]
    n = 40
    for i in range(n + 1):
        x = x0 + (x1 - x0) * i / n
        y = base - amp * (0.6 + 0.4 * math.sin(x * k + phase)) - amp * 0.3 * math.sin(x * k * 2.7 + phase * 2)
        pts.append((x, y))
    pts.append((x1, base + 600))
    return S.path_of(pts, True, 0.2)


def house(c, x, base, w, h, tilt, t, k):
    c.save()
    c.translate(x, base)
    c.rotate(tilt)
    S.rrect(c, -w / 2, -h, w, h, 8, HOUSE, 6)
    S.shape(c, [(-w / 2 - 22, -h + 4), (0, -h - h * 0.62), (w / 2 + 22, -h + 4)], ROOF, 6)
    S.rrect(c, w * 0.18, -h - h * 0.5, 26, 54, 4, ROOF, 5)
    for i, (wx, wy) in enumerate(((-w * 0.28, -h * 0.62), (w * 0.12, -h * 0.62), (-w * 0.1, -h * 0.28))):
        on = 0.75 + 0.25 * math.sin(t * 2 + k + i)
        glow_dot(c, wx + 15, wy + 18, 34, WIN, 0.45 * on)
        S.rrect(c, wx, wy, 30, 36, 5, WIN, 4)
        c.drawLine(wx + 15, wy, wx + 15, wy + 36, stroke(INK, 3))
    c.restore()


def lantern(c, x, y, t, k=0, s=1.0):
    y += 14 * math.sin(t * 1.7 + k)
    glow_dot(c, x, y, 70 * s, '#ffb24a', 0.45)
    c.drawLine(x, y - 46 * s, x, y - 30 * s, stroke(INK, 4 * s))
    S.rrect(c, x - 22 * s, y - 30 * s, 44 * s, 56 * s, 14 * s, '#ff9f3f', 5 * s)
    S.rrect(c, x - 14 * s, y - 18 * s, 28 * s, 30 * s, 8 * s, '#ffe08a', 0)


def town(c, t, ground=G, x0=X0, x1=X1, houses=True, lanterns=True):
    c.drawPath(_hill_path(x0, x1, ground - 330, 140, 0.004, 1.3), fill(HILL_FAR))
    c.drawPath(_hill_path(x0, x1, ground - 330, 140, 0.004, 1.3), stroke(INK, 5))
    if houses:
        for k, (hx, hw, hh, tilt) in enumerate(((-560, 150, 170, -5), (-260, 120, 150, 4), (130, 170, 200, -3),
                                                (470, 130, 160, 6), (1180, 160, 190, -4), (1500, 120, 150, 5),
                                                (1800, 150, 170, -3))):
            base = ground - 330 - 140 * (0.6 + 0.4 * math.sin(hx * 0.004 + 1.3)) + 40
            house(c, hx, base, hw, hh, tilt, t, k)
    c.drawPath(_hill_path(x0, x1, ground - 170, 90, 0.006, 0.2), fill(HILL_NEAR))
    c.drawPath(_hill_path(x0, x1, ground - 170, 90, 0.006, 0.2), stroke(INK, 5))
    if lanterns:
        for k, (lx, ly) in enumerate(((-420, 760), (60, 620), (360, 840), (980, 700), (1320, 600), (1650, 820))):
            lantern(c, lx, ly, t, k, 0.9)


def ground_band(c, ground=G, x0=X0, x1=X1):
    c.drawRect(skia.Rect.MakeLTRB(x0, ground - 60, x1, ground + 900), fill(GRASS))
    c.drawRect(skia.Rect.MakeLTRB(x0, ground - 60, x1, ground - 36), fill(GRASS_L))
    S.line(c, x0, ground - 60, x1, ground - 60, 6)
    for xx in range(int(x0), int(x1), 90):
        c.drawLine(xx, ground - 36, xx + 14, ground - 70, stroke(GRASS_L, 6))
        c.drawLine(xx + 30, ground - 36, xx + 36, ground - 64, stroke(GRASS_L, 5))


def fog(c, t, ground=G, x0=X0, x1=X1, a=1.0):
    rng = np.random.default_rng(5)
    paint = fill('#d9ccff', 0.2 * a)
    paint.setMaskFilter(_blur(34))
    for k in range(10):
        span = x1 - x0
        cx = x0 + (rng.uniform(0, 1) * span + t * 35 * (1 + k % 3)) % span
        w = rng.uniform(300, 480)
        c.drawOval(skia.Rect.MakeXYWH(cx - w / 2, ground - 90 + rng.uniform(-30, 40), w, 100), paint)


def signpost(c, x, ground, txt1, txt2=None, rot=-6, s=1.0):
    S.rrect(c, x - 14 * s, ground - 420 * s, 28 * s, 420 * s, 8 * s, '#7a5236', 6 * s)
    c.save()
    c.translate(x, ground - 360 * s)
    c.rotate(rot)
    w = 360 * s
    S.shape(c, [(-w / 2, -70 * s), (w / 2, -70 * s), (w / 2 + 50 * s, 0), (w / 2, 70 * s), (-w / 2, 70 * s)], '#a8744c',
            7 * s)
    if txt2:
        S.text(c, txt1, 0, -12 * s, 46 * s, '#fff6dc', outline=8 * s)
        S.text(c, txt2, 0, 46 * s, 46 * s, '#fff6dc', outline=8 * s)
    else:
        S.text(c, txt1, 0, 18 * s, 56 * s, '#fff6dc', outline=9 * s)
    c.restore()


# ------------------------------------------------------------------------------------------------- the school
def school(c, x, ground=G, s=1.0, t=0.0, bell=0.0, sign=True):
    """The ghost school seen from outside: purple brick, a bell tower, glowing windows."""
    w, h = 760 * s, 560 * s
    x0 = x - w / 2
    top = ground - 40 - h
    S.rrect(c, x0, top, w, h + 40, 10 * s, '#5d4b9a', 7 * s)
    for yy in np.arange(top + 40 * s, ground - 40, 46 * s):
        off = 0 if int((yy - top) / (46 * s)) % 2 else 40 * s
        c.drawLine(x0 + 6, yy, x0 + w - 6, yy, stroke('#4c3c86', 3 * s))
        for xx in np.arange(x0 + off, x0 + w, 80 * s):
            c.drawLine(xx, yy, xx, yy + 46 * s, stroke('#4c3c86', 3 * s))
    S.shape(c, [(x0 - 40 * s, top + 6), (x, top - 230 * s), (x0 + w + 40 * s, top + 6)], '#2f2263', 7 * s)
    # bell tower
    tw = 170 * s
    S.rrect(c, x - tw / 2, top - 420 * s, tw, 250 * s, 6 * s, '#5d4b9a', 7 * s)
    S.shape(c, [(x - tw / 2 - 26 * s, top - 414 * s), (x, top - 560 * s), (x + tw / 2 + 26 * s, top - 414 * s)], '#2f2263',
            7 * s)
    c.save()
    c.translate(x, top - 380 * s)
    c.rotate(28 * bell)
    S.shape(c, [(-40 * s, 110 * s), (-28 * s, 20 * s), (0, 0), (28 * s, 20 * s), (40 * s, 110 * s)], '#f2c14e', 6 * s, True,
            0.3)
    c.drawCircle(0, 118 * s, 13 * s, fill('#b98a2a'))
    c.restore()
    # windows and door
    for k, wx in enumerate((x0 + 90 * s, x0 + 230 * s, x0 + w - 300 * s, x0 + w - 160 * s)):
        for row in range(2):
            wy = top + 70 * s + row * 190 * s
            on = 0.8 + 0.2 * math.sin(t * 1.5 + k + row)
            glow_dot(c, wx + 35 * s, wy + 55 * s, 80 * s, WIN, 0.35 * on)
            S.rrect(c, wx, wy, 70 * s, 110 * s, 30 * s, WIN, 5 * s)
            c.drawLine(wx + 35 * s, wy, wx + 35 * s, wy + 110 * s, stroke(INK, 3 * s))
    S.rrect(c, x - 90 * s, ground - 40 - 250 * s, 180 * s, 250 * s, 80 * s, '#3a2a6a', 7 * s)
    c.drawLine(x, ground - 40 - 250 * s + 20 * s, x, ground - 40, stroke(INK, 4 * s))
    if sign:
        S.rrect(c, x - 230 * s, top - 126 * s, 460 * s, 80 * s, 14 * s, '#fff1c9', 6 * s)
        S.text(c, 'GHOST SCHOOL', x, top - 68 * s, 52 * s, '#3a2a6a', outline=0)


def bus(c, x, y, s=1.0, t=0.0, door=0.0, kids=True):
    """The ghost school bus: an old yellow bus, pale and glowing, floating with a wispy trail."""
    lay = skia.Paint(ColorFilter=GK.tint_filter((1.0, 0.98, 0.9), 0.25))
    glow_dot(c, x, y, 330 * s, '#fff2b0', 0.25)
    c.saveLayer(None, lay)
    w, h = 620 * s, 260 * s
    trail = S.path_of([(x + w / 2 - 20 * s, y - 40 * s), (x + w / 2 + 160 * s, y - 70 * s + 30 * math.sin(t * 4) * s),
                       (x + w / 2 + 320 * s, y + 10 * s), (x + w / 2 + 160 * s, y + 70 * s),
                       (x + w / 2 - 20 * s, y + 60 * s)], True, 0.3)
    c.drawPath(trail, fill('#ffffff', 0.45))
    S.rrect(c, x - w / 2, y - h / 2, w, h, 40 * s, '#ffcf33', 7 * s)
    S.rrect(c, x - w / 2 - 30 * s, y - 10 * s, 60 * s, 110 * s, 16 * s, '#ffcf33', 7 * s)
    c.drawLine(x - w / 2, y + 40 * s, x + w / 2, y + 40 * s, stroke(INK, 5 * s))
    for k in range(4):
        wx = x - w / 2 + 120 * s + k * 120 * s
        S.rrect(c, wx, y - h / 2 + 30 * s, 90 * s, 80 * s, 12 * s, '#cfeaff', 5 * s)
        if kids and k > 0:
            hx, hy = wx + 45 * s, y - h / 2 + 76 * s + 4 * math.sin(t * 5 + k)
            c.drawCircle(hx, hy, 26 * s, fill('#ffffff'))
            c.drawCircle(hx, hy, 26 * s, stroke(INK, 4 * s))
            c.drawCircle(hx - 8 * s, hy - 3 * s, 3.5 * s, fill(INK))
            c.drawCircle(hx + 8 * s, hy - 3 * s, 3.5 * s, fill(INK))
            c.drawLine(hx - 8 * s, hy + 9 * s, hx + 8 * s, hy + 9 * s, stroke(INK, 3 * s))
    dw = 80 * s
    S.rrect(c, x - w / 2 + 20 * s, y - h / 2 + 30 * s, dw * (1 - 0.8 * door), h - 50 * s, 8 * s, '#cfeaff', 5 * s)
    S.text(c, 'SCHOOL BUS', x + 40 * s, y + 92 * s, 40 * s, INK, outline=0)
    c.restore()


# ------------------------------------------------------------------------------------------------- the ghosts
def npc(c, t, x, y, k=0, s=0.95, expr='happy', facing=0.0, glow=0.8, extras=None, **kw):
    """A ghost kid who was born here (wispy tail). k picks the look."""
    style, tint, gcol = KIDS[k % len(KIDS)]
    p = GK.ghost_pose(x, y, s, t + k * 0.7, legs=False, expr=expr, facing=facing, style=style, **kw)
    j = GK.ghost_hero(c, p, t + k * 0.7, alpha=0.92, glow=glow, tail=True, tint=tint, glow_col=gcol, extras=extras)
    return p, j


def hat(c, x, y, s=1.0, ang=0.0):
    """The teacher's bowler hat. (x, y) = middle of the brim."""
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    c.scale(s, s)
    c.drawOval(skia.Rect.MakeXYWH(-70, -14, 140, 28), fill('#3b3554'))
    c.drawOval(skia.Rect.MakeXYWH(-70, -14, 140, 28), stroke(INK, 5))
    pa = skia.Path()
    pa.moveTo(-50, -4)
    pa.cubicTo(-52, -70, 52, -70, 50, -4)
    pa.close()
    c.drawPath(pa, fill('#3b3554'))
    c.drawPath(pa, stroke(INK, 5))
    c.drawRect(skia.Rect.MakeXYWH(-49, -22, 98, 14), fill('#c04a6a'))
    c.restore()


def teacher_extras(hat_on=True, whistle=False):
    def fn(c, p, j):
        s = p['s']
        hx, hy = j['head']
        R = 58 * s
        f = p.get('facing', 0.0)
        ex = hx + f * R * 0.32
        for dx in (-0.3, 0.3):
            c.drawCircle(ex + dx * R * 1.1, hy - R * 0.06, R * 0.27, stroke(INK, 4.5 * s))
        c.drawLine(ex - 0.03 * R, hy - R * 0.06, ex + 0.03 * R, hy - R * 0.06, stroke(INK, 4 * s))
        if p.get('expr') not in ('yawn', 'scream'):
            my = hy + R * 0.27
            S.shape(c, [(ex - R * 0.32, my + R * 0.05), (ex, my - R * 0.07), (ex + R * 0.32, my + R * 0.05),
                        (ex, my + R * 0.02)], '#e8e8f2', 3.5 * s)
        nx, ny = j['neck']
        S.shape(c, [(nx - 26 * s, ny - 12 * s), (nx, ny), (nx - 26 * s, ny + 12 * s)], '#e5243b', 4 * s)
        S.shape(c, [(nx + 26 * s, ny - 12 * s), (nx, ny), (nx + 26 * s, ny + 12 * s)], '#e5243b', 4 * s)
        if hat_on:
            hat(c, hx, hy - R * 0.78, s * 0.95, -6 + 4 * f)
        if whistle:
            S.rrect(c, ex + f * R * 0.4 - 6 * s, hy + R * 0.25, 40 * s, 18 * s, 6 * s, '#c9ced6', 4 * s)
    return fn


def teacher(c, t, x, y, s=1.08, expr='normal', facing=0.0, hat_on=True, whistle=False, glow=0.8, alpha=0.92, **kw):
    p = GK.ghost_pose(x, y, s, t + 3.3, legs=False, expr=expr, facing=facing, style=TEACHER, **kw)
    j = GK.ghost_hero(c, p, t + 3.3, alpha=alpha, glow=glow, tail=True, tint=LAV, glow_col='#d7c2ff',
                      extras=teacher_extras(hat_on, whistle))
    return p, j


def hero_ghost(c, t, x, y, s=1.0, expr='happy', facing=0.2, glow=1.0, alpha=0.9, **kw):
    """The hero as a NEW ghost: his own face, hair and pyjamas, pale and glowing, legs dangling."""
    p = GK.ghost_pose(x, y, s, t, legs=True, expr=expr, facing=facing, **kw)
    j = GK.ghost_hero(c, p, t, alpha=alpha, glow=glow, tail=False, tint=HERO_TINT)
    return p, j


# ------------------------------------------------------------------------------------------------- inside the school
def room(c, wall='#9a8ad6', wain='#7a69bd', floor='#62539c', x0=X0, x1=X1, cracks=True):
    c.drawRect(skia.Rect.MakeLTRB(x0, -1200, x1, FLOOR_Y), fill(wall))
    for xx in range(int(x0), int(x1), 70):
        c.drawRect(skia.Rect.MakeXYWH(xx, -1200, 24, FLOOR_Y + 1200), fill('#ffffff', 0.04))
    c.drawRect(skia.Rect.MakeLTRB(x0, FLOOR_Y - 300, x1, FLOOR_Y), fill(wain))
    S.line(c, x0, FLOOR_Y - 300, x1, FLOOR_Y - 300, 6)
    c.drawRect(skia.Rect.MakeLTRB(x0, FLOOR_Y, x1, FLOOR_Y + 900), fill(floor))
    for k in range(1, 9):
        y = FLOOR_Y + k * k * 9 + 14 * k
        c.drawLine(x0, y, x1, y, stroke('#3a2d5e', 4))
    S.line(c, x0, FLOOR_Y, x1, FLOOR_Y, 6)
    sh = fill('#000000', 0.18)
    sh.setMaskFilter(_blur(10))
    c.drawRect(skia.Rect.MakeLTRB(x0, FLOOR_Y, x1, FLOOR_Y + 16), sh)
    spirits(c, t_now[0], x0, x1, 300, FLOOR_Y, 46, 33, 0.8)
    if cracks:
        for cx, cy, sc in ((-80, 500, 1.0), (1000, 380, 0.8), (1500, 700, 1.0)):
            pts = [(cx, cy), (cx + 30 * sc, cy + 40 * sc), (cx + 10 * sc, cy + 80 * sc), (cx + 44 * sc, cy + 130 * sc)]
            c.drawPath(S.path_of(pts), stroke(INK, 4))


def chalkboard(c, x, y, w, h, lines, t=0.0, doodle=None):
    S.rrect(c, x - 18, y - 18, w + 36, h + 36, 12, '#8d5e3b', 7)
    S.rrect(c, x, y, w, h, 6, '#2e4b3e', 5)
    c.drawRect(skia.Rect.MakeXYWH(x + 6, y + 6, w - 12, h - 12), fill('#ffffff', 0.04))
    n = len(lines)
    for i, ln in enumerate(lines):
        size = 60 if len(ln) <= 14 else 50
        S.text(c, ln, x + w / 2, y + h / 2 - (n - 1) * 38 + i * 76 + size * 0.36, size, '#f4f1e8', outline=0)
    S.rrect(c, x + 40, y + h + 2, 120, 16, 6, '#d9c7a6', 3)
    if doodle == 'wall':
        bx, by = x + w - 70, y + h - 80
        c.drawLine(bx, by - 40, bx, by + 70, stroke('#f4f1e8', 6))
        c.drawCircle(bx - 50, by - 16, 14, stroke('#f4f1e8', 4))
        c.drawLine(bx - 50, by - 2, bx - 50, by + 30, stroke('#f4f1e8', 4))
        c.drawLine(bx - 36, by + 8, bx + 20, by + 8, stroke('#f4f1e8', 4))
    elif doodle == 'scare':
        bx, by = x + w - 90, y + h - 70
        c.drawCircle(bx, by, 26, stroke('#f4f1e8', 4))
        c.drawCircle(bx - 9, by - 5, 5, stroke('#f4f1e8', 3))
        c.drawCircle(bx + 9, by - 5, 5, stroke('#f4f1e8', 3))
        c.drawOval(skia.Rect.MakeXYWH(bx - 7, by + 6, 14, 14), stroke('#f4f1e8', 3))
        S.text(c, '!!', bx + 44, by - 4, 36, '#f4f1e8', outline=0)


def wall_clock(c, x, y, r, t=0.0, spin=0.0):
    c.drawCircle(x, y, r, fill('#fff6e0'))
    c.drawCircle(x, y, r, stroke(INK, 6))
    for k in range(12):
        a = k * math.pi / 6
        c.drawLine(x + math.cos(a) * r * 0.78, y + math.sin(a) * r * 0.78, x + math.cos(a) * r * 0.9,
                   y + math.sin(a) * r * 0.9, stroke(INK, 4))
    a1 = -math.pi / 2 + spin * 2 * math.pi
    a2 = -math.pi / 2 + spin * 24 * math.pi + 1.2
    c.drawLine(x, y, x + math.cos(a1) * r * 0.5, y + math.sin(a1) * r * 0.5, stroke(INK, 7))
    c.drawLine(x, y, x + math.cos(a2) * r * 0.72, y + math.sin(a2) * r * 0.72, stroke(INK, 5))


def window_moon(c, x, y, w, h, t=0.0):
    c.save()
    c.clipRect(skia.Rect.MakeXYWH(x, y, w, h))
    sky(c, t, ground=y + h + 200, x0=x - 50, x1=x + w + 50, moon=(x + w * 0.62, y + h * 0.36), moon_r=w * 0.2, stars=True)
    c.restore()
    S.rrect(c, x - 12, y - 12, w + 24, h + 24, 10, '#8d5e3b', 7)
    c.drawRect(skia.Rect.MakeXYWH(x, y, w, h), stroke(INK, 5))
    c.drawLine(x + w / 2, y, x + w / 2, y + h, stroke('#8d5e3b', 12))
    c.drawLine(x, y + h / 2, x + w, y + h / 2, stroke('#8d5e3b', 12))


def pumpkin(c, x, y, s=1.0, t=0.0):
    glow_dot(c, x, y, 80 * s, '#ffb24a', 0.4 + 0.1 * math.sin(t * 6))
    S.oval(c, x, y, 52 * s, 42 * s, '#ff8a2a', 6 * s)
    c.drawOval(skia.Rect.MakeXYWH(x - 20 * s, y - 42 * s, 40 * s, 84 * s), stroke('#d06a1a', 4 * s))
    S.rrect(c, x - 6 * s, y - 58 * s, 12 * s, 20 * s, 4 * s, '#5a8a3a', 4 * s)
    for dx in (-18, 18):
        S.shape(c, [(x + dx * s - 9 * s, y - 2 * s), (x + dx * s, y - 16 * s), (x + dx * s + 9 * s, y - 2 * s)],
                '#ffe08a', 0)
    S.shape(c, [(x - 24 * s, y + 12 * s), (x - 8 * s, y + 20 * s), (x, y + 12 * s), (x + 8 * s, y + 20 * s),
                (x + 24 * s, y + 12 * s), (x, y + 28 * s)], '#ffe08a', 0)


def desk(c, x, ground=G, s=1.0, front=True):
    top = ground - 230 * s
    S.rrect(c, x - 110 * s, top, 220 * s, 26 * s, 8 * s, '#a8744c', 6 * s)
    if front:
        S.rrect(c, x - 100 * s, top + 26 * s, 200 * s, 120 * s, 8 * s, '#8d5e3b', 6 * s)
        for lx in (x - 88 * s, x + 88 * s):
            S.line(c, lx, top + 146 * s, lx, ground - 6, 12 * s, '#5a3d28')
    return top


def classroom(c, t, lines=('WALKING', 'THROUGH WALLS'), doodle='wall', x0=X0, x1=X1, board_x=90, spin=0.0):
    room(c, x0=x0, x1=x1)
    chalkboard(c, board_x, 560, 620, 360, lines, t, doodle)
    window_moon(c, 820, 560, 260, 330, t)
    wall_clock(c, 560, 400, 56, t, spin)
    S.rrect(c, -360, 640, 300, 190, 10, '#fff1c9', 6)
    S.text(c, 'NO FLOATING', -210, 715, 38, '#3a2a6a', outline=0)
    S.text(c, 'IN THE HALL', -210, 765, 38, '#3a2a6a', outline=0)


def class_cut(c, t, lines=('WALKING', 'THROUGH WALLS'), doodle='wall'):
    """The classroom (left of the wall at WALL_X) and the hallway (right of it), for the walk-through-walls lesson.
    Draw the characters next, then wall_slab() on top."""
    c.save()
    c.clipRect(skia.Rect.MakeLTRB(X0, -1200, WALL_X, 3000))
    room(c, x0=X0, x1=WALL_X + 10)
    chalkboard(c, -470, 560, 600, 340, lines, t, doodle)
    wall_clock(c, 300, 430, 56, t)
    S.rrect(c, -820, 640, 280, 180, 10, '#fff1c9', 6)
    S.text(c, 'NO FLOATING', -680, 712, 36, '#3a2a6a', outline=0)
    S.text(c, 'IN THE HALL', -680, 760, 36, '#3a2a6a', outline=0)
    c.restore()
    hallway(c, WALL_X, X1, t)


def hallway(c, x0, x1, t=0.0):
    """The hallway on the other side of the classroom wall: lockers."""
    c.save()
    c.clipRect(skia.Rect.MakeLTRB(x0, -1200, x1, 3000))
    room(c, wall='#7d96d8', wain='#647dc0', floor='#575d9a', x0=x0, x1=x1, cracks=False)
    for k in range(8):
        lx = x0 + 40 + k * 150
        S.rrect(c, lx, 900, 130, 640, 8, '#7d94d6', 6)
        for v in range(3):
            c.drawLine(lx + 30, 960 + v * 16, lx + 100, 960 + v * 16, stroke(INK, 3))
        c.drawCircle(lx + 104, 1220, 8, fill('#c9ced6'))
    c.restore()


WALL_X = 540         # middle of the classroom wall in the cut-away
WALL_T = 120         # its thickness


def wall_slab(c, top=-1200, x=WALL_X, crack_y=None, u=1.0):
    """The wall between the classroom (left) and the hallway (right), drawn over the hero's waist."""
    x0, x1 = x - WALL_T / 2, x + WALL_T / 2
    c.drawRect(skia.Rect.MakeLTRB(x0, top, x1, FLOOR_Y + 60), fill('#8a78c4'))
    for yy in range(int(top), FLOOR_Y + 60, 52):
        off = 0 if (yy // 52) % 2 else 30
        c.drawLine(x0, yy, x1, yy, stroke('#6f5eae', 4))
        for xx in range(int(x0) + off, int(x1), 60):
            c.drawLine(xx, yy, xx, yy + 52, stroke('#6f5eae', 4))
    c.drawLine(x0, top, x0, FLOOR_Y + 60, stroke(INK, 7))
    c.drawLine(x1, top, x1, FLOOR_Y + 60, stroke(INK, 7))
    if crack_y is not None and u > 0:
        for sx in (x0, x1):
            d = -1 if sx == x0 else 1
            for k, (dy, ln) in enumerate(((-90, 46), (-40, 30), (40, 34), (95, 44))):
                a = math.radians(dy * 0.6)
                c.drawLine(sx, crack_y + dy * 0.8, sx + d * ln * u * math.cos(a), crack_y + dy * 0.8 + ln * u * math.sin(a),
                           stroke(INK, 4))


# ------------------------------------------------------------------------------------------------- cafeteria
def cafeteria(c, t, x0=X0, x1=X1):
    room(c, wall='#5f8f8a', wain='#4a7470', floor='#3f5f6a', x0=x0, x1=x1, cracks=False)
    for xx in range(int(x0), int(x1), 120):
        for yy in range(380, FLOOR_Y - 300, 120):
            c.drawRect(skia.Rect.MakeXYWH(xx + 4, yy + 4, 112, 112), stroke('#6fa39c', 3))
    S.rrect(c, 700, 600, 420, 220, 14, '#2e3b3a', 7)
    S.text(c, 'TODAY:', 910, 676, 46, '#ffd23f', outline=0)
    S.text(c, 'BOO-RITOS', 910, 762, 62, '#ffffff', outline=0)
    pumpkin(c, 120, 520, 0.8, t)


def counter(c, x0=700, x1=1300, ground=G):
    S.rrect(c, x0, ground - 330, x1 - x0, 330, 10, '#c9ced6', 7)
    S.rrect(c, x0 - 20, ground - 350, x1 - x0 + 40, 30, 8, '#e8ecf2', 6)
    for k in range(3):
        S.rrect(c, x0 + 40 + k * 170, ground - 380, 140, 34, 8, '#ff9f3f', 5)


def table(c, x0, x1, ground=G, top=None):
    top = top or ground - 250
    S.rrect(c, x0, top, x1 - x0, 30, 10, '#d0a070', 7)
    for lx in (x0 + 40, x1 - 40):
        S.line(c, lx, top + 30, lx, ground - 4, 14, '#8d5e3b')
    return top


def tray(c, x, y, s=1.0):
    S.rrect(c, x - 70 * s, y - 14 * s, 140 * s, 22 * s, 6 * s, '#7fb2ff', 5 * s)
    S.oval(c, x - 26 * s, y - 24 * s, 22 * s, 12 * s, '#7ed37e', 4 * s)
    S.oval(c, x + 28 * s, y - 24 * s, 20 * s, 12 * s, '#ffd23f', 4 * s)


def burrito(c, x, y, s=1.0, ang=0.0, bitten=0.0):
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    c.scale(s, s)
    S.rrect(c, -70, -30, 140, 60, 30, '#f2d29b', 6)
    for k in range(3):
        c.drawLine(-40 + k * 34, -26, -52 + k * 34, 26, stroke('#d9b277', 4))
    S.oval(c, 70, 0, 18, 26, '#e8c48a', 5)
    if bitten > 0:
        for k in range(3):
            c.drawCircle(76, -16 + k * 16, 14 * bitten, fill('#f6f0ff'))
    c.restore()


def chunk(c, x, y, s=1.0):
    """The bite of burrito on its way down (drawn over the see-through body)."""
    S.oval(c, x, y, 24 * s, 17 * s, '#e8c48a', 4.5 * s)
    c.drawLine(x - 10 * s, y - 5 * s, x + 6 * s, y + 7 * s, stroke('#c98f4a', 3 * s))
    c.drawCircle(x + 9 * s, y - 6 * s, 4 * s, fill('#e5243b'))
    c.drawCircle(x - 8 * s, y + 6 * s, 4 * s, fill('#7ed37e'))


# ------------------------------------------------------------------------------------------------- picture day
def backdrop(c, t, x0=X0, x1=X1):
    room(c, wall='#8a7ac8', wain='#7465ae', floor='#62539c', x0=x0, x1=x1, cracks=False)
    pa = skia.Paint(AntiAlias=True)
    pa.setShader(skia.GradientShader.MakeLinear([skia.Point(0, 420), skia.Point(0, 1600)],
                                                [C('#8fc2ff'), C('#c9b8ff')]))
    c.drawRect(skia.Rect.MakeLTRB(60, 420, 1020, 1640), pa)
    for cx, cy, r in ((230, 600, 70), (330, 580, 90), (430, 610, 60), (720, 760, 70), (820, 740, 90), (910, 770, 60)):
        c.drawCircle(cx, cy, r, fill('#ffffff', 0.55))
    c.drawRect(skia.Rect.MakeLTRB(60, 420, 1020, 1640), stroke(INK, 6))
    S.line(c, 40, 410, 1040, 410, 14, '#5a3d28')


CHAIR_XS = (200, 370, 540, 710, 880)


def chairs(c, ground=G, cols=('#ff8f6b', '#7ed37e', '#ffd23f', '#6ec6ff', '#ff8fb8')):
    for x, col in zip(CHAIR_XS, cols):
        K.chair(c, x, ground, 0.9, col)


def camera(c, x, ground=G, s=1.0, flash=0.0):
    for dx in (-60, 0, 60):
        S.line(c, x, ground - 360 * s, x + dx * s, ground, 8 * s, '#3a3350')
    S.rrect(c, x - 90 * s, ground - 500 * s, 180 * s, 140 * s, 14 * s, '#3a3350', 6 * s)
    S.rrect(c, x - 130 * s, ground - 470 * s, 60 * s, 80 * s, 10 * s, '#3a3350', 6 * s)
    c.drawCircle(x - 140 * s, ground - 430 * s, 34 * s, fill('#c9ced6'))
    c.drawCircle(x - 140 * s, ground - 430 * s, 34 * s, stroke(INK, 5 * s))
    S.line(c, x + 30 * s, ground - 500 * s, x + 30 * s, ground - 580 * s, 6 * s, '#3a3350')
    S.oval(c, x + 30 * s, ground - 600 * s, 40 * s, 24 * s, '#e8ecf2', 5 * s)
    if flash > 0:
        glow_dot(c, x + 30 * s, ground - 600 * s, 260 * s * flash, '#ffffff', 0.9 * flash)
        S.sparkle(c, x + 30 * s, ground - 600 * s, 80 * s * flash, '#ffffff', flash)


def photo(c, x, y, s=1.0, rot=0.0, t=0.0):
    """The class photo: the backdrop and five EMPTY chairs (ghosts never show up in photos)."""
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    S.rrect(c, -420, -330, 840, 700, 10, '#fffdf5', 7)
    c.save()
    c.clipRect(skia.Rect.MakeXYWH(-380, -290, 760, 520))
    c.translate(-380, -290)
    c.scale(760 / 1080.0, 520 / 760.0)
    c.translate(0, -880)
    backdrop(c, t, 0, 1080)
    chairs(c)
    c.restore()
    c.drawRect(skia.Rect.MakeXYWH(-380, -290, 760, 520), stroke(INK, 5))
    S.text(c, 'CLASS PHOTO', 0, 300, 52, '#3a2a6a', outline=0)
    c.restore()


# ------------------------------------------------------------------------------------------------- the end of the day
def schoolyard(c, t, bell=0.0, x0=X0, x1=X1):
    sky(c, t, x0=x0, x1=x1, moon=(140, 330), moon_r=130)
    town(c, t, x0=x0, x1=x1, houses=True, lanterns=True)
    school(c, 1240, G, 1.0, t, bell)
    ground_band(c, G, x0, x1)
    fog(c, t, G, x0, x1, 0.8)


def dust(c, x, y, u, seed=3):
    if not 0 <= u < 1:
        return
    rng = np.random.default_rng(seed)
    for k in range(9):
        a = math.pi + k * math.pi / 8
        d = lerp(20, 230, S.eout(u))
        r = lerp(40, 70, u) * (1 - u * 0.6)
        c.drawCircle(x + math.cos(a) * d * rng.uniform(0.8, 1.2), y + math.sin(a) * d * 0.35 - 30 * u, r,
                     fill('#d9ccff', 0.85 * (1 - u)))


def report_card(c, x, y, s=1.0, rot=0.0, grade='A+', u=1.0):
    if u <= 0:
        return
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    k = S.back(clamp(u)) * s
    c.scale(k, k)
    S.rrect(c, -170, -120, 340, 240, 12, '#fffdf5', 7)
    S.text(c, 'SCARING 101', 0, -62, 40, '#3a2a6a', outline=0)
    c.drawLine(-130, -40, 130, -40, stroke('#c9ced6', 4))
    S.text(c, grade, 0, 80, 130, '#2fbf5b' if grade.startswith('A') else '#e5243b', outline=10)
    c.restore()


def stamp(c, txt, x, y, u, col='#e5243b', rot=-12, size=200):
    """A big grade stamp slamming onto the screen."""
    if u <= 0:
        return
    sc = lerp(2.4, 1.0, S.eout(clamp(u * 1.6)))
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(sc, sc)
    w = S.text_w(txt, size) + 80
    S.rrect(c, -w / 2, -size * 0.62, w, size * 1.2, 30, '#ffffff', 14, col, alpha=min(1, u * 3))
    S.text(c, txt, 0, size * 0.33, size, col, outline=0, alpha=min(1, u * 3))
    c.restore()


def timer_label(c, txt, x, y, u=1.0, col='#2fbf5b', blink=False, t=0.0):
    if u <= 0:
        return
    a = 1.0 if not blink else (1.0 if (t * 4) % 1 < 0.6 else 0.35)
    c.save()
    c.translate(x, y)
    k = S.back(clamp(u))
    c.scale(k, k)
    S.rrect(c, -150, -46, 300, 92, 20, '#141418', 6, alpha=a)
    S.text(c, txt, 0, 18, 52, col, outline=0, alpha=a)
    c.restore()
