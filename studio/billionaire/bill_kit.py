"""IF I WERE A BILLIONAIRE - the rich look, rich sets and props, drawn in the Girl video's style
(flat colours, thick ink outlines, white highlights)."""
import math
import random
import sys

sys.path.insert(0, '/home/claude/stick')
sys.path.insert(0, '/home/claude/stick/baby')
import skia  # noqa: E402

import kit as K  # noqa: E402
import stick as S  # noqa: E402
from stick import INK, fill, lerp, stroke  # noqa: E402

GOLD, GOLD_D, GOLD_L = '#f2c14e', '#c98f17', '#ffe7a3'
CREAM, CREAM_D = '#fbf1d9', '#efe0bb'
MARBLE, MARBLE_V = '#f1ece4', '#d9d1c4'
NAVY = '#1f2b4d'
WINE = '#8e1f2f'
MONEY, MONEY_D = '#7ccf7a', '#3f9a48'

# ------------------------------------------------------------------------------------------------ people
HERO_RICH = dict(hair='boy', top=NAVY, pants=NAVY)
BUTLER = dict(hair='boy', hair_col='#b9bec6', top='#1a1a1f', pants='#1a1a1f')
WAITER = dict(hair='boy', hair_col='#2b2b33', top='#1a1a1f', pants='#1a1a1f')
TEACHER = dict(hair='bun', hair_col='#7a5230', dress='#5b8def')
FRIENDS = [dict(hair='boy', hair_col='#2b2b33', top='#ff9f43', pants='#3f5a8a'),
           dict(hair='girl', hair_col='#5a3825', dress='#8e5cf0'),
           dict(hair='boy', hair_col='#6b3e26', top='#3ec28f', pants='#2d3142')]
COUSIN_COLS = ['#ff6f6f', '#ffb347', '#57b27c', '#5b8def', '#c77dff', '#ff8ac6', '#3ec2c2', '#f2c14e', '#8e5cf0',
               '#ff9f43', '#6fcf97', '#e0566c']
HAIRS = ['boy', 'girl', 'pony', 'bun']
HAIR_COLS = ['#2b2b33', '#6b3e26', '#d08a3c', '#1d1d24', '#5a3825', '#b9542f']


def cousin_style(k):
    rnd = random.Random(500 + k)
    hair = HAIRS[k % 4]
    col = COUSIN_COLS[(k * 5) % len(COUSIN_COLS)]
    st = dict(hair=hair, hair_col=rnd.choice(HAIR_COLS))
    if hair in ('girl', 'pony', 'bun') and k % 3 != 0:
        st['dress'] = col
    else:
        st.update(top=col, pants=rnd.choice(['#3f5a8a', '#2d3142', '#6b5b4b', '#4a6b8a']))
    return st


def _torso_frame(j):
    nx, ny = j['neck']
    hx, hy = j['hip']
    ux, uy = hx - nx, hy - ny
    ln = math.hypot(ux, uy) or 1.0
    return nx, ny, ux / ln, uy / ln, ln


def shirt_v(c, j, s, tie=GOLD, bow=False):
    """White shirt V and a tie (or a bow tie) on a suit jacket."""
    nx, ny, ux, uy, ln = _torso_frame(j)
    px, py = -uy, ux
    w = 17 * s
    d = ln * 0.42
    S.shape(c, [(nx + px * w, ny + py * w), (nx - px * w, ny - py * w), (nx + ux * d, ny + uy * d)], '#ffffff', 5 * s)
    if bow:
        bx, by = nx + ux * 10 * s, ny + uy * 10 * s
        for sd in (-1, 1):
            S.shape(c, [(bx, by), (bx + px * sd * 18 * s - ux * 9 * s, by + py * sd * 18 * s - uy * 9 * s),
                        (bx + px * sd * 18 * s + ux * 9 * s, by + py * sd * 18 * s + uy * 9 * s)], '#1a1a1f', 4 * s)
        c.drawCircle(bx, by, 5 * s, fill('#1a1a1f'))
        return
    if tie:
        a = ln * 0.08
        b = ln * 0.62
        tw = 8 * s
        S.shape(c, [(nx + ux * a + px * tw * 0.8, ny + uy * a + py * tw * 0.8),
                    (nx + ux * a - px * tw * 0.8, ny + uy * a - py * tw * 0.8),
                    (nx + ux * (b - 12 * s) - px * tw * 1.3, ny + uy * (b - 12 * s) - py * tw * 1.3),
                    (nx + ux * b, ny + uy * b),
                    (nx + ux * (b - 12 * s) + px * tw * 1.3, ny + uy * (b - 12 * s) + py * tw * 1.3)], tie, 4 * s)


def head_frame(c, p, j):
    hx, hy = j['head']
    c.save()
    c.translate(hx, hy)
    c.rotate(p.get('torso', 0) + p.get('head', 0) + p.get('rot', 0))
    return 58 * p['s']


