"""Shots 8-24: heels, Jessica's backflip, fake pockets, caveman, the purse, the dream ending."""
import math

import numpy as np
import skia

import kit as K
import stick as S
from ep import (BOY_PJ, HERO, JESS, MOM, P, SHOTS, TOTAL, joints_of, poof, sfx, shadow, shot, we, ws)
from stick import (C, INK, WHITE, Cam, back, clamp, eout, ein, elastic, figure, fill, io, lerp, lin, qin, qout, seg,
                   smooth, stroke)

SG = 1640        # street: where the hero stands
BENCH_X = 540


def street_bg(c, t):
    K.street(c, 1600, -700, 1800, t)
    K.tree(c, 120, 1440, 1.0)
    K.street_lamp(c, 930, 1440, 760)


def hero(**kw):
    d = dict(x=540, y=0, s=1.0, ground=SG, **HERO)
    d.update(kw)
    return P(**d)


def jess(**kw):
    d = dict(x=760, y=0, s=0.98, ground=SG, facing=-1, expr='smug', **JESS)
    d.update(kw)
    return P(**d)


# ------------------------------------------------------------------------------- SHOT 8: puts on heels
SEAT_Y = 1505


def bench_front(c, x, seat_y, s=1.25):
    for lx in (x - 150 * s, x + 150 * s):
        S.line(c, lx, seat_y + 10, lx, seat_y + 150, 14 * s, '#55535e')
    S.rrect(c, x - 190 * s, seat_y - 210 * s, 380 * s, 30 * s, 10 * s, '#c98b52', 6 * s)
    S.rrect(c, x - 190 * s, seat_y - 150 * s, 380 * s, 30 * s, 10 * s, '#c98b52', 6 * s)
    for lx in (x - 150 * s, x + 150 * s):
        S.line(c, lx, seat_y - 210 * s, lx, seat_y, 11 * s, '#55535e')


def bench_seat(c, x, seat_y, s=1.25):
    S.rrect(c, x - 200 * s, seat_y - 4, 400 * s, 34 * s, 10 * s, '#d99a5f', 6 * s)


def sit_pose(**kw):
    p = hero(ground=None, y=SEAT_Y - 6, thk=0.32, ll1=-30, ll2=-4, lr1=30, lr2=4, al1=-30, al2=-8, ar1=30, ar2=8,
             expr='smile', facing=0)
    p.update(kw)
    return p


@shot(18.20, 20.45)
def s08(c, t):
    cam = Cam([(18.2, dict(zoom=3.0, cx=610, cy=1655)), (19.55, dict(zoom=3.1, cx=610, cy=1655)),
               (20.2, dict(zoom=1.5, cx=540, cy=1360), 'eout'), (20.45, dict(zoom=1.48, cx=540, cy=1360))],
              [(ws(46), 8, 0.25)])
    cam.apply(c, t)
    street_bg(c, t)
    bench_front(c, BENCH_X, SEAT_Y)
    on = t >= ws(46) + 0.08
    p = sit_pose()
    if not on:
        k = t - 18.2
        p.update(ll2=-4 + 6 * math.sin(k * 9), lr2=4 - 6 * math.sin(k * 9 + 1))
    else:
        p.update(shoes='heels', expr='smug')
    shadow(c, BENCH_X, SG, 170)
    j = figure(c, p, t)
    bench_seat(c, BENCH_X, SEAT_Y)
    figure(c, dict(p, _overlay=True), t) if False else None
    if not on:
        K.heels_pair(c, BENCH_X + 150, SG - 10, 1.2)
    if ws(46) <= t < ws(46) + 0.45:
        for side, d in (('l', -1), ('r', 1)):
            fx, fy = j['ft' + side]
            S.sparkle(c, fx + d * 40, fy - 10, 26 * (1 - seg(t, ws(46), ws(46) + 0.45)), '#fff3a0')


sfx(ws(46) + 0.05, 'heel_click', -2)
sfx(ws(46) + 0.2, 'heel_click', -4)
sfx(ws(46) + 0.3, 'sparkle', -10)


# ------------------------------------------------------------------------------ SHOT 9: stilts that hate you
def split_pose(t0, t, **kw):
    u = seg(t, t0, t0 + 0.32, qin)
    p = hero(shoes='heels', ground=None)
    gy = SG - 26
    p.update(ll1=lerp(-14, -90, u), ll2=lerp(-14, -92, u), lr1=lerp(14, 90, u), lr2=lerp(14, 92, u))
    j0 = joints_of(dict(p, y=0))
    feet_dy = max(j0['ftl'][1], j0['ftr'][1])
    p['y'] = gy - feet_dy - 2
    p.update(kw)
    return p


@shot(20.45, 23.80)
def s09(c, t):
    cam = Cam([(20.45, dict(zoom=1.48, cx=540, cy=1320)), (22.55, dict(zoom=1.55, cx=540, cy=1330)),
               (23.05, dict(zoom=1.85, cx=540, cy=1480), 'eout'), (23.8, dict(zoom=1.9, cx=540, cy=1490))],
              [(23.02, 22, 0.4)])
    cam.apply(c, t)
    street_bg(c, t)
    if t < 20.75:
        p = hero(shoes='heels', expr='smug', head=-6, al1=-30, al2=-20, ar1=30, ar2=20)
    elif t < 22.6:
        k = t - 20.75
        trem = 7 + 6 * seg(t, 20.9, 22.0)
        p = hero(shoes='heels', expr='panic', sweat=1.0, tremble=trem, torso=7 * math.sin(k * 5.5),
                 ll1=-10 + 9 * math.sin(k * 11), lr1=10 + 9 * math.sin(k * 11 + 2.2),
                 al1=-90 + 70 * math.sin(k * 13), al2=-90 + 90 * math.sin(k * 13 + 0.8),
                 ar1=90 - 70 * math.sin(k * 13 + 1.6), ar2=90 - 90 * math.sin(k * 13 + 2.4), look=(0, 0.6))
    else:
        p = split_pose(22.72, t, expr='pain' if t < 23.05 else 'pain', eye_pop=0.0,
                       al1=-120, al2=-140, ar1=120, ar2=140, tremble=0.0)
        if t >= 23.05:
            p.update(eye_pop=0.35 * elastic(seg(t, 23.05, 23.4)), mouth='wavy_open', brows='worried')
            p['y'] += 4 * math.sin((t - 23.05) * 40) * math.exp(-(t - 23.05) * 6)
    shadow(c, 540, SG, 170)
    figure(c, p, t)
    if 23.05 <= t < 23.5:
        S.burst(c, 540, SG - 40, 110 * eout(seg(t, 23.05, 23.15)) * (1 - seg(t, 23.25, 23.5)), '#ffd23f', 10, 6)


sfx(20.5, 'pose', -10)
sfx(20.8, 'wobble', -6)
sfx(21.6, 'wobble', -8)
sfx(22.72, 'slip', -6)
sfx(23.05, 'rip', -2)
sfx(23.06, 'thud_soft', -8)


# ----------------------------------------------------------------------------- SHOT 10: Jessica's backflip
HX10, HG10 = 735, 1690
JX10, JG10 = 420, 1585
FLIP0, FLIP1 = ws(61) - 0.05, ws(61) + 0.62


