"""I WOKE UP AS MY GRANDMA (27 Dec) - the feeding, every name in the family (even the dog's), the forehead video
call, the secret twenty dollars, asleep at 8 PM with the glasses on; payoff: the twenty in his pocket next morning
and a forehead callback. Editing standard of the Dad episode."""
import json
import math
import sys

sys.path[:0] = ['/home/claude/stick', '/home/claude/stick/phone', '/home/claude/stick/hero', '/home/claude/stick/ghost',
                '/home/claude/stick/mom', '/home/claude/stick/grandma']
import skia  # noqa: E402

import ep as E1  # noqa: E402
import hero_kit as H  # noqa: E402
import kit as K  # noqa: E402
import life as L  # noqa: E402
import mom_kit as M  # noqa: E402
import phone_kit as PK  # noqa: E402
import quad as Q  # noqa: E402
import stick as S  # noqa: E402
from stick import Cam, back, clamp, eout, fill, io, lerp, seg  # noqa: E402

VO = '/home/claude/stick/grandma/vo/'
WD = json.load(open(VO + 'words_final.json'))
META = json.load(open(VO + 'meta.json'))
TOTAL = META['total']
FREEZE0, FREEZE1 = META['freeze0'], META['freeze1']
REPLAY0, REPLAY1 = META['replay0'], META['replay1']
END0 = META['end0']
W, Hh = S.W, S.H
G = 1560
VOICE = L.Voice(VO + 'voice_final.wav', WD, '/home/claude/stick/grandma/script/grandma_tagged.txt')
GMA = dict(hair='bun', hair_col='#c9ccd6', top='#a9d6ff', pants='#86aee8')       # hero as Grandma (his blue colours)
GMA_REAL = dict(hair='bun', hair_col='#c9ccd6', dress='#b06cff')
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


def gma(c, t, x, s=1.0, ground=G, seated_y=None, talk_now=False, facing=0.0, **kw):
    pose = dict(torso=1.4 * math.sin(t * 1.4), head=3 * math.sin(t * 1.9))
    if talk_now:
        pose.update(L.talk(t, VOICE.level(t), 1.0))
    pose.update(kw)
    if seated_y is None:
        p, j = M.person(c, t, GMA, x, s, ground, True, facing=facing, **pose)
    else:
        p = PK.seated(GMA, x, seated_y, s, facing=facing, **pose)
        j = E1.joints_of(p)
        S.figure(c, p, t, j)
    L.glasses(c, j, s, facing)
    return p, j


def gma_house(c, t):
    PK.room(c, '#f6d6e0', '#e8b8c8', '#b98a64')
    for i in range(-6, 14):
        for k in range(0, 9):
            x, y = i * 140 + (k % 2) * 70, 120 + k * 150
            if y < 1250:
                c.drawCircle(x, y, 14, fill('#ffffff', 0.45))
                c.drawCircle(x + 18, y + 10, 9, fill('#ff8fb8', 0.45))
    K.window(c, 700, 420, 300, 360, sky='#bfe6ff', sun=True, curtains='#ffd2e6')
    K.frame_pic(c, 140, 520, 220, 170, 1)
    K.frame_pic(c, 420, 460, 140, 180, 0)
    K.plant(c, 1100, G, 1.1)
    L.glow(c, 540, 600, 700, '#fff3d0', 0.3)


def rocking_chair(c, x, ground, rock=0.0):
    c.save()
    c.translate(x, ground)
    c.rotate(rock)
    S.rrect(c, -150, -330, 300, 60, 20, '#b0763a', 8)
    S.rrect(c, -170, -700, 60, 420, 20, '#b0763a', 8)
    c.drawArc(skia.Rect.MakeXYWH(-260, -60, 520, 120), 20, 140, False, S.stroke('#8a5528', 16))
    S.line(c, -130, -270, -150, -20, 14, '#8a5528')
    S.line(c, 130, -270, 150, -20, 14, '#8a5528')
    c.restore()


def plate(c, x, y, s=1.0, food=1.0, kind=0):
    S.oval(c, x, y, 120 * s, 32 * s, '#ffffff', 6 * s)
    if food > 0:
        col = ('#e8a85a', '#c0504d', '#ffd23f', '#7ed37e')[kind % 4]
        S.oval(c, x, y - 22 * s, 80 * s * food, 34 * s * food, col, 5 * s)
        S.oval(c, x - 30 * s, y - 40 * s, 30 * s * food, 16 * s * food, '#7ed37e', 4 * s)