def shades(c, p, j, mode=1.0):
    """Black sunglasses. mode: 1 on the eyes, 'down' slid down the nose (eyes show above), 'up' on the forehead."""
    if not mode:
        return
    R = head_frame(c, p, j)
    fx = p.get('facing', 0.0) * R * 0.2
    y = -R * 0.06
    if mode == 'down':
        y = R * 0.3
    elif mode == 'up':
        y = -R * 0.62
    for sx in (-1, 1):
        S.rrect(c, fx + sx * R * 0.33 - R * 0.21, y - R * 0.15, R * 0.42, R * 0.3, R * 0.12, '#15151b', R * 0.06)
        c.drawLine(fx + sx * R * 0.33 - R * 0.1, y - R * 0.07, fx + sx * R * 0.33 - R * 0.02, y - R * 0.11,
                   stroke('#ffffff', R * 0.05, 0.85))
    c.drawLine(fx - R * 0.13, y - R * 0.04, fx + R * 0.13, y - R * 0.04, stroke(INK, R * 0.06))
    c.restore()


def watch(c, j, s, side='l'):
    ex, ey = j['el' + side]
    hx, hy = j['hand' + side]
    wx, wy = lerp(ex, hx, 0.78), lerp(ey, hy, 0.78)
    c.drawCircle(wx, wy, 9.5 * s, fill(GOLD))
    c.drawCircle(wx, wy, 9.5 * s, stroke(INK, 4 * s))
    c.drawCircle(wx - 3 * s, wy - 3 * s, 2.6 * s, fill('#ffffff'))


def apron(c, j, s, col='#ffffff'):
    nx, ny, ux, uy, ln = _torso_frame(j)
    px, py = -uy, ux
    top = ln * 0.35
    bot = ln + 70 * s
    w0, w1 = 22 * s, 34 * s
    S.shape(c, [(nx + ux * top + px * w0, ny + uy * top + py * w0), (nx + ux * top - px * w0, ny + uy * top - py * w0),
                (nx + ux * bot - px * w1, ny + uy * bot - py * w1), (nx + ux * bot + px * w1, ny + uy * bot + py * w1)],
            col, 5 * s)


def rich(c, p, j, t=0.0, mode=1.0, tie=True, wrist=True, apron_on=False):
    """The billionaire hero's extras over a drawn figure: shirt + gold tie, gold watch, sunglasses."""
    s = p['s']
    if p.get('top') == NAVY:
        shirt_v(c, j, s, GOLD if tie else None)
    if apron_on:
        apron(c, j, s, '#ffffff')
    if wrist:
        watch(c, j, s, 'l')
    shades(c, p, j, mode)


def butler_extras(c, p, j, towel=True):
    s = p['s']
    shirt_v(c, j, s, None, bow=True)
    if towel:
        ex, ey = j['ell']
        hx, hy = j['handl']
        mx, my = lerp(ex, hx, 0.5), lerp(ey, hy, 0.5)
        S.rrect(c, mx - 14 * s, my - 6 * s, 28 * s, 52 * s, 6 * s, '#ffffff', 4 * s)


def handbag(c, x, y, s=1.0, col='#c0504d'):
    c.drawArc(skia.Rect.MakeXYWH(x - 16 * s, y - 22 * s, 32 * s, 30 * s), 180, 180, False, stroke(INK, 5 * s))
    S.rrect(c, x - 26 * s, y - 6 * s, 52 * s, 40 * s, 8 * s, col, 5 * s)


# ------------------------------------------------------------------------------------------------ props
def chandelier(c, x, y, s=1.0, t=0.0):
    c.drawLine(x, y - 400 * s, x, y, stroke(INK, 6 * s))
    sw = 3 * math.sin(t * 1.3)
    c.save()
    c.translate(x, y)
    c.rotate(sw * 0.3)
    S.oval(c, 0, 0, 34 * s, 22 * s, GOLD, 6 * s)
    for k in range(-2, 3):
        ax = k * 46 * s
        c.drawLine(0, 6 * s, ax, 40 * s, stroke(GOLD_D, 7 * s))
        c.drawLine(0, 6 * s, ax, 40 * s, stroke(INK, 2 * s, 0.4))
        S.rrect(c, ax - 7 * s, 26 * s, 14 * s, 22 * s, 4 * s, '#fff8e1', 4 * s)
        c.drawCircle(ax, 18 * s, 7 * s, fill('#ffd84a', 0.9))
        for d in range(2):
            c.drawCircle(ax + (d - 0.5) * 10 * s, 62 * s + d * 12 * s, 6 * s, fill('#e8f6ff'))
            c.drawCircle(ax + (d - 0.5) * 10 * s, 62 * s + d * 12 * s, 6 * s, stroke(INK, 3 * s))
    c.restore()
    c.drawCircle(x, y + 30 * s, 140 * s, fill('#fff4c2', 0.18))