def jess10(t):
    p = jess(s=0.9, ground=JG10, facing=1, x=JX10, expr='smug')
    if t < 25.55:
        u = seg(t, 23.85, 25.55, lin)
        x = lerp(-150, JX10, u)
        p.update(x=x, walk=(x + 150) / 300.0, walk_amp=1.0, pony=8 * math.sin(t * 9))
    elif t < FLIP0:
        u = seg(t, 25.55, FLIP0, io)
        p.update(ll1=-8 - 26 * u, ll2=-8 + 18 * u, lr1=8 + 26 * u, lr2=8 - 18 * u, al1=lerp(-17, 40, u),
                 al2=lerp(-9, 30, u), ar1=lerp(17, -40, u), ar2=lerp(9, -30, u), expr='determined')
    elif t < FLIP1:
        u = seg(t, FLIP0, FLIP1, lin)
        h = 4 * u * (1 - u) * 300
        j0 = joints_of(dict(p, y=0, ground=None))
        y0 = JG10 - 26 * 0.9 - max(j0['ftl'][1], j0['ftr'][1])
        tuck = math.sin(u * math.pi)
        p.update(ground=None, y=y0 - h, pivot='mid', rot=-360 * smooth(u), ll1=-8 - 60 * tuck, ll2=-8 + 100 * tuck,
                 lr1=8 + 60 * tuck * 0 - 50 * tuck, lr2=8 + 100 * tuck, al1=-170 + 120 * tuck, al2=-160 + 120 * tuck,
                 ar1=170 - 120 * tuck, ar2=160 - 120 * tuck, expr='happy')
    else:
        k = t - FLIP1
        u = seg(t, FLIP1, FLIP1 + 0.12, eout)
        p.update(expr='smug' if k > 0.3 else 'happy', al1=-150, al2=-165, ar1=lerp(150, 30, seg(t, 26.9, 27.2, io)),
                 ar2=lerp(165, -60, seg(t, 26.9, 27.2, io)), pony=25 * math.sin(k * 12) * math.exp(-k * 3))
        if t > 26.95:
            p.update(hr=None, eyes='wink')
    return p


def hero10(t):
    p = split_pose(0, 99, x=HX10, ground=None, expr='pain', al1=-40, al2=-20, ar1=40, ar2=20, look=(-0.8, 0))
    p['y'] = HG10 - 26 - (p['y'] - (SG - 26 - 2)) - 2 - (SG - HG10) * 0 + (HG10 - SG)
    if t > 24.3:
        p.update(expr='blank', look=(-0.9, 0))
    if t > FLIP0:
        p.update(expr='shock', look=(-0.9, -0.3))
    if t >= 27.25:
        u = seg(t, 27.25, 27.55, back)
        p.update(expr='scream', jaw=lerp(0, 150, u), eye_pop=0.5 * u, look=(-0.9, 0))
    return p


@shot(23.80, 27.85)
def s10(c, t):
    cam = Cam([(23.8, dict(zoom=1.08, cx=560, cy=1260)), (25.5, dict(zoom=1.12, cx=520, cy=1260)),
               (25.85, dict(zoom=1.22, cx=520, cy=1230), 'eout'), (26.75, dict(zoom=1.22, cx=520, cy=1230)),
               (26.85, dict(zoom=2.6, cx=JX10, cy=JG10 - 40), 'eout'), (27.22, dict(zoom=2.6, cx=JX10, cy=JG10 - 40)),
               (27.3, dict(zoom=1.85, cx=HX10, cy=1420), 'eout'), (27.85, dict(zoom=1.9, cx=HX10, cy=1430))],
              [(FLIP1, 8, 0.25), (27.3, 10, 0.3)])
    cam.apply(c, t)
    street_bg(c, t)
    pj = jess10(t)
    shadow(c, pj['x'], JG10, 100)
    jj = figure(c, pj, t)
    if FLIP1 <= t < FLIP1 + 0.6:
        for k in range(5):
            a = k * 1.26 + t
            S.sparkle(c, pj['x'] + math.cos(a) * 160, JG10 - 300 + math.sin(a) * 200, 18, '#fff3a0')
    if 26.85 <= t < 27.22:
        for side in 'lr':
            fx, fy = jj['ft' + side]
            S.sparkle(c, fx + 20, fy + 10, 30 * math.sin(seg(t, 26.85, 27.22) * math.pi), '#ffffff')
    ph = hero10(t)
    shadow(c, HX10, HG10, 160)
    figure(c, ph, t)


sfx(23.9, 'heel_steps', -6)
sfx(FLIP0, 'whoosh', -4)
sfx(FLIP1, 'land_ding', -4)
sfx(26.88, 'ting', -4)
sfx(27.25, 'jaw_drop', -2)


# ----------------------------------------------------------------------------- SHOT 11: hero tries it too
HX11 = 540
JUMP0, APEX, LAND = 29.22, 29.68, 30.32


def hero11(t):
    p = hero(x=HX11, shoes='heels', expr='determined')
    if t < 28.9:
        k = t - 27.85
        rub = math.sin(k * 26) * 10
        cx = HX11
        hy = 1300
        p.update(hl=(cx - 14 + rub, hy), hr=(cx + 14 + rub, hy), hl_w=1.0, hr_w=1.0, arms_front=True,
                 expr='smug' if t < 28.4 else 'determined')
    elif t < JUMP0:
        u = seg(t, 28.9, JUMP0, io)
        p.update(ll1=-8 - 34 * u, ll2=-8 + 20 * u, lr1=8 + 34 * u, lr2=8 - 20 * u, al1=lerp(-17, 50, u),
                 al2=lerp(-9, 40, u), ar1=lerp(17, -50, u), ar2=lerp(9, -40, u))
    elif t < LAND:
        j0 = joints_of(dict(p, ground=None, y=0))
        y0 = SG - 26 - max(j0['ftl'][1], j0['ftr'][1])
        if t < APEX:
            u = seg(t, JUMP0, APEX, qout)
            y = y0 - 520 * u
        else:
            u = seg(t, APEX, LAND, qin)
            y = y0 - 520 + (520 + 150) * u
        r = -900 * seg(t, JUMP0, LAND, lambda v: 1 - (1 - v) ** 1.6)
        p.update(ground=None, y=y, pivot='mid', rot=r, expr='panic', al1=-120, al2=-150, ar1=120, ar2=150,
                 ll1=-20, ll2=10, lr1=20, lr2=-10)
    else:
        k = t - LAND
        p.update(ground=None, pivot='mid', rot=-180, expr='dead', al1=-60 + 30 * math.sin(k * 9),
                 al2=-30, ar1=60 - 30 * math.sin(k * 9), ar2=30,
                 ll1=-6 + 18 * math.sin(k * 15), ll2=-6 + 26 * math.sin(k * 15 + 1),
                 lr1=6 - 18 * math.sin(k * 15 + 2), lr2=6 - 26 * math.sin(k * 15 + 3))
        # the neck sits at the pavement surface: the head is buried
        q = dict(p, y=0)
        jq = joints_of(q)
        p['y'] = SG - 20 - jq['neck'][1] - 8 * math.exp(-k * 8) * math.sin(k * 40)
    return p


def stuck_in_ground(c, t, p, x):
    j = joints_of(p)
    c.save()
    c.clipRect(skia.Rect.MakeLTRB(-2000, -4000, 3000, SG - 18))
    figure(c, p, t, j)
    c.restore()
    hx = j['neck'][0]
    S.line(c, hx - 110, SG - 18, hx + 110, SG - 18, 10)
    for k in range(6):
        a = math.radians(160 + k * 44)
        x0 = hx + math.cos(a) * 60
        c.drawLine(x0, SG - 16, x0 + math.cos(a) * 70, SG - 16 + abs(math.sin(a)) * 26, stroke(INK, 5))
    return j


@shot(27.85, 31.15)
def s11(c, t):
    cam = Cam([(27.85, dict(zoom=1.45, cx=540, cy=1300)), (JUMP0, dict(zoom=1.4, cx=540, cy=1290)),
               (APEX, dict(zoom=1.05, cx=540, cy=1050), 'eout'), (LAND, dict(zoom=1.3, cx=540, cy=1320), 'ein'),
               (31.15, dict(zoom=1.4, cx=540, cy=1360))], [(LAND, 34, 0.6)])
    cam.apply(c, t)
    street_bg(c, t)
    p = hero11(t)
    if t < LAND:
        shadow(c, HX11, SG, 160 * (1.0 if t < JUMP0 else 0.6))
        j = figure(c, p, t)
        if JUMP0 <= t < LAND:
            S.speed_lines(c, HX11 - 220, j['hip'][1] + 140, HX11 - 220, j['hip'][1] - 140, 3, 50)
            S.speed_lines(c, HX11 + 220, j['hip'][1] - 140, HX11 + 220, j['hip'][1] + 140, 3, 50)
    else:
        shadow(c, HX11, SG - 10, 120)
        stuck_in_ground(c, t, p, HX11)
        S.puff(c, HX11 - 130, SG - 30, 80, seg(t, LAND, LAND + 0.6), seed=8)
        S.puff(c, HX11 + 130, SG - 30, 80, seg(t, LAND, LAND + 0.6), seed=9)
        S.burst(c, HX11, SG - 30, 170 * eout(seg(t, LAND, LAND + 0.1)) * (1 - seg(t, LAND + 0.15, LAND + 0.35)),
                '#fff3a0', 12, 6)


