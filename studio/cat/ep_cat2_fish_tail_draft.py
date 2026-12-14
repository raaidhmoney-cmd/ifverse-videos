"""IF I WERE A CAT - part B: rapid fire (rules 8-19), the ending and the rule-20 twist (55.9 - 100.06 s)."""
import math

import numpy as np
import skia

import ep_cat as A
from common import (CG, E1, GAG, K, PC, Q, RAPID0, RAPID1, S, TAIL0, TOTAL, big_text, gag_t0, kitty, lump, mom,
                    night, say, sfx, shot, solve_cat, ws, we, BOY, MOM)
from stick import C, Cam, back, clamp, eout, ein, elastic, fill, io, lerp, lin, qin, qout, seg, smooth, stroke

IMPACTS = []
STICKERS = []
LABELS = []
BANNER20 = (TAIL0 + 0.02, TAIL0 + 1.1)


def soft(c, x, y, w):
    PC.soft_shadow(c, x, y, w)


def draw_cat(c, p, t, x, y, rot):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    j = Q.cat(c, p, t)
    c.restore()
    return j


def to_world(pt, x, y, rot):
    r = math.radians(rot)
    return x + pt[0] * math.cos(r) - pt[1] * math.sin(r), y + pt[0] * math.sin(r) + pt[1] * math.cos(r)


def to_local(pt, x, y, rot):
    r = math.radians(-rot)
    dx, dy = pt[0] - x, pt[1] - y
    return dx * math.cos(r) - dy * math.sin(r), dx * math.sin(r) + dy * math.cos(r)


def leg_ik(root, tgt, l1, l2, dr, bend=1):
    """Angles (quad convention: 0 = down, + towards the face) putting a paw on tgt."""
    dx, dy = tgt[0] - root[0], tgt[1] - root[1]
    d = clamp(math.hypot(dx, dy), abs(l1 - l2) + 0.5, l1 + l2 - 0.5)
    base = math.degrees(math.atan2(dx * dr, dy))
    al = math.degrees(math.acos(clamp((l1 * l1 + d * d - l2 * l2) / (2 * l1 * d), -1, 1)))
    a1 = base + bend * al
    r1 = math.radians(a1)
    kx, ky = root[0] + dr * math.sin(r1) * l1, root[1] + math.cos(r1) * l1
    a2 = math.degrees(math.atan2((tgt[0] - kx) * dr, tgt[1] - ky))
    return a1, a2


def paws_on(p, t, tgt_local, legs=('fn', 'ff', 'bn', 'bf'), spread=8.0):
    """Point the given legs at a local target (cat space)."""
    j = solve_cat(dict(p, x=0, y=0, ground=None), t)
    s = p['s']
    dr = p['dir']
    for k, leg in enumerate(legs):
        root = j['fr'] if leg[0] == 'f' else j['br']
        if leg.endswith('f'):
            root = (root[0] + dr * 6 * s, root[1] - 4 * s)
        l1, l2 = (44 * s, 42 * s) if leg[0] == 'f' else (46 * s, 46 * s)
        tg = (tgt_local[0] + (k - 1.5) * spread, tgt_local[1])
        a1, a2 = leg_ik(root, tg, l1, l2, dr, 1 if leg[0] == 'f' else -1)
        p[leg + '1'], p[leg + '2'] = a1, a2
    return p


def wall_shelf(c, x0, y, w=220):
    S.rrect(c, x0, y, w, 22, 6, '#a8744c', 5)
    for k in (x0 + 30, x0 + w - 30):
        S.shape(c, [(k - 4, y + 22), (k + 4, y + 22), (k + 4, y + 70), (k - 30, y + 22)], '#8d5e3b', 4)


def yard(c):
    PC.grad_rect(c, skia.Rect.MakeLTRB(-900, -900, 2000, 1560), '#8fd3ff', '#d9f3ff')
    for k, (x, r) in enumerate(((120, 160), (430, 210), (820, 180), (1100, 150))):
        c.drawCircle(x, 1180 - r * 0.3, r, fill('#7cc68e'))
        c.drawCircle(x, 1180 - r * 0.3, r, stroke('#141418', 6))
    c.drawCircle(860, 420, 70, fill('#ffd84a'))
    for x in range(-200, 1400, 70):
        S.shape(c, [(x, 1560), (x, 1150), (x + 30, 1120), (x + 60, 1150), (x + 60, 1560)], '#d9a15c', 5)
    S.rrect(c, -300, 1230, 1800, 24, 4, '#b5743f', 5)
    S.rrect(c, -300, 1440, 1800, 24, 4, '#b5743f', 5)
    PC.grad_rect(c, skia.Rect.MakeLTRB(-900, 1560, 2000, 2800), '#7ccf6a', '#4fa64a')
    S.line(c, -900, 1560, 2000, 1560, 6)
    rng = np.random.default_rng(3)
    for k in range(60):
        x = rng.uniform(-200, 1300)
        y = rng.uniform(1580, 2000)
        c.drawLine(x, y, x + 6, y - 18, stroke('#3f8f3c', 4))


def desk(c, x, top, w=480):
    S.rrect(c, x - w / 2, top, w, 30, 8, '#a8744c', 7)
    for lx in (x - w / 2 + 26, x + w / 2 - 26):
        S.line(c, lx, top + 30, lx, CG - 20, 12, '#8d5e3b')


def tall_glass(c, x, base, h=118, w=62, water=0.6, a_front=1.0):
    """Glass of water standing on a table: translucent so a head inside shows through."""
    top = base - h
    S.shape(c, [(x - w / 2, top), (x + w / 2, top), (x + w / 2 - 6, base), (x - w / 2 + 6, base)], '#dff3ff', 0,
            alpha=0.35 * a_front)
    wy = base - h * water
    S.shape(c, [(x - w / 2 + 2, wy), (x + w / 2 - 2, wy), (x + w / 2 - 6, base), (x - w / 2 + 6, base)], '#6fc3ff',
            0, alpha=0.45 * a_front)
    pa = S.path_of([(x - w / 2, top), (x - w / 2 + 6, base), (x + w / 2 - 6, base), (x + w / 2, top)])
    c.drawPath(pa, stroke('#141418', 5))
    c.drawLine(x - w / 2 + 12, top + 14, x - w / 2 + 16, base - 16, stroke('#ffffff', 5, 0.8))


# ============================================================================== RAPID FIRE title (55.9 - 56.9)
@shot(RAPID0, gag_t0(0))
def s_rapid(c, t):
    u = t - RAPID0
    c.clear(C('#ffd23f'))
    c.save()
    c.translate(540, 960)
    c.rotate(u * 40)
    for k in range(18):
        a = k * 20
        c.save()
        c.rotate(a)
        S.shape(c, [(0, 0), (1500, -130), (1500, 130)], '#ffc400' if k % 2 else '#ffb000', 0)
        c.restore()
    c.restore()
    for k in range(2):
        sx = 220 if k == 0 else 860
        c.save()
        c.translate(sx, 1200)
        c.rotate(-12 if k == 0 else 12)
        c.scale(1.2, 1.2)
        S.shape(c, [(0, -170), (-70, 10), (-5, 10), (-40, 170), (80, -40), (10, -40), (40, -170)], '#ffffff', 8)
        c.restore()
    big_text(c, 'RAPID', 540, 820, 190, '#ff2d55', -6, seg(t, RAPID0, RAPID0 + 0.2))
    big_text(c, 'FIRE!', 540, 1030, 220, '#ffffff', -6, seg(t, RAPID0 + 0.12, RAPID0 + 0.32))
    v = seg(t, RAPID0 + 0.35, RAPID0 + 0.5)
    if v > 0:
        c.save()
        c.translate(540, 1250)
        c.scale(back(v), back(v))
        S.rrect(c, -300, -60, 600, 104, 52, '#141418', 0)
        S.text(c, '12 MORE RULES', 0, 16, 56, '#ffd23f', outline=0)
        c.restore()
    p = kitty(x=520, y=0, s=1.2, dir=1, ground=2000 - 230 * eout(seg(t, RAPID0 + 0.25, RAPID0 + 0.5)),
              **Q.stand(expr='excited', facing=0.0, eye_pop=0.5))
    Q.cat(c, p, t)


sfx(RAPID0, 'whoosh_up', -4)
sfx(RAPID0 + 0.05, 'bass_hit', -6)
sfx(RAPID0 + 0.15, 'ding', -6)
sfx(RAPID0 + 0.4, 'boing', -10)

# ============================================================================================ #8 BATH = WAR
T8 = gag_t0(0)
TUB_X, TUB_G = 520, 1600
WATER_TOP = TUB_G - 230 + 50
CAT8_X = 640
MOM8 = 840
SPLASH8 = T8 + 0.95
AFTER8 = T8 + 1.85


def cat8_hold(u):
    cy = lerp(1185, 1262, seg(u, 0.0, 0.95, io))
    p = kitty(x=0, y=0, s=1.0, dir=1, ground=None, expr='scream', mouth='hiss', claws=1.0, puff=0.6, ears=1.0,
              eye_pop=0.6 + 0.4 * math.sin(u * 20), fn1=45 + 12 * math.sin(u * 30), fn2=60, ff1=140, ff2=120,
              bn1=-60 + 15 * math.sin(u * 26), bn2=-80, bf1=-120, bf2=-100, tail_a=-10, tail_curl=-40,
              tail_wave=40)
    return p, CAT8_X, cy