def table(c, x0, x1, top=1250):
    S.rrect(c, x0, top, x1 - x0, 34, 12, '#c98a5a', 7)
    S.rrect(c, x0 + 10, top + 6, x1 - x0 - 20, 60, 8, '#ffffff', 0)
    for i in range(int((x1 - x0) / 60)):
        c.drawCircle(x0 + 30 + i * 60, top + 66, 14, fill('#ffffff'))
    for lx in (x0 + 50, x1 - 50):
        S.line(c, lx, top + 34, lx, G + 30, 14, '#8a5528')


def phone_frame(c, x, y, w, h, fn):
    S.rrect(c, x - w / 2 - 20, y - h / 2 - 20, w + 40, h + 40, 50, '#141418', 0)
    c.save()
    path = skia.Path()
    path.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h), 34, 34))
    c.clipPath(path, doAntiAlias=True)
    fn(c)
    c.restore()


def money(c, x, y, s=1.0, ang=0.0):
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    S.rrect(c, -90 * s, -45 * s, 180 * s, 90 * s, 10 * s, '#8fd18f', 6 * s)
    c.drawCircle(0, 0, 26 * s, S.stroke('#2f7a3f', 5 * s))
    S.text(c, '20', -55 * s, -10 * s, 30 * s, '#2f7a3f', outline=0)
    S.text(c, '20', 55 * s, 30 * s, 30 * s, '#2f7a3f', outline=0)
    c.restore()


# ===================================================================== 1. HOOK: the hero as Grandma, in her rocking chair
T_DOOR = ws(9) - 0.08


@shot(0.0, T_DOOR)
def s_hook(c, t):
    if t < ws(5) - 0.05:
        k = Cam([(0.0, dict(zoom=2.7, cx=420, cy=1060)), (ws(5), dict(zoom=3.0, cx=420, cy=1050), 'io')],
                [(0.02, 14, 0.35)]).apply(c, t)
    else:
        k = Cam([(ws(5), dict(zoom=1.4, cx=480, cy=1200)), (T_DOOR, dict(zoom=1.55, cx=460, cy=1180), 'io')],
                [(ws(5), 10, 0.3)]).apply(c, t)
    gma_house(c, t)
    rock = 4 * math.sin(t * 2.2)
    rocking_chair(c, 420, G, rock)
    gma(c, t, 440, 1.0, seated_y=1290, expr='shock' if t < ws(5) + 0.4 else 'happy', facing=0.2,
        eye_pop=seg(t, 0.3, 0.45), rot=rock, hr=(560, 1220), hr_w=1.0, hl=(500, 1230), hl_w=1.0, arms_front=True)
    c.drawCircle(540, 1260, 50, fill('#ff4f8b'))
    c.drawCircle(540, 1260, 50, S.stroke(S.INK, 6))
    S.line(c, 500, 1180, 600, 1330, 6, '#c0c6d0')
    E1.poof(c, 440, 1100, 240, seg(t, 0.0, 0.45), '#e2c8ff')
    if t < ws(8) - 0.1:
        tag(c, k, 'GRANDMA MODE: ON', t, -0.2, 470, '#ffd23f', '#b06cff', 86, -4)


sfx(0.0, 'poof_big', -6)
sfx(0.02, 'sting', -10)
sfx(ws(5), 'bass_hit', -8)
IMPACTS.append(ws(5) + 0.02)


# ===================================================================== 2. My grandson came over. Too skinny. So I fed him. Again.
T_SKINNY = ws(14) - 0.08


