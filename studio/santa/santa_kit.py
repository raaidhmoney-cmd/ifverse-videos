"""I WOKE UP AS SANTA - the cast and the props. The hero (same face as every episode) in Santa's body: white beard,
red hat, red coat with a belly that grows with every cookie. Original elves, upright reindeer on strike (plain black
noses), the family dog, the sleigh, gifts, cookies, coal, the naughty/nice list, the globe and the clock."""
import math
import sys

for _p in ('/home/claude/stick', '/home/claude/stick/hero', '/home/claude/stick/ghost', '/home/claude/stick/phone',
           '/home/claude/stick/billionaire'):
    sys.path.insert(0, _p)
import numpy as np  # noqa: E402
import skia  # noqa: E402

import ep as E1  # noqa: E402
import phone_kit as PK  # noqa: E402
import quad as Q  # noqa: E402
import stick as S  # noqa: E402
from stick import C, INK, back, clamp, eout, fill, figure, io, lerp, seg, stroke  # noqa: E402

P = E1.P
J = E1.joints_of
G = 1600
RED, RED_D = '#e3262f', '#b51d25'
FUR, FUR_S = '#ffffff', '#dbe6f4'
BELT, GOLD = '#25252e', '#ffc933'
GREEN, GREEN_D = '#22b35e', '#178a47'
SANTA = dict(hair='boy', hair_col='#ffffff', top=RED, pants=RED, shoes='boots', shoe_col='#25252e')
KID = dict(E1.BOY_PJ)
DEER = dict(hair='none', top='#a8672e', pants='#8d5525', shoes='boots', shoe_col='#3b2a1f')
DEER_FUR, DEER_D, MUZZLE = '#a8672e', '#7e4a1f', '#efcf9f'
glow, grad, tears = PK.glow, PK.grad, PK.tears


def _rot(p):
    return p.get('rot', 0.0) + p.get('torso', 0.0) + p.get('head', 0.0)


def outline_fill(c, path, col, lw):
    """Union look for a path made of overlapping parts: wide ink stroke first, then the fill on top."""
    c.drawPath(path, stroke(INK, lw * 2))
    c.drawPath(path, fill(col))


# ------------------------------------------------------------------------------------------------- the hero as Santa
def coat(c, p, j, belly=1.0):
    s = p['s']
    hx, hy = j['hip']
    nx, ny = j['neck']
    ang = math.degrees(math.atan2(nx - hx, -(ny - hy)))
    L = math.hypot(nx - hx, ny - hy)
    cx, cy = lerp(hx, nx, 0.40), lerp(hy, ny, 0.40)
    rx = max(46 * s, (72 + 50 * (belly - 1.0)) * s)
    ry = L * 0.60 * (0.9 + 0.12 * belly)
    fx = p.get('facing', 0.0) * rx * 0.35
    c.save()
    c.translate(cx, cy)
    c.rotate(ang)
    pa = skia.Path()
    pa.addOval(skia.Rect.MakeLTRB(-rx, -ry, rx, ry))
    shw = max(rx * 0.74, 46 * s)
    pa.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-shw, -L * 0.66, shw, 0), 32 * s, 32 * s))
    outline_fill(c, pa, RED, 6 * s)
    c.save()
    c.clipPath(pa, skia.ClipOp.kIntersect, True)
    c.drawOval(skia.Rect.MakeLTRB(rx * 0.25, -ry * 1.1, rx * 1.5, ry * 1.2), fill(RED_D, 0.32))
    c.drawOval(skia.Rect.MakeLTRB(-rx * 0.75, -ry * 0.75, -rx * 0.15, -ry * 0.05), fill('#ffffff', 0.16))
    c.drawRect(skia.Rect.MakeLTRB(fx - 14 * s, -L, fx + 14 * s, ry * 2), fill(FUR))
    c.drawRect(skia.Rect.MakeLTRB(-rx * 1.3, ry * 0.76, rx * 1.3, ry * 1.4), fill(FUR))
    by = ry * 0.28
    c.drawRect(skia.Rect.MakeLTRB(-rx * 1.3, by - 18 * s, rx * 1.3, by + 18 * s), fill(BELT))
    c.restore()
    c.drawPath(pa, stroke(INK, 3 * s, 0.25))
    S.rrect(c, fx - 25 * s, by - 22 * s, 50 * s, 44 * s, 7 * s, GOLD, 6 * s)
    S.rrect(c, fx - 11 * s, by - 9 * s, 22 * s, 18 * s, 3 * s, BELT, 0)
    c.restore()


