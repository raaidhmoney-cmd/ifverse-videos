"""I WOKE UP AS A PUPPY (25 Dec, answers the Instagram comment "Dog") - the new puppy on Christmas morning, every
beat a thing every dog family has lived: the bow, the puddle, the wrapping paper over the toy, Dad's shoe, the eyes,
"don't feed the dog", and the bed. Editing standard of the Dad episode. Freeze on the puppy eyes; slow-mo replay of
Mom feeding the dog."""
import json
import math
import sys

sys.path[:0] = ['/home/claude/stick', '/home/claude/stick/phone', '/home/claude/stick/hero', '/home/claude/stick/ghost',
                '/home/claude/stick/mom', '/home/claude/stick/santa', '/home/claude/stick/puppy']
import skia  # noqa: E402

import ep as E1  # noqa: E402
import kit as K  # noqa: E402
import life as L  # noqa: E402
import mom_kit as M  # noqa: E402
import phone_kit as PK  # noqa: E402
import quad as Q  # noqa: E402
import santa_kit as SK  # noqa: E402
import santa_sets as SS  # noqa: E402
import stick as S  # noqa: E402
from stick import Cam, back, clamp, eout, fill, io, lerp, seg  # noqa: E402

VO = '/home/claude/stick/puppy/vo/'
WD = json.load(open(VO + 'words_final.json'))
META = json.load(open(VO + 'meta.json'))
TOTAL = META['total']
FREEZE0, FREEZE1 = META['freeze0'], META['freeze1']
REPLAY0, REPLAY1 = META['replay0'], META['replay1']
END0 = META['end0']
W, Hh = S.W, S.H
G = 1560
VOICE = L.Voice(VO + 'voice_final.wav', WD, '/home/claude/stick/puppy/script/puppy_tagged.txt')
PUP = dict(Q.DOG, fur='#f3d9a8', dark='#d1a86a', belly='#fff6e6', collar='#5aa9ff')
DAD = dict(hair='boy', hair_col='#3b2a20', top='#2fbf71', pants='#3f5a8a')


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
    p, j = M.person(c, t, style, x, s, ground, shadow, **pose)
    return p, j


def dad(c, t, x, s=1.0, **kw):
    p, j = person(c, t, DAD, x, s, who='dad', seed=2.0, **kw)
    L.moustache(c, j, s, kw.get('facing', 0.0))
    L.glasses(c, j, s, kw.get('facing', 0.0))
    return p, j


def pup(c, t, x, ground=G, s=0.8, d=1, mode='sit', wag=True, **kw):
    pose = dict(Q.sit()) if mode == 'sit' else (dict(Q.crouch()) if mode == 'crouch' else
                                                (dict(Q.loaf()) if mode == 'loaf' else dict(Q.stand())))
    pose.update(x=x, y=0, s=s, dir=d, ground=ground, expr='happy', tongue_out=1.0, ears=0.3,
                tail_wave=40 if wag else 6, head_tilt=6 * math.sin(t * 3))
    if mode == 'walk':
        pose.update(gait='walk', phase=t * 2.2)
    if mode == 'run':
        pose.update(gait='run', phase=t * 3.0)
    pose.update(kw)
    return Q.cat(c, Q.qpose(PUP, **pose), t)


def bow(c, x, y, s=1.0):
    for d in (-1, 1):
        S.shape(c, [(x, y), (x + d * 60 * s, y - 40 * s), (x + d * 60 * s, y + 40 * s)], '#e3262f', 6 * s)
    c.drawCircle(x, y, 18 * s, fill('#e3262f'))
    c.drawCircle(x, y, 18 * s, S.stroke(S.INK, 6 * s))


def room(c, t, morning=True):
    SS.living_room(c, t, G, morning, 850, False)
    L.sunbeams(c, -100, 400, t, 4, 1600, '#fff3c0', 0.14, 26)


def nightroom(c, t):
    PK.room(c, '#9aa8e6', '#7a88c8', '#8a6a5a')
    K.window(c, 760, 380, 300, 360, sky='#1d2466', sun=False, curtains='#5a4fcf')
    c.drawCircle(860, 470, 50, fill('#fff3b0'))
    L.glow(c, 860, 470, 200, '#fff3b0', 0.4)


# ===================================================================== 1. HOOK: a puppy in a gift box on Christmas morning
T_BOX = ws(9) - 0.08
POP = 0.35


