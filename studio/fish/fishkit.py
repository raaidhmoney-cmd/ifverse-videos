"""IF I WERE A FISH - the ocean set, the hero fish, sea creatures, the boat and the fisherman."""
import math
import sys

sys.path.insert(0, '/home/claude/stick')
sys.path.insert(0, '/home/claude/stick/cat')
import numpy as np  # noqa: E402
import skia  # noqa: E402

import stick as S  # noqa: E402
from stick import C, INK, clamp, fill, lerp, seg, stroke  # noqa: E402

SAND = 1640          # sea floor line
SURF = 120           # water surface (above-water shots use their own layout)


def blur_paint(r):
    p = skia.Paint(AntiAlias=True)
    p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, r))
    return p


def grad(c, rect, top, bottom, a=1.0):
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeLinear([skia.Point(rect.left(), rect.top()),
                                                skia.Point(rect.left(), rect.bottom())],
                                               [C(top, a), C(bottom, a)]))
    c.drawRect(rect, p)


# ------------------------------------------------------------------------------------------------ the ocean
def ocean(c, t, x0=-1200, x1=2300, deep=0.0, night=0.0, floor=True, rays=1.0, seed=1):
    """Underwater set. deep 0..1 darkens it (the shark's water), night darkens to blue-black."""
    c1 = _mix('#4fd0f0', '#1c5f9a', deep)
    c2 = _mix('#1677b8', '#062a52', deep)
    c1 = _mix(c1, '#0b2346', night)
    c2 = _mix(c2, '#020a1c', night)
    grad(c, skia.Rect.MakeLTRB(x0, -1500, x1, SAND + 40), c1, c2)
    # far silhouettes for depth
    rng = np.random.default_rng(seed)
    for k in range(7):
        x = x0 + (k + 0.5) * (x1 - x0) / 7 + rng.uniform(-80, 80)
        h = rng.uniform(260, 520)
        w = rng.uniform(220, 380)
        S.shape(c, [(x - w, SAND + 10), (x - w * 0.6, SAND - h * 0.6), (x - w * 0.15, SAND - h),
                    (x + w * 0.35, SAND - h * 0.75), (x + w, SAND + 10)], _mix(c2, '#000000', 0.15), 0,
                smooth_k=0.2, alpha=0.55)
    for k in range(9):
        x = x0 + (k + 0.3) * (x1 - x0) / 9
        kelp(c, x + rng.uniform(-60, 60), SAND - 20, rng.uniform(380, 640), t, _mix(c2, '#1d6b4f', 0.4), 0.0,
             alpha=0.5, seed=k)
    if rays > 0:
        light_rays(c, t, x0, x1, rays * (1 - 0.7 * deep) * (1 - night))
    if floor:
        sand(c, t, x0, x1, deep, night)
    particles(c, t, x0, x1, seed)


def _mix(a, b, u):
    ca, cb = C(a), C(b)
    r = int(lerp(skia.ColorGetR(ca), skia.ColorGetR(cb), u))
    g = int(lerp(skia.ColorGetG(ca), skia.ColorGetG(cb), u))
    bb = int(lerp(skia.ColorGetB(ca), skia.ColorGetB(cb), u))
    return '#%02x%02x%02x' % (r, g, bb)


def light_rays(c, t, x0, x1, a=1.0):
    p = skia.Paint(AntiAlias=True)
    for k in range(6):
        cx = x0 + (k + 0.5) * (x1 - x0) / 6 + 60 * math.sin(t * 0.5 + k)
        w = 90 + 40 * math.sin(t * 0.7 + k * 2)
        p.setShader(skia.GradientShader.MakeLinear([skia.Point(cx, -300), skia.Point(cx - 300, SAND)],
                                                   [C('#ffffff', 0.20 * a), C('#ffffff', 0.0)]))
        pa = S.path_of([(cx - w * 0.5, -300), (cx + w * 0.5, -300), (cx - 260 + w, SAND), (cx - 300 - w, SAND)], True)
        c.drawPath(pa, p)


def sand(c, t, x0, x1, deep=0.0, night=0.0):
    top = _mix(_mix('#f3dba0', '#8a7a5a', deep * 0.6), '#2a2f45', night * 0.8)
    bot = _mix(_mix('#d8b46c', '#5e5038', deep * 0.6), '#151a2c', night * 0.8)
    pa = skia.Path()
    pa.moveTo(x0, SAND + 20)
    for i in range(0, 61):
        x = lerp(x0, x1, i / 60)
        pa.lineTo(x, SAND + 12 * math.sin(x * 0.006) + 8 * math.sin(x * 0.017 + 1))
    pa.lineTo(x1, 3000)
    pa.lineTo(x0, 3000)
    pa.close()
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeLinear([skia.Point(0, SAND - 20), skia.Point(0, SAND + 500)],
                                               [C(top), C(bot)]))
    c.drawPath(pa, p)
    c.drawPath(pa, stroke(INK, 6))
    for k in range(14):
        x = x0 + (k * 263) % (x1 - x0)
        y = SAND + 60 + (k * 97) % 260
        c.drawLine(x, y, x + 70, y - 6, stroke(_mix(bot, '#000000', 0.12), 4))
    # caustic shimmer on the sand
    if night < 0.5:
        q = skia.Paint(AntiAlias=True)
        q.setColor(C('#ffffff', 0.16 * (1 - deep)))
        q.setStyle(skia.Paint.kStroke_Style)
        q.setStrokeWidth(5)
        for k in range(18):
            x = x0 + (k * 191) % (x1 - x0) + 30 * math.sin(t * 1.3 + k)
            y = SAND + 40 + (k * 53) % 200
            c.drawOval(skia.Rect.MakeXYWH(x, y, 90 + 20 * math.sin(t * 2 + k), 26), q)