def bill_note(c, x, y, ang, s=1.0, a=1.0):
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    S.rrect(c, -34 * s, -16 * s, 68 * s, 32 * s, 5 * s, MONEY, 4 * s, alpha=a)
    c.drawCircle(0, 0, 9 * s, fill(MONEY_D, a))
    S.text(c, '$', 0, 6 * s, 18 * s, '#ffffff', outline=0, alpha=a)
    c.restore()


def money_rain(c, t, x0, x1, y0, y1, n=26, seed=7, speed=1.0, a=1.0):
    rnd = random.Random(seed)
    for k in range(n):
        x = rnd.uniform(x0, x1)
        ph = rnd.random()
        sp = rnd.uniform(0.55, 1.0) * speed
        u = (ph + t * sp * 0.45) % 1.0
        y = lerp(y0, y1, u)
        x += 30 * math.sin(t * 2.2 + k)
        bill_note(c, x, y, 25 * math.sin(t * 3 + k * 1.7), rnd.uniform(0.8, 1.15), a)


def gold_bed(c, x0=30, x1=600, ground=1560, blanket=GOLD):
    """Same place as the old bed, but gold. Returns the mattress top y."""
    top = ground - 230
    S.shape(c, [(x0, ground), (x0, ground - 470), (x0 + 28, ground - 520), (x0 + 60, ground - 470), (x0 + 60, ground)],
            GOLD, 7, smooth_k=0.1)
    c.drawCircle(x0 + 30, ground - 528, 16, fill(GOLD_L))
    c.drawCircle(x0 + 30, ground - 528, 16, stroke(INK, 6))
    S.rrect(c, x1 - 44, ground - 290, 44, 290, 12, GOLD, 7)
    c.drawCircle(x1 - 22, ground - 300, 13, fill(GOLD_L))
    c.drawCircle(x1 - 22, ground - 300, 13, stroke(INK, 5))
    S.rrect(c, x0 + 40, top + 70, x1 - x0 - 60, 90, 10, GOLD_D, 7)
    S.rrect(c, x0 + 46, top, x1 - x0 - 80, 84, 26, '#ffffff', 7)
    for lx in (x0 + 70, x1 - 70):
        S.rrect(c, lx - 14, ground - 72, 28, 72, 6, GOLD_D, 6)
    return top


def gold_blanket(c, x0, x1, top, lump=0.0):
    pts = [(x0, top + 70), (x0, top + 18 - lump * 0.6), (lerp(x0, x1, 0.25), top - lump), (lerp(x0, x1, 0.5), top - lump * 0.7),
           (lerp(x0, x1, 0.8), top - lump * 0.45), (x1, top + 10 - lump * 0.2), (x1 + 6, top + 100), (x0, top + 100)]
    S.shape(c, pts, GOLD, 7, smooth_k=0.12)
    for k in range(3):
        S.text(c, '$', lerp(x0, x1, 0.25 + 0.25 * k), top + 64 - lump * 0.3, 34, GOLD_D, outline=0)


def marble_floor(c, ground, x0=-600, x1=1700):
    c.drawRect(skia.Rect.MakeLTRB(x0, ground, x1, ground + 900), fill(MARBLE))
    for k in range(1, 9):
        y = ground + k * k * 9 + 18 * k
        S.line(c, x0, y, x1, y, 3, MARBLE_V)
    rnd = random.Random(3)
    for k in range(14):
        x = rnd.uniform(x0, x1)
        y = ground + rnd.uniform(20, 380)
        c.drawLine(x, y, x + rnd.uniform(40, 120), y + rnd.uniform(-20, 20), stroke(MARBLE_V, 3))


def rich_room(c, ground=1560, ceiling=330, wall=CREAM, x0=-600, x1=1700):
    """A rich room: cream wall, gold trim, marble floor."""
    c.drawRect(skia.Rect.MakeLTRB(x0, -900, x1, ground), fill(wall))
    if ceiling is not None:
        c.drawRect(skia.Rect.MakeLTRB(x0, -900, x1, ceiling), fill(CREAM_D))
        c.drawRect(skia.Rect.MakeLTRB(x0, ceiling, x1, ceiling + 26), fill(GOLD))
        S.line(c, x0, ceiling, x1, ceiling, 7)
        S.line(c, x0, ceiling + 26, x1, ceiling + 26, 5)
    for x in range(x0 + 40, x1, 260):
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, ground - 400, 200, 300), 14, 14), stroke(GOLD_D, 4, 0.55))
    marble_floor(c, ground, x0, x1)
    c.drawRect(skia.Rect.MakeLTRB(x0, ground - 34, x1, ground), fill(GOLD))
    S.line(c, x0, ground - 34, x1, ground - 34, 5)
    S.line(c, x0, ground, x1, ground, 7)