@shot(0.0, T_BOX)
def s_hook(c, t):
    k = Cam([(0.0, dict(zoom=2.6, cx=560, cy=1330)), (T_BOX, dict(zoom=2.9, cx=560, cy=1320), 'io')],
            [(POP, 14, 0.35)]).apply(c, t)
    room(c, t)
    up = 0.5 + 0.5 * seg(t, 0.0, POP, back)
    j = pup(c, t, 560, 1500 - 120 * up, 0.9, 1, 'sit', eye_pop=seg(t, POP, POP + 0.15), expr='happy')
    hx, hy = j['head']
    bow(c, hx - 10, hy - 70, 0.8)
    SK.gift(c, 560, 1640, 380, 220, '#2fbf71', '#ffd23f')
    for i in range(8):
        a = i * 0.8
        S.sparkle(c, 560 + math.cos(a) * 260 * up, 1300 + math.sin(a) * 160 * up, 20 * (1 - seg(t, POP, 1.2)))
    if t < ws(9) - 0.1:
        tag(c, k, 'MERRY CHRISTMAS?!', t, -0.2, 470, '#ffd23f', '#e3262f', 86, -4)


sfx(0.0, 'poof_big', -6)
sfx(POP, 'boing', -6)
sfx(POP + 0.2, 'bark', -10)
IMPACTS.append(POP + 0.02)


# ===================================================================== 2. In a box, a bow on my head. The kids screamed.
T_SCREAM = ws(18) - 0.08


@shot(T_BOX, T_SCREAM)
def s_box(c, t):
    k = Cam([(T_BOX, dict(zoom=1.6, cx=560, cy=1300)), (T_SCREAM, dict(zoom=1.8, cx=560, cy=1300), 'io')],
            [(ws(14), 6, 0.2)]).apply(c, t)
    room(c, t)
    j = pup(c, t, 560, 1380, 0.9, 1, 'sit', expr='happy')
    hx, hy = j['head']
    bow(c, hx - 10, hy - 70, 0.8)
    SK.gift(c, 560, 1640, 380, 220, '#2fbf71', '#ffd23f')
    if t >= ws(14):
        c.drawCircle(hx - 10, hy - 70, 90 * seg(t, ws(14), ws(14) + 0.15, back), S.stroke('#ff2d55', 8))
    tag(c, k, 'SURPRISE!', t, ws(10), 1560, '#ffffff', '#2fbf71', 72)


T_PEE = ws(21) - 0.08


@shot(T_SCREAM, T_PEE)
def s_scream(c, t):
    k = Cam([(T_SCREAM, dict(zoom=1.3, cx=540, cy=1150)), (T_PEE, dict(zoom=1.42, cx=540, cy=1150), 'io')],
            [(T_SCREAM + 0.05, 18, 0.5)]).apply(c, t)
    room(c, t)
    jump = abs(math.sin(t * 9)) * 50
    person(c, t, M.SON, 330, 1.0, G, expr='excited', facing=0.4, y=-jump, al1=-150, al2=-160, ar1=150, ar2=160)
    person(c, t, M.SIS, 760, 0.8, G, expr='excited', facing=-0.4, y=-abs(math.sin(t * 9 + 1)) * 50, al1=-150,
           al2=-160, ar1=150, ar2=160)
    for i in range(3):
        u = (t - T_SCREAM) * 2.5 - i * 0.3
        if 0 < u < 1:
            c.drawCircle(540, 1000, 150 + 500 * u, S.stroke('#ffd23f', 14 * (1 - u), 1 - u))
    tag(c, k, 'AAAAAH!!', t, T_SCREAM, 1560, '#ffffff', '#ff2d55', 90, 4)


sfx(T_SCREAM, 'cheer', -6)
IMPACTS.append(T_SCREAM + 0.02)

T_PAPER = ws(27) - 0.08


@shot(T_PEE, T_PAPER)
def s_pee(c, t):
    k = Cam([(T_PEE, dict(zoom=2.0, cx=540, cy=1380)), (T_PAPER, dict(zoom=2.2, cx=540, cy=1400), 'io')],
            [(ws(23), 6, 0.2)]).apply(c, t)
    room(c, t)
    u = seg(t, ws(23), ws(26))
    S.oval(c, 520, G - 6, 30 + 150 * u, 10 + 30 * u, '#ffe95a', 0, alpha=0.85)
    pup(c, t, 560, G, 0.9, 1, 'crouch', expr='blank' if u < 0.6 else 'smug', wag=False)
    tag(c, k, 'OOPS.', t, ws(23), 1560, '#141418', '#ffe95a', 84, -4)


