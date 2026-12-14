"""IF I WERE A GIRL - stickman comedy with an English voice-over. Every shot is keyed to the narration's word times."""
import json
import math

import numpy as np
import skia

import kit as K
import stick as S
from stick import (C, INK, WHITE, Cam, Track, back, clamp, eout, ein, elastic, figure, fill, io, lerp, lin, pose,
                   qin, qout, seg, smooth, stroke)

WD = json.load(open('/home/claude/stick/vo/words_final.json'))
TOTAL = 72.66


def ws(i):
    return WD[i]['s']


def we(i):
    return WD[i]['e']


HERO_PJ = dict(hair='girl', top='#a9d6ff', pants='#86aee8')
HERO = dict(hair='girl', top='#ff8fb8', pants='#4a78c9')
BOY_PJ = dict(hair='boy', top='#a9d6ff', pants='#86aee8')
JESS = dict(hair='pony', hair_col='#6b3e26', dress='#8e5cf0', shoes='heels', shoe_col='#2b2b33')
MOM = dict(hair='bun', hair_col='#3b2a20', dress='#57b27c')

SHOTS = []
EVENTS = []          # (t, sound, gain_db)


def shot(t0, t1):
    def deco(fn):
        SHOTS.append((t0, t1, fn))
        return fn
    return deco


def sfx(t, name, g=0.0):
    EVENTS.append((t, name, g))


def P(**kw):
    return pose(**kw)


def joints_of(p):
    return S.solve(p)


# ------------------------------------------------------------------------------------------------ helpers
def poof(c, x, y, r, u, col='#ffb3d1', seed=2):
    """Magic poof cloud (u 0..1)."""
    if not 0 < u < 1:
        return
    rng = np.random.default_rng(seed)
    a = 1.0 if u < 0.55 else 1 - (u - 0.55) / 0.45
    for k in range(9):
        ang = 2 * math.pi * k / 9 + rng.uniform(-0.2, 0.2)
        d = r * 0.55 * eout(min(1, u * 2.2)) * rng.uniform(0.7, 1.1)
        rr = r * (0.3 + 0.32 * eout(min(1, u * 2))) * rng.uniform(0.8, 1.15)
        cx, cy = x + math.cos(ang) * d, y + math.sin(ang) * d * 0.8
        c.drawCircle(cx, cy, rr, fill(col, a))
        c.drawCircle(cx, cy, rr, stroke('#e07aa8', 5, a))
    c.drawCircle(x, y, r * 0.5 * eout(min(1, u * 2)), fill(col, a))
    for k in range(6):
        ang = 2 * math.pi * k / 6 + u * 2
        S.sparkle(c, x + math.cos(ang) * r * 1.1 * eout(u), y + math.sin(ang) * r * 0.9 * eout(u), 16, '#ffffff', a)


def zzz(c, x, y, t, a=1.0):
    for k in range(3):
        u = (t * 0.7 + k / 3) % 1.0
        S.text(c, 'z', x + u * 60 + k * 6, y - u * 140, 40 + 40 * u, '#7d8cff', outline=7, alpha=a * (1 - u) * min(1, u * 5))


def hand_strand(c, head, hand, R, col='#1d1d24'):
    """A lock of hair pulled from the side of the head to the hand."""
    hx, hy = head
    sx = 1 if hand[0] > hx else -1
    root = (hx + sx * R * 0.95, hy + R * 0.2)
    pa = skia.Path()
    pa.moveTo(*root)
    pa.quadTo((root[0] + hand[0]) / 2, max(root[1], hand[1]) + R * 0.35, hand[0], hand[1])
    c.drawPath(pa, stroke(col, R * 0.34))


def reflect(c, g, axis, draw_fn):
    """Draw draw_fn mirrored about x = axis, clipped to the glass rect g."""
    c.save()
    cl = skia.Path()
    cl.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(*g), 28, 28))
    c.clipPath(cl, skia.ClipOp.kIntersect, True)
    c.translate(2 * axis, 0)
    c.scale(-1, 1)
    draw_fn(c)
    c.restore()


def shadow(c, x, y, w, a=0.16):
    c.drawOval(skia.Rect.MakeLTRB(x - w, y - w * 0.12, x + w, y + w * 0.12), fill('#000000', a))


