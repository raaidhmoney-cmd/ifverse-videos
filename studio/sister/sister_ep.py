"""I WOKE UP AS MY LITTLE SISTER - her secret power (fake tears) seen from inside. Same family as the Mom episode
(big brother Max in orange, Mom in pink); the hero keeps his blue pyjama colours in his little sister's small body.
Freeze on Max's UNFAIR face; slow-mo replay of the fake tears winning the remote."""
import json
import math
import sys

sys.path[:0] = ['/home/claude/stick', '/home/claude/stick/phone', '/home/claude/stick/hero', '/home/claude/stick/ghost',
                '/home/claude/stick/mom', '/home/claude/stick/sister']
import skia  # noqa: E402

import ep as E1  # noqa: E402
import hero_kit as H  # noqa: E402
import kit as K  # noqa: E402
import mom_kit as M  # noqa: E402
import phone_kit as PK  # noqa: E402
import stick as S  # noqa: E402
from stick import Cam, back, clamp, eout, fill, io, lerp, seg  # noqa: E402

VO = '/home/claude/stick/sister/vo/'
WD = json.load(open(VO + 'words_final.json'))
META = json.load(open(VO + 'meta.json'))
TOTAL = META['total']
FREEZE0, FREEZE1 = META['freeze0'], META['freeze1']
REPLAY0, REPLAY1 = META['replay0'], META['replay1']
END0 = META['end0']
W, Hh = S.W, S.H
G = M.G
HS = dict(hair='pony', hair_col='#7a3b1d', top='#a9d6ff', pants='#86aee8', shoe_col='#ff4f9a')  # hero as sister
SIS_S = 0.74
MAX = M.SON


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


def bubble(c, x, y, txt, size, u, col='#ffffff', tc='#141418', tail=-1):
    return    # editing rule 21 Dec: the caption carries the line; no duplicate speech bubble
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


def sis(c, t, x, expr='smug', facing=0.0, ground=G, s=SIS_S, **kw):
    return M.person(c, t, HS, x, s, ground, True, expr=expr, facing=facing, **kw)


def walk(t, speed=1.6):
    return dict(walk_amp=1.0, **S.walk_angles(t * speed))


def tv(c, x, y, on=True, t=0.0):
    S.rrect(c, x - 230, y - 140, 460, 280, 18, '#141418', 8)
    if on:
        PK.grad(c, x - 210, y - 120, 420, 240, '#5ad1ff', '#7b5cff')
        for i in range(3):
            c.drawCircle(x - 120 + i * 120 + 20 * math.sin(t * 3 + i), y + 10 * math.sin(t * 4 + i), 30,
                         fill(('#ffd23f', '#ff4f8b', '#7ed37e')[i]))
    S.line(c, x - 60, y + 140, x - 100, y + 200, 8)
    S.line(c, x + 60, y + 140, x + 100, y + 200, 8)


def remote(c, x, y, ang=0.0, s=1.0):
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    S.rrect(c, -22 * s, -70 * s, 44 * s, 140 * s, 14 * s, '#3a3f4a', 6 * s)
    c.drawCircle(0, -45 * s, 9 * s, fill('#ff2d2d'))
    for k in range(3):
        c.drawCircle(-10 * s, -10 * s + k * 24 * s, 6 * s, fill('#c0c6d0'))
        c.drawCircle(10 * s, -10 * s + k * 24 * s, 6 * s, fill('#c0c6d0'))
    c.restore()


def car(c, t):
    """Cutaway family car driving along a street (seen from the side): sky, houses and trees rushing by, the road."""
    PK.grad(c, -900, -600, 2900, 2400, '#7fcfff', '#dff4ff')
    off = (t * 700) % 900
    for k in range(5):
        x = -900 + k * 900 - off
        S.rrect(c, x + 80, 880, 360, 420, 10, ('#ffd2a8', '#c8e6ff', '#ffe9a8')[k % 3], 7)
        S.shape(c, [(x + 50, 890), (x + 260, 720), (x + 470, 890)], '#c0504d', 7)
        c.drawCircle(x + 650, 1060, 150, fill('#3fbf6b'))
        c.drawCircle(x + 650, 1060, 150, S.stroke(S.INK, 7))
    c.drawRect(skia.Rect.MakeLTRB(-900, 1300, 2000, 1700), fill('#9aa3b0'))
    c.drawRect(skia.Rect.MakeLTRB(-900, 1700, 2000, 2600), fill('#555c68'))
    off2 = (t * 1400) % 300
    for k in range(10):
        c.drawRect(skia.Rect.MakeXYWH(-900 + k * 300 - off2, 1840, 150, 22), fill('#ffffff'))
    bump = 5 * math.sin(t * 13)
    c.save()
    c.translate(0, bump)
    # body behind the passengers: roof, glass, seats, steering wheel
    S.shape(c, [(-160, 1330), (40, 900), (840, 880), (1040, 1100), (1240, 1160), (1240, 1330)], '#ff6b5a', 9)
    S.shape(c, [(-90, 1300), (70, 960), (820, 945), (1000, 1150), (1000, 1300)], '#e9f6ff', 6)
    S.rrect(c, 120, 1060, 110, 300, 30, '#4a5a7a', 7)
    S.rrect(c, 640, 1060, 100, 300, 30, '#4a5a7a', 7)
    c.restore()


