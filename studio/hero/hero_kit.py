"""IF I WERE A SUPERHERO - the hero's own superhero look (an original suit: teal, an orange cape, the channel's
"IF" emblem), flight, super speed, the punch through the ceiling, chores, the city, the school, the school bus, the
park and the cat. Same stickman world as the Girl video, with bright Billionaire-level light and colour.
Only the hero changes; the family stays normal."""
import math
import sys

sys.path.insert(0, '/home/claude/stick')
sys.path.insert(0, '/home/claude/stick/cat')
sys.path.insert(0, '/home/claude/stick/ghost')
sys.path.insert(0, '/home/claude/stick/billionaire')
import numpy as np  # noqa: E402
import skia  # noqa: E402

import ep as E1  # noqa: E402
import kit as K  # noqa: E402
import props_cat as PC  # noqa: E402
import quad as Q  # noqa: E402
import stick as S  # noqa: E402
from stick import C, INK, clamp, eout, fill, figure, stroke  # noqa: E402

P = E1.P
J = E1.joints_of
G = E1.G2                       # where people stand (1600)
FLOOR_Y = E1.FLOOR_Y            # 1560
CEIL = E1.CEIL                  # 330
BOY = dict(E1.BOY_PJ)
MOM = dict(E1.MOM)
DAD = dict(hair='boy', hair_col='#3b2a20', top='#f4f4f4', pants='#3f5a8a')

TEAL, TEAL_D = '#16a99d', '#0e7d74'
CAPE, CAPE_D = '#ff7a2a', '#d4541a'
GOLD = '#ffd23f'
SUIT = dict(hair='boy', top=TEAL, pants=TEAL, shoe_col=CAPE)

KIDS = [dict(hair='pony', hair_col='#6a3fa0', top='#ff8fb8', pants='#8a7ff0', pony=0.4),
        dict(hair='boy', hair_col='#2a5b8f', top='#7ed37e', pants='#4f7fd0'),
        dict(hair='girl', hair_col='#b0502a', top='#ffd23f', pants='#6aa0ff'),
        dict(hair='bun', hair_col='#3a3a8a', top='#6ec6ff', pants='#ff9f6b'),
        dict(hair='boy', hair_col='#7a4a1a', top='#ff7a5a', pants='#5a5a9a')]


def _blur(r):
    return skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, r)


def glow_dot(c, x, y, r, col, a=0.6):
    p = fill(col, a)
    p.setMaskFilter(_blur(r * 0.6))
    c.drawCircle(x, y, r, p)


# ------------------------------------------------------------------------------------------------- the hero's suit
def _body_frame(c, j, p):
    rot = p.get('rot', 0.0) + p.get('torso', 0.0)
    c.save()
    c.translate(j['sh'][0], j['sh'][1])
    c.rotate(rot)
    return rot


def cape(c, p, j, t, wind=1.0, length=1.0):
    """The cape hangs from the shoulders and flows toward the body's feet (behind him when he flies)."""
    s = p['s']
    _body_frame(c, j, p)
    L = 330 * s * length
    n = 14
    left, right = [], []
    for k in range(n + 1):
        u = k / n
        wave = wind * 22 * s * u * math.sin(t * 9 - u * 5)
        hw = (38 + 60 * u) * s
        left.append((-hw + wave * 0.6, u * L + wave * 0.3))
        right.append((hw + wave, u * L - wave * 0.2))
    pts = left + right[::-1]
    pa = S.path_of(pts, True, 0.18)
    c.drawPath(pa, fill(CAPE))
    inner = S.path_of([(x * 0.62, y * 0.98 + 6 * s) for x, y in pts], True, 0.18)
    c.drawPath(inner, fill(CAPE_D, 0.55))
    c.drawPath(pa, stroke(INK, 6 * s))
    c.restore()


def emblem(c, p, j, size=1.0):
    s = p['s'] * size
    rot = p.get('rot', 0.0) + p.get('torso', 0.0)
    ex = j['sh'][0] + (j['hip'][0] - j['sh'][0]) * 0.32
    ey = j['sh'][1] + (j['hip'][1] - j['sh'][1]) * 0.32
    c.save()
    c.translate(ex, ey)
    c.rotate(rot)
    c.drawCircle(0, 0, 27 * s, fill(GOLD))
    c.drawCircle(0, 0, 27 * s, stroke(INK, 4.5 * s))
    S.text(c, 'IF', 0, 10 * s, 28 * s, TEAL_D, outline=0)
    c.restore()


