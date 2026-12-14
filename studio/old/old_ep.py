"""IF I WERE AN OLD MAN - every shot keyed to the narration's word times (same engine and look as Ep 1)."""
import json
import math
import sys

sys.path.insert(0, '/home/claude/stick')
sys.path.insert(0, '/home/claude/stick/boy')
sys.path.insert(0, '/home/claude/stick/old')
import skia  # noqa: E402

import boy_kit as BK  # noqa: E402
import ep as E1  # noqa: E402
import ep2 as E2  # noqa: E402
import kit as K  # noqa: E402
import old_kit as OK  # noqa: E402
import stick as S  # noqa: E402
from stick import (C, INK, Cam, back, clamp, eout, ein, elastic, figure, fill, io, lerp, lin, qin, qout,  # noqa: E402
                   seg, stroke)

WD = json.load(open('/home/claude/stick/old/vo/words_final.json'))
META = json.load(open('/home/claude/stick/old/vo/meta.json'))
TOTAL = META['total']
FREEZE0, FREEZE1 = META['freeze0'], META['freeze1']
END0 = META['end0']


D = [w['w'] for w in WD].index('Before') - 9


def M(i):
    """Word index of the first cut -> index in the final script (lines 3-4 cut, lunch moved to problem five)."""
    if i <= 8:
        return i                     # opening line: "I woke up as an old man for one day." (D words longer)
    if i <= 20:
        return i + D
    if i <= 33:
        raise ValueError(f'word {i} was cut from the script')
    if i <= 75:
        return i - 13 + D
    if i <= 93:
        return i + 26 + D
    if i <= 132:
        return i - 31 + D
    return i - 13 + D


def ws(i):
    return WD[M(i)]['s']


def we(i):
    return WD[M(i)]['e']


SHOTS = []
EVENTS = []
IMPACTS = []
STICKERS = []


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
BOY_PJ = E1.BOY_PJ
OLD_PJ = dict(hair='boy', hair_col=OK.WHITE_HAIR, top='#a9d6ff', pants='#86aee8')
OLD = dict(hair='boy', hair_col=OK.WHITE_HAIR, top='#c4936a', pants='#6b7280')
MOM = dict(E1.MOM)
JESS = dict(E1.JESS)
F2 = dict(hair='bun', hair_col='#d08a3c', dress='#4fc3c6')
CASHIER = dict(hair='bun', hair_col='#3b2a20', top='#4fc3c6', pants='#3f5a8a')
SG = E2.SG
X2, S2, G2 = E1.X2, E1.S2, E1.G2
MIRROR, AXIS = E1.MIRROR, E1.AXIS


def old(c, p, t, glasses='eyes', gummy=0.0, j=None):
    j = figure(c, p, t, j)
    OK.old_face(c, p, j, glasses, gummy)
    return j


def on_ground(p, ground):
    j0 = J(dict(p, rot=0, pivot='hip', y=0))
    p['y'] = ground - max(j0['ftl'][1], j0['ftr'][1]) - 6
    return p


def bedroom(c, t, night=0.0, clock=None, mirror=True):
    K.room(c, E1.FLOOR_Y, E1.CEIL)
    K.window(c, 130, 560, 300, 330, night=night > 0.5)
    K.frame_pic(c, 520, 560, 150, 190, 1)
    K.bed(c, 30, 600, E1.FLOOR_Y)
    K.pillow(c, 70, 1250, 200, 80)
    if clock is not None:
        BK.wall_clock(c, 860, 650, 62, *clock)
    return K.mirror(c, *MIRROR, ground=E1.FLOOR_Y) if mirror else None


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


def pop_text(c, txt, x, y, size, u, col='#ffd23f', rot=-8):
    if u <= 0:
        return
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    sc = back(clamp(u))
    c.scale(sc, sc)
    S.text(c, txt, 0, 0, size, col, outline=size * 0.18)
    c.restore()


def say(c, txt, x, y, size, u, tail=-1):
    if u <= 0:
        return
    c.save()
    c.translate(x, y)
    sc = back(clamp(u))
    c.scale(sc, sc)
    w = S.text_w(txt, size) + size * 1.2
    S.rrect(c, -w / 2, -size * 0.95, w, size * 1.7, size * 0.6, '#ffffff', 6)
    S.shape(c, [(tail * w * 0.12, size * 0.6), (tail * w * 0.28, size * 0.6), (tail * w * 0.36, size * 1.5)],
            '#ffffff', 0)
    S.text(c, txt, 0, size * 0.32, size, '#141418', outline=0)
    c.restore()


# ===================================================================================== COLD OPEN (hook)
C1 = ws(34) - 0.12
BEND = ws(18) - 0.1
CRACK0 = ws(20) - 0.15


def cold_old(t):
    p = P(x=640, y=0, s=S2, ground=G2, facing=-0.4, expr='confused', **OLD_PJ)
    jp = J(p)
    hx, hy = jp['head']
    R = 58 * S2
    if t < ws(9):
        k = t
        p.update(look=(-0.8 if (k * 1.3) % 2 < 1 else 0.6, 0.2), expr='worried',
                 hl=(p['x'] - 30, jp['hip'][1] - 30 + 10 * math.sin(k * 14)),
                 hr=(p['x'] + 30, jp['hip'][1] - 30 + 10 * math.sin(k * 14 + 1)), hl_w=1, hr_w=1)
        gl = 0.0
    elif t < ws(15):
        u = seg(t, ws(9), ws(9) + 0.3, io)
        p.update(facing=-1, hl=(lerp(p['x'] - 40, 300, u), lerp(jp['hip'][1], 1250, u)), hl_w=u, expr='worried',
                 look=(-0.8, 0.4))
        gl = 0.0
    elif t < BEND:
        p.update(facing=0, expr='grin', look=(0, 0))
        gl = 1.0
    else:
        u = seg(t, BEND, BEND + 0.35, io)
        p.update(facing=-1, torso=-62 * u, expr='focus' if t < CRACK0 else 'pain',
                 eye_pop=0.6 * seg(t, CRACK0, CRACK0 + 0.1), look=(-0.6, 0.6), sweat=1.0 if t >= CRACK0 else 0.0)
        if t >= CRACK0:
            jj = J(p)
            p.update(hr=(jj['hip'][0] + 30, jj['hip'][1] - 60), hr_w=1)
        gl = 0.0
    return p, gl