@shot(T_DOOR, T_SKINNY)
def s_door(c, t):
    k = Cam([(T_DOOR, dict(zoom=1.3, cx=600, cy=1150)), (T_SKINNY, dict(zoom=1.45, cx=640, cy=1150), 'io')]
            ).apply(c, t)
    gma_house(c, t)
    S.rrect(c, 820, 760, 340, 800, 10, '#8a5a2b', 8)
    open_u = seg(t, T_DOOR, T_DOOR + 0.4)
    c.drawRect(skia.Rect.MakeXYWH(830, 770, 320 * open_u, 790), fill('#bfe6ff'))
    x = lerp(1000, 760, seg(t, T_DOOR + 0.3, T_SKINNY))
    wk = S.walk_angles(t * 1.8)
    wk.update(al1=-150, al2=-170)
    person(c, t, MAX, x, 1.0, G, expr='happy', facing=-0.5, walk_amp=0.8, **wk)
    gma(c, t, 340, 1.0, expr='happy', facing=0.5, al1=-120, al2=-140, ar1=120, ar2=140)


sfx(T_DOOR, 'knock', -8)
sfx(T_DOOR + 0.4, 'creak', -10)

T_FED = ws(18) - 0.08


@shot(T_SKINNY, T_FED)
def s_skinny(c, t):
    k = Cam([(T_SKINNY, dict(zoom=1.6, cx=660, cy=1150)), (T_FED, dict(zoom=1.8, cx=660, cy=1150), 'io')],
            [(ws(17), 10, 0.3)]).apply(c, t)
    gma_house(c, t)
    thin = seg(t, ws(16), ws(17), io)
    c.save()
    c.translate(660, G)
    c.scale(1 - 0.45 * thin, 1)
    c.translate(-660, -G)
    person(c, t, MAX, 660, 1.0, G, expr='confused', facing=-0.3)
    c.restore()
    for i in range(4):
        c.drawCircle(660, 1150, 300 + 60 * i, S.stroke('#ff2d55', 4, 0.3 * thin))
    tag(c, k, 'TOO SKINNY?!', t, ws(17), 1560, '#ffffff', '#ff2d55', 76, 4)


sfx(ws(17), 'sting', -8)
IMPACTS.append(ws(17) + 0.02)

T_FULL = ws(27) - 0.08


@shot(T_FED, T_FULL)
def s_fed(c, t):
    k = Cam([(T_FED, dict(zoom=1.4, cx=540, cy=1180)), (T_FULL, dict(zoom=1.6, cx=600, cy=1150), 'io')],
            [(ws(20), 6, 0.2), (ws(24), 8, 0.2)]).apply(c, t)
    gma_house(c, t)
    n = (1 if t >= ws(20) else 0) + (1 if t >= ws(24) else 0) + (1 if t >= ws(26) else 0)
    p = PK.seated(MAX, 680, 1330, 1.0 + 0.04 * n, expr='happy' if n < 2 else 'worried', facing=-0.3)
    S.figure(c, p, t, E1.joints_of(p))
    table(c, 200, 900, 1250)
    for i in range(n):
        drop = seg(t, (ws(20), ws(24), ws(26))[i], (ws(20), ws(24), ws(26))[i] + 0.25, back)
        plate(c, 520, 1240 - i * 40 - 200 * (1 - drop), 1.0, 1.0, i)
    gma(c, t, 240, 1.0, expr='happy', facing=0.5, hr=(400, 1150), hr_w=1.0)
    screen(c, k, lambda cc: label(cc, 'PLATE #%d' % max(1, n), W / 2, 1560, 66, '#ffffff', '#b06cff', -3))


for i in (20, 24, 26):
    sfx(ws(i), 'thud', -10)


# ===================================================================== 3. "Grandma, I'm full!" "One more plate." (replay)
T_MORE = ws(30) - 0.08


@shot(T_FULL, T_MORE)
def s_full(c, t):
    k = Cam([(T_FULL, dict(zoom=2.4, cx=680, cy=1080)), (T_MORE, dict(zoom=2.6, cx=680, cy=1080), 'io')],
            [(T_FULL + 0.05, 14, 0.4)]).apply(c, t)
    gma_house(c, t)
    c.save()
    c.translate(680, 1260)
    c.scale(1.35, 1.0)
    c.translate(-680, -1260)
    p = PK.seated(MAX, 680, 1330, 1.12, expr='pain', facing=-0.1, sweat=1.0, al1=-150, al2=-160, ar1=150, ar2=160)
    S.figure(c, p, t, E1.joints_of(p))
    c.restore()
    table(c, 200, 900, 1250)
    tag(c, k, 'FULL!!', t, T_FULL + 0.05, 1560, '#ffffff', '#ff2d55', 84, 4)


