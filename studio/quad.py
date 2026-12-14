"""Cartoon quadruped rig (the cat hero, the neighbour's dog) for the stickman engine.

Side view. dir = +1 faces right, -1 faces left. Leg angles: degrees from straight down, positive = towards the face.
Body: centre (x, y), length L, pitch (positive = nose up). Paws can be planted on a ground line."""
import math

import skia

import stick as S
from stick import C, INK, WHITE, clamp, fill, lerp, stroke

CAT = dict(fur='#f5a04a', dark='#d07a2c', belly='#fff3e0', inner='#ff9fb0', collar='#5b8def', tuft=True, kind='cat')
DOG = dict(fur='#b8864f', dark='#8a5f33', belly='#f3e1c4', inner='#d98a8a', collar='#e5243b', tuft=False, kind='dog')

BASE = dict(x=540.0, y=1400.0, s=1.0, dir=1, pitch=0.0, arch=0.0, puff=0.0, stretch=1.0, squash=1.0,
            fn1=-6.0, fn2=6.0, ff1=6.0, ff2=-6.0, bn1=-6.0, bn2=6.0, bf1=6.0, bf2=-6.0,
            tail_a=-35.0, tail_curl=60.0, tail_wave=10.0, tail_len=1.0,
            head_dx=0.0, head_dy=0.0, head_tilt=0.0, facing=0.55, expr='normal', look=(0.0, 0.0), ears=0.0,
            ground=None, alpha=1.0, wet=0.0, eye_pop=0.0, sweat=0.0, tears=0.0, mouth=None, eyes=None,
            gait=None, phase=0.0, amp=1.0, claws=0.0, sleepy=0.0, belly_up=0.0)


def qpose(style=CAT, **kw):
    p = dict(BASE)
    p.update(style)
    p.update(kw)
    return p


def _d(a, dr):
    r = math.radians(a)
    return dr * math.sin(r), math.cos(r)


def gait_angles(p):
    """Leg angles of a trot ('walk'), a gallop ('run') or a crouch-wiggle ('wiggle') at phase p['phase']."""
    g = p.get('gait')
    ph = p.get('phase', 0.0) * 2 * math.pi
    a = p.get('amp', 1.0)
    if g == 'walk':
        s1, s2 = math.sin(ph), math.sin(ph + math.pi)
        l1, l2 = max(0.0, math.cos(ph)), max(0.0, math.cos(ph + math.pi))
        return dict(fn1=22 * s1 * a, fn2=22 * s1 * a - 30 * l1 * a, bf1=22 * s1 * a, bf2=22 * s1 * a + 30 * l1 * a,
                    ff1=22 * s2 * a, ff2=22 * s2 * a - 30 * l2 * a, bn1=22 * s2 * a, bn2=22 * s2 * a + 30 * l2 * a)
    if g == 'run':
        s1 = math.sin(ph)
        c1 = math.cos(ph)
        return dict(fn1=45 * s1 * a + 10, fn2=45 * s1 * a - 25 * max(0, c1) * a, ff1=45 * s1 * a - 5,
                    ff2=45 * s1 * a - 25 * max(0, c1) * a - 10,
                    bn1=-45 * s1 * a - 10, bn2=-45 * s1 * a + 30 * max(0, -c1) * a, bf1=-45 * s1 * a + 5,
                    bf2=-45 * s1 * a + 30 * max(0, -c1) * a + 8, stretch=1.0 + 0.18 * s1 * a)
    return {}