@shot(T8, T8 + GAG)
def s_bath(c, t):
    u = t - T8
    cam = Cam([(T8, dict(zoom=1.32, cx=600, cy=1270)), (SPLASH8, dict(zoom=1.4, cx=600, cy=1280)),
               (AFTER8, dict(zoom=1.42, cx=610, cy=1290)), (AFTER8 + 0.12, dict(zoom=1.6, cx=620, cy=1330), 'eout'),
               (T8 + GAG, dict(zoom=1.62, cx=620, cy=1330))], [(SPLASH8, 22, 0.5), (AFTER8, 10, 0.25)])
    cam.apply(c, t)
    PC.bathroom(c)
    soft(c, TUB_X, TUB_G + 4, 280)
    PC.bathtub(c, TUB_X, TUB_G, 1.0, 0, t)
    wet = clamp((t - SPLASH8) / 0.3)
    hair_wild = 1.0 if t >= SPLASH8 + 0.3 else 0.0
    if t < SPLASH8:
        p, x, y = cat8_hold(u)
        draw_cat(c, p, t, x, y, -90)
        chest = (x + 28, y - 52)
        pm = mom(x=MOM8, expr='determined', facing=-1, hr=chest, hl=(chest[0] - 14, chest[1] + 8), hr_w=1, hl_w=1)
        jm = S.figure(c, pm, t)
        S.hands_on_top(c, pm, jm, 'lr')
        if u > 0.2:
            say(c, 'NOOO!', x - 150, y - 200, 40, seg(u, 0.2, 0.35), tail=(1, 1))
    elif t < AFTER8:
        k = t - SPLASH8
        cx, cy = CAT8_X - 20, 1300
        for i in range(9):
            a = i * 0.7 + k * 14
            r = 110 + 30 * math.sin(k * 9 + i)
            c.drawCircle(cx + math.cos(a) * r * 0.9, cy + math.sin(a) * r * 0.55, 70 + 12 * math.sin(i + k * 7),
                         fill('#e9f6ff'))
            c.drawCircle(cx + math.cos(a) * r * 0.9, cy + math.sin(a) * r * 0.55, 70 + 12 * math.sin(i + k * 7),
                         stroke('#7fb8d6', 5))
        rng = np.random.default_rng(int(k * 12))
        for i in range(5):
            a = rng.uniform(0, 2 * math.pi)
            x0, y0 = cx + math.cos(a) * 60, cy + math.sin(a) * 40
            c.drawLine(x0, y0, x0 + math.cos(a) * 110, y0 + math.sin(a) * 80, stroke('#141418', 26))
            c.drawLine(x0, y0, x0 + math.cos(a) * 110, y0 + math.sin(a) * 80, stroke('#c98a52', 16))
        for i in range(3):
            S.burst(c, cx + rng.uniform(-150, 150), cy + rng.uniform(-120, 80), 34, '#ffd23f', 6, 4)
        c.save()
        c.clipRect(skia.Rect.MakeLTRB(-900, -900, 2000, TUB_G + 30))
        PC.water_drops(c, cx, cy - 40, (k * 1.7) % 1.0, 16, 600, 4 + int(k * 1.7))
        c.restore()
        pm = mom(x=MOM8 + 40 * eout(seg(k, 0, 0.2)), expr='shock', facing=-1, torso=10, eye_pop=0.8,
                 al1=-150, al2=-170, ar1=150, ar2=175, wild=hair_wild, dress='#3f8f5f')
        S.figure(c, pm, t)
        PC.water_drops(c, MOM8 + 20, 1150, (k * 2.3) % 1.0, 10, 300, 9 + int(k * 2.3))
    else:
        k = t - AFTER8
        p = kitty(x=TUB_X - 40, y=0, s=1.0, dir=1, ground=TUB_G - 40, **Q.sit(expr='deadpan', look=(0.0, 0.0),
                                                                               facing=0.0, ears=0.8, wet=1.0))
        Q.cat(c, p, t)
        c.save()
        cl = skia.Path()
        cl.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(TUB_X - 260 + 18, TUB_G - 230 + 18, 520 - 36, 194), 48,
                                          48))
        c.clipPath(cl, skia.ClipOp.kIntersect, True)
        c.drawRect(skia.Rect.MakeLTRB(TUB_X - 300, WATER_TOP + 10, TUB_X + 300, TUB_G), fill('#8fd6ff', 0.75))
        c.restore()
        S.rrect(c, TUB_X - 260, TUB_G - 230, 520, 230, 60, None, 8)
        pm = mom(x=MOM8 + 40, expr='deadpan', facing=-1, wild=1.0, dress='#3f8f5f', look=(-0.3, 0))
        jm = S.figure(c, pm, t)
        for i in range(4):
            yy = jm['head'][1] + 40 + ((k * 300 + i * 60) % 260)
            c.drawCircle(jm['head'][0] - 40 + i * 26, yy, 8, fill('#6fc3ff'))
        oval_w = 160
        S.oval(c, MOM8 + 30, CG + 8, oval_w, 18, '#8fd6ff', 4)
    if wet > 0 and t < AFTER8:
        S.burst(c, CAT8_X - 20, WATER_TOP, 150 * (1 - seg(t, SPLASH8, SPLASH8 + 0.3)), '#bfe9ff', 12, 5)


sfx(T8 + 0.05, 'yowl', -4)
sfx(SPLASH8, 'splash', 0)
sfx(SPLASH8 + 0.05, 'tornado', -2)
sfx(SPLASH8 + 0.3, 'hiss', -8)
sfx(SPLASH8 + 0.5, 'swat', -8)
sfx(AFTER8, 'thud_soft', -6)
sfx(AFTER8 + 0.25, 'meow_short', -10)
IMPACTS.append(SPLASH8)
STICKERS.append((AFTER8 + 0.1, T8 + GAG, 'skull', 300, 760, 96, -8))

# ============================================================================================== #9 THE DOOR
T9 = gag_t0(1)
DX, DW = 280, 300
DTOP = 1560 - 620
OPEN9, CLOSE9 = T9 + 0.55, T9 + 1.85


def door_angle(t):
    return 72 * seg(t, OPEN9, OPEN9 + 0.35, io) * (1 - seg(t, CLOSE9, CLOSE9 + 0.3, io))


def knob(t):
    th = math.radians(door_angle(t))
    w = DW * math.cos(th)
    return DX + w - 40 * math.cos(th), 1240 + 10 * math.sin(th)


def draw_door(c, t):
    S.rrect(c, DX - 22, DTOP - 22, DW + 44, 642, 8, '#ffffff', 7)
    th = math.radians(door_angle(t))
    if th > 0.01:
        PC.grad_rect(c, skia.Rect.MakeLTRB(DX, DTOP, DX + DW, 1300), '#8fd3ff', '#d9f3ff')
        c.drawRect(skia.Rect.MakeLTRB(DX, 1300, DX + DW, 1560), fill('#7ccf6a'))
        c.drawCircle(DX + 210, DTOP + 120, 44, fill('#ffd84a'))
        c.drawCircle(DX + 90, 1260, 70, fill('#5fb36f'))
        c.drawCircle(DX + 90, 1260, 70, stroke('#141418', 5))
        S.line(c, DX + 90, 1320, DX + 90, 1400, 12, '#8d5e3b')
        c.drawLine(DX, 1300, DX + DW, 1300, stroke('#141418', 4))
        w = DW * math.cos(th)
        d = 50 * math.sin(th)
        S.shape(c, [(DX, DTOP), (DX + w, DTOP + d), (DX + w, 1560 - d * 0.6), (DX, 1560)], '#9c6535', 6)
        kx, ky = knob(t)
        c.drawCircle(kx, ky, 11, fill('#ffd23f'))
        c.drawCircle(kx, ky, 11, stroke('#141418', 4))
    else:
        PC.front_door(c, DX)


def mom9(t):
    u = t - T9
    if t < OPEN9 - 0.1:
        mx = lerp(1150, 610, seg(u, 0.0, 0.45, eout))
        pm = mom(x=mx, facing=-1, expr='normal', walk=mx / 200.0, walk_amp=0.7 if u < 0.45 else 0.0)
        if t >= OPEN9 - 0.25:
            pm.update(hr=knob(t), hr_w=seg(t, OPEN9 - 0.25, OPEN9 - 0.1))
        return pm
    if t < OPEN9 + 0.45:
        mx = lerp(610, 560, seg(t, OPEN9, OPEN9 + 0.35, io))
        return mom(x=mx, facing=-1, expr='smile', hr=knob(t), hr_w=1.0 - seg(t, OPEN9 + 0.35, OPEN9 + 0.45))
    if t < CLOSE9 - 0.15:
        pm = mom(x=560, facing=-1, expr='smile' if t < T9 + 1.3 else 'deadpan')
        if t >= T9 + 1.05:
            g = seg(t, T9 + 1.05, T9 + 1.2, io)
            pm.update(ar1=lerp(17, 70, g), ar2=lerp(9, 85, g), hl=None)
        return pm
    pm = mom(x=560, facing=-1, expr='deadpan', hr=knob(t), hr_w=seg(t, CLOSE9 - 0.15, CLOSE9))
    if t >= CLOSE9 + 0.4:
        pm.update(expr='angry', hr_w=1.0 - seg(t, CLOSE9 + 0.3, CLOSE9 + 0.4))
    return pm


@shot(T9, T9 + GAG)
def s_door(c, t):
    u = t - T9
    cam = Cam([(T9, dict(zoom=1.18, cx=560, cy=1250)), (T9 + GAG, dict(zoom=1.26, cx=540, cy=1260))],
              [(CLOSE9 + 0.3, 8, 0.2)])
    cam.apply(c, t)
    PC.living_hq(c, sunbeam=False)
    draw_door(c, t)
    PC.rug(c, 430, 1690)
    p = kitty(x=430, y=0, s=1.0, dir=-1, ground=CG, **Q.sit(expr='normal', look=(-0.5, 0), facing=0.3))
    if u < 0.5 or t >= CLOSE9 + 0.3:
        p.update(expr='smug', facing=0.0, look=(0.6, -0.3))
    elif door_angle(t) > 30:
        p.update(look=(-0.8, 0.0), expr='blank')
    soft(c, 430, CG + 2, 100)
    j = Q.cat(c, p, t)
    pm = mom9(t)
    soft(c, pm['x'], CG + 6, 90)
    jm = S.figure(c, pm, t)
    S.hands_on_top(c, pm, jm, 'lr')
    hx, hy = j['head']
    if u < 0.5:
        say(c, 'MEOW', hx + 20, hy - 140, 44, seg(u, 0.05, 0.2), tail=(-1, 1))
    if T9 + 1.15 <= t < CLOSE9:
        say(c, '...', hx + 10, hy - 140, 50, seg(t, T9 + 1.15, T9 + 1.3), tail=(-1, 1))
    if t >= CLOSE9 + 0.3:
        say(c, 'MEOW!', hx + 20, hy - 140, 52, seg(t, CLOSE9 + 0.3, CLOSE9 + 0.45), tail=(-1, 1))
        S.icon(c, 'vein', jm['head'][0] + 30, jm['head'][1] - 50, 1.2, t)


sfx(T9 + 0.08, 'meow_short', -4)
sfx(T9 + 0.1, 'steps', -12)
sfx(OPEN9, 'door_open', -4)
sfx(OPEN9 + 0.2, 'breeze', -12)
sfx(T9 + 1.2, 'tick', -12)
sfx(CLOSE9 + 0.25, 'door_close', -4)
sfx(CLOSE9 + 0.32, 'meow_short', -2)

# ========================================================================================= #10 DOG NEXT DOOR
T10 = gag_t0(2)
STOP10 = T10 + 0.78
SLAP10 = T10 + 1.05
RUN10 = T10 + 1.85
CAT10 = 720
DOG_S = 1.05


def cat10(t):
    u = t - T10
    if t < STOP10:
        x = lerp(120, CAT10, seg(u, 0, STOP10 - T10, eout))
        return kitty(x=x, y=0, s=0.95, dir=1, ground=CG, gait='run', phase=u * 5,
                     **Q.stand(expr='panic', claws=0.0))
    p = kitty(x=CAT10, y=0, s=0.95, dir=-1, ground=CG, **Q.stand(expr='angry', look=(-0.5, 0), facing=0.5))
    if t < SLAP10 - 0.15:
        p.update(Q.scared(expr='angry', mouth='hiss'))
    sw = math.sin(clamp((t - (SLAP10 - 0.12)) / 0.24) * math.pi)
    if SLAP10 - 0.12 <= t < SLAP10 + 0.12:
        p.update(fn1=-6 + 98 * sw, fn2=6 + 96 * sw, claws=0.0)
    if t >= SLAP10 + 0.3:
        p.update(Q.sit(expr='smug', facing=0.2, look=(-0.4, 0)))
    return p


