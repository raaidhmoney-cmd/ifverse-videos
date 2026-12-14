"""IF I WERE A BOY - every shot keyed to the narration's word times (same engine and look as Ep 1)."""
import json
import math
import sys

sys.path.insert(0, '/home/claude/stick')
sys.path.insert(0, '/home/claude/stick/boy')
import numpy as np  # noqa: E402
import skia  # noqa: E402

import boy_kit as BK  # noqa: E402
import ep as E1  # noqa: E402
import ep2 as E2  # noqa: E402
import kit as K  # noqa: E402
import stick as S  # noqa: E402
from stick import (C, INK, Cam, back, clamp, eout, ein, elastic, figure, fill, io, lerp, lin, qin, qout,  # noqa: E402
                   seg, stroke)

WD = json.load(open('/home/claude/stick/boy/vo/words_final.json'))
META = json.load(open('/home/claude/stick/boy/vo/meta.json'))
TOTAL = META['total']
FREEZE0, FREEZE1 = META['freeze0'], META['freeze1']
END0 = META['end0']


def ws(i):
    return WD[i]['s']


def we(i):
    return WD[i]['e']


SHOTS = []
EVENTS = []
IMPACTS = []
STICKERS = []          # (t0, t1, kind, x, y, r, rot)
LABELS = []            # (t0, t1, text, x, y, size, col, bg, rot)


def shot(t0, t1):
    def deco(fn):
        SHOTS.append((t0, t1, fn))
        return fn
    return deco


def sfx(t, name, g=0.0):
    EVENTS.append((t, name, g))


P = E1.P
J = E1.joints_of
shadow = E1.shadow
GIRL_PJ = E1.HERO_PJ
BOY_PJ = E1.BOY_PJ
BOY = dict(hair='boy', top='#ff8fb8', pants='#4a78c9')
GIRL = dict(E1.HERO)
BRO = dict(hair='boy', hair_col='#6b3e26', top='#ff9f1c', pants='#3f5a8a')
BRO_GIRL = dict(hair='girl', hair_col='#6b3e26', top='#ff9f1c', pants='#3f5a8a')
JESS = dict(E1.JESS)
F2 = dict(hair='bun', hair_col='#d08a3c', dress='#4fc3c6')
SG = E2.SG
X2, S2, G2 = E1.X2, E1.S2, E1.G2
MIRROR, AXIS = E1.MIRROR, E1.AXIS
CRACK_T = ws(38) + 0.08


def on_ground(p, ground):
    """For a body rotated about its feet: put the feet on the ground."""
    j0 = J(dict(p, rot=0, pivot='hip', y=0))
    p['y'] = ground - max(j0['ftl'][1], j0['ftr'][1]) - 6
    return p


def mirror_pass(c, g, t, fn, crack=True):
    E1.reflect(c, g, AXIS, fn)
    K.mirror_shine(c, g)
    if crack and t >= CRACK_T:
        E1.mirror_crack(c, g, clamp((t - CRACK_T) / 0.12))


def bedroom(c, t, night=0.0, clock=None, mirror=True):
    K.room(c, E1.FLOOR_Y, E1.CEIL)
    K.window(c, 130, 560, 300, 330, night=night > 0.5)
    K.frame_pic(c, 520, 560, 150, 190, 1)
    K.bed(c, 30, 600, E1.FLOOR_Y)
    K.pillow(c, 70, 1250, 200, 80)
    if clock is not None:
        BK.wall_clock(c, 860, 650, 62, *clock)
    return K.mirror(c, *MIRROR, ground=E1.FLOOR_Y) if mirror else None


def night_tint(c, a):
    if a > 0:
        c.drawRect(skia.Rect.MakeLTRB(-900, -900, 2200, 3000), fill('#1a1f4a', 0.45 * a))


def label(c, txt, x, y, size, col='#ffffff', bg='#141418', rot=-3.0, sc=1.0):
    if sc <= 0:
        return
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(sc, sc)
    w = S.text_w(txt, size) + size * 0.8
    S.rrect(c, -w / 2, -size * 0.85, w, size * 1.35, size * 0.3, bg, size * 0.1, '#141418')
    S.text(c, txt, 0, size * 0.25, size, col, outline=0)
    c.restore()


def stamp(c, txt, x, y, u, col='#2fbf5b', rot=-14, size=84):
    if u <= 0:
        return
    sc = lerp(2.2, 1.0, eout(u))
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(sc * 0.55, sc * 0.55)
    w = S.text_w(txt, size) + 60
    S.rrect(c, -w / 2, -55, w, 110, 18, None, 12, col, alpha=min(1, u * 2))
    S.text(c, txt, 0, 30, size, col, outline=0, alpha=min(1, u * 2))
    c.restore()


def cheeks(c, head, R, u):
    """Stuffed cheeks (pizza)."""
    if u <= 0:
        return
    hx, hy = head
    for sx in (-1, 1):
        S.oval(c, hx + sx * R * (0.62 + 0.18 * u), hy + R * 0.38, R * 0.42 * u + 4, R * 0.36 * u + 4, '#ffffff',
               5)
        S.oval(c, hx + sx * R * (0.66 + 0.18 * u), hy + R * 0.42, R * 0.13 * u, R * 0.08 * u, '#ff9fb4', 0)


def cobweb(c, x, y, r, u):
    if u <= 0:
        return
    p = stroke('#ffffff', 3, 0.85)
    n = 7
    for k in range(n):
        a = math.radians(-180 + k * 180 / (n - 1))
        c.drawLine(x, y, x + math.cos(a) * r * u, y + math.sin(a) * r * u, p)
    for ring in range(1, 4):
        rr = r * u * ring / 4
        pa = skia.Path()
        for k in range(n):
            a = math.radians(-180 + k * 180 / (n - 1))
            pt = (x + math.cos(a) * rr, y + math.sin(a) * rr)
            if k == 0:
                pa.moveTo(*pt)
            else:
                pa.lineTo(*pt)
        c.drawPath(pa, p)


def thought_cloud(c, x, y, w, h, u):
    if u <= 0:
        return
    sc = back(u)
    c.save()
    c.translate(x, y)
    c.scale(sc, sc)
    for k in range(9):
        a = k * 2 * math.pi / 9
        c.drawCircle(math.cos(a) * w * 0.42, math.sin(a) * h * 0.38, h * 0.3, fill('#ffffff'))
        c.drawCircle(math.cos(a) * w * 0.42, math.sin(a) * h * 0.38, h * 0.3, stroke(INK, 6))
    c.drawOval(skia.Rect.MakeLTRB(-w * 0.45, -h * 0.4, w * 0.45, h * 0.4), fill('#ffffff'))
    c.restore()
    for k, (dx, dy, r) in enumerate(((-w * 0.32, h * 0.62, 16), (-w * 0.42, h * 0.86, 10))):
        S.oval(c, x + dx, y + dy, r * sc, r * sc, '#ffffff', 5)


# ===================================================================================== COLD OPEN (hook)
C1 = ws(25) - 0.12
DEEP_X = 540


def deep_arm(p, depth, t, side='r'):
    """Arm into the right pocket: depth 0 = hand at the pocket mouth, 1 = elbow, 2 = shoulder."""
    dd = min(depth, 1.5)
    p.update(torso=9 * dd, head=7 * dd)
    j0 = J(p)
    mx, my = BK.pocket_mouth(j0, side, p['s'])
    p.update(hr=(mx + 4, my + 24 + 26 * dd), hr_w=1.0)
    return p