@shot(0.0, C1)
def s_cold(c, t):
    cam = Cam([(0.0, dict(zoom=1.45, cx=560, cy=1250)), (ws(13), dict(zoom=1.5, cx=560, cy=1240)),
               (ws(13) + 0.1, dict(zoom=2.3, cx=640, cy=1000), 'eout'), (ws(15) + 0.2, dict(zoom=2.2, cx=640, cy=1010)),
               (BEND, dict(zoom=1.45, cx=560, cy=1250), 'io'), (C1, dict(zoom=1.5, cx=540, cy=1260))],
              [(ws(13), 8, 0.25), (CRACK0, 18, 0.5)])
    cam.apply(c, t)
    g = bedroom(c, t)
    p, gl = cold_old(t)
    E1.reflect(c, g, AXIS, lambda cc: old(cc, p, t, glasses='head', gummy=gl))
    K.mirror_shine(c, g)
    shadow(c, p['x'], G2, 130)
    j = old(c, p, t, glasses='head', gummy=gl)
    if ws(13) <= t < ws(15) + 0.2:
        hx, hy = j['head']
        S.sparkle(c, hx + 30, hy - 75, 30 * abs(math.sin((t - ws(13)) * 8)), '#ffffff')
        S.sparkle(c, hx - 40, hy - 70, 22 * abs(math.sin((t - ws(13)) * 8 + 1)), '#ffffff')
    if ws(15) <= t < BEND:
        S.icon(c, '?', j['head'][0] + 90, j['head'][1] - 110, 0.8, t)
    if t >= CRACK0:
        pop_text(c, 'CRACK!', p['x'] + 80, j['hip'][1] - 190, 70, seg(t, CRACK0, CRACK0 + 0.12))
        OK.popcorn(c, j['hip'][0] + 20, j['hip'][1] - 80, 90, seg(t, CRACK0, CRACK0 + 0.6))
        if t >= CRACK0 + 0.3:
            pop_text(c, 'OOF!', p['x'] - 180, j['hip'][1] - 260, 60, seg(t, CRACK0 + 0.3, CRACK0 + 0.42),
                     '#ffffff', 6)


sfx(0.2, 'rummage', -8)
sfx(ws(9), 'swish', -8)
sfx(ws(13), 'ting', -4)
sfx(ws(15) + 0.05, 'boing', -10)
sfx(BEND, 'creak', -6)
sfx(CRACK0, 'back_crack', -1)
sfx(CRACK0 + 0.3, 'oof', -4)
sfx(C1 - 0.35, 'rewind', -3)
IMPACTS.append(CRACK0)


# ===================================================================================== PROBLEM 1: getting up
P1_START = C1
P2_START = ws(51) - 0.12
POOF1 = P1_START + 0.3
WAKE1 = ws(36) - 0.1
CRACK1 = ws(40) - 0.03
T0 = ws(45) - 0.05
UP_OK = ws(49) - 0.05
TD = (UP_OK - T0) / 3
TRIES = [T0 + k * TD for k in range(3)]
STAND = ws(50) - 0.05
OOFS = [t0 + TD * 0.6 for t0 in TRIES] + [STAND + 0.15]
BED_HIP = E2.BED_HIP


def getup_pose(t):
    style = BOY_PJ if t < POOF1 + 0.22 else OLD_PJ
    p = P(x=BED_HIP[0], y=BED_HIP[1], s=0.95, ground=None, ll1=90, ll2=92, lr1=86, lr2=90, expr='strain', **style)
    rise = 0.0
    if CRACK1 - 0.4 <= t < TRIES[0]:
        rise = 0.35 * seg(t, CRACK1 - 0.4, CRACK1, io) * (1 - seg(t, CRACK1 + 0.5, CRACK1 + 0.8, qin))
    for k, t0 in enumerate(TRIES):
        if t0 <= t < t0 + TD:
            v = (t - t0) / TD
            rise = (0.45 + 0.1 * k) * math.sin(math.pi * v)
    if t >= UP_OK:
        rise = seg(t, UP_OK, UP_OK + 0.3, back)
    p.update(torso=lerp(-90, 0, rise), al1=lerp(82, -30, rise), al2=lerp(86, -10, rise),
             ar1=lerp(98, 30, rise), ar2=lerp(94, 10, rise),
             expr='pain' if (CRACK1 <= t < CRACK1 + 0.8) else ('strain' if rise > 0.05 else 'deadpan'),
             eye_pop=0.5 * seg(t, CRACK1, CRACK1 + 0.1) * (t < CRACK1 + 0.8))
    if t < WAKE1:
        p.update(expr='sleep', eye_pop=0)
    elif t < CRACK1 - 0.4:
        p.update(expr='shock', look=(0.5, -0.7), eye_pop=0.5 * seg(t, WAKE1, WAKE1 + 0.12))
    return p, rise