sfx(T_FULL, 'boing', -8)

LAND = ws(31)
LAND_T = LAND
REP_T0, REP_T1, REP_RATE = LAND - 0.45, LAND + 0.6, 0.85


@shot(T_MORE, REPLAY0)
def s_more(c, t):
    k = Cam([(T_MORE, dict(zoom=1.4, cx=500, cy=1160)), (LAND, dict(zoom=1.5, cx=520, cy=1160), 'io'),
             (REPLAY0, dict(zoom=1.8, cx=560, cy=1180), 'eout')], [(LAND + 0.1, 20, 0.5)]).apply(c, t)
    gma_house(c, t)
    p = PK.seated(MAX, 680, 1330, 1.12, expr='worried' if t < LAND + 0.1 else 'dead', facing=-0.3)
    S.figure(c, p, t, E1.joints_of(p))
    table(c, 200, 900, 1250)
    for i in range(3):
        plate(c, 520, 1240 - i * 40, 1.0, 1.0, i)
    drop = seg(t, LAND - 0.3, LAND + 0.1, S.qin)
    plate(c, 560, lerp(500, 1120, drop), 1.6, 1.3, 3)
    gma(c, t, 240, 1.0, expr='smug', facing=0.5, talk_now=t < we(32), hr=(400, 1150), hr_w=1.0)


sfx(LAND + 0.1, 'thud', -4)
IMPACTS.append(LAND + 0.12)


def replay_overlay(c, ts):
    if ts >= LAND + 0.1:
        K.sticker(c, 'skull', 860, 700, 110 * seg(ts, LAND + 0.1, LAND + 0.22, back), 10)
        label(c, 'PLATE #4.', W / 2, 1560, 84, '#ffffff', '#ff2d55', -4, seg(ts, LAND + 0.1, LAND + 0.2, back))


# ===================================================================== 4. Every name in the family. Even the dog's.
T_DOG = ws(43) - 0.08
NAMES = ['MAX!', 'NO-', 'LILY!', 'DAVE!', 'BRAD!']


@shot(REPLAY1, T_DOG)
def s_names(c, t):
    k = Cam([(REPLAY1, dict(zoom=1.35, cx=540, cy=1150)), (T_DOG, dict(zoom=1.5, cx=540, cy=1150), 'io')]
            ).apply(c, t)
    gma_house(c, t)
    gma(c, t, 330, 1.0, expr='focus', facing=0.5, ar1=-80, ar2=-90)
    person(c, t, MAX, 780, 1.0, G, expr='deadpan', facing=-0.5)
    u = seg(t, ws(35), T_DOG)
    n = min(len(NAMES), int(u * len(NAMES)) + (1 if t >= ws(35) else 0))
    for i in range(n):
        label(c, NAMES[i], 300 + (i % 3) * 200, 1000 + (i % 2) * 110 - i * 15, 56, '#ffffff', ('#ff8a3a', '#141418', '#b06cff', '#2a4bd8',
                                                                               '#2fbf71')[i], (-6, 4, -3, 5, -4)[i])
    tag(c, k, 'EVERY NAME', t, ws(38), 1560, '#141418', '#ffd23f', 66)


for i in range(5):
    sfx(ws(35) + i * 0.4, 'pop', -10)


T_CALL = ws(46) - 0.08


@shot(T_DOG, T_CALL)
def s_dog(c, t):
    k = Cam([(T_DOG, dict(zoom=1.4, cx=600, cy=1200)), (T_CALL, dict(zoom=1.55, cx=640, cy=1200), 'io')],
            [(ws(45), 10, 0.3)]).apply(c, t)
    gma_house(c, t)
    gma(c, t, 330, 1.0, expr='happy', facing=0.5, ar1=-80, ar2=-90)
    person(c, t, MAX, 780, 1.0, G, expr='dead' if t >= ws(45) else 'deadpan', facing=-0.5)
    dk = Q.sit()
    dk.update(x=1000, y=0, s=0.7, dir=-1, ground=G, expr='happy', tongue_out=1.0, tail_wave=40,
              head_tilt=8 * math.sin(t * 4))
    pq = Q.qpose(Q.DOG, **dk)
    Q.cat(c, pq, t)
    if t >= ws(45):
        label(c, 'BISCUIT!', 620, 1060, 84, '#ffffff', '#ff2d55', -5, seg(t, ws(45), ws(45) + 0.15, back))