# --------------------------------------------------------------------------------------------- bedroom
GROUND = 1600
FLOOR_Y = 1560
CEIL = 330
HOLE = (560, 262)
MIRROR = (720, 840, 280, 660)
AXIS = 720


def mirror_crack(c, g, u):
    x, y, w, h = g
    cx, cy = x + w * 0.42, y + h * 0.3
    c.save()
    cl = skia.Path()
    cl.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(*g), 28, 28))
    c.clipPath(cl, skia.ClipOp.kIntersect, True)
    for k, (a, ln) in enumerate(((-150, 0.5), (-100, 0.35), (-40, 0.45), (10, 0.6), (70, 0.75), (120, 0.55),
                                 (170, 0.4), (-70, 0.3))):
        r = math.radians(a)
        L = ln * h * 0.55 * u
        mx, my = cx + math.cos(r) * L * 0.5 + 8 * math.sin(k * 3.1), cy + math.sin(r) * L * 0.5
        pts = [(cx, cy), (mx, my), (cx + math.cos(r) * L, cy + math.sin(r) * L)]
        c.drawPath(S.path_of(pts), stroke('#ffffff', 7))
        c.drawPath(S.path_of(pts), stroke('#5f7d95', 3))
    c.restore()


def mirror_pass(c, g, t, fn):
    """Reflection of whatever fn draws, the glass shine, and the crack from the scream (gone after the dream)."""
    reflect(c, g, AXIS, fn)
    K.mirror_shine(c, g)
    crk = clamp((t - 4.7) / 0.12) if t < 58.0 else 0.0
    if crk > 0:
        mirror_crack(c, g, crk)


def bedroom_set(c, t, mirror=True, hole=False, bed_on=True, blanket_on=True, lump=0.0, bx0=250, folded=0.0,
                cracked=None):
    K.room(c, FLOOR_Y, CEIL)
    K.window(c, 130, 560, 300, 330)
    K.frame_pic(c, 520, 560, 150, 190, 1)
    if bed_on:
        top = K.bed(c, 30, 600, FLOOR_Y)
        K.pillow(c, 70, 1250, 200, 80)
    g = None
    if mirror:
        g = K.mirror(c, *MIRROR, ground=FLOOR_Y)
    if hole:
        hx, hy = HOLE
        c.drawOval(skia.Rect.MakeLTRB(hx - 82, hy - 26, hx + 82, hy + 26), fill('#3b3346'))
        for k in range(7):
            a = math.radians(-180 + k * 30 + 8)
            x0, y0 = hx + math.cos(a) * 84, hy + math.sin(a) * 26
            c.drawLine(x0, y0, x0 + math.cos(a) * 70, y0 + math.sin(a) * 22 - 6, stroke(INK, 5))
        c.drawOval(skia.Rect.MakeLTRB(hx - 82, hy - 26, hx + 82, hy + 26), stroke(INK, 6))
    return g


def blanket_over(c, x0, lump=0.0, folded=0.0):
    K.blanket(c, x0, 600, 1330, lump, '#7fa8ff', folded)


# ---------------------------------------------------------------------------------- SHOT 1: wakes up a girl
LIE_HEAD = (182, 1280)


def lying(c, t, style, s=0.95, at=LIE_HEAD, rot=-86.0, **kw):
    """A person asleep on their back: full body under a blanket, head on the pillow, arms on top."""
    p = P(x=0, y=0, s=s, ground=None, rot=rot, pivot='hip', al1=-8, al2=-4, ar1=8, ar2=4, ll1=-3, ll2=-3, lr1=3,
          lr2=3, **style)
    p.update(kw)
    j0 = joints_of(p)
    p['x'] = at[0] - j0['head'][0]
    p['y'] = at[1] - j0['head'][1]
    j = joints_of(p)
    figure(c, p, t, j)
    x0 = max(j['shl'][0], j['shr'][0]) + 22
    K.blanket_body(c, x0, 586, 1330, '#7fa8ff', chest=78, legs=50)
    figure(c, dict(p, only_arms=True), t, j)
    return p, j