def slap_paw():
    p = cat10(SLAP10)
    j = solve_cat(p, SLAP10)
    return j['fn_p']


def dog10(t):
    u = t - T10
    base = dict(style=Q.DOG, s=DOG_S, ground=CG, tongue_out=1.0)
    px, py = slap_paw()
    jd = Q.solve(dict(Q.qpose(**dict(base, x=0, y=0, dir=1, **Q.stand())), _t=0.0))
    stop_x = px - 13 * 0.95 - jd['head'][0] - 46 * DOG_S * 0.75
    if t < SLAP10:
        x = lerp(-320, stop_x, seg(u, 0, SLAP10 - T10, lin))
        p = Q.qpose(**dict(base, x=x, y=0, dir=1, gait='run', phase=u * 5, expr='excited', **Q.stand()))
        return p
    if t < RUN10:
        k = t - SLAP10
        rec = 26 * math.sin(clamp(k / 0.2) * math.pi)
        p = Q.qpose(**dict(base, x=stop_x - rec, y=0, dir=1, expr='cry', tears=1.0, ears=0.0, tongue_out=0.0,
                           head_tilt=-14 * seg(k, 0, 0.1), **Q.sit()))
        return p
    k = t - RUN10
    x = stop_x - 60 - 900 * k
    return Q.qpose(**dict(base, x=x, y=0, dir=-1, gait='run', phase=k * 5, expr='cry', tears=1.0, tongue_out=0.0,
                          **Q.stand()))


@shot(T10, T10 + GAG)
def s_dog(c, t):
    u = t - T10
    cam = Cam([(T10, dict(zoom=1.12, cx=430, cy=1330)), (STOP10, dict(zoom=1.25, cx=560, cy=1360)),
               (SLAP10, dict(zoom=1.42, cx=590, cy=1380), 'eout'), (T10 + GAG, dict(zoom=1.45, cx=600, cy=1380))],
              [(SLAP10, 22, 0.35)])
    cam.apply(c, t)
    yard(c)
    pd = dog10(t)
    pc = cat10(t)
    soft(c, pd['x'], CG + 2, 120)
    soft(c, pc['x'], CG + 2, 100)
    jd = Q.cat(c, pd, t)
    jc = Q.cat(c, pc, t)
    if t < STOP10:
        S.speed_lines(c, pc['x'] - 300, CG - 110, pc['x'] - 120, CG - 110, 4, 90)
        say(c, 'WOOF!', jd['head'][0] + 40, jd['head'][1] - 140, 44, seg(u, 0.1, 0.25), tail=(-1, 1))
    if SLAP10 - 0.02 <= t < SLAP10 + 0.22:
        px, py = slap_paw()
        S.burst(c, px - 20, py - 10, 80 * (1 - seg(t, SLAP10 + 0.05, SLAP10 + 0.22)), '#ffffff', 10, 6)
        big_text(c, 'SLAP!', px - 40, py - 190, 70, '#ffd23f', -10, seg(t, SLAP10, SLAP10 + 0.1))
    if t >= RUN10 - 0.5:
        say(c, 'WAAH!', jd['head'][0], jd['head'][1] - 150, 44, seg(t, RUN10 - 0.5, RUN10 - 0.35), tail=(1, 1))


sfx(T10, 'bark', -2)
sfx(T10 + 0.3, 'bark', -4)
sfx(T10 + 0.1, 'scramble', -8)
sfx(STOP10, 'skid', -6)
sfx(STOP10 + 0.05, 'hiss', -6)
sfx(SLAP10, 'slam', -2)
sfx(SLAP10 + 0.25, 'whimper', -2)
sfx(RUN10, 'whimper', -4)
IMPACTS.append(SLAP10)

# ========================================================================================== #11 VET = BETRAYAL
T11 = gag_t0(3)
CAR_X = 470
GATE_X = CAR_X + 120
IN11 = T11 + 0.62
SHUT11 = T11 + 1.08
MOM11 = 800


def mom11(t):
    if t < SHUT11 - 0.45:
        return mom(x=MOM11, facing=-1, expr='smug', look=(-0.6, 0.4))
    b = seg(t, SHUT11 - 0.45, SHUT11 - 0.2, io) * (1 - seg(t, SHUT11 + 0.25, SHUT11 + 0.55, io))
    pm = mom(x=MOM11, facing=-1, expr='grin', torso=-62 * b, ll1=-26 * b, ll2=14 * b, lr1=-20 * b, lr2=18 * b)
    hand = (GATE_X + 8, CG - 86)
    pm.update(hr=hand, hr_w=b)
    if t >= SHUT11 + 0.55:
        pm.update(expr='grin', sweat=1.0, ar1=40, ar2=150)
    return pm


@shot(T11, T11 + GAG)
def s_vet(c, t):
    u = t - T11
    cam = Cam([(T11, dict(zoom=1.32, cx=620, cy=1360)), (SHUT11, dict(zoom=1.38, cx=600, cy=1380)),
               (SHUT11 + 0.15, dict(zoom=2.1, cx=560, cy=1500), 'eout'), (T11 + GAG, dict(zoom=2.2, cx=560, cy=1500))],
              [(SHUT11, 14, 0.3)])
    cam.apply(c, t)
    PC.living_hq(c)
    PC.rug(c, 520, 1690)
    soft(c, CAR_X, CG + 2, 150)
    if t < IN11:
        x = lerp(980, GATE_X + 120, seg(u, 0, IN11 - T11 - 0.25, lin))
        p = kitty(x=x, y=0, s=0.9, dir=-1, ground=CG, gait='walk' if u < IN11 - T11 - 0.25 else None,
                  phase=-x / 140.0, **Q.stand(expr='happy', look=(-0.8, 0.6), facing=0.4))
        if t >= IN11 - 0.25:
            p.update(pitch=-12, head_dy=30)
    else:
        x = lerp(GATE_X + 120, CAR_X - 10, seg(t, IN11, SHUT11 - 0.2, lin))
        p = kitty(x=x, y=0, s=0.9, dir=-1, ground=CG, gait='walk', phase=-x / 140.0, **Q.stand(expr='happy'))
    show_cat = t < SHUT11 - 0.2
    if show_cat:
        Q.cat(c, p, t)
    if t < IN11 + 0.15:
        PC.treat(c, GATE_X - 30 if t < IN11 else GATE_X - 30 - 400 * (t - IN11), CG - 12, 1.2)
    shut = t >= SHUT11
    PC.carrier(c, CAR_X, CG, 1.0, 0.0 if shut else 1.0, 0.0, t)
    if not shut:
        c.drawLine(GATE_X, CG - 150, GATE_X + 100, CG - 170, stroke('#c0c4cc', 10))
    wx, wy = CAR_X + 20, CG - 98
    S.rrect(c, wx - 58, wy - 34, 116, 68, 26, '#1d1d24', 5)
    for k in range(4):
        c.drawLine(wx - 36 + k * 24, wy - 32, wx - 36 + k * 24, wy + 32, stroke('#9aa3ad', 4))
    if shut:
        k = t - SHUT11
        a = seg(k, 0.25, 0.45)
        for sx in (-1, 1):
            ex, ey = wx + sx * 22, wy
            S.oval(c, ex, ey, 15, 11 * a, '#ffe36b', 0)
            c.drawCircle(ex, ey + 2, 5 * a, fill('#141418'))
            c.drawLine(ex - 16, ey - 12 + 8 * (1 if sx < 0 else 0), ex + 16, ey - 12 + 8 * (1 if sx > 0 else 0),
                       stroke('#141418', 5, a))
        if k > 0.6:
            big_text(c, 'VET', CAR_X, CG - 250, 64, '#ff2d55', -6, seg(k, 0.6, 0.75))
    pm = mom11(t)
    soft(c, MOM11, CG + 6, 90)
    jm = S.figure(c, pm, t)
    S.hands_on_top(c, pm, jm, 'lr')


sfx(T11 + 0.05, 'paw_steps', -10)
sfx(IN11 - 0.2, 'crinkle', -8)
sfx(IN11 + 0.1, 'crunch', -10)
sfx(SHUT11, 'clang', -1)
sfx(SHUT11 + 0.35, 'sting', -6)
sfx(SHUT11 + 0.6, 'meow_scared', -10)
STICKERS.append((SHUT11 + 0.55, T11 + GAG, 'shock', 860, 700, 92, 10))

# =========================================================================================== #12 COSTUME DAY
T12 = gag_t0(4)
FLASHES12 = [T12 + 0.3, T12 + 1.45, T12 + 1.95, T12 + 2.35]
DIE12 = T12 + 0.95
CAT12 = 460
MOM12 = 830


def phone_pos(jm):
    return jm['handr'][0] - 4, jm['handr'][1] - 28


@shot(T12, T12 + GAG)
def s_costume(c, t):
    u = t - T12
    cam = Cam([(T12, dict(zoom=1.42, cx=620, cy=1360)), (DIE12, dict(zoom=1.5, cx=600, cy=1380)),
               (T12 + GAG, dict(zoom=1.58, cx=590, cy=1400))], [(DIE12, 10, 0.25)])
    cam.apply(c, t)
    PC.living_hq(c)
    PC.rug(c, 520, 1690)
    soft(c, CAT12, CG + 2, 110)
    if t < DIE12:
        stiff = seg(t, DIE12 - 0.3, DIE12 - 0.05)
        p = kitty(x=CAT12, y=0, s=1.0, dir=1, ground=CG, **Q.stand(expr='deadpan', look=(0.3, 0), facing=0.2, ears=0.8))
        p.update(fn1=lerp(-6, -12, stiff), fn2=lerp(6, -12, stiff), tail_a=lerp(-35, 0, stiff), tail_curl=60 * (1 - stiff))
        j = Q.cat(c, p, t)
        PC.dino_costume(c, j, Q.solve(dict(p, _t=t))['_q'], t)
    else:
        wink = T12 + 2.05 <= t < T12 + 2.3
        p = kitty(x=0, y=0, s=1.0, dir=1, ground=None, expr='dead', fn1=-4, fn2=0, ff1=6, ff2=2, bn1=-4, bn2=0,
                  bf1=6, bf2=0, tail_a=10, tail_curl=10, tail_wave=0, head_dy=40)
        if wink:
            p.update(expr='wink')
        c.save()
        c.translate(CAT12, CG - 46)
        c.rotate(180)
        j = Q.cat(c, p, t)
        PC.dino_costume(c, j, Q.solve(dict(p, _t=t))['_q'], t)
        c.restore()
        S.puff(c, CAT12, CG - 20, 120, seg(t, DIE12, DIE12 + 0.45), '#efe7dc', 7, 12)
    pm = mom(x=MOM12, facing=-1, expr='love')
    j0 = S.solve(pm)
    hp = (j0['head'][0] - 70, j0['head'][1] + 10)
    pm.update(hr=hp, hl=(hp[0] + 20, hp[1] + 14), hr_w=1, hl_w=1)
    soft(c, MOM12, CG + 6, 90)
    jm = S.figure(c, pm, t)
    ph = phone_pos(jm)
    K.phone(c, ph[0], ph[1], 8, 0.8)
    S.hands_on_top(c, pm, jm, 'lr')
    for tf in FLASHES12:
        if tf <= t < tf + 0.18:
            PC.camera_flash(c, ph[0] - 20, ph[1] - 10, (t - tf) / 0.18)
    if t >= T12 + 1.4:
        say(c, 'SO CUTE!!', jm['head'][0] - 190, jm['head'][1] - 40, 38, seg(t, T12 + 1.4, T12 + 1.55),
            tail=(1, 1))