def belt(c, p, j):
    s = p['s']
    c.drawLine(j['hipl'][0] - 8 * s, j['hipl'][1] - 6 * s, j['hipr'][0] + 8 * s, j['hipr'][1] - 6 * s,
               stroke(GOLD, 12 * s))


def superhero(c, p, t, wind=1.0, glow=0.0, cape_len=1.0):
    """Draw the hero in his superhero suit. p is a pose made with the SUIT colours. Returns the joints."""
    j = J(p)
    if glow > 0:
        glow_dot(c, j['head'][0], (j['head'][1] + j['hip'][1]) / 2, 260 * p['s'], '#fff1a8', 0.5 * glow)
    cape(c, p, j, t, wind, cape_len)
    figure(c, p, t, j)
    belt(c, p, j)
    emblem(c, p, j)
    return j


def hero_pose(x, y, s=1.0, ground=G, **kw):
    p = P(x=x, y=y, s=s, ground=ground, facing=kw.pop('facing', 0.3), expr=kw.pop('expr', 'smug'), **SUIT)
    p.update(kw)
    return p


def fly_pose(x, y, s=1.0, t=0.0, d=1, expr='determined', fist=True, **kw):
    """Flying: (x, y) = hip, head toward d (1 = right), one fist forward, legs back, a little bob."""
    rot = 90 * d
    p = P(x=x, y=y + 6 * math.sin(t * 5), s=s, ground=None, rot=rot, facing=0.0, expr=expr,
          al1=-170 if fist else -150, al2=-178 if fist else -160, ar1=30, ar2=20,
          ll1=-4, ll2=6, lr1=6, lr2=14, **SUIT)
    if d < 0:
        p.update(al1=-30, al2=-20, ar1=170 if fist else 150, ar2=178 if fist else 160)
    p.update(kw)
    return p


def afterimages(c, t, draw_at, n=4, dt=0.035, a0=0.45):
    """Super-speed ghost copies: draw_at(c, tau) draws the hero as he was at time tau."""
    for k in range(n, 0, -1):
        lay = skia.Paint()
        lay.setAlphaf(a0 * (1 - k / (n + 1)))
        c.saveLayer(None, lay)
        draw_at(c, t - k * dt)
        c.restore()


def speed_lines(c, x0, y0, x1, y1, t, n=14, d=1, col='#ffffff', a=0.8, seed=3):
    rng = np.random.default_rng(seed)
    for k in range(n):
        y = rng.uniform(y0, y1)
        ln = rng.uniform(120, 360)
        x = x0 + ((rng.uniform(0, 1) * (x1 - x0) - d * t * 2600) % (x1 - x0))
        c.drawLine(x, y, x + d * ln, y, stroke(col, rng.uniform(4, 9), a))


# ------------------------------------------------------------------------------------------------- home
def bedroom(c, t, sun=1.0):
    E1.bedroom_set(c, t, mirror=False)
    if sun > 0:
        beam = skia.Paint(AntiAlias=True)
        beam.setShader(skia.GradientShader.MakeLinear([skia.Point(280, 560), skia.Point(620, 1600)],
                                                      [C('#fff3c4', 0.55 * sun), C('#fff3c4', 0.0)]))
        c.drawPath(S.path_of([(130, 890), (430, 890), (900, 1600), (420, 1600)], True), beam)