def particles(c, t, x0, x1, seed=1):
    rng = np.random.default_rng(seed + 50)
    p = fill('#ffffff', 0.35)
    for k in range(70):
        x = rng.uniform(x0, x1) + 20 * math.sin(t * 0.6 + k)
        y = (rng.uniform(-300, SAND) - t * rng.uniform(4, 14)) % (SAND + 300) - 300
        c.drawCircle(x, y, rng.uniform(1.5, 3.5), p)


def bubbles(c, x, y, t, n=6, spread=40, rise=260, size=10, seed=1, a=1.0):
    rng = np.random.default_rng(seed)
    for k in range(n):
        ph = (t * rng.uniform(0.6, 1.1) + rng.uniform(0, 1)) % 1.0
        bx = x + rng.uniform(-spread, spread) + 8 * math.sin(t * 4 + k)
        by = y - ph * rise
        r = size * rng.uniform(0.5, 1.2) * (0.6 + 0.4 * ph)
        al = a * (1 - ph) ** 0.5
        c.drawCircle(bx, by, r, stroke('#e8fbff', 3.5, al))
        c.drawCircle(bx - r * 0.35, by - r * 0.35, r * 0.25, fill('#ffffff', al))


def kelp(c, x, base, h, t, col='#2f9e5f', wave=1.0, alpha=1.0, seed=0, w=26):
    pts_l, pts_r = [], []
    n = 12
    for i in range(n + 1):
        u = i / n
        sway = math.sin(t * 1.4 + u * 3 + seed) * 30 * u * wave + 10 * math.sin(u * 7 + seed)
        y = base - h * u
        ww = w * (1 - 0.6 * u)
        pts_l.append((x + sway - ww / 2, y))
        pts_r.append((x + sway + ww / 2, y))
    pts = pts_l + pts_r[::-1]
    S.shape(c, pts, col, 5 if alpha >= 1 else 0, smooth_k=0.25, alpha=alpha)


def coral(c, x, base, s=1.0, col='#ff7aa8', t=0.0):
    c.save()
    c.translate(x, base)
    c.scale(s, s)
    branches = [((0, 0), (-50, -110)), ((-50, -110), (-90, -170)), ((-50, -110), (-20, -190)), ((0, 0), (40, -140)),
                ((40, -140), (80, -200)), ((40, -140), (20, -230)), ((0, 0), (10, -80))]
    for (ax, ay), (bx, by) in branches:
        c.drawLine(ax, ay, bx, by, stroke(INK, 30))
    for (ax, ay), (bx, by) in branches:
        c.drawLine(ax, ay, bx, by, stroke(col, 18))
    for (ax, ay), (bx, by) in branches:
        c.drawCircle(bx, by, 14, fill(col))
        c.drawCircle(bx, by, 14, stroke(INK, 5))
    c.restore()


def rock(c, x, base, w=220, h=130, col='#7d8a99'):
    S.shape(c, [(x - w / 2, base + 10), (x - w * 0.45, base - h * 0.6), (x - w * 0.1, base - h),
                (x + w * 0.3, base - h * 0.85), (x + w / 2, base - h * 0.3), (x + w / 2, base + 10)], col, 6,
            smooth_k=0.2)
    c.drawLine(x - w * 0.15, base - h * 0.75, x + w * 0.1, base - h * 0.55, stroke(_mix(col, '#000000', 0.25), 5))


def reef(c, t, x0=-200, x1=1300, seed=3):
    """Coral, rocks and kelp along the sea floor."""
    rng = np.random.default_rng(seed)
    cols = ('#ff7aa8', '#ffa94d', '#b48cff', '#ff6f61')
    for k in range(7):
        x = x0 + (k + 0.5) * (x1 - x0) / 7 + rng.uniform(-50, 50)
        r = rng.uniform(0, 1)
        if r < 0.35:
            rock(c, x, SAND + 8, rng.uniform(160, 260), rng.uniform(90, 150))
        elif r < 0.75:
            coral(c, x, SAND + 10, rng.uniform(0.7, 1.1), cols[k % 4], t)
        else:
            kelp(c, x, SAND + 10, rng.uniform(260, 420), t, '#2f9e5f', 1.0, 1.0, k)


