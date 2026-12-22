"""I WOKE UP AS SANTA (v6, 24 Dec) - Christmas Eve told through what every family lives: the "Dear Santa" letters
(the week's trend), some assembly required, cookies at every house, the kid who's still awake (Santa pretends to be a
lamp), and the payoff: Mom's wish, eight hours of sleep, under the tree. Editing standard of the Dad episode."""
import json
import math
import sys

sys.path[:0] = ['/home/claude/stick', '/home/claude/stick/phone', '/home/claude/stick/hero', '/home/claude/stick/ghost',
                '/home/claude/stick/mom', '/home/claude/stick/santa']
import skia  # noqa: E402

import ep as E1  # noqa: E402
import hero_kit as H  # noqa: E402
import kit as K  # noqa: E402
import life as L  # noqa: E402
import mom_kit as M  # noqa: E402
import phone_kit as PK  # noqa: E402
import santa_kit as SK  # noqa: E402
import santa_sets as SS  # noqa: E402
import stick as S  # noqa: E402
from stick import Cam, back, clamp, eout, fill, io, lerp, seg  # noqa: E402

VO = '/home/claude/stick/santa/vo/'
WD = json.load(open(VO + 'words_final.json'))
META = json.load(open(VO + 'meta.json'))
TOTAL = META['total']
FREEZE0, FREEZE1 = META['freeze0'], META['freeze1']
REPLAY0, REPLAY1 = META['replay0'], META['replay1']
END0 = META['end0']
W, Hh = S.W, S.H
G = 1560
VOICE = L.Voice(VO + 'voice_final.wav', WD, '/home/claude/stick/santa/script/santa_v6.txt')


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


def santa(c, t, x, ground=G, s=1.0, belly=1.0, expr='happy', facing=0.0, talk_now=False, **kw):
    pose = dict(torso=1.4 * math.sin(t * 1.4), head=3 * math.sin(t * 1.9))
    if talk_now:
        pose.update(L.talk(t, VOICE.level(t), 1.0))
    pose.update(kw)
    return SK.santa(c, t, x, ground, s, belly, expr, facing, **pose)


def paper(c, x, y, w, h, lines, t, u=1.0, rot=-3, col='#fffdf4', ink='#2a4bd8', stains=0, size=58):
    """A handwritten letter (lines appear as they are read: u = 0..1)."""
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    S.rrect(c, -w / 2, -h / 2, w, h, 14, col, 8)
    for k in range(int(h / 70)):
        S.line(c, -w / 2 + 30, -h / 2 + 90 + k * 70, w / 2 - 30, -h / 2 + 90 + k * 70, 3, '#bfd6ff')
    for s_ in range(stains):
        c.drawCircle(-w / 4 + s_ * 130, h / 4 - s_ * 60, 70, S.stroke('#b0763a', 10, 0.35))
    n = len(lines)
    for i, ln in enumerate(lines):
        a = clamp(u * n - i)
        if a <= 0:
            continue
        S.text(c, ln, -w / 2 + 50, -h / 2 + 76 + i * 92, size, ink, outline=0, align='left', alpha=a)
    c.restore()


def desk_scene(c, t):
    SS.office(c, t)
    L.glow(c, 540, 700, 700, '#ffe2a8', 0.35)


# ===================================================================== 1. HOOK: Santa, Christmas Eve
T_LETTERS = ws(11) - 0.08
LOOK = ws(4)