@shot(P1_START, P2_START)
def s_getup(c, t):
    cam = Cam([(P1_START, dict(zoom=1.75, cx=380, cy=1230)), (UP_OK, dict(zoom=1.7, cx=400, cy=1220)),
               (STAND, dict(zoom=1.45, cx=560, cy=1240), 'io'), (P2_START, dict(zoom=1.45, cx=560, cy=1240))],
              [(CRACK1, 12, 0.35)] + [(t0 + 0.3, 6, 0.2) for t0 in TRIES])
    cam.apply(c, t)
    bedroom(c, t, mirror=True)
    if t < STAND:
        p, rise = getup_pose(t)
        j = J(p)
        figure(c, p, t, j)
        K.blanket_body(c, BED_HIP[0] - 12, 586, 1330, '#7fa8ff', chest=lerp(56, 40, rise), legs=50)
        if t >= POOF1 + 0.22:
            OK.old_face(c, p, j, None)
        hx, hy = j['head']
        if t < WAKE1:
            E1.zzz(c, hx + 40, hy - 70, t, 1.0)
        elif t < CRACK1 - 0.4:
            S.icon(c, '!', hx + 20, hy - 110, 0.9, t)
        if t < POOF1 + 0.2:
            for k in range(6):
                a = t * 9 + k * 1.05
                S.sparkle(c, hx + 120 + math.cos(a) * 190, hy + 10 + math.sin(a) * 80, 16, '#ffe36b')
        E1.poof(c, hx + 150, hy + 10, 230, seg(t, POOF1, POOF1 + 0.55), '#e8e2f2', 3)
        back_pt = (j['hip'][0] - 20, j['hip'][1] - 60)
    else:
        u = seg(t, STAND, STAND + 0.4, io)
        p = P(x=lerp(BED_HIP[0] + 60, 660, u), y=0, s=0.95, ground=G2, facing=-0.3, torso=-10 * u,
              expr='pain' if t < STAND + 0.6 else 'deadpan', **OLD_PJ)
        jp = J(p)
        p.update(hr=(jp['hip'][0] + 26, jp['hip'][1] - 50), hr_w=1)
        shadow(c, p['x'], G2, 120)
        j = old(c, p, t, None)
        back_pt = (j['hip'][0] + 30, j['hip'][1] - 80)
    if t >= CRACK1:
        OK.popcorn(c, back_pt[0], back_pt[1], 90, seg(t, CRACK1, CRACK1 + 0.6))
        pop_text(c, 'CRACK!', back_pt[0] + 150, back_pt[1] - 120, 64, seg(t, CRACK1, CRACK1 + 0.1)
                 * (1 - seg(t, CRACK1 + 0.9, CRACK1 + 1.1)))
    for k, t0 in enumerate(OOFS):
        if t0 <= t < t0 + 0.8:
            pop_text(c, 'OOF', back_pt[0] - 140 + k * 70, back_pt[1] - 220 - k * 30, 54,
                     seg(t, t0, t0 + 0.1) * (1 - seg(t, t0 + 0.6, t0 + 0.8)), '#ffffff', -6 + k * 5)
    if t >= OOFS[-1]:
        label(c, 'OOF x4', 560, 1480, 54, '#ffffff', '#ff2d55', -3, seg(t, OOFS[-1], OOFS[-1] + 0.2, back))


sfx(P1_START + 0.03, 'sparkle', -8)
sfx(POOF1, 'poof', -4)
sfx(WAKE1, 'gasp_ding', -6)
sfx(CRACK1, 'back_crack', 0)
sfx(CRACK1 + 0.1, 'popcorn', -4)
for _t in TRIES:
    sfx(_t + 0.15, 'creak', -8)
for _t in OOFS:
    sfx(_t, 'oof', -4)
IMPACTS.append(CRACK1)


# ===================================================================================== PROBLEM 2: the glasses
SEARCH0 = ws(59) - 0.12
FOUND0 = ws(68) - 0.12
P3_START = ws(76) - 0.12          # lunch: problem five now
NOCAP0 = ws(94) - 0.12            # young people: problem three now
GX = 520


@shot(P2_START, SEARCH0)
def s_read(c, t):
    cam = Cam([(P2_START, dict(zoom=1.45, cx=540, cy=1200)), (ws(55), dict(zoom=1.6, cx=560, cy=1150), 'io'),
               (SEARCH0, dict(zoom=1.65, cx=570, cy=1140))])
    cam.apply(c, t)
    E2.living_set(c, plant=True)
    far = seg(t, ws(57), ws(57) + 0.5, io)
    p = P(x=GX, y=0, s=1.0, ground=G2, facing=0.3, expr='focus', look=(0.6, -0.1), **OLD)
    jp = J(p)
    paper = (lerp(GX + 210, GX + 330, far), lerp(jp['head'][1] + 70, jp['head'][1] + 40, far))
    p.update(hr=(paper[0] - 20, paper[1] + 70), hl=(paper[0] - 100, paper[1] + 80), hr_w=1, hl_w=1,
             head=-6 * far, look=(0.8, 0.2))
    shadow(c, GX, G2, 120)
    j = old(c, p, t, 'head')
    OK.newspaper(c, paper[0] - 50, paper[1] + 10, 0.9, 6, 1.0)
    S.hands_on_top(c, p, j, 'lr')
    if t >= ws(57):
        S.text(c, '???', j['head'][0], j['head'][1] - 120, 50, '#ffd23f', outline=8)


sfx(P2_START + 0.1, 'paper', -8)
sfx(ws(57), 'paper', -10)


def search_pose(t):
    k = t - SEARCH0
    span = FOUND0 - SEARCH0
    u = k / span
    x = 520 + 260 * math.sin(u * math.pi * 1.5)
    p = P(x=x, y=0, s=1.0, ground=G2, facing=math.cos(u * math.pi * 1.5), expr='worried', walk=k * 1.8,
          walk_amp=0.7, look=(math.cos(u * 9) * 0.8, 0.3), **OLD)
    return p, x