# ------------------------------------------------------------------------------------------------ fish
def fish(c, x, y, s=1.0, t=0.0, ang=0.0, dir=1, body='#ff8a3d', belly='#ffc27a', fin='#ff6a2a',
         expr='normal', mouth='smile', mo=0.3, eye_pop=0.0, look=(0.0, 0.0), facing=0.55, tuft=True, swim=1.0,
         bend=0.0, extras=(), alpha=1.0, squash=1.0, eyes=None, brows=None, tears=0.0, sweat=0.0):
    """A cartoon fish (x, y = body centre; dir 1 faces right). The hero has the boy's black tuft."""
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    c.scale(dir * s, s * squash)
    if alpha < 1:
        c.saveLayerAlpha(None, int(255 * alpha))
    lw = 7.0
    sw = math.sin(t * 13 * swim) * swim
    tb = bend * 26 + sw * 9
    fl = sw * 16
    S.shape(c, [(-84, 0 + tb * 0.3), (-162, -62 + fl + tb), (-138, fl * 0.3 + tb), (-162, 62 + fl + tb)], fin, lw)
    for k in (-1, 1):
        c.drawLine(-100, k * 6 + tb * 0.4, -148, k * 40 + fl * 0.8 + tb, stroke(_mix(fin, '#000000', 0.15), 4))
    S.shape(c, [(-46, -52), (-12, -100 - fl * 0.3), (36, -58)], fin, lw)
    c.drawOval(skia.Rect.MakeLTRB(-104, -66, 104, 66), fill(body))
    c.save()
    pa = skia.Path()
    pa.addOval(skia.Rect.MakeLTRB(-104, -66, 104, 66))
    c.clipPath(pa, skia.ClipOp.kIntersect, True)
    c.drawOval(skia.Rect.MakeLTRB(-92, 6, 98, 98), fill(belly))
    for i in range(3):
        for j in range(2):
            cx, cy = -62 + i * 30, -24 + j * 30 + (i % 2) * 12
            pa2 = skia.Path()
            pa2.addArc(skia.Rect.MakeXYWH(cx - 13, cy - 13, 26, 26), 300, 120)
            c.drawPath(pa2, stroke(_mix(body, '#000000', 0.18), 4))
    c.drawOval(skia.Rect.MakeLTRB(-40, -54, 40, -36), fill('#ffffff', 0.4))
    if 'ink' in extras:
        c.drawOval(skia.Rect.MakeLTRB(-10, -70, 120, 70), fill('#1d1d24', 0.92))
    if 'soot' in extras:
        c.drawRect(skia.Rect.MakeLTRB(-110, -70, 110, 70), fill('#3a3a46', 0.55))
    c.restore()
    c.drawOval(skia.Rect.MakeLTRB(-104, -66, 104, 66), stroke(INK, lw))
    pa3 = skia.Path()
    pa3.addArc(skia.Rect.MakeXYWH(-6, -44, 50, 88), 100, 160)
    c.drawPath(pa3, stroke(INK, 5))
    pf = math.sin(t * 20 * swim + 1) * 14 * swim
    S.shape(c, [(-6, 20), (-46, 44 + pf), (-30, 58 + pf), (8, 34)], fin, 5)
    if tuft:
        for i, a in enumerate((-30, -8, 14)):
            r = math.radians(a - 90)
            bx, by = 46 + math.cos(r) * 58, -4 + math.sin(r) * 58
            perp = (-math.sin(r), math.cos(r))
            tx, ty = bx + math.cos(r + 0.25) * 34, by + math.sin(r + 0.25) * 34
            S.shape(c, [(bx + perp[0] * 10, by + perp[1] * 10), (tx, ty), (bx - perp[0] * 10, by - perp[1] * 10)],
                    '#1d1d24', 0)
    if 'bandage' in extras:
        c.save()
        c.translate(-128, 6 + tb * 0.6)
        c.rotate(-70)
        S.rrect(c, -34, -13, 68, 26, 8, '#ffd9b3', 4)
        for k in (-12, 0, 12):
            c.drawCircle(k, 0, 2.5, fill('#c99a6b'))
        c.restore()
    fq = dict(expr=expr, eye_pop=eye_pop, look=look, facing=facing, mouth='none', hair=None, tears=tears,
              sweat=sweat)
    if eyes:
        fq['eyes'] = eyes
    if brows is not None:
        fq['brows'] = brows
    c.save()
    c.translate(50, -10)
    S.face(c, fq, 50, t)
    c.restore()
    _mouth(c, mouth, mo, t)
    if 'zap' in extras:
        for k in range(5):
            a = k * 1.25 + t * 30
            c.drawLine(math.cos(a) * 90, math.sin(a) * 60, math.cos(a) * 150, math.sin(a) * 100,
                       stroke('#fff36b', 6))
    if alpha < 1:
        c.restore()
    c.restore()