sfx(28.0, 'rub', -10)
sfx(29.0, 'crouch', -10)
sfx(JUMP0, 'whoosh_up', -4)
sfx(29.4, 'spin', -6)
sfx(LAND, 'crash', 0)
sfx(LAND + 0.05, 'boing', -10)


# ----------------------------------------------------------------------------- SHOT 12: 0/10, heels fly off
_pj0 = None


def _judge_head():
    pj = P(x=860, y=0, s=0.98, ground=SG, facing=-1, **JESS)
    return joints_of(pj)['head']


JUDGE_HEAD = _judge_head()
HEEL2_FROM = S.solve(hero11(33.12))['ftr']


def heel_fly(c, t, t0, x0, y0, vx, side):
    if t < t0:
        return
    k = t - t0
    x = x0 + vx * k
    y = y0 - 1500 * k + 0.5 * 3000 * k * k
    c.save()
    c.translate(x, y)
    c.rotate(k * 900 * side)
    pts = [(-30, -8), (-10, -26), (6, -26), (34, -6), (34, 0), (-30, 0)]
    S.shape(c, pts, '#e5243b', 4)
    c.drawLine(-26, 0, -26, 22, stroke(INK, 5))
    c.restore()


@shot(31.15, 33.95)
def s12(c, t):
    cam = Cam([(31.15, dict(zoom=1.4, cx=600, cy=1360)), (33.95, dict(zoom=1.46, cx=600, cy=1360))],
              [(ws(70), 6, 0.2)])
    cam.apply(c, t)
    street_bg(c, t)
    p = hero11(t)
    k1, k2 = 32.78, 33.12
    p['shoes'] = 'heels'
    j = joints_of(p)
    shadow(c, HX11, SG - 10, 120)
    if t >= k1:
        p['shoes'] = None
    j = stuck_in_ground(c, t, p, HX11)
    # heels kicked off (left foot then right foot)
    heel_fly(c, t, k1, j['ftl'][0], j['ftl'][1], -260, -1)
    bonk_t = k2 + 0.42
    if t >= k2:
        hx0, hy0 = HEEL2_FROM
        if t < bonk_t:
            u = seg(t, k2, bonk_t, lin)
            x = lerp(hx0, JUDGE_HEAD[0] - 10, u)
            y = lerp(hy0, JUDGE_HEAD[1] - 60, u) - 260 * 4 * u * (1 - u)
            ang = u * 720
        else:
            k = t - bonk_t
            x = JUDGE_HEAD[0] - 10 + 160 * k
            y = JUDGE_HEAD[1] - 60 - 400 * k + 1800 * k * k
            ang = 720 + k * 900
        if y < SG + 40:
            c.save()
            c.translate(x, y)
            c.rotate(ang)
            S.shape(c, [(-30, -8), (-10, -26), (6, -26), (34, -6), (34, 0), (-30, 0)], '#e5243b', 4)
            c.drawLine(-26, 0, -26, 22, stroke(INK, 5))
            c.restore()
    if t >= k2:
        q = dict(p)
        q['shoes'] = None
    # Jessica the judge
    u = seg(t, 31.15, 31.5, eout)
    pj = jess(x=lerp(1250, 860, u), facing=-1, expr='deadpan', ground=SG)
    hx, hy = joints_of(pj)['head']
    card = (pj['x'] - 130, hy + 70)
    pj.update(hl=card, hl_w=1.0)
    bonk_t = k2 + 0.42
    if t >= bonk_t:
        k = t - bonk_t
        pj.update(head=-14 * math.exp(-k * 7) * math.cos(k * 25), eyes='half' if k > 0.05 else 'x')
    jj = figure(c, pj, t)
    if bonk_t <= t < bonk_t + 0.5:
        S.burst(c, JUDGE_HEAD[0], JUDGE_HEAD[1] - 60, 46 * (1 - seg(t, bonk_t, bonk_t + 0.3)), '#ffd23f', 7, 4)
        S.stars_ring(c, JUDGE_HEAD[0], JUDGE_HEAD[1] - 80, 50, t, 3, 12)
    K.score_card(c, jj['handl'][0], jj['handl'][1] - 150, 0.9, '0/10', -6 + 3 * math.sin(t * 3))
    S.hands_on_top(c, pj, jj, 'l')


sfx(31.2, 'slide_in', -8)
sfx(ws(70), 'buzzer', -4)
sfx(32.78, 'pop', -6)
sfx(33.12, 'pop', -6)
sfx(33.54, 'bonk', -4)


# ------------------------------------------------------------------------------ SHOT 13: girl jeans
@shot(33.95, 36.30)
def s13(c, t):
    cam = Cam([(33.95, dict(zoom=1.35, cx=540, cy=1300)), (35.5, dict(zoom=1.45, cx=540, cy=1320)),
               (35.62, dict(zoom=1.85, cx=540, cy=1450), 'eout'), (36.3, dict(zoom=1.9, cx=540, cy=1455))],
              [(ws(80), 6, 0.2)])
    cam.apply(c, t)
    street_bg(c, t)
    jb = joints_of(hero())
    hy = jb['hip'][1]
    u = seg(t, 34.0, 34.35, back)
    p = hero(expr='proud', head=-8 * u, hl=(540 - 50, hy - 4), hr=(540 + 50, hy - 4), hl_w=u, hr_w=u,
             torso=4 * math.sin(t * 4) * (t > 34.4))
    shadow(c, 540, SG, 150)
    figure(c, p, t)
    if t >= ws(80) - 0.05:
        k = seg(t, ws(80) - 0.05, ws(80) + 0.6)
        j = joints_of(p)
        for i, (dx, dy) in enumerate(((-70, 60), (60, 120), (-40, 190), (75, 20))):
            S.sparkle(c, 540 + dx, hy + dy, 26 * math.sin(k * math.pi) * (1 if i % 2 else 0.8), '#ffffff')


sfx(34.05, 'pose', -8)
sfx(ws(80), 'sparkle', -6)


# --------------------------------------------------------------------------- SHOT 14: phone in the fake pocket
def pocket_pt(j, side='r', s=1.0):
    hp = j['hip' + side]
    kn = j['kn' + side]
    return (lerp(hp[0], kn[0], 0.22) + (18 if side == 'r' else -18) * s, lerp(hp[1], kn[1], 0.22))


def draw_pocket(c, j, side, s=1.0, wob=0.0):
    x, y = pocket_pt(j, side, s)
    d = 1 if side == 'r' else -1
    pa = skia.Path()
    pa.moveTo(x - d * 22 * s, y - 16 * s)
    pa.quadTo(x - d * 2 * s + wob, y + 12 * s, x + d * 18 * s, y + 2 * s - wob)
    c.drawPath(pa, stroke('#d8e6ff', 6 * s))
    for k in range(5):
        u = (k + 0.5) / 5
        px = lerp(x - d * 22 * s, x + d * 18 * s, u)
        py = lerp(y - 16 * s, y + 2 * s, u) + 10 * s * math.sin(u * math.pi)
        c.drawLine(px, py + 6 * s, px + 3 * s, py + 9 * s, stroke('#ffd23f', 2 * s))


def phone_drop_y(t, t0, y0, floor):
    if t < t0:
        return y0
    k = t - t0
    return min(floor, y0 + 0.5 * 2600 * k * k)