@shot(0.0, C1)
def s_cold(c, t):
    yank = we(12) + 0.02
    if t < yank:
        wig = 0.08 * math.sin(t * 9)
        BK.pocket_insert(c, t, 1.92 + wig, BOY['top'], BOY['pants'], 'strain')
        return
    cam = Cam([(0.0, dict(zoom=1.55, cx=560, cy=1390)), (yank, dict(zoom=1.62, cx=560, cy=1380)),
               (yank + 0.15, dict(zoom=1.42, cx=560, cy=1360), 'eout'), (C1, dict(zoom=1.5, cx=560, cy=1360))],
              [(yank, 14, 0.3)])
    cam.apply(c, t)
    E2.street_bg(c, t)
    p = P(x=DEEP_X, y=0, s=1.0, ground=SG, expr='strain', sweat=1.0, **BOY)
    if t < yank:
        wig = 0.15 * math.sin(t * 9)
        p = deep_arm(p, 1.75 + wig, t)
        p['look'] = (0.5, 0.7)
    else:
        u = seg(t, yank, yank + 0.2, back)
        drop = ws(16)
        if t < drop:
            hold = (DEEP_X + 90, 1330)
            p.update(expr='grin' if t > ws(13) + 0.3 else 'relief', hr=(lerp(DEEP_X + 30, hold[0], u),
                                                                       lerp(1420, hold[1], u)), hr_w=1.0,
                     look=(0.5, 0.6))
        else:
            j0 = J(p)
            mx, my = BK.pocket_mouth(j0, 'r', 1.0)
            v = seg(t, drop, drop + 0.25, io)
            pat = ws(18) - 0.1
            if t < pat:
                p.update(hr=(lerp(DEEP_X + 90, mx + 4, v), lerp(1330, my - 30, v)), hr_w=1.0, expr='smile',
                         look=(0.4, 0.8))
            else:
                k = t - pat
                p.update(hr=(mx + 8, my + 10 + 10 * abs(math.sin(k * 16))), hr_w=1.0, look=(0.4, 0.8),
                         expr='confused' if t < ws(19) else 'shock', eye_pop=0.5 * seg(t, ws(19), ws(19) + 0.1))
    shadow(c, DEEP_X, SG, 150)
    j = figure(c, p, t)
    BK.denim_leg(c, j, 'r', 1.0, BOY['pants'])
    BK.pocket_line(c, j, 'r', 1.0, open_=1.0 if t < yank else 0.0)
    if t >= yank:
        drop = ws(16)
        if t < drop + 0.25:
            mx, my = BK.pocket_mouth(j, 'r', 1.0)
            v = seg(t, drop, drop + 0.25, io)
            hx, hy = j['handr']
            if v < 0.85:
                K.phone(c, hx, hy - 30 + 40 * v, 6, 0.8)
            S.hands_on_top(c, p, j, 'r')
        if t >= ws(19):
            S.icon(c, '?', j['head'][0] + 80, j['head'][1] - 100, 0.8, t)
    if t < yank and int(t * 3) % 2 == 0:
        S.text(c, '?!', j['head'][0] - 120, j['head'][1] - 60, 60, '#ffd23f', outline=9)


sfx(0.1, 'strain', -8)
sfx(we(12) + 0.02, 'cork', -2)
sfx(ws(16) + 0.2, 'pocket', -6)
sfx(ws(18), 'pat', -8)
sfx(ws(19), 'gasp_ding', -8)
sfx(C1 - 0.35, 'rewind', -3)


# ===================================================================================== WAKE UP
W1 = ws(33) - 0.1
POOF0 = ws(29) - 0.1


@shot(C1, W1)
def s_wake(c, t):
    cam = Cam([(C1, dict(zoom=1.95, cx=330, cy=1225)), (W1, dict(zoom=2.12, cx=300, cy=1235))],
              [(POOF0 + 0.3, 10, 0.3)])
    cam.apply(c, t)
    bedroom(c, t, mirror=False)
    boy = t >= POOF0 + 0.22
    kw = dict(expr='sleep')
    if t >= ws(32) - 0.05:
        kw = dict(expr='gasp', look=(0.6, -0.2))
    elif t < POOF0:
        kw['head'] = 4 * math.sin(t * 5)
    E1.lying(c, t, BOY_PJ if boy else GIRL_PJ, **kw)
    if t < POOF0 + 0.2:
        E1.zzz(c, E1.LIE_HEAD[0] + 40, E1.LIE_HEAD[1] - 70, t, 1.0)
    if ws(26) <= t < POOF0 + 0.2:
        for k in range(6):
            a = t * 9 + k * 1.05
            S.sparkle(c, E1.LIE_HEAD[0] + 120 + math.cos(a) * 190, E1.LIE_HEAD[1] + 10 + math.sin(a) * 80,
                      14 + 6 * math.sin(t * 20 + k), '#ffe36b')
    E1.poof(c, E1.LIE_HEAD[0] + 150, E1.LIE_HEAD[1] + 10, 230, seg(t, POOF0, POOF0 + 0.55))
    if t >= ws(32) - 0.05:
        S.icon(c, '!', E1.LIE_HEAD[0] + 30, E1.LIE_HEAD[1] - 115, 0.9, t)


sfx(C1 + 0.05, 'snore', -10)
sfx(ws(26), 'sparkle', -8)
sfx(POOF0, 'poof', -4)
sfx(ws(32) - 0.05, 'gasp_ding', -6)


# ===================================================================================== MIRROR REVEAL
W2 = ws(39) - 0.12


def mirror_kid(t):
    p = P(x=X2, y=0, s=S2, ground=G2, facing=1, expr='blank', **BOY_PJ)
    if t < ws(35) - 0.05:
        u = seg(t, W1, W1 + 0.3, io)
        p.update(facing=lerp(1, -0.6, u), look=(-0.8 * u, 0.3), expr='confused')
    elif t < ws(37) - 0.05:
        p.update(facing=-0.2, look=(0.2, -0.8), head=-6, expr='confused')
    elif t < ws(38) - 0.02:
        u = seg(t, ws(37) - 0.05, ws(37) + 0.25, io)
        jh = J(p)
        hx, hy = jh['head']
        R = 58 * S2
        p.update(facing=1, look=(0.9, 0), expr='blank', hr=(hx + R * 0.3, hy - R * 0.95), hr_w=u)
    else:
        u = seg(t, ws(38) - 0.02, ws(38) + 0.08, io)
        k = t - ws(38)
        p.update(facing=0, expr='scream', eye_pop=elastic(seg(t, ws(38), ws(38) + 0.4)), jaw=12 * u, wild=u,
                 al1=-150 + 14 * math.sin(k * 40), al2=-170, ar1=150 - 14 * math.sin(k * 40), ar2=170,
                 look=(0, -0.3))
    return p


@shot(W1, W2)
def s_mirror(c, t):
    cam = Cam([(W1, dict(zoom=1.45, cx=640, cy=1240)), (ws(37), dict(zoom=1.55, cx=640, cy=1230)),
               (ws(38), dict(zoom=1.62, cx=610, cy=1200)), (ws(38) + 0.06, dict(zoom=2.25, cx=575, cy=1170), 'eout'),
               (W2, dict(zoom=2.1, cx=580, cy=1180))], [(ws(38), 14, 0.5)])
    cam.apply(c, t)
    g = bedroom(c, t)
    p = mirror_kid(t)
    mirror_pass(c, g, t, lambda cc: figure(cc, p, t))
    shadow(c, X2, G2, 120)
    figure(c, p, t)


sfx(ws(38), 'scream', -2)
sfx(ws(38) + 0.08, 'glass_crack', -4)
IMPACTS.append(ws(38))


# ===================================================================================== PROBLEM 1: getting ready
R1 = ws(65) - 0.12
SHIRT = ws(50) - 0.05
CLOCK_RUN = (ws(54), we(64) + 0.3)


