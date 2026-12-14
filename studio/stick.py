"""Stickman comedy engine v2 (skia).

Limb angles: screen degrees, 0 = pointing down, 90 = right, 180 = up, -90 = left.
'torso', 'head' and 'rot' are clockwise tilts in degrees (positive tips the top to the right).
'l' / 'r' limbs mean the limb drawn on the screen-left / screen-right side.
"""
import bisect
import math
import subprocess

import numpy as np
import skia

W, H, FPS = 1080, 1920, 30
FONTS = ('/root/.claude/skills/synced/a95940af-8934-462a-9c20-43c52aabc0b4_064d4247-8b58-43a2-8ee9-de35ac236e06/'
         'toon2d-shorts/toon2d/fonts/')
F_POP = FONTS + 'Poppins-ExtraBold.ttf'
F_BLACK = '/usr/share/fonts/opentype/inter/Inter-Black.otf'
_TF = {}


def typeface(path):
    if path not in _TF:
        _TF[path] = skia.Typeface.MakeFromFile(path)
    return _TF[path]


def C(h, a=1.0):
    if not isinstance(h, str):
        return h
    h = h.lstrip('#')
    return skia.Color(int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), int(round(255 * clamp(a))))


def clamp(u, a=0.0, b=1.0):
    return a if u < a else (b if u > b else u)


INK = C('#1d1d24')
WHITE = C('#ffffff')


# ------------------------------------------------------------------------------------------------ easing
def lin(u):
    return clamp(u)


def smooth(u):
    u = clamp(u)
    return u * u * (3 - 2 * u)


def io(u):
    u = clamp(u)
    return 4 * u * u * u if u < 0.5 else 1 - (-2 * u + 2) ** 3 / 2


def ein(u):
    return clamp(u) ** 3


def eout(u):
    return 1 - (1 - clamp(u)) ** 3


def qin(u):
    return clamp(u) ** 2


def qout(u):
    return 1 - (1 - clamp(u)) ** 2


def back(u, s=1.9):
    u = clamp(u) - 1
    return u * u * ((s + 1) * u + s) + 1


def anti(u, s=1.7):
    u = clamp(u)
    return u * u * ((s + 1) * u - s)


def elastic(u):
    u = clamp(u)
    if u <= 0 or u >= 1:
        return u
    return 2 ** (-10 * u) * math.sin((u - 0.075) * 2 * math.pi / 0.3) + 1


def bounce(u):
    u = clamp(u)
    n, d = 7.5625, 2.75
    if u < 1 / d:
        return n * u * u
    if u < 2 / d:
        u -= 1.5 / d
        return n * u * u + 0.75
    if u < 2.5 / d:
        u -= 2.25 / d
        return n * u * u + 0.9375
    u -= 2.625 / d
    return n * u * u + 0.984375


def step(u):
    return 1.0 if u >= 1 else 0.0


EASE = dict(lin=lin, smooth=smooth, io=io, ein=ein, eout=eout, qin=qin, qout=qout, back=back, anti=anti,
            elastic=elastic, bounce=bounce, step=step)


def lerp(a, b, u):
    return a + (b - a) * u


def seg(t, t0, t1, fn=lin):
    """Eased 0..1 progress of t across [t0, t1]."""
    return fn((t - t0) / max(1e-9, t1 - t0))


def blend(a, b, u):
    if a is None or b is None or isinstance(a, (bool, str)) or isinstance(b, (bool, str)):
        return b if u >= 1 else a
    if isinstance(a, (int, float)) and isinstance(b, (int, float)):
        return a + (b - a) * u
    if isinstance(a, tuple) and isinstance(b, tuple) and len(a) == len(b):
        return tuple(x + (y - x) * u for x, y in zip(a, b))
    return b if u >= 1 else a


class Track:
    """Keyframes: (t, {params}) or (t, {params}, ease). The ease shapes the move INTO that key.
    Each key only lists what changes; everything else holds."""

    def __init__(self, base, keys=()):
        st = dict(base)
        self.t, self.s, self.e = [], [], []
        for k in sorted(keys, key=lambda k: k[0]):
            st = dict(st)
            st.update(k[1])
            self.t.append(float(k[0]))
            self.s.append(st)
            e = k[2] if len(k) > 2 else 'io'
            self.e.append(EASE[e] if isinstance(e, str) else e)
        if not self.t:
            self.t, self.s, self.e = [0.0], [dict(base)], [io]

    def __call__(self, t):
        ts = self.t
        if t <= ts[0]:
            return dict(self.s[0])
        if t >= ts[-1]:
            return dict(self.s[-1])
        i = bisect.bisect_right(ts, t) - 1
        a, b = self.s[i], self.s[i + 1]
        u = self.e[i + 1]((t - ts[i]) / max(1e-9, ts[i + 1] - ts[i]))
        return {k: blend(a.get(k), v, u) for k, v in b.items()}


# ----------------------------------------------------------------------------------------------- painting
def stroke(col=INK, w=14.0, alpha=None, cap='round'):
    p = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=w, Color=C(col))
    p.setStrokeCap(skia.Paint.kRound_Cap if cap == 'round' else skia.Paint.kButt_Cap)
    p.setStrokeJoin(skia.Paint.kRound_Join)
    if alpha is not None:
        p.setAlphaf(clamp(alpha))
    return p


def fill(col, alpha=None):
    p = skia.Paint(AntiAlias=True, Style=skia.Paint.kFill_Style, Color=C(col))
    if alpha is not None:
        p.setAlphaf(clamp(alpha))
    return p


def path_of(pts, close=False, smooth_k=0.0):
    pa = skia.Path()
    pa.moveTo(*pts[0])
    if smooth_k <= 0 or len(pts) < 3:
        for q in pts[1:]:
            pa.lineTo(*q)
    else:
        n = len(pts)
        rng = range(n) if close else range(n - 1)
        for i in rng:
            p0, p1, p2, p3 = pts[(i - 1) % n if close else max(i - 1, 0)], pts[i], pts[(i + 1) % n], \
                pts[(i + 2) % n if close else min(i + 2, n - 1)]
            c1 = (p1[0] + (p2[0] - p0[0]) * smooth_k, p1[1] + (p2[1] - p0[1]) * smooth_k)
            c2 = (p2[0] - (p3[0] - p1[0]) * smooth_k, p2[1] - (p3[1] - p1[1]) * smooth_k)
            pa.cubicTo(*c1, *c2, *p2)
    if close:
        pa.close()
    return pa


def shape(c, pts, col, lw=7.0, close=True, smooth_k=0.0, ink=INK, alpha=None):
    pa = path_of(pts, close, smooth_k)
    if col is not None:
        c.drawPath(pa, fill(col, alpha))
    if lw:
        c.drawPath(pa, stroke(ink, lw, alpha))


def rrect(c, x, y, w, h, r, col, lw=7.0, ink=INK, alpha=None):
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r)
    if col is not None:
        c.drawRRect(rr, fill(col, alpha))
    if lw:
        c.drawRRect(rr, stroke(ink, lw, alpha))


def oval(c, cx, cy, rx, ry, col, lw=7.0, ink=INK, alpha=None):
    rc = skia.Rect.MakeLTRB(cx - rx, cy - ry, cx + rx, cy + ry)
    if col is not None:
        c.drawOval(rc, fill(col, alpha))
    if lw:
        c.drawOval(rc, stroke(ink, lw, alpha))


def line(c, x0, y0, x1, y1, w=10.0, col=INK, alpha=None):
    c.drawLine(x0, y0, x1, y1, stroke(col, w, alpha))


