"""I WOKE UP AS MY MOM - one ordinary day told with time stamps (the week's trend). Every beat is a true Mom moment
(women 35-44 are our biggest audience). Bright suburban home, a new room every beat, the hero keeps his blue pyjama
colours inside Mom's body. Freeze on THE LOOK at Dad; slow-mo replay of the keys in her hand."""
import json
import math
import sys

sys.path.insert(0, '/home/claude/stick')
sys.path.insert(0, '/home/claude/stick/phone')
sys.path.insert(0, '/home/claude/stick/hero')
sys.path.insert(0, '/home/claude/stick/ghost')
sys.path.insert(0, '/home/claude/stick/mom')
import skia  # noqa: E402

import ep as E1  # noqa: E402
import hero_kit as H  # noqa: E402
import kit as K  # noqa: E402
import mom_kit as M  # noqa: E402
import phone_kit as PK  # noqa: E402
import stick as S  # noqa: E402
from stick import Cam, back, clamp, eout, fill, io, lerp, seg  # noqa: E402

VO = '/home/claude/stick/mom/vo/'
WD = json.load(open(VO + 'words_final.json'))
META = json.load(open(VO + 'meta.json'))
TOTAL = META['total']
FREEZE0, FREEZE1 = META['freeze0'], META['freeze1']
REPLAY0, REPLAY1 = META['replay0'], META['replay1']
END0 = META['end0']
W, Hh = S.W, S.H
G = M.G


def ws(i):
    return WD[i]['s']


def we(i):
    return WD[i]['e']


SHOTS, EVENTS, IMPACTS, STICKERS = [], [], [], []
IN_REPLAY = [False]


def shot(t0, t1):
    def deco(fn):
        SHOTS.append((t0, t1, fn))
        return fn
    return deco


def sfx(t, name, g=0.0):
    EVENTS.append((t, name, g))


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


def screen(c, k, fn):
    z = k['zoom']
    c.save()
    c.translate(k['cx'] - (W / 2) / z, k['cy'] - (Hh / 2) / z)
    c.scale(1 / z, 1 / z)
    fn(c)
    c.restore()


def tag(c, k, txt, t, t0, y=1520, col='#ffffff', bg='#141418', size=66, rot=-3.0):
    if t < t0 or IN_REPLAY[0]:
        return
    screen(c, k, lambda cc: label(cc, txt, W / 2, y, size, col, bg, rot, seg(t, t0, t0 + 0.16, back)))


def stamp(c, k, txt, t, t0, col='#ff2d55'):
    """The time stamp chip, top of the screen above the captions."""
    if IN_REPLAY[0]:
        return
    screen(c, k, lambda cc: M.time_stamp(cc, txt, W / 2, 232, seg(t, t0, t0 + 0.18, back), col))


def mom(c, t, x, s=1.0, ground=G, expr='normal', facing=0.0, bags=1.0, shadow=True, **kw):
    p, j = M.person(c, t, M.HM, x, s, ground, shadow, expr=expr, facing=facing, **kw)
    if bags:
        M.eyebags(c, j, s, bags, facing)
    return p, j


def walk(t, speed=1.6):
    return dict(walk_amp=1.0, **S.walk_angles(t * speed))


def bubble(c, x, y, txt, size, u, col='#ffffff', tc='#141418', tail=-1):
    if u <= 0:
        return
    c.save()
    c.translate(x, y)
    c.scale(u, u)
    w = S.text_w(txt, size) + size * 1.1
    h = size * 1.8
    S.rrect(c, -w / 2, -h / 2, w, h, h * 0.4, col, 8)
    S.shape(c, [(tail * 40 - 30, h / 2 - 6), (tail * 110, h / 2 + 70), (tail * 40 + 30, h / 2 - 6)], col, 8)
    c.drawRect(skia.Rect.MakeXYWH(tail * 40 - 26, h / 2 - 14, 52, 14), fill(col))
    S.text(c, txt, 0, size * 0.35, size, tc, outline=0)
    c.restore()


# ===================================================================== 1. HOOK: 5:00 AM, the boy is in Mom's body
T_HALL = ws(9) - 0.08
CHANGE = 0.55          # the poof: the hero's blue pyjamas, Mom's body, already sitting up at frame 0