def solve(p):
    s = p['s']
    dr = p['dir']
    q = dict(p)
    for k, v in gait_angles(p).items():
        q[k] = v
    L = 150 * s * q.get('stretch', 1.0)
    T = 66 * s * q.get('squash', 1.0)
    pr = math.radians(q['pitch'])
    fx, fy = dr * math.cos(pr) * L / 2, -math.sin(pr) * L / 2
    cx, cy = q['x'], q['y']
    j = dict(front=(cx + fx, cy + fy), back=(cx - fx, cy - fy), T=T, L=L)
    # leg roots (bottom of the chest / hips)
    j['fr'] = (j['front'][0] - dr * 8 * s, j['front'][1] + T * 0.32)
    j['br'] = (j['back'][0] + dr * 10 * s, j['back'][1] + T * 0.32)
    ln = dict(f1=44 * s, f2=42 * s, b1=46 * s, b2=46 * s)
    for leg, root, l1, l2 in (('fn', 'fr', ln['f1'], ln['f2']), ('ff', 'fr', ln['f1'], ln['f2']),
                              ('bn', 'br', ln['b1'], ln['b2']), ('bf', 'br', ln['b1'], ln['b2'])):
        r = j[root]
        if leg.endswith('f'):
            r = (r[0] + dr * 6 * s, r[1] - 4 * s)
        d1 = _d(q[leg + '1'], dr)
        k = (r[0] + d1[0] * l1, r[1] + d1[1] * l1)
        d2 = _d(q[leg + '2'], dr)
        pw = (k[0] + d2[0] * l2, k[1] + d2[1] * l2)
        j[leg + '_r'], j[leg + '_k'], j[leg + '_p'] = r, k, pw
    # head
    hx = j['front'][0] + dr * (math.cos(pr) * 22 - math.sin(pr) * -40) * s + q['head_dx'] * s
    hy = j['front'][1] + (-math.sin(pr) * 22 - math.cos(pr) * 40) * s + q['head_dy'] * s
    j['head'] = (hx, hy)
    j['R'] = 46 * s
    # tail
    tb = (j['back'][0] - dr * math.cos(pr) * T * 0.36, j['back'][1] + math.sin(pr) * T * 0.36 - T * 0.12)
    pts = [tb]
    n = 12
    seg_l = 150 * s * q.get('tail_len', 1.0) / n
    t_ = q.get('_t', 0.0)
    ang = q['tail_a']
    x, y = tb
    for i in range(1, n + 1):
        u = i / n
        a = ang + q['tail_curl'] * u * u + q['tail_wave'] * math.sin(t_ * 5.0 - u * 3.0) * u
        # tail angle measured from straight back (0), positive = up
        rr = math.radians(a)
        x += -dr * math.cos(rr) * seg_l
        y += -math.sin(rr) * seg_l
        pts.append((x, y))
    j['tail'] = pts
    # plant
    g = q.get('ground')
    if g is not None:
        low = max(j[k + '_p'][1] for k in ('fn', 'ff', 'bn', 'bf')) + 8 * s
        dy = g - low
        for k, v in list(j.items()):
            if isinstance(v, tuple) and len(v) == 2:
                j[k] = (v[0], v[1] + dy)
        j['tail'] = [(a, b + dy) for a, b in j['tail']]
    j['_q'] = q
    return j


def _leg(c, j, leg, col, s, lw, far=False):
    r, k, pw = j[leg + '_r'], j[leg + '_k'], j[leg + '_p']
    path = S.path_of([r, k, pw])
    w = 20 * s
    c.drawPath(path, stroke(INK, w + lw * 2))
    c.drawPath(path, stroke(col, w))
    c.drawOval(skia.Rect.MakeLTRB(pw[0] - 13 * s, pw[1] - 8 * s, pw[0] + 13 * s, pw[1] + 8 * s), fill(col))
    c.drawOval(skia.Rect.MakeLTRB(pw[0] - 13 * s, pw[1] - 8 * s, pw[0] + 13 * s, pw[1] + 8 * s), stroke(INK, lw))


def _shade(hexcol, k=0.82):
    h = hexcol.lstrip('#')
    r, g, b = int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)
    return '#%02x%02x%02x' % (int(r * k), int(g * k), int(b * k))