@shot(36.30, 38.20)
def s14(c, t):
    cam = Cam([(36.3, dict(zoom=1.9, cx=560, cy=1360)), (37.3, dict(zoom=2.0, cx=570, cy=1400)),
               (37.36, dict(zoom=2.3, cx=575, cy=1440), 'eout'), (38.2, dict(zoom=2.3, cx=575, cy=1450))],
              [(37.66, 12, 0.3)])
    cam.apply(c, t)
    street_bg(c, t)
    p = hero(expr='smile', look=(0.4, 0.8), head=8)
    j = joints_of(p)
    pk = pocket_pt(j, 'r')
    hold = (pk[0] + 4, pk[1] - 52)
    chest = (600, j['sh'][1] + 70)
    if t < ws(82):
        u = seg(t, 36.3, 36.45, io)
        p.update(hr=chest, hr_w=1.0)
        ph = (chest[0], chest[1] - 30)
    elif t < ws(83) - 0.04:
        u = seg(t, ws(82), ws(82) + 0.35, io)
        hp = (lerp(chest[0], hold[0], u), lerp(chest[1], hold[1], u))
        push = 6 * max(0.0, math.sin((t - ws(82) - 0.35) * 22)) if t > ws(82) + 0.35 else 0
        p.update(hr=(hp[0], hp[1] + push), hr_w=1.0, expr='smile' if t < 36.95 else 'confused')
        ph = (hp[0], hp[1] + push + 6)
    else:
        u = seg(t, ws(83) - 0.04, ws(83) + 0.2, io)
        p.update(hr=(lerp(hold[0], hold[0] + 40, u), lerp(hold[1], hold[1] - 40, u)), hr_w=1.0, expr='shock',
                 eye_pop=0.0)
        ph = None
    shadow(c, 540, SG, 150)
    j = figure(c, p, t)
    draw_pocket(c, j, 'r')
    draw_pocket(c, j, 'l')
    if ph is not None:
        K.phone(c, ph[0], ph[1], 4, 0.85)
        S.hands_on_top(c, p, j, 'r')
    else:
        t0 = ws(83) - 0.04
        y = phone_drop_y(t, t0, hold[1] + 6, SG - 14)
        landed = y >= SG - 14
        ang = 4 + 90 * seg(t, t0, t0 + 0.28)
        K.phone(c, hold[0] + 30 * seg(t, t0, t0 + 0.3), y, ang if not landed else 90, 0.85,
                cracked=1 if landed else 0)
        if landed:
            S.burst(c, hold[0] + 30, SG - 20, 60 * (1 - seg(t, 37.68, 37.9)), '#ffffff', 8, 4)
    if t >= ws(83) + 0.02:
        # rubber stamp: FAKE
        u = seg(t, ws(83) + 0.02, ws(83) + 0.14, eout)
        sc = lerp(2.2, 1.0, u)
        c.save()
        c.translate(pk[0] + 10, pk[1] + 8)
        c.rotate(-14)
        c.scale(sc * 0.55, sc * 0.55)
        S.rrect(c, -120, -55, 240, 110, 18, None, 12, '#e5243b', alpha=u)
        S.text(c, 'FAKE', 0, 30, 84, '#e5243b', outline=0, alpha=u)
        c.restore()


sfx(ws(82) + 0.36, 'tick', -6)
sfx(ws(82) + 0.5, 'tick', -8)
sfx(ws(83) + 0.02, 'stamp', -2)
sfx(37.66, 'crack', -2)


# ------------------------------------------------------------------------------ SHOT 15: DRAWINGS of pockets
@shot(38.20, 40.90)
def s15(c, t):
    cam = Cam([(38.2, dict(zoom=4.2, cx=592, cy=1440)), (40.12, dict(zoom=4.3, cx=592, cy=1440)),
               (40.25, dict(zoom=1.5, cx=540, cy=1330), 'eout'), (40.9, dict(zoom=1.52, cx=540, cy=1330))],
              [(40.2, 14, 0.35)])
    cam.apply(c, t)
    street_bg(c, t)
    p = hero(expr='angry', look=(0.4, 0.9), head=8)
    j = joints_of(p)
    pk = pocket_pt(j, 'r')
    poke = 0.0
    if t < 39.4:
        k = t - 38.25
        u = seg(t, 38.25, 38.45, io)
        poke = max(0.0, math.sin(k * 16)) * u
        p.update(hr=(pk[0] + 6, pk[1] - 6 + 8 * poke), hr_w=u)
    elif t < 40.2:
        u = seg(t, 39.4, 39.6, io)
        p.update(hr=(pk[0] + 70, pk[1] - 40), hr_w=1.0)
    else:
        u = seg(t, 40.2, 40.35, back)
        k = t - 40.2
        p.update(expr='angry', look=(0, 0), head=0, al1=-150 + 15 * math.sin(k * 30), al2=-170,
                 ar1=150 - 15 * math.sin(k * 30), ar2=170)
    shadow(c, 540, SG, 150)
    j = figure(c, p, t)
    # the pocket outline wobbles like a doodle once she says DRAWINGS
    boil = 3.0 * math.sin(int(t * 12) * 2.3) if t >= ws(88) else 0.0
    draw_pocket(c, j, 'r', 1.0, boil)
    draw_pocket(c, j, 'l', 1.0, -boil)
    if ws(88) - 0.1 <= t < 40.2:
        # a pencil scribbles the pocket
        u = seg(t, ws(88) - 0.1, ws(88) + 0.55)
        a = u * 6 * math.pi
        px, py = pk[0] + 30 * math.cos(a), pk[1] + 12 * math.sin(a * 0.5)
        c.save()
        c.translate(px, py)
        c.rotate(-35)
        S.rrect(c, -9, -110, 18, 100, 4, '#ffd23f', 3)
        S.shape(c, [(-9, -10), (9, -10), (0, 6)], '#f4d9b0', 2.5)
        c.drawCircle(0, 4, 3, fill(INK))
        c.restore()
    if t < 39.4 and poke > 0.6:
        S.icon(c, '!', pk[0] + 40, pk[1] - 40, 0.35, t)
    if t >= 40.2:
        S.icon(c, 'vein', j['head'][0] + 45, j['head'][1] - 45, 1.4, t)


sfx(38.3, 'boink', -6)
sfx(38.55, 'boink', -8)
sfx(ws(88) - 0.05, 'scribble', -4)
sfx(40.2, 'angry', -6)


# ------------------------------------------------------------------------------ SHOT 16: caveman juggling
ITEMS = ['phone', 'keys', 'chicken', 'wallet', 'bottle', 'shades']


def draw_item(c, kind, x, y, ang):
    if kind == 'phone':
        K.phone(c, x, y, ang, 0.8, cracked=1)
    elif kind == 'keys':
        K.keys(c, x, y, ang, 1.0)
    elif kind == 'wallet':
        K.wallet(c, x, y, ang, 0.9)
    elif kind == 'bottle':
        K.bottle(c, x, y, ang, 0.9)
    elif kind == 'shades':
        K.shades(c, x, y, ang, 1.0)
    elif kind == 'chicken':
        K.rubber_chicken(c, x, y, ang, 0.8)
    else:
        K.lipstick(c, x, y, ang, 1.0)


FALL = 44.18


def hero16(t):
    p = hero(expr='worried', sweat=1.0)
    if t < ws(99):
        k = t - 40.9
        sp = 1.0 + k * 0.35
        p.update(al1=-40 + 30 * math.sin(k * 9 * sp), al2=-120 + 40 * math.sin(k * 9 * sp + 1),
                 ar1=40 - 30 * math.sin(k * 9 * sp + 3.1), ar2=120 - 40 * math.sin(k * 9 * sp + 4), look=(0, -1))
    elif t < FALL:
        u = seg(t, ws(99), ws(99) + 0.25, io)
        p.update(expr='strain', head=lerp(0, 12, u), torso=0, look=(0, -1),
                 ll1=-8 - 24 * u, ll2=-8 + 14 * u, lr1=8 + 24 * u, lr2=8 - 14 * u,
                 al1=lerp(-40, -20, u), al2=lerp(-120, 10, u), ar1=lerp(40, 20, u), ar2=lerp(120, -10, u))
        if t > 43.5:
            p.update(expr='dizzy', head=10 * math.sin(t * 20))
    else:
        u = seg(t, FALL, FALL + 0.28, qin)
        p.update(pivot='feet', rot=88 * u, expr='dead', al1=-100, al2=-110, ar1=100, ar2=110, ll1=-6, ll2=-6,
                 lr1=6, lr2=6, ground=None)
        j0 = joints_of(dict(p, rot=0, pivot='hip', y=0))
        p['y'] = SG - 6 - max(j0['ftl'][1], j0['ftr'][1])
    return p