@shot(0.0, T_HALL)
def s_hook(c, t):
    k = Cam([(0.0, dict(zoom=1.7, cx=440, cy=1110)), (0.5, dict(zoom=1.85, cx=420, cy=1090), 'eout'),
             (T_HALL, dict(zoom=2.0, cx=400, cy=1070), 'io')], [(0.02, 12, 0.35), (ws(5), 8, 0.3)]).apply(c, t)
    M.master_bedroom(c, t, dawn=1.0)
    look = seg(t, 0.9, 1.3)
    p = PK.seated(M.HM, 300, 1330, 1.0, expr='shock' if t < 1.4 else 'panic', facing=0.2,
                  hr=(300 + lerp(150, 60, look), lerp(1180, 1000, look)), hr_w=look,
                  hl=(300 + lerp(-150, -40, look), lerp(1180, 1010, look)), hl_w=look, arms_front=look > 0.5,
                  eye_pop=seg(t, 0.95, 1.1), wild=0.6)
    j = E1.joints_of(p)
    S.figure(c, p, t, j)
    M.eyebags(c, j, 1.0, 1.0, 0.2)
    K.blanket(c, -200, 520, 1330, 0.0, '#ff8fb8', 0.0)
    E1.poof(c, 300, 1120, 260, seg(t, 0.0, CHANGE), '#bfe6ff')
    # the alarm clock on the nightstand, ringing
    sh = math.sin(t * 60) * 6 if t < 2.0 else 0
    c.save()
    c.translate(700 + sh, G - 300)
    c.drawCircle(0, 0, 62, fill('#ff4d4d'))
    c.drawCircle(0, 0, 62, S.stroke(S.INK, 7))
    c.drawCircle(0, 0, 46, fill('#ffffff'))
    S.text(c, '5:00', 0, 14, 36, '#141418', outline=0)
    for d in (-1, 1):
        c.drawCircle(d * 44, -58, 22, fill('#ffd23f'))
        c.drawCircle(d * 44, -58, 22, S.stroke(S.INK, 6))
    c.restore()
    if t < 2.0:
        for i in range(3):
            a = -0.8 + i * 0.8
            S.line(c, 700 + math.cos(a - 1.57) * 100, G - 300 + math.sin(a - 1.57) * 100,
                   700 + math.cos(a - 1.57) * 140, G - 300 + math.sin(a - 1.57) * 140, 7, '#ff2d55')
    tag(c, k, 'MOM FOR 24 HOURS', t, -0.2, 470, '#ffd23f', '#141418', 92, -4)
    stamp(c, k, '5:00 AM', t, ws(9) - 0.25)


sfx(0.0, 'alarm', -8)
sfx(0.02, 'poof_big', -5)
sfx(ws(5), 'bass_hit', -9)
IMPACTS.append(ws(5) + 0.02)


# ===================================================================== 2. Five A.M. Everybody's sleeping. Except me.
T_LUNCH = ws(15) - 0.1
EXCEPT = ws(13)


@shot(T_HALL, T_LUNCH)
def s_hall(c, t):
    k = Cam([(T_HALL, dict(zoom=1.35, cx=300, cy=1120)), (EXCEPT, dict(zoom=1.5, cx=540, cy=1110), 'io'),
             (T_LUNCH, dict(zoom=1.85, cx=560, cy=1080), 'eout')], [(EXCEPT, 8, 0.25)]).apply(c, t)
    M.upstairs_hall(c, t)
    for x in (30, 570, 1110):
        E1.zzz(c, x, 820, t)
    x = lerp(-150, 560, seg(t, T_HALL, EXCEPT))
    moving = t < EXCEPT
    p, j = mom(c, t, x, 1.0, expr='blank' if moving else 'deadpan', facing=0.5 if moving else 0.0, bags=1.0,
               hr=(x + 70, 1180), hr_w=1.0, arms_front=True, **(walk(t) if moving else {}))
    M.mug(c, x + 78, 1175, 0.9, 1.0, t)
    if t >= EXCEPT:
        S.icon(c, 'zzz' if False else '!', x + 120, 880, seg(t, EXCEPT, EXCEPT + 0.2, back), t)
    stamp(c, k, '5:00 AM', t, T_HALL - 1)
    tag(c, k, 'EVERYONE: ASLEEP', t, ws(11), 1545, '#ffffff', '#3a4a9a', 60)


sfx(T_HALL, 'snore', -12)
sfx(EXCEPT, 'rimshot', -10)


# ===================================================================== 3. 6:15. Three lunches, three kids, three sandwiches
T_SHOE = ws(26) - 0.08
NOBODY = ws(21)