@shot(SEARCH0, FOUND0)
def s_search(c, t):
    cam = Cam([(SEARCH0, dict(zoom=1.32, cx=560, cy=1220)), (FOUND0, dict(zoom=1.3, cx=560, cy=1220))])
    cam.apply(c, t)
    E2.living_set(c, plant=True)
    hh = 9 + int(seg(t, ws(65), we(67) + 0.3) * 60) // 60
    mm = (seg(t, ws(65), we(67) + 0.3) * 60) % 60
    BK.wall_clock(c, 790, 945, 54, 9 if mm < 59.9 else 10, mm)
    lift = seg(t, ws(61), ws(61) + 0.3, io) * (1 - seg(t, ws(63), ws(63) + 0.3, io))
    K.couch(c, 300, E1.FLOOR_Y + 20, 0.9)
    if lift > 0:
        OK.cushion(c, 300, 1430 - 120 * lift, 0.9, 20 * lift)
    p, x = search_pose(t)
    shadow(c, x, G2, 120)
    j = old(c, p, t, 'head')
    if (t * 2) % 1.0 < 0.5:
        S.icon(c, '?', j['head'][0] - 80, j['head'][1] - 60, 0.7, t)
    if t >= we(67) - 0.1:
        label(c, '1 HOUR LATER...', 540, 1500, 56, '#ffffff', '#141418', -3, seg(t, we(67) - 0.1, we(67) + 0.1, back))


sfx(SEARCH0 + 0.1, 'steps', -10)
sfx(ws(61), 'rummage', -6)
sfx(ws(65), 'clock_spin', -6)


@shot(FOUND0, NOCAP0)
def s_found(c, t):
    cam = Cam([(FOUND0, dict(zoom=1.4, cx=600, cy=1220)), (ws(71), dict(zoom=1.45, cx=580, cy=1210)),
               (ws(72), dict(zoom=2.0, cx=520, cy=1080), 'eout'), (NOCAP0, dict(zoom=2.0, cx=520, cy=1090))],
              [(ws(72), 8, 0.25)])
    cam.apply(c, t)
    E2.living_set(c, plant=True)
    mx = lerp(1250, 820, seg(t, FOUND0, FOUND0 + 0.6, eout))
    pm = P(x=mx, y=0, s=1.0, ground=G2, facing=-1, expr='deadpan', **MOM)
    jm = J(pm)
    point = seg(t, ws(69), ws(69) + 0.25, io)
    pm.update(hr=(lerp(mx - 40, mx - 170, point), lerp(jm['sh'][1] + 120, jm['head'][1] - 40, point)), hr_w=1,
              expr='smug' if t > ws(73) else 'deadpan')
    shadow(c, mx, G2, 120)
    figure(c, pm, t)
    p = P(x=GX, y=0, s=1.0, ground=G2, facing=0.4, expr='confused', look=(0.8, 0), **OLD)
    jp = J(p)
    hx, hy = jp['head']
    R = 58
    on_eyes = t >= ws(72) + 0.25
    if ws(70) <= t < ws(72) + 0.25:
        u = seg(t, ws(70), ws(70) + 0.25, io)
        p.update(hr=(hx + R * 0.4, hy - R * 1.05), hr_w=u, look=(0, -0.9), expr='shock')
    elif on_eyes:
        fp = seg(t, ws(73), ws(73) + 0.2, io)
        p.update(hl=(hx - 10, hy - R * 0.2), hl_w=fp, expr='deadpan', look=(0, 0), facing=0)
    shadow(c, GX, G2, 120)
    j = figure(c, p, t)
    OK.old_face(c, p, j, 'eyes' if on_eyes else 'head')
    if ws(72) <= t < ws(72) + 0.4:
        S.burst(c, j['head'][0], j['head'][1] - 70, 90 * (1 - seg(t, ws(72), ws(72) + 0.4)), '#fff3a0', 10, 5)


sfx(FOUND0 + 0.1, 'steps', -10)
sfx(ws(69), 'ding', -6)
sfx(ws(72), 'ting', -4)
sfx(ws(73) + 0.05, 'facepalm', -4)


# ===================================================================================== PROBLEM 3: lunch
BITE = ws(86) - 0.05
PULL = ws(89) - 0.05
TX = 600


@shot(P3_START, FREEZE1)
def s_lunch(c, t):
    cam = Cam([(P3_START, dict(zoom=1.35, cx=560, cy=1240)), (ws(85), dict(zoom=1.55, cx=480, cy=1180), 'io'),
               (PULL, dict(zoom=1.62, cx=470, cy=1170)), (PULL + 0.08, dict(zoom=2.05, cx=470, cy=1120), 'eout'),
               (FREEZE1, dict(zoom=2.05, cx=470, cy=1120))], [(BITE, 6, 0.2), (PULL, 16, 0.4)])
    cam.apply(c, t)
    E2.living_set(c, plant=True)
    pm = P(x=820, y=0, s=1.0, ground=G2, facing=-0.7, expr='smile', **MOM)
    if t >= PULL:
        pm.update(expr='shock', eye_pop=0.6 * seg(t, PULL + 0.1, PULL + 0.2))
    figure(c, pm, t)
    top = BK.table(c, TX, E1.FLOOR_Y + 30, 520, 270)
    OK.plate(c, TX + 80, top - 8, 0.9)
    p = P(x=440, y=0, s=1.0, ground=G2, facing=0.2, expr='excited', **OLD)
    jp = J(p)
    hx, hy = jp['head']
    R = 58
    lift = seg(t, ws(80), ws(80) + 0.4, io)
    if t < BITE:
        cob = (lerp(TX + 80, hx + 40, lift), lerp(top - 30, hy + R * 1.2, lift))
        gum = 0.0
    elif t < PULL:
        cob = (hx + 10, hy + R * 0.55)
        gum = 0.0
        p['jaw'] = 8
    else:
        u = seg(t, PULL, PULL + 0.3, back)
        cob = (hx + 20 + 150 * u, hy + R * 0.55 + 30 * u)
        gum = 1.0
        p.update(expr='shock', eye_pop=0.8 * seg(t, PULL + 0.15, PULL + 0.3), look=(0.9, 0.3))
    p.update(hl=(cob[0] - 90, cob[1] + 6), hr=(cob[0] + 90, cob[1] + 6), hl_w=lift, hr_w=lift)
    if lift <= 0:
        p.update(expr='happy')
    shadow(c, 440, G2, 120)
    j = figure(c, p, t)
    OK.old_face(c, p, j, 'eyes', gum)
    if lift > 0:
        OK.corn(c, cob[0], cob[1], 0.8, 0, bitten=1.0 if t >= BITE else 0.0, teeth=t >= PULL)
        S.hands_on_top(c, p, j, 'lr')
    else:
        OK.corn(c, TX + 80, top - 30, 0.8, 0)
    if t >= PULL + 0.3:
        S.text(c, '?!', j['head'][0] - 10, j['head'][1] - 120, 64, '#ffd23f', outline=10)