def ceiling_hole(c, x, u, t, t0=0.0, y=CEIL):
    """The hole his fist made in the ceiling: sky through it, cracks, falling plaster and a beam of sunlight."""
    if u <= 0:
        return
    r = 95 * eout(clamp(u * 3))
    beam = skia.Paint(AntiAlias=True)
    beam.setShader(skia.GradientShader.MakeLinear([skia.Point(x, y), skia.Point(x, y + 1250)],
                                                  [C('#fff6cf', 0.75 * clamp(u * 2)), C('#fff6cf', 0.0)]))
    c.drawPath(S.path_of([(x - r * 0.8, y + 12), (x + r * 0.8, y + 12), (x + r * 2.6, y + 1250),
                          (x - r * 2.6, y + 1250)], True), beam)
    pts = []
    for k in range(14):
        a = k / 14 * 2 * math.pi
        rr = r * (0.75 + 0.25 * ((k * 7) % 3) / 2)
        pts.append((x + math.cos(a) * rr, y + 13 + math.sin(a) * rr * 0.32))
    hole = S.path_of(pts, True)
    c.drawPath(hole, fill('#8fd3ff'))
    c.save()
    c.clipPath(hole, skia.ClipOp.kIntersect, True)
    c.drawCircle(x + 20, y - 10, 40, fill('#ffffff'))
    c.restore()
    c.drawPath(hole, stroke(INK, 6))
    for k in range(8):
        a = k / 8 * 2 * math.pi + 0.3
        x0, y0 = x + math.cos(a) * r, y + 13 + math.sin(a) * r * 0.32
        c.drawLine(x0, y0, x0 + math.cos(a) * 60, y0 + math.sin(a) * 22, stroke(INK, 4))
    fall = t - t0
    if 0 <= fall < 1.6:
        rng = np.random.default_rng(9)
        for k in range(16):
            vx = rng.uniform(-260, 260)
            vy = rng.uniform(-120, 80)
            px = x + vx * fall
            py = y + 20 + vy * fall + 1400 * fall * fall
            if py < FLOOR_Y:
                sz = rng.uniform(10, 24)
                S.rrect(c, px - sz / 2, py - sz / 2, sz, sz * 0.7, 4, '#e8e2f0', 3)
        for k in range(8):
            px = x + rng.uniform(-80, 80)
            py = y + 60 + fall * rng.uniform(200, 500)
            c.drawCircle(px, py, 30 + 50 * fall, fill('#ffffff', 0.5 * (1 - fall / 1.6)))


def roof(c, t, fist=0.0, bird=0.0):
    """The house from outside: the roof, and his fist bursting out of it."""
    pa = skia.Paint(AntiAlias=True)
    pa.setShader(skia.GradientShader.MakeLinear([skia.Point(0, -200), skia.Point(0, 1500)],
                                                [C('#5ab8ff'), C('#c9ecff')]))
    c.drawRect(skia.Rect.MakeLTRB(-600, -900, 1700, 2400), pa)
    glow_dot(c, 880, 300, 180, '#fff3b0', 0.6)
    c.drawCircle(880, 300, 80, fill('#fff3b0'))
    for k, (cx, cy, sc) in enumerate(((180, 420, 1.0), (700, 620, 1.2), (1100, 300, 0.9))):
        dx = (t * 14) % 260
        for d in (-1, 0, 1):
            S.oval(c, cx + dx + d * 46 * sc, cy - (12 * sc if d == 0 else 0), 52 * sc, 34 * sc, '#ffffff', 0)
    S.rrect(c, 120, 1180, 840, 900, 10, '#ffd9a8', 8)
    S.rrect(c, 700, 760, 90, 260, 6, '#b5523f', 7)
    S.shape(c, [(40, 1200), (540, 760), (1040, 1200)], '#d9674b', 8)
    for k in range(1, 6):
        y = 760 + k * 88
        half = (y - 760) / 440 * 500
        c.drawLine(540 - half, y, 540 + half, y, stroke('#b5523f', 5))
    S.rrect(c, 470, 1300, 140, 160, 10, '#bfe6ff', 7)
    c.drawLine(540, 1300, 540, 1460, stroke(INK, 5))
    if fist > 0:
        fx, fy = 470, 990
        up = eout(clamp(fist * 2.5))
        rng = np.random.default_rng(4)
        for k in range(14):
            a = rng.uniform(-2.8, -0.3)
            d = 60 + 380 * fist
            px, py = fx + math.cos(a) * d, fy - 40 + math.sin(a) * d + 700 * fist * fist
            S.rrect(c, px - 12, py - 8, 24, 16, 4, '#b5523f', 3)
        S.shape(c, [(fx - 70, fy + 10), (fx - 30, fy - 20), (fx + 10, fy + 4), (fx + 60, fy - 14), (fx + 80, fy + 20),
                    (fx, fy + 36)], '#3b2a20', 5)
        arm_top = fy - 260 * up
        S.rrect(c, fx - 34, arm_top + 70, 68, fy - arm_top - 50, 30, TEAL, 6)
        if fist > 0.15:
            for k in range(7):
                a2 = -math.pi / 2 + (k - 3) * 0.33
                c.drawLine(fx + math.cos(a2) * 110, arm_top + 20 + math.sin(a2) * 110, fx + math.cos(a2) * 170,
                           arm_top + 20 + math.sin(a2) * 170, stroke(INK, 6))
        S.rrect(c, fx - 56, arm_top - 20, 112, 104, 36, '#ffffff', 7)
        for k in range(3):
            c.drawLine(fx - 30 + k * 30, arm_top - 16, fx - 30 + k * 30, arm_top + 22, stroke(INK, 5))
        c.drawLine(fx - 50, arm_top + 40, fx + 20, arm_top + 40, stroke(INK, 5))
    if bird > 0:
        bx, by = 620 + 700 * bird, 900 - 500 * bird
        PC.bird(c, bx, by, 1.2, t * 3, 1)