@shot(T_LUNCH, T_SHOE)
def s_lunch(c, t):
    k = Cam([(T_LUNCH, dict(zoom=1.22, cx=540, cy=1150)), (NOBODY, dict(zoom=1.28, cx=540, cy=1130), 'io'),
             (T_SHOE, dict(zoom=1.36, cx=550, cy=1110), 'io')], [(ws(17), 6, 0.2), (ws(19), 6, 0.2),
                                                                 (NOBODY, 10, 0.3)]).apply(c, t)
    M.kitchen(c, t)
    M.wall_clock(c, 330, 680, 70, 6, 15)
    fast = math.sin(t * 22)
    p, j = mom(c, t, 820, 1.0, expr='focus' if t < NOBODY else 'strain', facing=-0.6, sweat=seg(t, NOBODY, NOBODY + 0.3),
               hr=(720 + 50 * fast, 1260), hr_w=1.0, hl=(660 - 40 * fast, 1270), hl_w=1.0, arms_front=True)
    M.counter(c, 40, 1080, 1330)
    for i, (col, kind, note) in enumerate((('#ff4d4d', 0, 'NO CRUST'), ('#5ad1ff', 1, 'ONLY PB'),
                                           ('#ffd23f', 2, 'NO JAM!'))):
        x = 220 + i * 280
        on = ws(17) + i * 0.25
        M.lunchbox(c, x, 1330, col, 1.0, lid=seg(t, on, on + 0.2))
        if t >= on:
            M.sandwich(c, x, 1240 - 30 * math.sin(math.pi * seg(t, on, on + 0.3)), 0.8, 0, kind)
        if t >= NOBODY + i * 0.22:
            bubble(c, x, 1010, note, 40, seg(t, NOBODY + i * 0.22, NOBODY + i * 0.22 + 0.15, back), '#ffffff',
                   '#ff2d55', 0)
    stamp(c, k, '6:15 AM', t, T_LUNCH + 0.05)


sfx(ws(17), 'pop', -9)
sfx(ws(17) + 0.25, 'pop', -9)
sfx(ws(17) + 0.5, 'pop', -9)
for i in range(3):
    sfx(NOBODY + i * 0.22, 'boing', -10)
IMPACTS.append(NOBODY + 0.02)


# ===================================================================== 4. "Mom! Where's my shoe?" ... on his foot
T_FOOT = ws(30) - 0.08


@shot(T_SHOE, T_FOOT)
def s_shoe(c, t):
    k = Cam([(T_SHOE, dict(zoom=1.35, cx=400, cy=1060)), (T_FOOT, dict(zoom=1.55, cx=420, cy=1050), 'io')],
            [(ws(26), 12, 0.3)]).apply(c, t)
    M.living(c, t)
    hop = abs(math.sin(t * 9)) * 30
    p, j = M.person(c, t, M.SON, 400, 1.0, G, expr='shout', facing=0.3, y=-hop, ll1=-20, ll2=-70, lr1=4, lr2=4,
                    al1=-120, al2=-150, ar1=40, ar2=20)
    M.shoe(c, 400 + 20, G - hop + 2, 0.7)
    bubble(c, 560, 760, "WHERE'S MY SHOE?!", 54, seg(t, ws(27), ws(27) + 0.15, back), tail=-1)
    stamp(c, k, '7:02 AM', t, T_SHOE)


sfx(ws(26), 'slam', -8)


REPLAY_LBL = 'IN. HER. HAND.'
T_KEYS = ws(35) - 0.1


@shot(T_FOOT, T_KEYS)
def s_foot(c, t):
    k = Cam([(T_FOOT, dict(zoom=1.1, cx=520, cy=1150)), (ws(34), dict(zoom=2.3, cx=470, cy=1490), 'eout'),
             (T_KEYS, dict(zoom=2.4, cx=470, cy=1490))], [(ws(34), 14, 0.35)]).apply(c, t)
    M.living(c, t)
    mom(c, t, 820, 1.0, expr='deadpan', facing=-0.5, bags=1.0, hr=(700, 1300), hr_w=1.0, arms_front=True)
    M.person(c, t, M.SON, 420, 1.0, G, expr='confused', facing=0.3, ll1=-6, lr1=6)
    M.shoe(c, 400, G + 2, 0.7)
    if t >= ws(34) - 0.1:
        u = seg(t, ws(34) - 0.1, ws(34) + 0.15, back)
        c.drawCircle(410, 1520, 110 * u, S.stroke('#ff2d55', 12, 1.0))
        S.shape(c, [(560, 1360), (470, 1460), (500, 1400), (610, 1340)], '#ff2d55', 6)
    tag(c, k, 'ON. HIS. FOOT.', t, ws(34), 1545, '#ffffff', '#ff2d55', 72, -4)


sfx(ws(34), 'bass_hit', -6)
IMPACTS.append(ws(34) + 0.02)


# ===================================================================== 5. 7:30. Car keys? Gone. They were in my hand.
REVEAL = ws(42) - 0.05
LAND_T = REVEAL
REP_T0, REP_T1, REP_RATE = REVEAL - 0.45, REVEAL + 0.55, 0.85