def beard(c, p, j, t, col=FUR):
    s = p['s']
    R = 58 * s
    hx, hy = j['head']
    fx = p.get('facing', 0.0) * R * 0.2
    c.save()
    c.translate(hx, hy)
    c.rotate(_rot(p))
    out = [(-R * 1.02, -R * 0.36)]
    n = 16
    for i in range(n + 1):
        th = math.radians(172 - 164 * i / n)
        bump = 1.0 + 0.06 * math.sin(i * 2.2 + t * 2.0)
        out.append((fx * 0.5 + math.cos(th) * R * 1.04 * bump, R * 0.36 + math.sin(th) * R * 1.3 * bump))
    out.append((R * 1.02, -R * 0.36))
    inner = [(R * 0.8, -R * 0.3), (R * 0.84, R * 0.25), (R * 0.58, R * 0.68), (fx, R * 0.86), (-R * 0.58 + fx * 0.5,
                                                                                               R * 0.68),
             (-R * 0.84, R * 0.25), (-R * 0.8, -R * 0.3)]
    S.shape(c, out + inner, col, 9 * s, smooth_k=0.18)
    for k in range(5):
        a = -0.6 + k * 0.3
        c.drawArc(skia.Rect.MakeXYWH(fx + a * R * 1.2 - R * 0.2, R * (1.05 + 0.18 * (k % 2)), R * 0.4, R * 0.3), 20,
                  140, False, stroke(FUR_S, 5 * s))
    c.restore()


def hat(c, p, j, t, col=RED, d=None):
    s = p['s']
    R = 58 * s
    hx, hy = j['head']
    if d is None:
        d = -1 if p.get('facing', 0.0) > 0.05 else 1
    c.save()
    c.translate(hx, hy)
    c.rotate(_rot(p))
    c.scale(d, 1)
    wag = 0.08 * math.sin(t * 2.6)
    tip = (R * (1.12 + wag), -R * (1.5 - wag))
    pa = skia.Path()
    pa.moveTo(-R * 0.98, -R * 0.45)
    pa.quadTo(-R * 0.6, -R * 1.85, *tip)
    pa.quadTo(R * 0.42, -R * 1.2, R * 0.98, -R * 0.45)
    pa.close()
    c.drawPath(pa, fill(col))
    c.save()
    c.clipPath(pa, skia.ClipOp.kIntersect, True)
    c.drawOval(skia.Rect.MakeLTRB(R * 0.1, -R * 1.9, R * 1.6, -R * 0.2), fill(RED_D, 0.35))
    c.restore()
    c.drawPath(pa, stroke(INK, 9 * s))
    S.rrect(c, -R * 1.1, -R * 0.66, R * 2.2, R * 0.4, R * 0.2, FUR, 8 * s)
    c.drawCircle(*tip, R * 0.27, fill(FUR))
    c.drawCircle(*tip, R * 0.27, stroke(INK, 8 * s))
    c.restore()


def santa(c, t, x, ground=G, s=1.0, belly=1.0, expr='happy', facing=0.0, shadow=True, hat_on=True, **kw):
    """The hero as Santa. Returns (p, j)."""
    p = P(x=x, y=kw.pop('y', 0.0), s=s, ground=ground, expr=expr, facing=facing, al1=-34, al2=-16, ar1=34, ar2=16,
          **SANTA)
    p.update(kw)
    j = J(p)
    if shadow and ground is not None:
        E1.shadow(c, j['hip'][0], ground, 120 * s * (0.8 + 0.3 * belly))
    figure(c, p, t, j)
    coat(c, p, j, belly)
    figure(c, dict(p, only_arms=True), t, j)
    for sd in 'lr':
        hx, hy = j['hand' + sd]
        c.drawCircle(hx, hy, 18 * s, fill(FUR))
        c.drawCircle(hx, hy, 18 * s, stroke(INK, 5 * s))
    beard(c, p, j, t)
    if hat_on:
        hat(c, p, j, t)
    return p, j


def santa_head(c, t, x, y, s, expr='happy', tilt=0.0, facing=0.0, look=(0.0, 0.0), **kw):
    """Only the head (close-ups): face, beard, hat."""
    p = P(s=s, expr=expr, facing=facing, look=look, **SANTA)
    p.update(kw)
    S.head_only(c, p, x, y, tilt, t)
    j = {'head': (x, y)}
    q = dict(p, rot=tilt, torso=0.0, head=0.0)
    beard(c, q, j, t)
    hat(c, q, j, t)
    return p


def kid(c, t, x, ground=G, s=1.0, expr='happy', facing=0.0, **kw):
    p = P(x=x, y=kw.pop('y', 0.0), s=s, ground=ground, expr=expr, facing=facing, **KID)
    p.update(kw)
    j = J(p)
    if ground is not None:
        E1.shadow(c, j['hip'][0], ground, 110 * s)
    figure(c, p, t, j)
    return p, j


def kid_head(c, t, x, y, s, expr='happy', tilt=0.0, **kw):
    p = P(s=s, expr=expr, **KID)
    p.update(kw)
    S.head_only(c, p, x, y, tilt, t)
    return p


# --------------------------------------------------------------------------------------------------------- elves
ELF_TOPS = ['#22b35e', '#14a8a0', '#2bb673', '#1c9c5c']
ELF_HAIR = ['#8a5a2b', '#f2c14e', '#3b2a20', '#d8643a']
ELF_HATS = ['#e3262f', '#22b35e', '#ff8a00', '#7b5cff']