# ------------------------------------------------------------------------------------------------- Mom's chores
def chore_list(c, x, y, n_lines, u=1.0, title='CHORES', length=None, rot=0.0):
    """A paper list in Mom's hand; length = how far it has unrolled (pixels)."""
    if u <= 0:
        return
    L = length if length is not None else 260
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    sc = S.back(clamp(u))
    c.scale(sc, sc)
    S.rrect(c, -110, -40, 220, L + 60, 8, '#fffdf5', 6)
    S.text(c, title, 0, 10, 40, '#e5243b', outline=0)
    for k in range(min(n_lines, int(L / 34))):
        yy = 50 + k * 34
        c.drawRect(skia.Rect.MakeXYWH(-80, yy - 12, 18, 18), stroke(INK, 3))
        c.drawLine(-50, yy - 3, 80 - (k * 37) % 50, yy - 3, stroke('#8a8aa0', 5))
    S.oval(c, 0, L + 20, 120, 18, '#f2ecd9', 5)
    c.restore()


def dishes(c, x, y, s=1.0, n=6):
    for k in range(n):
        S.oval(c, x, y - k * 16 * s, 70 * s, 14 * s, '#ffffff', 4 * s)


def basket(c, x, ground, s=1.0):
    S.shape(c, [(x - 80 * s, ground - 110 * s), (x + 80 * s, ground - 110 * s), (x + 64 * s, ground), (x - 64 * s, ground)],
            '#d9b58c', 6 * s)
    for k in range(3):
        c.drawCircle(x - 40 * s + k * 40 * s, ground - 116 * s, 26 * s, fill(['#ff8fb8', '#6ec6ff', '#7ed37e'][k]))
        c.drawCircle(x - 40 * s + k * 40 * s, ground - 116 * s, 26 * s, stroke(INK, 4 * s))


def trash(c, x, ground, s=1.0):
    S.shape(c, [(x - 60 * s, ground), (x - 70 * s, ground - 120 * s), (x - 20 * s, ground - 150 * s),
                (x + 30 * s, ground - 150 * s), (x + 70 * s, ground - 110 * s), (x + 60 * s, ground)], '#3a3a44', 6 * s,
            True, 0.25)
    c.drawLine(x - 10 * s, ground - 150 * s, x + 10 * s, ground - 175 * s, stroke(GOLD, 6 * s))


def timer_label(c, txt, x, y, u=1.0, col='#2fbf5b', bg='#141418', size=56):
    if u <= 0:
        return
    c.save()
    c.translate(x, y)
    k = S.back(clamp(u))
    c.scale(k, k)
    w = S.text_w(txt, size) + 60
    S.rrect(c, -w / 2, -size * 0.85, w, size * 1.4, 20, bg, 6)
    S.text(c, txt, 0, size * 0.32, size, col, outline=0)
    c.restore()