def _mouth(c, mode, mo, t):
    mo = clamp(mo)
    if mode == 'o':
        c.drawOval(skia.Rect.MakeLTRB(86, 8 - 5 - 12 * mo, 108, 8 + 5 + 12 * mo), fill('#c23a2a'))
        c.drawOval(skia.Rect.MakeLTRB(86, 8 - 5 - 12 * mo, 108, 8 + 5 + 12 * mo), stroke(INK, 5))
    elif mode == 'open':
        S.shape(c, [(70, 0), (106, -10 - 16 * mo), (110, 22 + 14 * mo), (70, 14)], '#c23a2a', 5)
        S.shape(c, [(86, -6 - 10 * mo), (92, 4 - 10 * mo), (98, -8 - 12 * mo)], '#ffffff', 0)
    elif mode == 'scream':
        S.shape(c, [(64, -4), (110, -22 - 14 * mo), (112, 34 + 14 * mo), (64, 20)], '#c23a2a', 5)
        S.oval(c, 96, 22, 9, 6, '#ff8aa6', 0)
    elif mode == 'chew':
        k = abs(math.sin(t * 16))
        S.oval(c, 96, 10, 10, 4 + 8 * k, '#c23a2a', 5)
    elif mode == 'flat':
        c.drawLine(80, 12, 104, 10, stroke(INK, 5))
    elif mode == 'frown':
        pa = skia.Path()
        pa.addArc(skia.Rect.MakeXYWH(76, 10, 30, 22), 200, 140)
        c.drawPath(pa, stroke(INK, 5))
    elif mode == 'grin':
        S.shape(c, [(70, 4), (108, 0), (102, 22), (78, 22)], '#ffffff', 5)
        c.drawLine(74, 13, 105, 11, stroke(INK, 3))
    else:
        pa = skia.Path()
        pa.addArc(skia.Rect.MakeXYWH(74, -6, 32, 26), 20, 130)
        c.drawPath(pa, stroke(INK, 5))


def hero(c, x, y, t, s=0.72, **kw):
    fish(c, x, y, s, t, **kw)


FRIENDS = [dict(body='#5ad17a', belly='#c9f5b8', fin='#38a85a'), dict(body='#b07bff', belly='#e2cfff', fin='#8a55e0'),
           dict(body='#ff6f8a', belly='#ffd0da', fin='#e2476a')]


def friend(c, k, x, y, t, s=0.55, **kw):
    d = dict(FRIENDS[k % len(FRIENDS)])
    d.update(kw)
    d.setdefault('tuft', False)
    fish(c, x, y, s, t, **d)


def bigfish(c, x, y, t, s=1.5, **kw):
    d = dict(body='#7d6aa8', belly='#bfb0de', fin='#5d4a88', tuft=False, expr='smug')
    d.update(kw)
    fish(c, x, y, s, t, **d)


def puffer(c, x, y, t, s=0.7, puff=0.0, dir=1, expr='normal', look=(0, 0), eye_pop=0.0, ang=0.0):
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    c.scale(dir * s, s)
    r = lerp(60, 110, puff)
    if puff > 0.05:
        for k in range(20):
            a = k * math.pi / 10
            bx, by = math.cos(a) * r, math.sin(a) * r
            S.shape(c, [(math.cos(a - 0.12) * r * 0.95, math.sin(a - 0.12) * r * 0.95),
                        (math.cos(a) * (r + 30 * puff), math.sin(a) * (r + 30 * puff)),
                        (math.cos(a + 0.12) * r * 0.95, math.sin(a + 0.12) * r * 0.95)], '#f2c230', 4)
    sw = math.sin(t * 14) * 10
    S.shape(c, [(-r + 6, 0), (-r - 46, -32 + sw), (-r - 46, 32 + sw)], '#e0a817', 6)
    S.oval(c, 0, 0, r * 1.08, r, '#ffd84a', 7)
    c.drawOval(skia.Rect.MakeLTRB(-r * 0.8, r * 0.1, r * 0.9, r * 0.9), fill('#fff3b8'))
    for k in range(5):
        c.drawCircle(-r * 0.5 + k * r * 0.22, -r * 0.45 + (k % 2) * 14, 6, fill('#c99a1a'))
    c.save()
    c.translate(r * 0.42, -r * 0.18)
    S.face(c, dict(expr=expr, eye_pop=eye_pop, look=look, facing=0.4, mouth='none', hair=None), r * 0.62, t)
    c.restore()
    S.oval(c, r * 0.92, r * 0.2, 9, 6 + 4 * puff, '#c23a2a', 4)
    c.restore()