def text(c, s, x, y, size, col='#ffffff', font=F_POP, outline=0.0, ocol=INK, align='center', alpha=1.0,
         skew=0.0):
    f = skia.Font(typeface(font), size)
    if skew:
        f.setSkewX(skew)
    blob = skia.TextBlob.MakeFromString(s, f)
    w = f.measureText(s)
    x0 = x - w / 2 if align == 'center' else (x - w if align == 'right' else x)
    if outline:
        p = stroke(ocol, outline)
        p.setAlphaf(clamp(alpha))
        c.drawTextBlob(blob, x0, y, p)
    p = fill(col)
    p.setAlphaf(clamp(alpha))
    c.drawTextBlob(blob, x0, y, p)
    return w


def text_w(s, size, font=F_POP):
    return skia.Font(typeface(font), size).measureText(s)


# -------------------------------------------------------------------------------------------------- rig
LEN = dict(torso=165.0, ua=92.0, fa=88.0, th=108.0, sh=104.0, r=58.0, neck=7.0)

BASE = dict(x=540.0, y=1200.0, s=1.0, rot=0.0, pivot='hip', torso=0.0, head=0.0,
            al1=-17.0, al2=-9.0, ar1=17.0, ar2=9.0, ll1=-8.0, ll2=-8.0, lr1=8.0, lr2=8.0,
            ground=None, walk=0.0, walk_amp=0.0, run_amp=0.0,
            hr=None, hr_w=0.0, hl=None, hl_w=0.0, fr=None, fr_w=0.0, fl=None, fl_w=0.0,
            expr='normal', eyes=None, brows=None, mouth=None, look=(0.0, 0.0), facing=0.0, eye_pop=0.0,
            jaw=0.0, blush=0.0, sweat=0.0, tears=0.0,
            hair='boy', hlen=1.0, puff=0.0, wild=0.0, flow=0.0, pony=0.0, bow=True,
            top=None, pants=None, dress=None, shoes=None, back=False, arms_front=False, alpha=1.0, lw=1.0,
            tremble=0.0, shoe_col='#e5243b', curtain=0.0, part=0.0, hair_clip=None, puff_sx=1.0, puff_sy=1.0)


def pose(**kw):
    p = dict(BASE)
    p.update(kw)
    return p


def vdir(a):
    r = math.radians(a)
    return math.sin(r), math.cos(r)


def vang(dx, dy):
    return math.degrees(math.atan2(dx, dy))


def adiff(a, b):
    return (b - a + 180.0) % 360.0 - 180.0


def rot_pt(x, y, cx, cy, deg):
    r = math.radians(deg)
    co, si = math.cos(r), math.sin(r)
    dx, dy = x - cx, y - cy
    return cx + dx * co - dy * si, cy + dx * si + dy * co


def walk_angles(ph, stride=24.0, arm=20.0, knee=26.0):
    """Leg/arm angles of a walk cycle at phase ph (cycles); one cycle = two steps."""
    a = math.sin(2 * math.pi * ph)
    lift_l = max(0.0, math.sin(2 * math.pi * ph + math.pi * 0.5))
    lift_r = max(0.0, -math.sin(2 * math.pi * ph + math.pi * 0.5))
    return dict(ll1=-stride * a - 4, ll2=-stride * a - 4 - knee * lift_l, lr1=stride * a + 4,
                lr2=stride * a + 4 - knee * lift_r,
                al1=arm * a - 10, al2=arm * a - 4, ar1=-arm * a + 10, ar2=-arm * a + 4)


def run_angles(ph):
    a = math.sin(2 * math.pi * ph)
    up_l = max(0.0, a)
    up_r = max(0.0, -a)
    return dict(ll1=-38 * a + 20 * up_l, ll2=-38 * a - 75 * up_l + 10, lr1=38 * a + 20 * up_r,
                lr2=38 * a - 75 * up_r + 10, al1=55 * a - 30, al2=55 * a + 40, ar1=-55 * a + 30, ar2=-55 * a - 40)


def ik(root, tgt, a, b, bend):
    dx, dy = tgt[0] - root[0], tgt[1] - root[1]
    d = math.hypot(dx, dy)
    err = max(0.0, d - (a + b - 0.5))
    d = clamp(d, abs(a - b) + 0.5, a + b - 0.5)
    th = vang(dx, dy)
    al = math.degrees(math.acos(clamp((a * a + d * d - b * b) / (2 * a * d), -1, 1)))
    t1 = th + bend * al
    e = (root[0] + a * vdir(t1)[0], root[1] + a * vdir(t1)[1])
    t2 = vang(tgt[0] - e[0], tgt[1] - e[1])
    return t1, t2, err


def solve(p):
    """World positions of every joint (and the final limb angles)."""
    s = p['s']
    rad_h = LEN['r'] * s
    q = dict(p)
    if q.get('walk_amp', 0) > 0:
        wa = walk_angles(q['walk'])
        for k, v in wa.items():
            q[k] = lerp(q[k], v, q['walk_amp'])
    if q.get('run_amp', 0) > 0:
        ra = run_angles(q['walk'])
        for k, v in ra.items():
            q[k] = lerp(q[k], v, q['run_amp'])
    if q.get('tremble', 0) > 0:
        tt = q.get('_t', 0.0)
        for k, f in (('ll1', 31.0), ('ll2', 37.0), ('lr1', 29.0), ('lr2', 41.0)):
            q[k] += q['tremble'] * math.sin(tt * f * 2 * math.pi / 3.0 + f)
    tq = math.radians(q['torso'])
    ux, uy = math.sin(tq), -math.cos(tq)
    loc = dict(hip=(0.0, 0.0), neck=(ux * LEN['torso'] * s, uy * LEN['torso'] * s),
               sh=(ux * (LEN['torso'] - 12) * s, uy * (LEN['torso'] - 12) * s))
    clothed = q.get('top') or q.get('dress')
    sw = (29.0 if clothed else 0.0) * s
    hw = (13.0 if q.get('pants') else (8.0 if q.get('dress') else 0.0)) * s
    pxv, pyv = math.cos(tq), math.sin(tq)
    shc = (ux * (LEN['torso'] - 16) * s, uy * (LEN['torso'] - 16) * s) if clothed else loc['sh']
    loc['shl'] = (shc[0] - pxv * sw, shc[1] - pyv * sw)
    loc['shr'] = (shc[0] + pxv * sw, shc[1] + pyv * sw)
    loc['hipl'] = (-pxv * hw, -pyv * hw)
    loc['hipr'] = (pxv * hw, pyv * hw)
    hq = math.radians(q['torso'] + q['head'])
    loc['head'] = (loc['neck'][0] + math.sin(hq) * (rad_h + LEN['neck'] * s),
                   loc['neck'][1] - math.cos(hq) * (rad_h + LEN['neck'] * s))
    for side in 'lr':
        d1, d2 = vdir(q['l' + side + '1']), vdir(q['l' + side + '2'])
        hp = loc['hip' + side]
        thl = LEN['th'] * s * q.get('thk', 1.0)
        kn = (hp[0] + d1[0] * thl, hp[1] + d1[1] * thl)
        loc['kn' + side] = kn
        loc['ft' + side] = (kn[0] + d2[0] * LEN['sh'] * s, kn[1] + d2[1] * LEN['sh'] * s)
    pv = q.get('pivot', 'hip')
    if pv == 'mid':
        pvx, pvy = loc['neck'][0] * 0.45, loc['neck'][1] * 0.45
    elif pv == 'head':
        pvx, pvy = loc['head']
    elif pv == 'feet':
        pvx, pvy = (loc['ftl'][0] + loc['ftr'][0]) / 2, (loc['ftl'][1] + loc['ftr'][1]) / 2
    elif isinstance(pv, tuple):
        pvx, pvy = pv
    else:
        pvx, pvy = 0.0, 0.0
    rot = q['rot']
    X, Y = q['x'], q['y']

    def tw(pt):
        rx, ry = rot_pt(pt[0], pt[1], pvx, pvy, rot)
        return rx + X, ry + Y

    j = {k: tw(v) for k, v in loc.items()}
    ang = {}
    # legs: FK (already in j) or IK to foot targets
    for side in 'lr':
        tg, wt = q.get('f' + side), q.get('f' + side + '_w', 0.0)
        w1, w2 = q['l' + side + '1'] - rot, q['l' + side + '2'] - rot
        if tg is not None and wt > 0:
            bend = q.get('l' + side + '_bend', 1 if side == 'r' else -1)
            i1, i2, _ = ik(j['hip' + side], tg, LEN['th'] * s, LEN['sh'] * s, bend)
            w1, w2 = w1 + adiff(w1, i1) * wt, w2 + adiff(w2, i2) * wt
            hp = j['hip' + side]
            kn = (hp[0] + vdir(w1)[0] * LEN['th'] * s, hp[1] + vdir(w1)[1] * LEN['th'] * s)
            j['kn' + side] = kn
            j['ft' + side] = (kn[0] + vdir(w2)[0] * LEN['sh'] * s, kn[1] + vdir(w2)[1] * LEN['sh'] * s)
        ang['l' + side] = (w1, w2)
    # plant on the ground (only when no foot targets)
    g = q.get('ground')
    if g is not None and not (q.get('fl_w', 0) > 0 or q.get('fr_w', 0) > 0):
        low = max(j['ftl'][1], j['ftr'][1]) + foot_drop(q)
        dy = g - low
        j = {k: (v[0], v[1] + dy) for k, v in j.items()}
    # arms: FK or IK to hand targets
    for side in 'lr':
        tg, wt = q.get('h' + side), q.get('h' + side + '_w', 0.0)
        w1, w2 = q['a' + side + '1'] - rot, q['a' + side + '2'] - rot
        if tg is not None and wt > 0:
            sh = j['sh' + side]
            bend = q.get('a' + side + '_bend')
            if bend is None:
                best = None
                for bd in (1, -1):
                    i1, i2, _ = ik(sh, tg, LEN['ua'] * s, LEN['fa'] * s, bd)
                    ex = sh[0] + vdir(i1)[0] * LEN['ua'] * s
                    ey = sh[1] + vdir(i1)[1] * LEN['ua'] * s
                    out = (ex - sh[0]) * (1 if side == 'r' else -1)
                    sc = ey * 0.6 + out
                    if best is None or sc > best[0]:
                        best = (sc, bd)
                bend = best[1]
            i1, i2, err = ik(sh, tg, LEN['ua'] * s, LEN['fa'] * s, bend)
            j['_err_' + side] = (err, 0)
            w1, w2 = w1 + adiff(w1, i1) * wt, w2 + adiff(w2, i2) * wt
        sh = j['sh' + side]
        el = (sh[0] + vdir(w1)[0] * LEN['ua'] * s, sh[1] + vdir(w1)[1] * LEN['ua'] * s)
        j['el' + side] = el
        j['hand' + side] = (el[0] + vdir(w2)[0] * LEN['fa'] * s, el[1] + vdir(w2)[1] * LEN['fa'] * s)
        ang['a' + side] = (w1, w2)
    j['_ang'] = ang
    return j