def car_front(c, t):
    """The car's door panel, pillars, wheels and steering wheel, drawn over the passengers."""
    bump = 5 * math.sin(t * 13)
    c.save()
    c.translate(0, bump)
    S.line(c, 470, 950, 470, 1330, 16, '#ff6b5a')
    c.drawCircle(960, 1170, 70, S.stroke(S.INK, 14))
    S.line(c, 960, 1170, 1010, 1320, 12)
    S.rrect(c, -180, 1330, 1440, 330, 40, '#ff6b5a', 9)
    S.line(c, 470, 1330, 470, 1640, 6)
    S.rrect(c, 340, 1400, 90, 26, 10, '#d94a3a', 5)
    S.rrect(c, 860, 1400, 90, 26, 10, '#d94a3a', 5)
    c.drawCircle(1225, 1250, 26, fill('#ffe066'))
    c.drawCircle(1225, 1250, 26, S.stroke(S.INK, 6))
    c.restore()
    for x in (130, 1000):
        c.drawCircle(x, 1680, 110, fill('#2b2f38'))
        c.drawCircle(x, 1680, 50, fill('#c0c6d0'))
        a = t * 14
        for k in range(3):
            aa = a + k * 2.09
            S.line(c, x, 1680, x + math.cos(aa) * 48, 1680 + math.sin(aa) * 48, 7, '#7a808c')
        c.drawCircle(x, 1680, 110, S.stroke(S.INK, 8))


def passengers(c, t, max_kw, sis_kw, mom_kw=None):
    bump = 5 * math.sin(t * 13)
    p = PK.seated(MAX, 560, 1330 + bump, 1.0, **max_kw)
    S.figure(c, p, t, E1.joints_of(p))
    p = PK.seated(HS, 300, 1330 + bump, SIS_S, **sis_kw)
    S.figure(c, p, t, E1.joints_of(p))
    mk = dict(expr='focus', facing=0.6, hr=(940, 1170 + bump), hr_w=1.0, hl=(900, 1190 + bump), hl_w=1.0,
              arms_front=True)
    mk.update(mom_kw or {})
    p = PK.seated(M.MOMS, 820, 1330 + bump, 1.0, **mk)
    S.figure(c, p, t, E1.joints_of(p))
    for x, y0 in ((560, 1040), (300, 1170)):
        S.line(c, x - 70, y0 + bump, x + 50, y0 + 230 + bump, 8, '#2b2f38')
    car_front(c, t)


@shot(0, 0)
def _unused(c, t):
    pass


SHOTS.clear()

# ===================================================================== 1. HOOK: the hero in his little sister's tiny body
T_POWER = ws(10) - 0.08


@shot(0.0, T_POWER)
def s_hook(c, t):
    k = Cam([(0.0, dict(zoom=2.1, cx=560, cy=1250)), (0.9, dict(zoom=2.1, cx=560, cy=1250)),
             (1.35, dict(zoom=1.05, cx=560, cy=1000), 'eout'), (T_POWER, dict(zoom=1.15, cx=560, cy=1050), 'io')], [(0.02, 12, 0.35), (ws(6), 10, 0.3)]).apply(c, t)
    M.upstairs_hall(c, t)
    look = seg(t, 0.8, 1.2)
    sis(c, t, 560, 'shock' if t < 1.3 else 'excited', 0.0, eye_pop=seg(t, 0.85, 1.0),
        hr=(560 + lerp(80, 70, look), lerp(1380, 1260, look)), hr_w=look, hl=(560 + lerp(-80, -60, look),
                                                                              lerp(1380, 1265, look)), hl_w=look,
        arms_front=look > 0.5)
    E1.poof(c, 560, 1330, 220, seg(t, 0.0, 0.5), '#e2c8ff')
    tag(c, k, 'LITTLE SISTER POWERS', t, -0.2, 470, '#ffd23f', '#141418', 86, -4)
    if t >= 1.3:
        tag(c, k, 'SO TINY?!', t, 1.3, 1560, '#ffffff', '#b06cff', 70, 4)


sfx(0.0, 'poof_big', -5)
sfx(0.03, 'sting', -10)
sfx(ws(6), 'bass_hit', -9)
IMPACTS.append(ws(6) + 0.02)


# ===================================================================== 2. And I found her secret power.
T_ROOM = ws(16) - 0.08


