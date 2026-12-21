"""I WOKE UP AS MY TEACHER (28 Dec) - thirty kids and one coffee, "is this on the test?", the bathroom chain
reaction, THE teacher voice, a night of grading and the paper that says "I don't know, but I love you"; payoff: the
hero thanks his real teacher. Editing standard of the Dad episode, per-episode punch words."""
import json
import math
import sys

sys.path[:0] = ['/home/claude/stick', '/home/claude/stick/phone', '/home/claude/stick/hero', '/home/claude/stick/ghost',
                '/home/claude/stick/mom', '/home/claude/stick/teacher']
import skia  # noqa: E402

import ep as E1  # noqa: E402
import gw_kit as GW  # noqa: E402
import hero_kit as H  # noqa: E402
import kit as K  # noqa: E402
import life as L  # noqa: E402
import mom_kit as M  # noqa: E402
import phone_kit as PK  # noqa: E402
import stick as S  # noqa: E402
from stick import Cam, back, clamp, eout, fill, io, lerp, seg  # noqa: E402

VO = '/home/claude/stick/teacher/vo/'
WD = json.load(open(VO + 'words_final.json'))
META = json.load(open(VO + 'meta.json'))
TOTAL = META['total']
FREEZE0, FREEZE1 = META['freeze0'], META['freeze1']
REPLAY0, REPLAY1 = META['replay0'], META['replay1']
END0 = META['end0']
W, Hh = S.W, S.H
G = 1560
VOICE = L.Voice(VO + 'voice_final.wav', WD, '/home/claude/stick/teacher/script/teacher_tagged.txt')
TCH = dict(hair='girl', hair_col='#6b3a1e', top='#a9d6ff', pants='#86aee8')        # hero as the teacher
REAL = dict(hair='girl', hair_col='#6b3a1e', top='#ff8a3a', pants='#3f5a8a')       # the real teacher
KIDS = [dict(hair='boy', hair_col='#c0602a', top='#ff8a3a', pants='#2e3a59'),
        dict(hair='pony', hair_col='#7a3b1d', dress='#b06cff'),
        dict(hair='boy', hair_col='#141418', top='#2fbf71', pants='#3f5a8a'),
        dict(hair='girl', hair_col='#e0b040', dress='#ff8fb8'),
        dict(hair='boy', hair_col='#8a5a2b', top='#ffd23f', pants='#2e3a59'),
        dict(hair='bun', hair_col='#141418', dress='#5ad1ff')]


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


def tag(c, k, txt, t, t0, y=1560, col='#ffffff', bg='#141418', size=66, rot=-3.0):
    if t < t0 or IN_REPLAY[0]:
        return
    screen(c, k, lambda cc: label(cc, txt, W / 2, y, size, col, bg, rot, seg(t, t0, t0 + 0.16, back)))


def person(c, t, style, x, s=1.0, ground=G, who=None, seed=0.0, shadow=True, **kw):
    pose = L.alive(t, seed)
    if who and VOICE.talking(who, t):
        pose.update(L.talk(t, VOICE.level(t), seed))
    pose.update(kw)
    return M.person(c, t, style, x, s, ground, shadow, **pose)


def teacher(c, t, x, s=1.0, ground=G, talk_now=False, facing=0.0, **kw):
    pose = L.alive(t, 1.0)
    if talk_now:
        pose.update(L.talk(t, VOICE.level(t), 1.0))
    pose.update(kw)
    p, j = M.person(c, t, TCH, x, s, ground, True, facing=facing, **pose)
    L.glasses(c, j, s, facing)
    return p, j


def room(c, t, board=('', '')):
    PK.classroom(c, t, board=board)
    L.glow(c, 540, 500, 700, '#fff3d0', 0.25)


def kid_at_desk(c, t, x, k, s=0.8, expr='happy', seed=0.0, **kw):
    pose = dict(torso=1.5 * math.sin(t * 1.4 + seed), head=4 * math.sin(t * 1.9 + seed))
    pose.update(kw)
    p = PK.seated(KIDS[k % len(KIDS)], x, 1390, s, expr=expr, facing=0.0, **pose)
    S.figure(c, p, t, E1.joints_of(p))
    S.rrect(c, x - 110, 1400, 220, 30, 8, '#c98a5a', 6)
    S.line(c, x - 90, 1430, x - 90, G, 10, '#8a5528')
    S.line(c, x + 90, 1430, x + 90, G, 10, '#8a5528')