# ------------------------------------------------------------------------------------------------- outside
def sky(c, x0=-900, x1=2000, y1=2400, t=0.0, sun=(860, 260)):
    pa = skia.Paint(AntiAlias=True)
    pa.setShader(skia.GradientShader.MakeLinear([skia.Point(0, -600), skia.Point(0, 1500)],
                                                [C('#3fa8ff'), C('#bfe8ff')]))
    c.drawRect(skia.Rect.MakeLTRB(x0, -1500, x1, y1), pa)
    if sun is not None:
        glow_dot(c, sun[0], sun[1], 220, '#fff3b0', 0.55)
        c.drawCircle(sun[0], sun[1], 90, fill('#fff3b0'))
    for k, (cx, cy, sc) in enumerate(((-200, 300, 1.2), (300, 520, 1.0), (900, 700, 1.3), (1500, 420, 1.0),
                                       (600, 120, 0.8))):
        dx = (t * 16 * (1 + k * 0.2)) % 300
        for d in (-1, 0, 1):
            S.oval(c, cx + dx + d * 50 * sc, cy - (14 * sc if d == 0 else 0), 58 * sc, 38 * sc, '#ffffff', 0)


def city(c, t, ground=1900, x0=-1200, x1=2400, seed=2):
    """A bright city seen from the air: rows of buildings with windows (for flying shots)."""
    rng = np.random.default_rng(seed)
    cols = ['#f6c58f', '#c7b8f2', '#9fd8c5', '#f7a6a6', '#ffd98a', '#b8d8ff', '#ffb3c7']
    for row, (base, sh, sc) in enumerate(((ground - 260, '#8fb8e8', 0.75), (ground, None, 1.0))):
        bx = x0
        k = 0
        while bx < x1:
            w = rng.uniform(200, 320) * sc
            h = rng.uniform(380, 900) * sc
            col = cols[(k + row * 3) % len(cols)]
            S.rrect(c, bx, base - h, w - 14, h + 400, 6, col if row else sh, 6 if row else 0)
            if row:
                for wy in np.arange(base - h + 50, base - 40, 110):
                    for wx in np.arange(bx + 30, bx + w - 60, 80):
                        S.rrect(c, wx, wy, 44, 64, 5, '#ffffff', 4)
                        c.drawRect(skia.Rect.MakeXYWH(wx + 5, wy + 5, 34, 26), fill('#cfeaff'))
                if k % 3 == 0:
                    c.drawLine(bx + w / 2, base - h, bx + w / 2, base - h - 90, stroke(INK, 6))
                    c.drawCircle(bx + w / 2, base - h - 92, 10, fill('#e5243b'))
            bx += w
            k += 1


def school_front(c, t, ground=1560, closed=False):
    import bill_kit as BK
    BK.sky_school(c, t, ground)
    if closed:
        S.rrect(c, 520 - 110, ground - 300, 220, 70, 10, '#e5243b', 6)
        S.text(c, 'CLOSED', 520, ground - 250, 46, '#ffffff', outline=0)


def bus(c, x, y, s=1.0, t=0.0, kids=True, tilt=0.0, cheer=0.0):
    """A yellow school bus, side view. (x, y) = centre."""
    c.save()
    c.translate(x, y)
    c.rotate(tilt)
    c.scale(s, s)
    w, h = 640, 270
    S.rrect(c, -w / 2, -h / 2, w, h, 40, '#ffcf33', 7)
    S.rrect(c, -w / 2 - 34, -10, 70, 120, 16, '#ffcf33', 7)
    c.drawLine(-w / 2, 44, w / 2, 44, stroke(INK, 5))
    c.drawRect(skia.Rect.MakeXYWH(-w / 2 + 10, 60, w - 20, 16), fill('#141418'))
    for k in range(4):
        wx = -w / 2 + 120 + k * 125
        S.rrect(c, wx, -h / 2 + 28, 96, 84, 12, '#cfeaff', 5)
        if kids:
            st = KIDS[k % len(KIDS)]
            hx, hy = wx + 48, -h / 2 + 82 + 4 * math.sin(t * 6 + k) - 8 * cheer * abs(math.sin(t * 10 + k))
            c.drawCircle(hx, hy, 28, fill('#ffffff'))
            c.drawCircle(hx, hy, 28, stroke(INK, 4))
            c.drawCircle(hx - 9, hy - 4, 4, fill(INK))
            c.drawCircle(hx + 9, hy - 4, 4, fill(INK))
            if cheer > 0:
                c.drawOval(skia.Rect.MakeXYWH(hx - 9, hy + 5, 18, 14), fill(INK))
            else:
                c.drawLine(hx - 8, hy + 10, hx + 8, hy + 10, stroke(INK, 3))
            c.drawArc(skia.Rect.MakeXYWH(hx - 28, hy - 30, 56, 40), 180, 180, False, stroke(st['hair_col'], 9))
    S.rrect(c, -w / 2 + 18, -h / 2 + 28, 74, h - 60, 8, '#cfeaff', 5)
    S.text(c, 'SCHOOL BUS', 40, 30, 40, INK, outline=0)
    for wx in (-w / 2 + 120, w / 2 - 120):
        c.drawCircle(wx, h / 2, 50, fill('#2a2a33'))
        c.drawCircle(wx, h / 2, 50, stroke(INK, 6))
        c.drawCircle(wx, h / 2, 20, fill('#c9ced6'))
    c.restore()