@shot(T_POWER, T_ROOM)
def s_power(c, t):
    k = Cam([(T_POWER, dict(zoom=2.4, cx=560, cy=1200)), (T_ROOM, dict(zoom=3.0, cx=560, cy=1170), 'io')],
            [(ws(14), 8, 0.25)]).apply(c, t)
    PK.bokeh_bg(c, t, '#b06cff', '#ff8fb8')
    sis(c, t, 560, 'smug' if t < ws(14) else 'wink', 0.0, hr=(600, 1250), hr_w=1.0, arms_front=True)
    for i in range(7):
        a = t * 2.2 + i * 0.9
        S.sparkle(c, 560 + math.cos(a) * 150, 1170 + math.sin(a) * 90, 14, '#ffd23f', 0.95)
    tag(c, k, 'SECRET POWER', t, ws(14), 1545, '#141418', '#ffd23f', 76, -4)


sfx(ws(14), 'chime', -8)


# ===================================================================== 3. Into my big brother's room. Touched everything. GET OUT!
T_OUT = ws(26) - 0.05
TOUCH = ws(24)


def max_room(c, t):
    PK.f_bedroom(c, t)
    PK.desk(c, 760)


@shot(T_ROOM, T_OUT)
def s_room(c, t):
    k = Cam([(T_ROOM, dict(zoom=1.12, cx=520, cy=1150)), (T_OUT, dict(zoom=1.22, cx=560, cy=1150), 'io')],
            [(TOUCH, 6, 0.2)]).apply(c, t)
    max_room(c, t)
    PK.chair(c, 860)
    p = PK.seated(MAX, 860, 1330, 1.0, expr='focus' if t < TOUCH + 0.3 else 'angry', facing=-0.5 if t > TOUCH else 0.4,
                  hr=(760, 1170), hr_w=1.0, hl=(720, 1180), hl_w=1.0, arms_front=True)
    S.figure(c, p, t, E1.joints_of(p))
    x = lerp(-150, 420, seg(t, T_ROOM, TOUCH - 0.3))
    reach = math.sin(t * 10)
    sis(c, t, x, 'grin', 0.6, hr=(x + 120, 1200 + 60 * reach), hr_w=seg(t, TOUCH - 0.4, TOUCH),
        **(walk(t, 2.4) if t < TOUCH - 0.3 else {}))
    n = int(6 * seg(t, TOUCH - 0.2, T_OUT))
    for i in range(n):
        S.icon(c, '!', (180, 330, 1080, 620, 470, 900)[i], (760, 820, 760, 1150, 1400, 1060)[i], 0.7, t)
    tag(c, k, 'TOUCHED EVERYTHING', t, TOUCH, 1545, '#ffffff', '#ff8a3a', 62)


for i in range(5):
    sfx(TOUCH + i * 0.18, 'pop', -12)

T_CRY = ws(28) - 0.08


@shot(T_OUT, T_CRY)
def s_getout(c, t):
    k = Cam([(T_OUT, dict(zoom=1.0, cx=600, cy=1000)), (T_CRY, dict(zoom=1.12, cx=620, cy=1000), 'eout')],
            [(T_OUT + 0.03, 28, 0.5)]).apply(c, t)
    max_room(c, t)
    M.person(c, t, MAX, 700, 1.3, G, expr='scream', facing=-0.3, al1=-120, al2=-160, ar1=60, ar2=40)
    for i in range(3):
        u = (t - T_OUT) * 2.5 - i * 0.3
        if 0 < u < 1:
            c.drawCircle(700, 900, 150 + 500 * u, S.stroke('#ff2d55', 14 * (1 - u), 1 - u))
    tag(c, k, 'GET OUT!!', t, T_OUT, 700, '#ffffff', '#ff2d55', 120, 4)


sfx(T_OUT, 'slam', -4)
IMPACTS.append(T_OUT + 0.02)


# ===================================================================== 4. So I fake cried. Waaah! "Give her the remote!"
T_REMOTE = ws(33) - 0.08
WAH = ws(32)


@shot(T_CRY, T_REMOTE)
def s_cry(c, t):
    k = Cam([(T_CRY, dict(zoom=2.2, cx=540, cy=1200)), (WAH, dict(zoom=2.0, cx=540, cy=1230), 'eout'),
             (T_REMOTE, dict(zoom=1.85, cx=540, cy=1240))], [(WAH, 14, 0.5)]).apply(c, t)
    M.living(c, t)
    crying = t >= WAH
    p, j = sis(c, t, 540, 'cry' if crying else 'wink', 0.0 if crying else 0.6,
               al1=-150 if crying else -17, al2=-170 if crying else -9, ar1=150 if crying else 17,
               ar2=170 if crying else 9)
    if crying:
        hx, hy = j['head']
        for d in (-1, 1):
            for i in range(5):
                u = ((t - WAH) * 2.5 + i * 0.2) % 1.0
                c.drawCircle(hx + d * (30 + 260 * u), hy - 10 + 260 * u * u - 140 * u, 12, fill('#7fc8ff', 0.95))
    else:
        tag(c, k, 'FAKE.', t, ws(30), 1560, '#ffffff', '#141418', 80, -4)