def body_path(j, q, s):
    dr = q['dir']
    F, B, T = j['front'], j['back'], j['T']
    pr = math.radians(q['pitch'])
    ux, uy = dr * math.cos(pr), -math.sin(pr)        # along the body (towards the head)
    nx, ny = math.sin(pr) * dr * 0 + (-uy if dr > 0 else uy) * 0, 0
    # normal pointing up (perpendicular to the body axis)
    upx, upy = -math.sin(pr) * dr * -1 * 0 + (math.sin(pr) * dr if False else 0), 0
    upx, upy = (uy * dr if False else 0), 0
    px, py = math.sin(pr) * (1 if dr > 0 else -1) * 0, 0
    # simple: up normal = rotate(ux, uy) by -90 degrees in screen space, chosen to point upward
    ax, ay = uy, -ux
    if ay > 0:
        ax, ay = -ax, -ay
    arch = q.get('arch', 0.0)
    puff = q.get('puff', 0.0)
    h = T / 2 * (1 + 0.25 * puff)
    pts = []
    n = 16
    for i in range(n + 1):
        u = i / n
        cx = lerp(B[0], F[0], u)
        cy = lerp(B[1], F[1], u)
        bulge = math.sin(u * math.pi)
        top = h * (0.75 + 0.35 * bulge) + arch * 55 * s * bulge
        pts.append((cx + ax * top, cy + ay * top))
    for i in range(n, -1, -1):
        u = i / n
        cx = lerp(B[0], F[0], u)
        cy = lerp(B[1], F[1], u)
        bulge = math.sin(u * math.pi)
        bot = h * (0.7 + 0.3 * bulge) - arch * 10 * s * bulge
        pts.append((cx - ax * bot, cy - ay * bot))
    # round the ends with extra points
    return pts


def cat(c, p, t=0.0, j=None):
    """Draw the cat (or dog); returns the solved joints."""
    p = dict(p)
    p['_t'] = t
    if j is None:
        j = solve(p)
    q = j['_q']
    s = q['s']
    dr = q['dir']
    lw = 6.5 * s
    fur, dark, belly = q['fur'], q['dark'], q['belly']
    far_col = _shade(fur, 0.8)
    if q.get('wet', 0) > 0:
        fur = _shade(fur, 1 - 0.25 * q['wet'])
        far_col = _shade(fur, 0.8)
    al = q.get('alpha', 1.0)
    if al < 0.999:
        c.saveLayerAlpha(None, int(255 * al))
    # tail (behind)
    puff = q.get('puff', 0.0)
    tw = (17 + 20 * puff) * s * (1 - 0.45 * q.get('wet', 0.0))
    tp = S.path_of(j['tail'], False, 0.25)
    c.drawPath(tp, stroke(INK, tw + lw * 2))
    c.drawPath(tp, stroke(fur, tw))
    if q['kind'] == 'cat':
        for k in range(3, len(j['tail']) - 1, 3):
            a, b = j['tail'][k], j['tail'][k + 1]
            c.drawLine(a[0], a[1], b[0], b[1], stroke(dark, tw * 0.55))
    # far legs
    _leg(c, j, 'ff', far_col, s, lw, True)
    _leg(c, j, 'bf', far_col, s, lw, True)
    # body
    pts = body_path(j, q, s)
    bp = S.path_of(pts, True, 0.18)
    if puff > 0.05:
        spk = []
        for i, (x, y) in enumerate(pts):
            cx, cy = (j['front'][0] + j['back'][0]) / 2, (j['front'][1] + j['back'][1]) / 2
            dx, dy = x - cx, y - cy
            dl = max(1.0, math.hypot(dx, dy))
            o = (10 if i % 2 else -2) * s * puff
            spk.append((x + dx / dl * o, y + dy / dl * o))
        bp = S.path_of(spk, True, 0.0)
    c.drawPath(bp, fill(fur))
    c.save()
    c.clipPath(bp, skia.ClipOp.kIntersect, True)
    # belly patch and stripes
    F, B, T = j['front'], j['back'], j['T']
    c.drawOval(skia.Rect.MakeLTRB(min(F[0], B[0]) + 20 * s, (F[1] + B[1]) / 2 + T * 0.1,
                                  max(F[0], B[0]) - 10 * s, (F[1] + B[1]) / 2 + T * 0.9), fill(belly))
    if q['kind'] == 'cat':
        for k in range(3):
            u = 0.3 + 0.2 * k
            x = lerp(B[0], F[0], u)
            y = lerp(B[1], F[1], u)
            c.drawLine(x - dr * 6 * s, y - T * 0.75, x + dr * 4 * s, y - T * 0.25, stroke(dark, 9 * s))
    c.restore()
    c.drawPath(bp, stroke(INK, lw))
    # near legs
    _leg(c, j, 'bn', fur, s, lw)
    _leg(c, j, 'fn', fur, s, lw)
    if q.get('claws', 0) > 0:
        for leg in ('fn', 'ff'):
            px_, py_ = j[leg + '_p']
            for k in (-1, 0, 1):
                c.drawLine(px_ + dr * 8 * s + k * 5 * s, py_ - 4 * s, px_ + dr * 20 * s + k * 6 * s, py_ + 6 * s,
                           stroke('#ffffff', 3.5 * s * q['claws']))
    # collar
    hx, hy = j['head']
    R = j['R']
    nx, ny = lerp(F[0], hx, 0.55), lerp(F[1], hy, 0.55)
    c.save()
    c.translate(nx, ny)
    c.rotate(-q['pitch'] * dr * 0.5)
    S.rrect(c, -24 * s, -9 * s, 48 * s, 18 * s, 8 * s, q['collar'], lw * 0.8)
    if q['kind'] == 'cat':
        c.drawCircle(dr * 4 * s, 16 * s, 8 * s, fill('#ffd23f'))
        c.drawCircle(dr * 4 * s, 16 * s, 8 * s, stroke(INK, lw * 0.6))
    c.restore()
    # head
    head(c, q, hx, hy, R, t)
    if al < 0.999:
        c.restore()
    return j