for _tf in FLASHES12:
    sfx(_tf, 'shutter', -4)
sfx(DIE12, 'thud_soft', -6)
sfx(DIE12 + 0.02, 'poof', -10)
sfx(T12 + 2.05, 'ting', -10)

# ======================================================================================= #13 LAPTOP = MY BED
T13 = gag_t0(5)
DESK_X, DESK_TOP = 560, 1300
LAP_X = 650
HOP13, LAND13 = T13 + 0.62, T13 + 0.98
MOM13 = 830
TYPED = 'my report is due tod'
JUNK = 'asdfghjkl;;;;kkkkkkkkkkkkkkkkkk'


def typed13(t):
    if t < LAND13:
        n = int(clamp((t - T13) / 0.62) * len(TYPED))
        return TYPED[:max(1, n)]
    n = int((t - LAND13) * 22)
    return TYPED + JUNK[:n]


@shot(T13, T13 + GAG)
def s_laptop(c, t):
    u = t - T13
    cam = Cam([(T13, dict(zoom=1.45, cx=640, cy=1280)), (LAND13, dict(zoom=1.55, cx=650, cy=1270)),
               (T13 + GAG, dict(zoom=1.65, cx=660, cy=1260))], [(LAND13, 10, 0.25)])
    cam.apply(c, t)
    PC.living_hq(c)
    soft(c, DESK_X, CG + 2, 240)
    desk(c, DESK_X, DESK_TOP)
    PC.laptop(c, LAP_X, DESK_TOP, 1.0, 1.0, '')
    c.save()
    c.translate(LAP_X, DESK_TOP - 16)
    c.skew(-0.25, 0)
    txt = typed13(t)
    lines = [txt[i:i + 11] for i in range(0, len(txt), 11)][-4:]
    for i, ln in enumerate(lines):
        S.text(c, ln, -84, -104 + i * 26, 22, '#1d1d24', outline=0, align='left')
    c.restore()
    if t < HOP13:
        p = kitty(x=330, y=0, s=0.82, dir=1, ground=CG, **Q.crouch(expr='focus', look=(0.8, -0.6)))
    elif t < LAND13:
        k = seg(t, HOP13, LAND13)
        p = kitty(x=lerp(330, LAP_X - 10, k), y=lerp(CG - 92, DESK_TOP - 16 - 75, k) - 220 * 4 * k * (1 - k), s=0.82,
                  dir=1, ground=None, **Q.leap(expr='excited'))
    else:
        p = kitty(x=LAP_X - 10, y=0, s=0.82, dir=1, ground=DESK_TOP - 16, **Q.loaf(expr='sleep' if t > LAND13 + 0.5
                                                                                       else 'smug'))
        p.update(squash=1.05, stretch=1.1, tail_a=-20, tail_curl=60)
    Q.cat(c, p, t)
    typing = t < LAND13 - 0.05
    bob = 8 * math.sin(t * 40) if typing else 0
    pm = mom(x=MOM13, facing=-1, expr='normal' if typing else 'shock')
    if typing:
        pm.update(hr=(LAP_X + 10, DESK_TOP - 22 + bob), hl=(LAP_X + 44, DESK_TOP - 22 - bob), hr_w=1, hl_w=1)
    elif t < LAND13 + 0.7:
        pm.update(hr=(LAP_X + 60, DESK_TOP - 150), hl=(LAP_X + 90, DESK_TOP - 130), hr_w=1, hl_w=1, eye_pop=0.6)
    else:
        j0 = S.solve(pm)
        pm.update(expr='deadpan', hr=(j0['head'][0] - 30, j0['head'][1] + 5), hr_w=1)
    soft(c, MOM13, CG + 6, 90)
    jm = S.figure(c, pm, t)
    S.hands_on_top(c, pm, jm, 'lr')
    if t > LAND13 + 0.5:
        E1.zzz(c, LAP_X + 40, DESK_TOP - 140, t)


sfx(T13, 'typing', -6)
sfx(HOP13, 'jump', -8)
sfx(LAND13, 'typing', -2)
sfx(LAND13 + 0.05, 'buzzer', -10)
sfx(LAND13 + 0.5, 'purr', -6)
sfx(LAND13 + 0.8, 'pat', -10)

# ============================================================================================== #14 BIRD TV
T14 = gag_t0(6)
SILL_Y = 900
CAT14 = 690
TWEET14 = T14 + 1.25
JUMP14 = T14 + 1.62
LAND14 = T14 + 2.05


@shot(T14, T14 + GAG)
def s_bird(c, t):
    u = t - T14
    cam = Cam([(T14, dict(zoom=1.55, cx=780, cy=900)), (TWEET14, dict(zoom=1.62, cx=790, cy=880)),
               (JUMP14, dict(zoom=1.6, cx=790, cy=890)), (LAND14, dict(zoom=1.05, cx=700, cy=1180), 'eout'),
               (T14 + GAG, dict(zoom=1.08, cx=700, cy=1190))], [(TWEET14, 10, 0.25), (LAND14, 16, 0.3)])
    cam.apply(c, t)
    PC.living_hq(c, sunbeam=False)
    hop = abs(math.sin(u * 7)) * 8 if u < 1.2 else 0
    bx, by = 892, 700 - hop
    c.save()
    c.clipRect(skia.Rect.MakeXYWH(640, 520, 300, 360))
    S.line(c, 945, 676, 820, 730, 14, '#8d5e3b')
    puff = seg(t, TWEET14, TWEET14 + 0.12, back) * (1 - seg(t, TWEET14 + 0.5, TWEET14 + 0.7))
    c.save()
    c.translate(bx, by + 10)
    c.scale(1 + 0.5 * puff, 1 + 0.5 * puff)
    PC.bird(c, 0, -10, 1.15, t, -1)
    c.restore()
    c.restore()
    for k in range(3):
        c.drawLine(660 + k * 30, 540, 640 + k * 30, 600, stroke('#ffffff', 6, 0.6))
    S.rrect(c, 600, SILL_Y, 380, 26, 6, '#ffffff', 6)
    if t < JUMP14:
        p = kitty(x=CAT14, y=0, s=0.9, dir=1, ground=SILL_Y, **Q.crouch(expr='focus', look=(0.8, -0.5), facing=0.6))
        if u < 1.2:
            p['mouth'] = 'o' if int(u * 9) % 2 == 0 else 'w'
            p['x'] += 4 * math.sin(u * 40)
            p['tail_wave'] = 40
        if t >= TWEET14 + 0.05:
            p.update(Q.stand(expr='shock', eye_pop=elastic(seg(t, TWEET14, TWEET14 + 0.35)), puff=0.8, ears=1.0))
        Q.cat(c, p, t)
    elif t < LAND14:
        k = seg(t, JUMP14, LAND14)
        x = lerp(CAT14, CAT14 - 260, k)
        y = lerp(SILL_Y - 100, CG - 40, k * k) - 120 * math.sin(k * math.pi)
        p = kitty(x=0, y=0, s=0.9, dir=1, ground=None, **Q.scared(expr='scream'))
        draw_cat(c, p, t, x, y, -200 * k)
    else:
        p = kitty(x=0, y=0, s=0.9, dir=1, ground=None, expr='dizzy', fn1=20, fn2=30, ff1=-10, ff2=10, bn1=-20, bn2=10,
                  bf1=20, bf2=30, tail_a=10, tail_curl=20, head_dy=40)
        x, y = CAT14 - 260, CG - 42
        j = draw_cat(c, p, t, x, y, 180)
        S.stars_ring(c, x - 70, y - 40, 60, t)
    if u < 1.2:
        for k in range(3):
            if int(u * 6) % 3 >= k:
                say(c, 'EK', CAT14 + 60 + k * 70, SILL_Y - 220 - k * 30, 34, 1.0, tail=(-1, 1))
    if TWEET14 <= t < TWEET14 + 0.8:
        say(c, 'TWEET!!', bx - 175, by - 20, 40, seg(t, TWEET14, TWEET14 + 0.12), tail=(1, 1))


sfx(T14 + 0.05, 'chatter', -4)
sfx(T14 + 0.6, 'chatter', -4)
sfx(TWEET14, 'chirp', 0)
sfx(TWEET14 + 0.05, 'whistle_up', -8)
sfx(JUMP14, 'yowl', -4)
sfx(LAND14, 'thud', -2)
sfx(LAND14 + 0.1, 'dizzy', -10)
IMPACTS.append(LAND14)

# ========================================================================================== #15 BELLY = TRAP
T15 = gag_t0(7)
CAT15 = 500
BELLY_Y = CG - 46
TOUCH15 = T15 + 0.85
TRAP15 = T15 + 1.08
FREE15 = T15 + 2.1
MOM15 = 700


def hand15(t):
    if t < TOUCH15:
        return None
    shake = 22 * math.sin(t * 45) * seg(t, TRAP15 + 0.1, TRAP15 + 0.2) * (1 - seg(t, FREE15 - 0.1, FREE15))
    rub = 8 * math.sin(t * 20) if t < TRAP15 else 0
    return CAT15 + 6 + rub + shake, BELLY_Y - 40


def mom15(t):
    b = seg(t, T15 + 0.3, TOUCH15, io) * (1 - seg(t, FREE15, FREE15 + 0.25, io))
    pm = mom(x=MOM15, facing=-1, expr='love', torso=-74 * b, ll1=-30 * b, ll2=16 * b, lr1=-24 * b, lr2=20 * b)
    h = hand15(t)
    if t < TOUCH15:
        j0 = S.solve(pm)
        tgt = (CAT15 + 6, BELLY_Y - 40)
        pm.update(hr=(lerp(j0['shr'][0] - 60, tgt[0], b), lerp(j0['shr'][1] + 80, tgt[1], b)), hr_w=b)
    elif t < FREE15 + 0.25:
        pm.update(hr=h, hr_w=1.0)
    if t >= TRAP15:
        pm.update(expr='scream', eye_pop=0.8)
    if t >= FREE15 + 0.25:
        pm.update(expr='pain', sweat=1.0, hr=None, ar1=60, ar2=110)
    return pm