@shot(0.0, 1.95)
def s01(c, t):
    cam = Cam([(0, dict(zoom=1.95, cx=330, cy=1225)), (1.95, dict(zoom=2.12, cx=300, cy=1235))], [(0.78, 10, 0.3)])
    cam.apply(c, t)
    bedroom_set(c, t, mirror=False)
    girl = t >= 0.95
    kw = dict(expr='sleep')
    if t >= 1.32:
        kw = dict(expr='gasp', look=(0.6, -0.2))
    if girl and t < 1.32:
        kw['blush'] = 0.0
    if t < 0.95:
        kw['head'] = 4 * math.sin(t * 5)
    lying(c, t, HERO_PJ if girl else BOY_PJ, **kw)
    if t < 1.3:
        zzz(c, LIE_HEAD[0] + 40, LIE_HEAD[1] - 70, t, 1.0 if t < 0.6 else max(0, 1 - (t - 0.6) * 3) if not girl else max(0, 1.3 - t) * 3)
    if 0.45 <= t < 0.8:
        for k in range(6):
            a = t * 9 + k * 1.05
            S.sparkle(c, LIE_HEAD[0] + 120 + math.cos(a) * 190, LIE_HEAD[1] + 10 + math.sin(a) * 80,
                      14 + 6 * math.sin(t * 20 + k), '#ffe36b')
    poof(c, LIE_HEAD[0] + 150, LIE_HEAD[1] + 10, 230, seg(t, 0.72, 1.25))
    if 1.32 <= t < 1.75:
        S.icon(c, '!', LIE_HEAD[0] + 30, LIE_HEAD[1] - 115, 0.9, t)


sfx(0.05, 'snore', -10)
sfx(0.45, 'sparkle', -8)
sfx(0.74, 'poof', -4)
sfx(1.32, 'gasp_ding', -6)


# ------------------------------------------------------------------------------ SHOT 2: mirror, scream, ceiling
G2 = GROUND
X2 = 560
S2 = 1.05
STAND2 = P(x=X2, y=0, s=S2, ground=G2, facing=1, expr='blank', **HERO_PJ)
J2 = joints_of(STAND2)
HIP2 = J2['hip'][1]
HEAD2 = J2['head']
R2 = 58 * S2
STUCK_HIP = HOLE[1] + (165 + 7) * S2 + 4


def girl2(t):
    p = dict(STAND2)
    hx, hy = HEAD2
    # lock of hair (2.2 - 2.95)
    if t < 2.95:
        u = seg(t, 2.2, 2.55, io) - seg(t, 2.75, 2.95, io)
        out = seg(t, 2.5, 2.8, io) * (1 - seg(t, 2.8, 2.95, io))
        p.update(hr=(hx + R2 * (1.15 + 0.8 * out), hy + R2 * (0.55 - 0.3 * out)), hr_w=u, head=-6 * out)
        p['_strand'] = u > 0.6
        p['look'] = (0.8 * out, 0.2)
    elif t < 3.45:
        u = seg(t, 2.95, 3.2, io)
        p.update(facing=1 - u, expr='deadpan', look=(0, 0))
    elif t < 4.64:
        u = seg(t, 3.45, 3.75, io)
        p.update(facing=0, expr='proud' if t > 3.7 else 'deadpan', head=-6 * u + 3 * math.sin((t - 3.7) * 7) * (t > 3.7),
                 hr=(X2 + 46, HIP2 - 6), hl=(X2 - 46, HIP2 - 6), hr_w=u, hl_w=u, torso=0)
    else:
        u = seg(t, 4.64, 4.72, io)
        p.update(facing=0, expr='scream', eye_pop=elastic(seg(t, 4.64, 5.0)), jaw=12 * u, wild=u,
                 hr_w=1 - u, hl_w=1 - u, al1=-150 + 14 * math.sin(t * 40), al2=-170, ar1=150 - 14 * math.sin(t * 40),
                 ar2=170, look=(0, -0.3))
        if t >= 4.8:
            c_ = seg(t, 4.8, 4.93, io)
            p.update(ll1=-8 - 30 * c_, ll2=-8 + 22 * c_, lr1=8 + 30 * c_, lr2=8 - 22 * c_, al1=lerp(-150, -40, c_),
                     al2=lerp(-170, -20, c_), ar1=lerp(150, 40, c_), ar2=lerp(170, 20, c_))
        if t >= 4.95:
            jcrouch = joints_of(dict(p, ll1=-38, ll2=14, lr1=38, lr2=-14))
            y0 = jcrouch['hip'][1]
            u2 = seg(t, 4.95, 5.13, qout)
            p.update(ground=None, y=lerp(y0, STUCK_HIP, u2), ll1=-6, ll2=-4, lr1=6, lr2=4, al1=-170, al2=-178,
                     ar1=170, ar2=178)
            p['_stuck'] = t >= 5.13
            if t >= 5.13:
                k = t - 5.13
                p.update(y=STUCK_HIP + 6 * math.sin(k * 30) * math.exp(-k * 5),
                         ll1=-10 + 28 * math.sin(k * 17), ll2=-10 + 40 * max(0, math.sin(k * 17 + 1)),
                         lr1=10 - 28 * math.sin(k * 17 + 2), lr2=10 + 40 * max(0, math.sin(k * 17 + 3)) * -1,
                         al1=-110 + 40 * math.sin(k * 13), al2=-90 + 50 * math.sin(k * 13 + 1),
                         ar1=110 - 40 * math.sin(k * 13 + 2), ar2=90 - 50 * math.sin(k * 13 + 3))
    return p