sfx(ws(23), 'trickle', -10)
STICKERS.append((ws(25), T_PAPER, 'skull', 860, 660, 100, 10))


# ===================================================================== 3. The wrapping paper > the toy they bought me
T_TOY = ws(37) - 0.08


@shot(T_PAPER, T_TOY)
def s_paper(c, t):
    k = Cam([(T_PAPER, dict(zoom=1.5, cx=540, cy=1300)), (T_TOY, dict(zoom=1.7, cx=540, cy=1320), 'io')],
            [(ws(35), 8, 0.25)]).apply(c, t)
    room(c, t)
    for i in range(14):
        a = i * 2.39 + t * 2
        r = 120 + (i % 4) * 70
        x, y = 540 + math.cos(a) * r, 1440 + math.sin(a) * r * 0.35 - abs(math.sin(t * 6 + i)) * 80
        c.save()
        c.translate(x, y)
        c.rotate(i * 40 + t * 200)
        S.shape(c, [(-40, -30), (30, -40), (45, 20), (-20, 40)], ('#e3262f', '#2fbf71', '#ffd23f', '#5ad1ff')[i % 4], 5)
        c.restore()
    pup(c, t, 540 + 60 * math.sin(t * 5), G, 0.9, 1 if math.sin(t * 2.5) > 0 else -1, 'run', expr='excited')
    tag(c, k, 'BEST. TOY. EVER.', t, ws(31), 1560, '#ffffff', '#e3262f', 70)


for i in range(5):
    sfx(T_PAPER + 0.2 + i * 0.35, 'crunch', -12)

T_SHOE = ws(43) - 0.08


@shot(T_TOY, T_SHOE)
def s_toy(c, t):
    k = Cam([(T_TOY, dict(zoom=2.0, cx=760, cy=1400)), (T_SHOE, dict(zoom=2.3, cx=760, cy=1420), 'io')]).apply(c, t)
    room(c, t)
    c.drawRect(skia.Rect.MakeLTRB(-2000, -2000, 3000, 4000), fill('#000000', 0.35))
    L.glow(c, 760, 1440, 260, '#fff3c0', 0.7)
    S.rrect(c, 680, 1380, 160, 150, 30, '#ff4f8b', 8)
    c.drawCircle(760, 1380, 46, fill('#ffd23f'))
    c.drawCircle(760, 1380, 46, S.stroke(S.INK, 7))
    c.save()
    c.translate(880, 1350)
    c.rotate(14)
    S.rrect(c, -70, -30, 140, 60, 10, '#ffffff', 5)
    S.text(c, '$49.99', 0, 14, 36, '#e3262f', outline=0)
    c.restore()
    tag(c, k, 'NOT THE TOY.', t, ws(37), 1560, '#ffffff', '#141418', 72)


sfx(T_TOY, 'wah_wah', -10)


# ===================================================================== 4. Dad's shoe. "WHO did this?!" The eyes (freeze). Dad melted.
T_WHO = ws(51) - 0.08


def fancy_shoe(c, x, y, s=1.0, chewed=0.0):
    S.shape(c, [(x - 110 * s, y), (x + 120 * s, y), (x + 130 * s, y - 40 * s), (x + 20 * s, y - 70 * s),
                (x - 40 * s, y - 120 * s), (x - 110 * s, y - 110 * s)], '#3a2418', 8 * s)
    c.drawCircle(x - 70 * s, y - 100 * s, 8 * s, fill('#ffffff', 0.6))
    if chewed > 0:
        for i in range(5):
            c.drawCircle(x + 80 * s - i * 30 * s, y - 50 * s + (i % 2) * 14 * s, 18 * s * chewed, fill('#ffffff'))