def gold_window(c, x, y, w, h):
    K.window(c, x, y, w, h, curtains=None)
    for sx in (0, 1):
        cx = x - 70 if sx == 0 else x + w - 10
        S.shape(c, [(cx, y - 40), (cx + 80, y - 40), (cx + 70 - 30 * sx, y + h * 0.5), (cx + 80, y + h + 40), (cx, y + h + 40),
                    (cx + 10 + 30 * sx, y + h * 0.5)], '#b3122e', 7, smooth_k=0.12)
        c.drawLine(cx + 40, y - 30, cx + 40, y + h + 30, stroke(GOLD, 6, 0.9))
    S.rrect(c, x - 90, y - 60, w + 180, 34, 10, GOLD, 6)


def mansion_bedroom(c, t, ground=1560):
    """The Girl video's bedroom layout (bed on the left, window, frame), turned rich."""
    rich_room(c, ground, 330)
    gold_window(c, 130, 560, 300, 330)
    S.rrect(c, 505, 545, 180, 220, 10, GOLD, 8)
    S.rrect(c, 525, 565, 140, 180, 6, '#9fd3ff', 5)
    S.text(c, '$', 595, 690, 110, '#2e7d32', outline=0)
    chandelier(c, 520, 420, 1.0, t)


def gold_bathroom(c, t, ground=1560):
    rich_room(c, ground, 330, wall='#f6f2ea')
    for x in range(-600, 1700, 120):
        c.drawLine(x, 330, x, ground - 34, stroke('#e6dfd2', 3))
    S.rrect(c, 330, 520, 420, 420, 30, GOLD, 10)
    S.rrect(c, 360, 550, 360, 360, 20, '#dff1fb', 5)
    c.drawLine(400, 600, 470, 540, stroke('#ffffff', 10, 0.8))
    S.rrect(c, 380, ground - 420, 320, 50, 20, '#ffffff', 7)
    S.shape(c, [(470, ground - 372), (610, ground - 372), (580, ground), (500, ground)], GOLD, 7)
    c.drawLine(640, ground - 420, 640, ground - 480, stroke(GOLD_D, 12))
    c.drawLine(640, ground - 480, 590, ground - 480, stroke(GOLD_D, 12))
    S.rrect(c, 820, 700, 40, 360, 10, GOLD_D, 5)
    S.rrect(c, 790, 760, 100, 200, 14, '#ffffff', 6)


def toothbrush(c, x, y, ang=0.0, s=1.0, foam=0.0):
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    S.rrect(c, -8 * s, -110 * s, 16 * s, 120 * s, 6 * s, GOLD, 4 * s)
    S.rrect(c, -10 * s, -146 * s, 20 * s, 40 * s, 6 * s, '#ffffff', 4 * s)
    if foam > 0:
        for k in range(5):
            c.drawCircle((k - 2) * 9 * s, -150 * s - (k % 2) * 8 * s, 9 * s * foam, fill('#ffffff'))
            c.drawCircle((k - 2) * 9 * s, -150 * s - (k % 2) * 8 * s, 9 * s * foam, stroke(INK, 2.5 * s))
    c.restore()


def gold_door(c, x, ground, w=340, h=640, open_u=0.0):
    """Tall gold double doors, centred on x. open_u 0..1 swings the leaves open (we see the hall light)."""
    top = ground - h
    fw = w / 2 + 34
    arch = skia.Path()
    arch.moveTo(x - fw, ground)
    arch.lineTo(x - fw, top + 40)
    arch.quadTo(x - fw, top - 70, x, top - 70)
    arch.quadTo(x + fw, top - 70, x + fw, top + 40)
    arch.lineTo(x + fw, ground)
    arch.close()
    c.drawPath(arch, fill(GOLD_D))
    c.drawPath(arch, stroke(INK, 8))
    c.drawRect(skia.Rect.MakeLTRB(x - w / 2, top + 30, x + w / 2, ground), fill('#fff3cf'))
    for sd in (-1, 1):
        lw_ = w / 2 * (1 - 0.82 * open_u)
        x0 = x + sd * w / 2
        x1 = x0 - sd * lw_
        S.rrect(c, min(x0, x1), top + 30, abs(x1 - x0), h - 30, 10, GOLD, 7)
        if lw_ > 40:
            kx = x1 + sd * 22
            c.drawCircle(kx, top + h * 0.55, 10, fill(GOLD_L))
            c.drawCircle(kx, top + h * 0.55, 10, stroke(INK, 5))
            S.rrect(c, min(x0, x1) + 24, top + 70, abs(x1 - x0) - 48, h * 0.35, 8, GOLD_L, 4)