sfx(ws(80), 'swish', -8)
sfx(BITE, 'chomp', -2)
sfx(PULL, 'pop', -2)
sfx(PULL + 0.05, 'squeak', -6)
IMPACTS.append(PULL)


# ===================================================================================== PROBLEM 4: young people
LAUGH0 = ws(109) - 0.12
NOCAP = ws(101) - 0.05
GIVE0, GIVE1 = ws(105) - 0.1, we(108)
JX, FX = 700, 860


@shot(NOCAP0, LAUGH0)
def s_nocap(c, t):
    cam = Cam([(NOCAP0, dict(zoom=1.25, cx=600, cy=1300)), (NOCAP, dict(zoom=1.35, cx=620, cy=1280), 'io'),
               (GIVE0, dict(zoom=1.45, cx=560, cy=1260), 'io'), (LAUGH0, dict(zoom=1.45, cx=560, cy=1260))])
    cam.apply(c, t)
    E2.street_bg(c, t)
    give = seg(t, GIVE0, GIVE1, io)
    pj = P(x=JX, y=0, s=0.98, ground=SG, facing=-1, expr='grin', **JESS)
    pf = P(x=FX, y=0, s=0.95, ground=SG, facing=-1, expr='smile', **F2)
    jj = J(pj)
    if t >= GIVE1 - 0.25:
        pj.update(hr=(JX - 110, jj['sh'][1] + 80), hr_w=1, expr='confused', look=(-0.6, 0.6))
    shadow(c, JX, SG, 120)
    jj = figure(c, pj, t)
    shadow(c, FX, SG, 120)
    figure(c, pf, t)
    walk_u = seg(t, NOCAP0, ws(99), lin)
    x = lerp(-120, 450, walk_u)
    p = P(x=x, y=0, s=1.0, ground=SG, facing=0.7, torso=6, expr='smile', **OLD)
    if t < ws(99):
        p.update(walk=(t - NOCAP0) * 1.2, walk_amp=0.55)
    jp = J(p)
    p.update(hl=(x - 60, jp['hip'][1] + 30), hl_w=1)
    hx, hy = jp['head']
    R = 58
    cap_in_hand = t >= GIVE0 + 0.25
    if GIVE0 <= t < GIVE0 + 0.25:
        u = seg(t, GIVE0, GIVE0 + 0.25, io)
        p.update(hr=(hx + R * 0.3, hy - R * 0.9), hr_w=u)
    elif cap_in_hand:
        reach = (lerp(hx + R * 0.3, JX - 110, seg(t, GIVE0 + 0.25, GIVE1 - 0.2, io)),
                 lerp(hy - R * 0.9, jj['sh'][1] + 80, seg(t, GIVE0 + 0.25, GIVE1 - 0.2, io)))
        p.update(hr=reach, hr_w=1, expr='proud')
    shadow(c, x, SG, 120)
    j = figure(c, p, t)
    OK.old_face(c, p, j, 'eyes')
    hx2, hy2 = j['handl']
    OK.cane(c, (hx2, hy2), SG, 1.0)
    if not cap_in_hand:
        OK.flat_cap(c, p, j)
    elif t < GIVE1 - 0.25:
        OK.flat_cap(c, p, j, off=(j['handr'][0], j['handr'][1] - 20))
        S.hands_on_top(c, p, j, 'r')
    else:
        OK.flat_cap(c, pj, jj, off=(jj['handr'][0], jj['handr'][1] - 20))
        S.hands_on_top(c, pj, jj, 'r')
    if NOCAP <= t < GIVE0 + 0.4:
        say(c, 'NO CAP!', jj['head'][0] - 40, jj['head'][1] - 150, 46, seg(t, NOCAP, NOCAP + 0.12), tail=-1)


sfx(NOCAP0 + 0.1, 'steps', -12)
sfx(NOCAP, 'pop', -8)
sfx(GIVE0 + 0.2, 'swish', -8)
sfx(GIVE1 - 0.2, 'pat', -8)