def paper(c, x, y, w, h, lines, rot=0.0, size=52, ink='#2a4bd8'):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    S.rrect(c, -w / 2, -h / 2, w, h, 10, '#fffdf4', 7)
    for k in range(int(h / 70)):
        S.line(c, -w / 2 + 24, -h / 2 + 80 + k * 70, w / 2 - 24, -h / 2 + 80 + k * 70, 3, '#bfd6ff')
    for i, (ln, col) in enumerate(lines):
        S.text(c, ln, -w / 2 + 40, -h / 2 + 66 + i * 80, size, col or ink, outline=0, align='left')
    c.restore()


# ===================================================================== 1. HOOK: the hero as the teacher, at the board
T_KIDS = ws(9) - 0.08


@shot(0.0, T_KIDS)
def s_hook(c, t):
    if t < ws(5) - 0.05:
        k = Cam([(0.0, dict(zoom=2.7, cx=600, cy=1060)), (ws(5), dict(zoom=3.0, cx=600, cy=1050), 'io')],
                [(0.02, 14, 0.35)]).apply(c, t)
    else:
        k = Cam([(ws(5), dict(zoom=1.35, cx=560, cy=1150)), (T_KIDS, dict(zoom=1.5, cx=560, cy=1130), 'io')],
                [(ws(5), 10, 0.3)]).apply(c, t)
    room(c, t, ('MY NAME:', 'MS. ???'))
    teacher(c, t, 600, 1.0, expr='shock' if t < ws(5) + 0.4 else 'happy', facing=-0.1, eye_pop=seg(t, 0.3, 0.45),
            hr=(720, 1000), hr_w=1.0)
    S.line(c, 715, 1000, 735, 970, 10, '#ffffff')
    E1.poof(c, 600, 1100, 240, seg(t, 0.0, 0.45), '#bfe6ff')
    if t < ws(8) - 0.1:
        tag(c, k, 'TEACHER FOR A DAY', t, -0.2, 470, '#ffd23f', '#2a4bd8', 86, -4)


sfx(0.0, 'poof_big', -6)
sfx(0.02, 'school_bell', -12)
sfx(ws(5), 'bass_hit', -8)
IMPACTS.append(ws(5) + 0.02)


# ===================================================================== 2. Thirty kids. One coffee. "Open your books." Nobody.
T_BOOKS = ws(13) - 0.08


@shot(T_KIDS, T_BOOKS)
def s_kids(c, t):
    k = Cam([(T_KIDS, dict(zoom=1.0, cx=540, cy=1100)), (ws(11), dict(zoom=1.05, cx=540, cy=1100), 'io'),
             (T_BOOKS, dict(zoom=2.6, cx=880, cy=1080), 'eout')], [(ws(11), 8, 0.25)]).apply(c, t)
    room(c, t)
    for i, x in enumerate((-60, 180, 420, 660)):
        kid_at_desk(c, t, x, i, 0.75, ('excited', 'grin', 'scream', 'happy')[i], i, y=-abs(math.sin(t * 7 + i)) * 20)
    for i in range(4):
        u = ((t * 0.8 + i * 0.27) % 1.0)
        c.save()
        c.translate(lerp(-100, 1100, u), 820 + 120 * math.sin(u * 6 + i))
        c.rotate(-10 + 20 * math.sin(u * 4))
        S.shape(c, [(-50, 0), (50, -10), (-20, 20)], '#ffffff', 5)
        c.restore()
    teacher(c, t, 900, 1.0, expr='worried', facing=-0.5, hr=(840, 1080), hr_w=1.0)
    M.mug(c, 845, 1090, 0.55, 1.0, t, '#2a4bd8', 'A+')
    screen(c, k, lambda cc: label(cc, '30 KIDS  vs  1 COFFEE', W / 2, 1560, 60, '#ffffff', '#2a4bd8', -3))


sfx(T_KIDS, 'crowd', -12)

T_TEST = ws(22) - 0.08