@shot(40.90, 45.10)
def s16(c, t):
    cam = Cam([(40.9, dict(zoom=1.5, cx=540, cy=1180)), (ws(99), dict(zoom=1.52, cx=540, cy=1190)),
               (ws(99) + 0.2, dict(zoom=1.62, cx=540, cy=1170), 'eout'), (FALL, dict(zoom=1.55, cx=560, cy=1250)),
               (FALL + 0.4, dict(zoom=1.35, cx=650, cy=1300), 'eout'), (45.1, dict(zoom=1.33, cx=660, cy=1290))], [(43.62, 8, 0.2), (43.8, 8, 0.2), (43.98, 10, 0.2),
                                                           (FALL + 0.28, 24, 0.45)])
    cam.apply(c, t)
    street_bg(c, t)
    p = hero16(t)
    shadow(c, 540, SG, 150)
    j = figure(c, p, t)
    hx, hy = j['head']
    if t < 43.3:
        k = t - 40.9
        sp = 4.2 + k * 1.1
        for i, kind in enumerate(ITEMS):
            ph = (k * sp / 6.0 + i / 6.0) % 1.0
            side = -1 if ph < 0.5 else 1
            u = ph * 2 if ph < 0.5 else (ph - 0.5) * 2
            x = 540 + (lerp(-110, 110, u) if side < 0 else lerp(110, -110, u))
            y = (j['handl'][1] - 40) - (330 + 30 * math.sin(i)) * 4 * u * (1 - u) * (1 if side < 0 else 0.55)
            draw_item(c, kind, x, y, k * 300 + i * 60)
    elif t < FALL + 0.1:
        for i, kind in enumerate(ITEMS[:5]):
            t0 = 43.3
            land = 43.62 + i * 0.13
            if t < land:
                u = seg(t, t0, land, qin)
                x = 540 + (i - 2) * 50 * (1 - u)
                y = lerp(hy - 520 - i * 40, hy - 70, u)
                draw_item(c, kind, x, y, (t - t0) * 400 + i * 50)
            else:
                k = t - land
                draw_item(c, kind, hx + (i - 2) * 70 + k * 300 * (1 if i % 2 else -1),
                          hy - 70 - 300 * k + 1800 * k * k, k * 700)
                if k < 0.12:
                    S.burst(c, hx, hy - 60, 60, '#ffd23f', 7, 4)
    if t >= 43.62:
        S.stars_ring(c, hx, hy - 70, 80, t)
    if t >= FALL + 0.4:
        S.ghost(c, dict(hero(), x=520, y=0, ground=None), t, -(1280 - 260 * (t - FALL - 0.4)) * 0 +
                0, 0.5) if False else None
        rise = 120 + 340 * (t - FALL - 0.4)
        g = hero(x=j['hip'][0] - 40, ground=None, y=SG - 300 - rise)
        S.ghost(c, g, t, 0.0, 0.55 * min(1.0, (t - FALL - 0.4) * 4))


sfx(41.0, 'juggle', -8)
for _i in range(5):
    sfx(43.62 + _i * 0.13, 'squeak' if _i == 2 else 'bonk', -3 - _i)
sfx(FALL + 0.28, 'thud', -2)
sfx(FALL + 0.45, 'ghost', -6)


# ---------------------------------------------------------------------------------- SHOT 17: the purse
JX, PX = 600, 285


def purse_hand(pj):
    jj = joints_of(pj)
    return jj


def jess_purse(t, **kw):
    pj = jess(x=JX, facing=-1)
    jb = joints_of(pj)
    hold = (JX - 120, jb['sh'][1] + 120)
    pj.update(hl=hold, hl_w=1.0)
    pj.update(kw)
    return pj, hold


@shot(45.10, 47.30)
def s17(c, t):
    cam = Cam([(45.1, dict(zoom=1.22, cx=540, cy=1250)), (ws(105), dict(zoom=1.25, cx=560, cy=1260)),
               (ws(105) + 0.12, dict(zoom=1.6, cx=470, cy=1250), 'eout'), (47.3, dict(zoom=1.62, cx=470, cy=1250))],
              [(ws(105), 6, 0.2)])
    cam.apply(c, t)
    street_bg(c, t)
    ph = hero(x=PX, expr='dizzy' if t < 45.8 else 'confused', facing=0.6, look=(0.8, 0))
    shadow(c, PX, SG, 140)
    figure(c, ph, t)
    u = seg(t, 45.1, 45.9, lin)
    pj, hold = jess_purse(t)
    x = lerp(1300, JX, u)
    pj['x'] = x
    if u < 1:
        pj.update(walk=(1300 - x) / 290.0, walk_amp=1.0, hl_w=0.0)
    shadow(c, pj['x'], SG, 120)
    up = seg(t, ws(105) - 0.1, ws(105) + 0.15, back)
    if u >= 1:
        hp = (hold[0], lerp(hold[1], hold[1] - 140, up))
        pj.update(hl=hp)
    jj = figure(c, pj, t)
    hand = jj['handl']
    K.purse(c, hand[0], hand[1] + 46, 0.9)
    S.hands_on_top(c, pj, jj, 'l')
    if up > 0.5:
        S.sparkle(c, hand[0] + 60, hand[1] + 10, 30 * math.sin(seg(t, ws(105), ws(105) + 0.5) * math.pi), '#fff3a0')


sfx(45.2, 'heel_steps', -8)
sfx(ws(105), 'ting', -4)


# ------------------------------------------------------------------------------ SHOT 18: things from the purse
OPEN_T = ws(107)
PULLS = [('umbrella', ws(115) - 0.12, (905, SG - 150)), ('snacks', ws(116) - 0.1, (820, SG - 20)),
         ('chair', ws(118) - 0.15, (975, SG - 30)), ('couch', ws(121) - 0.12, (600, 1500))]


def draw_pulled(c, kind, x, y, sc, t, landed):
    if kind == 'umbrella':
        K.umbrella(c, x, y, 25 if landed else 0, sc * 0.75, 1.0 if sc > 0.6 else 0.0)
    elif kind == 'snacks':
        K.chips(c, x - 30 * sc * 0.8, y - 60 * sc * 0.8, -12, sc * 0.8)
        K.soda(c, x + 50 * sc * 0.8, y - 30 * sc * 0.8, 10, sc * 0.8)
    elif kind == 'chair':
        K.chair(c, x, y, sc * 0.8)
    elif kind == 'couch':
        K.couch(c, x, y, sc * 1.25)