@shot(T15, T15 + GAG)
def s_belly(c, t):
    u = t - T15
    cam = Cam([(T15, dict(zoom=1.55, cx=600, cy=1380)), (TRAP15, dict(zoom=1.6, cx=590, cy=1390)),
               (TRAP15 + 0.1, dict(zoom=1.85, cx=560, cy=1420), 'eout'), (T15 + GAG, dict(zoom=1.9, cx=560, cy=1420))],
              [(TRAP15, 20, 0.6)])
    cam.apply(c, t)
    PC.living_hq(c)
    PC.rug(c, 520, 1690)
    soft(c, CAT15, CG + 2, 120)
    p = kitty(x=0, y=0, s=1.0, dir=1, ground=None, expr='love', fn1=30 + 8 * math.sin(t * 4), fn2=80, ff1=20,
              ff2=70, bn1=-30, bn2=-70, bf1=-20, bf2=-60, tail_a=-10, tail_curl=40, facing=0.0, head_dy=40)
    trapped = TRAP15 <= t < FREE15
    pm = mom15(t)
    jm0 = S.solve(pm)
    if trapped:
        hx, hy = jm0['handr']
        tl = to_local((hx, hy), CAT15, BELLY_Y, 180)
        p.update(expr='angry', mouth='hiss', claws=1.0, ears=1.0)
        paws_on(p, t, tl, spread=10.0)
        p['bn1'] += 18 * math.sin(t * 50)
        p['bf1'] += 18 * math.sin(t * 50 + 1.5)
    elif t >= FREE15:
        p.update(expr='love')
    j = draw_cat(c, p, t, CAT15, BELLY_Y, 180)
    soft(c, MOM15, CG + 6, 90)
    jm = S.figure(c, pm, t)
    S.hands_on_top(c, pm, jm, 'lr')
    if trapped:
        hx, hy = jm['handr']
        c.save()
        c.translate(CAT15, BELLY_Y)
        c.rotate(180)
        for leg in ('fn', 'bn'):
            Q._leg(c, j, leg, Q.CAT['fur'], 1.0, 6.5)
        c.restore()
        big_text(c, 'CHOMP!', hx + 170, hy - 40, 46, '#ffd23f', -8, seg(t, TRAP15, TRAP15 + 0.1))
    if TRAP15 + 0.25 <= t < FREE15 + 0.1:
        say(c, 'OW OW OW!', CAT15 + 150, BELLY_Y - 330, 36, seg(t, TRAP15 + 0.25, TRAP15 + 0.4), tail=(1, 1))
    if t >= FREE15 + 0.25:
        hx, hy = jm['handr']
        for k in range(3):
            c.drawLine(hx - 20 + k * 10, hy - 50, hx - 4 + k * 10, hy - 14, stroke('#ff2d55', 4))
    if u < 0.75:
        for k in range(3):
            a = u * 4 + k * 2.1
            S.sparkle(c, CAT15 + math.cos(a) * 130, BELLY_Y - 90 + math.sin(a) * 40, 16, '#ffd23f')


sfx(T15 + 0.1, 'sparkle', -8)
sfx(TOUCH15, 'rub', -8)
sfx(TRAP15, 'hiss', -2)
sfx(TRAP15 + 0.02, 'bonk', -4)
sfx(TRAP15 + 0.1, 'scramble', -6)
sfx(TRAP15 + 0.3, 'ow', -6)
sfx(FREE15 + 0.25, 'swipe', -8)
IMPACTS.append(TRAP15)

# ================================================================================= #16 YOUR WATER > MY WATER
T16 = gag_t0(8)
BOWL16 = 290
TABLE16, TOP16 = 760, 1420
GLASS16 = 830
HOP16, ON16 = T16 + 0.72, T16 + 1.05
MOM16_IN = T16 + 1.95


def cat16(t):
    u = t - T16
    if t < HOP16 - 0.2:
        p = kitty(x=BOWL16 + 112, y=0, s=0.82, dir=-1, ground=CG, **Q.stand(expr='normal', pitch=-12, head_dy=36))
        if u >= 0.35:
            p.update(pitch=0, head_dy=0, expr='deadpan', dir=1, facing=0.2, look=(0.6, -0.5))
        return p
    if t < HOP16:
        return kitty(x=BOWL16 + 112, y=0, s=0.82, dir=1, ground=CG, **Q.crouch(expr='focus', look=(0.8, -0.6)))
    if t < ON16:
        k = seg(t, HOP16, ON16)
        return kitty(x=lerp(BOWL16 + 112, GLASS16 - 75, k), y=lerp(CG - 92, TOP16 - 92, k) - 160 * 4 * k * (1 - k),
                     s=0.82, dir=1, ground=None, **Q.leap(expr='excited'))
    p = kitty(x=GLASS16 - 75, y=0, s=0.82, dir=1, ground=TOP16, **Q.stand(expr='happy', pitch=-18, head_dy=48))
    if t >= MOM16_IN + 0.2:
        p.update(pitch=-6, head_dy=10, expr='smug', facing=0.0, look=(0.4, 0))
    return p


@shot(T16, T16 + GAG)
def s_water(c, t):
    u = t - T16
    cam = Cam([(T16, dict(zoom=1.38, cx=520, cy=1380)), (HOP16, dict(zoom=1.4, cx=560, cy=1370)),
               (ON16, dict(zoom=1.55, cx=700, cy=1340), 'io'), (T16 + GAG, dict(zoom=1.6, cx=720, cy=1340))],
              [(ON16, 8, 0.2)])
    cam.apply(c, t)
    PC.living_hq(c)
    PC.rug(c, 420, 1690)
    PC.bowl(c, BOWL16, CG, 1.0, food=0.0, water=True)
    soft(c, TABLE16, 1598, 220)
    PC.coffee_table(c, TABLE16, TOP16, 360)
    p = cat16(t)
    if t < HOP16:
        soft(c, p['x'], CG + 2, 90)
    j = Q.cat(c, p, t)
    tall_glass(c, GLASS16, TOP16, water=0.6 - 0.2 * seg(t, ON16 + 0.2, MOM16_IN))
    if u < 0.65:
        big_text(c, 'MY WATER', BOWL16, CG - 190, 44, '#ffffff', -4, seg(u, 0.05, 0.2))
        if u > 0.38:
            c.drawLine(BOWL16 - 50, CG - 70, BOWL16 + 50, CG - 10, stroke('#ff2d55', 12))
            c.drawLine(BOWL16 + 50, CG - 70, BOWL16 - 50, CG - 10, stroke('#ff2d55', 12))
    if ON16 + 0.15 <= t < MOM16_IN + 0.3:
        big_text(c, 'YOUR WATER', GLASS16, TOP16 - 230, 44, '#ffd23f', 4, seg(t, ON16 + 0.15, ON16 + 0.3))
        S.heart(c, GLASS16 + 150, TOP16 - 250, 24)
    if t >= MOM16_IN:
        k = t - MOM16_IN
        mx = lerp(1250, 975, seg(k, 0, 0.35, eout))
        pm = mom(x=mx, facing=-1, expr='shock', eye_pop=0.7 * seg(k, 0.3, 0.5), walk=mx / 200.0,
                 walk_amp=0.7 * (1 - seg(k, 0.3, 0.35)))
        jm = S.figure(c, pm, t)
        if k > 0.35:
            S.icon(c, '?!', jm['head'][0], jm['head'][1] - 120, 0.6, t)
        for i in range(3):
            yy = j['head'][1] + 40 + ((k * 200 + i * 30) % 90)
            c.drawCircle(j['head'][0] + 30, yy, 6, fill('#6fc3ff'))


sfx(T16 + 0.1, 'lap', -12)
sfx(T16 + 0.4, 'buzzer', -12)
sfx(HOP16, 'jump', -8)
sfx(ON16 + 0.15, 'lap', -2)
sfx(ON16 + 0.65, 'lap', -2)
sfx(MOM16_IN + 0.35, 'gasp_ding', -6)

# ========================================================================================= #17 4 AM FEET ATTACK
T17 = gag_t0(9)
POUNCE17 = T17 + 1.0
LAND17 = T17 + 1.28
FOOT = (612, 1296)
CAT17_S = 0.85


def foot_pos(t):
    if t < LAND17:
        return FOOT[0] + 3 * math.sin(t * 7), FOOT[1] + 2 * math.sin(t * 5)
    k = t - LAND17
    return FOOT[0] + 10 * math.sin(k * 40) * math.exp(-k * 2), FOOT[1] - 6 * abs(math.sin(k * 30))


def draw_foot(c, x, y, t):
    S.oval(c, x, y, 30, 22, '#ffe0c8', 6)
    for k in range(4):
        wig = 3 * math.sin(t * 12 + k) if t < LAND17 else 0
        c.drawCircle(x + 24 + wig * 0.3, y - 14 + k * 9, 7, fill('#ffe0c8'))
        c.drawCircle(x + 24 + wig * 0.3, y - 14 + k * 9, 7, stroke('#1d1d24', 4))


def stand_up_cat(rot):
    """Cat standing on its hind legs (rotated about the hind paws); returns (pose, origin offset)."""
    p = kitty(x=0, y=0, s=CAT17_S, dir=-1, ground=None, **Q.stand(expr='angry', claws=1.0, mouth='hiss'))
    p.update(fn1=40, fn2=60, ff1=30, ff2=50, bn1=-10, bn2=0, bf1=-4, bf2=6, tail_a=-30, tail_curl=40)
    j = solve_cat(p, 0.0)
    return p, j


def _rig17():
    best = None
    for rot in range(30, 80, 2):
        p, j = stand_up_cat(rot)
        bx, by = j['bn_p']
        fx, fy = j['fn_p']
        wx, wy = to_world((fx - bx, fy - by), 0, 0, rot)
        hx = FOOT[0] + 26 - wx
        err = abs((1600 - 8) + wy - (FOOT[1] + 6))
        if best is None or err < best[0]:
            best = (err, rot, hx)
    return best[1], best[2]


ROT17, HX17 = _rig17()