def elf(c, t, x, ground=G, s=0.6, k=0, expr='happy', facing=0.0, **kw):
    st = dict(hair='boy', hair_col=ELF_HAIR[k % 4], top=ELF_TOPS[k % 4], pants='#e3262f', shoes='boots',
              shoe_col='#7a3e1d')
    p = P(x=x, y=kw.pop('y', 0.0), s=s, ground=ground, expr=expr, facing=facing, **st)
    p.update(kw)
    j = J(p)
    if ground is not None:
        E1.shadow(c, j['hip'][0], ground, 80 * s)
    R = 58 * s
    hx, hy = j['head']
    c.save()
    c.translate(hx, hy)
    c.rotate(_rot(p))
    for sx in (-1, 1):
        S.shape(c, [(sx * R * 0.8, -R * 0.2), (sx * R * 1.62, -R * 0.62), (sx * R * 0.86, R * 0.22)], '#ffd9c2',
                8 * s)
    c.restore()
    figure(c, p, t, j)
    nx, ny = j['neck']
    zz = []
    for i in range(9):
        a = math.radians(200 - i * 25)
        rr = R * (0.95 if i % 2 else 0.6)
        zz.append((nx + math.cos(a) * rr, ny + 18 * s - math.sin(a) * rr * 0.45))
    S.shape(c, zz, '#ffd23f', 6 * s)
    elf_hat(c, p, j, t, ELF_HATS[k % 4])
    return p, j


def elf_hat(c, p, j, t, col):
    s = p['s']
    R = 58 * s
    hx, hy = j['head']
    c.save()
    c.translate(hx, hy)
    c.rotate(_rot(p) + 4 * math.sin(t * 3 + hx))
    tip = (R * 0.75, -R * 2.35)
    pa = skia.Path()
    pa.moveTo(-R * 0.95, -R * 0.5)
    pa.quadTo(-R * 0.3, -R * 1.9, *tip)
    pa.quadTo(R * 0.35, -R * 1.3, R * 0.95, -R * 0.5)
    pa.close()
    c.drawPath(pa, fill(col))
    c.drawPath(pa, stroke(INK, 8 * s))
    S.rrect(c, -R * 1.02, -R * 0.68, R * 2.04, R * 0.34, R * 0.16, FUR, 7 * s)
    c.drawCircle(*tip, R * 0.2, fill(GOLD))
    c.drawCircle(*tip, R * 0.2, stroke(INK, 6 * s))
    c.restore()


# ------------------------------------------------------------------------------------------------------ reindeer
def deer_head(c, x, y, s, t, expr='angry', facing=0.0, tilt=0.0, look=(0.0, 0.0), k=0):
    R = 58 * s
    fx = facing * R * 0.2
    lw = 14.0 * s * 0.78
    c.save()
    c.translate(x, y)
    c.rotate(tilt)
    for sx in (-1, 1):                                   # antlers
        base = (sx * R * 0.42, -R * 0.78)
        top = (sx * R * (1.15 + 0.05 * k), -R * 2.05)
        mid = (sx * R * 0.78, -R * 1.45)
        t1 = (sx * R * 1.45, -R * 1.5)
        t2 = (sx * R * 0.5, -R * 1.85)
        for a_, b_ in ((base, mid), (mid, top), (mid, t1), ((lerp(mid[0], top[0], 0.5), lerp(mid[1], top[1], 0.5)),
                                                             t2)):
            c.drawLine(*a_, *b_, stroke(INK, R * 0.3))
        for a_, b_ in ((base, mid), (mid, top), (mid, t1), ((lerp(mid[0], top[0], 0.5), lerp(mid[1], top[1], 0.5)),
                                                             t2)):
            c.drawLine(*a_, *b_, stroke('#d9a865', R * 0.17))
    for sx in (-1, 1):                                   # ears
        c.save()
        c.translate(sx * R * 0.98, -R * 0.42)
        c.rotate(sx * 28)
        S.oval(c, sx * R * 0.25, 0, R * 0.42, R * 0.2, DEER_FUR, 7 * s)
        S.oval(c, sx * R * 0.25, 0, R * 0.26, R * 0.09, '#ffb3b3', 0)
        c.restore()
    c.drawCircle(0, 0, R * 1.02, fill(DEER_FUR))
    c.drawOval(skia.Rect.MakeLTRB(-R * 0.95, -R * 1.0, R * 0.1, -R * 0.2), fill('#ffffff', 0.12))
    c.drawCircle(0, 0, R * 1.02, stroke(INK, lw))
    S.oval(c, fx, R * 0.5, R * 0.64, R * 0.46, MUZZLE, 7 * s)
    for sx in (-1, 1):
        c.drawCircle(fx + sx * R * 0.33, -R * 0.06, R * 0.2, fill('#ffffff'))
    q = P(s=s, expr=expr, facing=facing, look=look, hair='none')
    S.face(c, q, R, t)
    S.oval(c, fx, R * 0.2, R * 0.21, R * 0.15, '#2a1d17', 5 * s)
    c.drawCircle(fx - R * 0.07, R * 0.15, R * 0.05, fill('#ffffff', 0.9))
    c.restore()