sfx(WAH, 'wah_wah', -6)
IMPACTS.append(WAH + 0.02)

REVEAL = ws(35)
LAND_T = REVEAL
REP_T0, REP_T1, REP_RATE = REVEAL - 0.5, REVEAL + 0.6, 0.85


@shot(T_REMOTE, REPLAY0)
def s_remote(c, t):
    k = Cam([(T_REMOTE, dict(zoom=1.12, cx=560, cy=1150)), (REVEAL, dict(zoom=1.25, cx=500, cy=1150), 'io'),
             (REPLAY0, dict(zoom=1.55, cx=420, cy=1180), 'io')], [(T_REMOTE + 0.05, 12, 0.3)]).apply(c, t)
    M.living(c, t)
    tv(c, 540, 760, True, t)
    K.couch(c, 300, G, 1.1, '#5ad1ff')
    give = seg(t, REVEAL - 0.3, REVEAL + 0.2, io)
    M.person(c, t, M.MOMS, 880, 1.0, G, expr='angry', facing=-0.6, al1=-100, al2=-100)
    p, j = M.person(c, t, MAX, 640, 1.0, G, expr='angry' if give < 1 else 'sad', facing=-0.6,
                    hr=(lerp(680, 420, give), lerp(1130, 1250, give)), hr_w=1.0)
    remote(c, lerp(680, 420, give), lerp(1130, 1250, give), lerp(20, -30, give), 1.0)
    p = PK.seated(HS, 300, 1360, SIS_S, expr='cry' if t < REVEAL + 0.1 else 'smug', facing=0.4,
                  hr=(380, 1270), hr_w=give)
    S.figure(c, p, t, E1.joints_of(p))
    bubble(c, 700, 900, 'GIVE HER THE REMOTE!', 40, seg(t, ws(33), ws(33) + 0.15, back), tail=1)


sfx(REVEAL, 'ding', -6)
IMPACTS.append(REVEAL + 0.02)


def replay_overlay(c, ts):
    if ts >= REVEAL + 0.1:
        K.sticker(c, 'skull', 230, 1250, 110 * seg(ts, REVEAL + 0.1, REVEAL + 0.22, back), -10)
        label(c, 'FAKE TEARS. REAL WIN.', W / 2, 1560, 70, '#ffffff', '#b06cff', -4,
              seg(ts, REVEAL + 0.1, REVEAL + 0.2, back))


# ===================================================================== 5. It worked. Every. Single. Time.
# 21 Dec 14:50 (owner: "make the next one better"): she stood still here for 3.8 s, inside the zone where viewers still
# leave. Now each word is a new win over Max: the last cookie, his game, and the vase she broke. Voice and sound unchanged.
T_DINNER = ws(42) - 0.08
T_W1, T_W2, T_W3 = ws(39) - 0.06, ws(40) - 0.06, ws(41) - 0.06


def score(c, k, t, n, t0):
    """The running score, always in the same place; the number pops with each ding."""
    sc = 1.0 + 0.22 * math.exp(-max(0.0, t - t0) * 9.0)
    screen(c, k, lambda cc: label(cc, 'SISTER %d  -  BROTHER 0' % n, W / 2, 1600, 64, '#ffffff', '#ff2d55', -3, sc))


def cookie(c, x, y, r, rot=0.0):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.drawCircle(0, 0, r, fill('#d9963e'))
    c.drawCircle(0, 0, r, S.stroke(S.INK, 6))
    for i in range(5):
        a = i * 1.3 + 0.4
        c.drawCircle(math.cos(a) * r * 0.5, math.sin(a) * r * 0.5, r * 0.14, fill('#5a3317'))
    c.restore()


def controller(c, x, y, s=1.0, ang=0.0):
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    c.scale(s, s)
    S.shape(c, [(-46, -14), (46, -14), (54, 20), (30, 26), (18, 10), (-18, 10), (-30, 26), (-54, 20)], '#55535e', 5,
            smooth_k=0.25)
    c.drawCircle(26, -2, 6, fill('#ffd23f'))
    c.drawCircle(-26, -2, 6, fill('#4fa3ff'))
    c.restore()


def broken_vase(c, x, y):
    S.oval(c, x, y + 6, 120, 20, '#9ad7ff', 0)
    K.flower(c, x + 70, y - 14, 0.9)
    for dx, dy, ang, sz in ((-62, -10, -20, 1.2), (-18, -22, 35, 1.5), (30, -8, 80, 1.1), (-96, -4, 60, 0.8), (104, 2, 10, 0.8)):
        c.save()
        c.translate(x + dx, y + dy)
        c.rotate(ang)
        c.scale(sz, sz)
        S.shape(c, [(-24, 16), (22, 18), (12, -22), (-8, -12)], '#5fb4e8', 5)
        c.restore()