sfx(ws(45), 'bark', -6)
IMPACTS.append(ws(45) + 0.02)


# ===================================================================== 5. Video call: only my forehead (freeze). "Mom, move the phone down!"
def forehead(c, x, y, w, h, t, down=0.0):
    """Grandma's video call: the camera sees the ceiling light and her forehead (down=0), or her whole face (1)."""
    y0, y1 = y - h / 2, y + h / 2
    PK.grad(c, x - w / 2, y0, w, h, '#fff6e6', '#f6d6e0')
    S.line(c, x, y0, x, y0 + 90 + 300 * down, 6)
    S.shape(c, [(x - 70, y0 + 90 - 300 * down), (x + 70, y0 + 90 - 300 * down), (x + 40, y0 + 30 - 300 * down),
                (x - 40, y0 + 30 - 300 * down)], '#ffe9a8', 6)
    L.glow(c, x, y0 + 100 - 300 * down, 160, '#fff3b0', 0.5 * (1 - down))
    r = lerp(0.9 * w, 0.42 * w, down)
    cy = lerp(y1 + 0.1 * r, y0 + 0.55 * h, down)
    c.drawCircle(x, cy - r * 0.95, r * 0.28, fill('#c9ccd6'))
    c.drawCircle(x, cy - r * 0.95, r * 0.28, S.stroke(S.INK, 8))
    c.drawCircle(x, cy, r, fill('#ffffff'))
    c.drawArc(skia.Rect.MakeXYWH(x - r, cy - r, 2 * r, 2 * r), 195, 150, False, S.stroke('#c9ccd6', r * 0.22))
    c.drawCircle(x, cy, r, S.stroke(S.INK, 10))
    for d in (-1, 1):
        c.drawArc(skia.Rect.MakeXYWH(x + d * r * 0.35 - r * 0.16, cy - r * 0.2, r * 0.32, r * 0.1), 200, 140, False,
                  S.stroke(S.INK, 7))
        c.drawCircle(x + d * r * 0.33, cy + r * 0.05, r * 0.2, S.stroke(S.INK, 7))
        c.drawCircle(x + d * r * 0.33, cy + r * 0.07, r * 0.06, fill('#141418'))
    c.drawArc(skia.Rect.MakeXYWH(x - r * 0.2, cy + r * 0.3, r * 0.4, r * 0.2), 20, 140, False, S.stroke(S.INK, 8))
    # call UI
    S.rrect(c, x - w / 2 + 30, y0 + 30, 300, 70, 30, '#000000', 0, alpha=0.35)
    S.text(c, 'GRANDMA  0:12', x - w / 2 + 180, y0 + 78, 34, '#ffffff', outline=0)
    c.drawCircle(x, y1 - 90, 50, fill('#ff3b30'))
    S.line(c, x - 24, y1 - 90, x + 24, y1 - 90, 12, '#ffffff')


@shot(T_CALL, FREEZE0 + 0.001)
def s_call(c, t):
    k = Cam([(T_CALL, dict(zoom=1.0, cx=540, cy=1000)), (FREEZE0, dict(zoom=1.15, cx=540, cy=1000), 'io')],
            [(ws(55), 8, 0.25)]).apply(c, t)
    PK.bokeh_bg(c, t, '#2fbf71', '#5ad1ff')
    phone_frame(c, 540, 1050, 640, 1100, lambda cc: forehead(cc, 540, 1050, 640, 1100, t, 0.0))
    c.save()
    c.translate(780, 600)
    S.rrect(c, -90, -120, 180, 240, 20, '#ffd2e6', 6)
    c.restore()
    p, j = M.person(c, t, M.MOMS, 780, 0.5, 700, False, expr='confused')


FREEZE_FOCUS = (540, 800)
FREEZE_LABEL = 'HI, FOREHEAD.'
sfx(T_CALL, 'ringtone', -10)

T_MONEY = ws(62) - 0.08