def reindeer(c, t, x, ground=G, s=1.0, k=0, expr='angry', facing=0.0, sign=None, sign_rot=-6.0, **kw):
    """An upright cartoon reindeer. sign: list of text lines on a picket sign held in the right hoof."""
    p = P(x=x, y=kw.pop('y', 0.0), s=s, ground=ground, expr=expr, facing=facing, **DEER)
    if sign:
        p.update(ar1=-150, ar2=-170)
    p.update(kw)
    j = J(p)
    if ground is not None:
        E1.shadow(c, j['hip'][0], ground, 110 * s)
    figure(c, p, t, j)
    nx, ny = j['neck']
    hx, hy = j['hip']
    S.oval(c, lerp(nx, hx, 0.32), lerp(ny, hy, 0.32), 34 * s, 46 * s, MUZZLE, 0)
    for sd in 'lr':
        c.drawCircle(*j['hand' + sd], 15 * s, fill('#3b2a1f'))
    deer_head(c, j['head'][0], j['head'][1], s, t, expr, facing, _rot(p), p.get('look', (0.0, 0.0)), k)
    if sign:
        px, py = j['handr']
        picket(c, px, py, s, sign, sign_rot + 3 * math.sin(t * 4 + k))
    return p, j


def picket(c, x, y, s, lines, rot=-6.0, col='#fffaf0'):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.drawLine(0, 40 * s, 0, -250 * s, stroke(INK, 22 * s))
    c.drawLine(0, 40 * s, 0, -250 * s, stroke('#c98b4a', 12 * s))
    w, h = 330 * s, (70 + 62 * len(lines)) * s
    S.rrect(c, -w / 2, -250 * s - h, w, h, 10 * s, col, 9 * s)
    for i, ln in enumerate(lines):
        S.text(c, ln, 0, -250 * s - h + (78 + 62 * i) * s, 52 * s, '#e3262f' if i == 0 else INK, outline=0)
    c.restore()


# ----------------------------------------------------------------------------------------------------------- dog
def dog(c, x, ground, t, s=0.9, dir=1, mode='bark'):
    kw = dict(x=x, y=0, s=s, dir=dir, ground=ground, expr='normal', tongue_out=0.0)
    if mode == 'bark':
        ph = (t * 4.2) % 1.0
        op = 1.0 if ph < 0.45 else 0.0
        kw.update(expr='angry', mouth='open' if op else 'flat', jaw=10 * op, ears=0.6, head_tilt=-6 * op,
                  head_dy=-6 * op, **Q.stand())
    elif mode == 'love':
        kw.update(**Q.sit())
        kw.update(expr='love', tongue_out=1.0, tail_wave=45, ears=0.3, head_tilt=8 * math.sin(t * 6))
    elif mode == 'shock':
        kw.update(expr='shock', eye_pop=0.5, ears=0.9, **Q.stand())
    else:
        kw.update(expr='happy', tongue_out=1.0, **Q.sit())
    pq = Q.qpose(Q.DOG, **kw)
    return Q.cat(c, pq, t)


def woof(c, x, y, u, rot=-10, size=64, txt='WOOF!'):
    if u <= 0:
        return
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    sc = back(clamp(u))
    c.scale(sc, sc)
    S.text(c, txt, 0, 0, size, '#ffd23f', outline=size * 0.18)
    c.restore()


# ---------------------------------------------------------------------------------------------------------- props
def gift(c, x, y, w, h, col='#ff4d6d', rib='#ffd23f', ang=0.0, lid_u=0.0, tag=None, tag_size=None):
    """A wrapped box. (x, y) = bottom centre."""
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    lw = max(4.0, w * 0.03)
    S.rrect(c, -w / 2, -h * 0.82, w, h * 0.82, w * 0.04, col, lw)
    c.drawRect(skia.Rect.MakeXYWH(-w / 2 + lw / 2, -h * 0.82 + lw / 2, w * 0.3, h * 0.82 - lw), fill('#ffffff', 0.12))
    c.drawRect(skia.Rect.MakeXYWH(-w * 0.07, -h * 0.82, w * 0.14, h * 0.82), fill(rib))
    ly = -h * 0.82 - lid_u * h * 0.9
    c.save()
    c.translate(0, ly)
    c.rotate(-lid_u * 25)
    S.rrect(c, -w / 2 - w * 0.04, -h * 0.2, w * 1.08, h * 0.2, w * 0.04, col, lw)
    c.drawRect(skia.Rect.MakeXYWH(-w * 0.07, -h * 0.2, w * 0.14, h * 0.2), fill(rib))
    for sx in (-1, 1):
        S.shape(c, [(0, -h * 0.2), (sx * w * 0.32, -h * 0.46), (sx * w * 0.36, -h * 0.22)], rib, lw * 0.8,
                smooth_k=0.2)
    c.drawCircle(0, -h * 0.22, w * 0.06, fill(rib))
    c.drawCircle(0, -h * 0.22, w * 0.06, stroke(INK, lw * 0.7))
    c.restore()
    if tag:
        ts = tag_size or w * 0.11
        tw = S.text_w(tag, ts) + ts
        c.drawLine(w * 0.07, -h * 0.6, w * 0.22, -h * 0.42, stroke(INK, lw * 0.5))
        c.save()
        c.translate(w * 0.24, -h * 0.4)
        c.rotate(8)
        S.rrect(c, 0, 0, tw, ts * 1.5, ts * 0.25, '#fffaf0', lw * 0.6)
        S.text(c, tag, tw / 2, ts * 1.08, ts, '#e3262f', outline=0)
        c.restore()
    c.restore()