def phone_big(c, x, y, s=1.0, mode='bank', u=1.0, t=0.0, zeros_lit=9, notes=0):
    """A big phone in the hero's hand / on the floor. mode 'bank' shows the balance, 'calls' a stack of missed calls."""
    w, h = 260 * s, 470 * s
    S.rrect(c, x - w / 2, y - h / 2, w, h, 40 * s, '#15151b', 8 * s)
    sx, sy, sw, sh = x - w / 2 + 16 * s, y - h / 2 + 30 * s, w - 32 * s, h - 60 * s
    S.rrect(c, sx, sy, sw, sh, 26 * s, '#f6f8ff', 0)
    if mode == 'bank':
        S.rrect(c, sx, sy, sw, 80 * s, 26 * s, '#2e7d32', 0)
        c.drawRect(skia.Rect.MakeXYWH(sx, sy + 50 * s, sw, 30 * s), fill('#2e7d32'))
        S.text(c, 'MY BANK', x, sy + 52 * s, 30 * s, '#ffffff', outline=0)
        S.text(c, 'BALANCE', x, sy + 140 * s, 24 * s, '#7a8190', outline=0)
        digits = '$1,000,000,000'
        size = 34 * s
        tw = S.text_w(digits, size)
        if tw > sw * 0.9:
            size *= sw * 0.9 / tw
            tw = S.text_w(digits, size)
        cx = x - tw / 2
        zc = 0
        for ch in digits:
            cw = S.text_w(ch, size)
            col = '#15151b'
            if ch == '0':
                zc += 1
                if zc <= zeros_lit:
                    col = '#e53935' if (zc == zeros_lit and zeros_lit < 9) else '#2e7d32'
            S.text(c, ch, cx, sy + 196 * s, size, col, outline=0, align='left')
            cx += cw
        for k in range(3):
            S.rrect(c, sx + 18 * s, sy + 240 * s + k * 44 * s, sw - 36 * s, 30 * s, 8 * s, '#e3e8f3', 0)
    elif mode == 'calls':
        S.text(c, '%d MISSED CALLS' % max(1, notes), x, sy + 50 * s, 24 * s, '#e53935', outline=0)
        names = ['Cousin Raj', 'Cousin #2', 'Cousin Tina', 'Cousin #47', 'Cousin ???', 'Uncle Bob']
        for k in range(min(5, len(names))):
            yy = sy + 80 * s + k * 62 * s
            S.rrect(c, sx + 12 * s, yy, sw - 24 * s, 50 * s, 12 * s, '#ffffff', 3 * s)
            c.drawCircle(sx + 40 * s, yy + 25 * s, 14 * s, fill('#57b27c'))
            S.text(c, names[k], sx + 64 * s, yy + 33 * s, 20 * s, '#15151b', outline=0, align='left')
    c.drawCircle(x, y - h / 2 + 16 * s, 5 * s, fill('#3a3a44'))


def ring_waves(c, x, y, t, r0=150, n=3, col='#ffffff'):
    for k in range(n):
        u = ((t * 2.0) + k / n) % 1.0
        r = r0 + 90 * u
        a = (1 - u) * 0.9
        for sd in (-1, 1):
            c.drawArc(skia.Rect.MakeXYWH(x - r, y - r, 2 * r, 2 * r), (-30 if sd > 0 else 150) - 0, 60, False,
                      stroke(col, 8, a))


# ---------------------------------------------------------------------------------------------- outside
def sky_school(c, t, ground=1560):
    c.drawRect(skia.Rect.MakeLTRB(-800, -900, 1900, ground), fill('#9fd8ff'))
    c.drawRect(skia.Rect.MakeLTRB(-800, 600, 1900, ground), fill('#bfe6ff'))
    for k, (cx, cy, sc) in enumerate(((120, 520, 1.0), (760, 380, 1.3), (1250, 640, 0.9), (-300, 700, 1.1))):
        dx = (t * 12 * (1 + k * 0.3)) % 200
        for d in (-1, 0, 1):
            S.oval(c, cx + dx + d * 46 * sc, cy - (12 * sc if d == 0 else 0), 52 * sc, 34 * sc, '#ffffff', 0)
    # school building
    bx, bw, bh = 520, 760, 520
    S.rrect(c, bx - bw / 2, ground - bh, bw, bh, 8, '#d9674b', 8)
    S.shape(c, [(bx - bw / 2 - 30, ground - bh), (bx, ground - bh - 170), (bx + bw / 2 + 30, ground - bh)], '#a8473a', 8)
    c.drawCircle(bx, ground - bh - 60, 52, fill('#ffffff'))
    c.drawCircle(bx, ground - bh - 60, 52, stroke(INK, 6))
    c.drawLine(bx, ground - bh - 60, bx, ground - bh - 96, stroke(INK, 6))
    c.drawLine(bx, ground - bh - 60, bx + 26, ground - bh - 60, stroke(INK, 6))
    S.rrect(c, bx - 150, ground - bh + 30, 300, 70, 12, '#ffffff', 6)
    S.text(c, 'SCHOOL', bx, ground - bh + 86, 52, '#15151b', outline=0)
    for r in range(2):
        for k in range(5):
            if k == 2 and r == 1:
                continue
            S.rrect(c, bx - bw / 2 + 50 + k * 140, ground - bh + 140 + r * 170, 100, 110, 6, '#bfe6ff', 6)
    S.rrect(c, bx - 60, ground - 220, 120, 220, 10, '#8a5a3a', 7)
    c.drawRect(skia.Rect.MakeLTRB(-800, ground, 1900, ground + 900), fill('#7cc576'))
    S.line(c, -800, ground, 1900, ground, 7)
    for k in range(12):
        gx = -300 + k * 190
        c.drawLine(gx, ground + 60 + (k % 3) * 70, gx + 18, ground + 40 + (k % 3) * 70, stroke('#5aa95a', 5))