def park(c, t, ground=G):
    sky(c, t=t, sun=(180, 260))
    c.drawRect(skia.Rect.MakeLTRB(-900, ground - 120, 2000, ground + 900), fill('#7cc576'))
    S.line(c, -900, ground - 120, 2000, ground - 120, 6)
    for k in range(16):
        gx = -600 + k * 170
        c.drawLine(gx, ground - 60 + (k % 3) * 60, gx + 16, ground - 84 + (k % 3) * 60, stroke('#5aa95a', 5))
    K.tree(c, -260, ground - 100, 1.3)
    K.tree(c, 1260, ground - 100, 1.2)


BRANCH = (720, 760)


def big_tree(c, ground=G, x=560):
    """The tree with the cat: trunk and a long branch reaching to BRANCH."""
    S.rrect(c, x - 60, ground - 900, 120, 800, 30, '#a0683f', 7)
    S.shape(c, [(x + 40, 860), (BRANCH[0] + 120, BRANCH[1] - 30), (BRANCH[0] + 130, BRANCH[1]), (x + 50, 920)], '#a0683f', 7)
    for dx, dy, r in ((-160, 560, 200), (120, 480, 230), (-20, 360, 220), (260, 620, 160), (-300, 700, 150)):
        c.drawCircle(x + dx, dy, r, fill('#58b97c'))
        c.drawCircle(x + dx, dy, r, stroke(INK, 7))
    for dx, dy, r in ((-160, 560, 192), (120, 480, 222), (-20, 360, 212), (260, 620, 152), (-300, 700, 142)):
        c.drawCircle(x + dx, dy, r, fill('#58b97c'))
    S.shape(c, [(x + 40, 860), (BRANCH[0] + 120, BRANCH[1] - 30), (BRANCH[0] + 130, BRANCH[1]), (x + 50, 920)], '#a0683f', 7)


def cat(c, x, y, t, s=0.8, mood='scared', dir=-1, ground=None):
    """The cat. mood: 'scared' (stuck, meowing), 'hiss' (puffed, ears back), 'smug' (walks off, tail up)."""
    kw = dict(x=x, y=y, s=s, dir=dir, ground=ground)
    if mood == 'hiss':
        base = Q.scared()
        base.update(expr='angry', puff=1.0, ears=-0.8, jaw=10)
    elif mood == 'smug':
        base = Q.stand()
        base.update(expr='smug', gait='walk', phase=t * 2.4)
    else:
        base = Q.crouch()
        base.update(expr='shock', ears=0.3)
    kw.update(base)
    p = Q.qpose(**kw)
    return Q.cat(c, p, t)


def emergency(c, x, y, u, t):
    if u <= 0:
        return
    on = (t * 6) % 1 < 0.6
    c.save()
    c.translate(x, y)
    k = S.back(clamp(u))
    c.scale(k, k)
    S.rrect(c, -330, -70, 660, 140, 30, '#e5243b' if on else '#b51a2c', 8)
    S.text(c, 'EMERGENCY!', 0, 26, 76, '#ffffff', outline=0)
    c.restore()


def scratches(c, p, j, u=1.0):
    if u <= 0:
        return
    hx, hy = j['head']
    R = 58 * p['s']
    for k in range(3):
        x0 = hx - R * 0.5 + k * R * 0.32
        c.drawLine(x0, hy - R * 0.5, x0 + R * 0.35, hy + R * 0.25 * u, stroke('#e5243b', 5 * p['s'], 0.9))


def poof_suit(c, x, y, u):
    E1.poof(c, x, y, 300, u, '#fff3c4')