GIFT_COLS = [('#ff4d6d', '#ffd23f'), ('#4f8bff', '#ffffff'), ('#2fbf71', '#ff4d4d'), ('#ffb000', '#e3262f'),
             ('#b06cff', '#ffd23f'), ('#ff7a3d', '#2fbf71'), ('#14c3c3', '#ff4d6d')]


def gift_pile(c, x0, x1, base, rows, seed=3, t=0.0, wob=0.0):
    rng = np.random.default_rng(seed)
    y = base
    for r in range(rows):
        n = max(1, int((x1 - x0) / 180) - r)
        span = (x1 - x0) * (1 - r * 0.16)
        cx = (x0 + x1) / 2
        hmax = 0
        for i in range(n):
            w = rng.uniform(120, 190)
            h = rng.uniform(110, 170)
            gx = cx - span / 2 + (i + 0.5) * span / n + rng.uniform(-15, 15)
            col, rib = GIFT_COLS[int(rng.integers(0, len(GIFT_COLS)))]
            gift(c, gx, y, w, h, col, rib, rng.uniform(-5, 5) + wob * math.sin(t * 6 + i + r))
            hmax = max(hmax, h)
        y -= hmax * 0.86


def bone(c, x, y, s=1.0, ang=0.0, bow=True):
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    c.scale(s, s)
    pa = skia.Path()
    pa.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-120, -26, 120, 26), 20, 20))
    for sx in (-1, 1):
        for sy in (-1, 1):
            pa.addCircle(sx * 122, sy * 26, 34)
    outline_fill(c, pa, '#fff7e8', 5)
    if bow:
        for sx in (-1, 1):
            S.shape(c, [(0, 0), (sx * 62, -44), (sx * 66, 30)], '#e3262f', 6, smooth_k=0.2)
        c.drawCircle(0, -2, 15, fill('#e3262f'))
        c.drawCircle(0, -2, 15, stroke(INK, 5))
    c.restore()


def cookie(c, x, y, r, bite=0.0, rot=0.0):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.drawCircle(0, 0, r, fill('#d9963e'))
    c.drawCircle(0, 0, r, stroke(INK, max(3, r * 0.12)))
    for k in range(5):
        a = k * 1.3 + 0.4
        c.drawCircle(math.cos(a) * r * 0.5, math.sin(a) * r * 0.5, r * 0.13, fill('#5a3317'))
    if bite > 0:
        c.drawCircle(r * 0.9, -r * 0.6, r * 0.42 * bite, fill('#ffffff', 0.0))
    c.restore()


def cookie_plate(c, x, y, s=1.0, n=4, milk=True, eaten=0.0):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    S.oval(c, 0, 0, 150, 34, '#ffffff', 6)
    S.oval(c, 0, 0, 118, 24, '#e6f1ff', 0)
    left = int(round(n * (1 - eaten)))
    for i in range(left):
        cookie(c, -70 + i * 46, -18 - (i % 2) * 14, 40, rot=i * 20)
    if milk:
        S.rrect(c, 160, -150, 70, 150, 12, '#f4fbff', 6)
        c.drawRect(skia.Rect.MakeXYWH(166, -118, 58, 112), fill('#ffffff'))
        c.drawLine(176, -140, 176, -20, stroke('#ffffff', 6, 0.8))
    c.restore()


def coal(c, x, y, s=1.0, rot=0.0, t=0.0):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    pts = [(-80, -10), (-55, -62), (-5, -78), (52, -58), (84, -8), (64, 46), (8, 64), (-50, 50)]
    S.shape(c, pts, '#24242b', 7, smooth_k=0.1)
    S.shape(c, [(-40, -40), (-5, -60), (30, -45), (0, -20)], '#4a4a56', 0)
    S.shape(c, [(20, 10), (55, 0), (40, 35)], '#3a3a44', 0)
    S.sparkle(c, 46, -50, 16 + 4 * math.sin(t * 7), '#ffffff', 0.9)
    c.restore()