@shot(LAUGH0, ws(112) - 0.12)
def s_laugh(c, t):
    cam = Cam([(LAUGH0, dict(zoom=1.3, cx=600, cy=1300)), (ws(112) - 0.12, dict(zoom=1.32, cx=600, cy=1300))])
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
    shadow(c, JX, SG, 120)
    jj = figure(c, pj, t)
    OK.flat_cap(c, pj, jj)
    shadow(c, FX, SG, 140)
    figure(c, pf, t)
    p = P(x=420, y=0, s=1.0, ground=SG, facing=0.3, expr='proud', **OLD)
    jp = J(p)
    p.update(hr=(jp['sh'][0] + 60, jp['sh'][1] - 20), hr_w=1, hl=(360, jp['hip'][1] + 30), hl_w=1)
    shadow(c, 420, SG, 120)
    j = figure(c, p, t)
    OK.old_face(c, p, j, 'eyes')
    OK.cane(c, j['handl'], SG, 1.0)
    hx, hy = j['handr']
    S.oval(c, hx, hy - 6, 14, 18, '#ffffff', 4)
    c.drawLine(hx, hy - 16, hx, hy - 40, stroke(INK, 8))
    for i in range(4):
        u = ((k * 0.9 + i / 4) % 1.0)
        S.text(c, 'HA', 640 + i * 90 + 20 * math.sin(i + k), 1120 - u * 160, 46, '#ffffff', outline=8, alpha=1 - u)


sfx(LAUGH0, 'laugh_girls', -4)
STICKERS.append((LAUGH0 + 0.3, ws(112) - 0.12, 'laugh', 900, 700, 90, 10))


# ===================================================================================== PROBLEM 5: naps
THINK0 = FREEZE1                  # after the lunch freeze
CH_X = 360
LATER = ws(125) - 0.05


@shot(ws(112) - 0.12, P3_START)
def s_nap(c, t):
    cam = Cam([(ws(112) - 0.12, dict(zoom=1.32, cx=600, cy=1250)), (ws(122), dict(zoom=1.5, cx=480, cy=1220), 'io'),
               (LATER, dict(zoom=1.3, cx=600, cy=1230), 'io'), (P3_START, dict(zoom=1.28, cx=610, cy=1230))],
              [(ws(132) - 0.05, 10, 0.3)])
    cam.apply(c, t)
    BK.living(c, t, tv_on=True)
    seat = OK.armchair(c, CH_X, E1.FLOOR_Y + 30)
    nod = 0.0
    if t < ws(120):
        e = 'deadpan' if (t * 0.9) % 1.0 > 0.15 else 'sleep'
    else:
        e = 'sleep'
        nod = 14 * seg(t, ws(120), ws(123), io)
    p = E2.sit_pose(expr=e, **OLD)
    p.update(x=CH_X, y=seat - 6, head=nod + 3 * math.sin(t * 2), al1=-40, al2=-20, ar1=40, ar2=20)
    j = figure(c, p, t)
    OK.armchair_front(c, CH_X, E1.FLOOR_Y + 30)
    OK.old_face(c, p, j, 'eyes')
    if t >= ws(121):
        E1.zzz(c, j['head'][0] + 50, j['head'][1] - 60, t)
    if t >= ws(117) and t < ws(121):
        say(c, "NOT SLEEPING...", j['head'][0] + 160, j['head'][1] - 150, 40, seg(t, ws(117), ws(117) + 0.12))
    if t >= LATER:
        label(c, '3 HOURS LATER...', 560, 1520, 56, '#ffffff', '#141418', -3, seg(t, LATER, LATER + 0.2, back))
    if t >= ws(129) - 0.1:
        OK.tv_eyes(c, 910, E1.FLOOR_Y - 360, (-0.7, 0.3), seg(t, ws(129) - 0.1, ws(129) + 0.15, back))


sfx(ws(112), 'tv_hum', -14)
sfx(ws(121), 'snore', -6)
sfx(ws(123), 'snore', -6)
sfx(LATER, 'clock_spin', -6)
sfx(ws(129), 'blink', -4)
sfx(ws(131), 'snore', -8)


# ===================================================================================== payoff
SHOP0 = ws(141) - 0.12


@shot(THINK0, SHOP0)
def s_think(c, t):
    cam = Cam([(THINK0, dict(zoom=1.55, cx=520, cy=1180)), (SHOP0, dict(zoom=1.62, cx=520, cy=1170))])
    cam.apply(c, t)
    E2.living_set(c, plant=True)
    p = P(x=520, y=0, s=1.0, ground=G2, facing=0, expr='focus', look=(0.4, -0.6), **OLD)
    jp = J(p)
    hx, hy = jp['head']
    R = 58
    if t < ws(139):
        p.update(hr=(hx + R * 0.35, hy + R * 1.05), hr_w=1, arms_front=True, head=-5)
    else:
        sh = math.sin((t - ws(139)) * 16) * (t < ws(140) + 0.3)
        p.update(expr='smile' if t >= ws(140) else 'deadpan', head=12 * sh, look=(0, 0))
    shadow(c, 520, G2, 120)
    j = old(c, p, t, 'eyes')
    OK.cane(c, j['handl'], G2, 1.0)
    if t < ws(139):
        S.icon(c, '?', hx + 90, hy - 100, 0.8, t)


sfx(ws(140), 'boing', -10)


NEXT0 = ws(152) - 0.12
DISC = ws(150) - 0.05