def head(c, q, hx, hy, R, t):
    s = q['s']
    dr = q['dir']
    lw = 6.5 * s
    fur, inner = q['fur'], q['inner']
    if q.get('wet', 0) > 0:
        fur = _shade(fur, 1 - 0.25 * q['wet'])
    c.save()
    c.translate(hx, hy)
    c.rotate(q.get('head_tilt', 0.0))
    ears = q.get('ears', 0.0)
    if q['kind'] == 'cat':
        for sx in (-1, 1):
            base_a = math.radians(-90 + sx * (42 + 35 * ears))
            tip_a = math.radians(-90 + sx * (30 + 70 * ears))
            b1 = (math.cos(base_a - sx * 0.38) * R * 0.95, math.sin(base_a - sx * 0.38) * R * 0.95)
            b2 = (math.cos(base_a + sx * 0.38) * R * 0.95, math.sin(base_a + sx * 0.38) * R * 0.95)
            tip = (math.cos(tip_a) * R * (1.65 - 0.35 * ears), math.sin(tip_a) * R * (1.65 - 0.35 * ears))
            S.shape(c, [b1, tip, b2], fur, lw)
            S.shape(c, [(lerp(b1[0], tip[0], 0.2), lerp(b1[1], tip[1], 0.2)), (lerp(b1[0], tip[0], 0.85) * 0.97,
                     lerp(b1[1], tip[1], 0.85) * 0.97), (lerp(b2[0], tip[0], 0.2), lerp(b2[1], tip[1], 0.2))],
                    inner, 0)
    else:
        for sx in (-1, 1):
            pa = S.path_of([(sx * R * 0.55, -R * 0.75), (sx * R * 1.25, -R * 0.4), (sx * R * 1.2, R * 0.5),
                            (sx * R * 0.85, R * 0.4)], True, 0.2)
            c.drawPath(pa, fill(q['dark']))
            c.drawPath(pa, stroke(INK, lw))
    c.drawCircle(0, 0, R, fill(fur))
    if q['kind'] == 'dog':
        c.drawOval(skia.Rect.MakeLTRB(-R * 0.55 + dr * R * 0.25, R * 0.05, R * 0.55 + dr * R * 0.25, R * 0.85),
                   fill(q['belly']))
    else:
        c.drawOval(skia.Rect.MakeLTRB(-R * 0.62 + dr * R * 0.12, R * 0.12, R * 0.62 + dr * R * 0.12, R * 0.9),
                   fill(q['belly']))
        for k in (-1, 0, 1):
            c.drawLine(k * R * 0.22, -R * 0.98, k * R * 0.18, -R * 0.66, stroke(q['dark'], 7 * s))
    c.drawCircle(0, 0, R, stroke(INK, lw))
    if q.get('tuft') and q['kind'] == 'cat':
        for i, a in enumerate((-22, -2, 18)):
            ang = math.radians(a - 90)
            bx, by = math.cos(ang) * R * 0.92, math.sin(ang) * R * 0.92
            perp = (-math.sin(ang), math.cos(ang))
            tipx, tipy = bx + math.cos(ang + 0.2) * R * 0.5, by + math.sin(ang + 0.2) * R * 0.5
            S.shape(c, [(bx + perp[0] * R * 0.15, by + perp[1] * R * 0.15), (tipx, tipy),
                        (bx - perp[0] * R * 0.15, by - perp[1] * R * 0.15)], '#1d1d24', 0)
    # face: eyes/brows via the stickman face, then a cat/dog muzzle
    fq = dict(q)
    fq['hair'] = None
    fq['blush'] = q.get('blush', 0.0)
    m = q.get('mouth')
    fq['mouth'] = 'none'
    expr = q.get('expr', 'normal')
    fq['facing'] = dr * q.get('facing', 0.55)
    S.face(c, fq, R * 1.08, t)
    fx = dr * q.get('facing', 0.55) * R * 0.2
    ny_ = R * 0.3
    if q['kind'] == 'cat':
        S.shape(c, [(fx - R * 0.1, ny_ - R * 0.04), (fx + R * 0.1, ny_ - R * 0.04), (fx, ny_ + R * 0.07)], '#ff7a9a',
                lw * 0.5)
    else:
        c.drawOval(skia.Rect.MakeLTRB(fx - R * 0.16, ny_ - R * 0.08, fx + R * 0.16, ny_ + R * 0.1), fill(INK))
    mouth = m or {'normal': 'w', 'smile': 'w', 'happy': 'open', 'grin': 'open', 'shock': 'o', 'scream': 'hiss',
                  'angry': 'hiss', 'determined': 'w', 'smug': 'w', 'sleep': 'w', 'dead': 'tongue', 'dizzy': 'wavy',
                  'pain': 'hiss', 'panic': 'o', 'sad': 'frown', 'gasp': 'o', 'deadpan': 'flat', 'love': 'w',
                  'cry': 'wail', 'confused': 'w', 'focus': 'w', 'blank': 'w', 'relief': 'w', 'proud': 'w',
                  'excited': 'open', 'wink': 'w', 'strain': 'hiss', 'worried': 'wavy'}.get(expr, 'w')
    my = ny_ + R * 0.12
    mw = stroke(INK, lw * 0.7)
    if mouth == 'w':
        pa = skia.Path()
        pa.moveTo(fx - R * 0.2, my)
        pa.quadTo(fx - R * 0.1, my + R * 0.14, fx, my)
        pa.quadTo(fx + R * 0.1, my + R * 0.14, fx + R * 0.2, my)
        c.drawPath(pa, mw)
    elif mouth in ('open', 'o', 'hiss', 'wail'):
        hh = R * {'open': 0.3, 'o': 0.22, 'hiss': 0.34, 'wail': 0.3}[mouth] * (1 + q.get('jaw', 0) / 40.0)
        ww = R * {'open': 0.24, 'o': 0.13, 'hiss': 0.28, 'wail': 0.22}[mouth]
        rc = skia.Rect.MakeXYWH(fx - ww, my - R * 0.02, ww * 2, hh)
        rr = skia.RRect.MakeRectXY(rc, ww * 0.9, hh * 0.5)
        c.drawRRect(rr, fill('#5b1a24'))
        if mouth in ('open', 'wail'):
            c.save()
            cl = skia.Path()
            cl.addRRect(rr)
            c.clipPath(cl, skia.ClipOp.kIntersect, True)
            c.drawOval(skia.Rect.MakeXYWH(fx - ww * 0.7, my + hh * 0.55, ww * 1.4, hh * 0.7), fill('#ff6f8a'))
            c.restore()
        if mouth == 'hiss':
            for sx in (-1, 1):
                S.shape(c, [(fx + sx * ww * 0.6 - R * 0.05, my), (fx + sx * ww * 0.6 + R * 0.05, my),
                            (fx + sx * ww * 0.6, my + R * 0.12)], '#ffffff', lw * 0.35)
        c.drawRRect(rr, mw)
    elif mouth == 'tongue':
        c.drawLine(fx - R * 0.15, my + R * 0.02, fx + R * 0.15, my + R * 0.02, mw)
        c.drawOval(skia.Rect.MakeXYWH(fx, my, R * 0.16, R * 0.2), fill('#ff6f8a'))
        c.drawOval(skia.Rect.MakeXYWH(fx, my, R * 0.16, R * 0.2), stroke(INK, lw * 0.5))
    elif mouth == 'wavy':
        pts = [(fx - R * 0.2 + R * 0.4 * i / 6, my + R * 0.05 * (1 if i % 2 else -1)) for i in range(7)]
        c.drawPath(S.path_of(pts), mw)
    elif mouth == 'frown':
        pa = skia.Path()
        pa.moveTo(fx - R * 0.16, my + R * 0.1)
        pa.quadTo(fx, my - R * 0.04, fx + R * 0.16, my + R * 0.1)
        c.drawPath(pa, mw)
    elif mouth == 'flat':
        c.drawLine(fx - R * 0.14, my + R * 0.05, fx + R * 0.14, my + R * 0.05, mw)
    if q['kind'] == 'cat':
        for sx in (-1, 1):
            for k in (-1, 0, 1):
                c.drawLine(fx + sx * R * 0.3, ny_ + R * 0.05 + k * R * 0.07, fx + sx * R * 0.95,
                           ny_ - R * 0.02 + k * R * 0.16, stroke(INK, lw * 0.4))
    if q['kind'] == 'dog' and q.get('tongue_out', 0) > 0:
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(fx - R * 0.08, my + R * 0.08, R * 0.2, R * 0.35),
                                          R * 0.1, R * 0.1), fill('#ff6f8a'))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(fx - R * 0.08, my + R * 0.08, R * 0.2, R * 0.35),
                                          R * 0.1, R * 0.1), stroke(INK, lw * 0.5))
    c.restore()
    if q.get('sweat', 0) > 0:
        S.sweat(c, hx + dr * R * 1.1, hy - R * 0.6, s, t, q['sweat'])