def carrot(c, x, y, s=1.0, ang=0.0):
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    c.scale(s, s)
    S.shape(c, [(-22, -50), (22, -50), (0, 70)], '#ff8a1f', 5, smooth_k=0.1)
    for k in range(3):
        c.drawLine(-12 + k * 4, -20 + k * 26, 4 + k * 3, -16 + k * 26, stroke('#d96a10', 3))
    for a in (-30, 0, 30):
        c.save()
        c.translate(0, -50)
        c.rotate(a)
        S.oval(c, 0, -22, 8, 22, '#2fbf71', 4)
        c.restore()
    c.restore()


def carrot_rain(c, t, t0, x0, x1, ground, n=90, seed=5, dur=0.45):
    """Twelve tons of carrots crash down from the sky at t0 and pile up on the ground."""
    if t < t0 - dur:
        return
    rng = np.random.default_rng(seed)
    for i in range(n):
        x = rng.uniform(x0, x1)
        delay = rng.uniform(0, dur * 0.8)
        land = ground - rng.uniform(0, 260) * (1 - abs(x - (x0 + x1) / 2) / ((x1 - x0) / 2 + 1)) - 20
        u = clamp((t - (t0 - dur) - delay) / (dur * 0.6))
        if u <= 0:
            continue
        y = lerp(-400, land, u * u)
        ang = rng.uniform(-180, 180) + (1 - u) * 300
        carrot(c, x, y, rng.uniform(0.8, 1.2), ang)


def sleigh(c, x, y, s=1.0, t=0.0, d=1, sack=True):
    """(x, y) = the runners' bottom centre."""
    c.save()
    c.translate(x, y)
    c.scale(d * s, s)
    if sack:
        S.shape(c, [(-250, -150), (-300, -330), (-190, -420), (-70, -380), (-40, -170)], '#9b2335', 8, smooth_k=0.2)
        gift(c, -200, -360, 90, 100, '#4f8bff', '#ffffff', -12)
        gift(c, -120, -350, 80, 90, '#2fbf71', '#ffd23f', 10)
    body = [(-300, -40), (-330, -250), (-260, -300), (-210, -150), (120, -150), (230, -210), (300, -190),
            (290, -110), (200, -40)]
    S.shape(c, body, RED, 9, smooth_k=0.12)
    c.drawLine(-250, -150, 200, -150, stroke(GOLD, 12))
    c.drawLine(-290, -60, 220, -60, stroke(GOLD, 8))
    pa = skia.Path()
    pa.moveTo(-320, 0)
    pa.lineTo(260, 0)
    pa.cubicTo(360, 0, 380, -90, 320, -110)
    pa.cubicTo(280, -120, 270, -70, 300, -60)
    c.drawPath(pa, stroke(INK, 22))
    c.drawPath(pa, stroke(GOLD, 12))
    for xx in (-220, 100):
        c.drawLine(xx, 0, xx + 20, -40, stroke(INK, 14))
        c.drawLine(xx, 0, xx + 20, -40, stroke(GOLD, 7))
    c.restore()


def flying_team(c, x, y, s, t, d=1, col='#1b2350', a=1.0):
    """The sleigh and two reindeer as a silhouette against the moon."""
    c.save()
    c.translate(x, y + 10 * math.sin(t * 5) * s)
    c.scale(d * s, s)
    p = fill(col, a)
    for k, ox in enumerate((260, 520)):
        ph = t * 9 + k
        c.drawOval(skia.Rect.MakeXYWH(ox - 70, -60, 150, 60), p)
        c.drawCircle(ox + 95, -78, 30, p)
        for lx, la in ((-45, 0.6), (-20, -0.6), (45, 0.6), (65, -0.6)):
            ang = la * math.sin(ph) * 40 + 30
            r = math.radians(ang)
            c.drawLine(ox + lx, -20, ox + lx + math.sin(r) * 60, -20 + math.cos(r) * 60, S.stroke(col, 12, a))
        for sx in (-1, 1):
            c.drawLine(ox + 95, -100, ox + 95 + sx * 25, -150, S.stroke(col, 9, a))
            c.drawLine(ox + 95 + sx * 14, -128, ox + 95 + sx * 40, -135, S.stroke(col, 7, a))
    c.drawLine(80, -60, 520, -60, S.stroke(col, 5, a))
    sil = [(-260, 0), (-300, -170), (-230, -200), (-190, -100), (120, -100), (200, -140), (230, -110), (160, 0)]
    S.shape(c, sil, col, 0, alpha=a)
    c.drawLine(-280, 15, 230, 15, S.stroke(col, 12, a))
    S.shape(c, [(-200, -100), (-150, -250), (-80, -240), (-60, -100)], col, 0, alpha=a)
    c.restore()


def sparkle_trail(c, t, pts, a=1.0, seed=2):
    rng = np.random.default_rng(seed)
    for i, (x, y) in enumerate(pts):
        r = 10 + 14 * rng.random()
        S.sparkle(c, x + 8 * math.sin(t * 9 + i), y, r * (0.6 + 0.4 * math.sin(t * 11 + i)), ('#ffffff', '#ffe066',
                                                                                              '#9ad7ff')[i % 3], a)