def foot_drop(p):
    s = p['s']
    if p.get('shoes') == 'heels':
        return 26.0 * s
    if p.get('shoes'):
        return 11.0 * s
    return 7.0 * s * p.get('lw', 1.0)


# ------------------------------------------------------------------------------------------------- faces
EXPR = {
    'normal': ('dot', None, 'flat'), 'smile': ('dot', None, 'smile'), 'happy': ('happy', None, 'open_smile'),
    'grin': ('dot', 'up', 'grin'), 'sleep': ('closed', None, 'o_small'), 'yawn': ('squeeze', None, 'yawn'),
    'shock': ('big', 'up', 'o'), 'scream': ('big', 'up', 'scream'), 'pain': ('squeeze', 'worried', 'teeth'),
    'cry': ('closed', 'worried', 'wail'), 'angry': ('dot', 'angry', 'frown'), 'determined': ('dot', 'angry', 'flat'),
    'confused': ('dot', 'raised', 'side'), 'deadpan': ('half', None, 'flat'), 'dizzy': ('spiral', None, 'wavy'),
    'dead': ('x', None, 'tongue'), 'love': ('heart', None, 'smile'), 'proud': ('happy', None, 'smirk'),
    'panic': ('big', 'worried', 'wavy_open'), 'relief': ('closed', None, 'open_smile'), 'smug': ('half', 'raised', 'smirk'),
    'worried': ('dot', 'worried', 'wavy'), 'strain': ('squeeze', 'angry', 'teeth'), 'gasp': ('big', 'up', 'o'),
    'sad': ('dot', 'worried', 'frown'), 'wink': ('wink', None, 'smile'), 'focus': ('dot', 'angry', 'side'),
    'blank': ('dot', None, 'none'), 'excited': ('big', 'up', 'open_smile'),
}


def _eye(c, x, y, er, kind, look, t, girl, side):
    k = INK
    if kind == 'dot':
        lx, ly = look[0] * er * 0.35, look[1] * er * 0.35
        c.drawOval(skia.Rect.MakeLTRB(x - er * 0.55 + lx, y - er * 0.8 + ly, x + er * 0.55 + lx, y + er * 0.8 + ly), fill(k))
    elif kind in ('big', 'wide'):
        rr = er * (1.55 if kind == 'big' else 1.3)
        c.drawCircle(x, y, rr, fill(WHITE))
        c.drawCircle(x, y, rr, stroke(k, max(3.0, er * 0.3)))
        pr = rr * 0.32
        c.drawCircle(x + look[0] * rr * 0.45, y + look[1] * rr * 0.45, pr, fill(k))
    elif kind == 'closed':
        pa = skia.Path()
        pa.moveTo(x - er * 0.9, y - er * 0.1)
        pa.quadTo(x, y + er * 0.8, x + er * 0.9, y - er * 0.1)
        c.drawPath(pa, stroke(k, er * 0.36))
    elif kind == 'happy':
        pa = skia.Path()
        pa.moveTo(x - er * 0.9, y + er * 0.35)
        pa.quadTo(x, y - er * 0.9, x + er * 0.9, y + er * 0.35)
        c.drawPath(pa, stroke(k, er * 0.36))
    elif kind == 'x':
        w = er * 0.75
        c.drawLine(x - w, y - w, x + w, y + w, stroke(k, er * 0.34))
        c.drawLine(x - w, y + w, x + w, y - w, stroke(k, er * 0.34))
    elif kind == 'squeeze':
        w = er * 0.85
        sx = -1 if side < 0 else 1
        c.drawLine(x - sx * w, y - w * 0.7, x + sx * w * 0.5, y, stroke(k, er * 0.34))
        c.drawLine(x + sx * w * 0.5, y, x - sx * w, y + w * 0.7, stroke(k, er * 0.34))
    elif kind == 'half':
        c.drawLine(x - er * 0.95, y - er * 0.15, x + er * 0.95, y - er * 0.15, stroke(k, er * 0.32))
        c.save()
        cl = skia.Path()
        cl.addRect(skia.Rect.MakeLTRB(x - er * 2, y - er * 0.15, x + er * 2, y + er * 2))
        c.clipPath(cl)
        c.drawOval(skia.Rect.MakeLTRB(x - er * 0.55, y - er * 0.8, x + er * 0.55, y + er * 0.8), fill(k))
        c.restore()
    elif kind == 'spiral':
        pa = skia.Path()
        n = 40
        for i in range(n):
            a = i / n * 4 * math.pi + t * 9
            rr = er * 1.1 * i / n
            px, py = x + math.cos(a) * rr, y + math.sin(a) * rr
            pa.moveTo(px, py) if i == 0 else pa.lineTo(px, py)
        c.drawPath(pa, stroke(k, er * 0.25))
    elif kind == 'heart':
        heart(c, x, y + er * 0.1, er * 1.25, '#ff3d6e', lw=er * 0.2)
    elif kind == 'wink':
        if side < 0:
            _eye(c, x, y, er, 'happy', look, t, girl, side)
            return
        _eye(c, x, y, er, 'dot', look, t, girl, side)
        return
    if girl and kind in ('dot', 'big', 'wide', 'half'):
        rr = er * (1.55 if kind == 'big' else (1.3 if kind == 'wide' else 0.8))
        for i in range(3):
            a = math.radians(-35 - i * 28) if side > 0 else math.radians(-145 + i * 28)
            c.drawLine(x + math.cos(a) * rr, y + math.sin(a) * rr, x + math.cos(a) * (rr + er * 0.7),
                       y + math.sin(a) * (rr + er * 0.7), stroke(k, er * 0.24))