def shark(c, x, y, t, s=1.0, dir=1, jaw=0.0, expr='angry', ang=0.0, swim=1.0, hooked=False, look=(0.3, 0.0)):
    """Big grey cartoon shark, x, y = body centre, dir 1 faces right. jaw 0..1 opens the mouth."""
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    c.scale(dir * s, s)
    sw = math.sin(t * 6 * swim) * swim
    tail = sw * 30
    body, belly = '#7f95a8', '#eef3f6'
    S.shape(c, [(-300, -10), (-430, -150 + tail), (-390, -10 + tail * 0.4), (-440, 110 + tail)], '#6f8597', 8)
    S.shape(c, [(-60, -110), (10, -270), (90, -100)], '#6f8597', 8)
    S.shape(c, [(-40, 60), (-120, 170 + tail * 0.4), (40, 90)], '#6f8597', 7)
    pts = [(-330, -6), (-200, -112), (0, -130), (200, -100), (330, -40), (360, 10), (330, 50), (200, 110),
           (0, 130), (-200, 96)]
    S.shape(c, pts, body, 0, smooth_k=0.22)
    c.save()
    c.clipPath(S.path_of(pts, True, 0.22), skia.ClipOp.kIntersect, True)
    c.drawRect(skia.Rect.MakeLTRB(-400, 30, 420, 200), fill(belly))
    c.restore()
    c.drawPath(S.path_of(pts, True, 0.22), stroke(INK, 8))
    for k in range(3):
        c.drawLine(110 + k * 26, -30, 100 + k * 26, 40, stroke(INK, 5))
    # mouth
    jo = clamp(jaw)
    if jo > 0.02:
        mp = [(150, 40), (350, -10 - 60 * jo), (370, 30), (350, 80 + 70 * jo), (160, 70)]
        S.shape(c, mp, '#5b1f2a', 6)
        for k in range(6):
            tx = 190 + k * 28
            ty_top = lerp(40, -6 - 50 * jo, (tx - 150) / 200)
            ty_bot = lerp(70, 70 + 60 * jo, (tx - 160) / 190)
            S.shape(c, [(tx - 10, ty_top), (tx + 10, ty_top), (tx, ty_top + 22)], '#ffffff', 3)
            S.shape(c, [(tx - 10, ty_bot), (tx + 10, ty_bot), (tx, ty_bot - 22)], '#ffffff', 3)
    else:
        pa = skia.Path()
        pa.moveTo(170, 56)
        pa.quadTo(260, 76, 340, 40)
        c.drawPath(pa, stroke(INK, 6))
        for k in range(5):
            tx = 200 + k * 28
            S.shape(c, [(tx - 9, 60 + k), (tx + 9, 62 + k), (tx, 78 + k)], '#ffffff', 3)
    # eye
    ex, ey = 250, -38
    S.oval(c, ex, ey, 22, 20, '#ffffff', 5)
    c.drawCircle(ex + 8 * look[0], ey + 6 * look[1], 9, fill(INK))
    if expr == 'angry':
        c.drawLine(ex - 30, ey - 38, ex + 26, ey - 18, stroke(INK, 9))
    elif expr == 'scared':
        S.oval(c, ex, ey, 30, 28, '#ffffff', 5)
        c.drawCircle(ex, ey, 6, fill(INK))
        c.drawLine(ex - 26, ey - 30, ex + 24, ey - 46, stroke(INK, 7))
    elif expr == 'happy':
        pa = skia.Path()
        pa.addArc(skia.Rect.MakeXYWH(ex - 22, ey - 18, 44, 36), 200, 140)
        c.drawPath(pa, stroke(INK, 7))
    if hooked:
        c.drawLine(340, 0, 345, -900, stroke('#e8eef5', 4))
        pa = skia.Path()
        pa.moveTo(345, -6)
        pa.quadTo(380, 30, 350, 46)
        c.drawPath(pa, stroke('#c0c8d2', 7))
    c.restore()


def jelly(c, x, y, t, s=1.0, col='#ff8fd6', glow=1.0, zap=0.0, alpha=1.0):
    c.save()
    c.translate(x, y + 10 * math.sin(t * 2))
    c.scale(s, s * (1 + 0.06 * math.sin(t * 4)))
    if glow > 0:
        c.drawCircle(0, -10, 90, _glow(col, 0.5 * glow))
    for k in range(6):
        pts = []
        for i in range(10):
            u = i / 9
            pts.append((-50 + k * 20 + 14 * math.sin(t * 3 + u * 5 + k), u * 170))
        c.drawPath(S.path_of(pts, False, 0.3), stroke(col, 6, 0.85 * alpha))
    pa = skia.Path()
    pa.moveTo(-70, 0)
    pa.cubicTo(-70, -95, 70, -95, 70, 0)
    pa.quadTo(35, 14, 0, 2)
    pa.quadTo(-35, 14, -70, 0)
    c.drawPath(pa, fill(col, 0.75 * alpha))
    c.drawPath(pa, stroke(INK, 6, alpha))
    c.drawOval(skia.Rect.MakeLTRB(-40, -60, -10, -40), fill('#ffffff', 0.6))
    for sx in (-1, 1):
        c.drawCircle(sx * 20, -30, 6, fill(INK))
    if zap > 0:
        for k in range(8):
            a = k * 0.8 + t * 20
            c.drawLine(math.cos(a) * 80, -30 + math.sin(a) * 70, math.cos(a) * 140, -30 + math.sin(a) * 120,
                       stroke('#fff36b', 7, zap))
    c.restore()


def _glow(col, a):
    p = skia.Paint(AntiAlias=True)
    p.setColor(C(col, a))
    p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 40))
    return p