@shot(T17, T17 + GAG)
def s_feet(c, t):
    u = t - T17
    cam = Cam([(T17, dict(zoom=1.55, cx=470, cy=1300)), (POUNCE17, dict(zoom=1.6, cx=480, cy=1300)),
               (LAND17, dict(zoom=1.7, cx=446, cy=1290), 'eout'), (T17 + GAG, dict(zoom=1.72, cx=446, cy=1290))],
              [(LAND17, 20, 0.5)])
    cam.apply(c, t)
    E1.bedroom_set(c, 99.0, mirror=False)
    PC.wall_clock(c, 660, 760, 58, (4, 0), True)
    awake = t >= LAND17 + 0.08
    kw = dict(expr='sleep') if not awake else dict(expr='scream', eye_pop=elastic(seg(t, LAND17 + 0.08, LAND17 + 0.4)))
    pm, jm = E1.lying(c, t, MOM, **kw)
    fx, fy = foot_pos(t)
    draw_foot(c, fx, fy, t)
    jc = None
    if t < POUNCE17:
        wig = seg(u, 0.55, 0.95)
        pc = kitty(x=760, y=0, s=CAT17_S, dir=-1, ground=1600, **Q.crouch(expr='focus', look=(-0.8, -0.6)))
        pc['x'] += 6 * math.sin(t * 40) * wig
        Q.cat(c, pc, t)
        jc = solve_cat(pc, t)
    elif t < LAND17:
        k = seg(t, POUNCE17, LAND17)
        pc = kitty(x=lerp(760, HX17 - 40, k), y=lerp(1510, 1380, k) - 90 * math.sin(k * math.pi), s=CAT17_S, dir=-1,
                   ground=None, **Q.leap(expr='excited', claws=1.0))
        Q.cat(c, pc, t)
    else:
        p, j = stand_up_cat(ROT17)
        bx, by = j['bn_p']
        c.save()
        c.translate(HX17, 1600 - 8)
        c.rotate(ROT17)
        c.translate(-bx, -by)
        Q.cat(c, p, t)
        c.restore()
    night(c, 0.42)
    if jc is not None:
        A.glow_eyes(c, jc['head'][0] - 8, jc['head'][1] - 2, 17, 1.0)
    if t >= LAND17 + 0.1:
        big_text(c, 'AAAH!!', 330, 1135, 48, '#ffd23f', -8, seg(t, LAND17 + 0.1, LAND17 + 0.25))
        S.burst(c, fx + 10, fy, 50 * (1 - seg(t, LAND17, LAND17 + 0.25)), '#ffffff', 8, 4)


sfx(T17 + 0.05, 'rustle', -8)
sfx(T17 + 0.55, 'wiggle', -8)
sfx(POUNCE17, 'pounce', -4)
sfx(LAND17, 'thump', -2)
sfx(LAND17 + 0.05, 'hiss', -6)
sfx(LAND17 + 0.1, 'scream', -4)
IMPACTS.append(LAND17)

# ============================================================================================== #18 $100 BED
T18 = gag_t0(10)
BED18 = 380
BOX18 = 720
HOP18 = T18 + 1.25
IN18 = T18 + 1.5
MOM18 = 960


@shot(T18, T18 + GAG)
def s_bed(c, t):
    u = t - T18
    cam = Cam([(T18, dict(zoom=1.22, cx=620, cy=1320)), (IN18, dict(zoom=1.3, cx=640, cy=1340)),
               (T18 + GAG, dict(zoom=1.45, cx=700, cy=1360))], [(IN18, 8, 0.2)])
    cam.apply(c, t)
    PC.living_hq(c)
    soft(c, BED18, CG + 2, 140)
    PC.cat_bed(c, BED18, CG, 1.0, False)
    c.save()
    c.translate(BED18 + 120, CG - 150)
    c.rotate(10 + 4 * math.sin(t * 3))
    c.drawLine(-60, -40, -110, 40, stroke('#1d1d24', 4))
    S.rrect(c, -70, -48, 150, 84, 16, '#ffffff', 6)
    S.text(c, '$100', 5, 14, 50, '#e5243b', outline=0)
    c.restore()
    soft(c, BOX18, CG + 2, 110)
    PC.box(c, BOX18, CG, 160, 95)
    if u < 0.9:
        for k in range(4):
            a = u * 5 + k * 1.6
            S.sparkle(c, BED18 + math.cos(a) * 160, CG - 80 + math.sin(a) * 60, 18, '#ffd23f')
    inside = t >= IN18
    if t < HOP18:
        x = lerp(-80, BOX18 - 190, seg(u, 0.15, HOP18 - T18, lin))
        p = kitty(x=x, y=0, s=0.9, dir=1, ground=CG, gait='walk', phase=x / 140.0,
                  **Q.stand(expr='deadpan' if abs(x - BED18) < 120 else 'normal', look=(0.4, 0.3)))
        if abs(x - BED18) < 90:
            p.update(look=(-0.2, 0.6), expr='deadpan')
    elif t < IN18:
        k = seg(t, HOP18, IN18)
        p = kitty(x=lerp(BOX18 - 190, BOX18, k), y=lerp(CG - 100, CG - 90, k) - 150 * 4 * k * (1 - k), s=0.9, dir=1,
                  ground=None, **Q.leap(expr='happy'))
    else:
        p = kitty(x=BOX18 + 5, y=0, s=0.9, dir=1, ground=CG - 8, **Q.loaf(expr='sleep'))
        p.update(tail_a=-10, tail_curl=60)
    if not inside:
        soft(c, p['x'], CG + 2, 90)
    Q.cat(c, p, t)
    if inside:
        PC.box_front(c, BOX18, CG, 160, 95)
        E1.zzz(c, BOX18 + 60, CG - 200, t)
    pm = mom(x=MOM18, facing=-1, expr='happy' if t < IN18 else 'deadpan')
    j0 = S.solve(pm)
    if t < T18 + 1.0:
        g = seg(u, 0.1, 0.3, back)
        pm.update(al1=lerp(-17, -140, g), al2=lerp(-9, -160, g), ar1=lerp(17, 140, g), ar2=lerp(9, 160, g))
    elif t >= IN18 + 0.3:
        pm.update(hr=(j0['head'][0] - 30, j0['head'][1] + 5), hr_w=seg(t, IN18 + 0.3, IN18 + 0.5))
    soft(c, MOM18, CG + 6, 90)
    jm = S.figure(c, pm, t)
    if u < 1.0:
        say(c, 'TA-DA!', jm['head'][0] - 40, jm['head'][1] - 150, 42, seg(u, 0.1, 0.25), tail=(1, 1))


sfx(T18 + 0.1, 'cheer_pop', -6)
sfx(T18 + 0.15, 'sparkle', -6)
sfx(T18 + 0.5, 'paw_steps', -10)
sfx(HOP18, 'jump', -8)
sfx(IN18, 'squish', -4)
sfx(IN18 + 0.4, 'purr', -6)
sfx(IN18 + 0.6, 'sting', -12)
STICKERS.append((IN18 + 0.35, T18 + GAG, 'laugh', 300, 760, 96, -8))

# ======================================================================================== #19 FELL? ACT COOL
T19 = gag_t0(11)
COUCH19, SHELF19 = 400, (700, 1010)
JUMP19 = T19 + 0.55
HANG19 = T19 + 0.85
DROP19 = T19 + 1.1
FLOOR19 = T19 + 1.4
UP19 = T19 + 1.65
BACK_TOP = 1594 - 260 * 0.85


@shot(T19, T19 + GAG)
def s_fell(c, t):
    u = t - T19
    cam = Cam([(T19, dict(zoom=1.3, cx=560, cy=1260)), (DROP19, dict(zoom=1.3, cx=560, cy=1290)),
               (FLOOR19, dict(zoom=1.45, cx=540, cy=1380), 'eout'), (T19 + GAG, dict(zoom=1.62, cx=530, cy=1410))],
              [(FLOOR19, 18, 0.4)])
    cam.apply(c, t)
    PC.living_hq(c)
    PC.rug(c, 560, 1690)
    wall_shelf(c, SHELF19[0], SHELF19[1])
    PC.vase(c, SHELF19[0] + 150, SHELF19[1], 0, 0.7)
    K.couch(c, COUCH19, 1594, 0.85, '#7fb2ff')
    if t < JUMP19:
        p = kitty(x=COUCH19 - 20, y=0, s=0.85, dir=1, ground=BACK_TOP, **Q.crouch(expr='determined',
                                                                             look=(0.6, -0.8)))
        p['x'] += 4 * math.sin(t * 40) * seg(u, 0.25, 0.5)
        Q.cat(c, p, t)
    elif t < HANG19:
        k = seg(t, JUMP19, HANG19)
        p = kitty(x=0, y=0, s=0.85, dir=1, ground=None, **Q.leap(expr='excited'))
        x = lerp(COUCH19 - 20, SHELF19[0] - 40, k)
        y = lerp(BACK_TOP - 80, SHELF19[1] + 90, k) - 150 * math.sin(k * math.pi)
        draw_cat(c, p, t, x, y, -40 * k)
    elif t < DROP19:
        p = kitty(x=0, y=0, s=0.85, dir=1, ground=None, expr='panic', claws=1.0, fn1=170, fn2=175, ff1=165, ff2=172,
                  bn1=-80 + 30 * math.sin(t * 40), bn2=-90, bf1=-100 + 30 * math.sin(t * 40 + 1), bf2=-90, tail_a=-20,
                  tail_curl=-40, sweat=1.0)
        slide = seg(t, HANG19 + 0.1, DROP19)
        jl = solve_cat(dict(p, x=0, y=0), t)
        paw = jl['fn_p']
        wx, wy = to_world(paw, 0, 0, -90)
        x = SHELF19[0] + 4 - wx
        y = SHELF19[1] + 4 - wy + 30 * slide
        draw_cat(c, p, t, x, y, -90)
        for k in range(3):
            c.drawLine(SHELF19[0] - 4 + k * 8, SHELF19[1] + 4, SHELF19[0] - 4 + k * 8, SHELF19[1] + 4 + 40 * slide,
                       stroke('#141418', 3))
    elif t < FLOOR19:
        k = seg(t, DROP19, FLOOR19, qin)
        p = kitty(x=0, y=0, s=0.85, dir=1, ground=None, **Q.scared(expr='scream'))
        x = SHELF19[0] - 60
        y = lerp(SHELF19[1] + 130, CG - 39, k)
        draw_cat(c, p, t, x, y, lerp(-90, -180, k))
    elif t < UP19:
        p = kitty(x=0, y=0, s=0.85, dir=1, ground=None, expr='dizzy', fn1=20, fn2=30, ff1=-10, ff2=10, bn1=-20,
                  bn2=10, bf1=20, bf2=30, head_dy=40)
        draw_cat(c, p, t, SHELF19[0] - 60, CG - 39, 180)
        S.stars_ring(c, SHELF19[0] - 120, CG - 90, 50, t)
    else:
        lick = t >= UP19 + 0.2
        p = kitty(x=SHELF19[0] - 80, y=0, s=0.85, dir=1, ground=CG, **Q.sit(expr='smug', facing=0.0, look=(0, 0)))
        if lick:
            l = 0.5 + 0.5 * math.sin((t - UP19) * 14)
            p.update(fn1=118, fn2=175 + 8 * l, head_tilt=10, expr='relief', facing=0.2)
        j = Q.cat(c, p, t)
        if lick:
            px, py = j['fn_p']
            S.oval(c, px + 8, py - 10, 9, 6, '#ff6f8a', 3)
    if t >= UP19 + 0.3:
        big_text(c, 'I MEANT TO', 470, 1255, 46, '#ffffff', -4, seg(t, UP19 + 0.3, UP19 + 0.45))
        big_text(c, 'DO THAT.', 470, 1312, 46, '#ffd23f', -4, seg(t, UP19 + 0.38, UP19 + 0.53))