def heart(c, x, y, r, col='#ff3d6e', lw=5.0):
    pa = skia.Path()
    pa.moveTo(x, y + r * 0.9)
    pa.cubicTo(x - r * 1.7, y - r * 0.1, x - r * 0.75, y - r * 1.45, x, y - r * 0.45)
    pa.cubicTo(x + r * 0.75, y - r * 1.45, x + r * 1.7, y - r * 0.1, x, y + r * 0.9)
    pa.close()
    c.drawPath(pa, fill(col))
    if lw:
        c.drawPath(pa, stroke(INK, lw))


def face(c, p, R, t):
    expr = EXPR.get(p.get('expr', 'normal'), EXPR['normal'])
    eyes = p.get('eyes') or expr[0]
    brows = p.get('brows') if p.get('brows') is not None else expr[1]
    mouth = p.get('mouth') or expr[2]
    girl = p.get('hair') in ('girl', 'pony', 'bun')
    fx = p.get('facing', 0.0) * R * 0.2
    ex, ey, er = R * 0.33, -R * 0.06, R * 0.15
    look = p.get('look', (0.0, 0.0))
    lw = max(3.0, R * 0.075)
    bl = p.get('blush', 0.0) + (0.55 if girl else 0.0)
    if bl > 0:
        for sx in (-1, 1):
            c.drawOval(skia.Rect.MakeXYWH(fx + sx * R * 0.52 - R * 0.15, R * 0.2, R * 0.3, R * 0.14),
                       fill('#ff8aa6', min(1.0, bl) * 0.75))
    pop = p.get('eye_pop', 0.0)
    for sx in (-1, 1):
        x, y = fx + sx * ex, ey
        if pop > 0.02:
            ln = R * 1.15 * pop
            px, py = x + sx * ln * 0.55, y - ln + math.sin(t * 40 + sx) * 5 * pop
            pts = []
            n = 10
            for i in range(n + 1):
                u = i / n
                bx, by = lerp(x, px, u), lerp(y, py, u)
                dx, dy = px - x, py - y
                dl = max(1.0, math.hypot(dx, dy))
                off = (0 if i in (0, n) else (7 if i % 2 else -7)) * min(1.0, pop * 1.5)
                pts.append((bx - dy / dl * off, by + dx / dl * off))
            c.drawPath(path_of(pts), stroke(INK, lw * 0.7))
            rr = er * 2.0
            c.drawCircle(px, py, rr, fill(WHITE))
            c.drawCircle(px, py, rr, stroke(INK, lw))
            c.drawCircle(px + look[0] * rr * 0.4, py + look[1] * rr * 0.4, rr * 0.34, fill(INK))
        else:
            _eye(c, x, y, er, eyes, look, t, girl, sx)
    bw = stroke(INK, lw * 1.05)
    by = ey - er * 2.3
    if brows == 'angry':
        for sx in (-1, 1):
            c.drawLine(fx + sx * (ex + er * 1.3), by - er * 0.6, fx + sx * (ex - er * 1.0), by + er * 0.4, bw)
    elif brows == 'worried':
        for sx in (-1, 1):
            c.drawLine(fx + sx * (ex + er * 1.2), by + er * 0.3, fx + sx * (ex - er * 0.9), by - er * 0.6, bw)
    elif brows == 'up':
        for sx in (-1, 1):
            pa = skia.Path()
            pa.moveTo(fx + sx * (ex - er * 1.0), by - er * 0.9)
            pa.quadTo(fx + sx * ex, by - er * 1.8, fx + sx * (ex + er * 1.1), by - er * 0.8)
            c.drawPath(pa, bw)
    elif brows == 'raised':
        c.drawLine(fx - ex - er * 1.1, by + er * 0.1, fx - ex + er * 1.0, by + er * 0.1, bw)
        pa = skia.Path()
        pa.moveTo(fx + ex - er * 1.0, by - er * 0.4)
        pa.quadTo(fx + ex, by - er * 1.6, fx + ex + er * 1.1, by - er * 0.5)
        c.drawPath(pa, bw)
    my = R * 0.44
    jaw = p.get('jaw', 0.0)
    mw = stroke(INK, lw)
    dark, tongue = C('#5b1a24'), C('#ff6f8a')
    if mouth == 'flat':
        c.drawLine(fx - R * 0.13, my, fx + R * 0.13, my, mw)
    elif mouth == 'smile':
        pa = skia.Path()
        pa.moveTo(fx - R * 0.22, my - R * 0.05)
        pa.quadTo(fx, my + R * 0.2, fx + R * 0.22, my - R * 0.05)
        c.drawPath(pa, mw)
    elif mouth == 'smirk':
        pa = skia.Path()
        pa.moveTo(fx - R * 0.18, my + R * 0.04)
        pa.quadTo(fx + R * 0.08, my + R * 0.1, fx + R * 0.24, my - R * 0.1)
        c.drawPath(pa, mw)
    elif mouth in ('open_smile', 'grin'):
        pa = skia.Path()
        wd = R * (0.3 if mouth == 'open_smile' else 0.36)
        pa.moveTo(fx - wd, my - R * 0.1)
        pa.lineTo(fx + wd, my - R * 0.1)
        pa.quadTo(fx + wd * 0.9, my + R * 0.38, fx, my + R * 0.38)
        pa.quadTo(fx - wd * 0.9, my + R * 0.38, fx - wd, my - R * 0.1)
        pa.close()
        c.drawPath(pa, fill(dark if mouth == 'open_smile' else WHITE))
        if mouth == 'open_smile':
            c.save()
            c.clipPath(pa, skia.ClipOp.kIntersect, True)
            c.drawOval(skia.Rect.MakeXYWH(fx - wd * 0.6, my + R * 0.16, wd * 1.2, R * 0.3), fill(tongue))
            c.restore()
        else:
            c.drawLine(fx - wd * 0.9, my + R * 0.1, fx + wd * 0.9, my + R * 0.1, stroke(INK, lw * 0.6))
        c.drawPath(pa, mw)
    elif mouth in ('o', 'o_small'):
        rr = R * (0.13 if mouth == 'o' else 0.07)
        c.drawOval(skia.Rect.MakeXYWH(fx - rr * 0.85, my - rr, rr * 1.7, rr * 2.1), fill(dark))
        c.drawOval(skia.Rect.MakeXYWH(fx - rr * 0.85, my - rr, rr * 1.7, rr * 2.1), mw)
    elif mouth in ('scream', 'yawn', 'wail', 'wavy_open'):
        wd = R * {'scream': 0.3, 'yawn': 0.22, 'wail': 0.26, 'wavy_open': 0.22}[mouth]
        hh = R * {'scream': 0.55, 'yawn': 0.42, 'wail': 0.34, 'wavy_open': 0.3}[mouth] + jaw
        top = my - R * 0.16
        rc = skia.Rect.MakeXYWH(fx - wd, top, wd * 2, hh)
        rr = skia.RRect.MakeRectXY(rc, wd, min(wd, hh / 2))
        c.drawRRect(rr, fill(dark))
        c.save()
        cl = skia.Path()
        cl.addRRect(rr)
        c.clipPath(cl, skia.ClipOp.kIntersect, True)
        c.drawOval(skia.Rect.MakeXYWH(fx - wd * 0.7, top + hh * 0.62, wd * 1.4, hh * 0.6), fill(tongue))
        if mouth == 'scream':
            c.drawRect(skia.Rect.MakeXYWH(fx - wd, top, wd * 2, R * 0.08), fill(WHITE))
        c.restore()
        c.drawRRect(rr, mw)
    elif mouth == 'teeth':
        wd = R * 0.27
        rc = skia.Rect.MakeXYWH(fx - wd, my - R * 0.08, wd * 2, R * 0.2)
        c.drawRRect(skia.RRect.MakeRectXY(rc, R * 0.06, R * 0.06), fill(WHITE))
        c.drawLine(fx - wd, my + R * 0.02, fx + wd, my + R * 0.02, stroke(INK, lw * 0.6))
        for i in (-1, 0, 1):
            c.drawLine(fx + i * wd * 0.45, my - R * 0.08, fx + i * wd * 0.45, my + R * 0.12, stroke(INK, lw * 0.5))
        c.drawRRect(skia.RRect.MakeRectXY(rc, R * 0.06, R * 0.06), mw)
    elif mouth == 'frown':
        pa = skia.Path()
        pa.moveTo(fx - R * 0.2, my + R * 0.08)
        pa.quadTo(fx, my - R * 0.12, fx + R * 0.2, my + R * 0.08)
        c.drawPath(pa, mw)
    elif mouth in ('wavy', 'side'):
        pts = []
        n = 8
        for i in range(n + 1):
            u = i / n
            pts.append((fx - R * 0.2 + R * 0.4 * u + (R * 0.08 if mouth == 'side' else 0),
                        my + (R * 0.04 * (1 if i % 2 else -1) if mouth == 'wavy' else -R * 0.08 * u)))
        c.drawPath(path_of(pts), mw)
    elif mouth == 'tongue':
        c.drawLine(fx - R * 0.16, my, fx + R * 0.16, my, mw)
        rc = skia.Rect.MakeXYWH(fx + R * 0.0, my - R * 0.02, R * 0.16, R * 0.2)
        c.drawRRect(skia.RRect.MakeRectXY(rc, R * 0.08, R * 0.08), fill(tongue))
        c.drawRRect(skia.RRect.MakeRectXY(rc, R * 0.08, R * 0.08), stroke(INK, lw * 0.7))
    if p.get('tears', 0) > 0:
        for sx in (-1, 1):
            for i in range(4):
                yy = ey + er + ((t * 300 + i * 45) % 180)
                xx = fx + sx * (ex + er * 0.4) + sx * (yy - ey) * 0.25
                c.drawCircle(xx, yy, er * 0.45, fill('#4fb3ff', p['tears']))