@shot(T_BOOKS, T_TEST)
def s_books(c, t):
    k = Cam([(T_BOOKS, dict(zoom=1.3, cx=380, cy=1200)), (T_TEST, dict(zoom=1.45, cx=360, cy=1210), 'io')],
            [(ws(18), 8, 0.25)]).apply(c, t)
    room(c, t, ('OPEN YOUR', 'BOOKS!'))
    acts = (dict(expr='sleep', head=-20), dict(expr='grin', ar1=-120, ar2=-140), dict(expr='focus', ar1=60, ar2=90),
            dict(expr='happy', al1=-150, al2=-160))
    for i, x in enumerate((-60, 180, 420, 660)):
        kid_at_desk(c, t, x, i, 0.75, seed=i, **acts[i])
    if t >= ws(18):
        E1.zzz(c, -20, 1100, t)
    teacher(c, t, 880, 1.0, expr='happy' if t < ws(18) else 'deadpan', facing=-0.5, talk_now=t < we(17),
            al1=-60, al2=-80)
    tag(c, k, '0 BOOKS OPEN', t, ws(19), 1560, '#ffffff', '#ff2d55', 66)


sfx(ws(18), 'wah_wah', -10)


# ===================================================================== 3. "Is this on the test?" "Everything is on the test."
T_EVERY = ws(27) - 0.08


@shot(T_TEST, T_EVERY)
def s_test(c, t):
    k = Cam([(T_TEST, dict(zoom=2.4, cx=420, cy=1150)), (T_EVERY, dict(zoom=2.6, cx=420, cy=1140), 'io')]).apply(c, t)
    room(c, t)
    kid_at_desk(c, t, 420, 4, 0.85, 'focus', 2.0, ar1=-160, ar2=-170,
                **(L.talk(t, VOICE.level(t), 2.0, 'l') if VOICE.talking('boy', t) else {}))


T_BATH = ws(32) - 0.08


@shot(T_EVERY, T_BATH)
def s_every(c, t):
    k = Cam([(T_EVERY, dict(zoom=1.3, cx=640, cy=1100)), (T_BATH, dict(zoom=1.45, cx=640, cy=1080), 'io')],
            [(ws(27), 8, 0.25)]).apply(c, t)
    room(c, t, ('', ''))
    teacher(c, t, 840, 1.0, expr='smug', facing=-0.4, talk_now=True, hl=(560, 780), hl_w=1.0)
    u = seg(t, ws(27), ws(31))
    txt = 'EVERYTHING'[:int(10 * u)]
    S.text(c, txt, 300, 700, 90, '#ffffff', outline=0, align='left')
    tag(c, k, 'EVERYTHING.', t, ws(27), 1560, '#ffffff', '#141418', 76)


for i in range(5):
    sfx(ws(27) + i * 0.2, 'key_tap', -12)


# ===================================================================== 4. "Can I go to the bathroom?" -> the whole class (replay)
T_WHOLE = ws(38) - 0.08


@shot(T_BATH, T_WHOLE)
def s_bath(c, t):
    k = Cam([(T_BATH, dict(zoom=2.4, cx=180, cy=1150)), (T_WHOLE, dict(zoom=2.6, cx=180, cy=1140), 'io')]).apply(c, t)
    room(c, t)
    kid_at_desk(c, t, 180, 1, 0.85, 'worried', 1.0, al1=-160, al2=-170, tremble=0.6,
                **(L.talk(t, VOICE.level(t), 1.0) if VOICE.talking('girl', t) else {}))


RUSH = ws(42)
LAND_T = RUSH
REP_T0, REP_T1, REP_RATE = RUSH - 0.3, RUSH + 0.8, 0.85


@shot(T_WHOLE, REPLAY0)
def s_whole(c, t):
    k = Cam([(T_WHOLE, dict(zoom=1.0, cx=540, cy=1100)), (RUSH, dict(zoom=1.05, cx=560, cy=1100), 'io'),
             (REPLAY0, dict(zoom=1.15, cx=640, cy=1120), 'io')], [(RUSH, 14, 0.4)]).apply(c, t)
    room(c, t)
    S.rrect(c, 1060, 760, 320, 800, 10, '#8a5a2b', 8)
    run = seg(t, RUSH, RUSH + 1.4)
    for i, x in enumerate((-60, 180, 420, 660)):
        if t < RUSH:
            kid_at_desk(c, t, x, i, 0.75, 'worried', i, al1=-160, al2=-170)
        else:
            xx = lerp(x, 1250, run) - i * 60
            S.rrect(c, x - 110, 1400, 220, 30, 8, '#c98a5a', 6)
            person(c, t, KIDS[i], xx, 0.75, G, expr='panic', facing=0.7, run_amp=1.0, **S.run_angles(t * 2.6 + i))
    teacher(c, t, 880 if t < RUSH else 500, 1.0, expr='shock' if t >= RUSH else 'deadpan', facing=-0.3)
    tag(c, k, 'BATHROOM: 30', t, RUSH, 1560, '#ffffff', '#ff2d55', 66)