@shot(47.30, 54.35)
def s18(c, t):
    cam = Cam([(47.3, dict(zoom=1.55, cx=470, cy=1260)), (ws(115) - 0.2, dict(zoom=1.5, cx=520, cy=1250)),
               (ws(115) + 0.3, dict(zoom=1.32, cx=600, cy=1240)), (ws(121) - 0.1, dict(zoom=1.32, cx=600, cy=1240)),
               (ws(121) + 0.35, dict(zoom=1.05, cx=560, cy=1190), 'eout'), (54.35, dict(zoom=1.07, cx=560, cy=1200))],
              [(PULLS[2][1] + 0.4, 8, 0.25), (ws(121) + 0.3, 30, 0.6)])
    cam.apply(c, t)
    street_bg(c, t)
    pj, hold = jess_purse(t)
    jb = joints_of(pj)
    hold = (hold[0], hold[1] - 140)
    pj.update(hl=hold)
    opening = (hold[0], hold[1] + 46)
    # couch lands behind everyone
    for kind, t0, dest in PULLS:
        if kind == 'couch' and t >= t0:
            u = seg(t, t0, t0 + 0.4, qin)
            sc = lerp(0.08, 1.0, eout(seg(t, t0, t0 + 0.25)))
            x = lerp(opening[0], dest[0], u)
            y = lerp(opening[1], dest[1], u) - 520 * 4 * u * (1 - u)
            sq = 1.0 if u < 1 else 1.0 - 0.18 * math.exp(-(t - t0 - 0.4) * 9) * math.cos((t - t0 - 0.4) * 30)
            K.couch(c, x, y, sc * 1.25, squash=sq)
            seat = y - 150 * sc * 1.25 * sq
            if u < 1:
                K.cat(c, x + 160 * sc, seat, 1.0 * sc, 0.0, 0.0, t)
            else:
                aw = seg(t, t0 + 0.4, t0 + 0.65)
                K.cat(c, x + 160 * sc, seat, 1.0 * sc, 0.6 + 0.4 * aw, -1.0 if (t * 2) % 2 < 1 else 1.0, t)
            if u >= 1:
                S.puff(c, dest[0] - 260, dest[1] - 20, 110, seg(t, t0 + 0.4, t0 + 1.1), seed=11)
                S.puff(c, dest[0] + 260, dest[1] - 20, 110, seg(t, t0 + 0.4, t0 + 1.1), seed=12)
    ph = hero(x=PX, expr='confused', facing=0.7, look=(0.8, 0.3))
    if t > PULLS[0][1]:
        ph.update(expr='shock')
    if t > PULLS[2][1] + 0.2:
        ph.update(expr='gasp', sweat=1.0)
    if t > ws(121) + 0.3:
        u = seg(t, ws(121) + 0.3, ws(121) + 0.6, back)
        ph.update(expr='scream', eye_pop=u, jaw=110 * u, look=(0.9, 0))
    shadow(c, PX, SG, 140)
    figure(c, ph, t)
    # Jessica's free hand dips into the purse and pulls things out
    reach = None
    for kind, t0, dest in PULLS:
        if t0 - 0.45 <= t < t0 + 0.1:
            u = seg(t, t0 - 0.45, t0 - 0.15, io)
            v = seg(t, t0 - 0.1, t0 + 0.1, io)
            reach = (opening[0] + 10, lerp(opening[1] + 5, opening[1] - 120, v)) if u >= 1 else \
                (lerp(jb['handr'][0], opening[0] + 10, u), lerp(jb['handr'][1], opening[1] + 5, u))
    if reach is not None:
        pj.update(hr=reach, hr_w=1.0)
    if t >= OPEN_T:
        pj['expr'] = 'smile'
    shadow(c, JX, SG, 120)
    jj = figure(c, pj, t)
    op = seg(t, OPEN_T, OPEN_T + 0.25, back)
    K.purse(c, opening[0], opening[1], 0.9, open_=op)
    S.hands_on_top(c, pj, jj, 'l')
    for kind, t0, dest in PULLS:
        if kind == 'couch' or t < t0:
            continue
        u = seg(t, t0 + 0.15, t0 + 0.55, qin)
        sc = lerp(0.1, 1.0, eout(seg(t, t0, t0 + 0.22)))
        x = lerp(opening[0], dest[0], u)
        y = lerp(opening[1] - 60, dest[1], u) - 260 * 4 * u * (1 - u)
        draw_pulled(c, kind, x, y, sc, t, u >= 1)
        if t < t0 + 0.2:
            S.burst(c, opening[0], opening[1] - 20, 70 * (1 - seg(t, t0, t0 + 0.2)), '#fff3a0', 8, 4)
    if ws(121) + 0.3 <= t:
        S.icon(c, '!!', PX + 10, 1000, 0.9, t)


sfx(OPEN_T, 'zip', -6)
for _k, _t0, _d in PULLS:
    sfx(_t0, 'pop', -4)
sfx(PULLS[0][1] + 0.2, 'fwump', -6)
sfx(PULLS[2][1] + 0.55, 'thud_soft', -6)
sfx(ws(121) + 0.28, 'boom', 0)
sfx(ws(121) + 0.32, 'scream_short', -6)
sfx(ws(121) + 0.62, 'meow', -6)


# --------------------------------------------------------------------------- SHOT 19: the purse looked back
SUCK0, SUCK1 = 57.3, 57.85


def purse_closeup(c, t):
    c.clear(C('#1b1430'))
    cx, cy = S.W / 2, 1150
    S.oval(c, cx, cy, 470, 260, '#140b2e', 14)
    rng = np.random.default_rng(3)
    for k in range(70):
        a = rng.uniform(0, 2 * math.pi) + t * (0.4 + (k % 5) * 0.1)
        rr = rng.uniform(20, 440)
        x, y = cx + math.cos(a) * rr, cy + math.sin(a) * rr * 0.52
        S.sparkle(c, x, y, rng.uniform(4, 12), '#fff6c8', 0.9)
    c.drawCircle(cx, cy, 70, fill('#6a3cff', 0.35))
    e = seg(t, 56.35, 56.55, back)
    blink = 1.0 - (math.sin(seg(t, 56.85, 57.05) * math.pi) if t < 57.05 else 0.0)
    if e > 0:
        for sx in (-1, 1):
            S.oval(c, cx + sx * 140, cy - 10, 90, 90 * e * blink, '#ffffff', 8)
            c.drawCircle(cx + sx * 140 + 10, cy - 10, 40 * e * min(1, blink * 1.5), fill(INK))
            c.drawCircle(cx + sx * 140 + 24, cy - 26, 12 * e * min(1, blink * 1.5), fill('#ffffff'))
    S.oval(c, cx, cy, 470, 260, None, 16, '#7a3fd0')
    S.oval(c, cx, cy, 486, 276, None, 10)


@shot(54.35, 58.40)
def s19(c, t):
    if 55.3 <= t < 57.2:
        purse_closeup(c, t)
        return
    cam = Cam([(54.35, dict(zoom=1.55, cx=470, cy=1230)), (55.3, dict(zoom=1.7, cx=460, cy=1220)),
               (57.2, dict(zoom=1.55, cx=470, cy=1230)), (58.4, dict(zoom=1.5, cx=490, cy=1240))],
              [(SUCK0, 10, 0.6)])
    cam.apply(c, t)
    street_bg(c, t)
    K.couch(c, 600, 1500, 1.25)
    K.cat(c, 760, 1500 - 150 * 1.25, 1.0, 1.0, -0.8 if t < 56.4 else (-1.0 if t < 57.3 else 0.9), t)
    draw_pulled(c, 'chair', 975, SG - 30, 1.0, t, True)
    draw_pulled(c, 'umbrella', 905, SG - 150, 1.0, t, True)
    draw_pulled(c, 'snacks', 820, SG - 20, 1.0, t, True)
    pj, hold = jess_purse(t, expr='smile')
    hold = (hold[0] - 40, hold[1] - 120)
    pj.update(hl=hold)
    opening = (hold[0], hold[1] + 46)
    # hero leans over the purse
    lean = seg(t, 54.4, 54.9, io)
    ph = hero(x=PX + 90 * lean, expr='curious' if False else 'confused', torso=24 * lean, head=10 * lean,
              facing=0.8, look=(0.6, 0.9))
    if t >= 57.2:
        ph.update(expr='panic', sweat=1.0, look=(0.7, 0.8), eye_pop=0.0)
    shadow(c, ph['x'], SG, 140)
    if t < SUCK0:
        figure(c, ph, t)
    elif t < SUCK1:
        u = seg(t, SUCK0, SUCK1, ein)
        jh = joints_of(ph)
        c.save()
        c.translate(opening[0], opening[1])
        c.scale(lerp(1.0, 0.04, u), lerp(1.0, 0.25, u))
        c.rotate(lerp(0, 60, u))
        c.translate(-opening[0], -opening[1])
        q = dict(ph, expr='scream', eye_pop=0.6, al1=-150, al2=-160, ar1=150, ar2=160)
        figure(c, q, t)
        c.restore()
        S.speed_lines(c, opening[0] - 250, opening[1] - 250, opening[0] - 40, opening[1] - 20, 4, 80)
    if t >= SUCK1 and t < 58.2:
        S.puff(c, opening[0], opening[1] - 30, 40, seg(t, SUCK1 + 0.15, SUCK1 + 0.5), '#ffffff', 5, 21)
    jj = figure(c, pj, t)
    shut = 1.0 if t < SUCK1 else 1.0 - seg(t, SUCK1, SUCK1 + 0.12)
    K.purse(c, opening[0], opening[1], 0.9, open_=shut, glow=1.0, t=t)
    S.hands_on_top(c, pj, jj, 'l')
    if t >= SUCK1 + 0.15:
        pj2 = dict(pj)
    if SUCK1 + 0.15 <= t < SUCK1 + 0.6:
        u = seg(t, SUCK1 + 0.15, SUCK1 + 0.6)
        c.drawCircle(opening[0] + 30, opening[1] - 30 - 60 * u, 18 + 10 * u, stroke('#a8d8ff', 5, 1 - u))