@shot(1.95, 6.10)
def s02(c, t):
    cam = Cam([(1.95, dict(zoom=1.42, cx=665, cy=1250)), (3.4, dict(zoom=1.5, cx=640, cy=1240)),
               (4.6, dict(zoom=1.62, cx=610, cy=1200)), (4.68, dict(zoom=2.3, cx=575, cy=1170), 'eout'),
               (4.8, dict(zoom=2.2, cx=578, cy=1180)), (4.95, dict(zoom=1.7, cx=590, cy=1180)),
               (5.13, dict(zoom=1.55, cx=575, cy=560), 'eout'), (6.1, dict(zoom=1.62, cx=570, cy=560))],
              [(4.64, 12, 0.45), (5.13, 34, 0.7)])
    cam.apply(c, t)
    stuck = t >= 5.13
    g = bedroom_set(c, t, mirror=True, hole=stuck)
    p = girl2(t)

    def draw_girl(cc):
        j = joints_of(p)
        if p.get('_stuck'):
            cc.save()
            cc.clipRect(skia.Rect.MakeLTRB(-2000, HOLE[1] + 2, 3000, 4000))
        figure(cc, p, t, j)
        if p.get('_strand'):
            hand_strand(cc, j['head'], j['handr'], 58 * S2)
            S.hands_on_top(cc, p, j, 'r')
        if p.get('_stuck'):
            cc.restore()
        return j

    if not stuck and t < 5.0:
        shadow(c, X2, G2, 120)
    mirror_pass(c, g, t, lambda cc: draw_girl(cc))
    j = draw_girl(c)
    if 4.95 <= t < 5.13:
        S.speed_lines(c, X2 - 130, j['hip'][1] + 300, X2 - 130, j['hip'][1] + 40, 4, 60)
        S.speed_lines(c, X2 + 130, j['hip'][1] + 300, X2 + 130, j['hip'][1] + 40, 4, 60)
    if stuck:
        S.debris(c, HOLE[0], HOLE[1] + 10, t - 5.13, 9, 180, 2400, 3, '#efe7f6', 15)
        S.burst(c, HOLE[0], HOLE[1], 150 * eout(seg(t, 5.13, 5.25)) * (1 - seg(t, 5.3, 5.45)), '#fff3a0', 12, 6)


sfx(4.64, 'scream', -2)
sfx(4.64, 'boing', -8)
sfx(4.72, 'glass_crack', -4)
sfx(4.95, 'whoosh_up', -6)
sfx(5.13, 'crash', -2)
sfx(5.2, 'debris', -8)
sfx(5.45, 'kick', -12)


# ---------------------------------------------------------------------------------- SHOT 3: drops, the hair
SIT3 = P(x=X2, y=0, s=S2, ground=None, facing=0, expr='deadpan', curtain=1.0, ll1=-82, ll2=-96, lr1=82, lr2=96,
         al1=-20, al2=-10, ar1=20, ar2=10, **HERO_PJ)
SIT_HIP3 = G2 - 14