sfx(RUSH, 'stampede', -6)
IMPACTS.append(RUSH + 0.02)


def replay_overlay(c, ts):
    if ts >= RUSH:
        K.sticker(c, 'skull', 860, 700, 110 * seg(ts, RUSH, RUSH + 0.12, back), 10)
        label(c, 'ALL. THIRTY.', W / 2, 1560, 84, '#ffffff', '#ff2d55', -4, seg(ts, RUSH, RUSH + 0.1, back))


# ===================================================================== 5. The teacher voice. "EXCUSE ME!" (freeze). Silence, even the hallway.
T_YELL = ws(51) - 0.06


@shot(REPLAY1, T_YELL)
def s_charge(c, t):
    k = Cam([(REPLAY1, dict(zoom=1.6, cx=540, cy=1080)), (T_YELL, dict(zoom=2.6, cx=540, cy=1000), 'qin')]
            if False else [(REPLAY1, dict(zoom=1.6, cx=540, cy=1080)), (T_YELL, dict(zoom=2.6, cx=540, cy=1000), 'io')]
            ).apply(c, t)
    room(c, t)
    u = seg(t, REPLAY1, T_YELL)
    L.glow(c, 540, 1000, 200 + 300 * u, '#ff4d4d', 0.5 * u)
    teacher(c, t, 540, 1.0, expr='determined', facing=0.0, torso=-4 * u, head=-6 * u, al1=-40, ar1=40,
            tremble=u)
    for i in range(8):
        a = i * 0.785 + t * 3
        S.line(c, 540 + math.cos(a) * (500 - 200 * u), 1000 + math.sin(a) * (500 - 200 * u),
               540 + math.cos(a) * (560 - 200 * u), 1000 + math.sin(a) * (560 - 200 * u), 8, '#ffd23f')
    tag(c, k, 'TEACHER VOICE: LOADING', t, ws(47), 1560, '#ffffff', '#ff2d55', 56)


sfx(REPLAY1 + 0.1, 'charge', -8)


@shot(T_YELL, FREEZE0 + 0.001)
def s_yell(c, t):
    k = Cam([(T_YELL, dict(zoom=1.0, cx=540, cy=1050)), (FREEZE0, dict(zoom=1.08, cx=540, cy=1050), 'eout')],
            [(T_YELL + 0.03, 30, 0.6)]).apply(c, t)
    room(c, t)
    for i, x in enumerate((-60, 180, 420, 660, 900)):
        person(c, t, KIDS[i % 6], x + 60, 0.75, G, expr='shock', facing=0.0, eye_pop=1.0, al1=-120, ar1=120,
               shadow=False, **(dict(walk_amp=0) if False else {}))
    teacher(c, t, 540, 1.15, expr='scream', facing=0.0, talk_now=True, al1=-80, ar1=80)
    for i in range(3):
        u = (t - T_YELL) * 2.5 - i * 0.3
        if 0 < u < 1:
            c.drawCircle(540, 900, 150 + 700 * u, S.stroke('#ff2d55', 18 * (1 - u), 1 - u))


FREEZE_FOCUS = (540, 950)
FREEZE_LABEL = 'THE TEACHER VOICE.'
sfx(T_YELL, 'bass_hit', -3)
IMPACTS.append(T_YELL + 0.02)

T_NIGHT = ws(59) - 0.08


@shot(FREEZE1, T_NIGHT)
def s_hall(c, t):
    k = Cam([(FREEZE1, dict(zoom=1.2, cx=540, cy=1120)), (T_NIGHT, dict(zoom=1.35, cx=540, cy=1120), 'io')]
            ).apply(c, t)
    PK.hallway(c, t)
    for i, x in enumerate((120, 380, 640, 900)):
        person(c, t, KIDS[(i + 2) % 6], x, 0.8, G, expr='shock', facing=0.3, eye_pop=0.5, al1=-60, ar1=60,
               shadow=True)
    S.icon(c, '!', 540, 800, 1.0 * seg(t, ws(54), ws(54) + 0.2, back), t)
    tag(c, k, 'SILENCE.', t, FREEZE1 + 0.1, 1560, '#ffffff', '#141418', 84)