@shot(T_KEYS, REPLAY0)
def s_keys(c, t):
    k = Cam([(T_KEYS, dict(zoom=1.2, cx=540, cy=1060)), (REVEAL, dict(zoom=1.3, cx=540, cy=1060), 'io'),
             (REVEAL + 0.25, dict(zoom=2.2, cx=660, cy=1080), 'eout'), (REPLAY0, dict(zoom=2.35, cx=660, cy=1070))],
            [(ws(39), 10, 0.3), (REVEAL + 0.25, 16, 0.4)]).apply(c, t)
    K.hallway(c, G)
    S.rrect(c, 900, 720, 330, G - 720, 10, '#c0504d', 8)
    c.drawCircle(940, 1180, 16, fill('#ffd23f'))
    for i, (yy, col) in enumerate(((800, '#ff8fb8'), (860, '#5ad1ff'))):
        S.rrect(c, -20 + i * 60, yy, 0, 0, 0, col, 0)
    searching = t < REVEAL
    spin = math.sin(t * 9)
    x = 540 + 80 * math.sin(t * 3.0) if searching else 560
    p, j = mom(c, t, x, 1.0, expr='panic' if searching else 'shock', facing=spin if searching else 0.4,
               sweat=1.0 if searching else 0.4, hr=(x + 120, lerp(1150, 1000, 0 if searching else 1)), hr_w=1.0,
               hl=(x - 130, 1000 + 60 * spin), hl_w=1.0 if searching else 0.0,
               eye_pop=seg(t, REVEAL, REVEAL + 0.1))
    hx, hy = (x + 120, 1150) if searching else (x + 120, 1000)
    K.keys(c, hx + 10, hy + 10, 30 + (8 * math.sin(t * 20) if searching else 0), 1.0)
    for i in range(4):
        if searching:
            a = t * 4 + i * 1.6
            S.icon(c, '?', x + math.cos(a) * 260, 780 + math.sin(a) * 60, 0.8, t)
    if not searching:
        S.sparkle(c, hx + 40, hy - 30, 40 * seg(t, REVEAL, REVEAL + 0.2, back), '#ffd23f')
        S.sparkle(c, hx - 20, hy + 40, 26 * seg(t, REVEAL + 0.05, REVEAL + 0.25, back), '#ffffff')
    stamp(c, k, '7:30 AM', t, T_KEYS + 0.05)
    tag(c, k, 'KIDS: IN THE CAR', t, ws(37), 1545, '#ffffff', '#ff8a3a', 58)
    if t >= ws(39) - 0.05 and searching:
        tag(c, k, 'GONE?!', t, ws(39) - 0.05, 700, '#ffffff', '#ff2d55', 84, 5)


sfx(T_KEYS + 0.1, 'car_horn', -10)
sfx(ws(39), 'sting', -8)
sfx(REVEAL, 'ding', -6)
IMPACTS.append(REVEAL + 0.25)


def replay_overlay(c, ts):
    if ts >= REVEAL:
        K.sticker(c, 'skull', 230, 1250, 110 * seg(ts, REVEAL, REVEAL + 0.12, back), -10)
        label(c, REPLAY_LBL, W / 2, 1560, 78, '#ffffff', '#ff2d55', -4, seg(ts, REVEAL, REVEAL + 0.1, back))


# ===================================================================== 6. Noon. I sat down for one second. "MOM!"
T_YELL = ws(52) - 0.05
SIT = ws(47)


@shot(REPLAY1, T_YELL)
def s_noon(c, t):
    k = Cam([(REPLAY1, dict(zoom=1.25, cx=540, cy=1150)), (T_YELL, dict(zoom=1.45, cx=540, cy=1150), 'io')],
            [(SIT, 8, 0.25)]).apply(c, t)
    M.living(c, t)
    K.couch(c, 540, G, 1.2, '#5ad1ff', 1.0 - 0.06 * math.sin(math.pi * seg(t, SIT, SIT + 0.25)))
    if t < SIT:
        x = lerp(950, 560, seg(t, REPLAY1, SIT))
        mom(c, t, x, 1.0, expr='blank', facing=-0.5, bags=1.0, **walk(t, 1.4))
    else:
        p = PK.seated(M.HM, 540, 1340, 1.0, expr='relief', facing=0.0, al1=-60, al2=-40, ar1=60, ar2=40,
                      ll1=-60, ll2=-10, lr1=60, lr2=10)
        j = E1.joints_of(p)
        S.figure(c, p, t, j)
        M.eyebags(c, j)
        for i in range(5):
            a = t * 2 + i * 1.25
            S.sparkle(c, 540 + math.cos(a) * 240, 1060 + math.sin(a) * 90, 22, '#ffd23f', 0.9)
    stamp(c, k, '12:00 PM', t, REPLAY1 + 0.05)
    tag(c, k, 'ONE. SECOND.', t, ws(50), 1545, '#ffffff', '#2fbf71', 66)


sfx(SIT, 'sigh', -8)
sfx(SIT + 0.1, 'relief_ding', -10)


T_CRUST = ws(53) - 0.1