@shot(SHOP0, NEXT0)
def s_shop(c, t):
    cam = Cam([(SHOP0, dict(zoom=1.32, cx=600, cy=1160)), (DISC, dict(zoom=1.38, cx=600, cy=1150))],
              [(DISC, 8, 0.25)])
    cam.apply(c, t)
    OK.shop(c, t)
    pc = P(x=760, y=0, s=0.98, ground=1500, facing=-0.6, expr='happy', **CASHIER)
    jc = J(pc)
    give = seg(t, DISC + 0.2, DISC + 0.5, io)
    pc.update(hr=(lerp(700, 560, give), lerp(jc['sh'][1] + 120, 1230, give)), hr_w=give)
    c.save()
    c.clipRect(skia.Rect.MakeLTRB(-900, -900, 2200, 1262))
    figure(c, pc, t)
    c.restore()
    S.rrect(c, 420, 1260, 760, 320, 16, '#8fb6d9', 7)
    S.rrect(c, 400, 1240, 800, 40, 12, '#6f97bd', 6)
    S.rrect(c, 820, 1120, 170, 120, 14, '#55535e', 6)
    S.rrect(c, 840, 1140, 130, 50, 8, '#a8f0b0', 4)
    p = P(x=330, y=0, s=1.0, ground=G2, facing=0.6, expr='happy' if t < DISC else 'wink', **OLD)
    jp = J(p)
    p.update(hr=(lerp(jp['sh'][0] + 60, 545, give), lerp(jp['sh'][1] + 100, 1236, give)), hr_w=max(0.3, give))
    shadow(c, 330, G2, 120)
    j = figure(c, p, t)
    OK.old_face(c, p, j, 'eyes')
    OK.cane(c, j['handl'], G2, 1.0)
    if give > 0.6:
        OK.coins(c, 548, 1228, 3)
    for k in range(3):
        if t >= SHOP0 + 0.3 + k * 0.4 and t < DISC:
            u = ((t - SHOP0 - k * 0.4) * 0.8) % 1.0
            S.heart(c, 560 + k * 80, 1000 - u * 160, 22, '#ff3d6e', 4)
    OK.sign(c, 560, 990, 'SENIOR DISCOUNT', '10% OFF', seg(t, DISC, DISC + 0.2, back))


sfx(SHOP0 + 0.05, 'whip', -6)
sfx(SHOP0 + 0.3, 'shop_bell', -6)
sfx(DISC, 'ding', -2)
sfx(DISC + 0.45, 'coins', -4)


# ===================================================================================== the next morning
CALL0 = ws(161) - 0.12
POOF_M = ws(156) - 0.1
JUMP_M = (ws(159) - 0.05, we(160) + 0.2)


def boy_jump(t):
    t0, t1 = JUMP_M
    u = seg(t, t0, t1, lin)
    p = P(x=lerp(BED_HIP[0], 610, u), y=0, s=0.95, ground=None, expr='happy', **BOY_PJ)
    h = 4 * u * (1 - u) * 200
    y0 = BED_HIP[1]
    y1 = J(dict(p, ground=1600))['hip'][1]
    p.update(y=lerp(y0, y1, u) - h, al1=-160, al2=-175, ar1=160, ar2=175, ll1=-30, ll2=10, lr1=30, lr2=-10)
    if u >= 1:
        k = t - t1
        p.update(ground=1600, y=0, al1=-150, al2=-170, ar1=150 + 10 * math.sin(k * 20), ar2=175, ll1=-8, ll2=-8,
                 lr1=8, lr2=8)
    return p


@shot(NEXT0, CALL0)
def s_morning(c, t):
    cam = Cam([(NEXT0, dict(zoom=1.9, cx=340, cy=1230)), (JUMP_M[0], dict(zoom=1.95, cx=350, cy=1220)),
               (JUMP_M[0] + 0.15, dict(zoom=1.25, cx=560, cy=1120), 'eout'), (CALL0, dict(zoom=1.24, cx=570, cy=1120))],
              [(POOF_M + 0.2, 8, 0.3)])
    cam.apply(c, t)
    g = bedroom(c, t)
    if t < JUMP_M[0]:
        is_old = t < POOF_M + 0.22
        p, j = E1.lying(c, t, OLD_PJ if is_old else BOY_PJ, expr='sleep' if t < ws(158) else 'gasp')
        if is_old:
            OK.old_face(c, p, j, None)
            E1.zzz(c, E1.LIE_HEAD[0] + 40, E1.LIE_HEAD[1] - 70, t, 1.0)
    else:
        flat = seg(t, JUMP_M[0], JUMP_M[0] + 0.25, eout)
        K.blanket_body(c, BED_HIP[0] - 12, 586, 1330, '#7fa8ff', chest=lerp(56, 22, flat), legs=lerp(50, 16, flat),
                       feet=flat < 0.5)
        p = boy_jump(t)
        gg = (MIRROR[0] + 22, MIRROR[1] + 22, MIRROR[2] - 44, MIRROR[3] - 44)
        E1.reflect(c, gg, AXIS, lambda cc: figure(cc, p, t))
        K.mirror_shine(c, gg)
        if t > JUMP_M[1]:
            shadow(c, 610, 1600, 120)
        figure(c, p, t)
        for k in range(5):
            a = k * 1.25 + t * 2
            S.sparkle(c, p['x'] + math.cos(a) * 200, 1050 + math.sin(a) * 160, 20, '#ffd23f')
    if ws(154) <= t < POOF_M + 0.2:
        for k in range(6):
            a = t * 9 + k * 1.05
            S.sparkle(c, E1.LIE_HEAD[0] + 120 + math.cos(a) * 190, E1.LIE_HEAD[1] + 10 + math.sin(a) * 80, 16,
                      '#ffe36b')
    E1.poof(c, E1.LIE_HEAD[0] + 150, E1.LIE_HEAD[1] + 10, 230, seg(t, POOF_M, POOF_M + 0.55))


sfx(NEXT0, 'whoosh', -8)
sfx(NEXT0 + 0.1, 'rooster', -8)
sfx(ws(154), 'sparkle', -8)
sfx(POOF_M, 'poof', -4)
sfx(JUMP_M[0], 'jump', -6)
sfx(JUMP_M[1], 'cheer_pop', -4)


# ===================================================================================== calling grandpa
SEARCHP0 = ws(175) - 0.12
COUCH_X = 520
COUCH_G = E1.FLOOR_Y + 30