# ------------------------------------------------------------------------------------------------- hair
def _clip_head(c, R):
    cl = skia.Path()
    cl.addCircle(0, 0, R - 0.5)
    c.clipPath(cl, skia.ClipOp.kIntersect, True)


def hair_back(c, p, R, t, ground_local=None):
    """Long hair behind the head (local head frame: origin = head centre, y down along the head)."""
    style = p.get('hair')
    hc = C(p.get('hair_col', '#1d1d24'))
    if style == 'girl':
        ln = R * (1.85 + 1.25 * (p.get('hlen', 1.0) - 1.0))
        fl = p.get('flow', 0.0) * R
        wild = p.get('wild', 0.0)
        puff = p.get('puff', 0.0)
        if puff > 0.01:
            # dandelion: a big fluffy ball of hair
            rr = R * (1.08 + 2.1 * puff)
            c.save()
            c.scale(p.get('puff_sx', 1.0), p.get('puff_sy', 1.0))
            n = 26
            pts = []
            for i in range(n):
                a = 2 * math.pi * i / n
                k = 1.0 + 0.09 * math.sin(i * 2.7 + t * 3) * puff
                pts.append((math.cos(a) * rr * k, math.sin(a) * rr * k - R * 0.25 * puff))
            pa = path_of(pts, True, 0.18)
            c.drawPath(pa, fill(hc))
            for i in range(n):
                a = 2 * math.pi * (i + 0.5) / n
                x0, y0 = math.cos(a) * rr * 0.97, math.sin(a) * rr * 0.97 - R * 0.25 * puff
                c.drawLine(x0, y0, x0 + math.cos(a) * R * 0.25 * puff, y0 + math.sin(a) * R * 0.25 * puff,
                           stroke(hc, R * 0.07))
            c.restore()
            if puff > 0.98:
                return
            # blend the long hair out as the puff grows
        bottom = ln
        pile = 0.0
        if ground_local is not None and bottom > ground_local:
            pile = bottom - ground_local
            bottom = ground_local
        sway = fl
        pts = [(-R * 1.0, -R * 0.15)]
        pts.append((-R * 1.28 + sway * 0.2, R * 0.5))
        pts.append((-R * 1.2 + sway * 0.6, bottom * 0.75))
        nz = 7
        for i in range(nz + 1):
            u = i / nz
            xx = lerp(-R * 1.05, R * 1.05, u) + sway
            yy = bottom + (R * 0.16 if i % 2 else 0.0) * (1 - wild) + wild * R * 0.45 * math.sin(i * 2.3 + t * 11)
            pts.append((xx, yy))
        pts.append((R * 1.2 + sway * 0.6, bottom * 0.75))
        pts.append((R * 1.28 + sway * 0.2, R * 0.5))
        pts.append((R * 1.0, -R * 0.15))
        pa = path_of(pts, False, 0.12)
        pa.arcTo(skia.Rect.MakeLTRB(-R * 1.06, -R * 1.1, R * 1.06, R * 1.02), 0, -180, False)
        pa.close()
        if puff > 0.01:
            c.saveLayerAlpha(None, int(255 * (1 - puff)))
        c.drawPath(pa, fill(hc))
        if wild > 0:
            for i in range(9):
                a = math.radians(-160 + i * 20)
                x0, y0 = math.cos(a) * R * 1.05, math.sin(a) * R * 1.05
                ln2 = R * (0.35 + 0.25 * math.sin(i * 1.7 + t * 25)) * wild
                c.drawLine(x0, y0, x0 + math.cos(a) * ln2, y0 + math.sin(a) * ln2, stroke(hc, R * 0.14))
        if puff > 0.01:
            c.restore()
    elif style == 'pony':
        sw = p.get('pony', 0.0)
        c.save()
        c.rotate(sw)
        pa = skia.Path()
        pa.moveTo(R * 0.55, -R * 0.85)
        pa.cubicTo(R * 1.6, -R * 1.2, R * 1.9, -R * 0.1, R * 1.55, R * 0.9)
        pa.cubicTo(R * 1.45, R * 0.3, R * 1.2, -R * 0.4, R * 0.75, -R * 0.45)
        pa.close()
        c.drawPath(pa, fill(hc))
        c.restore()
    elif style == 'bun':
        c.drawCircle(0, -R * 1.08, R * 0.42, fill(hc))