sfx(54.45, 'lean', -10)
sfx(55.3, 'cosmic', -6)
sfx(56.35, 'eyes_open', -4)
sfx(SUCK0, 'slurp', 0)
sfx(SUCK1 + 0.18, 'burp', -4)


# -------------------------------------------------------------------------------- SHOT 20: it was a dream
BED_HIP = (430, 1302)


def boy_bed(t):
    p = P(x=BED_HIP[0], y=BED_HIP[1], s=0.95, ground=None, ll1=90, ll2=92, lr1=86, lr2=90, **BOY_PJ)
    up = seg(t, ws(132) - 0.05, ws(132) + 0.13, back)
    p.update(torso=lerp(-90, 0, up), head=lerp(0, -6, up), expr='sleep' if t < ws(132) - 0.05 else 'gasp',
             sweat=1.0 if t >= ws(132) else 0.0)
    p.update(al1=lerp(82, -30, up), al2=lerp(86, -10, up), ar1=lerp(98, 30, up), ar2=lerp(94, 10, up))
    if t < ws(132) - 0.05:
        p['head'] = 6 * math.sin(t * 12)
    if t >= ws(134) - 0.1:
        u = seg(t, ws(134) - 0.1, ws(134) + 0.2, io)
        jh = joints_of(p)
        hx, hy = jh['head']
        p.update(hl=(hx - 50, hy - 40), hr=(hx + 50, hy - 40), hl_w=u, hr_w=u, arms_front=True,
                 expr='confused' if t < ws(137) else 'relief')
    return p


def boy_jump(t):
    t0, t1 = ws(138) - 0.05, ws(141) + 0.15
    u = seg(t, t0, t1, lin)
    p = P(x=lerp(BED_HIP[0], 610, u), y=0, s=0.95, ground=None, expr='happy', **BOY_PJ)
    h = 4 * u * (1 - u) * 330
    y0 = BED_HIP[1]
    y1 = joints_of(dict(p, ground=1600))['hip'][1]
    p.update(y=lerp(y0, y1, u) - h, al1=-160, al2=-175 if u < 0.6 else -170, ar1=40 + 120 * u, ar2=170 * min(1, u * 2),
             ll1=-30, ll2=10, lr1=30, lr2=-10)
    if u >= 1:
        k = t - t1
        p.update(ground=1600, y=0, al1=-150, al2=-170, ar1=150 + 10 * math.sin(k * 20), ar2=175, ll1=-8, ll2=-8,
                 lr1=8, lr2=8)
    return p


@shot(58.40, 61.50)
def s20(c, t):
    cam = Cam([(58.4, dict(zoom=1.75, cx=360, cy=1230)), (ws(132), dict(zoom=1.8, cx=370, cy=1210)),
               (ws(138), dict(zoom=1.7, cx=400, cy=1200)), (ws(140), dict(zoom=1.32, cx=640, cy=1240), 'eout'),
               (61.5, dict(zoom=1.3, cx=650, cy=1260))], [(ws(132), 12, 0.3)])
    cam.apply(c, t)
    from ep import bedroom_set
    bedroom_set(c, t, mirror=True)
    jumping = t >= ws(138) - 0.05
    if not jumping:
        p = boy_bed(t)
        j = figure(c, p, t)
        asleep = t < ws(132) - 0.05
        if asleep:
            K.blanket_body(c, max(j['shl'][0], j['shr'][0]) + 22, 586, 1330, '#7fa8ff', chest=78, legs=50)
            figure(c, dict(p, only_arms=True), t, j)
        else:
            K.blanket_body(c, BED_HIP[0] - 12, 586, 1330, '#7fa8ff', chest=56, legs=50)
        if t < ws(132):
            S.icon(c, '!', 250, 1120, 0.5, t) if False else None
        if ws(132) <= t < ws(132) + 0.5:
            hx, hy = j['head']
            for k in range(4):
                u = seg(t, ws(132), ws(132) + 0.5)
                a = math.radians(-150 + k * 40)
                S.sweat(c, hx + math.cos(a) * (70 + 60 * u), hy + math.sin(a) * (70 + 60 * u), 0.8, 0)
    else:
        flat = seg(t, ws(138) - 0.05, ws(138) + 0.25, eout)
        K.blanket_body(c, BED_HIP[0] - 12, 586, 1330, '#7fa8ff', chest=lerp(56, 22, flat), legs=lerp(50, 16, flat),
                       feet=flat < 0.5)
        p = boy_jump(t)
        if t > ws(141) + 0.15:
            shadow(c, 610, 1600, 120)
        from ep import AXIS, MIRROR, reflect
        g = (MIRROR[0] + 22, MIRROR[1] + 22, MIRROR[2] - 44, MIRROR[3] - 44)
        reflect(c, g, AXIS, lambda cc: figure(cc, p, t))
        K.mirror_shine(c, g)
        figure(c, p, t)
        if t >= ws(140):
            for k in range(5):
                a = k * 1.25 + t * 2
                S.sparkle(c, p['x'] + math.cos(a) * 200, 1050 + math.sin(a) * 160, 20, '#ffd23f')


sfx(ws(132) - 0.05, 'gasp_wake', -2)
sfx(ws(134), 'pat', -10)
sfx(ws(137), 'relief_ding', -6)
sfx(ws(138), 'jump', -6)
sfx(ws(141) + 0.15, 'cheer_pop', -4)


# ----------------------------------------------------------------------------- SHOT 21: chores at light speed
MOMX = 600


def living_set(c, plant=True):
    K.living(c, 1560)
    if plant:
        K.plant(c, 90, 1560, 1.1)
    S.line(c, 990, 1560, 990, 1160, 10, '#55535e')
    S.shape(c, [(930, 1160), (1050, 1160), (1020, 1060), (960, 1060)], '#ffe27a', 6)


def mom_pose(t, **kw):
    p = P(x=MOMX, y=0, s=1.0, ground=1600, facing=-1, expr='deadpan', **MOM)
    p.update(kw)
    return p


@shot(61.50, 64.80)
def s21(c, t):
    cam = Cam([(61.5, dict(zoom=1.2, cx=540, cy=1250)), (63.5, dict(zoom=1.22, cx=540, cy=1250)),
               (63.62, dict(zoom=1.5, cx=520, cy=1230), 'eout'), (64.8, dict(zoom=1.55, cx=520, cy=1230))],
              [(61.86, 8, 0.2)])
    cam.apply(c, t)
    living_set(c)
    grab = 61.92
    # mom
    sweep = math.sin(t * 6)
    if t < 61.74:
        pass
    if t < grab:
        grip = (MOMX - 40 + 30 * sweep, 1330)
        bang = -18 + 10 * sweep
        r_ = math.radians(bang)
        low = (grip[0] - math.sin(r_) * 120, grip[1] + math.cos(r_) * 120)
        pm = mom_pose(t, hr=grip, hl=low, hr_w=1, hl_w=1, expr='deadpan')
    else:
        pm = mom_pose(t, expr='shock', look=(-0.6 if (t * 3) % 2 < 1 else 0.6, 0))
        if t > 63.6:
            pm.update(expr='gasp', look=(-0.6, 0), eye_pop=0.0)
    shadow(c, MOMX, 1600, 120)
    jm = figure(c, pm, t)
    if t < grab:
        K.broom(c, grip[0], grip[1], bang, 1.0)
        S.hands_on_top(c, pm, jm, 'lr')
    # boy
    if t < 61.74:
        return
    if t < grab:
        u = seg(t, 61.74, 61.86, eout)
        x = lerp(-250, 330, u)
        pb = P(x=x, y=0, s=0.95, ground=1600, expr='happy', run_amp=1.0, walk=t * 6, torso=20 * (1 - u), **BOY_PJ)
        S.speed_lines(c, x - 380, 1350, x - 90, 1350, 5, 240)
        figure(c, pb, t)
        return
    if t < 63.55:
        k = t - grab
        x = 540 + 380 * math.sin(k * 9)
        for g in range(4):
            xg = 540 + 380 * math.sin((k - g * 0.025) * 9)
            pb = P(x=xg, y=0, s=0.95, ground=1600, expr='grin', torso=-14 * math.cos((k - g * 0.025) * 9),
                   run_amp=1.0, walk=(k - g * 0.025) * 5, alpha=1.0 if g == 0 else 0.35 - g * 0.08, **BOY_PJ)
            jb = figure(c, pb, t)
            if g == 0:
                K.broom(c, jb['handr'][0], jb['handr'][1], 30 * math.cos(k * 9), 0.95)
        S.puff(c, x, 1580, 120, (k * 2.2) % 1.0, '#efe7dc', 6, int(k * 2.2) + 30)
        for k2 in range(5):
            sx = 120 + k2 * 200
            if (k * 5 + k2) % 3 < 1.2:
                S.sparkle(c, sx, 1420 - (k2 % 2) * 300, 22, '#ffffff')
        return
    pb = P(x=400, y=0, s=0.95, ground=1600, expr='grin', facing=0.6, **BOY_PJ)
    jb = joints_of(pb)
    pb.update(hr=(500, 1300), hl=(460, 1380), hr_w=1, hl_w=1)
    jb = figure(c, pb, t)
    K.teacup(c, jb['handr'][0] + 8, jb['handr'][1] - 18, 1.0, 1.0, t)
    K.flower(c, jb['handl'][0], jb['handl'][1] + 10, 1.0)
    S.hands_on_top(c, pb, jb, 'lr')
    S.sparkle(c, 640, 1150, 24 * abs(math.sin(t * 6)), '#ffd23f')