@shot(6.10, 8.40)
def s03(c, t):
    cam = Cam([(6.1, dict(zoom=1.62, cx=575, cy=1280)), (8.4, dict(zoom=1.78, cx=565, cy=1330))], [(6.36, 22, 0.4)])
    cam.apply(c, t)
    g3 = bedroom_set(c, t, mirror=True)
    p = dict(SIT3)
    if t < 6.36:
        u = seg(t, 6.1, 6.36, qin)
        p.update(y=lerp(380, SIT_HIP3, u), ll1=-20, ll2=-10, lr1=20, lr2=10, al1=-140, al2=-160, ar1=140, ar2=160,
                 curtain=0.0 if t < 6.22 else 1.0, expr='scream', wild=1.0)
    else:
        k = t - 6.36
        p['y'] = SIT_HIP3 - 10 * abs(math.sin(k * 14)) * math.exp(-k * 9)
        j0 = joints_of(dict(p))
        hx, hy = j0['head']
        R = 58 * S2
        u = seg(t, ws(19) - 0.05, ws(19) + 0.25, io)
        pt = seg(t, ws(19) + 0.2, we(20) + 0.05, back)
        p.update(hl=(hx - R * (0.15 + 0.75 * pt), hy + R * 0.7), hr=(hx + R * (0.15 + 0.75 * pt), hy + R * 0.7),
                 hl_w=u, hr_w=u, part=pt, arms_front=True)
        if t > 7.0 and t < ws(19):
            p['head'] = 4 * math.sin((t - 7.0) * 3)
    mirror_pass(c, g3, t, lambda cc: figure(cc, p, t))
    shadow(c, X2, G2, 150 if t >= 6.36 else 150 * seg(t, 6.1, 6.36))
    figure(c, p, t)
    if 6.36 <= t < 6.8:
        S.puff(c, X2 - 160, G2 - 20, 70, seg(t, 6.36, 6.8), seed=4)
        S.puff(c, X2 + 160, G2 - 20, 70, seg(t, 6.36, 6.8), seed=5)


sfx(6.1, 'whistle_down', -10)
sfx(6.36, 'thud', -2)
sfx(ws(19) + 0.15, 'curtain', -10)


# ------------------------------------------------------------------------------- SHOT 4: SO. MUCH. HAIR.
STAND4 = P(x=X2, y=0, s=S2, ground=G2, facing=0, expr='deadpan', hair_floor=G2, **HERO_PJ)


def hair_len(t):
    h = 1.0
    h = lerp(h, 2.6, elastic(seg(t, ws(23), ws(23) + 0.45)))
    h = lerp(h, 5.7, elastic(seg(t, ws(24), ws(24) + 0.45)))
    h = lerp(h, 9.4, elastic(seg(t, ws(25), ws(25) + 0.5)))
    return h


@shot(8.40, 11.30)
def s04(c, t):
    cam = Cam([(8.4, dict(zoom=1.5, cx=560, cy=1250)), (ws(23), dict(zoom=1.5, cx=560, cy=1250)),
               (ws(23) + 0.12, dict(zoom=1.62, cx=560, cy=1240), 'eout'), (ws(24), dict(zoom=1.62, cx=560, cy=1240)),
               (ws(24) + 0.12, dict(zoom=1.48, cx=560, cy=1300), 'eout'), (ws(25), dict(zoom=1.48, cx=560, cy=1300)),
               (ws(25) + 0.14, dict(zoom=1.3, cx=560, cy=1320), 'eout'), (11.3, dict(zoom=1.28, cx=560, cy=1320))],
              [(ws(23), 8, 0.25), (ws(24), 12, 0.3), (ws(25), 22, 0.45)])
    cam.apply(c, t)
    g4 = bedroom_set(c, t, mirror=True)
    p = dict(STAND4)
    p['hlen'] = hair_len(t)
    if t >= ws(24):
        p['expr'] = 'shock'
    if t >= ws(25):
        p['expr'] = 'panic'
        p['sweat'] = 1.0
        p['al1'], p['al2'], p['ar1'], p['ar2'] = -60, -100, 60, 100
    if t < ws(23):
        p['look'] = (0, -0.6)
    mirror_pass(c, g4, t, lambda cc: figure(cc, p, t))
    shadow(c, X2, G2, 120)
    figure(c, p, t)


for i in (23, 24, 25):
    sfx(ws(i), 'grow', -4 if i == 25 else -7)