def helicopter(c, x, y, s=1.0, t=0.0, tilt=0.0, rotor=1.0, pilot=False):
    """A gold helicopter, side view, nose to the right. (x, y) = cabin centre. pilot: the hero in shades waves."""
    c.save()
    c.translate(x, y)
    c.rotate(tilt)
    c.scale(s, s)
    S.shape(c, [(-60, -20), (-330, -40), (-340, -10), (-60, 20)], GOLD_D, 7)
    S.shape(c, [(-330, -40), (-372, -96), (-344, -96), (-300, -38)], GOLD, 7)
    rr = 44
    ang = (t * 1800) % 360
    c.save()
    c.translate(-340, -40)
    c.rotate(ang)
    c.drawLine(-rr, 0, rr, 0, stroke(INK, 8))
    c.restore()
    S.oval(c, 0, 0, 150, 96, GOLD, 8)
    S.shape(c, [(40, -70), (128, -30), (140, 10), (40, 10)], '#9fd3ff', 6, smooth_k=0.1)
    if pilot:
        c.save()
        win = skia.Path()
        win.addPoly([(42, -68), (126, -30), (138, 8), (42, 8)], True)
        c.clipPath(win, skia.ClipOp.kIntersect, True)
        c.drawCircle(80, -14, 36, fill('#ffffff'))
        c.drawCircle(80, -14, 36, stroke(INK, 5))
        for sx in (-1, 1):
            S.rrect(c, 80 + sx * 13 - 11, -26, 22, 14, 5, '#15151b', 0)
        c.drawLine(68, -19, 92, -19, stroke('#15151b', 4))
        c.drawArc(skia.Rect.MakeXYWH(70, -6, 22, 14), 10, 160, False, stroke(INK, 4))
        c.restore()
        c.drawPath(win, stroke(INK, 6))
    c.drawLine(70, -50, 100, -20, stroke('#ffffff', 6, 0.8))
    S.text(c, '$', -40, 30, 70, GOLD_D, outline=0)
    for sx in (-70, 70):
        c.drawLine(sx, 80, sx - 10, 130, stroke(INK, 7))
    c.drawLine(-130, 130, 130, 130, stroke(INK, 9))
    c.drawLine(130, 130, 150, 116, stroke(INK, 9))
    c.drawLine(0, -96, 0, -126, stroke(INK, 10))
    w = 330 * rotor
    ph = math.sin(t * 60)
    c.drawLine(-w * ph, -128, w * ph, -128, stroke(INK, 10))
    c.drawOval(skia.Rect.MakeXYWH(-w, -140, 2 * w, 24), stroke('#5b6170', 4, 0.35 * rotor))
    c.restore()


def wind_lines(c, x, y, t, w=500, n=6, col='#ffffff', a=0.8):
    for k in range(n):
        u = (t * 2.6 + k / n) % 1.0
        yy = y + (k - n / 2) * 26
        xx = x + (u - 0.5) * w
        c.drawLine(xx - 60, yy, xx + 60, yy, stroke(col, 6, a * (1 - abs(u - 0.5) * 2)))


def classroom(c, t, ground=1560):
    K.room(c, ground, 330, wall='#fff3dc')
    S.rrect(c, 140, 560, 800, 380, 14, '#2f6b4f', 10)
    S.text(c, 'MATH', 540, 650, 64, '#ffffff', outline=0)
    S.text(c, '1 + 1 = 2', 540, 760, 70, '#ffffff', outline=0)
    S.rrect(c, 160, 940, 760, 24, 6, '#a8744c', 6)
    S.rrect(c, 980, 520, 140, 140, 70, '#ffffff', 7)
    c.drawLine(1050, 590, 1050, 545, stroke(INK, 6))
    c.drawLine(1050, 590, 1085, 590, stroke(INK, 6))