sfx(JUMP19, 'jump', -6)
sfx(HANG19, 'claw', -2)
sfx(HANG19 + 0.15, 'scrape', -4)
sfx(DROP19, 'whistle_down', -6)
sfx(FLOOR19, 'thud', 0)
sfx(FLOOR19 + 0.05, 'boing', -10)
sfx(UP19, 'swish', -10)
sfx(UP19 + 0.3, 'ting', -6)
IMPACTS.append(FLOOR19)

# ================================================================================================= ENDING
E_HON = RAPID1
E_SLEEP = ws(100) - 0.14
E_KNOCK = ws(103) - 0.06
E_TREAT = ws(106) - 0.1
E_TEN = ws(108) - 0.08
E_AGAIN = ws(112) - 0.1
SUN_CAT = 520


def sun_room(c, t, beam_shift=0.0):
    PC.living_hq(c, sunbeam=False)
    beam = skia.Paint(AntiAlias=True)
    beam.setShader(skia.GradientShader.MakeLinear([skia.Point(790, 520), skia.Point(500, 1700)],
                                                  [C('#fff3c4', 0.7), C('#fff3c4', 0.12)]))
    pa = S.path_of([(640, 880), (940, 880), (820 + beam_shift, 1720), (260 + beam_shift, 1720)], True)
    c.drawPath(pa, beam)
    PC.rug(c, 540, 1690)


@shot(E_HON, E_SLEEP)
def s_honest(c, t):
    cam = Cam([(E_HON, dict(zoom=2.1, cx=560, cy=1420)), (E_SLEEP, dict(zoom=2.25, cx=560, cy=1430))])
    cam.apply(c, t)
    sun_room(c, t)
    p = kitty(x=SUN_CAT, y=0, s=1.0, dir=1, ground=CG, **Q.sit(expr='confused', facing=0.0, look=(0.3, -0.3),
                                                              head_tilt=-10))
    if t >= ws(99) + 0.25:
        p.update(expr='smug', head_tilt=0, look=(0, 0))
    soft(c, SUN_CAT, CG + 2, 100)
    Q.cat(c, p, t)


@shot(E_SLEEP, E_KNOCK)
def s_sleep18(c, t):
    u = seg(t, E_SLEEP, E_KNOCK)
    cam = Cam([(E_SLEEP, dict(zoom=1.25, cx=480, cy=1090)), (E_KNOCK, dict(zoom=1.3, cx=480, cy=1110))])
    cam.apply(c, t)
    sun_room(c, t, -260 * u)
    hh = 9 + 18 * u
    PC.wall_clock(c, 260, 560, 74, (int(hh) % 12, (hh % 1) * 60))
    p = kitty(x=SUN_CAT - 60 * u, y=0, s=1.0, dir=1, ground=CG, **Q.loaf(expr='sleep'))
    p.update(tail_a=-60, tail_curl=150)
    soft(c, p['x'], CG + 2, 100)
    Q.cat(c, p, t)
    E1.zzz(c, p['x'] + 100, CG - 200, t)
    big_text(c, '18 HRS', 560, 1180, 70, '#ffd23f', -4, seg(t, E_SLEEP + 0.1, E_SLEEP + 0.25))


KN_T0 = E_KNOCK + 0.1


@shot(E_KNOCK, E_TREAT)
def s_knock(c, t):
    cam = Cam([(E_KNOCK, dict(zoom=1.9, cx=790, cy=1320)), (E_TREAT, dict(zoom=2.05, cx=800, cy=1330))],
              [(KN_T0 + A.SWAT_DT, 12, 0.2)])
    cam.apply(c, t)
    PC.living_hq(c)
    soft(c, A.TABLE_X, 1598, 270)
    PC.coffee_table(c, A.TABLE_X, A.TABLE_Y, A.TABLE_W)
    p = A.swat_pose(t, KN_T0)
    p['expr'] = 'smug'
    Q.cat(c, p, t)
    px, py = A.swat_contact(KN_T0)
    x0 = px + 13 * 0.82 + 22 * 1.2
    tc = KN_T0 + A.SWAT_DT
    if t < tc:
        PC.cup(c, x0, A.TABLE_Y, 0, 1.2, '#5b8def')
    else:
        k = t - tc
        PC.cup(c, x0 + 900 * k, A.TABLE_Y - 380 * k + 1700 * k * k, 900 * k, 1.2, '#5b8def')
        if k < 0.12:
            S.burst(c, px + 20, py, 40 * (1 - k / 0.12), '#ffffff', 8, 4)


@shot(E_TREAT, E_TEN)
def s_treat(c, t):
    cam = Cam([(E_TREAT, dict(zoom=1.38, cx=660, cy=1300)), (E_TEN, dict(zoom=1.42, cx=650, cy=1300))])
    cam.apply(c, t)
    sun_room(c, t)
    toss = E_TREAT + 0.18
    catch = toss + 0.42
    pm = mom(x=905, facing=-1, expr='smile')
    j0 = S.solve(pm)
    swing = seg(t, toss - 0.15, toss, io)
    hand = (j0['shr'][0] - 60 - 40 * swing, j0['shr'][1] + 60 - 90 * swing)
    pm.update(hr=hand, hr_w=1)
    jm = S.figure(c, pm, t)
    S.hands_on_top(c, pm, jm, 'lr')
    jump = seg(t, catch - 0.22, catch, eout) * (1 - seg(t, catch + 0.1, catch + 0.35, ein))
    p = kitty(x=SUN_CAT + 40, y=0, s=1.0, dir=1, ground=CG - 120 * jump,
              **Q.stand(expr='excited' if t < catch else 'happy', look=(0.6, -0.6)))
    if jump > 0.05:
        p.update(Q.leap(expr='excited' if t < catch else 'happy'))
        p['ground'] = CG - 120 * jump
    soft(c, p['x'], CG + 2, 100)
    jc = Q.cat(c, p, t)
    mouth = (jc['head'][0] + 30, jc['head'][1] + 24)
    if t < toss:
        PC.treat(c, jm['handr'][0], jm['handr'][1] - 6, 1.3)
    elif t < catch:
        k = seg(t, toss, catch)
        x = lerp(jm['handr'][0], mouth[0], k)
        y = lerp(jm['handr'][1] - 6, mouth[1], k) - 160 * 4 * k * (1 - k)
        PC.treat(c, x, y, 1.3)
    else:
        if t < catch + 0.25:
            S.burst(c, mouth[0], mouth[1], 40 * (1 - seg(t, catch, catch + 0.25)), '#ffd23f', 8, 4)
            S.text(c, 'NOM', mouth[0] + 40, mouth[1] - 80, 44, '#ffffff', outline=8)


@shot(E_TEN, E_AGAIN)
def s_ten(c, t):
    cam = Cam([(E_TEN, dict(zoom=1.9, cx=600, cy=1360)), (E_AGAIN, dict(zoom=2.0, cx=600, cy=1360))],
              [(E_TEN + 0.15, 8, 0.2)])
    cam.apply(c, t)
    sun_room(c, t)
    p = kitty(x=SUN_CAT, y=0, s=1.0, dir=1, ground=CG, **Q.sit(expr='proud', facing=0.0, look=(0, 0)))
    up = seg(t, E_TEN, E_TEN + 0.18, back)
    p.update(fn1=lerp(-8, 72, up), fn2=lerp(-4, 118, up))
    soft(c, SUN_CAT, CG + 2, 100)
    j = Q.cat(c, p, t)
    px, py = j['fn_p']
    sc = 0.7
    K.score_card(c, px, py - 150 * sc, sc, '10/10', 4 * math.sin(t * 3))
    c.drawOval(skia.Rect.MakeLTRB(px - 11, py - 8, px + 11, py + 8), fill(Q.CAT['fur']))
    c.drawOval(skia.Rect.MakeLTRB(px - 11, py - 8, px + 11, py + 8), stroke('#1d1d24', 6.5))
    for k in range(3):
        a = t * 3 + k * 2.1
        S.sparkle(c, px + math.cos(a) * 170, py - 120 + math.sin(a) * 80, 18, '#ffd23f')


@shot(E_AGAIN, TAIL0)
def s_again(c, t):
    cam = Cam([(E_AGAIN, dict(zoom=1.7, cx=560, cy=1410)), (TAIL0, dict(zoom=2.0, cx=560, cy=1440))])
    cam.apply(c, t)
    sun_room(c, t)
    st = seg(t, E_AGAIN, E_AGAIN + 0.3, io) * (1 - seg(t, E_AGAIN + 0.55, E_AGAIN + 0.8, io))
    p = kitty(x=SUN_CAT, y=0, s=1.0, dir=1, ground=CG, **Q.stand(expr='happy', facing=0.3))
    if st > 0:
        p.update(pitch=-14 * st, fn1=lerp(-6, 60, st), fn2=lerp(6, 75, st), expr='sleep', stretch=1 + 0.12 * st)
    if t >= E_AGAIN + 0.8:
        p.update(Q.loaf(expr='sleep'), tail_a=-60, tail_curl=150)
    soft(c, SUN_CAT, CG + 2, 100)
    Q.cat(c, p, t)
    if t >= E_AGAIN + 0.9:
        E1.zzz(c, SUN_CAT + 100, CG - 200, t)


sfx(E_HON + 0.1, 'meow_short', -14)
sfx(E_SLEEP, 'snore', -8)
sfx(E_SLEEP + 0.05, 'tick', -10)
sfx(KN_T0 + A.SWAT_DT - 0.02, 'swat', -3)
sfx(KN_T0 + A.SWAT_DT + 0.3, 'crash_far', -8)
sfx(E_TREAT + 0.18, 'swish', -10)
sfx(E_TREAT + 0.6, 'crunch', -4)
sfx(E_TEN + 0.05, 'cheer_pop', -6)
sfx(E_AGAIN + 0.1, 'purr', -4)

# ======================================================================================= TAIL: rule #20 twist
from common import SCENE_TOTAL, SHIFT  # noqa: E402

DREAM = TAIL0 + 0.62
WAKE = DREAM + 0.28
SPARK = TAIL0 + 1.75
POOF20 = TAIL0 + 2.1
REVEAL = POOF20 + 0.35
NOT_AGAIN = REVEAL + 0.15
ANNOUNCE = NOT_AGAIN + 1.2
END0 = SCENE_TOTAL - 1.75
BED_HIP = (430, 1302)
FISH_BED = (430, 1262)