@shot(REPLAY1, T_W1)
def s_win0(c, t):
    """It worked: the shades drop on, Max slumps behind her."""
    k = Cam([(REPLAY1, dict(zoom=1.5, cx=430, cy=1215)), (T_W1, dict(zoom=1.74, cx=435, cy=1200), 'io')],
            [(ws(38), 12, 0.25)]).apply(c, t)
    M.living(c, t)
    M.person(c, t, MAX, 610, 1.0, G, expr='sad', facing=-0.6, al1=-12, al2=-4, ar1=12, ar2=4)
    K.couch(c, 300, G, 1.1, '#5ad1ff')
    p = PK.seated(HS, 300, 1360, SIS_S, expr='smug', facing=0.2, hr=(395, 1235), hr_w=1.0)
    j = E1.joints_of(p)
    S.figure(c, p, t, j)
    remote(c, 398, 1215, -18, 0.95)
    hx, hy = j['head']
    u = seg(t, ws(38) - 0.28, ws(38))
    if u > 0:
        K.shades(c, hx + 3, lerp(hy - 300, hy - 6, u * u), lerp(-25, 0, u), 1.25)
    for i in range(3):
        v = seg(t, ws(38), ws(38) + 0.5)
        if 0 < v < 1:
            S.sparkle(c, hx - 60 + i * 60, hy - 50 - 50 * v, 16 * (1 - v) + 6, '#ffd23f', 1 - v)


@shot(T_W1, T_W2)
def s_win1(c, t):
    """Every: the last cookie jumps from the plate into her hand."""
    k = Cam([(T_W1, dict(zoom=1.55, cx=552, cy=1215)), (T_W2, dict(zoom=1.68, cx=545, cy=1210), 'io')],
            [(ws(39), 10, 0.22)]).apply(c, t)
    M.kitchen(c, t)
    u = seg(t, T_W1 + 0.04, T_W1 + 0.3, io)
    hx, hy = lerp(560, 425, u), lerp(1262, 1235, u) - 120 * math.sin(math.pi * u)
    M.person(c, t, MAX, 770, 1.0, G, expr='shock', facing=-0.6, hr=(628, 1262), hr_w=1.0,
             eye_pop=seg(t, T_W1 + 0.26, T_W1 + 0.42))
    PK.table_top(c, 440, 700, 1300, '#c98a5a')
    M.plate(c, 566, 1290, 0.75, 0.0)
    for i in range(4):
        c.drawCircle(540 + i * 17, 1286 + (i % 2) * 6, 5, fill('#b87a2e'))
    sis(c, t, 330, 'excited' if u < 1 else 'smug', 0.6, hr=(hx - 24, hy + 26), hr_w=1.0, arms_front=True)
    cookie(c, hx, hy, 44, rot=220 * u + 6 * math.sin(t * 22) * (u >= 1))
    score(c, k, t, 1, ws(39))


@shot(T_W2, T_W3)
def s_win2(c, t):
    """Single: his room, his game, her hands."""
    k = Cam([(T_W2, dict(zoom=1.58, cx=480, cy=1205)), (T_W3, dict(zoom=1.72, cx=480, cy=1200), 'io')],
            [(ws(40), 10, 0.22)]).apply(c, t)
    PK.f_bedroom(c, t)
    M.person(c, t, MAX, 640, 1.0, G, expr='scream', facing=-0.5, al1=-150, al2=-168 + 8 * math.sin(t * 26), ar1=150,
             ar2=168 + 8 * math.sin(t * 26))
    jig = 7 * math.sin(t * 34)
    p = PK.seated(HS, 290, 1330, SIS_S, expr='grin', facing=0.3, hr=(338, 1250 + jig), hr_w=1.0, hl=(262, 1250 - jig),
                  hl_w=1.0, arms_front=True)
    S.figure(c, p, t, E1.joints_of(p))
    controller(c, 300, 1250, 1.35, jig)
    score(c, k, t, 2, ws(40))


@shot(T_W3, T_DINNER)
def s_win3(c, t):
    """Time: she broke the vase, Max gets the blame."""
    k = Cam([(T_W3, dict(zoom=1.34, cx=592, cy=1215)), (T_DINNER, dict(zoom=1.46, cx=592, cy=1210), 'io')],
            [(ws(41), 16, 0.28)]).apply(c, t)
    M.living(c, t)
    M.person(c, t, M.MOMS, 852, 1.0, G, expr='angry', facing=-0.6, hl=(700, 1190 + 8 * math.sin(t * 20)), hl_w=1.0,
             ar1=30, ar2=-60)
    M.person(c, t, MAX, 588, 1.0, G, expr='panic', facing=0.4, al1=-70, al2=-150, ar1=70, ar2=150,
             eye_pop=0.6 * seg(t, T_W3 + 0.1, T_W3 + 0.25))
    p, j = sis(c, t, 322, 'wink', 0.5, hr=(452, 1255), hr_w=1.0, arms_front=True)
    hx, hy = j['head']
    bob = 5 * math.sin(t * 7)
    c.drawOval(skia.Rect.MakeXYWH(hx - 40, hy - 92 + bob, 80, 24), S.stroke(S.INK, 15))
    c.drawOval(skia.Rect.MakeXYWH(hx - 40, hy - 92 + bob, 80, 24), S.stroke('#ffd23f', 8))
    broken_vase(c, 452, 1545)
    score(c, k, t, 3, ws(41))