def ready_kid(t):
    style = BOY if t >= SHIRT + 0.12 else BOY_PJ
    p = P(x=X2 - 60, y=0, s=S2, ground=G2, facing=0, expr='deadpan', **style)
    jh = J(p)
    hx, hy = jh['head']
    R = 58 * S2
    if t < ws(43):
        p.update(expr='deadpan', look=(0.6, 0))
    elif t < ws(48):
        u = seg(t, ws(43), ws(43) + 0.3, io)
        p.update(expr='proud', look=(0.6, -0.7), head=-6 * u, hl=(hx - R * 0.3, hy + R * 1.1), hl_w=u * 0.9)
    elif t < ws(49) - 0.05:
        p.update(expr='deadpan', al1=-60, al2=-80, ar1=60, ar2=80)
    elif t < SHIRT:
        u = seg(t, ws(49) - 0.05, ws(49) + 0.3, io)
        bx = lerp(hx + R * 0.9, hx - R * 0.5, seg(t, ws(49) + 0.05, ws(49) + 0.35, io))
        p.update(hr=(bx, hy - R * 1.35), hr_w=u, expr='focus', look=(0, -0.6))
    elif t < ws(51) - 0.05:
        p.update(expr='excited', look=(0, 0.4))
    elif t < ws(54):
        u = seg(t, ws(51) - 0.05, ws(51) + 0.2, back)
        hip = jh['hip'][1]
        p.update(expr='proud', hl=(p['x'] - 46, hip - 6), hr=(p['x'] + 46, hip - 6), hl_w=u, hr_w=u, head=-6)
    else:
        blink = (t * 1.3) % 1.0 < 0.06
        p.update(expr='sleep' if blink else 'deadpan', look=(0.5, -0.4))
    return p


def clock_time(t):
    u = seg(t, *CLOCK_RUN, ein)
    m = 119.5 * u
    return 7 + int(m) // 60, m % 60


@shot(W2, R1)
def s_ready(c, t):
    cam = Cam([(W2, dict(zoom=1.42, cx=600, cy=1200)), (ws(48), dict(zoom=1.48, cx=590, cy=1210)),
               (ws(54), dict(zoom=1.3, cx=640, cy=1150), 'io'), (R1, dict(zoom=1.36, cx=640, cy=1150))],
              [(SHIRT + 0.1, 8, 0.25)])
    cam.apply(c, t)
    hh, mm = clock_time(t)
    g = bedroom(c, t, clock=(hh, mm, (t * 60 if t < CLOCK_RUN[0] else 0) % 60))
    p = ready_kid(t)
    mirror_pass(c, g, t, lambda cc: figure(cc, p, t))
    shadow(c, p['x'], G2, 120)
    j = figure(c, p, t)
    if ws(49) - 0.05 <= t < SHIRT:
        hx, hy = j['handr']
        BK.hairbrush(c, hx, hy, -100, 0.75)
        S.hands_on_top(c, p, j, 'r')
    E1.poof(c, j['neck'][0] if 'neck' in j else p['x'], j['hip'][1] - 120, 170, seg(t, SHIRT, SHIRT + 0.45),
            '#e8e2f2', 5)
    # the girl she was: two hours of hair
    cu = seg(t, ws(43), ws(43) + 0.25) * (1 - seg(t, ws(48) - 0.1, ws(48) + 0.1))
    if cu > 0:
        cx, cy = j['head'][0] + 270, j['head'][1] - 120
        thought_cloud(c, cx, cy, 340, 300, cu)
        if cu > 0.6:
            c.save()
            c.translate(cx - 10, cy + 20)
            c.scale(0.5, 0.5)
            mini = P(x=0, y=0, s=1.0, ground=330, expr='strain', puff=0.8, hlen=2.0, **GIRL_PJ)
            jm = J(mini)
            mini.update(hr=(jm['head'][0] + 150, jm['head'][1] - 30), hr_w=1.0)
            jm = figure(c, mini, t)
            K.hair_dryer(c, jm['handr'][0], jm['handr'][1], 0, 1.0, on=True, t=t)
            c.restore()
            label(c, '2 HOURS', cx + 20, cy + 150, 46, '#ffffff', '#ff2d55', -4)
    if ws(52) - 0.05 <= t < ws(54) + 0.3:
        u = seg(t, ws(52) - 0.05, ws(52) + 0.15, back) * (1 - seg(t, ws(54), ws(54) + 0.3))
        c.save()
        c.translate(900, 1120)
        c.scale(u, u)
        BK.stopwatch(c, 0, 0, 30 * seg(t, ws(52) - 0.05, ws(53)), 1.0)
        c.restore()
    if t >= ws(54):
        u = seg(t, ws(56), we(64))
        hx, hy = j['head']
        cobweb(c, hx - 30, hy - 40, 170, u)
        if t >= ws(58):
            a = t * 5
            fx, fy = hx + 120 * math.cos(a), hy - 90 + 50 * math.sin(a * 1.7)
            c.drawCircle(fx, fy, 7, fill(INK))
            S.oval(c, fx - 7, fy - 8, 7, 5, '#e8f6ff', 2)
            S.oval(c, fx + 7, fy - 8, 7, 5, '#e8f6ff', 2)
        if t >= we(64) - 0.2:
            label(c, '1 HOUR 59 MIN LATER', 540, 1500, 50, '#ffffff', '#141418', -3,
                  seg(t, we(64) - 0.2, we(64), back))


sfx(ws(43), 'pop', -8)
sfx(ws(43) + 0.2, 'dryer', -12)
sfx(ws(49), 'swish', -4)
sfx(SHIRT, 'poof', -6)
sfx(ws(51), 'ting', -6)
sfx(ws(52), 'tick', -6)
sfx(ws(52) + 0.5, 'tick', -6)
sfx(ws(54) + 0.2, 'clock_spin', -6)
sfx(ws(58), 'fly', -12)
sfx(we(64) - 0.1, 'crickets', -6)


# ===================================================================================== PROBLEM 2: the pockets
P2_END = ws(97) - 0.12
IN0 = ws(70) - 0.05
DIG = (ws(74) - 0.05, we(79) + 0.2)
OUT1 = ws(80) - 0.05
DROP = ws(83) - 0.05
PAT = ws(85) - 0.1
DIG2 = ws(86)
ITEMS = [('sock', ws(90)), ('sandwich', ws(92)), ('chicken', ws(96) - 0.1)]


def pocket_kid(t):
    p = P(x=DEEP_X, y=0, s=1.0, ground=SG, expr='smile', **BOY)
    j0 = J(p)
    mx, my = BK.pocket_mouth(j0, 'r', 1.0)
    if t < IN0:
        p.update(look=(0.4, 0.8), expr='smile')
        return p, 0.0, None
    if t < DIG[0]:
        u = seg(t, IN0, IN0 + 0.3, io)
        p.update(hr=(lerp(mx + 40, mx + 6, u), lerp(my - 60, my + 40, u)), hr_w=1.0, look=(0.4, 0.8),
                 expr='happy' if t > ws(72) else 'smile')
        return p, 0.0, None
    if t < OUT1:
        d = 2.0 * seg(t, DIG[0], DIG[1], io)
        p = deep_arm(p, d, t)
        p.update(expr='shock' if d < 1.2 else 'panic', eye_pop=0.3 * d, look=(0.4, 0.9), sweat=1.0 if d > 1 else 0)
        return p, d, None
    if t < DROP:
        u = seg(t, OUT1, OUT1 + 0.25, back)
        hold = (DEEP_X + 90, 1330)
        p.update(hr=(lerp(mx + 10, hold[0], u), lerp(my + 60, hold[1], u)), hr_w=1.0, expr='relief',
                 look=(0.5, 0.6))
        return p, 0.0, 'hold'
    if t < PAT:
        v = seg(t, DROP, DROP + 0.3, io)
        p.update(hr=(lerp(DEEP_X + 90, mx + 4, v), lerp(1330, my - 30, v)), hr_w=1.0, expr='smile',
                 look=(0.4, 0.8))
        return p, 0.0, 'drop'
    if t < DIG2:
        k = t - PAT
        p.update(hr=(mx + 8, my + 10 + 10 * abs(math.sin(k * 16))), hr_w=1.0, look=(0.4, 0.8),
                 expr='shock', eye_pop=0.5 * seg(t, PAT, PAT + 0.1))
        return p, 0.0, None
    d = 1.5 + 0.25 * math.sin((t - DIG2) * 11)
    p = deep_arm(p, d, t)
    p.update(expr='strain', look=(0.4, 0.9))
    return p, d, None


def item_fly(c, kind, t0, t, x0, y0, land_x):
    if t < t0:
        return
    k = t - t0
    dur = 0.55
    u = min(1.0, k / dur)
    x = lerp(x0, land_x, u)
    y = y0 - 420 * math.sin(math.pi * u) * (1 - 0.3 * u) + (SG - 30 - y0) * u
    ang = 400 * u if u < 1 else 20
    if kind == 'sock':
        BK.sock(c, x, y, ang, 0.9)
    elif kind == 'sandwich':
        BK.sandwich(c, x, y, ang, 0.9)
    else:
        K.rubber_chicken(c, x, y, ang if u < 1 else -70, 0.85)