sfx(ws(25) + 0.05, 'thud_soft', -6)


# ---------------------------------------------------------------------------- SHOT 5 + 6: dryer -> dandelion
def dryer_pose(t):
    p = dict(STAND4)
    p['hlen'] = 9.4
    j0 = joints_of(dict(p))
    hx, hy = j0['head']
    R = 58 * S2
    grip = (hx + R * 2.55, hy + R * 1.55)
    p.update(hr=grip, hr_w=1.0, expr='strain', sweat=0.0)
    blow = 11.4 <= t < 13.9
    if blow:
        p['flow'] = -0.9 - 0.35 * math.sin(t * 23)
        p['wild'] = clamp((t - 11.4) / 2.0)
    if t >= 13.9:
        pf = elastic(seg(t, ws(37), ws(37) + 0.6))
        p.update(puff=pf, flow=0.0, wild=0.0, expr='deadpan' if t > 14.2 else 'shock')
        u = seg(t, 14.25, 14.6, io)
        p['hr'] = (lerp(grip[0], hx + R * 1.9, u), lerp(grip[1], hy + R * 4.2, u))
    return p, grip, blow


@shot(11.30, 15.40)
def s05(c, t):
    cam = Cam([(11.3, dict(zoom=1.3, cx=600, cy=1260)), (13.9, dict(zoom=1.36, cx=600, cy=1240)),
               (14.1, dict(zoom=1.18, cx=590, cy=1180), 'eout'), (15.4, dict(zoom=1.12, cx=590, cy=1170))],
              [(ws(37), 16, 0.4)])
    cam.apply(c, t)
    g5 = bedroom_set(c, t, mirror=True)
    p, grip, blow = dryer_pose(t)
    ang = 0.0 if t < 14.25 else 70 * seg(t, 14.25, 14.6, io)

    def me(cc):
        jj = figure(cc, p, t)
        K.hair_dryer(cc, jj['handr'][0], jj['handr'][1], ang, 1.0, on=blow, t=t)
        S.hands_on_top(cc, p, jj, 'r')
        return jj

    mirror_pass(c, g5, t, me)
    shadow(c, X2, G2, 120)
    j = me(c)
    if blow:
        nx, ny = j['handr'][0] - 92, j['handr'][1] - 98
        K.air_lines(c, nx, ny, nx - 220, ny - 10, t, 6, 90)
    if t >= ws(37) and t < ws(37) + 0.45:
        poof(c, j['head'][0], j['head'][1] - 40, 240, seg(t, ws(37), ws(37) + 0.45), '#e8e2f2', 7)
    if t >= 14.5:
        # dandelion seeds drifting away
        hx, hy = j['head']
        for k in range(4):
            t0 = 14.5 + k * 0.22
            if t > t0:
                u = t - t0
                sx = hx + 150 + u * (150 + 30 * k) + 20 * math.sin(u * 4 + k)
                sy = hy - 150 + 60 * k - u * (60 + 20 * k)
                c.drawCircle(sx, sy, 13, fill(INK))
                for a in range(6):
                    aa = a * math.pi / 3 + u
                    c.drawLine(sx, sy, sx + math.cos(aa) * 20, sy + math.sin(aa) * 20, stroke(INK, 3))


sfx(11.38, 'dryer', -6)
sfx(ws(37), 'poof_big', -2)
sfx(ws(37) + 0.1, 'boing', -10)
sfx(14.5, 'breeze', -10)


# ------------------------------------------------------------------------------- SHOT 7: stuck in the door
DOOR = (380, 930, 320, 630)