@shot(T_SHOE, T_WHO)
def s_shoe(c, t):
    k = Cam([(T_SHOE, dict(zoom=1.9, cx=560, cy=1380)), (T_WHO, dict(zoom=2.1, cx=560, cy=1390), 'io')],
            [(ws(47), 6, 0.2), (ws(49), 8, 0.2)]).apply(c, t)
    room(c, t)
    chew = seg(t, ws(44), ws(46) + 0.3)
    fancy_shoe(c, 660, G - 10, 1.0, chew)
    pup(c, t, 470, G, 0.9, 1, 'crouch', expr='happy', head_dy=10 * math.sin(t * 20))
    if t >= ws(47):
        tag(c, k, "DAD'S.", t, ws(47), 1560, '#ffffff', '#3a2418', 80, -4)
    if t >= ws(49):
        tag(c, k, '$$$', t, ws(49), 1300, '#141418', '#ffd23f', 90, 6)


for i in range(4):
    sfx(ws(44) + i * 0.15, 'crunch', -10)


@shot(T_WHO, ws(54) - 0.08)
def s_who(c, t):
    k = Cam([(T_WHO, dict(zoom=1.6, cx=540, cy=1080)), (ws(54), dict(zoom=1.75, cx=540, cy=1070), 'io')],
            [(T_WHO + 0.05, 24, 0.5)]).apply(c, t)
    room(c, t)
    dad(c, t, 540, 1.0, expr='angry', facing=0.0, hr=(660, 1000), hr_w=1.0)
    fancy_shoe(c, 680, 1010, 0.7, 1.0)
    tag(c, k, 'WHO DID THIS?!', t, T_WHO, 1560, '#ffffff', '#ff2d55', 80, 4)


sfx(T_WHO, 'slam', -4)
IMPACTS.append(T_WHO + 0.02)


@shot(ws(54) - 0.08, FREEZE0 + 0.001)
def s_eyes(c, t):
    k = Cam([(ws(54) - 0.08, dict(zoom=2.5, cx=560, cy=1250)), (FREEZE0, dict(zoom=3.4, cx=590, cy=1200), 'eout')]
            ).apply(c, t)
    room(c, t)
    big = seg(t, ws(56), ws(58))
    j = pup(c, t, 560, G, 0.9, 1, 'sit', expr='sad', ears=-0.4, head_tilt=14, tongue_out=0.0, wag=False)
    hx, hy = j['head']
    for dx in (-2, 34):
        r = 15 + 9 * big
        c.drawCircle(hx + dx, hy - 4, r + 4, fill('#ffffff'))
        c.drawCircle(hx + dx, hy - 2, r, fill('#141418'))
        c.drawCircle(hx + dx - r * 0.35, hy - 2 - r * 0.4, r * 0.35, fill('#ffffff'))
        c.drawCircle(hx + dx + r * 0.3, hy - 2 + r * 0.25, r * 0.15, fill('#ffffff'))
    for i in range(6):
        a = t * 3 + i
        S.sparkle(c, 600 + math.cos(a) * 140, 1300 + math.sin(a) * 90, 16 * big, '#ffffff')


FREEZE_FOCUS = (590, 1200)
FREEZE_LABEL = 'PUPPY EYES.'
sfx(ws(56), 'aww', -6)

T_DINNER = ws(61) - 0.08


@shot(FREEZE1, T_DINNER)
def s_melt(c, t):
    k = Cam([(FREEZE1, dict(zoom=1.4, cx=540, cy=1200)), (T_DINNER, dict(zoom=1.5, cx=540, cy=1250), 'io')]
            ).apply(c, t)
    room(c, t)
    m = seg(t, ws(60) - 0.1, ws(60) + 0.6, eout)
    c.save()
    c.translate(540, G)
    c.scale(1 + 0.4 * m, 1 - 0.55 * m)
    c.translate(-540, -G)
    dad(c, t, 540, 1.0, expr='love', facing=0.0)
    c.restore()
    S.oval(c, 540, G - 6, 200 * m, 30 * m, '#2fbf71', 0, alpha=0.5)
    for i in range(5):
        u = ((t - FREEZE1) * 0.8 + i * 0.2) % 1.0
        S.heart(c, 540 + math.sin(i * 2 + t) * 180, 1100 - 400 * u, 26)
    tag(c, k, 'DAD.EXE STOPPED', t, ws(60), 1560, '#ffffff', '#5a4fcf', 62)


sfx(ws(60), 'slowmo', -8)


# ===================================================================== 5. Dinner: staring. "Don't feed the dog." Then she fed the dog (replay)
FEED = ws(73)
LAND_T = FEED
REP_T0, REP_T1, REP_RATE = FEED - 0.4, FEED + 0.7, 0.85


def dinner_set(c, t):
    M.dining(c, t)
    PK.table_top(c, 80, 1000, 1180, '#c98a5a')