@shot(R1, P2_END)
def s_pockets(c, t):
    cam = Cam([(R1, dict(zoom=1.32, cx=560, cy=1330)), (IN0, dict(zoom=1.5, cx=580, cy=1380)),
               (DIG[0], dict(zoom=1.55, cx=580, cy=1400)), (DIG[0] + 0.3, dict(zoom=2.0, cx=600, cy=1440), 'eout'),
               (DIG[1], dict(zoom=2.1, cx=600, cy=1450)), (OUT1 + 0.1, dict(zoom=1.45, cx=560, cy=1350), 'eout'),
               (DIG2, dict(zoom=1.45, cx=560, cy=1350)), (P2_END, dict(zoom=1.3, cx=520, cy=1360))],
              [(ws(72), 8, 0.25), (OUT1, 12, 0.3)])
    if DIG[0] + 0.25 <= t < OUT1:
        d = 2.0 * seg(t, DIG[0] + 0.25, DIG[1], io) + 0.06 * math.sin(t * 10)
        BK.pocket_insert(c, t, d, BOY['top'], BOY['pants'], 'panic' if d > 1.7 else 'strain')
        for k in range(2):
            u = ((t - DIG[0]) * 0.9 + k * 0.5) % 1.0
            S.text(c, 'deep...', 560 - k * 40, 1150 + u * 200, 60 - 14 * k, '#ffffff', outline=9, alpha=1 - u)
        return
    cam.apply(c, t)
    E2.street_bg(c, t)
    p, d, ph = pocket_kid(t)
    shadow(c, DEEP_X, SG, 150)
    j = figure(c, p, t)
    for kind, t0 in ITEMS:
        if t >= t0 + 0.55:
            item_fly(c, kind, t0, t, 0, 0, 0) if False else None
    inside = (IN0 + 0.2 <= t < OUT1) or (t >= DIG2 + 0.1)
    if inside or (ph == 'drop' and t >= DROP + 0.25):
        BK.denim_leg(c, j, 'r', 1.0, BOY['pants'])
    BK.pocket_line(c, j, 'r', 1.0, open_=1.0 if inside else 0.0)
    if ph in ('hold', 'drop'):
        hx, hy = j['handr']
        v = seg(t, DROP, DROP + 0.3, io) if ph == 'drop' else 0
        if v < 0.85:
            K.phone(c, hx, hy - 30 + 30 * v, 6, 0.8)
        S.hands_on_top(c, p, j, 'r')
    mx, my = BK.pocket_mouth(j, 'r', 1.0)
    for kind, t0 in ITEMS:
        item_fly(c, kind, t0, t, mx, my, {'sock': 250, 'sandwich': 330, 'chicken': 160}[kind])
        if t0 <= t < t0 + 0.2:
            S.burst(c, mx, my - 20, 60 * (1 - (t - t0) / 0.2), '#ffffff', 8, 4)
    if t < ws(72) + 1.6:
        stamp(c, 'REAL', mx + 130, my - 70, seg(t, ws(72), ws(72) + 0.12) * (1 - seg(t, ws(72) + 1.3, ws(72) + 1.6)),
              '#2fbf5b')
    if PAT <= t < DIG2:
        S.icon(c, '?', j['head'][0] + 90, j['head'][1] - 110, 0.8, t)


sfx(IN0 + 0.15, 'pocket', -6)
sfx(ws(72), 'stamp', -3)
sfx(DIG[0] + 0.1, 'slide_down', -6)
sfx(DIG[0] + 0.8, 'echo', -6)
sfx(OUT1, 'cork', -4)
sfx(DROP + 0.25, 'pocket', -6)
sfx(PAT, 'pat', -8)
sfx(ws(85), 'gasp_ding', -8)
sfx(DIG2 + 0.05, 'rummage', -6)
for _k, _t0 in ITEMS:
    sfx(_t0, 'pop', -4)
    sfx(_t0 + 0.55, 'squeak' if _k == 'chicken' else 'thud_soft', -4 if _k == 'chicken' else -10)
IMPACTS.append(ws(72))


# ===================================================================================== lunch
P3_START = ws(103) - 0.12
PHONE_POP = ws(99) - 0.05
CATCH = ws(101) - 0.05


@shot(P2_END, P3_START)
def s_lunch(c, t):
    cam = Cam([(P2_END, dict(zoom=1.55, cx=560, cy=1380)), (P3_START, dict(zoom=1.62, cx=560, cy=1370))],
              [(PHONE_POP, 8, 0.25)])
    cam.apply(c, t)
    E2.street_bg(c, t)
    E2.bench_front(c, E2.BENCH_X, E2.SEAT_Y)
    p = E2.sit_pose(expr='happy', **BOY)
    jp = J(p)
    hx, hy = jp['head']
    R = 58
    chew = math.sin(t * 14)
    if t < CATCH:
        p.update(hr=(hx + R * 0.7, hy + R * 0.9 + 6 * chew), hr_w=1.0, expr='happy', jaw=4 * max(0, chew))
    else:
        u = seg(t, CATCH, CATCH + 0.2, back)
        p.update(hl=(hx - R * 1.5, hy + R * 1.8), hl_w=u, hr=(hx + R * 0.7, hy + R * 1.6), hr_w=1.0,
                 expr='gasp' if t < ws(102) else 'excited', look=(-0.7, 0.3))
    shadow(c, E2.BENCH_X, SG, 170)
    j = figure(c, p, t)
    E2.bench_seat(c, E2.BENCH_X, E2.SEAT_Y)
    hx2, hy2 = j['handr']
    BK.sandwich(c, hx2 + 10, hy2 - 10, -20, 0.8, bitten=1.0)
    S.hands_on_top(c, p, j, 'r')
    mx, my = BK.pocket_mouth(j, 'r', 1.0)
    if t >= PHONE_POP:
        if t < CATCH:
            k = t - PHONE_POP
            u = min(1.0, k / (CATCH - PHONE_POP))
            px = lerp(mx, j['handl'][0] - 80, u)
            py = my - 360 * math.sin(math.pi * u * 0.5)
            K.phone(c, px, py, 360 * u, 0.8)
            for a in (-1, 1):
                c.drawLine(px + a * 40, py - 20, px + a * 58, py - 36, stroke(INK, 4))
        else:
            hx, hy = j['handl']
            K.phone(c, hx, hy - 20, -10, 0.8)
            S.hands_on_top(c, p, j, 'l')
            S.icon(c, '!', j['head'][0] - 60, j['head'][1] - 110, 0.8, t)
    label(c, '12:00 LUNCH', 540, 1190, 46, '#141418', '#ffd23f', -3, seg(t, P2_END, P2_END + 0.25, back))


sfx(P2_END + 0.1, 'whoosh', -8)
sfx(PHONE_POP, 'ring', -4)
sfx(CATCH, 'pat', -8)
sfx(ws(102), 'ting', -6)


# ===================================================================================== PROBLEM 3: the food
P3_TRIED = ws(116) - 0.12
TABLE_X = 600
TABLE_TOP = None
BITES = [ws(112) - 0.02, ws(113) - 0.02, ws(114) - 0.02, ws(115) - 0.02]
BRO_X = 860


def dining_bg(c, t):
    E2.living_set(c, plant=True)


def dining_table(c):
    return BK.table(c, TABLE_X, E1.FLOOR_Y + 30, 520, 270)