def shrimp(c, x, y, t, s=1.0, dir=1, alpha=1.0):
    c.save()
    c.translate(x, y)
    c.scale(dir * s, s)
    if alpha < 1:
        c.saveLayerAlpha(None, int(255 * alpha))
    for k in range(5):
        a = math.radians(200 - k * 32)
        cx, cy = math.cos(a) * 36, math.sin(a) * 30
        S.oval(c, cx, cy, 18 - k * 1.5, 14 - k, '#ff9aa2', 4)
    S.shape(c, [(30, 18), (58, 8 + 6 * math.sin(t * 9)), (54, 30)], '#ff7a86', 4)
    for k in range(4):
        c.drawLine(-20 + k * 12, 22, -26 + k * 12, 44 + 4 * math.sin(t * 12 + k), stroke('#ff7a86', 3))
    c.drawLine(-36, -6, -96, -40 + 6 * math.sin(t * 5), stroke(INK, 3))
    c.drawLine(-36, -2, -92, -10 + 6 * math.sin(t * 5 + 1), stroke(INK, 3))
    c.drawCircle(-30, -8, 5, fill(INK))
    if alpha < 1:
        c.restore()
    c.restore()


def crab(c, x, base, t, s=1.0, dir=1, awake=0.0, pinch=0.0, expr='sleep', reach_k=1.0):
    c.save()
    c.translate(x, base)
    c.scale(dir * s, s)
    for sx in (-1, 1):
        for k in range(3):
            lx = sx * (40 + k * 18)
            S.shape(c, [(lx, -30), (lx + sx * 36, -48), (lx + sx * 52, 0)], None, 6, close=False)
    S.oval(c, 0, -52, 78, 46, '#e8483d', 7)
    for k in range(3):
        c.drawCircle(-30 + k * 30, -70, 5, fill('#b8302a'))
    # eye stalks
    up = awake
    for sx in (-1, 1):
        ex, ey = sx * 22, -92 - 30 * up
        c.drawLine(sx * 18, -88, ex, ey, stroke(INK, 6))
        S.oval(c, ex, ey, 13, 13, '#ffffff', 5)
        if up > 0.5:
            c.drawCircle(ex + 3, ey, 5, fill(INK))
            c.drawLine(ex - 14, ey - 16 + (6 if sx > 0 else 0), ex + 12, ey - 16 + (0 if sx > 0 else 6),
                       stroke(INK, 5))
        else:
            c.drawLine(ex - 9, ey, ex + 9, ey, stroke(INK, 4))
    # claws
    for sx in (-1, 1):
        reach = (70 if sx > 0 else 0) * pinch * reach_k
        cx, cy = sx * 90 + reach, -70 - 20 * up - 30 * pinch * (sx > 0) * reach_k
        c.drawLine(sx * 60, -60, cx, cy, stroke(INK, 14))
        c.drawLine(sx * 60, -60, cx, cy, stroke('#e8483d', 8))
        op = 0.35 * (1 - pinch) + 0.05
        S.shape(c, [(cx, cy), (cx + sx * 40, cy - 30), (cx + sx * 46, cy - 6)], '#e8483d', 5)
        S.shape(c, [(cx, cy), (cx + sx * 44, cy + 6 + 30 * op), (cx + sx * 30, cy + 20)], '#e8483d', 5)
    if awake < 0.5:
        pa = skia.Path()
        pa.addArc(skia.Rect.MakeXYWH(-12, -48, 24, 16), 20, 140)
        c.drawPath(pa, stroke(INK, 4))
    else:
        c.drawLine(-14, -38, 14, -40, stroke(INK, 5))
    c.restore()


def octopus(c, x, y, t, s=1.0, scared=0.0, look=(0, 0)):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    for k in range(8):
        pts = []
        for i in range(9):
            u = i / 8
            a = math.radians(-160 + k * 20)
            pts.append((math.cos(a) * 40 + (k - 3.5) * 22 * u + 18 * math.sin(t * 3 + u * 4 + k),
                        40 + u * 150 - 20 * scared * u))
        c.drawPath(S.path_of(pts, False, 0.3), stroke(INK, 22))
        c.drawPath(S.path_of(pts, False, 0.3), stroke('#a46be0', 14))
    S.oval(c, 0, -20, 86, 90, '#a46be0', 7)
    for k in range(4):
        c.drawCircle(-40 + k * 26, -60 + (k % 2) * 16, 7, fill('#7e45bd'))
    S.face(c, dict(expr='shock' if scared > 0.5 else 'normal', eye_pop=scared * 0.6, look=look, facing=0.0,
                   mouth='none', hair=None), 60, t)
    S.oval(c, 0, 30, 12, 8 + 10 * scared, '#5a2a8a', 4)
    c.restore()


def ink_cloud(c, x, y, u, r=170):
    if u <= 0 or u >= 1:
        return
    a = 1 - seg(u, 0.6, 1.0)
    for k in range(9):
        ang = k * 0.7
        rr = r * (0.4 + 0.6 * u) * (0.6 + 0.4 * math.sin(k * 1.7))
        c.drawCircle(x + math.cos(ang) * r * 0.6 * u, y + math.sin(ang) * r * 0.5 * u, rr, fill('#141418', 0.85 * a))