@shot(T_DINNER, REPLAY0)
def s_dinner(c, t):
    if t < ws(68) - 0.05:
        k = Cam([(T_DINNER, dict(zoom=2.3, cx=560, cy=1380)), (ws(68), dict(zoom=2.6, cx=560, cy=1370), 'io')]
                ).apply(c, t)
        dinner_set(c, t)
        pup(c, t, 560, G, 0.9, 1, 'sit', expr='love', eye_pop=0.4, tongue_out=1.0, head_tilt=-10)
        L.glow(c, 560, 1360, 200, '#fff3c0', 0.3)
        return
    k = Cam([(ws(68), dict(zoom=1.3, cx=600, cy=1250)), (FEED, dict(zoom=1.45, cx=560, cy=1280), 'io'),
             (REPLAY0, dict(zoom=1.6, cx=520, cy=1320), 'io')], [(FEED, 8, 0.25)]).apply(c, t)
    dinner_set(c, t)
    sneak = seg(t, FEED - 0.3, FEED + 0.2, io)
    person(c, t, M.MOMS, 700, 1.0, G, who='mom', expr='normal' if t < FEED - 0.3 else 'smug',
           facing=-0.6 if t < FEED - 0.3 else 0.3, hl=(lerp(620, 520, sneak), lerp(1150, 1400, sneak)), hl_w=sneak)
    if sneak > 0:
        S.oval(c, lerp(620, 520, sneak) - 20, lerp(1150, 1400, sneak), 34, 18, '#c0504d', 5)
    pup(c, t, 440, G, 0.9, 1, 'sit', expr='love' if t < FEED else 'excited', tongue_out=1.0)


sfx(FEED, 'chomp', -6)
sfx(FEED + 0.1, 'ding', -8)
IMPACTS.append(FEED + 0.02)


def replay_overlay(c, ts):
    if ts >= FEED:
        K.sticker(c, 'laugh', 860, 700, 110 * seg(ts, FEED, FEED + 0.12, back), 10)
        label(c, 'SHE FED THE DOG.', W / 2, 1560, 78, '#ffffff', '#ff2d55', -4, seg(ts, FEED, FEED + 0.1, back))


# ===================================================================== 6. Night: my own bed. I cried. Slept in theirs.
T_CRY = ws(85) - 0.08


def parents_bed(c, t, squish=0.0):
    K.bed(c, x0=-80, x1=780, ground=G, blanket='#ff8fb8', with_blanket=False)


@shot(REPLAY1, T_CRY)
def s_bed(c, t):
    k = Cam([(REPLAY1, dict(zoom=1.7, cx=820, cy=1380)), (T_CRY, dict(zoom=1.9, cx=860, cy=1400), 'io')]).apply(c, t)
    nightroom(c, t)
    parents_bed(c, t)
    S.oval(c, 900, G - 30, 160, 50, '#5aa9ff', 7)
    pup(c, t, 900, G - 30, 0.75, -1, 'loaf', expr='sad', tongue_out=0.0, wag=False)
    tag(c, k, 'MY OWN BED.', t, ws(80), 1560, '#ffffff', '#5a4fcf', 66)


T_MORN = ws(92) - 0.08


@shot(T_CRY, T_MORN)
def s_theirs(c, t):
    if t < ws(87) - 0.05:
        k = Cam([(T_CRY, dict(zoom=2.3, cx=880, cy=1420)), (ws(87), dict(zoom=2.5, cx=880, cy=1420), 'io')]
                ).apply(c, t)
        nightroom(c, t)
        parents_bed(c, t)
        S.oval(c, 900, G - 30, 160, 50, '#5aa9ff', 7)
        pup(c, t, 900, G - 30, 0.75, -1, 'sit', expr='cry', tears=1.0, tongue_out=0.0, wag=False, head_dy=-20)
        return
    k = Cam([(ws(87), dict(zoom=1.3, cx=360, cy=1250)), (T_MORN, dict(zoom=1.45, cx=360, cy=1250), 'io')],
            [(ws(89), 8, 0.25)]).apply(c, t)
    nightroom(c, t)
    parents_bed(c, t)
    for x, style, fc in ((-40, DAD, 0.5), (720, M.MOMS, -0.5)):
        p, j = E1.lying(c, t, style, 0.85, at=(x + (60 if x < 0 else -60), 1230), expr='sleep')
    pup(c, t, 360, 1380, 0.95, 1, 'loaf', expr='sleep', tongue_out=0.0, wag=False, belly_up=1.0)
    K.blanket(c, -80, 780, 1340, 0.0, '#ff8fb8', 0.0)
    E1.zzz(c, 420, 1100, t)
    tag(c, k, 'THEIR BED. NOW.', t, ws(89), 1560, '#ffffff', '#5a4fcf', 66)