def bro_eat(t, bites, x=BRO_X):
    p = P(x=x, y=0, s=1.0, ground=G2, facing=-0.5, expr='happy', **BRO)
    jp = J(p)
    hx, hy = jp['head']
    R = 58
    n = 0
    for b in bites:
        if t >= b:
            n += 1
    if bites[0] - 0.3 <= t < bites[-1] + 0.25:
        k = min(range(len(bites)), key=lambda i: abs(t - bites[i]))
        b = bites[k]
        u = 1 - min(1.0, abs(t - b) / 0.18)
        p.update(hr=(lerp(TABLE_X + 40, hx - R * 0.2, u), lerp(1290, hy + R * 0.5, u)), hr_w=1.0,
                 jaw=14 * u, expr='excited', look=(-0.5, 0.5 - u))
    elif t >= bites[-1] + 0.25:
        k = t - bites[-1]
        hip = jp['hip'][1]
        p.update(hl=(x - 40, hip - 60), hr=(x + 40, hip - 70 + 8 * math.sin(k * 10)), hl_w=1, hr_w=1,
                 expr='smug', head=-6)
    return p, n


@shot(P3_START, P3_TRIED)
def s_pizza(c, t):
    cam = Cam([(P3_START, dict(zoom=1.32, cx=560, cy=1250)), (BITES[0], dict(zoom=1.45, cx=620, cy=1240)),
               (P3_TRIED, dict(zoom=1.48, cx=600, cy=1240))], [(b, 6, 0.15) for b in BITES])
    cam.apply(c, t)
    dining_bg(c, t)
    p, n = bro_eat(t, BITES)
    jb = figure(c, p, t)
    top = dining_table(c)
    BK.pizza(c, TABLE_X, top - 18, 110, 4 - n)
    if BITES[0] - 0.3 <= t < BITES[-1] + 0.25:
        S.hands_on_top(c, p, jb, 'r')
        k = min(range(4), key=lambda i: abs(t - BITES[i]))
        u = 1 - min(1.0, abs(t - BITES[k]) / 0.18)
        if u > 0.2 and t < BITES[k] + 0.02:
            hx, hy = jb['handr']
            BK.slice_(c, hx - 10, hy - 20, 0.9, 20)
    for i, b in enumerate(BITES):
        if t >= b:
            u = seg(t, b, b + 0.15, back)
            S.text(c, str(i + 1) + ('!' if i == 3 else ''), jb['head'][0] - 230 + i * 75, jb['head'][1] - 150,
                   70 * u, '#ffd23f', outline=10)
    kid = P(x=330, y=0, s=0.95, ground=G2, facing=0.6, expr='normal' if t < BITES[1] else 'shock',
            eye_pop=0.6 * seg(t, BITES[2], BITES[2] + 0.2), jaw=8 * seg(t, BITES[3], BITES[3] + 0.2), **BOY)
    shadow(c, 330, G2, 110)
    figure(c, kid, t)
    if t >= BITES[-1] + 0.3:
        S.text(c, 'BURP', jb['head'][0] - 130, jb['head'][1] - 30, 46, '#ffffff', outline=8,
               alpha=1 - seg(t, BITES[-1] + 0.9, BITES[-1] + 1.2))


sfx(P3_START, 'whip', -4)
for _b in BITES:
    sfx(_b, 'chomp', -2)
sfx(BITES[-1] + 0.35, 'burp', -4)


# ===================================================================================== tried to keep up (+ freeze)
NAP0 = FREEZE1
MY_BITES = [ws(122) - 0.02, ws(125) - 0.02]


@shot(P3_TRIED, NAP0)
def s_tried(c, t):
    cam = Cam([(P3_TRIED, dict(zoom=1.45, cx=520, cy=1240)), (MY_BITES[0], dict(zoom=1.7, cx=470, cy=1180)),
               (MY_BITES[1], dict(zoom=1.95, cx=450, cy=1140), 'eout'), (NAP0, dict(zoom=2.0, cx=450, cy=1140))],
              [(MY_BITES[0], 8, 0.2), (MY_BITES[1], 14, 0.3)])
    cam.apply(c, t)
    dining_bg(c, t)
    pb = P(x=BRO_X + 40, y=0, s=1.0, ground=G2, facing=-0.5, expr='smug', **BRO)
    jpb = J(pb)
    pb.update(hl=(BRO_X, jpb['hip'][1] - 60), hl_w=1)
    figure(c, pb, t)
    top = dining_table(c)
    kx = 450
    p = P(x=kx, y=0, s=0.95, ground=G2, facing=0, expr='determined', **BOY)
    jp = J(p)
    hx, hy = jp['head']
    R = 58 * 0.95
    grab = seg(t, ws(118), ws(119), io)
    n = sum(1 for b in MY_BITES if t >= b)
    if t < ws(118):
        p.update(expr='determined', hl=(kx - 30, jp['sh'][1] + 60), hr=(kx + 30, jp['sh'][1] + 60), hl_w=0.6,
                 hr_w=0.6)
        pz = None
    else:
        lift = (lerp(kx + 120, hx, grab), lerp(top - 30, hy + R * 1.15, grab))
        k = min(range(2), key=lambda i: abs(t - MY_BITES[i]))
        u = 1 - min(1.0, abs(t - MY_BITES[k]) / 0.15) if t >= MY_BITES[0] - 0.2 else 0
        lift = (lift[0], lift[1] - 18 * u)
        p.update(hl=(lift[0] - 70, lift[1]), hr=(lift[0] + 70, lift[1]), hl_w=1, hr_w=1, jaw=10 * u,
                 expr='strain' if n else 'determined', tears=1.0 if n >= 2 else 0.0, sweat=1.0 if n >= 1 else 0.0)
        pz = lift
    j = figure(c, p, t)
    if pz is None:
        BK.pizza(c, kx + 120, top - 18, 90, 4, box=False)
    else:
        c.save()
        c.translate(pz[0], pz[1] + 20)
        c.rotate(-8)
        BK.pizza(c, 0, 0, 90, 4 - n, box=False)
        c.restore()
        S.hands_on_top(c, p, j, 'lr')
    cheeks(c, j['head'], R, seg(t, MY_BITES[0], MY_BITES[0] + 0.2) * 0.6 + seg(t, MY_BITES[1], MY_BITES[1] + 0.2) * 0.6)
    for i, b in enumerate(MY_BITES):
        if t >= b:
            u = seg(t, b, b + 0.15, back)
            S.text(c, str(i + 1) + ('...' if i == 1 else ''), j['head'][0] - 60 + i * 90, j['head'][1] - 160,
                   64 * u, '#ffd23f', outline=10)


sfx(ws(117), 'knuckles', -6)
sfx(ws(118), 'swish', -8)
for _b in MY_BITES:
    sfx(_b, 'chomp', -3)
sfx(MY_BITES[1] + 0.2, 'gulp', -6)


# ===================================================================================== nap
P4_START = ws(132) - 0.12


@shot(NAP0, P4_START)
def s_nap(c, t):
    cam = Cam([(NAP0, dict(zoom=1.42, cx=560, cy=1330)), (P4_START, dict(zoom=1.5, cx=550, cy=1340))])
    cam.apply(c, t)
    dining_bg(c, t)
    pb = P(x=BRO_X + 40, y=0, s=1.0, ground=G2, facing=-0.5, expr='smug', **BRO)
    figure(c, pb, t)
    top = dining_table(c)
    BK.pizza(c, TABLE_X, top - 18, 110, 0)
    p = P(x=760, y=0, s=0.95, ground=None, pivot='feet', rot=-88, expr='sleep', al1=-30, al2=-20, ar1=60,
          ar2=80, **BOY)
    on_ground(p, G2 + 30)
    shadow(c, 590, G2 + 30, 230)
    j = figure(c, p, t)
    hx, hy = j['hip']
    S.oval(c, hx - 10, hy - 50, 70, 58, BOY['top'], 6)
    E1.zzz(c, j['head'][0] + 20, j['head'][1] - 60, t)
    BK.slice_(c, hx + 80, hy - 120, 0.9, 30)


sfx(NAP0 + 0.05, 'snore', -6)
sfx(NAP0 + 0.9, 'snore', -8)


# ===================================================================================== PROBLEM 4: the voice
LAUGH0 = ws(149) - 0.12
WALK_END = ws(136)
QUACK = ws(145) - 0.03
JX, FX = 720, 880