def letter_rain(c, t, x, ground, t0, t1, sc=1.0):
    """Hook gag (LESSONS rule 3, 23 Dec): from t0 letters pour down on Santa and pile up to his chest by t1."""
    if t < t0:
        return
    n = 46
    for i in range(n):
        land = t0 + (t1 - t0) * i / n
        a = i * 2.39
        px = x + math.cos(a) * (40 + (i % 9) * 26) * sc
        py = ground - (8 + (i // 3) * 26) * sc + 10 * math.sin(a)
        if t < land - 0.35:
            continue
        u = seg(t, land - 0.35, land)
        ey = py - (1 - u) * (1700 * sc)
        if u < 1 and abs(px - x) < 200 * sc and ground - 900 * sc < ey < ground - 300 * sc:
            px = x + (165 * sc if px >= x else -165 * sc) + (px - x) * 0.25   # never fly across his face
        ang = (1 - u) * (90 if i % 2 else -90) + (i % 5 - 2) * 9
        c.save()
        c.translate(px, ey)
        c.rotate(ang)
        S.rrect(c, -70 * sc, -45 * sc, 140 * sc, 90 * sc, 8 * sc, '#fffdf4', 5)
        S.shape(c, [(-70 * sc, -45 * sc), (0, 5 * sc), (70 * sc, -45 * sc)], '#fffdf4', 4)
        if i % 4 == 0:
            c.drawCircle(0, 8 * sc, 9 * sc, fill('#e3262f'))
        c.restore()


@shot(0.0, T_LETTERS)
def s_hook(c, t):
    if t < ws(8) - 0.05:
        k = Cam([(0.0, dict(zoom=2.6, cx=540, cy=1090)), (ws(8), dict(zoom=2.9, cx=540, cy=1080), 'io')],
                [(0.02, 14, 0.35), (LOOK, 8, 0.3)]).apply(c, t)
    else:
        k = Cam([(ws(8), dict(zoom=1.7, cx=540, cy=1250)), (T_LETTERS, dict(zoom=1.85, cx=540, cy=1240), 'io')],
                [(ws(9), 10, 0.3)]).apply(c, t)
    SS.night(c, t, moon=(700, 850), moon_r=120)      # owner 23 Dec: not one flat blue - moon + lights in the close-up
    SS.rooftops(c, t, 1900, 0.8)
    SS.string_lights(c, t, 250, 760, 830, 760, sag=70, n=11)
    SS.snowfall(c, t)
    santa(c, t, 540, G + 60, 1.0, 1.0 + 0.15 * seg(t, LOOK, LOOK + 0.3, back), 'shock' if t < LOOK + 0.4 else 'excited',
          0.0, eye_pop=seg(t, 0.3, 0.45))
    E1.poof(c, 540, 1660, 300, seg(t, 0.0, 0.3), '#ffffff')          # behind/below him: face clear at frame 0
    letter_rain(c, t, 540, G + 60, 0.75, 3.9)
    if t < ws(8) - 0.1:
        tag(c, k, '1 NIGHT. 1,000,000 LETTERS', t, -0.2, 470, '#ffd23f', '#e3262f', 70, -4)


sfx(0.0, 'poof_big', -5)
sfx(0.02, 'jingle', -8)
sfx(ws(9), 'bass_hit', -8)
IMPACTS.append(ws(9) + 0.02)
for _i in range(9):
    sfx(0.75 + _i * 0.35, 'whoosh', -16)


# ===================================================================== 2. First, the letters. Three "Dear Santa" letters.
T_L1 = ws(14) - 0.08


@shot(T_LETTERS, T_L1)
def s_letters(c, t):
    k = Cam([(T_LETTERS, dict(zoom=1.5, cx=640, cy=1250)), (T_L1, dict(zoom=1.7, cx=640, cy=1230), 'io')]
            ).apply(c, t)
    desk_scene(c, t)
    n = int(40 * seg(t, T_LETTERS - 0.6, T_L1 - 0.4))
    for i in range(n):
        a = i * 2.4
        ex, ey = 540 + math.cos(a) * (60 + i * 9), 1450 - i * 18 + 20 * math.sin(a)
        S.rrect(c, ex - 70, ey - 45, 140, 90, 8, '#fffdf4', 5)
        S.shape(c, [(ex - 70, ey - 45), (ex, ey + 5), (ex + 70, ey - 45)], '#fffdf4', 4)
    santa(c, t, 840, G, 1.0, expr='shock', facing=-0.5)
    tag(c, k, '1,000,000 LETTERS', t, ws(12), 1560, '#ffffff', '#e3262f', 60)


sfx(T_LETTERS, 'whoosh_up', -10)

T_L2 = ws(26) - 0.08
T_L3 = ws(36) - 0.08
T_WORK = ws(45) - 0.08


@shot(T_L1, T_L2)
def s_letter1(c, t):
    k = Cam([(T_L1, dict(zoom=1.0, cx=540, cy=960)), (T_L2, dict(zoom=1.1, cx=540, cy=1000), 'io')],
            [(ws(22), 6, 0.2), (ws(25), 10, 0.3)]).apply(c, t)
    PK.bokeh_bg(c, t, '#5ad1ff', '#7b5cff')
    lines = ['Dear Santa,', 'I want a PHONE.', 'And a PUPPY.', 'And a DRONE.']
    u = (sum(1 for i in (14, 18, 21, 24) if t >= ws(i)) - 0.02) / 4
    grow = 0.0
    paper(c, 540, 1120, 900, 820, lines, t, u, -3, size=84)
    for i, (i0, kind) in enumerate(((19, 'phone'), (22, 'paw'), (25, 'drone'))):
        if t >= ws(i0):
            x, y = 850, 1000 + i * 110 + 160 * grow
            S.sparkle(c, x, y, 26 * seg(t, ws(i0), ws(i0) + 0.2, back), '#ffd23f')


for i in (19, 22, 25):
    sfx(ws(i), 'pop', -8)


@shot(T_L2, T_L3)
def s_letter2(c, t):
    k = Cam([(T_L2, dict(zoom=1.0, cx=540, cy=960)), (T_L3, dict(zoom=1.12, cx=540, cy=980), 'io')],
            [(ws(32), 12, 0.3)]).apply(c, t)
    PK.bokeh_bg(c, t, '#ff8fb8', '#b06cff')
    lines = ['Dear Santa,', 'my brother', 'was BAD.', 'Give me HIS', 'presents.']
    u = (sum(1 for i in (26, 28, 30, 32, 35) if t >= ws(i)) - 0.02) / 5
    paper(c, 540, 1140, 900, 900, lines, t, u, 3, '#fff4fa', '#d0206a', size=84)
    if t >= ws(32):
        K.sticker(c, 'laugh', 880, 1420, 100 * seg(t, ws(32), ws(32) + 0.15, back), 10)


sfx(ws(32), 'boing', -8)
IMPACTS.append(ws(32) + 0.02)


@shot(T_L3, T_WORK)
def s_letter3(c, t):
    k = Cam([(T_L3, dict(zoom=1.0, cx=540, cy=960)), (T_WORK, dict(zoom=1.18, cx=540, cy=1000), 'io')]).apply(c, t)
    PK.grad(c, -600, -600, 2300, 3200, '#ffe9c8', '#ffc98a')
    L.glow(c, 540, 900, 700, '#fff3d0', 0.5)
    lines = ['Dear Santa,', 'I just want', '8 HOURS', 'of SLEEP.', '- Mom']
    u = (sum(1 for i in (36, 38, 41, 43, 44) if t >= ws(i)) - 0.02) / 5
    paper(c, 540, 1140, 900, 900, lines, t, u, -2, '#fffaf0', '#7a3b1d', stains=2, size=84)
    if t >= ws(44):
        S.heart(c, 860, 1440, 60 * seg(t, ws(44), ws(44) + 0.2, back))


sfx(ws(41), 'chime', -9)


# ===================================================================== 3. So I got to work: sleigh over the rooftops
T_ASSEMBLY = ws(50) - 0.08


@shot(T_WORK, T_ASSEMBLY)
def s_work(c, t):
    k = Cam([(T_WORK, dict(zoom=1.0, cx=540, cy=1000)), (T_ASSEMBLY, dict(zoom=1.1, cx=540, cy=980), 'io')],
            [(ws(48), 10, 0.3)]).apply(c, t)
    SS.night(c, t)
    SS.rooftops(c, t, 1900, 0.8)
    u = seg(t, T_WORK, T_ASSEMBLY)
    SK.sleigh(c, lerp(-300, 1300, u), lerp(1300, 600, u), 1.0, t, 1)
    SS.snowfall(c, t)
    tag(c, k, 'LET\'S GO!', t, ws(48), 1560, '#ffffff', '#e3262f', 76)


sfx(T_WORK, 'jingle', -6)
sfx(T_WORK + 0.2, 'whoosh_up', -8)


# ===================================================================== 4. Some assembly required. 400 pieces. One screw left over. (replay)
SCREW = ws(57)
LAND_T = SCREW
REP_T0, REP_T1, REP_RATE = SCREW - 0.4, SCREW + 0.7, 0.85


def night_room(c, t):
    SS.living_room(c, t, G, False, 850, False)
    L.glow(c, 850, 1000, 500, '#ffe08a', 0.35)


@shot(T_ASSEMBLY, REPLAY0)
def s_assembly(c, t):
    built = t >= ws(56) - 0.1
    k = Cam([(T_ASSEMBLY, dict(zoom=1.5, cx=520, cy=1260)), (ws(56), dict(zoom=1.6, cx=520, cy=1250), 'io'),
             (SCREW + 0.1, dict(zoom=2.6, cx=360, cy=1180), 'eout'), (REPLAY0, dict(zoom=2.7, cx=360, cy=1170))],
            [(ws(53), 8, 0.2), (SCREW + 0.1, 12, 0.35)]).apply(c, t)
    night_room(c, t)
    if not built:
        for i in range(int(30 * seg(t, T_ASSEMBLY, ws(55)))):
            a = i * 2.39
            x, y = 520 + math.cos(a) * (80 + i * 11), 1480 + math.sin(a) * 50
            S.rrect(c, x - 18, y - 10, 36 + (i % 3) * 14, 20, 6, ('#ff4d4d', '#5ad1ff', '#ffd23f', '#c0c6d0')[i % 4], 4)
        paper(c, 760, 1350, 300, 380, ['400', 'PIECES'], t, 1.0 if t > ws(53) else 0.0, 8, size=60)
        santa(c, t, 300, G, 1.0, expr='strain' if t < ws(53) else 'dizzy', facing=0.4, sweat=1.0)
    else:
        # the finished bike
        for x in (480, 760):
            c.drawCircle(x, 1450, 90, S.stroke(S.INK, 12))
        S.shape(c, [(480, 1450), (600, 1330), (760, 1450), (640, 1450)], '#ff4d4d', 10, close=True)
        S.line(c, 600, 1330, 590, 1270, 10)
        S.line(c, 740, 1290, 760, 1450, 10)
        santa(c, t, 300, G, 1.0, expr='proud' if t < SCREW else 'shock', facing=0.3,
              hr=(370, 1180), hr_w=1.0, eye_pop=seg(t, SCREW, SCREW + 0.1))
        S.line(c, 360, 1170, 380, 1200, 10, '#c0c6d0')
        c.drawCircle(360, 1168, 10, fill('#c0c6d0'))
        S.sparkle(c, 380, 1160, 30 * seg(t, SCREW, SCREW + 0.2, back), '#ffffff')
    pass  # tag removed 23 Dec: repeated the voice (rule 4)


sfx(ws(53), 'pop', -8)
sfx(ws(56) - 0.1, 'ding', -8)
sfx(SCREW, 'sting', -6)
IMPACTS.append(SCREW + 0.12)


def replay_overlay(c, ts):
    if ts >= SCREW:
        K.sticker(c, 'skull', 860, 700, 110 * seg(ts, SCREW, SCREW + 0.12, back), 10)
        label(c, 'WHERE DOES IT GO?!', W / 2, 1560, 74, '#ffffff', '#ff2d55', -4, seg(ts, SCREW, SCREW + 0.1, back))


# ===================================================================== 5. Cookies at every house. By house ten...
T_TEN = ws(64) - 0.08
CK = [ws(60), ws(61), ws(62), ws(63)]


@shot(REPLAY1, T_TEN)
def s_cookies(c, t):
    n = sum(1 for x in CK if t >= x)
    t0 = CK[max(0, n - 1)] if n else REPLAY1
    k = Cam([(t0, dict(zoom=1.6, cx=600, cy=1250)), (t0 + 0.5, dict(zoom=1.75, cx=600, cy=1240), 'eout')],
            [(t0, 8, 0.2)]).apply(c, t)
    PK.grad(c, -600, -600, 2300, 3200, ('#ffd2b8', '#c8e6ff', '#d6f5c8', '#ffe9a8', '#e6d4ff')[n % 5], '#ffffff')
    PK.table_top(c, 160, 920, 1350, '#c98a5a')
    SK.cookie_plate(c, 540, 1320, 1.2, 4, True, seg(t, t0 + 0.15, t0 + 0.4))
    santa(c, t, 760, G, 1.0, 1.0 + 0.15 * n, expr='happy' if n < 3 else 'grin', facing=-0.5, hl=(640, 1260),
          hl_w=1.0)
    screen(c, k, lambda cc: label(cc, 'HOUSE %d' % max(1, n), W / 2, 1560, 72, '#ffffff', '#e3262f', -3))


for x in CK:
    sfx(x, 'crunch', -8)

T_AWAKE = ws(75) - 0.08


@shot(T_TEN, T_AWAKE)
def s_ten(c, t):
    k = Cam([(T_TEN, dict(zoom=2.2, cx=540, cy=1080)), (T_AWAKE, dict(zoom=1.6, cx=540, cy=1200), 'io')],
            [(ws(73), 10, 0.3)]).apply(c, t)
    PK.grad(c, -600, -600, 2300, 3200, '#c8f0c8', '#ffffff')
    PK.table_top(c, 160, 920, 1350, '#c98a5a')
    SK.cookie_plate(c, 400, 1320, 1.0, 4, True, 0.0)
    p, j = santa(c, t, 640, G, 1.0, 1.8, expr='dizzy' if t < ws(73) else 'pain', facing=-0.3,
                 hr=(780, 1150), hr_w=seg(t, ws(73), ws(73) + 0.2))
    hx, hy = j['head']
    c.drawCircle(hx, hy + 10, 50, fill('#7ed37e', 0.35))
    pass  # tag removed 23 Dec: repeated the voice (rule 4)


sfx(ws(73), 'wah_wah', -8)
IMPACTS.append(ws(73) + 0.02)


# ===================================================================== 6. One kid was still awake. I pretended to be a lamp. (freeze)
T_LAMP = ws(81) - 0.08


@shot(T_AWAKE, T_LAMP)
def s_awake(c, t):
    k = Cam([(T_AWAKE, dict(zoom=2.0, cx=200, cy=1180)), (T_LAMP, dict(zoom=2.3, cx=200, cy=1170), 'io')]).apply(c, t)
    night_room(c, t)
    L.glow(c, 200, 1150, 260, '#fff7c0', 0.5)
    SK.kid(c, t, 200, G, 0.8, 'shock', 0.5, eye_pop=0.6, hr=(270, 1260), hr_w=1.0)
    S.shape(c, [(275, 1260), (700, 1100), (700, 1420)], '#fff7c0', 0, close=True)


sfx(T_AWAKE, 'creak', -8)
sfx(ws(80), 'sting', -8)


@shot(T_LAMP, FREEZE0 + 0.001)
def s_lamp(c, t):
    pose_t = ws(89)
    k = Cam([(T_LAMP, dict(zoom=1.2, cx=480, cy=1150)), (pose_t, dict(zoom=1.35, cx=600, cy=1140), 'io'),
             (FREEZE0, dict(zoom=1.7, cx=700, cy=1050), 'eout')], [(ws(94), 10, 0.3)]).apply(c, t)
    night_room(c, t)
    SK.kid(c, t, 200, G, 0.8, 'confused', 0.5, hr=(270, 1260), hr_w=1.0)
    lamp = t >= pose_t
    p, j = santa(c, t, 720, G, 1.0, expr='panic' if not lamp else 'deadpan', facing=-0.2,
                 al1=-170 if lamp else -40, al2=-175 if lamp else -20, ar1=20, ar2=10, hat_on=not lamp)
    if lamp:
        hx, hy = j['head']
        S.shape(c, [(hx - 90, hy - 40), (hx + 90, hy - 40), (hx + 60, hy - 170), (hx - 60, hy - 170)], '#ffe9a8', 7)
        L.glow(c, hx, hy - 60, 260, '#fff3b0', 0.6)


FREEZE_FOCUS = (700, 1000)
FREEZE_LABEL = 'TOTALLY A LAMP.'
sfx(ws(89), 'switch_click', -4)


# ===================================================================== 7. Morning: me again. A gift for Mom. Eight hours of sleep.
T_TREE = ws(101) - 0.08
POOF_T = ws(98)


@shot(FREEZE1, T_TREE)
def s_morning(c, t):
    k = Cam([(FREEZE1, dict(zoom=1.3, cx=540, cy=1150)), (T_TREE, dict(zoom=1.45, cx=560, cy=1140), 'io')],
            [(POOF_T, 8, 0.3)]).apply(c, t)
    SS.living_room(c, t, G, True, 850, False)
    L.sunbeams(c, -100, 400, t, 4, 1600, '#fff3c0', 0.14, 26)
    if t < POOF_T:
        santa(c, t, 440, G, 1.0, expr='sleep', facing=0.3)
    else:
        person(c, t, M.BOY, 440, 1.0, G, expr='shock' if t < POOF_T + 0.4 else 'happy', facing=0.3)
    E1.poof(c, 440, 1250, 260, seg(t, POOF_T, POOF_T + 0.5), '#ffffff')
    pass  # tag removed 23 Dec: repeated the voice (rule 4)


sfx(POOF_T, 'poof_big', -4)

T_OPEN = ws(108) - 0.08


@shot(T_TREE, T_OPEN)
def s_tree(c, t):
    k = Cam([(T_TREE, dict(zoom=1.5, cx=760, cy=1250)), (T_OPEN, dict(zoom=2.0, cx=760, cy=1350), 'io')]).apply(c, t)
    SS.living_room(c, t, G, True, 850, False)
    SK.gift(c, 760, 1500, 260, 180, '#e3262f', '#ffd23f')
    c.save()
    c.translate(900, 1430)
    c.rotate(10)
    S.rrect(c, -90, -40, 180, 80, 10, '#ffffff', 5)
    S.text(c, 'FOR MOM', 0, 0, 30, '#e3262f', outline=0)
    S.text(c, '- SANTA', 0, 30, 22, '#141418', outline=0)
    c.restore()
    for i in range(5):
        a = t * 2 + i * 1.25
        S.sparkle(c, 760 + math.cos(a) * 200, 1400 + math.sin(a) * 80, 18, '#ffd23f', 0.9)


sfx(T_TREE, 'chime', -9)


@shot(T_OPEN, TOTAL + 1.0)
def s_open(c, t):
    k = Cam([(T_OPEN, dict(zoom=1.4, cx=620, cy=1150)), (END0, dict(zoom=1.6, cx=640, cy=1120), 'io')]).apply(c, t)
    SS.living_room(c, t, G, True, 850, False)
    L.sunbeams(c, -100, 400, t, 4, 1600, '#fff3c0', 0.14, 26)
    p, j = person(c, t, M.MOMS, 680, 1.0, G, who='mom', expr='love' if t > ws(110) else 'shock', facing=-0.3,
                  hr=(740, 1290), hr_w=1.0, hl=(620, 1290), hl_w=1.0, arms_front=True)
    paper(c, 680, 1260, 300, 200, ['8 HOURS', 'OF SLEEP'], t, 1.0, -4, size=40)
    M.eyebags(c, j, 1.0, 0.6 * (1 - seg(t, ws(110), ws(112))), -0.3)
    person(c, t, M.BOY, 380, 1.0, G, expr='happy', facing=0.5)
    for i in range(4):
        u = ((t - T_OPEN) * 0.7 + i * 0.25) % 1.0
        S.heart(c, 620 + math.sin(i * 2 + t) * 160, 1000 - 400 * u, 22)
    pass  # tag removed 23 Dec: repeated the voice (rule 4)


sfx(ws(110), 'aww', -8)
STICKERS += [(ws(114), END0, 'heart', 860, 660, 110, 10)]


END_LIVE = True     # LESSONS rule: no end card; the question sits on the live last scene


def end_card(c, t):
    n = seg(t, END0, END0 + 0.25, back)
    c.save()
    c.translate(W / 2, 760)
    c.rotate(-3)
    c.scale(n, n)
    S.rrect(c, -430, -95, 860, 190, 40, '#ffd23f', 10)
    S.text(c, 'WHAT SHOULD I', 0, -20, 62, '#141418', outline=0)
    S.text(c, 'WAKE UP AS NEXT?', 0, 62, 66, '#ff2d55', outline=0)
    c.restore()


SHOTS.sort(key=lambda s: s[0])