# ------------------------------------------------------------------------------------------------- poses
def stand(**kw):
    p = dict(pitch=0.0)
    p.update(kw)
    return p


def sit(**kw):
    p = dict(pitch=48.0, fn1=-8, fn2=-4, ff1=4, ff2=2, bn1=95, bn2=-80, bf1=100, bf2=-85, tail_a=-80,
             tail_curl=150, tail_wave=6, stretch=0.82)
    p.update(kw)
    return p


def loaf(**kw):
    p = dict(pitch=0.0, fn1=80, fn2=88, ff1=82, ff2=88, bn1=-80, bn2=95, bf1=-78, bf2=95, tail_a=-90,
             tail_curl=170, tail_wave=3, squash=0.92)
    p.update(kw)
    return p


def crouch(**kw):
    p = dict(pitch=-6.0, fn1=40, fn2=-50, ff1=36, ff2=-48, bn1=-55, bn2=60, bf1=-52, bf2=58, squash=0.9,
             tail_a=-10, tail_curl=20)
    p.update(kw)
    return p


def scared(**kw):
    p = dict(pitch=0.0, arch=1.0, puff=1.0, fn1=-14, fn2=-4, ff1=-8, ff2=-2, bn1=14, bn2=4, bf1=8, bf2=2,
             tail_a=80, tail_curl=-30, tail_wave=4, expr='scream', ears=1.0)
    p.update(kw)
    return p


def leap(**kw):
    p = dict(pitch=8.0, fn1=75, fn2=80, ff1=68, ff2=74, bn1=-75, bn2=-82, bf1=-70, bf2=-76, stretch=1.15,
             tail_a=-15, tail_curl=10)
    p.update(kw)
    return p