@shot(P4_START, LAUGH0)
def s_voice(c, t):
    cam = Cam([(P4_START, dict(zoom=1.25, cx=600, cy=1300)), (QUACK, dict(zoom=1.32, cx=560, cy=1290)),
               (QUACK + 0.06, dict(zoom=1.62, cx=470, cy=1220), 'eout'), (LAUGH0, dict(zoom=1.55, cx=490, cy=1230))],
              [(QUACK, 16, 0.4)])
    cam.apply(c, t)
    E2.street_bg(c, t)
    turned = t >= ws(138)
    pj = P(x=JX, y=0, s=0.98, ground=SG, facing=1 if not turned else -1, expr='smile', **JESS)
    pf = P(x=FX, y=0, s=0.95, ground=SG, facing=-1, expr='smile', **F2)
    if t >= QUACK:
        pj.update(expr='shock', eye_pop=0.7 * seg(t, QUACK, QUACK + 0.1))
        pf.update(expr='shock', eye_pop=0.7 * seg(t, QUACK + 0.05, QUACK + 0.15))
    elif not turned:
        pj['jaw'] = 6 * max(0, math.sin(t * 12))
    for pp, x in ((pj, JX), (pf, FX)):
        shadow(c, x, SG, 120)
        figure(c, pp, t)
    u = seg(t, P4_START, WALK_END, lin)
    kx = lerp(-150, 360, u)
    p = P(x=kx, y=0, s=0.95, ground=SG, facing=0.6, expr='grin', **BOY)
    if t < WALK_END:
        p.update(walk=(t - P4_START) * 1.8, walk_amp=1.0)
    elif t < QUACK:
        jp = J(p)
        hx, hy = jp['head']
        wv = math.sin((t - WALK_END) * 16)
        p.update(hr=(hx + 90 + 20 * wv, hy - 40), hr_w=1.0, expr='grin', jaw=6 * max(0, math.sin(t * 10)))
    else:
        jp = J(p)
        hx, hy = jp['head']
        u2 = seg(t, QUACK + 0.1, QUACK + 0.3, io)
        p.update(hl=(hx + 6, hy + 30), hl_w=u2, expr='shock', eye_pop=0.8 * seg(t, QUACK, QUACK + 0.12),
                 blush=seg(t, QUACK + 0.3, QUACK + 0.6))
    shadow(c, kx, SG, 120)
    j = figure(c, p, t)
    if t >= QUACK:
        k = t - QUACK
        hx, hy = j['head']
        u = seg(t, QUACK, QUACK + 0.12, back)
        c.save()
        c.translate(hx + 150, hy - 130)
        c.rotate(-10 + 4 * math.sin(k * 30) * (k < 0.4))
        c.scale(u, u)
        S.burst(c, 0, 0, 120, '#ffffff', 12, 6)
        S.text(c, 'QUACK!', 0, 22, 70, '#ffd23f', outline=12)
        c.restore()
        du = min(1.0, k / 0.7)
        dx = lerp(hx + 40, hx + 320, du)
        dy = hy + 20 - 380 * math.sin(math.pi * du) + (SG - 40 - hy - 20) * du
        if k >= 0.7:
            dy = SG - 40 - 30 * abs(math.sin((k - 0.7) * 12)) * math.exp(-(k - 0.7) * 6)
        BK.duck(c, dx, dy, 0.8, 30 * math.sin(k * 8))


sfx(P4_START, 'whip', -4)
sfx(P4_START + 0.1, 'steps', -10)
sfx(ws(138), 'hi_wave', -8)
sfx(QUACK, 'quack', 0)
sfx(QUACK + 0.75, 'squeak', -6)
IMPACTS.append(QUACK)


# ===================================================================================== they laughed
P5_START = ws(154) - 0.12


@shot(LAUGH0, P5_START)
def s_laugh(c, t):
    cam = Cam([(LAUGH0, dict(zoom=1.25, cx=600, cy=1300)), (P5_START, dict(zoom=1.3, cx=600, cy=1300))])
    cam.apply(c, t)
    E2.street_bg(c, t)
    k = t - LAUGH0
    pj = P(x=JX, y=0, s=0.98, ground=SG, facing=-1, expr='happy', torso=24 + 6 * math.sin(k * 14), tears=1.0,
           **JESS)
    jj = J(pj)
    pj.update(hl=(JX - 20, jj['hip'][1] - 50), hr=(JX + 30, jj['hip'][1] - 40), hl_w=1, hr_w=1)
    pf = P(x=FX, y=SG - 16 - 8 * abs(math.sin(k * 9)), s=0.95, ground=None, expr='happy', tears=1.0,
           ll1=-82, ll2=-96, lr1=82, lr2=96, torso=-14 * math.sin(k * 9), **F2)
    jf = J(pf)
    pf.update(hl=(FX - 30, jf['hip'][1] - 50), hr=(FX + 30, jf['hip'][1] - 45), hl_w=1, hr_w=1)
    for pp, x in ((pj, JX), (pf, FX)):
        shadow(c, x, SG, 140)
        figure(c, pp, t)
    p = P(x=360, y=0, s=0.95, ground=SG, facing=0, expr='sad', blush=1.0, sweat=1.0, **BOY)
    jp = J(p)
    hx, hy = jp['head']
    p.update(hl=(hx - 24, hy + 10), hr=(hx + 24, hy + 10), hl_w=1, hr_w=1, arms_front=True)
    shadow(c, 360, SG, 120)
    figure(c, p, t)
    for i in range(4):
        u = ((k * 0.9 + i / 4) % 1.0)
        S.text(c, 'HA', 640 + i * 90 + 20 * math.sin(i + k), 1120 - u * 160, 46, '#ffffff', outline=8, alpha=1 - u)
    label(c, '10 MINUTES LATER...', 540, 1520, 52, '#ffffff', '#141418', -3, seg(t, ws(152), ws(152) + 0.2, back))


sfx(LAUGH0, 'laugh_girls', -4)
STICKERS.append((LAUGH0 + 0.3, P5_START, 'laugh', 900, 700, 90, 10))


# ===================================================================================== PROBLEM 5: the shower
PAYOFF0 = ws(175) - 0.12
BOTTLE = (560, 1120)
SPOT = ws(160) - 0.05
LBL = [ws(162) - 0.03, ws(163) - 0.03, ws(164) - 0.03]
SAME = ws(166) - 0.03
BRO_IN = (ws(168) - 0.1, ws(170))
GRAB = ws(171)
SQUIRT = ws(173) - 0.05
BRO_OUT = we(174) + 0.05


def shower_kid(t):
    p = P(x=330, y=0, s=1.0, ground=G2, facing=0.6, expr='normal', look=(0.7, -0.5), **BOY)
    jp = J(p)
    if SPOT <= t < LBL[0]:
        p.update(expr='confused', look=(0.8, -0.6))
    elif LBL[0] <= t < SAME:
        k = min(range(3), key=lambda i: abs(t - LBL[i]))
        u = 1 - min(1.0, abs(t - LBL[k]) / 0.25)
        p.update(hr=(lerp(jp['sh'][0] + 120, BOTTLE[0] - 90, 0.6 + 0.4 * u), BOTTLE[1] - 120 - 20 * u), hr_w=1,
                 expr='focus', look=(0.8, -0.5))
    elif SAME <= t < BRO_IN[0]:
        p.update(facing=0, expr='deadpan', look=(0, 0))
    elif t >= BRO_IN[0]:
        p.update(facing=0.6, expr='shock' if t >= SQUIRT else 'confused', look=(0.9, -0.2),
                 eye_pop=0.7 * seg(t, SQUIRT, SQUIRT + 0.15))
    return p