sfx(FREEZE1 + 0.05, 'cricket', -12)


# ===================================================================== 6. Night: 100 papers. "I don't know, but I love you." One point.
T_PAPER = ws(66) - 0.08


@shot(T_NIGHT, T_PAPER)
def s_night(c, t):
    k = Cam([(T_NIGHT, dict(zoom=1.4, cx=540, cy=1200)), (T_PAPER, dict(zoom=1.6, cx=540, cy=1180), 'io')]
            ).apply(c, t)
    PK.room(c, '#4a5aa8', '#3a4a90', '#6a5a5a')
    L.glow(c, 760, 1080, 420, '#ffe08a', 0.55)
    S.rrect(c, 120, 1250, 840, 34, 10, '#c98a5a', 7)
    n = int(100 * seg(t, ws(62), ws(65) + 0.3))
    for i in range(min(14, 14 - n // 8)):
        S.rrect(c, 260, 1240 - i * 14, 220, 16, 3, '#fffdf4', 3)
    p = PK.seated(TCH, 600, 1330, 1.0, expr='dead' if n > 60 else 'focus', facing=0.0, hr=(700, 1230), hr_w=1.0,
                  sweat=n / 100)
    j = E1.joints_of(p)
    S.figure(c, p, t, j)
    L.glasses(c, j, 1.0, 0.0)
    S.line(c, 700, 1230, 740, 1190, 8, '#e3262f')
    M.mug(c, 860, 1230, 0.7, 1.0, t, '#2a4bd8', 'A+')
    screen(c, k, lambda cc: H.timer_label(cc, '%d / 100' % n, W / 2, 1560, 1.0, '#ff2d55'))


for i in range(6):
    sfx(ws(62) + i * 0.25, 'key_tap', -14)

T_POINT = ws(76) - 0.08


@shot(T_PAPER, T_POINT)
def s_paper(c, t):
    k = Cam([(T_PAPER, dict(zoom=1.0, cx=540, cy=1000)), (T_POINT, dict(zoom=1.15, cx=540, cy=1040), 'io')]
            ).apply(c, t)
    PK.grad(c, -600, -600, 2300, 3200, '#ffe9c8', '#ffd2a8')
    L.glow(c, 540, 1000, 600, '#fff3d0', 0.5)
    lines = [('Q3: What is 7 x 8?', '#141418')]
    if t >= ws(69):
        lines.append(("I don't know,", '#2a4bd8'))
    if t >= ws(72):
        lines.append(('but I love you', '#2a4bd8'))
    paper(c, 540, 1040, 860, 700, lines, -2, 58)
    if t >= ws(74):
        S.heart(c, 820, 1210, 50 * seg(t, ws(74), ws(74) + 0.2, back))


sfx(ws(74), 'aww', -6)


T_MORN = ws(81) - 0.08


@shot(T_POINT, T_MORN)
def s_point(c, t):
    k = Cam([(T_POINT, dict(zoom=1.15, cx=540, cy=1040)), (T_MORN, dict(zoom=1.25, cx=540, cy=1040), 'io')],
            [(ws(80), 8, 0.25)]).apply(c, t)
    PK.grad(c, -600, -600, 2300, 3200, '#ffe9c8', '#ffd2a8')
    L.glow(c, 540, 1000, 600, '#fff3d0', 0.5)
    paper(c, 540, 1040, 860, 700, [('Q3: What is 7 x 8?', '#141418'), ("I don't know,", '#2a4bd8'),
                                   ('but I love you', '#2a4bd8')], -2, 58)
    S.heart(c, 820, 1210, 50)
    if t >= ws(80):
        u = seg(t, ws(80), ws(80) + 0.2, back)
        c.save()
        c.translate(820, 830)
        c.rotate(-12)
        c.scale(u, u)
        S.text(c, '+1', 0, 0, 150, '#e3262f', outline=0)
        c.restore()
        c.drawCircle(820, 790, 120 * u, S.stroke('#e3262f', 10))


sfx(ws(80), 'ding', -6)
IMPACTS.append(ws(80) + 0.02)


# ===================================================================== 7. Next morning: me again. "Thank you." "Best thing I've heard all year."
POOF_T = ws(84)
T_REAL = ws(94) - 0.08


@shot(T_MORN, T_REAL)
def s_morning(c, t):
    k = Cam([(T_MORN, dict(zoom=1.3, cx=560, cy=1150)), (T_REAL, dict(zoom=1.5, cx=600, cy=1130), 'io')],
            [(POOF_T, 8, 0.3)]).apply(c, t)
    room(c, t, ('GOOD', 'MORNING!'))
    L.sunbeams(c, 1100, 300, t, 4, 1600, '#fff3c0', 0.14, 26)
    if t < POOF_T:
        teacher(c, t, 380, 1.0, expr='sleep', facing=0.4)
    else:
        walk = seg(t, POOF_T + 0.4, ws(89))
        x = lerp(380, 560, walk)
        p, j = person(c, t, M.BOY, x, 0.9, G, who='kid', expr='happy', facing=0.6, hr=(x + 90, 1250), hr_w=1.0)
        c.drawCircle(x + 100, 1240, 34, fill('#e3262f'))
        c.drawCircle(x + 100, 1240, 34, S.stroke(S.INK, 6))
        S.line(c, x + 100, 1206, x + 108, 1184, 6, '#8a5a2b')
    E1.poof(c, 380, 1150, 260, seg(t, POOF_T, POOF_T + 0.5), '#bfe6ff')
    p, j = person(c, t, REAL, 860, 1.0, G, expr='happy', facing=-0.5)
    L.glasses(c, j, 1.0, -0.5)
    if t >= ws(92):
        tag(c, k, 'THANK YOU.', t, ws(92), 1560, '#ffffff', '#2fbf71', 76)


sfx(POOF_T, 'poof_big', -4)


@shot(T_REAL, END0 + 0.01)
def s_real(c, t):
    k = Cam([(T_REAL, dict(zoom=2.4, cx=860, cy=1060)), (ws(102), dict(zoom=2.6, cx=860, cy=1050), 'io'),
             (ws(102) + 0.01, dict(zoom=1.4, cx=700, cy=1150)), (END0, dict(zoom=1.5, cx=700, cy=1140), 'io')]
            ).apply(c, t)
    room(c, t, ('GOOD', 'MORNING!'))
    L.sunbeams(c, 1100, 300, t, 4, 1600, '#fff3c0', 0.14, 26)
    person(c, t, M.BOY, 560, 0.9, G, expr='happy', facing=0.6)
    p, j = person(c, t, REAL, 860, 1.0, G, who='real', expr='love', facing=-0.4, tears=1.0, hl=(800, 1150),
                  hl_w=1.0)
    L.glasses(c, j, 1.0, -0.4)
    for i in range(4):
        u = ((t - T_REAL) * 0.7 + i * 0.25) % 1.0
        S.heart(c, 760 + math.sin(i * 2 + t) * 160, 1000 - 400 * u, 22)
    tag(c, k, 'SEND THIS TO YOUR FAVORITE TEACHER', t, ws(102), 1560, '#ffffff', '#ff2d55', 46, -3)


sfx(T_REAL + 0.1, 'aww', -8)
STICKERS += [(ws(102), END0, 'heart', 860, 660, 110, 10),
             (ws(18) + 0.2, T_TEST, 'skull', 860, 660, 100, 8)]


def end_card(c, t):
    u = seg(t, END0, END0 + 0.25, back)
    c.drawRect(skia.Rect.MakeXYWH(0, 0, W, Hh), fill('#000000', 0.35 * clamp((t - END0) / 0.25)))
    c.save()
    c.translate(W / 2, 760)
    c.scale(u, u)
    S.text(c, 'I WOKE UP AS', 0, -60, 100, '#ffffff', outline=18)
    S.text(c, 'MY TEACHER', 0, 100, 130, '#8fe0ff', outline=22)
    c.restore()
    for i in range(18):
        x = (i * 137 + (t - END0) * (60 + i * 7)) % W
        y = (1900 - ((t - END0) * (220 + i * 23) + i * 97) % 1900)
        S.sparkle(c, x, y, 14 + (i % 4) * 6, ('#ffd23f', '#ffffff', '#8fe0ff')[i % 3], 0.9)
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