def desk(c, x, ground, s=1.0):
    S.rrect(c, x - 80 * s, ground - 150 * s, 160 * s, 26 * s, 6 * s, '#c48d5f', 6 * s)
    for sx in (-60, 60):
        c.drawLine(x + sx * s, ground - 124 * s, x + sx * s, ground, stroke(INK, 7 * s))


def restaurant(c, t, ground=1560):
    rich_room(c, ground, 330, wall='#7a1c2a')
    for x in (140, 940):
        S.rrect(c, x - 26, 380, 52, ground - 380, 8, GOLD, 7)
    S.rrect(c, 330, 560, 420, 300, 14, GOLD, 8)
    S.rrect(c, 352, 582, 376, 256, 8, '#f6d6a8', 5)
    S.oval(c, 540, 700, 120, 70, '#e8a85c', 0)
    chandelier(c, 540, 430, 1.1, t)


def dining_table(c, x, ground, w=520, s=1.0):
    top = ground - 230 * s
    S.rrect(c, x - w / 2, top, w, 40 * s, 10, '#ffffff', 7)
    S.shape(c, [(x - w / 2, top + 20), (x + w / 2, top + 20), (x + w / 2 - 20, top + 150 * s), (x - w / 2 + 20, top + 150 * s)],
            '#ffffff', 7)
    c.drawLine(x, top + 150 * s, x, ground, stroke(INK, 12 * s))
    S.oval(c, x, ground, 70 * s, 14 * s, '#2b2b33', 0)
    for k in range(-1, 2):
        S.oval(c, x + k * 150 * s, top + 6, 46 * s, 12 * s, '#f1ece4', 5)
        S.oval(c, x + k * 150 * s, top + 2, 26 * s, 7 * s, '#e8a85c', 0)
    return top


def bill_folder(c, x, y, s=1.0, ang=0.0, open_u=0.0):
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    S.rrect(c, -70 * s, -46 * s, 140 * s, 92 * s, 10 * s, '#1a1a1f', 6 * s)
    if open_u > 0:
        S.rrect(c, -60 * s, -40 * s - 60 * s * open_u, 120 * s, 80 * s, 8 * s, '#ffffff', 5 * s)
        S.text(c, 'BILL', 0, -10 * s - 60 * s * open_u, 26 * s, '#15151b', outline=0)
        S.text(c, '$9,999', 0, 22 * s - 60 * s * open_u, 26 * s, '#e53935', outline=0)
    else:
        S.text(c, '$', 0, 16 * s, 46 * s, GOLD, outline=0)
    c.restore()


# ---------------------------------------------------------------------------------------------- kitchen
def gold_kitchen(c, t, ground=1560, sign=None):
    rich_room(c, ground, 330, wall='#fff6e0')
    for x in range(-200, 1500, 170):
        S.rrect(c, x, 470, 150, 230, 10, GOLD, 6)
        c.drawCircle(x + 120, 590, 9, fill(GOLD_L))
        c.drawCircle(x + 120, 590, 9, stroke(INK, 4))
    for x in range(-200, 1500, 170):
        S.rrect(c, x, ground - 300, 150, 300, 10, GOLD_D, 6)
    S.rrect(c, -260, ground - 330, 1900, 40, 8, '#f6f3ee', 7)
    if sign:
        S.rrect(c, 380, 360, 320, 90, 14, '#15151b', 0)
        S.text(c, sign, 540, 424, 54, GOLD, outline=0)


def sink(c, x, ground, w=420):
    top = ground - 330
    S.rrect(c, x - w / 2, top - 30, w, 60, 18, '#cfd6de', 7)
    S.rrect(c, x - w / 2 + 30, top - 18, w - 60, 40, 14, '#8fb7d6', 5)
    c.drawLine(x + w / 2 - 70, top - 30, x + w / 2 - 70, top - 120, stroke(GOLD_D, 14))
    c.drawLine(x + w / 2 - 70, top - 120, x + w / 2 - 130, top - 120, stroke(GOLD_D, 14))
    c.drawLine(x + w / 2 - 70, top - 30, x + w / 2 - 70, top - 120, stroke(INK, 3, 0.5))
    return top


def dish_mountain(c, x, base, w=520, h=520, seed=4, t=0.0, wobble=0.0):
    """A huge pile of plates, bowls and cups (white with gold rims), narrowing to the top."""
    rnd = random.Random(seed)
    rows = int(h / 26)
    for r in range(rows):
        u = r / max(1, rows - 1)
        rw = w * (1 - 0.75 * u)
        y = base - r * 26
        n = max(1, int(rw / 70))
        for k in range(n):
            xx = x - rw / 2 + (k + 0.5) * rw / n + rnd.uniform(-10, 10) + wobble * math.sin(t * 9 + r) * 4
            kind = rnd.random()
            if kind < 0.6:
                S.oval(c, xx, y, 40, 11, '#ffffff', 4)
                c.drawOval(skia.Rect.MakeXYWH(xx - 30, y - 6, 60, 12), stroke(GOLD, 3))
            elif kind < 0.85:
                S.shape(c, [(xx - 30, y - 14), (xx + 30, y - 14), (xx + 20, y + 10), (xx - 20, y + 10)], '#f4f7fb', 4)
            else:
                S.rrect(c, xx - 16, y - 26, 32, 36, 6, '#ffffff', 4)
                c.drawArc(skia.Rect.MakeXYWH(xx + 10, y - 20, 20, 20), -90, 180, False, stroke(INK, 4))