sfx(61.74, 'zip_in', -4)
sfx(grab_t := 61.92, 'swipe', -6)
sfx(62.0, 'speed_clean', -4)
sfx(63.55, 'skid', -6)
sfx(63.62, 'ting', -6)


# ------------------------------------------------------------------------------------- SHOT 22: she fainted
FAINT0 = ws(156) - 0.05


@shot(64.80, 66.30)
def s22(c, t):
    cam = Cam([(64.8, dict(zoom=1.55, cx=520, cy=1230)), (FAINT0, dict(zoom=1.55, cx=530, cy=1240)),
               (FAINT0 + 0.35, dict(zoom=1.12, cx=640, cy=1320), 'eout'), (66.3, dict(zoom=1.12, cx=640, cy=1320))],
              [(FAINT0 + 0.3, 20, 0.4)])
    cam.apply(c, t)
    living_set(c)
    u = seg(t, FAINT0, FAINT0 + 0.3, qin)
    pm = mom_pose(t, expr='dizzy' if t < FAINT0 + 0.05 else 'dead', pivot='feet', rot=88 * u, ground=None,
                  al1=-17, al2=-9, ar1=17, ar2=9)
    j0 = joints_of(dict(pm, rot=0, pivot='hip', y=0))
    pm['y'] = 1600 - max(j0['ftl'][1], j0['ftr'][1]) - 6
    if u >= 1:
        k = t - FAINT0 - 0.3
        pm['y'] -= 14 * abs(math.sin(k * 16)) * math.exp(-k * 8)
    shadow(c, MOMX + 200 * u, 1600, 120 + 120 * u)
    figure(c, pm, t)
    k = t - 64.8
    pb = P(x=400, y=0, s=0.95, ground=1600, expr='grin' if t < FAINT0 + 0.3 else 'panic', facing=0.6, **BOY_PJ)
    pb.update(hr=(500, 1300), hl=(460 + (30 * math.sin(t * 25) if t > FAINT0 + 0.4 else 0), 1380 -
                                       (60 if t > FAINT0 + 0.4 else 0)), hr_w=1, hl_w=1)
    if t > FAINT0 + 0.3:
        pb['sweat'] = 1.0
    jb = figure(c, pb, t)
    K.teacup(c, jb['handr'][0] + 8, jb['handr'][1] - 18, 1.0, 1.0, t)
    K.flower(c, jb['handl'][0], jb['handl'][1] + 10, 1.0)
    S.hands_on_top(c, pb, jb, 'lr')
    if t > FAINT0 + 0.35:
        S.icon(c, '!', jb['head'][0] + 70, jb['head'][1] - 90, 0.8, t)
        S.stars_ring(c, MOMX + 330, 1520, 60, t, 3, 16)


sfx(FAINT0, 'faint_whistle', -6)
sfx(FAINT0 + 0.3, 'thud', -2)
sfx(FAINT0 + 0.5, 'fan', -10)


# ------------------------------------------------------------------------------------ SHOT 23: respect
@shot(66.30, 68.55)
def s23(c, t):
    cam = Cam([(66.3, dict(zoom=2.0, cx=540, cy=1150)), (68.55, dict(zoom=2.15, cx=540, cy=1140))])
    cam.apply(c, t)
    living_set(c)
    pb = P(x=540, y=0, s=0.95, ground=1600, expr='determined', **BOY_PJ)
    jb = joints_of(pb)
    hx, hy = jb['head']
    sal = seg(t, ws(158) - 0.15, ws(158) + 0.1, back)
    pb.update(hr=(hx + 40, hy - 52), hr_w=sal, ar_bend=-1, tears=0.0)
    figure(c, pb, t)
    if t >= ws(158) + 0.2:
        u = seg(t, ws(158) + 0.2, ws(159) + 0.4)
        S.sweat(c, hx - 22, hy - 2 + 70 * u, 0.6, 0, 1.0) if False else None
        c.drawCircle(hx - 26, hy + 2 + 80 * u, 7, fill('#4fb3ff'))
        c.drawCircle(hx - 26, hy + 2 + 80 * u, 7, stroke(INK, 2.5))
    if t >= ws(159) - 0.05:
        for k in range(7):
            u = (t - ws(159) + 0.05) * 0.8 + k * 0.13
            x = 540 + math.sin(k * 2.4) * 260 + math.sin(u * 5 + k) * 20
            y = 1350 - u * 520
            S.heart(c, x, y, 22 + 6 * (k % 3), '#ff3d6e', 4)


sfx(ws(158) - 0.1, 'salute', -6)
sfx(ws(159), 'aww', -6)


# --------------------------------------------------------------------------------- SHOT 24: every day?!
@shot(68.55, TOTAL)
def s24(c, t):
    cam = Cam([(68.55, dict(zoom=0.96, cx=560, cy=1250)), (TOTAL, dict(zoom=0.98, cx=560, cy=1260))],
              [(69.1, 14, 0.35)])
    cam.apply(c, t)
    living_set(c, plant=False)
    pm = mom_pose(t, expr='dead', pivot='feet', rot=88, ground=None)
    j0 = joints_of(dict(pm, rot=0, pivot='hip', y=0))
    pm['y'] = 1600 - max(j0['ftl'][1], j0['ftr'][1]) - 6
    shadow(c, MOMX + 200, 1600, 240)
    figure(c, pm, t)
    u = seg(t, 68.75, 69.1, qin)
    pb = P(x=440, y=0, s=0.86, ground=None, pivot='feet', rot=-88 * u, expr='dead', back=u > 0.6,
           al1=-17, al2=-9, ar1=17, ar2=9, **BOY_PJ)
    j0 = joints_of(dict(pb, rot=0, pivot='hip', y=0))
    pb['y'] = 1610 - max(j0['ftl'][1], j0['ftr'][1]) - 6
    if u >= 1:
        k = t - 69.1
        pb['y'] -= 10 * abs(math.sin(k * 16)) * math.exp(-k * 8)
        fl = seg(t, ws(165) - 0.1, ws(165) + 0.2, back)
        pb.update(ar1=lerp(17, 92, fl), ar2=lerp(9, 92, fl))
    shadow(c, 440 - 190 * u, 1610, 110 + 110 * u)
    jb = figure(c, pb, t)
    if t >= ws(165) - 0.1:
        fl = seg(t, ws(165) - 0.1, ws(165) + 0.2, back)
        hx, hy = jb['handr']
        c.drawLine(hx, hy, hx, hy - 190 * fl, stroke('#8d5e3b', 9))
        w = math.sin(t * 14) * 16
        S.shape(c, [(hx, hy - 190 * fl), (hx + 110 * fl, hy - 160 * fl + w), (hx, hy - 125 * fl)], '#ffffff', 5)
        S.hands_on_top(c, pb, jb, 'r')


sfx(68.8, 'collapse', -6)
sfx(69.1, 'thud', -4)
sfx(ws(165) - 0.05, 'flag', -8)