@shot(T_YELL, T_CRUST)
def s_yell(c, t):
    k = Cam([(T_YELL, dict(zoom=1.0, cx=540, cy=1000)), (T_CRUST, dict(zoom=1.15, cx=540, cy=980), 'eout')],
            [(T_YELL + 0.05, 26, 0.5)]).apply(c, t)
    M.upstairs_hall(c, t)
    p, j = M.person(c, t, M.SIS, 470, 1.25, G, expr='scream', facing=0.0, al1=-150, al2=-160, ar1=150, ar2=160)
    for i in range(3):
        u = (t - T_YELL) * 2.5 - i * 0.3
        if 0 < u < 1:
            c.drawCircle(470, 900, 150 + 500 * u, S.stroke('#ff2d55', 14 * (1 - u), 1 - u))
    tag(c, k, 'MOM!!!', t, T_YELL, 700, '#ffffff', '#ff2d55', 120, 4)


sfx(T_YELL, 'bass_hit', -4)
IMPACTS.append(T_YELL + 0.02)


# ===================================================================== 7. 3:00. My lunch? Their crusts. Standing up.
T_DIN = ws(61) - 0.1


@shot(T_CRUST, T_DIN)
def s_crust(c, t):
    k = Cam([(T_CRUST, dict(zoom=1.3, cx=560, cy=1070)), (ws(57), dict(zoom=1.5, cx=600, cy=1020), 'io'),
             (T_DIN, dict(zoom=1.65, cx=600, cy=990), 'io')], [(ws(57), 8, 0.25), (ws(59), 8, 0.25)]).apply(c, t)
    M.kitchen(c, t)
    M.counter(c, 40, 1080, 1150)
    for i in range(3):
        M.plate(c, 230 + i * 260, 1135, 1.0, 0.0)
        if t < ws(57) + i * 0.2:
            M.crust(c, 230 + i * 260, 1110, 1.0, i * 20)
    chew = math.sin(t * 18)
    p, j = mom(c, t, 640, 1.0, expr='blank' if t < ws(59) else 'deadpan', facing=0.0, bags=1.0,
               hr=(650, 900 + 8 * chew), hr_w=1.0, jaw=0.4 + 0.3 * chew)
    M.crust(c, 660, 900 + 8 * chew, 0.8, 30)
    stamp(c, k, '3:00 PM', t, T_CRUST + 0.05)
    tag(c, k, 'MOM LUNCH: CRUSTS', t, ws(57), 1545, '#141418', '#ffd23f', 62)


sfx(ws(57), 'crunch', -8)
sfx(ws(59), 'wah_wah', -10)
STICKERS.append((ws(59) + 0.05, T_DIN, 'skull', 860, 660, 105, 10))


# ===================================================================== 8. Six. Dinner. "I'm not hungry." Eight. "I'm starving."
T_EIGHT = ws(66) - 0.1


def dinner_set(c, t):
    M.dining(c, t)
    PK.table_top(c, 120, 960, 1250, '#c98a5a')


@shot(T_DIN, T_EIGHT)
def s_dinner(c, t):
    k = Cam([(T_DIN, dict(zoom=1.3, cx=540, cy=1080)), (T_EIGHT, dict(zoom=1.5, cx=480, cy=1080), 'io')],
            [(ws(63), 6, 0.2)]).apply(c, t)
    dinner_set(c, t)
    mom(c, t, 820, 1.0, expr='proud' if t < ws(63) else 'deadpan', facing=-0.5, bags=1.0, hr=(700, 1200), hr_w=1.0)
    p = PK.seated(M.SON, 320, 1330, 1.0, expr='normal' if t < ws(63) else 'smug', facing=0.4, al1=-20, ar1=60,
                  ar2=80)
    j = E1.joints_of(p)
    S.figure(c, p, t, j)
    push = seg(t, ws(64), ws(65) + 0.2, eout)
    M.plate(c, lerp(560, 420, 0) + 80 * push, 1235, 1.0, 1.0)
    M.plate(c, 750, 1235, 0.8, 1.0)
    bubble(c, 360, 860, "I'M NOT HUNGRY.", 52, seg(t, ws(63), ws(63) + 0.15, back), tail=-1)
    stamp(c, k, '6:00 PM', t, T_DIN + 0.05)


sfx(T_DIN + 0.05, 'ding', -12)


T_LAUN = ws(69) - 0.1


@shot(T_EIGHT, T_LAUN)
def s_starving(c, t):
    k = Cam([(T_EIGHT, dict(zoom=1.3, cx=500, cy=1060)), (T_LAUN, dict(zoom=1.55, cx=540, cy=1020), 'io')],
            [(ws(67), 12, 0.3)]).apply(c, t)
    M.kitchen(c, t)
    M.fridge(c, 330, G, seg(t, T_EIGHT, T_EIGHT + 0.3, eout), t)
    M.person(c, t, M.SON, 560, 1.0, G, expr='panic', facing=-0.6, hl=(420, 1100), hl_w=1.0)
    mom(c, t, 810, 1.0, expr='angry' if t >= ws(68) else 'deadpan', facing=-0.6, bags=1.0)
    bubble(c, 600, 800, "I'M STARVING!", 56, seg(t, ws(67), ws(67) + 0.15, back), tail=0)
    if t >= ws(68):
        K.sticker(c, 'vein', 870, 1100, 60 * seg(t, ws(68), ws(68) + 0.15, back))
    stamp(c, k, '8:00 PM', t, T_EIGHT)