@shot(15.40, 18.20)
def s07(c, t):
    cam = Cam([(15.4, dict(zoom=1.22, cx=540, cy=1190)), (16.0, dict(zoom=1.32, cx=540, cy=1170)),
               (17.4, dict(zoom=1.42, cx=540, cy=1170)), (17.46, dict(zoom=1.2, cx=540, cy=1210), 'eout'),
               (18.2, dict(zoom=1.22, cx=540, cy=1210))], [(15.86, 14, 0.3), (17.46, 26, 0.45)])
    cam.apply(c, t)
    K.hallway(c, FLOOR_Y, DOOR)
    K.door_interior(c, DOOR)
    popped = t >= 17.46
    p = P(x=540, y=0, s=0.95, ground=1556, facing=0, expr='determined', puff=1.0, **HERO_PJ)
    if t < 15.86:
        u = seg(t, 15.4, 15.86, lin)
        p.update(s=lerp(0.8, 0.95, u), ground=lerp(1470, 1556, u), walk=u * 1.6, walk_amp=0.8)
    elif not popped:
        k = t - 15.86
        jolt = math.exp(-k * 9) * math.sin(k * 30) * 0.03
        push = seg(t, 16.0, 16.3, io)
        p.update(s=0.95 - jolt, expr='strain', sweat=1.0 if t > 16.4 else 0.0,
                 puff_sx=lerp(1.0, 0.8, seg(t, 15.86, 15.95, eout)) + 0.04 * math.sin(k * 9),
                 puff_sy=lerp(1.0, 1.12, seg(t, 15.86, 15.95, eout)) - 0.03 * math.sin(k * 9),
                 hl=(DOOR[0] + 12, 1250), hr=(DOOR[0] + DOOR[2] - 12, 1250), hl_w=push, hr_w=push,
                 walk=k * 3.2, walk_amp=0.45 * push, torso=2 * math.sin(k * 21))
    else:
        u = seg(t, 17.46, 17.72, qin)
        p.update(s=lerp(0.95, 2.6, u), ground=lerp(1556, 2500, u), expr='scream', eye_pop=0.6, al1=-150, al2=-160,
                 ar1=150, ar2=160, ll1=-30, ll2=-20, lr1=30, lr2=20)
    if not popped:
        figure(c, p, t)
        K.door_frame(c, DOOR, '#dff0e6', -600, 1700, FLOOR_Y)
        if t >= 16.3:
            for side in 'lr':
                j = joints_of(dict(p, _t=t))
            S.hands_on_top(c, p, joints_of(p), 'lr')
    else:
        K.door_frame(c, DOOR, '#dff0e6', -600, 1700, FLOOR_Y)
        for k in range(3):
            u = t - 17.5 - k * 0.12
            if u > 0:
                hx = 540 + (k - 1) * 70 + 20 * math.sin(u * 5 + k)
                hy = 1000 + u * 330 + k * 30
                c.drawCircle(hx, hy, 12, fill(INK))
                for a in range(6):
                    aa = a * math.pi / 3 + u * 2
                    c.drawLine(hx, hy, hx + math.cos(aa) * 18, hy + math.sin(aa) * 18, stroke(INK, 3))
        if t < 17.72:
            figure(c, p, t)
            S.speed_lines(c, 540 - 300, 2000, 540 - 200, 1300, 4, 120)
            S.speed_lines(c, 540 + 300, 2000, 540 + 200, 1300, 4, 120)
        S.burst(c, 540, 1080, 200 * eout(seg(t, 17.46, 17.56)) * (1 - seg(t, 17.6, 17.75)), '#fff3a0', 12, 6)


sfx(15.45, 'steps', -10)
sfx(15.86, 'squish', -4)
sfx(16.1, 'strain', -8)
sfx(17.46, 'cork', 0)
sfx(17.8, 'crash_far', -6)
sfx(17.98, 'meow', -8)


def end_card(c, t):
    u = seg(t, TOTAL - 2.05, TOTAL - 1.75, back)
    c.drawRect(skia.Rect.MakeXYWH(0, 0, S.W, S.H), fill('#000000', 0.35 * clamp((t - TOTAL + 2.05) / 0.3)))
    c.save()
    c.translate(S.W / 2, 860)
    c.scale(u, u)
    S.text(c, 'IF I WERE', 0, -60, 110, '#ffffff', outline=18)
    S.text(c, 'A GIRL', 0, 90, 170, '#ff5d9e', outline=22)
    S.heart(c, 0, 230, 46, '#ff3d6e', 8)
    c.restore()
    v = seg(t, TOTAL - 1.6, TOTAL - 1.3, back)
    c.save()
    c.translate(S.W / 2, 1290)
    c.scale(v, v)
    S.rrect(c, -330, -70, 660, 130, 65, '#ff2d55', 10)
    S.text(c, 'FOLLOW FOR MORE', 0, 22, 62, '#ffffff', outline=0)
    c.restore()