for i in (39, 40, 41):
    sfx(ws(i), 'ding', -8)


# ===================================================================== 6. Dinner: the bigger slice. "Because she's little." (freeze)
T_WHY = ws(49) - 0.08


def dinner(c, t):
    M.dining(c, t)
    PK.table_top(c, 60, 1020, 1250, '#c98a5a')


@shot(T_DINNER, T_WHY)
def s_dinner(c, t):
    k = Cam([(T_DINNER, dict(zoom=1.3, cx=540, cy=1120)), (T_WHY, dict(zoom=1.45, cx=420, cy=1140), 'io')],
            [(ws(47), 8, 0.2)]).apply(c, t)
    dinner(c, t)
    p = PK.seated(HS, 330, 1380, SIS_S, expr='happy', facing=0.3)
    S.figure(c, p, t, E1.joints_of(p))
    p = PK.seated(MAX, 760, 1330, 1.0, expr='normal' if t < ws(47) else 'shock', facing=-0.4)
    S.figure(c, p, t, E1.joints_of(p))
    grow = 1.0 + 1.3 * seg(t, ws(47) - 0.1, ws(47) + 0.3, back)
    PK.slice_(c, 360, 1230, 0.7 * grow, -10)
    PK.slice_(c, 740, 1235, 0.45, 10)
    tag(c, k, 'THE BIGGER SLICE', t, ws(47), 1545, '#141418', '#ffd23f', 66)


sfx(ws(47), 'boing', -8)
IMPACTS.append(ws(47) + 0.02)


@shot(T_WHY, FREEZE0 + 0.001)
def s_why(c, t):
    k = Cam([(T_WHY, dict(zoom=1.3, cx=640, cy=1100)), (ws(56), dict(zoom=1.4, cx=700, cy=1080), 'io'),
             (FREEZE0, dict(zoom=1.9, cx=760, cy=1060), 'eout')], [(ws(58), 8, 0.2)]).apply(c, t)
    dinner(c, t)
    p = PK.seated(MAX, 760, 1330, 1.0, expr='angry' if t < ws(56) else 'shock', facing=-0.4, al1=-60, al2=-100,
                  eye_pop=seg(t, ws(57), ws(58)))
    S.figure(c, p, t, E1.joints_of(p))
    PK.slice_(c, 740, 1235, 0.45, 10)
    M.person(c, t, M.MOMS, 1080, 1.0, G, expr='happy', facing=-0.6)
    if t < ws(56):
        bubble(c, 640, 820, 'WHY DOES SHE...?!', 48, seg(t, ws(49), ws(49) + 0.15, back), tail=0)


FREEZE_FOCUS = (760, 1000)
FREEZE_LABEL = 'UNFAIR.'


# ===================================================================== 7. The car: I copied him.
T_STOP = ws(65) - 0.08


@shot(FREEZE1, T_STOP)
def s_car(c, t):
    k = Cam([(FREEZE1, dict(zoom=1.2, cx=560, cy=1230)), (T_STOP, dict(zoom=1.35, cx=520, cy=1210), 'io')]
            ).apply(c, t)
    car(c, t)
    passengers(c, t, dict(expr='normal', facing=-0.2), dict(expr='grin', facing=0.4))
    if t >= ws(63):
        tag(c, k, 'COPY MODE: ON', t, ws(63), 1560, '#ffffff', '#b06cff', 62)


sfx(FREEZE1 + 0.05, 'car_horn', -16)

T_MOM = ws(71) - 0.05


@shot(T_STOP, T_MOM)
def s_copy(c, t):
    k = Cam([(T_STOP, dict(zoom=1.6, cx=440, cy=1170)), (T_MOM, dict(zoom=1.75, cx=440, cy=1160), 'io')],
            [(ws(65), 8, 0.2), (ws(68), 8, 0.2)]).apply(c, t)
    car(c, t)
    passengers(c, t, dict(expr='angry', facing=-0.5, al1=-60, al2=-110), dict(expr='angry', facing=0.5, ar1=60, ar2=110))
    bubble(c, 600, 880, 'STOP COPYING ME!', 34, seg(t, ws(65), ws(65) + 0.15, back), tail=0)
    bubble(c, 300, 1010, 'STOP COPYING ME!', 30, seg(t, ws(68), ws(68) + 0.15, back), '#e2c8ff', tail=0)