def starfish(c, x, y, t, s=1.0, ang=0.0, face=True):
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    c.scale(s, s)
    pts = []
    for k in range(10):
        a = math.radians(-90 + k * 36)
        r = 70 if k % 2 == 0 else 30
        pts.append((math.cos(a) * r, math.sin(a) * r))
    S.shape(c, pts, '#ff9a3d', 6, smooth_k=0.12)
    for k in range(5):
        a = math.radians(-90 + k * 72)
        for d in (22, 40):
            c.drawCircle(math.cos(a) * d, math.sin(a) * d, 4, fill('#d96f1a'))
    if face:
        for sx in (-1, 1):
            c.drawCircle(sx * 10, -6, 5, fill(INK))
        pa = skia.Path()
        pa.addArc(skia.Rect.MakeXYWH(-10, -2, 20, 14), 20, 140)
        c.drawPath(pa, stroke(INK, 4))
    c.restore()


def seaweed_patch(c, x, base, t, n=5, h=300, spread=120, col='#2f9e5f', seed=2):
    for k in range(n):
        kelp(c, x - spread / 2 + k * spread / max(1, n - 1), base, h * (0.8 + 0.3 * ((k * 37) % 10) / 10), t, col,
             1.0, 1.0, seed + k, 30)


def chest(c, x, base, t, s=1.0, lid=0.0):
    c.save()
    c.translate(x, base)
    c.scale(s, s)
    S.rrect(c, -110, -110, 220, 110, 14, '#9c6535', 7)
    for k in (-60, 60):
        c.drawLine(k, -110, k, 0, stroke('#ffcf3d', 12))
    c.save()
    c.translate(-110, -110)
    c.rotate(-80 * lid)
    S.shape(c, [(0, 0), (0, -30), (40, -62), (180, -62), (220, -30), (220, 0)], '#a8743f', 7)
    c.drawLine(50, -60, 50, 0, stroke('#ffcf3d', 10))
    c.drawLine(170, -60, 170, 0, stroke('#ffcf3d', 10))
    c.restore()
    S.rrect(c, -16, -96, 32, 36, 8, '#ffcf3d', 5)
    c.restore()


def plastic_bag(c, x, y, t, s=1.0):
    c.save()
    c.translate(x, y + 14 * math.sin(t * 1.5))
    c.scale(s, s)
    w = 8 * math.sin(t * 2)
    pts = [(-70, -60), (-40, -120 + w), (-20, -70), (20, -70), (40, -120 - w), (70, -60), (80, 80 + w), (30, 110),
           (-10, 90), (-50, 115 - w), (-80, 70)]
    S.shape(c, pts, '#ffffff', 5, smooth_k=0.2, alpha=0.6)
    c.drawLine(-30, -10, -20, 60, stroke('#d9e6ee', 4))
    S.text(c, 'THANK YOU', 0, 30, 22, '#e5243b', outline=0, alpha=0.8)
    c.restore()


def hook(c, x, y, t, worm=True, line_top=-400, s=1.0):
    c.drawLine(x, line_top, x, y - 40 * s, stroke('#e8eef5', 3.5))
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    pa = skia.Path()
    pa.moveTo(0, -46)
    pa.lineTo(0, 10)
    pa.quadTo(0, 34, -22, 34)
    pa.quadTo(-40, 34, -40, 14)
    c.drawPath(pa, stroke(INK, 11))
    c.drawPath(pa, stroke('#c8d0da', 6))
    S.shape(c, [(-40, 14), (-48, 0), (-34, 6)], '#c8d0da', 3)
    c.drawCircle(0, -46, 6, stroke('#c8d0da', 4))
    if worm:
        frac = 1.0 if worm is True else float(worm)
        pts = []
        for i in range(9):
            u = i / 8 * frac
            pts.append((-20 + 26 * math.sin(u * 6 + t * 5), -30 + 70 * (1 - frac) + u * 70))
        c.drawPath(S.path_of(pts, False, 0.3), stroke(INK, 20))
        c.drawPath(S.path_of(pts, False, 0.3), stroke('#ff8fa0', 13))
    c.restore()


def net(c, x0, y0, x1, y1, t, sag=40.0):
    """A fishing net rectangle with a float line on top."""
    nx, ny = 10, 8
    p = stroke('#e9e2cf', 4)
    for i in range(nx + 1):
        u = i / nx
        pts = []
        for j in range(ny + 1):
            v = j / ny
            pts.append((lerp(x0, x1, u) + 10 * math.sin(t * 2 + v * 3), lerp(y0, y1, v) + sag * math.sin(u * math.pi) * v))
        c.drawPath(S.path_of(pts, False), p)
    for j in range(ny + 1):
        v = j / ny
        pts = []
        for i in range(nx + 1):
            u = i / nx
            pts.append((lerp(x0, x1, u) + 10 * math.sin(t * 2 + v * 3), lerp(y0, y1, v) + sag * math.sin(u * math.pi) * v))
        c.drawPath(S.path_of(pts, False), p)
    for i in range(0, nx + 1, 2):
        S.oval(c, lerp(x0, x1, i / nx), y0 - 8, 16, 12, '#ff8a3d', 4)


def current_lines(c, t, x0, x1, y0, y1, speed=1.0, a=0.6, n=24, dir=-1):
    rng = np.random.default_rng(9)
    for k in range(n):
        y = rng.uniform(y0, y1)
        L = rng.uniform(120, 300)
        ph = (t * speed * rng.uniform(1.2, 2.0) + rng.uniform(0, 1)) % 1.0
        x = (x0 + (x1 - x0) * ph) if dir > 0 else (x1 - (x1 - x0) * ph)
        c.drawLine(x, y, x - dir * L, y + 6 * math.sin(k), stroke('#e8fbff', 5, a * math.sin(ph * math.pi)))