def boy20(t):
    p = E1.P(x=BED_HIP[0], y=BED_HIP[1], s=0.95, ground=None, ll1=90, ll2=92, lr1=86, lr2=90, **BOY)
    up = seg(t, WAKE, WAKE + 0.18, back)
    p.update(torso=lerp(-90, 0, up), head=lerp(0, -6, up), expr='sleep' if t < WAKE else 'gasp',
             sweat=1.0 if t >= WAKE else 0.0)
    p.update(al1=lerp(82, -30, up), al2=lerp(86, -10, up), ar1=lerp(98, 30, up), ar2=lerp(94, 10, up))
    if t >= WAKE + 0.3:
        u = seg(t, WAKE + 0.3, WAKE + 0.45, io)
        jh = E1.joints_of(p)
        hx, hy = jh['head']
        p.update(hl=(hx - 60, hy + 40), hr=(hx + 60, hy + 40), hl_w=u, hr_w=u, arms_front=True,
                 expr='gasp' if t < WAKE + 0.6 else 'relief')
    if t >= SPARK:
        p.update(expr='shock', eye_pop=0.7, hl_w=0, hr_w=0, al1=-150, al2=-170, ar1=150, ar2=170)
    return p


def fish_flop(t):
    """Position, angle and mouth of the flopping fish on the bed."""
    k = max(0.0, t - REVEAL)
    hop = abs(math.sin(k * 7.5)) * 70 * (0.6 + 0.4 * math.cos(k * 1.3))
    ang = 28 * math.sin(k * 7.5 + 0.8)
    mouth = 0.5 + 0.5 * math.sin(k * 11)
    return FISH_BED[0] + 12 * math.sin(k * 3), FISH_BED[1] - hop, ang, mouth


@shot(TAIL0, SCENE_TOTAL + 0.01)
def s_tail(c, t):
    if t < DREAM:
        cam = Cam([(TAIL0, dict(zoom=2.0, cx=560, cy=1440)), (DREAM, dict(zoom=2.3, cx=570, cy=1450))])
        cam.apply(c, t)
        sun_room(c, t)
        p = kitty(x=SUN_CAT, y=0, s=1.0, dir=1, ground=CG, **Q.loaf(expr='sleep'))
        p.update(tail_a=-60, tail_curl=150)
        Q.cat(c, p, t)
        E1.zzz(c, SUN_CAT + 100, CG - 200, t)
        w = seg(t, DREAM - 0.35, DREAM)
        if w > 0:
            for i in range(4):
                c.drawCircle(SUN_CAT, CG - 100, 80 + 120 * i * w, stroke('#ffffff', 10, 0.6 * w))
        return
    if t < END0:
        cam = Cam([(DREAM, dict(zoom=1.75, cx=370, cy=1230)), (POOF20, dict(zoom=1.85, cx=380, cy=1225)),
                   (REVEAL, dict(zoom=2.0, cx=400, cy=1230), 'eout'), (ANNOUNCE, dict(zoom=2.05, cx=410, cy=1220)),
                   (ANNOUNCE + 0.25, dict(zoom=2.35, cx=430, cy=1170), 'eout'), (END0, dict(zoom=2.45, cx=430, cy=1165))],
                  [(WAKE, 10, 0.3), (NOT_AGAIN, 26, 0.6)])
        cam.apply(c, t)
        E1.bedroom_set(c, 99.0, mirror=False)
        if t < POOF20 + 0.12:
            p = boy20(t)
            j = S.figure(c, p, t)
            if t < WAKE:
                K.blanket_body(c, max(j['shl'][0], j['shr'][0]) + 22, 586, 1330, '#7fa8ff', chest=78, legs=50)
                S.figure(c, dict(p, only_arms=True), t, j)
            else:
                K.blanket_body(c, BED_HIP[0] - 12, 586, 1330, '#7fa8ff', chest=56, legs=50)
            if WAKE + 0.45 <= t < SPARK:
                say(c, 'PHEW!', j['head'][0] + 30, j['head'][1] - 150, 44, seg(t, WAKE + 0.45, WAKE + 0.6),
                    tail=(-1, 1))
            if t >= SPARK - 0.05:
                for k in range(6):
                    a = t * 9 + k * 1.05
                    S.sparkle(c, BED_HIP[0] + math.cos(a) * 170, 1180 + math.sin(a) * 110, 18, '#ffe36b')
        else:
            K.blanket(c, 250, 600, 1330, 0, '#7fa8ff')
            fx, fy, fa, fm = fish_flop(t)
            PC.soft_shadow(c, fx, 1300, 110)
            PC.goldfish(c, fx, fy, 0.95, t, fa, 1, 'shock', fm, 0.6 * elastic(seg(t, REVEAL, REVEAL + 0.4)) +
                        0.3 * (t >= REVEAL + 0.4), (0.0, 0.0), 0.5)
            if t >= REVEAL:
                k = (t - REVEAL)
                for i in range(3):
                    a = ((k * 1.4 + i / 3.0) % 1.0)
                    bx = fx + 110 + 20 * math.sin(i * 2 + k * 5)
                    by = fy - 20 - a * 220
                    c.drawCircle(bx, by, 9 + 5 * i, stroke('#7fc8ff', 4, 1 - a))
            if t >= ANNOUNCE:
                say(c, 'blub?', fx + 140, fy - 150, 34, seg(t, ANNOUNCE + 0.5, ANNOUNCE + 0.65), tail=(-1, 1))
        E1.poof(c, BED_HIP[0] + 20, 1180, 260, seg(t, POOF20 - 0.05, POOF20 + 0.55))
        if NOT_AGAIN <= t < ANNOUNCE:
            u = seg(t, NOT_AGAIN, NOT_AGAIN + 0.18)
            out = seg(t, ANNOUNCE - 0.15, ANNOUNCE)
            c.save()
            c.translate(400, 990)
            c.rotate(-6 + 3 * math.sin(t * 30))
            sc = back(u) * (1 - out)
            c.scale(sc, sc)
            S.text(c, 'NOT', 0, -40, 90, '#ffffff', outline=16, ocol='#ff2d55')
            S.text(c, 'AGAIN!!', 0, 60, 110, '#ffd23f', outline=18, ocol='#141418')
            c.restore()
        if DREAM <= t < DREAM + 0.2:
            c.drawRect(skia.Rect.MakeLTRB(-900, -900, 2000, 2800), fill('#ffffff', 1 - (t - DREAM) / 0.2))
        return
    end_card(c, t)


NEXT_LINES = [('NEXT TIME...', 74, '#ffffff', 0.0), ('I TURN INTO', 96, '#ffffff', 0.25), ('A FISH!', 176, '#ffd23f', 0.5)]


def announce(c, t):
    """Screen-space English line: what I turn into next."""
    if not (ANNOUNCE <= t < END0):
        return
    k = t - ANNOUNCE
    out = seg(t, END0 - 0.12, END0)
    ys = (340, 470, 650)
    for (txt, size, col, d), y in zip(NEXT_LINES, ys):
        u = seg(k, d, d + 0.16)
        if u <= 0:
            continue
        c.save()
        c.translate(540, y)
        c.rotate(-4 if txt != 'A FISH!' else -6 + 2 * math.sin(t * 9))
        sc = back(u) * (1 - out)
        c.scale(sc, sc)
        S.text(c, txt, 0, size * 0.35, size, col, outline=size * 0.2, ocol='#141418')
        c.restore()


def end_card(c, t):
    k = t - END0
    c.clear(C('#0f4c75'))
    c.save()
    c.translate(540, 960)
    c.rotate(k * 12)
    for i in range(16):
        c.save()
        c.rotate(i * 22.5)
        S.shape(c, [(0, 0), (1400, -110), (1400, 110)], '#135f91' if i % 2 else '#11567f', 0)
        c.restore()
    c.restore()
    for i in range(14):
        a = ((k * 0.5 + i / 14.0) % 1.0)
        bx = 80 + (i * 167) % 940
        c.drawCircle(bx, 1900 - a * 1900, 10 + (i % 4) * 6, stroke('#8fd6ff', 5, 0.7 * (1 - a)))
    u = seg(k, 0.0, 0.25)
    c.save()
    c.translate(540, 560)
    c.scale(back(u), back(u))
    S.rrect(c, -230, -150, 460, 92, 46, '#ff2d55', 0)
    S.text(c, 'PART 3', 0, -88, 64, '#ffffff', outline=0)
    S.text(c, 'IF I WERE', 0, 30, 100, '#ffffff', outline=16)
    S.text(c, 'A FISH', 0, 190, 170, '#ffb347', outline=22)
    c.restore()
    fy = 1180 - 40 * abs(math.sin(k * 6)) + 400 * (1 - eout(seg(k, 0.1, 0.4)))
    PC.goldfish(c, 540, fy, 1.6, t, 14 * math.sin(k * 6), 1, 'happy', 0.4 + 0.4 * math.sin(k * 10), 0.0,
                (0.0, 0.0), 0.3)
    v = seg(k, 0.4, 0.62)
    c.save()
    c.translate(540, 1530)
    c.scale(back(v), back(v))
    S.rrect(c, -320, -74, 640, 136, 68, '#ff2d55', 10)
    S.text(c, 'FOLLOW', 0, 24, 70, '#ffffff', outline=0)
    c.restore()
    w = seg(k, 0.7, 0.9)
    if w > 0:
        S.text(c, "SO YOU DON'T MISS IT", 540, 1700, 46, '#ffd23f', outline=8, alpha=w)


sfx(TAIL0 + 0.05, 'snore', -10)
sfx(DREAM - 0.3, 'cosmic', -8)
sfx(DREAM, 'whoosh_up', -6)
sfx(WAKE, 'gasp_wake', -2)
sfx(WAKE + 0.5, 'relief_ding', -6)
sfx(SPARK, 'sparkle', -4)
sfx(POOF20, 'poof_big', 0)
sfx(REVEAL, 'flop', -2)
sfx(REVEAL + 0.42, 'flop', -4)
sfx(REVEAL + 0.84, 'flop', -4)
sfx(REVEAL + 1.26, 'flop', -6)
sfx(NOT_AGAIN, 'scream', -3)
sfx(NOT_AGAIN + 0.02, 'slam', -4)
sfx(ANNOUNCE, 'whoosh', -6)
sfx(ANNOUNCE + 0.02, 'ding', -6)
sfx(ANNOUNCE + 0.5, 'bass_hit', -6)
sfx(ANNOUNCE + 0.55, 'blub', -2)
sfx(ANNOUNCE + 1.0, 'blub', -4)
sfx(END0, 'whoosh_up', -8)
sfx(END0 + 0.15, 'blub', -6)
IMPACTS.append(NOT_AGAIN)


def overlay(c, t):
    announce(c, t)
    t0, t1 = BANNER20
    if t0 <= t < t1:
        u = seg(t, t0, t0 + 0.18)
        sc = (2.2 - 1.2 * eout(u)) * (1 - seg(t, t1 - 0.15, t1))
        c.save()
        c.translate(540, 420)
        c.rotate(-4)
        c.scale(sc, sc)
        S.rrect(c, -380, -96, 760, 250, 34, '#ff2d55', 12, '#141418')
        S.text(c, 'RULE #20', 0, 18, 96, '#ffffff', outline=0)
        S.text(c, 'NEVER FALL ASLEEP', 0, 110, 56, '#ffd23f', outline=0)
        c.restore()