def hair_front(c, p, R, t):
    style = p.get('hair')
    hc = C(p.get('hair_col', '#1d1d24'))
    back_view = p.get('back', False)
    if style == 'boy':
        c.save()
        if back_view:
            c.save()
            _clip_head(c, R)
            c.drawRect(skia.Rect.MakeLTRB(-R * 1.2, -R * 1.2, R * 1.2, -R * 0.05), fill(hc))
            c.restore()
        sp = p.get('wild', 0.0)
        for i, a in enumerate((-58, -32, -8, 16)):
            ang = math.radians(a - 90)
            ln = R * (0.42 + 0.6 * sp) + (math.sin(t * 40 + i) * R * 0.05 if sp > 0.1 else 0)
            bx, by = math.cos(ang) * R * 0.9, math.sin(ang) * R * 0.9
            perp = (-math.sin(ang), math.cos(ang))
            tipx, tipy = bx + math.cos(ang + 0.25) * ln, by + math.sin(ang + 0.25) * ln
            pa = skia.Path()
            pa.moveTo(bx + perp[0] * R * 0.17, by + perp[1] * R * 0.17)
            pa.lineTo(tipx, tipy)
            pa.lineTo(bx - perp[0] * R * 0.17, by - perp[1] * R * 0.17)
            pa.close()
            c.drawPath(pa, fill(hc))
        c.restore()
        return
    if style in ('girl', 'pony', 'bun'):
        if back_view and style == 'girl':
            return
        c.save()
        _clip_head(c, R)
        if back_view:
            c.drawRect(skia.Rect.MakeLTRB(-R * 1.2, -R * 1.2, R * 1.2, R * 1.2), fill(hc))
        else:
            pa = skia.Path()
            pa.moveTo(-R * 1.2, -R * 1.3)
            pa.lineTo(R * 1.2, -R * 1.3)
            if style == 'girl':
                pa.lineTo(R * 1.2, -R * 0.2)
                nb = 9
                for i in range(nb, -1, -1):
                    xx = lerp(-R * 1.05, R * 1.05, i / nb)
                    yy = -R * (0.36 if i % 2 else 0.52) + (R * 0.25 if i in (0, nb) else 0)
                    pa.lineTo(xx, yy)
                pa.lineTo(-R * 1.2, -R * 0.2)
            else:
                pa.lineTo(R * 1.2, -R * 0.35)
                pa.quadTo(R * 0.2, -R * 0.75, -R * 0.35, -R * 0.42)
                pa.quadTo(-R * 0.8, -R * 0.2, -R * 1.2, -R * 0.1)
            pa.close()
            c.drawPath(pa, fill(hc))
        c.restore()
    if style == 'girl' and p.get('curtain', 0) > 0.01 and not back_view:
        cu, pt = p['curtain'], p.get('part', 0.0)
        for sx in (-1, 1):
            inner = sx * (R * 0.06 + pt * R * 0.62)
            pts = [(sx * R * 1.08, -R * 0.2), (sx * R * 1.12, R * 0.6 * cu + R * 0.2), (sx * R * 0.9, R * 1.75 * cu),
                   (inner + sx * R * 0.1, R * 1.85 * cu), (inner, R * 1.2 * cu), (inner * 0.6, -R * 0.4)]
            pa = path_of(pts, False, 0.15)
            pa.arcTo(skia.Rect.MakeLTRB(-R * 1.08, -R * 1.1, R * 1.08, R * 1.06), -90 if sx > 0 else -90,
                     90 if sx > 0 else -90, False)
            pa.close()
            c.drawPath(pa, fill(hc))
    if style == 'girl' and p.get('bow', True):
        side = -1 if back_view else 1
        bx, by = side * R * 0.5, -R * 0.92
        if p.get('puff', 0) > 0.01:
            by -= R * 1.9 * p['puff']
            bx *= 1 - 0.6 * p['puff']
        bow(c, bx, by, R * 0.5)
    if style == 'pony':
        c.drawCircle(R * 0.62, -R * 0.72, R * 0.13, fill('#a55cff'))
        c.drawCircle(R * 0.62, -R * 0.72, R * 0.13, stroke(INK, R * 0.05))


def hair_back_view(c, p, R, t):
    """Girl hair seen from behind: covers the head and hangs down the back."""
    hc = C(p.get('hair_col', '#1d1d24'))
    ln = R * (1.85 + 1.25 * (p.get('hlen', 1.0) - 1.0))
    sway = p.get('flow', 0.0) * R
    pts = [(-R * 1.04, 0.0), (-R * 1.12 + sway * 0.2, R * 0.6), (-R * 1.0 + sway * 0.6, ln * 0.8)]
    nz = 7
    for i in range(nz + 1):
        u = i / nz
        pts.append((lerp(-R * 0.95, R * 0.95, u) + sway, ln + (R * 0.14 if i % 2 else 0)))
    pts += [(R * 1.0 + sway * 0.6, ln * 0.8), (R * 1.12 + sway * 0.2, R * 0.6), (R * 1.04, 0.0)]
    pa = path_of(pts, False, 0.12)
    pa.arcTo(skia.Rect.MakeLTRB(-R * 1.05, -R * 1.07, R * 1.05, R * 1.03), 0, -180, False)
    pa.close()
    c.drawPath(pa, fill(hc))


def hair_pile(c, x, ground, R, pile, t, p):
    hc = C(p.get('hair_col', '#1d1d24'))
    w = R * 1.3 + pile * 0.8
    h = min(R * 3.6, pile * 0.55 + R * 0.25)
    a = 1.0 - clamp(p.get('puff', 0.0))
    if a <= 0.01:
        return
    n = 9
    pts = [(x - w, ground + 4)]
    for i in range(n + 1):
        u = i / n
        bump = math.sin(u * math.pi) * h * (1.0 + 0.08 * math.sin(i * 2.1 + t * 6 * p.get('wild', 0.0)))
        pts.append((x - w * 0.9 + w * 1.8 * u, ground - bump - (R * 0.12 if i % 2 else 0)))
    pts.append((x + w, ground + 4))
    pa = path_of(pts, True, 0.16)
    if a < 0.99:
        c.saveLayerAlpha(None, int(255 * a))
    c.drawPath(pa, fill(hc))
    for i in range(5):
        u = (i + 0.5) / 5
        bx = x - w * 0.7 + w * 1.4 * u
        by = ground - math.sin(u * math.pi) * h * 0.7
        c.drawLine(bx - R * 0.3, by + R * 0.12, bx + R * 0.2, by - R * 0.14, stroke('#5a5a6e', R * 0.08))
        c.drawLine(bx - R * 0.1, by + R * 0.3, bx + R * 0.35, by + R * 0.05, stroke('#5a5a6e', R * 0.07))
    if a < 0.99:
        c.restore()


def bow(c, x, y, r, col='#ff4f9a'):
    for sx in (-1, 1):
        pts = [(x, y), (x + sx * r, y - r * 0.62), (x + sx * r * 1.05, y + r * 0.6)]
        shape(c, pts, col, lw=r * 0.12)
    c.drawCircle(x, y, r * 0.3, fill(col))
    c.drawCircle(x, y, r * 0.3, stroke(INK, r * 0.12))


# ----------------------------------------------------------------------------------------------- figure
def _poly(c, pts, paint):
    c.drawPath(path_of(pts), paint)