def kitchen_hall(c, t, n=12, ground=1560, spacing=560):
    """Twelve gold kitchens in a row, each with a sign and its own dish mountain."""
    rich_room(c, ground, 330, wall='#fff6e0', x0=-800, x1=n * spacing + 800)
    for k in range(n):
        x = 300 + k * spacing
        S.rrect(c, x - 220, 470, 440, 240, 12, GOLD, 6)
        S.rrect(c, x - 200, ground - 300, 400, 300, 12, GOLD_D, 6)
        S.rrect(c, x - 130, 380, 260, 70, 12, '#15151b', 0)
        S.text(c, 'KITCHEN %d' % (k + 1), x, 430, 40, GOLD, outline=0)
        dish_mountain(c, x, ground - 340, 300, 220, seed=11 + k)
        if k < n - 1:
            S.rrect(c, x + spacing / 2 - 30, 360, 60, ground - 360, 8, CREAM_D, 6)


# ---------------------------------------------------------------------------------------------- maids
def maid(c, x, ground, s=0.4, t=0.0, k=0, wave=0.0):
    """A small simple maid: black dress, white apron and cap."""
    hy = ground - 520 * s
    bob = 4 * s * math.sin(t * 6 + k)
    S.shape(c, [(x - 40 * s, ground - 60 * s), (x + 40 * s, ground - 60 * s), (x + 22 * s, hy + 80 * s), (x - 22 * s, hy + 80 * s)],
            '#1a1a1f', 6 * s)
    S.shape(c, [(x - 22 * s, ground - 90 * s), (x + 22 * s, ground - 90 * s), (x + 14 * s, hy + 120 * s), (x - 14 * s, hy + 120 * s)],
            '#ffffff', 4 * s)
    for sd in (-1, 1):
        c.drawLine(x + sd * 10 * s, ground - 60 * s, x + sd * 12 * s, ground, stroke(INK, 10 * s))
    ang = -150 * wave * (1 if k % 2 else 0.6)
    ax, ay = x + 24 * s, hy + 90 * s
    c.drawLine(ax, ay, ax + 70 * s * math.sin(math.radians(30 - ang * 0.5)), ay + 70 * s * math.cos(math.radians(30 - ang * 0.5)) * (1 - 2 * wave),
               stroke(INK, 10 * s))
    c.drawLine(x - 24 * s, hy + 90 * s, x - 34 * s, hy + 160 * s, stroke(INK, 10 * s))
    c.drawCircle(x, hy + bob, 48 * s, fill('#ffffff'))
    c.drawCircle(x, hy + bob, 48 * s, stroke(INK, 8 * s))
    S.shape(c, [(x - 40 * s, hy - 26 * s + bob), (x + 40 * s, hy - 26 * s + bob), (x + 26 * s, hy - 56 * s + bob),
                (x - 26 * s, hy - 56 * s + bob)], '#ffffff', 5 * s)
    for sd in (-1, 1):
        c.drawCircle(x + sd * 15 * s, hy - 2 * s + bob, 6 * s, fill(INK))
    c.drawArc(skia.Rect.MakeXYWH(x - 14 * s, hy + 6 * s + bob, 28 * s, 18 * s), 10, 160, False, stroke(INK, 5 * s))


def maid_rows(c, x0, x1, ground, rows=3, per=17, s=0.36, t=0.0, wave=0.0):
    for r in range(rows):
        g = ground - (rows - 1 - r) * 60
        sc = s * (0.82 + 0.09 * r)
        for k in range(per):
            x = lerp(x0, x1, (k + 0.5 * (r % 2)) / per)
            maid(c, x, g, sc, t, k + r * per, wave)


def dollar_eyes(c, j, s, a=1.0):
    """Green dollar signs over a front-facing character's eyes (the money-hungry cousins)."""
    R = 58 * s
    hx, hy = j['head']
    for sd in (-1, 1):
        ex, ey = hx + sd * 0.33 * R, hy - 0.06 * R
        c.drawCircle(ex, ey, 0.21 * R, fill('#ffffff', a))
        c.drawCircle(ex, ey, 0.21 * R, stroke(INK, 0.05 * R, a))
        S.text(c, '$', ex, ey + 0.17 * R, 0.46 * R, '#2e7d32', outline=0)