@shot(FREEZE1, T_MONEY)
def s_down(c, t):
    k = Cam([(FREEZE1, dict(zoom=1.0, cx=540, cy=1000)), (T_MONEY, dict(zoom=1.1, cx=540, cy=1000), 'io')]
            ).apply(c, t)
    PK.bokeh_bg(c, t, '#2fbf71', '#5ad1ff')
    down = seg(t, ws(60), ws(61) + 0.3, eout)
    phone_frame(c, 540, 1050, 640, 1100, lambda cc: forehead(cc, 540, 1050, 640, 1100, t, down))
    p, j = M.person(c, t, M.MOMS, 780, 0.5, 700, False, expr='angry' if down < 0.5 else 'happy',
                    **L.talk(t, VOICE.level(t), 0.5) if VOICE.talking('mom', t) else {})


# ===================================================================== 6. Twenty dollars. "Don't tell your mother."
T_WHISPER = ws(68) - 0.08


@shot(T_MONEY, T_WHISPER)
def s_money(c, t):
    k = Cam([(T_MONEY, dict(zoom=2.2, cx=560, cy=1200)), (T_WHISPER, dict(zoom=2.4, cx=560, cy=1200), 'io')]
            ).apply(c, t)
    gma_house(c, t)
    slip = seg(t, ws(64), ws(66) + 0.3, io)
    gma(c, t, 380, 1.0, expr='smug', facing=0.5, hr=(lerp(500, 600, slip), 1220), hr_w=1.0, look=(0.6, 0.0))
    person(c, t, MAX, 760, 1.0, G, expr='shock' if slip > 0.8 else 'normal', facing=-0.5, hl=(620, 1230),
           hl_w=1.0)
    money(c, lerp(500, 600, slip), 1220, 0.6, -10)
    for d in (-1, 1):
        S.speed_lines(c, 560 + d * 60, 1140, 560 + d * 140, 1100, 3, 40, '#8f97a3', 0.5)
    tag(c, k, '$20', t, ws(66), 1560, '#2f7a3f', '#8fd18f', 84, -4)


sfx(ws(66), 'cash', -8)

T_ASLEEP = ws(72) - 0.08


@shot(T_WHISPER, T_ASLEEP)
def s_whisper(c, t):
    k = Cam([(T_WHISPER, dict(zoom=3.0, cx=400, cy=1020)), (T_ASLEEP, dict(zoom=3.2, cx=400, cy=1020), 'io')]
            ).apply(c, t)
    gma_house(c, t)
    p, j = gma(c, t, 380, 1.0, expr='wink', facing=0.3, hr=(420, 1000), hr_w=1.0, talk_now=True)
    tag(c, k, 'SHHH...', t, T_WHISPER + 0.05, 1560, '#ffffff', '#b06cff', 76)


sfx(T_WHISPER, 'shh', -8)


# ===================================================================== 7. 8 PM: asleep in the chair, glasses on
T_MORN = ws(85) - 0.08


@shot(T_ASLEEP, T_MORN)
def s_asleep(c, t):
    k = Cam([(T_ASLEEP, dict(zoom=1.4, cx=460, cy=1150)), (ws(77), dict(zoom=1.5, cx=440, cy=1130), 'io'),
             (T_MORN, dict(zoom=2.4, cx=440, cy=1040), 'io')], [(ws(77), 8, 0.25)]).apply(c, t)
    gma_house(c, t)
    c.drawRect(skia.Rect.MakeLTRB(-2000, -2000, 3000, 4000), fill('#1d2466', 0.25))
    L.glow(c, 900, 900, 400, '#ffe08a', 0.45)
    M.wall_clock(c, 760, 640, 70, 8, 0)
    asleep = t >= ws(76)
    rocking_chair(c, 420, G, 2 * math.sin(t * 1.5))
    gma(c, t, 440, 1.0, seated_y=1290, expr='sleep' if asleep else 'blank', facing=0.2, jaw=0.5 if asleep else 0,
        head=-12 if asleep else 0)
    if asleep:
        E1.zzz(c, 560, 900, t)
    tag(c, k, '8:00 PM', t, ws(73), 1560, '#ffffff', '#1d2466', 76)


sfx(ws(77), 'snore', -8)


# ===================================================================== 8. Next morning: me again. In my pocket: twenty dollars.
POOF_T = ws(88)
T_POCKET = ws(91) - 0.08