def bread(c, x, y, s=1.0, ang=0.0):
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    c.scale(s, s)
    S.rrect(c, -18, -12, 36, 24, 8, '#e8c07a', 4)
    c.restore()


def seagull(c, x, y, t, s=1.0, dir=1, flap=1.0, dive=0.0):
    c.save()
    c.translate(x, y)
    c.rotate(dir * 35 * dive)
    c.scale(dir * s, s)
    w = math.sin(t * 14) * 40 * flap
    S.shape(c, [(-10, -6), (-90, -40 - w), (-40, 0)], '#e6e9ee', 5)
    S.oval(c, 0, 0, 56, 26, '#ffffff', 6)
    S.oval(c, 46, -18, 22, 20, '#ffffff', 6)
    S.shape(c, [(64, -18), (96, -10), (64, -6)], '#ffb020', 4)
    c.drawCircle(52, -24, 4, fill(INK))
    S.shape(c, [(10, -6), (60, -50 - w), (30, 4)], '#cfd5dd', 5)
    c.restore()


# ------------------------------------------------------------------------------------------------ above water
WATER_Y = 1160      # sea surface in the above-water shots


def above(c, t, x0=-900, x1=2000, sun=True):
    grad(c, skia.Rect.MakeLTRB(x0, -1200, x1, WATER_Y), '#7fd3ff', '#d9f3ff')
    if sun:
        c.drawCircle(820, 360, 90, fill('#ffe36b'))
        c.drawCircle(820, 360, 90, stroke(INK, 6))
    for k, (cx, cy) in enumerate(((180, 300), (560, 200), (1000, 520))):
        for j in range(3):
            c.drawCircle(cx + j * 55 - 55, cy + (10 if j == 1 else 0) - (20 if j == 1 else 0), 50, fill('#ffffff'))
    waves(c, t, x0, x1, WATER_Y)


def waves(c, t, x0, x1, y, col='#2a8fd1'):
    pa = skia.Path()
    pa.moveTo(x0, 3000)
    for i in range(0, 121):
        x = lerp(x0, x1, i / 120)
        pa.lineTo(x, y + 14 * math.sin(x * 0.02 + t * 3) + 8 * math.sin(x * 0.05 - t * 2))
    pa.lineTo(x1, 3000)
    pa.close()
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeLinear([skia.Point(0, y), skia.Point(0, y + 800)],
                                               [C('#3fb4ea'), C('#11568f')]))
    c.drawPath(pa, p)
    c.drawPath(pa, stroke(INK, 6))
    for k in range(10):
        x = x0 + (k * 233) % (x1 - x0)
        yy = y + 70 + (k * 71) % 300
        c.drawLine(x, yy, x + 60, yy, stroke('#ffffff', 4, 0.5))


def boat(c, x, y, t, s=1.0, rock=0.0):
    c.save()
    c.translate(x, y + 8 * math.sin(t * 2))
    c.rotate(3 * math.sin(t * 1.6) + rock)
    c.scale(s, s)
    S.shape(c, [(-230, -60), (230, -60), (180, 40), (-170, 40)], '#a8743f', 8)
    c.drawLine(-210, -30, 205, -30, stroke('#ffffff', 10))
    for k in range(4):
        c.drawLine(-150 + k * 100, -56, -140 + k * 100, 36, stroke('#8d5e3b', 5))
    c.restore()


def rod_line(c, hand, tip, line_end, taut=0.0):
    c.drawLine(hand[0], hand[1], tip[0], tip[1], stroke(INK, 12))
    c.drawLine(hand[0], hand[1], tip[0], tip[1], stroke('#6b4a2b', 7))
    if taut > 0.5:
        c.drawLine(tip[0], tip[1], line_end[0], line_end[1], stroke('#e8eef5', 3))
    else:
        pa = skia.Path()
        pa.moveTo(*tip)
        pa.quadTo((tip[0] + line_end[0]) / 2 + 30, (tip[1] + line_end[1]) / 2 + 60, *line_end)
        c.drawPath(pa, stroke('#e8eef5', 3))


def scoreboard(c, x, y, left, right, u=1.0, a=1.0):
    if u <= 0:
        return
    c.save()
    c.translate(x, y)
    sc = S.back(clamp(u))
    c.scale(sc, sc)
    S.rrect(c, -330, -70, 660, 140, 30, '#141418', 0)
    S.text(c, 'FISHERMAN', -170, -12, 40, '#ffffff', outline=0)
    S.text(c, 'ME', 170, -12, 40, '#ffd23f', outline=0)
    S.text(c, str(left), -170, 52, 64, '#ff5d5d', outline=0)
    S.text(c, ':', 0, 40, 64, '#ffffff', outline=0)
    S.text(c, str(right), 170, 52, 64, '#5bd17a', outline=0)
    c.restore()