sfx(T_EIGHT + 0.05, 'fridge_open', -10)
sfx(ws(67), 'boing', -8)
IMPACTS.append(ws(67) + 0.02)


# ===================================================================== 9. Nine. Laundry. Twelve socks. Zero pairs.
T_DAD = ws(75) - 0.1


@shot(T_LAUN, T_DAD)
def s_laundry(c, t):
    k = Cam([(T_LAUN, dict(zoom=1.2, cx=540, cy=1080)), (T_DAD, dict(zoom=1.42, cx=540, cy=1060), 'io')],
            [(ws(73), 10, 0.3)]).apply(c, t)
    M.laundry_room(c, t)
    M.laundry_pile(c, 830, G + 60, 1.1, t)
    p, j = mom(c, t, 330, 1.0, expr='focus' if t < ws(73) else 'dead', facing=0.4, bags=1.0,
               hr=(450, 1050 + 30 * math.sin(t * 14)), hr_w=1.0, hl=(230, 1050 - 30 * math.sin(t * 14)), hl_w=1.0)
    n = int(12 * seg(t, ws(71) - 0.3, ws(72) + 0.2))
    for i in range(n):
        x = 120 + (i % 6) * 160
        y = 700 + (i // 6) * 170
        M.sock(c, x, y, 0.9, (i * 37) % 40 - 20, M.SOCK_COLS[i])
    if t >= ws(73):
        label(c, '0 PAIRS', 540, 1000, 96, '#ffffff', '#ff2d55', -6, seg(t, ws(73), ws(73) + 0.15, back))
    stamp(c, k, '9:00 PM', t, T_LAUN + 0.05)
    screen(c, k, lambda cc: H.timer_label(cc, '%d SOCKS' % n, W / 2, 1545, 1.0, '#ff8a3a'))


for i in range(6):
    sfx(ws(71) - 0.3 + i * 0.09, 'pop', -14)
sfx(ws(73), 'wah_wah', -7)
IMPACTS.append(ws(73) + 0.02)


# ===================================================================== 10. Dad: "Babe, I'm SO tired today." -> THE LOOK (freeze)
TURN = ws(79)


@shot(T_DAD, FREEZE0 + 0.001)
def s_dad(c, t):
    k = Cam([(T_DAD, dict(zoom=1.12, cx=520, cy=1100)), (TURN, dict(zoom=1.2, cx=540, cy=1090), 'io'),
             (FREEZE0, dict(zoom=1.65, cx=760, cy=1000), 'eout')], [(TURN, 6, 0.2)]).apply(c, t)
    M.living(c, t)
    K.couch(c, 330, G, 1.15, '#ff6f6f')
    p = PK.seated(M.DAD, 330, 1330, 1.0, expr='sad', facing=0.4, al1=-150, al2=-170, ar1=60, ar2=40,
                  ll1=-70, ll2=-80, lr1=-60, lr2=-80)
    j = E1.joints_of(p)
    S.figure(c, p, t, j)
    turn = seg(t, TURN, TURN + 0.35, io)
    pm, jm = mom(c, t, 780, 1.0, expr='deadpan' if turn < 0.5 else 'angry', facing=lerp(0.6, -0.1, turn), bags=1.3,
                 hr=(890, 1330), hr_w=1.0, hl=(670, 1330), hl_w=1.0, arms_front=True, head=-8 * turn)
    M.basket(c, 780, 1480, 0.8)
    bubble(c, 420, 900, "I'M SO TIRED...", 50, seg(t, ws(76), ws(76) + 0.15, back), tail=-1)


FREEZE_FOCUS = (780, 1120)
FREEZE_LABEL = 'THE LOOK.'
sfx(TURN, 'sting', -8)


# ===================================================================== 11. 10 PM. Finally, me time. Asleep in four seconds.
T_ASLEEP = ws(85) - 0.1


@shot(FREEZE1, T_ASLEEP)
def s_metime(c, t):
    k = Cam([(FREEZE1, dict(zoom=1.4, cx=360, cy=1130)), (T_ASLEEP, dict(zoom=1.55, cx=340, cy=1110), 'io')],
            ).apply(c, t)
    M.master_bedroom(c, t, dawn=0)
    c.drawRect(skia.Rect.MakeLTRB(-1000, -1000, 2000, 3000), fill('#2a2f6a', 0.12))
    p = PK.seated(M.HM, 300, 1330, 1.0, expr='happy' if t >= ws(82) else 'relief', facing=0.3,
                  hr=(400, 1260), hr_w=1.0, hl=(260, 1260), hl_w=1.0, arms_front=True)
    j = E1.joints_of(p)
    S.figure(c, p, t, j)
    M.eyebags(c, j)
    K.blanket(c, -200, 520, 1330, 0.0, '#ff8fb8', 0.0)
    S.rrect(c, 250, 1200, 170, 100, 10, '#ff4f8b', 7)
    S.text(c, 'BOOK', 335, 1265, 32, '#ffffff', outline=0)
    for i in range(6):
        a = t * 1.8 + i
        S.sparkle(c, 330 + math.cos(a) * 280, 900 + math.sin(a) * 120, 20, '#ffd23f', 0.9)
    stamp(c, k, '10:00 PM', t, FREEZE1 + 0.05, '#ffd23f')
    tag(c, k, 'ME TIME!', t, ws(83), 1545, '#ffffff', '#b06cff', 76)


sfx(ws(83), 'chime', -9)

T_MORN = ws(91) - 0.1


@shot(T_ASLEEP, T_MORN)
def s_asleep(c, t):
    k = Cam([(T_ASLEEP, dict(zoom=1.4, cx=360, cy=1130)), (T_MORN, dict(zoom=1.6, cx=330, cy=1150), 'io')],
            [(ws(87), 8, 0.25)]).apply(c, t)
    M.master_bedroom(c, t, dawn=0)
    c.drawRect(skia.Rect.MakeLTRB(-1000, -1000, 2000, 3000), fill('#2a2f6a', 0.14))
    fall = seg(t, ws(86), ws(87) + 0.1, S.qin)
    p = PK.seated(M.HM, 300, 1330, 1.0, expr='sleep', facing=0.3, rot=-80 * fall, jaw=0.5)
    j = E1.joints_of(p)
    S.figure(c, p, t, j)
    K.blanket(c, -200, 520, 1330, 0.0, '#ff8fb8', 0.0)
    if t >= ws(87):
        E1.zzz(c, 200, 1000, t)
        S.rrect(c, 380, 1270, 190, 50, 10, '#ff4f8b', 7)
    secs = min(4, int(1 + 4 * seg(t, T_ASLEEP, ws(89) + 0.2)))
    screen(c, k, lambda cc: H.timer_label(cc, '0:0%d' % secs, W / 2, 1545, 1.0, '#2fbf5b'))
    stamp(c, k, '10:00 PM', t, T_ASLEEP - 1, '#ffd23f')


sfx(ws(87), 'thud', -6)
sfx(ws(87) + 0.2, 'snore', -10)
IMPACTS.append(ws(87) + 0.02)


# ===================================================================== 12. Next morning, I was me again. Mom: breakfast.
T_BFAST = ws(97) - 0.1
POOF_T = ws(94)


@shot(T_MORN, T_BFAST)
def s_morning(c, t):
    k = Cam([(T_MORN, dict(zoom=1.3, cx=400, cy=1150)), (T_BFAST, dict(zoom=1.45, cx=380, cy=1130), 'io')],
            [(POOF_T, 8, 0.3)]).apply(c, t)
    PK.f_bedroom(c, t)
    style = M.HM if t < POOF_T else M.BOY
    p = PK.seated(style, 280, 1330, 1.0, expr='sleep' if t < POOF_T else ('shock' if t < POOF_T + 0.4 else 'happy'),
                  facing=0.3, hr=(400, 1000), hr_w=seg(t, POOF_T + 0.3, POOF_T + 0.6), hl=(160, 1000),
                  hl_w=seg(t, POOF_T + 0.3, POOF_T + 0.6))
    j = E1.joints_of(p)
    S.figure(c, p, t, j)
    K.blanket(c, -260, 330, 1330, 0.0, '#2fbf71', 0.0)
    E1.poof(c, 280, 1120, 260, seg(t, POOF_T, POOF_T + 0.5), '#bfe6ff')
    stamp(c, k, 'NEXT DAY 7:00 AM', t, T_MORN + 0.05, '#2fbf71')


sfx(POOF_T, 'poof_big', -4)
sfx(POOF_T + 0.4, 'relief_ding', -9)


T_HUG = ws(102) - 0.1


@shot(T_BFAST, T_HUG)
def s_bfast(c, t):
    k = Cam([(T_BFAST, dict(zoom=1.3, cx=600, cy=1080)), (T_HUG, dict(zoom=1.45, cx=620, cy=1060), 'io')]
            ).apply(c, t)
    M.kitchen(c, t)
    M.counter(c, 40, 640, 1150)
    M.pancakes(c, 330, 1100, 1.0, 5, t)
    p, j = M.person(c, t, M.MOMS, 760, 1.0, G, expr='happy', facing=-0.5, hr=(640, 1060), hr_w=1.0,
                    al1=-30, al2=-20)
    M.eyebags(c, j, 1.0, 0.8, -0.5)
    M.mug(c, 650, 1080, 0.8, 1.0, t)
    bubble(c, 700, 760, 'MORNING, SWEETIE!', 50, seg(t, ws(97), ws(97) + 0.15, back), tail=0)


sfx(T_BFAST, 'sizzle', -14)


# ===================================================================== 13. I hugged her for a really long time. Send this to your mom.
RUN_T = T_HUG + 0.7


@shot(T_HUG, END0 + 0.01)
def s_hug(c, t):
    k = Cam([(T_HUG, dict(zoom=1.2, cx=540, cy=1100)), (RUN_T, dict(zoom=1.35, cx=620, cy=1080), 'eout'),
             (END0, dict(zoom=1.6, cx=640, cy=1050), 'io')], [(RUN_T, 8, 0.25)]).apply(c, t)
    M.kitchen(c, t)
    hug = t >= RUN_T
    mx = 720
    if not hug:
        x = lerp(80, 600, seg(t, T_HUG, RUN_T))
        M.person(c, t, M.MOMS, mx, 1.0, G, expr='happy', facing=-0.5)
        M.person(c, t, M.BOY, x, 1.0, G, expr='excited', facing=0.6, run_amp=1.0, **S.run_angles(t * 2.2))
    else:
        M.person(c, t, M.MOMS, mx, 1.0, G, expr='love' if t > RUN_T + 0.6 else 'shock', facing=-0.4,
                 hr=(600, 1170), hr_w=1.0, hl=(560, 1190), hl_w=1.0, arms_front=True)
        M.person(c, t, M.BOY, 610, 0.95, G, expr='happy', facing=0.5, hr=(740, 1180), hr_w=1.0, hl=(700, 1200),
                 hl_w=1.0, arms_front=True)
        for i in range(5):
            u = ((t - RUN_T) * 0.7 + i * 0.2) % 1.0
            S.heart(c, 660 + math.sin(i * 2 + t) * 160, 1000 - 500 * u, 24 + 10 * (i % 2))
        mins = int(47 * seg(t, RUN_T, ws(109)))
        screen(c, k, lambda cc: H.timer_label(cc, 'HUG: 0:%02d' % mins, W / 2, 232, 1.0, '#ff4f8b'))
    tag(c, k, 'SEND THIS TO YOUR MOM', t, ws(110), 1545, '#ffffff', '#ff2d55', 62, -3)


sfx(RUN_T, 'pop', -8)
sfx(RUN_T + 0.3, 'aww', -8)
STICKERS.append((ws(110), END0, 'heart', 860, 660, 110, 10))


def end_card(c, t):
    u = seg(t, END0, END0 + 0.25, back)
    c.drawRect(skia.Rect.MakeXYWH(0, 0, W, Hh), fill('#000000', 0.35 * clamp((t - END0) / 0.25)))
    c.save()
    c.translate(W / 2, 760)
    c.scale(u, u)
    S.text(c, 'I WOKE UP AS', 0, -60, 100, '#ffffff', outline=18)
    S.text(c, 'A MOM', 0, 100, 150, '#ff8fb8', outline=24)
    c.restore()
    for i in range(18):
        x = (i * 137 + (t - END0) * (60 + i * 7)) % W
        y = (1900 - ((t - END0) * (220 + i * 23) + i * 97) % 1900)
        S.sparkle(c, x, y, 14 + (i % 4) * 6, ('#ffd23f', '#ffffff', '#ff8fb8')[i % 3], 0.9)
    n = seg(t, END0 + 0.15, END0 + 0.4, back)
    c.save()
    c.translate(W / 2, 1080)
    c.rotate(-3)
    c.scale(n, n)
    S.rrect(c, -430, -95, 860, 190, 40, '#ffd23f', 10)
    S.text(c, 'WHAT SHOULD I', 0, -20, 62, '#141418', outline=0)
    S.text(c, 'WAKE UP AS NEXT?', 0, 62, 66, '#ff2d55', outline=0)
    c.restore()
    v = seg(t, END0 + 0.2, END0 + 0.45, back)
    c.save()
    c.translate(W / 2, 1330)
    c.scale(v, v)
    S.rrect(c, -360, -70, 720, 130, 65, '#ff2d55', 10)
    S.text(c, 'COMMENT BELOW', 0, 22, 62, '#ffffff', outline=0)
    c.restore()


STICKERS += [(ws(34) + 0.05, T_KEYS, 'laugh', 860, 660, 105, -8),
             (ws(73) + 0.05, T_DAD, 'laugh', 860, 640, 105, -10)]
SHOTS.sort(key=lambda s: s[0])