@shot(T_MORN, T_POCKET)
def s_morning(c, t):
    k = Cam([(T_MORN, dict(zoom=1.4, cx=420, cy=1150)), (T_POCKET, dict(zoom=1.55, cx=420, cy=1140), 'io')],
            [(POOF_T, 8, 0.3)]).apply(c, t)
    PK.f_bedroom(c, t)
    L.sunbeams(c, 860, 380, t, 4, 1500, '#fff3c0', 0.16, 26)
    if t < POOF_T:
        gma(c, t, 420, 1.0, expr='sleep', facing=0.3)
    else:
        person(c, t, M.BOY, 420, 1.0, G, expr='shock' if t < POOF_T + 0.4 else 'happy', facing=0.3)
    E1.poof(c, 420, 1150, 260, seg(t, POOF_T, POOF_T + 0.5), '#e2c8ff')
    tag(c, k, 'ME AGAIN!', t, POOF_T + 0.3, 1560, '#ffffff', '#2fbf71', 70)


sfx(POOF_T, 'poof_big', -4)

T_SEND = ws(97) - 0.08


@shot(T_POCKET, T_SEND)
def s_pocket(c, t):
    k = Cam([(T_POCKET, dict(zoom=2.2, cx=460, cy=1150)), (T_SEND, dict(zoom=2.0, cx=460, cy=1120), 'io')],
            [(ws(95), 10, 0.3)]).apply(c, t)
    PK.f_bedroom(c, t)
    L.sunbeams(c, 860, 380, t, 4, 1500, '#fff3c0', 0.16, 26)
    pull = seg(t, ws(94), ws(95) + 0.2, back)
    person(c, t, M.BOY, 420, 1.0, G, expr='shock' if pull > 0.5 else 'confused', facing=0.3,
           hr=(lerp(470, 520, pull), lerp(1300, 1050, pull)), hr_w=1.0, eye_pop=pull)
    if pull > 0:
        money(c, lerp(470, 540, pull), lerp(1300, 1000, pull), 0.6, -20)
        S.sparkle(c, 560, 960, 40 * pull, '#ffd23f')
    tag(c, k, 'GRANDMA WAS HERE', t, ws(95), 1560, '#ffffff', '#b06cff', 62)


sfx(ws(95), 'chime', -6)
IMPACTS.append(ws(95) + 0.02)


@shot(T_SEND, END0 + 0.01)
def s_send(c, t):
    k = Cam([(T_SEND, dict(zoom=1.0, cx=540, cy=1000)), (END0, dict(zoom=1.1, cx=540, cy=1000), 'io')]).apply(c, t)
    PK.bokeh_bg(c, t, '#ff8fb8', '#b06cff')
    phone_frame(c, 540, 1050, 640, 1100, lambda cc: forehead(cc, 540, 1050, 640, 1100, t, 0.0))
    for i in range(4):
        u = ((t - T_SEND) * 0.7 + i * 0.25) % 1.0
        S.heart(c, 540 + math.sin(i * 2 + t) * 260, 1300 - 500 * u, 26)
    tag(c, k, 'SEND THIS TO YOUR GRANDMA', t, ws(97), 1640, '#ffffff', '#ff2d55', 56, -3)


sfx(T_SEND, 'ringtone', -12)
STICKERS += [(T_SEND + 0.3, END0, 'laugh', 860, 660, 105, 10)]


def end_card(c, t):
    u = seg(t, END0, END0 + 0.25, back)
    c.drawRect(skia.Rect.MakeXYWH(0, 0, W, Hh), fill('#000000', 0.35 * clamp((t - END0) / 0.25)))
    c.save()
    c.translate(W / 2, 760)
    c.scale(u, u)
    S.text(c, 'I WOKE UP AS', 0, -60, 100, '#ffffff', outline=18)
    S.text(c, 'MY GRANDMA', 0, 100, 130, '#d6b0ff', outline=22)
    c.restore()
    for i in range(18):
        x = (i * 137 + (t - END0) * (60 + i * 7)) % W
        y = (1900 - ((t - END0) * (220 + i * 23) + i * 97) % 1900)
        S.sparkle(c, x, y, 14 + (i % 4) * 6, ('#ffd23f', '#ffffff', '#d6b0ff')[i % 3], 0.9)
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