# ---------------------------------------------------------------------------------------------- the naughty/nice list
FACE_HAIR = [('boy', '#3b2a20'), ('girl', '#f2c14e'), ('bun', '#8a5a2b'), ('boy', '#d8643a'), ('pony', '#3b2a20'),
             ('boy', '#f2c14e'), ('girl', '#8a5a2b'), ('boy', '#111111')]


def mini_face(c, x, y, s, k, expr='smile', t=0.0):
    hair, col = FACE_HAIR[k % len(FACE_HAIR)]
    S.head_only(c, P(s=s, expr=expr, hair=hair, hair_col=col), x, y, 0.0, t)


def check(c, x, y, s, col='#22b35e', u=1.0):
    if u <= 0:
        return
    c.save()
    c.translate(x, y)
    c.scale(s * back(clamp(u)), s * back(clamp(u)))
    pa = S.path_of([(-26, 0), (-6, 22), (30, -26)])
    c.drawPath(pa, stroke(INK, 18))
    c.drawPath(pa, stroke(col, 10))
    c.restore()


def cross(c, x, y, s, u=1.0):
    if u <= 0:
        return
    c.save()
    c.translate(x, y)
    c.scale(s * back(clamp(u)), s * back(clamp(u)))
    for a, b in (((-22, -22), (22, 22)), ((22, -22), (-22, 22))):
        c.drawLine(*a, *b, stroke(INK, 18))
        c.drawLine(*a, *b, stroke('#e3262f', 10))
    c.restore()


def stamp(c, x, y, txt, u, size=80, col='#e3262f', rot=-14):
    if u <= 0:
        return
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    sc = lerp(2.2, 1.0, eout(clamp(u * 1.6)))
    c.scale(sc, sc)
    w = S.text_w(txt, size) + size * 0.7
    a = clamp(u * 3)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w / 2, -size * 0.8, w, size * 1.3), 14, 14),
                S.stroke(col, 12, a))
    S.text(c, txt, 0, size * 0.32, size, col, outline=0, alpha=a)
    c.restore()


def big_list(c, x, y, w, h, t, me_u=0.0, dog_u=0.0, stamp_u=0.0, ring=0.0, back_u=0.0, cheat_u=0.0):
    """The scroll. me_u: his card goes NAUGHTY -> NICE; back_u: the elves put it back (with CHEATER)."""
    c.save()
    c.translate(x, y)
    S.rrect(c, -w / 2, -h / 2, w, h, 18, '#fff4d6', 9)
    for i in range(24):
        yy = -h / 2 + 30 + i * (h - 60) / 24
        c.drawLine(-w / 2 + 20, yy, w / 2 - 20, yy, stroke('#efd9a8', 2))
    for sy in (-1, 1):
        S.rrect(c, -w / 2 - 26, sy * h / 2 - 34, w + 52, 68, 34, '#f6e2b0', 8)
        S.oval(c, -w / 2 - 26, sy * h / 2, 26, 34, '#e7c98a', 6)
        S.oval(c, w / 2 + 26, sy * h / 2, 26, 34, '#e7c98a', 6)
    hy = -h / 2 + 120
    S.rrect(c, -w / 2 + 24, hy - 62, w / 2 - 36, 92, 20, '#e3262f', 6)
    S.rrect(c, 12, hy - 62, w / 2 - 36, 92, 20, '#22b35e', 6)
    fs = min(62, w * 0.075)
    S.text(c, 'NAUGHTY', -w / 4, hy, fs, '#ffffff', outline=0)
    S.text(c, 'NICE', w / 4, hy, fs, '#ffffff', outline=0)
    c.drawLine(0, hy + 50, 0, h / 2 - 50, stroke('#c9a86a', 6))
    rows = 4
    rs = (h / 2 - 60 - (hy + 60)) / rows
    fsz = min(0.95, w / 900)
    for r in range(rows):
        yy = hy + 60 + rs * (r + 0.5)
        for side, k0 in ((-1, 0), (1, 4)):
            if side == 1 and r == 1:
                continue              # his empty slot on the NICE side
            if side == -1 and r == 1:
                continue              # his own slot (drawn below)
            if side == 1 and r == 3 and dog_u > 0:
                continue
            mini_face(c, side * w / 4 - 70, yy, fsz * 0.9, k0 + r, 'smile' if side == 1 else 'grin', t)
            (check if side == 1 else cross)(c, side * w / 4 + 80, yy, 1.1 * fsz)
    # the dog gets in
    if dog_u > 0:
        yy = hy + 60 + rs * 3.5
        c.save()
        c.translate(w / 4 - 70, yy)
        c.scale(back(clamp(dog_u)), back(clamp(dog_u)))
        dog(c, 0, 50 * fsz, t, 0.42 * fsz, 1, 'love')
        c.restore()
        check(c, w / 4 + 80, yy, 1.1 * fsz, u=seg(dog_u, 0.4, 1.0))
    # his card
    u = io(clamp(me_u)) * (1 - io(clamp(back_u)))
    y0 = hy + 60 + rs * 1.5
    cx = lerp(-w / 4, w / 4, u)
    cy = y0 - 120 * math.sin(math.pi * u)
    if ring > 0:
        glow(c, cx - 10, cy, 120 * fsz, '#ffe066', 0.7 * ring)
    S.rrect(c, cx - 150 * fsz, cy - 75 * fsz, 300 * fsz, 150 * fsz, 18 * fsz, '#ffffff', 6)
    kid_head(c, t, cx - 70 * fsz, cy, 0.9 * fsz, 'shock' if (u < 0.5 and stamp_u > 0) else 'smug')
    if u > 0.5:
        check(c, cx + 80 * fsz, cy, 1.1 * fsz)
    else:
        cross(c, cx + 80 * fsz, cy, 1.1 * fsz)
    stamp(c, cx, cy, 'NAUGHTY', stamp_u, 70 * fsz)
    stamp(c, cx, cy + 10, 'CHEATER!', cheat_u, 74 * fsz, rot=10)
    c.restore()