T_NIGHT = ws(76) - 0.08


@shot(T_MOM, T_NIGHT)
def s_momcar(c, t):
    k = Cam([(T_MOM, dict(zoom=1.3, cx=580, cy=1190)), (T_NIGHT, dict(zoom=1.45, cx=640, cy=1170), 'io')],
            [(T_MOM + 0.03, 20, 0.4)]).apply(c, t)
    car(c, t)
    turn = seg(t, ws(72) - 0.2, ws(72) + 0.1, io)
    passengers(c, t, dict(expr='scream', facing=0.0, al1=-150, al2=-160, ar1=150, ar2=160),
               dict(expr='happy' if t >= ws(72) else 'smug', facing=0.3),
               dict(expr='angry' if t >= ws(72) else 'focus', facing=lerp(0.6, -0.6, turn)))
    tag(c, k, 'MOM!!', t, T_MOM, 1560, '#ffffff', '#ff2d55', 110, 4)
    bubble(c, 820, 880, 'LEAVE YOUR SISTER ALONE!', 30, seg(t, ws(72), ws(72) + 0.15, back), '#ffd2e6', tail=0)
    if t >= ws(74):
        K.sticker(c, 'laugh', 330, 860, 80 * seg(t, ws(74), ws(74) + 0.15, back), -10)


sfx(T_MOM, 'bass_hit', -5)
IMPACTS.append(T_MOM + 0.02)


# ===================================================================== 8. Night: dark hallway, I sneaked into his bed. "Fine. Just tonight."
T_FINE = ws(88) - 0.08
SNEAK = ws(82)


def night(c):
    c.drawRect(skia.Rect.MakeLTRB(-1500, -1500, 2500, 3500), fill('#1d2466', 0.30))


@shot(T_NIGHT, T_FINE)
def s_night(c, t):
    if t < SNEAK - 0.05:
        k = Cam([(T_NIGHT, dict(zoom=1.5, cx=500, cy=1220)), (SNEAK, dict(zoom=1.7, cx=560, cy=1230), 'io')]
                ).apply(c, t)
        M.upstairs_hall(c, t)
        night(c)
        PK.glow(c, 560, 1250, 380, '#fff3b0', 0.55)
        x = lerp(200, 600, seg(t, T_NIGHT, SNEAK))
        shake = math.sin(t * 40) * 3
        sis(c, t, x + shake, 'scared', 0.5, sweat=0.6, tremble=1.0, **walk(t, 1.0))
        tag(c, k, 'DARK. VERY DARK.', t, ws(79), 1560, '#ffffff', '#1d2466', 60)
        return
    k = Cam([(SNEAK, dict(zoom=1.4, cx=200, cy=1230)), (T_FINE, dict(zoom=1.55, cx=180, cy=1220), 'io')]).apply(c, t)
    PK.f_bedroom(c, t)
    night(c)
    PK.glow(c, 520, 1230, 300, '#fff3b0', 0.35)
    K.pillow(c, -120, 1170)
    E1.lying(c, t, MAX, 0.95, expr='sleep')
    p = PK.seated(HS, lerp(450, 230, seg(t, SNEAK, SNEAK + 0.6)), 1310, SIS_S, expr='happy', facing=-0.5)
    S.figure(c, p, t, E1.joints_of(p))
    K.blanket(c, -260, 360, 1300, 0.0, '#2fbf71', 0.0)


sfx(T_NIGHT, 'creak', -10)
sfx(SNEAK + 0.1, 'swish', -10)


T_MORN = ws(91) - 0.08


@shot(T_FINE, T_MORN)
def s_fine(c, t):
    k = Cam([(T_FINE, dict(zoom=1.8, cx=160, cy=1180)), (T_MORN, dict(zoom=1.95, cx=170, cy=1170), 'io')]
            ).apply(c, t)
    PK.f_bedroom(c, t)
    night(c)
    PK.glow(c, 520, 1230, 300, '#fff3b0', 0.35)
    K.pillow(c, -120, 1170)
    E1.lying(c, t, MAX, 0.95, expr='sleep' if t < ws(88) else 'deadpan')
    p = PK.seated(HS, 230, 1310, SIS_S, expr='love', facing=-0.5)
    S.figure(c, p, t, E1.joints_of(p))
    K.blanket(c, -260, 360, 1300, 0.0, '#2fbf71', 0.0)
    S.heart(c, 260, 1060 - 30 * math.sin(t * 3), 26)
    tag(c, k, 'JUST TONIGHT.', t, ws(89), 1545, '#ffffff', '#2fbf71', 62)


sfx(ws(88), 'sigh', -9)