def figure(c, p, t=0.0, j=None):
    """Draw a stick figure; returns the solved joints."""
    p = dict(p)
    p['_t'] = t
    if j is None:
        j = solve(p)
    s = p['s']
    lw = 14.0 * s * p.get('lw', 1.0)
    if p.get('only_arms'):
        top_ = p.get('top') or p.get('dress')
        for side in 'lr':
            sh = j['sh' + side]
            if top_:
                e = (lerp(sh[0], j['el' + side][0], 0.5), lerp(sh[1], j['el' + side][1], 0.5))
                c.drawLine(*sh, *e, stroke(INK, lw * 1.75 + 7))
            _poly(c, [sh, j['el' + side], j['hand' + side]], stroke(INK, lw))
            if top_:
                c.drawLine(*sh, *e, stroke(top_, lw * 1.75))
            c.drawCircle(*j['hand' + side], lw * 0.78, fill(INK))
        return j
    R = LEN['r'] * s
    al = p.get('alpha', 1.0)
    if al < 0.999:
        c.saveLayerAlpha(None, int(255 * clamp(al)))
    backv = p.get('back', False)
    hx, hy = j['head']
    tilt = p['torso'] + p['head'] + p['rot']
    ink = stroke(INK, lw)
    gl = p.get('_ground_local')
    # 1 hair behind
    if not backv and p.get('hair') in ('girl', 'pony', 'bun'):
        c.save()
        c.translate(hx, hy)
        c.rotate(tilt)
        gloc = None
        if p.get('hair_floor') is not None:
            gloc = (p['hair_floor'] - hy) / max(0.2, math.cos(math.radians(tilt)))
        hair_back(c, p, R, t, gloc)
        c.restore()
    # 2 legs
    pants = p.get('pants')
    tl = math.radians(p['torso'] + p['rot'])
    ux, uy = math.sin(tl), -math.cos(tl)
    pxv, pyv = math.cos(tl), math.sin(tl)
    hipx, hipy = j['hip']
    for side in 'lr':
        pts = [j['hip' + side], j['kn' + side], j['ft' + side]]
        if pants:
            _poly(c, pts, stroke(INK, lw * 2.3 + 7))
        else:
            _poly(c, pts, ink)
    if pants:
        hw = 13.0 * s + lw * 1.15
        wb = [(hipx - pxv * hw + ux * 30 * s, hipy - pyv * hw + uy * 30 * s),
              (hipx + pxv * hw + ux * 30 * s, hipy + pyv * hw + uy * 30 * s),
              (hipx + pxv * hw, hipy + pyv * hw), (hipx - pxv * hw, hipy - pyv * hw)]
        shape(c, wb, pants, lw=7)
        for side in 'lr':
            _poly(c, [j['hip' + side], j['kn' + side], j['ft' + side]], stroke(pants, lw * 2.3))
        shape(c, wb, pants, lw=0)
    for side in 'lr':
        shoe(c, p, j, side, lw)
    # 3 dress
    dress = p.get('dress')
    if dress:
        wt, wb, up, dn = 26 * s, 74 * s, 34 * s, 74 * s
        pts = [(hipx + ux * up - pxv * wt, hipy + uy * up - pyv * wt), (hipx + ux * up + pxv * wt, hipy + uy * up + pyv * wt),
               (hipx - ux * dn + pxv * wb, hipy - uy * dn + pyv * wb), (hipx - ux * dn - pxv * wb, hipy - uy * dn - pyv * wb)]
        shape(c, pts, dress, lw=6 * s, smooth_k=0.0)
    # 4 torso
    top = p.get('top') or dress
    if top:
        c.drawLine(*j['neck'], *((j['shl'][0] + j['shr'][0]) / 2, (j['shl'][1] + j['shr'][1]) / 2), ink)
        wl = 0.86 if not dress else 0.9
        sw = 29.0 * s
        bot = 6 * s if not dress else 34 * s
        pts = [(j['shl'][0] - pxv * 6 * s + ux * 6 * s, j['shl'][1] - pyv * 6 * s + uy * 6 * s),
               (j['shr'][0] + pxv * 6 * s + ux * 6 * s, j['shr'][1] + pyv * 6 * s + uy * 6 * s),
               (hipx + pxv * sw * wl + ux * bot, hipy + pyv * sw * wl + uy * bot),
               (hipx - pxv * sw * wl + ux * bot, hipy - pyv * sw * wl + uy * bot)]
        shape(c, pts, top, lw=7, smooth_k=0.0)
    else:
        c.drawLine(*j['hip'], *j['neck'], ink)

    def arms():
        for side in 'lr':
            sh = j['sh' + side]
            pts = [sh, j['el' + side], j['hand' + side]]
            if top:
                e = (lerp(sh[0], j['el' + side][0], 0.5), lerp(sh[1], j['el' + side][1], 0.5))
                c.drawLine(*sh, *e, stroke(INK, lw * 1.75 + 7))
            _poly(c, pts, ink)
            if top:
                c.drawLine(*sh, *e, stroke(top, lw * 1.75))
            c.drawCircle(*j['hand' + side], lw * 0.78, fill(INK))

    if not p.get('arms_front'):
        arms()
    # 6 head
    c.save()
    c.translate(hx, hy)
    c.rotate(tilt)
    c.drawCircle(0, 0, R, fill(WHITE))
    if backv and p.get('hair') == 'girl':
        hair_back_view(c, p, R, t)
    c.drawCircle(0, 0, R, stroke(INK, lw * 0.78))
    if backv and p.get('hair') == 'girl':
        hair_back_view(c, p, R, t)
    if not backv:
        face(c, p, R, t)
    hair_front(c, p, R, t)
    c.restore()
    if p.get('arms_front'):
        arms()
    if p.get('hair') == 'girl' and p.get('hair_floor') is not None and not backv:
        ln = R * (1.85 + 1.25 * (p.get('hlen', 1.0) - 1.0))
        pile = hy + ln - p['hair_floor']
        if pile > 0:
            hair_pile(c, hx + p.get('flow', 0.0) * R, p['hair_floor'], R, pile, t, p)
    if p.get('sweat', 0) > 0:
        sweat(c, hx + R * 1.05, hy - R * 0.5, s, t, p['sweat'])
    if al < 0.999:
        c.restore()
    return j


def head_only(c, p, x, y, tilt=0.0, t=0.0):
    """Just the head (hair, face) at (x, y), rotated by tilt (clockwise degrees)."""
    s = p['s']
    R = LEN['r'] * s
    lw = 14.0 * s * p.get('lw', 1.0)
    c.save()
    c.translate(x, y)
    c.rotate(tilt)
    if p.get('hair') in ('girl', 'pony', 'bun'):
        hair_back(c, p, R, t, None)
    c.drawCircle(0, 0, R, fill(WHITE))
    c.drawCircle(0, 0, R, stroke(INK, lw * 0.78))
    face(c, p, R, t)
    hair_front(c, p, R, t)
    c.restore()


def shoe(c, p, j, side, lw):
    kind = p.get('shoes')
    if not kind:
        return
    s = p['s']
    fx, fy = j['ft' + side]
    fac = p.get('facing', 0.0)
    d = (1 if fac > 0.3 else -1) if abs(fac) > 0.3 else (1 if side == 'r' else -1)
    a = j['_ang']['l' + side][1]
    c.save()
    c.translate(fx, fy)
    c.rotate(-a)
    if kind == 'heels':
        col = p.get('shoe_col', '#e5243b')
        pts = [(-d * 9 * s, -6 * s), (d * 8 * s, -4 * s), (d * 36 * s, 18 * s), (d * 36 * s, 26 * s),
               (d * 14 * s, 26 * s), (-d * 2 * s, 12 * s), (-d * 9 * s, 12 * s)]
        shape(c, pts, col, lw=4 * s)
        c.drawLine(-d * 7 * s, 10 * s, -d * 7 * s, 26 * s, stroke(INK, 5 * s))
        c.drawLine(-d * 7 * s, 10 * s, -d * 7 * s, 25 * s, stroke(col, 2.5 * s))
    else:
        rrect(c, -d * 12 * s if d > 0 else -26 * s, -2 * s, 38 * s, 14 * s, 7 * s, '#ffffff' if kind == 'sneakers' else '#33333d', lw=4 * s)
    c.restore()


def hands_on_top(c, p, j, sides='lr'):
    lw = 14.0 * p['s'] * p.get('lw', 1.0)
    for side in sides:
        c.drawCircle(*j['hand' + side], lw * 0.78, fill(INK))


# ------------------------------------------------------------------------------------------------ effects
def sweat(c, x, y, s=1.0, t=0.0, a=1.0):
    yy = y + (t * 140) % 50
    pa = skia.Path()
    pa.moveTo(x, yy - 24 * s)
    pa.cubicTo(x + 17 * s, yy, x + 13 * s, yy + 15 * s, x, yy + 15 * s)
    pa.cubicTo(x - 13 * s, yy + 15 * s, x - 17 * s, yy, x, yy - 24 * s)
    c.drawPath(pa, fill('#7cc8ff', a))
    c.drawPath(pa, stroke(INK, 3.5 * s, a))