@shot(P5_START, PAYOFF0)
def s_shower(c, t):
    cam = Cam([(P5_START, dict(zoom=1.3, cx=600, cy=1180)), (SPOT, dict(zoom=1.42, cx=560, cy=1130)),
               (SAME, dict(zoom=1.48, cx=520, cy=1150)), (BRO_IN[0], dict(zoom=1.25, cx=640, cy=1200), 'io'),
               (PAYOFF0, dict(zoom=1.25, cx=650, cy=1200))], [(SAME, 10, 0.3)])
    cam.apply(c, t)
    BK.bathroom(c, t)
    p = shower_kid(t)
    shadow(c, 330, G2, 120)
    j = figure(c, p, t)
    BK.towel(c, j)
    lines = [(txt, seg(t, LBL[i], LBL[i] + 0.15)) for i, txt in enumerate(('SHAMPOO', 'CONDITIONER', 'BODY WASH'))]
    held = GRAB <= t
    if held:
        px = lerp(1250, 840, seg(t, *BRO_IN, eout)) if t < BRO_OUT else lerp(840, 1350, seg(t, BRO_OUT, BRO_OUT + 0.6))
        pb = P(x=px, y=0, s=1.0, ground=G2, facing=-0.7, expr='happy', **BRO)
        jb = J(pb)
        hand = (px - 90, jb['sh'][1] + 90)
        pb.update(hr=hand, hr_w=1, hl=(px - 40, jb['hip'][1] - 60), hl_w=1,
                  walk=(t - BRO_IN[0]) * 2 if (t < BRO_IN[1] or t > BRO_OUT) else 0, walk_amp=1.0)
        jb = figure(c, pb, t)
        hx, hy = jb['handr']
        BK.big_bottle(c, hx, hy + 40, 0.45, lines, stamp='3-IN-1', ang=-120 if SQUIRT <= t < BRO_OUT else -10)
        BK.plates(c, jb['handl'][0] - 10, jb['handl'][1] + 10, 0.9, 4, seg(t, SQUIRT, SQUIRT + 0.4))
        S.hands_on_top(c, pb, jb, 'lr')
    else:
        if t >= BRO_IN[0]:
            px = lerp(1250, 840, seg(t, *BRO_IN, eout))
            pb = P(x=px, y=0, s=1.0, ground=G2, facing=-0.7, expr='happy', walk=(t - BRO_IN[0]) * 2, walk_amp=1.0,
                   **BRO)
            jb = J(pb)
            reach = seg(t, BRO_IN[1] - 0.1, GRAB, io)
            pb.update(hr=(lerp(px - 60, BOTTLE[0] + 20, reach), lerp(jb['sh'][1] + 120, BOTTLE[1] - 120, reach)),
                      hr_w=1, hl=(px - 40, jb['hip'][1] - 60), hl_w=1)
            jb = figure(c, pb, t)
            BK.plates(c, jb['handl'][0] - 10, jb['handl'][1] + 10, 0.9, 4, 0.0)
        BK.big_bottle(c, BOTTLE[0], BOTTLE[1], 0.7, lines, stamp='3-IN-1' if t >= SAME else None,
                      shine=seg(t, SPOT, SPOT + 0.2) * (1 - seg(t, LBL[0], LBL[0] + 0.3)))
    if SPOT <= t < LBL[0] + 0.2:
        a = seg(t, SPOT, SPOT + 0.15) * (1 - seg(t, LBL[0], LBL[0] + 0.2))
        pa = skia.Path()
        pa.addRect(skia.Rect.MakeLTRB(-900, -900, 2200, 3000))
        pa.addCircle(BOTTLE[0], BOTTLE[1] - 180, 210)
        pa.setFillType(skia.PathFillType.kEvenOdd)
        c.drawPath(pa, fill('#000000', 0.55 * a))
    if t >= SAME:
        if t < BRO_IN[0] + 0.3:
            stamp(c, '3-IN-1', BOTTLE[0] + 20, BOTTLE[1] - 110, seg(t, SAME, SAME + 0.12), '#e5243b', rot=10, size=70)
    if t >= SQUIRT:
        S.text(c, 'DISH SOAP?!', 560, 1430, 62, '#ffd23f', outline=11, alpha=seg(t, SQUIRT, SQUIRT + 0.15))


sfx(P5_START, 'whip', -4)
sfx(SPOT, 'ding', -2)
for _t in LBL:
    sfx(_t, 'pop', -6)
sfx(SAME, 'stamp', -3)
sfx(BRO_IN[0], 'steps', -10)
sfx(SQUIRT, 'squirt', -3)
sfx(SQUIRT + 0.2, 'bubbles', -8)
IMPACTS.append(SAME)


# ===================================================================================== payoff
NIGHT0 = ws(186) - 0.12
RECAP = [ws(183), ws(183) + 0.25, ws(184), ws(184) + 0.25, ws(185)]


def recap_icon(c, k, x, y, s, t):
    if k == 0:
        BK.wall_clock(c, x, y, 40 * s, 9, 0)
    elif k == 1:
        BK.sock(c, x, y, 20, 0.8 * s)
    elif k == 2:
        BK.slice_(c, x, y, 0.9 * s, -15)
    elif k == 3:
        BK.duck(c, x, y, 0.7 * s, 10)
    else:
        BK.big_bottle(c, x, y + 60, 0.28 * s, (), stamp=None)


@shot(PAYOFF0, NIGHT0)
def s_payoff(c, t):
    cam = Cam([(PAYOFF0, dict(zoom=1.5, cx=480, cy=1200)), (NIGHT0, dict(zoom=1.58, cx=480, cy=1190))])
    cam.apply(c, t)
    BK.living(c, t, tv_on=False)
    p = P(x=420, y=0, s=1.0, ground=G2, facing=0, expr='focus', look=(0.4, -0.6), **BOY)
    jp = J(p)
    hx, hy = jp['head']
    R = 58
    if t < ws(181):
        p.update(hr=(hx + R * 0.35, hy + R * 1.05), hr_w=1, arms_front=True, head=-5)
    elif t < ws(183):
        p.update(expr='deadpan', head=10 * math.sin((t - ws(181)) * 18) * (t < ws(182) + 0.3), look=(0, 0))
    else:
        u = seg(t, ws(184), ws(184) + 0.3, back)
        p.update(expr='smile', al1=lerp(-17, -60, u), al2=lerp(-9, -100, u), ar1=lerp(17, 60, u),
                 ar2=lerp(9, 100, u), head=6 * u, look=(0, 0))
    shadow(c, 420, G2, 120)
    j = figure(c, p, t)
    if t < ws(181):
        S.icon(c, '?', hx + 90, hy - 100, 0.8, t)
    for k, t0 in enumerate(RECAP):
        if t >= t0:
            u = seg(t, t0, t0 + 0.2, back)
            a = math.radians(-165 + k * 37)
            recap_icon(c, k, hx + math.cos(a) * 235, hy - 40 + math.sin(a) * 175, 1.3 * u, t)


sfx(PAYOFF0, 'whip', -4)
sfx(ws(181), 'boing', -10)
for _t in RECAP:
    sfx(_t, 'pop', -8)


# ===================================================================================== that night
KEEP0 = ws(197) - 0.12
POOF_N = ws(192) - 0.1
UP_N = ws(195) - 0.05
JUMP_N = (ws(196) - 0.05, we(196) + 0.2)
BED_HIP = E2.BED_HIP


def girl_bed(t):
    p = P(x=BED_HIP[0], y=BED_HIP[1], s=0.95, ground=None, ll1=90, ll2=92, lr1=86, lr2=90, **GIRL_PJ)
    up = seg(t, UP_N, UP_N + 0.18, back)
    p.update(torso=lerp(-90, 0, up), head=lerp(0, -6, up), expr='sleep' if t < UP_N else 'excited')
    p.update(al1=lerp(82, -150, up), al2=lerp(86, -170, up), ar1=lerp(98, 150, up), ar2=lerp(94, 170, up))
    return p


def girl_jump(t):
    t0, t1 = JUMP_N
    u = seg(t, t0, t1, lin)
    p = P(x=lerp(BED_HIP[0], 610, u), y=0, s=0.95, ground=None, expr='happy', **GIRL_PJ)
    h = 4 * u * (1 - u) * 330
    y0 = BED_HIP[1]
    y1 = J(dict(p, ground=1600))['hip'][1]
    p.update(y=lerp(y0, y1, u) - h, al1=-160, al2=-175, ar1=160, ar2=175, ll1=-30, ll2=10, lr1=30, lr2=-10)
    if u >= 1:
        k = t - t1
        p.update(ground=1600, y=0, al1=-150, al2=-170, ar1=150 + 10 * math.sin(k * 20), ar2=175, ll1=-8, ll2=-8,
                 lr1=8, lr2=8)
    return p