# ---------------------------------------------------------------------------------------------- globe and clock
CONT = [[(-0.6, -0.5), (-0.2, -0.65), (0.1, -0.4), (0.0, -0.1), (-0.35, 0.05), (-0.55, -0.2)],
        [(0.2, -0.2), (0.5, -0.35), (0.7, 0.0), (0.5, 0.35), (0.25, 0.2)],
        [(-0.45, 0.25), (-0.15, 0.2), (-0.05, 0.55), (-0.3, 0.75), (-0.5, 0.5)]]


def globe(c, x, y, r, t, houses_u=0.0, spin=0.12):
    c.save()
    c.translate(x, y)
    glow(c, 0, 0, r * 1.18, '#9ad7ff', 0.5)
    pa = skia.Path()
    pa.addCircle(0, 0, r)
    c.save()
    c.clipPath(pa, skia.ClipOp.kIntersect, True)
    c.drawCircle(0, 0, r, fill('#2f8fff'))
    off = (t * spin) % 2.0
    for rep in (-2, 0, 2):
        for poly in CONT:
            pts = [((px + off + rep) * r, py * r) for px, py in poly]
            S.shape(c, pts, '#3ccf7a', 6, smooth_k=0.25)
    rng = np.random.default_rng(9)
    n = int(160 * clamp(houses_u))
    for i in range(n):
        a = rng.uniform(0, math.tau)
        d = math.sqrt(rng.uniform(0, 1)) * r * 0.92
        hx, hy = math.cos(a) * d, math.sin(a) * d
        sc = 0.6 + 0.6 * seg(houses_u * 160 - i, 0, 6)
        c.save()
        c.translate(hx, hy)
        c.scale(sc, sc)
        c.drawRect(skia.Rect.MakeXYWH(-9, -6, 18, 14), fill('#ffffff'))
        S.shape(c, [(-12, -6), (0, -18), (12, -6)], '#ff4d4d', 0)
        c.restore()
    c.drawCircle(-r * 0.3, -r * 0.35, r * 0.75, fill('#ffffff', 0.12))
    c.drawCircle(r * 0.35, r * 0.4, r * 0.9, fill('#0b1a4a', 0.18))
    c.restore()
    c.drawCircle(0, 0, r, stroke(INK, 10))
    c.restore()


def big_clock(c, x, y, r, t, spin=0.0, face='#fffaf0'):
    c.save()
    c.translate(x, y)
    c.drawCircle(0, 0, r * 1.08, fill('#e3262f'))
    c.drawCircle(0, 0, r * 1.08, stroke(INK, 12))
    c.drawCircle(0, 0, r * 0.92, fill(face))
    c.drawCircle(0, 0, r * 0.92, stroke(INK, 8))
    for k in range(12):
        a = k * math.tau / 12
        c.drawLine(math.sin(a) * r * 0.78, -math.cos(a) * r * 0.78, math.sin(a) * r * 0.88, -math.cos(a) * r * 0.88,
                   stroke(INK, 10 if k % 3 == 0 else 5))
    ah = 2 + spin * 1.0
    am = 2 + spin * 12.0
    c.drawLine(0, 0, math.sin(ah * math.tau / 12) * r * 0.45, -math.cos(ah * math.tau / 12) * r * 0.45,
               stroke(INK, 18))
    c.drawLine(0, 0, math.sin(am * math.tau / 12) * r * 0.72, -math.cos(am * math.tau / 12) * r * 0.72,
               stroke(INK, 11))
    c.drawCircle(0, 0, 18, fill('#e3262f'))
    c.restore()


def poof(c, x, y, r, u, col='#ffffff', seed=2):
    E1.poof(c, x, y, r, u, col, seed)