# ===================================================================== 9. Next morning: me again. She is at my door. "Can I play with you?"
POOF_T = ws(94)
T_PLAY = ws(103) - 0.08


@shot(T_MORN, T_PLAY)
def s_morning(c, t):
    k = Cam([(T_MORN, dict(zoom=1.3, cx=460, cy=1150)), (ws(97), dict(zoom=1.3, cx=600, cy=1150), 'io'),
             (T_PLAY, dict(zoom=1.45, cx=720, cy=1160), 'io')], [(POOF_T, 8, 0.3)]).apply(c, t)
    H.bedroom(c, t)
    style = HS if t < POOF_T else M.BOY
    s = SIS_S if t < POOF_T else 1.0
    M.person(c, t, style, 420, s, G, expr='sleep' if t < POOF_T else ('shock' if t < POOF_T + 0.4 else 'happy'),
             facing=0.3)
    E1.poof(c, 420, 1250, 260, seg(t, POOF_T, POOF_T + 0.5), '#bfe6ff')
    if t >= ws(97):
        x = lerp(1250, 900, seg(t, ws(97), ws(97) + 0.5, eout))
        M.person(c, t, M.SIS, x, SIS_S, G, expr='happy', facing=-0.5, hr=(x - 60, 1300), hr_w=1.0)
    tag(c, k, 'NEXT MORNING', t, T_MORN + 0.05, 1560, '#ffffff', '#2fbf71', 64)


sfx(POOF_T, 'poof_big', -4)
sfx(ws(97), 'knock', -8)

T_OK = ws(108) - 0.08


@shot(T_PLAY, T_OK)
def s_play(c, t):
    k = Cam([(T_PLAY, dict(zoom=2.2, cx=900, cy=1260)), (T_OK, dict(zoom=2.5, cx=900, cy=1250), 'io')]).apply(c, t)
    H.bedroom(c, t)
    p, j = M.person(c, t, M.SIS, 900, SIS_S, G, expr='love', facing=-0.3, hr=(960, 1300), hr_w=1.0, hl=(840, 1300),
                    hl_w=1.0, arms_front=True)
    hx, hy = j['head']
    for d in (-1, 1):
        S.sparkle(c, hx + d * 22, hy - 6, 10, '#ffffff', 0.9)


sfx(T_PLAY + 0.1, 'aww', -8)


@shot(T_OK, END0 + 0.01)
def s_ok(c, t):
    k = Cam([(T_OK, dict(zoom=1.3, cx=640, cy=1160)), (END0, dict(zoom=1.45, cx=660, cy=1150), 'io')]).apply(c, t)
    H.bedroom(c, t)
    p = PK.seated(M.BOY, 520, 1450, 1.0, expr='smile', facing=0.5, hr=(640, 1440), hr_w=1.0)
    S.figure(c, p, t, E1.joints_of(p))
    p = PK.seated(M.SIS, 820, 1490, SIS_S, expr='excited', facing=-0.5, hr=(720, 1450), hr_w=1.0)
    S.figure(c, p, t, E1.joints_of(p))
    for i, col in enumerate(('#ff4d4d', '#5ad1ff', '#ffd23f', '#2fbf71')):
        S.rrect(c, 600 + i * 40, 1500 - i * 60, 70, 60, 8, col, 6)
    for i in range(4):
        u = ((t - T_OK) * 0.7 + i * 0.25) % 1.0
        S.heart(c, 670 + math.sin(i * 2 + t) * 160, 1250 - 400 * u, 22)
    tag(c, k, 'SEND THIS TO YOUR SIBLING', t, ws(111), 1610, '#ffffff', '#ff2d55', 56, -3)


sfx(ws(108), 'relief_ding', -9)
STICKERS.append((ws(111), END0, 'heart', 860, 660, 110, 10))
STICKERS += [(TOUCH + 0.6, T_OUT, 'scream', 860, 640, 100, 8),
             (ws(58) - 0.6, FREEZE0, 'fire', 860, 660, 100, -8)]


def end_card(c, t):
    u = seg(t, END0, END0 + 0.25, back)
    c.drawRect(skia.Rect.MakeXYWH(0, 0, W, Hh), fill('#000000', 0.35 * clamp((t - END0) / 0.25)))
    c.save()
    c.translate(W / 2, 760)
    c.scale(u, u)
    S.text(c, 'I WOKE UP AS', 0, -60, 100, '#ffffff', outline=18)
    S.text(c, 'MY LITTLE SISTER', 0, 90, 104, '#b06cff', outline=20)
    c.restore()
    for i in range(18):
        x = (i * 137 + (t - END0) * (60 + i * 7)) % W
        y = (1900 - ((t - END0) * (220 + i * 23) + i * 97) % 1900)
        S.sparkle(c, x, y, 14 + (i % 4) * 6, ('#ffd23f', '#ffffff', '#b06cff')[i % 3], 0.9)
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


SHOTS.sort(key=lambda s: s[0])