sfx(T_CRY + 0.05, 'whine', -8)


# ===================================================================== 7. Morning: me again. The puppy in my bed. Send this to a dog lover.
POOF_T = ws(95)
T_LICK = ws(98) - 0.08


@shot(T_MORN, T_LICK)
def s_morning(c, t):
    k = Cam([(T_MORN, dict(zoom=1.4, cx=420, cy=1150)), (T_LICK, dict(zoom=1.55, cx=420, cy=1140), 'io')],
            [(POOF_T, 8, 0.3)]).apply(c, t)
    PK.f_bedroom(c, t)
    L.sunbeams(c, 860, 380, t, 4, 1500, '#fff3c0', 0.16, 26)
    if t < POOF_T:
        pup(c, t, 300, 1300, 0.9, 1, 'loaf', expr='sleep', tongue_out=0.0, wag=False)
    else:
        p = PK.seated(M.BOY, 300, 1330, 1.0, expr='shock' if t < POOF_T + 0.4 else 'happy', facing=0.3)
        S.figure(c, p, t, E1.joints_of(p))
    K.blanket(c, -260, 330, 1330, 0.0, '#2fbf71', 0.0)
    E1.poof(c, 300, 1150, 260, seg(t, POOF_T, POOF_T + 0.5), '#bfe6ff')
    tag(c, k, 'ME AGAIN!', t, POOF_T + 0.3, 1560, '#ffffff', '#2fbf71', 70)


sfx(POOF_T, 'poof_big', -4)


@shot(T_LICK, END0 + 0.01)
def s_lick(c, t):
    k = Cam([(T_LICK, dict(zoom=1.6, cx=320, cy=1180)), (END0, dict(zoom=1.8, cx=320, cy=1170), 'io')]).apply(c, t)
    PK.f_bedroom(c, t)
    L.sunbeams(c, 860, 380, t, 4, 1500, '#fff3c0', 0.16, 26)
    p = PK.seated(M.BOY, 260, 1330, 1.0, expr='happy', facing=0.4, hr=(380, 1190), hr_w=1.0, arms_front=True)
    S.figure(c, p, t, E1.joints_of(p))
    pup(c, t, 400, 1300, 0.8, -1, 'sit', expr='excited', head_dy=-10 * abs(math.sin(t * 8)), tongue_out=1.0)
    K.blanket(c, -260, 330, 1330, 0.0, '#2fbf71', 0.0)
    for i in range(4):
        u = ((t - T_LICK) * 0.7 + i * 0.25) % 1.0
        S.heart(c, 330 + math.sin(i * 2 + t) * 140, 1050 - 350 * u, 20)
    tag(c, k, 'SEND THIS TO A DOG LOVER', t, ws(105), 1560, '#ffffff', '#ff2d55', 58, -3)


sfx(T_LICK + 0.1, 'bark', -10)
sfx(T_LICK + 0.5, 'giggle', -10)
STICKERS += [(ws(105), END0, 'heart', 860, 660, 110, 10)]


def end_card(c, t):
    u = seg(t, END0, END0 + 0.25, back)
    c.drawRect(skia.Rect.MakeXYWH(0, 0, W, Hh), fill('#000000', 0.35 * clamp((t - END0) / 0.25)))
    c.save()
    c.translate(W / 2, 760)
    c.scale(u, u)
    S.text(c, 'I WOKE UP AS', 0, -60, 100, '#ffffff', outline=18)
    S.text(c, 'A PUPPY', 0, 100, 150, '#ffd23f', outline=24)
    c.restore()
    for i in range(18):
        x = (i * 137 + (t - END0) * (60 + i * 7)) % W
        y = (1900 - ((t - END0) * (220 + i * 23) + i * 97) % 1900)
        S.sparkle(c, x, y, 14 + (i % 4) * 6, ('#ffd23f', '#ffffff', '#5aa9ff')[i % 3], 0.9)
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