def couch_sit(t, **kw):
    p = E2.sit_pose(**dict(BOY_PJ, **kw))
    p.update(x=COUCH_X, y=COUCH_G - 160 - 6)
    return p


@shot(CALL0, SEARCHP0)
def s_call(c, t):
    cam = Cam([(CALL0, dict(zoom=1.5, cx=560, cy=1220)), (SEARCHP0, dict(zoom=1.55, cx=560, cy=1210))])
    cam.apply(c, t)
    E2.living_set(c, plant=True)
    run = seg(t, ws(172), we(174) + 0.2)
    BK.wall_clock(c, 820, 1200, 62, 10, 40 * run)
    K.couch(c, COUCH_X, COUCH_G, 1.0)
    nod = 6 * math.sin(t * 5) if t >= ws(166) else 0
    p = couch_sit(t, expr='smile' if t < ws(172) else 'happy', head=nod)
    jp = J(p)
    hx, hy = jp['head']
    R = 58 * p['s']
    p.update(hr=(hx + R * 1.05, hy + R * 0.2), hr_w=1)
    j = figure(c, p, t)
    K.phone(c, j['handr'][0] - 6, j['handr'][1] - 34, 12, 0.85)
    S.hands_on_top(c, p, j, 'r')
    lines = ['...back in 1962...', '...and THEN...', '...so anyway...']
    if t >= ws(163):
        k = min(2, int((t - ws(163)) / 1.6))
        OK.phone_bubble(c, 610, 1030, lines[k], seg(t, ws(163), ws(163) + 0.15), 480)
    if t >= ws(172):
        label(c, '40 MINUTES LATER', 560, 1500, 54, '#ffffff', '#141418', -3, seg(t, ws(172), ws(172) + 0.2, back))
        S.heart(c, hx - 110, hy - 80 - 30 * ((t * 0.8) % 1.0), 24, '#ff3d6e', 4)


sfx(CALL0 + 0.05, 'whip', -6)
sfx(ws(163), 'phone_blip', -6)
sfx(ws(172), 'clock_spin', -6)


@shot(SEARCHP0, END0 + 0.01)
def s_phone(c, t):
    REAL = ws(184) - 0.05
    cam = Cam([(SEARCHP0, dict(zoom=1.32, cx=560, cy=1230)), (REAL, dict(zoom=1.35, cx=560, cy=1220)),
               (REAL + 0.1, dict(zoom=2.0, cx=520, cy=1080), 'eout'), (END0, dict(zoom=2.0, cx=520, cy=1090))],
              [(ws(186), 10, 0.3)])
    cam.apply(c, t)
    E2.living_set(c, plant=True)
    K.couch(c, COUCH_X + 120, COUCH_G, 1.0)
    k = t - SEARCHP0
    lift = seg(t, ws(178), ws(178) + 0.25, io) * (1 - seg(t, ws(182), ws(182) + 0.3, io))
    if lift > 0:
        OK.cushion(c, COUCH_X + 120, 1440 - 160 * lift, 1.0, 30 * lift)
    x = 380 + 60 * math.sin(k * 2.2) if t < REAL else 400
    p = P(x=x, y=0, s=0.95, ground=G2, facing=math.cos(k * 3) if t < REAL else 0, expr='worried',
          look=(math.cos(k * 4) * 0.8, 0.5), head=16, **BOY_PJ)
    jp = J(p)
    hx, hy = jp['head']
    R = 58 * 0.95
    p.update(hl=(hx - R * 1.0, hy + R * 0.35), hl_w=1)
    if t < REAL:
        p.update(hr=(x + 90 + 30 * math.sin(k * 6), jp['hip'][1] + 20), hr_w=1)
    else:
        u = seg(t, REAL, REAL + 0.25, io)
        p.update(expr='shock', eye_pop=0.7 * seg(t, ws(186), ws(186) + 0.15), look=(-0.9, 0.1),
                 hr=(hx + R * 0.2, hy + R * 0.1), hr_w=seg(t, ws(187), ws(187) + 0.3, io))
    shadow(c, x, G2, 120)
    j = figure(c, p, t)
    K.phone(c, j['head'][0] - R * 1.05, j['head'][1] + R * 0.1, -20, 0.85)
    S.hands_on_top(c, p, j, 'l')
    if t < REAL and (t * 2) % 1.0 < 0.5:
        S.icon(c, '?', hx + 80, hy - 110, 0.7, t)
    if t >= ws(186):
        S.icon(c, '!', hx + 90, hy - 110, 0.9, t)


sfx(SEARCHP0 + 0.1, 'rummage', -6)
sfx(ws(178), 'swish', -8)
sfx(ws(186), 'gasp_ding', -4)
sfx(ws(187) + 0.2, 'facepalm', -4)


def end_card(c, t):
    u = seg(t, END0, END0 + 0.3, back)
    c.drawRect(skia.Rect.MakeXYWH(0, 0, S.W, S.H), fill('#000000', 0.35 * clamp((t - END0) / 0.3)))
    c.save()
    c.translate(S.W / 2, 860)
    c.scale(u, u)
    S.text(c, 'IF I WERE', 0, -60, 110, '#ffffff', outline=18)
    S.text(c, 'AN OLD MAN', 0, 90, 150, '#ffb347', outline=22)
    c.restore()
    v = seg(t, END0 + 0.45, END0 + 0.75, back)
    c.save()
    c.translate(S.W / 2, 1290)
    c.scale(v, v)
    S.rrect(c, -360, -70, 720, 130, 65, '#ff2d55', 10)
    S.text(c, 'COMMENT + FOLLOW', 0, 22, 62, '#ffffff', outline=0)
    c.restore()