@shot(NIGHT0, KEEP0)
def s_night(c, t):
    cam = Cam([(NIGHT0, dict(zoom=1.9, cx=340, cy=1230)), (UP_N, dict(zoom=1.95, cx=350, cy=1220)),
               (JUMP_N[0] + 0.1, dict(zoom=1.4, cx=560, cy=1240), 'eout'), (KEEP0, dict(zoom=1.38, cx=580, cy=1240))],
              [(POOF_N + 0.2, 8, 0.3)])
    cam.apply(c, t)
    day = seg(t, POOF_N + 0.1, POOF_N + 0.5)
    g = bedroom(c, t, night=1.0 - day)
    girl = t >= POOF_N + 0.22
    if t < JUMP_N[0]:
        if not girl:
            E1.lying(c, t, BOY_PJ, expr='sleep', head=4 * math.sin(t * 5))
            E1.zzz(c, E1.LIE_HEAD[0] + 40, E1.LIE_HEAD[1] - 70, t, 1.0)
        elif t < UP_N:
            E1.lying(c, t, GIRL_PJ, expr='sleep')
        else:
            p = girl_bed(t)
            j = figure(c, p, t)
            K.blanket_body(c, BED_HIP[0] - 12, 586, 1330, '#7fa8ff', chest=56, legs=50)
    else:
        flat = seg(t, JUMP_N[0], JUMP_N[0] + 0.25, eout)
        K.blanket_body(c, BED_HIP[0] - 12, 586, 1330, '#7fa8ff', chest=lerp(56, 22, flat), legs=lerp(50, 16, flat),
                       feet=flat < 0.5)
        p = girl_jump(t)
        gg = (MIRROR[0] + 22, MIRROR[1] + 22, MIRROR[2] - 44, MIRROR[3] - 44)
        E1.reflect(c, gg, AXIS, lambda cc: figure(cc, p, t))
        K.mirror_shine(c, gg)
        if t > JUMP_N[1]:
            shadow(c, 610, 1600, 120)
        figure(c, p, t)
        for k in range(5):
            a = k * 1.25 + t * 2
            S.sparkle(c, p['x'] + math.cos(a) * 200, 1050 + math.sin(a) * 160, 20, '#ffd23f')
    night_tint(c, (1.0 - day) * 0.8)
    if ws(190) <= t < POOF_N + 0.2:
        for k in range(6):
            a = t * 9 + k * 1.05
            S.sparkle(c, E1.LIE_HEAD[0] + 120 + math.cos(a) * 190, E1.LIE_HEAD[1] + 10 + math.sin(a) * 80, 16,
                      '#ffe36b')
    E1.poof(c, E1.LIE_HEAD[0] + 150, E1.LIE_HEAD[1] + 10, 230, seg(t, POOF_N, POOF_N + 0.55))


sfx(NIGHT0, 'whoosh', -8)
sfx(NIGHT0 + 0.1, 'crickets', -10)
sfx(ws(190), 'sparkle', -8)
sfx(POOF_N, 'poof', -4)
sfx(POOF_N + 0.4, 'rooster', -8)
sfx(UP_N, 'gasp_ding', -6)
sfx(JUMP_N[0], 'jump', -6)
sfx(JUMP_N[1], 'cheer_pop', -4)


# ===================================================================================== keeping the pockets
BRO0 = ws(202) - 0.12


@shot(KEEP0, BRO0)
def s_keep(c, t):
    cam = Cam([(KEEP0, dict(zoom=1.55, cx=560, cy=1330)), (BRO0, dict(zoom=1.65, cx=560, cy=1320))])
    cam.apply(c, t)
    E2.street_bg(c, t)
    p = P(x=DEEP_X, y=0, s=1.0, ground=SG, expr='smug', **GIRL)
    d = 0.9 * seg(t, KEEP0 + 0.1, KEEP0 + 0.5, io)
    p = deep_arm(p, d, t)
    p.update(expr='wink' if t >= ws(201) - 0.05 else 'smug', torso=6 * d, head=-4, look=(0.6, 0))
    shadow(c, DEEP_X, SG, 150)
    j = figure(c, p, t)
    BK.denim_leg(c, j, 'r', 1.0, GIRL['pants'])
    BK.pocket_line(c, j, 'r', 1.0, open_=1.0)
    if t >= ws(199):
        for k in range(3):
            a = t * 3 + k * 2.1
            S.sparkle(c, DEEP_X + 160 + math.cos(a) * 60, 1400 + math.sin(a) * 80, 18, '#ffd23f')


sfx(KEEP0 + 0.1, 'pocket', -6)
sfx(ws(201), 'ting', -6)


# ===================================================================================== the brother screams
@shot(BRO0, END0 + 0.01)
def s_bro(c, t):
    SCR = ws(205) - 0.05
    cam = Cam([(BRO0, dict(zoom=1.45, cx=640, cy=1240)), (SCR, dict(zoom=1.55, cx=630, cy=1230)),
               (SCR + 0.06, dict(zoom=2.1, cx=590, cy=1170), 'eout'), (END0, dict(zoom=2.0, cx=590, cy=1180))],
              [(SCR, 18, 0.6)])
    cam.apply(c, t)
    g = bedroom(c, t)
    p = P(x=X2, y=0, s=S2, ground=G2, facing=1, expr='blank', look=(0.9, 0), **BRO_GIRL)
    if t >= SCR:
        u = seg(t, SCR, SCR + 0.1, io)
        k = t - SCR
        p.update(facing=0, expr='scream', eye_pop=elastic(seg(t, SCR, SCR + 0.4)), jaw=12 * u, wild=u,
                 al1=-150 + 14 * math.sin(k * 40), al2=-170, ar1=150 - 14 * math.sin(k * 40), ar2=170)
    E1.reflect(c, g, AXIS, lambda cc: figure(cc, p, t))
    K.mirror_shine(c, g)
    if t >= SCR + 0.08:
        E1.mirror_crack(c, g, clamp((t - SCR - 0.08) / 0.12))
    shadow(c, X2, G2, 120)
    figure(c, p, t)
    if t >= SCR:
        S.text(c, 'AAAAH!!', 590, 1480, 90, '#ffd23f', outline=14, alpha=seg(t, SCR, SCR + 0.1))
    # she peeks in from the left, giggling
    pk = P(x=lerp(120, 330, seg(t, BRO0 + 0.1, BRO0 + 0.5, eout)), y=0, s=0.95, ground=G2, facing=0.7,
           expr='happy' if t >= SCR + 0.3 else 'smug', **GIRL_PJ)
    jk = J(pk)
    pk.update(hl=(jk['head'][0] + 10, jk['head'][1] + 35), hl_w=seg(t, BRO0 + 0.5, BRO0 + 0.8, io))
    shadow(c, pk['x'], G2, 110)
    figure(c, pk, t)


sfx(BRO0, 'whoosh', -8)
sfx(ws(205) - 0.05, 'scream', -1)
sfx(ws(205) + 0.03, 'glass_crack', -5)
sfx(ws(205) + 0.4, 'giggle', -6)
IMPACTS.append(ws(205) - 0.05)


def end_card(c, t):
    u = seg(t, END0, END0 + 0.3, back)
    c.drawRect(skia.Rect.MakeXYWH(0, 0, S.W, S.H), fill('#000000', 0.35 * clamp((t - END0) / 0.3)))
    c.save()
    c.translate(S.W / 2, 860)
    c.scale(u, u)
    S.text(c, 'IF I WERE', 0, -60, 110, '#ffffff', outline=18)
    S.text(c, 'A BOY', 0, 90, 170, '#4fa3ff', outline=22)
    c.restore()
    v = seg(t, END0 + 0.45, END0 + 0.75, back)
    c.save()
    c.translate(S.W / 2, 1290)
    c.scale(v, v)
    S.rrect(c, -360, -70, 720, 130, 65, '#ff2d55', 10)
    S.text(c, 'COMMENT + FOLLOW', 0, 22, 62, '#ffffff', outline=0)
    c.restore()