def burst(c, x, y, r, col='#ffd23f', n=11, lw=7.0, rot=0.0, inner=0.55):
    pts = []
    for k in range(2 * n):
        a = math.pi * k / n + math.radians(rot)
        rr = r if k % 2 == 0 else r * inner
        pts.append((x + math.cos(a) * rr, y + math.sin(a) * rr))
    shape(c, pts, col, lw=lw)


def puff(c, x, y, r, u, col='#e9e6ef', n=7, seed=1):
    """Dust cloud expanding with u (0..1)."""
    if u <= 0 or u >= 1:
        return
    rng = np.random.default_rng(seed)
    a = (1 - u) ** 1.2
    for k in range(n):
        ang = 2 * math.pi * k / n + rng.uniform(-0.3, 0.3)
        d = r * (0.3 + 1.1 * eout(u)) * rng.uniform(0.7, 1.1)
        rr = r * (0.35 + 0.35 * eout(u)) * rng.uniform(0.7, 1.2)
        cx, cy = x + math.cos(ang) * d, y + math.sin(ang) * d * 0.5 - r * 0.25 * u
        c.drawCircle(cx, cy, rr, fill(col, a))
        c.drawCircle(cx, cy, rr, stroke('#b9b4c4', 4, a))


def speed_lines(c, x0, y0, x1, y1, n=5, spread=100, col='#8f97a3', alpha=0.75, w=6.0):
    dx, dy = x1 - x0, y1 - y0
    dl = max(1.0, math.hypot(dx, dy))
    px, py = -dy / dl, dx / dl
    for k in range(n):
        o = -spread / 2 + spread * k / max(1, n - 1)
        sh = 0.15 * dl * ((k * 37) % 5) / 5
        c.drawLine(x0 + px * o + dx / dl * sh, y0 + py * o + dy / dl * sh, x1 + px * o, y1 + py * o,
                   stroke(col, w, alpha))


def stars_ring(c, x, y, rx, t, n=4, size=20):
    for k in range(n):
        a = t * 6 + k * 2 * math.pi / n
        burst(c, x + math.cos(a) * rx, y + math.sin(a) * rx * 0.32, size, '#ffd23f', 5, 4, rot=t * 200)


def sparkle(c, x, y, r, col='#ffffff', a=1.0):
    pa = skia.Path()
    pa.moveTo(x, y - r)
    pa.quadTo(x, y, x + r, y)
    pa.quadTo(x, y, x, y + r)
    pa.quadTo(x, y, x - r, y)
    pa.quadTo(x, y, x, y - r)
    pa.close()
    c.drawPath(pa, fill(col, a))
    c.drawPath(pa, stroke(INK, max(2.0, r * 0.12), a))


def ring(c, x, y, r, u, col='#ffffff', w=10.0):
    if 0 < u < 1:
        c.drawCircle(x, y, r * eout(u), stroke(col, w * (1 - u), 1 - u))


def icon(c, kind, x, y, s=1.0, t=0.0, a=1.0):
    bob = math.sin(t * 9) * 6 * s
    if kind in ('?', '!', '?!', '!!', '???'):
        col = '#ffd23f' if '?' in kind else '#ff4040'
        text(c, kind, x, y + bob, 120 * s, col, outline=12 * s, alpha=a)
    elif kind == 'vein':
        for k in range(4):
            ang = math.radians(45 + 90 * k)
            c.drawLine(x + math.cos(ang) * 8 * s, y + math.sin(ang) * 8 * s, x + math.cos(ang) * 26 * s,
                       y + math.sin(ang) * 26 * s, stroke('#ff2d2d', 9 * s, a))
    elif kind == 'heart':
        heart(c, x, y + bob, 30 * s)


def ghost(c, p, t, rise=0.0, alpha=0.55):
    """The soul leaving the body: a pale copy of the figure floating up with a wavy tail."""
    q = dict(p)
    q.update(y=p['y'] - rise, rot=0.0, torso=0.0, head=math.sin(t * 3) * 8, expr='dead', eye_pop=0.0, jaw=0.0,
             al1=-115 + math.sin(t * 5) * 10, al2=-150, ar1=115 + math.sin(t * 5 + 1) * 10, ar2=150,
             ll1=-6, ll2=-6 + math.sin(t * 7) * 12, lr1=6, lr2=6 - math.sin(t * 7) * 12, back=False, ground=None,
             hr_w=0, hl_w=0, fr_w=0, fl_w=0, walk_amp=0, run_amp=0, tremble=0, alpha=alpha, pants=None, top=None,
             dress=None, shoes=None, sweat=0, tears=0, puff=0.0, hlen=1.0, wild=0.0)
    figure(c, q, t)


def debris(c, x, y, t, n=8, spread=160, g=2600.0, seed=3, col='#efe7d8', size=16):
    """Chunks falling from (x, y) since t=0."""
    if t <= 0:
        return
    rng = np.random.default_rng(seed)
    for k in range(n):
        vx = rng.uniform(-1, 1) * spread
        vy = rng.uniform(-260, 60)
        px, py = x + vx * t, y + vy * t + 0.5 * g * t * t
        rr = size * rng.uniform(0.6, 1.3)
        ang = t * rng.uniform(-400, 400)
        c.save()
        c.translate(px, py)
        c.rotate(ang)
        shape(c, [(-rr, -rr * 0.6), (rr * 0.8, -rr * 0.8), (rr, rr * 0.5), (-rr * 0.6, rr * 0.8)], col, lw=4)
        c.restore()


# ------------------------------------------------------------------------------------------------- camera
class Cam:
    def __init__(self, keys=(), shakes=(), base=None):
        b = dict(zoom=1.0, cx=W / 2, cy=H / 2, rot=0.0)
        if base:
            b.update(base)
        self.tr = Track(b, keys)
        self.shakes = list(shakes)

    def offset(self, t):
        dx = dy = 0.0
        for t0, amp, dur in self.shakes:
            if t0 <= t < t0 + dur:
                d = amp * (1 - (t - t0) / dur) ** 2
                dx += d * (math.sin(t * 71.0 + t0 * 13) + 0.5 * math.sin(t * 117.0))
                dy += d * (math.cos(t * 63.0 + t0 * 7) + 0.5 * math.sin(t * 97.0 + 1))
        return dx, dy

    def apply(self, c, t):
        k = self.tr(t)
        dx, dy = self.offset(t)
        c.translate(W / 2 + dx, H / 2 + dy)
        if k.get('rot'):
            c.rotate(k['rot'])
        c.scale(k['zoom'], k['zoom'])
        c.translate(-k['cx'], -k['cy'])
        return k


# ------------------------------------------------------------------------------------------------- output
class Writer:
    def __init__(self, path, ffmpeg, crf=17):
        self.p = subprocess.Popen([ffmpeg, '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s',
                                   '%dx%d' % (W, H), '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset',
                                   'veryfast', '-crf', str(crf), '-pix_fmt', 'yuv420p', path],
                                  stdin=subprocess.PIPE)
        self.surface = skia.Surface(W, H)

    def frame(self, draw, t):
        c = self.surface.getCanvas()
        c.save()
        draw(c, t)
        c.restore()
        self.p.stdin.write(self.surface.makeImageSnapshot().toarray().tobytes())

    def close(self):
        self.p.stdin.close()
        self.p.wait()


def still(draw, t, path, scale=1.0):
    s = skia.Surface(W, H)
    c = s.getCanvas()
    c.save()
    draw(c, t)
    c.restore()
    img = s.makeImageSnapshot()
    if scale != 1.0:
        img = img.resize(int(W * scale), int(H * scale))
    img.save(path, skia.kPNG)
