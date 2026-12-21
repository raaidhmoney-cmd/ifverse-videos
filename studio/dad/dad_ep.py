"""I WOKE UP AS MY DAD - his body does dad things by itself. Edit upgrade (21 Dec, owner: better editing and
screenplay): a cut every ~2 s, face close-ups for every reaction, match-cut light switches, a time-lapse, one text
layer at a time (no speech bubbles), living characters (breathing, talking jaw and hands), lit worlds (dusk house
with Christmas lights, lamp glow, sunbeams). Freeze on the asleep "I'm WATCHING it!"; slow-mo replay of the first
bulb."""
import json
import math
import sys

sys.path[:0] = ['/home/claude/stick', '/home/claude/stick/phone', '/home/claude/stick/hero', '/home/claude/stick/ghost',
                '/home/claude/stick/mom', '/home/claude/stick/dad']
import skia  # noqa: E402

import ep as E1  # noqa: E402
import hero_kit as H  # noqa: E402
import kit as K  # noqa: E402
import life as L  # noqa: E402
import mom_kit as M  # noqa: E402
import phone_kit as PK  # noqa: E402
import stick as S  # noqa: E402
from stick import Cam, back, clamp, eout, fill, io, lerp, seg  # noqa: E402

VO = '/home/claude/stick/dad/vo/'
WD = json.load(open(VO + 'words_final.json'))
META = json.load(open(VO + 'meta.json'))
TOTAL = META['total']
FREEZE0, FREEZE1 = META['freeze0'], META['freeze1']
REPLAY0, REPLAY1 = META['replay0'], META['replay1']
END0 = META['end0']
W, Hh = S.W, S.H
G = M.G
VOICE = L.Voice(VO + 'voice_final.wav', WD, '/home/claude/stick/dad/script/dad_tagged.txt')
HD = dict(hair='boy', hair_col='#3b2a20', top='#a9d6ff', pants='#86aee8')          # hero as Dad (his pyjama colours)
DAD = dict(hair='boy', hair_col='#3b2a20', top='#2fbf71', pants='#3f5a8a')         # the real Dad, next morning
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


def person(c, t, style, x, s=1.0, ground=G, who=None, seed=0.0, extras=True, shadow=True, **kw):
    """A living character: idle life, plus jaw and hand when `who` is the one speaking now."""
    pose = L.alive(t, seed)
    if who and VOICE.talking(who, t):
        pose.update(L.talk(t, VOICE.level(t), seed))
    pose.update(kw)
    p, j = M.person(c, t, style, x, s, ground, shadow, **pose)
    return p, j


def seated(c, t, style, x, seat_y, s=1.0, who=None, seed=0.0, **kw):
    pose = dict(torso=1.5 * math.sin(t * 1.4 + seed), head=3 * math.sin(t * 1.9 + seed))
    if who and VOICE.talking(who, t):
        pose.update(L.talk(t, VOICE.level(t), seed))
    pose.update(kw)
    p = PK.seated(style, x, seat_y, s, **pose)
    j = E1.joints_of(p)
    S.figure(c, p, t, j)
    return p, j


def dad(c, t, x, s=1.0, ground=G, seated_y=None, talk_now=False, **kw):
    """The hero in Dad's body: Dad's frame and moustache, the hero's blue pyjamas."""
    if talk_now:
        kw = dict(L.talk(t, VOICE.level(t), 1.0), **kw)
    if seated_y is None:
        p, j = person(c, t, HD, x, s, ground, seed=1.0, **kw)
    else:
        p, j = seated(c, t, HD, x, seated_y, s, seed=1.0, **kw)
    L.moustache(c, j, s, kw.get('facing', 0.0))
    return p, j


# ------------------------------------------------------------------------------------------------- props / sets
def thermostat(c, x, y, s, deg, t=0.0):
    c.drawCircle(x, y, 150 * s, fill('#f4f4f4'))
    c.drawCircle(x, y, 150 * s, S.stroke(S.INK, 9 * s))
    c.drawCircle(x, y, 110 * s, fill('#1d2433'))
    col = '#5ad1ff' if deg < 70 else '#ff8a3a'
    c.drawArc(skia.Rect.MakeXYWH(x - 128 * s, y - 128 * s, 256 * s, 256 * s), 135, 270 * (deg - 60) / 20, False,
              S.stroke(col, 12 * s))
    S.text(c, '%d' % deg, x, y + 30 * s, 92 * s, '#ffffff', outline=0)
    S.text(c, 'F', x + 70 * s, y - 20 * s, 30 * s, '#c0c6d0', outline=0)


def switch(c, x, y, s, on, t=0.0):
    S.rrect(c, x - 90 * s, y - 140 * s, 180 * s, 280 * s, 18 * s, '#fffaf0', 8 * s)
    S.rrect(c, x - 34 * s, y - 70 * s, 68 * s, 140 * s, 12 * s, '#e6e0d0', 6 * s)
    ty = y - 40 * s if on else y + 40 * s
    S.rrect(c, x - 26 * s, ty - 28 * s, 52 * s, 56 * s, 10 * s, '#ffffff', 6 * s)


def dark(c, a):
    if a > 0:
        c.drawRect(skia.Rect.MakeLTRB(-3000, -3000, 4000, 5000), fill('#0b0f2a', a))


def house_dusk(c, t, lit=0.0, flash=0.0):
    PK.grad(c, -900, -800, 2900, 2400, '#5a4fcf', '#ff9f7a')
    L.glow(c, 900, 1350, 700, '#ffd08a', 0.5)
    for i in range(30):
        c.drawCircle((i * 197) % 2200 - 600, (i * 89) % 600 - 300, 3 + i % 3, fill('#ffffff', 0.5))
    c.drawRect(skia.Rect.MakeLTRB(-900, 1560, 2000, 2600), fill('#e8f2ff'))
    S.rrect(c, -40, 900, 1160, 660, 10, '#ffe0b8', 9)
    S.shape(c, [(-140, 920), (540, 420), (1220, 920)], '#c0504d', 9)
    S.rrect(c, 430, 1200, 220, 360, 10, '#8a5a2b', 8)
    for x in (80, 800):
        S.rrect(c, x, 1050, 200, 200, 10, '#ffe9a8' if lit > 0 else '#ffd27a', 8)
        S.line(c, x + 100, 1050, x + 100, 1250, 6)
    # the string of lights along the roof
    cols = ('#ff3b3b', '#ffd23f', '#2fbf71', '#5ad1ff', '#ff4fd8')
    for i in range(14):
        u = i / 13
        x = lerp(-110, 540, u) if u <= 0.5 else lerp(540, 1190, (u - 0.5) * 2)
        x = lerp(-110, 1190, u)
        y = 920 - 500 * (1 - abs(u - 0.5) * 2) + 26 * math.sin(i * 1.7)
        S.line(c, x, y, x, y + 20, 4)
        col = cols[i % 5]
        on = lit * (0.75 + 0.25 * math.sin(t * 6 + i)) if lit > 0 else 0
        if on > 0:
            L.glow(c, x, y + 34, 70, col, 0.6 * on)
        c.drawCircle(x, y + 34, 16, fill(col if on > 0 else '#6a6f7a'))
        c.drawCircle(x, y + 34, 16, S.stroke(S.INK, 4))
    if flash > 0:
        c.drawRect(skia.Rect.MakeLTRB(-900, -900, 2000, 2600), fill('#fff6d0', 0.6 * flash))


def ladder(c, x, ground, top):
    for d in (-60, 60):
        S.line(c, x + d, ground, x + d * 0.6, top, 12, '#c0c6d0')
    for k in range(8):
        y = lerp(ground - 60, top + 40, k / 7)
        S.line(c, x - 60 + 24 * k / 7, y, x + 60 - 24 * k / 7, y, 9, '#c0c6d0')


def recliner(c, x, ground, back_ang=0.0, col='#8a5a2b'):
    c.save()
    c.translate(x, ground)
    S.rrect(c, -230, -330, 460, 230, 40, col, 9)
    c.save()
    c.translate(-200, -300)
    c.rotate(-back_ang)
    S.rrect(c, -40, -380, 120, 420, 40, col, 9)
    c.restore()
    S.rrect(c, -260, -380, 90, 300, 40, col, 9)
    S.rrect(c, 170, -380, 90, 300, 40, col, 9)
    S.line(c, -180, -100, -180, 0, 14)
    S.line(c, 180, -100, 180, 0, 14)
    c.restore()


def tv(c, x, y, t, game=True):
    S.rrect(c, x - 250, y - 150, 500, 300, 18, '#141418', 8)
    PK.grad(c, x - 230, y - 130, 460, 260, '#2fbf71', '#1f8a4b')
    if game:
        S.line(c, x, y - 130, x, y + 130, 4, '#ffffff')
        c.drawCircle(x, y, 40, S.stroke('#ffffff', 4))
        for i in range(4):
            px = x - 180 + ((t * 80 + i * 110) % 360)
            c.drawCircle(px, y - 60 + i * 40, 12, fill(('#ff3b3b', '#5ad1ff')[i % 2]))
    S.rrect(c, x - 90, y + 150, 180, 30, 8, '#3a3f4a', 6)


def living_warm(c, t, light=1.0):
    M.living(c, t)
    L.glow(c, 950, 900, 420, '#ffd08a', 0.35 * light)
    S.line(c, 950, 1560, 950, 1000, 10)
    S.shape(c, [(880, 1000), (1020, 1000), (990, 900), (910, 900)], '#ffe9a8', 7)


# ===================================================================== 1. HOOK: Dad's body at 6 AM
T_SELF = ws(9) - 0.08
LOOK = ws(5)


@shot(0.0, T_SELF)
def s_hook(c, t):
    if t < LOOK:
        k = Cam([(0.0, dict(zoom=2.9, cx=320, cy=1090)), (LOOK, dict(zoom=3.2, cx=320, cy=1080), 'io')],
                [(0.02, 14, 0.35)]).apply(c, t)
    else:
        k = Cam([(LOOK, dict(zoom=1.55, cx=420, cy=1180)), (T_SELF, dict(zoom=1.7, cx=400, cy=1150), 'io')],
                [(LOOK, 10, 0.3)]).apply(c, t)
    M.master_bedroom(c, t, dawn=0)
    L.sunbeams(c, 860, 360, t, 4, 1500, '#fff3c0', 0.14, 26)
    look = seg(t, LOOK, LOOK + 0.35)
    p, j = dad(c, t, 320, 1.0, seated_y=1330, expr='shock' if t < LOOK + 0.4 else 'panic', facing=0.1,
               eye_pop=seg(t, 0.4, 0.55), hr=(320 + 80, lerp(1200, 1070, look)), hr_w=look)
    K.blanket(c, -200, 520, 1330, 0.0, '#ff8fb8', 0.0)
    E1.poof(c, 320, 1120, 240, seg(t, 0.0, 0.45), '#bfe6ff')
    if t >= LOOK:
        hx, hy = j['head']
        c.drawCircle(hx + 5, hy + 22, 70 * seg(t, LOOK, LOOK + 0.15, back), S.stroke('#ff2d55', 8))
    L.dust(c, t, -200, 1100, 600, 1500)
    tag(c, k, 'DAD MODE: ON', t, -0.2, 470, '#ffd23f', '#141418', 100, -4)


sfx(0.0, 'poof_big', -5)
sfx(0.02, 'sting', -10)
sfx(LOOK, 'bass_hit', -8)
IMPACTS.append(LOOK + 0.02)


# ===================================================================== 2. My body did dad things all by itself
T_THERMO = ws(18) - 0.08


@shot(T_SELF, T_THERMO)
def s_self(c, t):
    k = Cam([(T_SELF, dict(zoom=1.3, cx=500, cy=1150)), (T_THERMO, dict(zoom=1.5, cx=640, cy=1120), 'io')],
            [(ws(15), 8, 0.25)]).apply(c, t)
    M.upstairs_hall(c, t)
    L.glow(c, 540, 700, 600, '#fff3c0', 0.25)
    pull = seg(t, T_SELF, T_THERMO)
    x = lerp(300, 620, pull)
    twitch = 10 * math.sin(t * 30)
    dad(c, t, x, 1.0, expr='panic', facing=0.6, torso=-14, hr=(x + 230 + twitch, 1100 + twitch), hr_w=1.0,
        hl=(x + 60, 1180), hl_w=1.0, arms_front=True, **S.walk_angles(t * 2.4), walk_amp=0.8)
    for i in range(3):
        S.speed_lines(c, x + 260, 1060, x + 420, 1060, 3, 60, '#8f97a3', 0.6)
    tag(c, k, 'BY ITSELF?!', t, ws(15), 1560, '#ffffff', '#ff2d55', 74, 4)


sfx(ws(15), 'boing', -9)


# ===================================================================== 3. The thermostat (extreme close-up), Max is cold, put on a sweater
T_COLD = ws(26) - 0.08
TURN0 = ws(22)


@shot(T_THERMO, T_COLD)
def s_thermo(c, t):
    k = Cam([(T_THERMO, dict(zoom=1.0, cx=540, cy=960)), (T_COLD, dict(zoom=1.12, cx=540, cy=960), 'io')],
            [(ws(25), 10, 0.3)]).apply(c, t)
    PK.grad(c, -600, -600, 2300, 3200, '#fde2c8', '#f6c9a0')
    deg = int(round(lerp(74, 68, seg(t, TURN0, ws(25)))))
    thermostat(c, 540, 960, 2.4, deg, t)
    fx = 540 + 330 * math.cos(-0.8 + 1.2 * seg(t, TURN0, ws(25)))
    fy = 960 + 330 * math.sin(-0.8 + 1.2 * seg(t, TURN0, ws(25)))
    PK.finger(c, lerp(1300, fx, seg(t, T_THERMO, TURN0, eout)), lerp(1500, fy, seg(t, T_THERMO, TURN0, eout)), -40, 1.6,
              oily=False)
    if t >= ws(25):
        tag(c, k, 'NOBODY TOUCHES IT', t, ws(25), 1580, '#ffffff', '#141418', 62)


for i in range(6):
    sfx(TURN0 + i * 0.12, 'key_tap', -12)
sfx(ws(25), 'ding', -8)
IMPACTS.append(ws(25) + 0.02)

T_SWEATER = ws(29) - 0.08


@shot(T_COLD, T_SWEATER)
def s_cold(c, t):
    k = Cam([(T_COLD, dict(zoom=2.4, cx=540, cy=1150)), (T_SWEATER, dict(zoom=2.7, cx=540, cy=1140), 'io')],
            [(T_COLD, 6, 1.5)]).apply(c, t)
    M.living(c, t)
    L.grade(c, '#5ad1ff', 0.25)
    sh = 6 * math.sin(t * 50)
    person(c, t, MAX, 540 + sh, 1.0, G, who='son', expr='sad', facing=0.0, al1=-120, al2=-160, ar1=120, ar2=160,
           arms_front=True, tremble=1.0)
    for i in range(8):
        a = i * 0.8 + t
        S.text(c, '*', 540 + math.cos(a) * 230, 1000 + ((t * 120 + i * 90) % 500), 50, '#ffffff', outline=4)
    tag(c, k, 'BRRR', t, T_COLD + 0.1, 1560, '#141418', '#bfe6ff', 70)


sfx(T_COLD, 'shiver', -10)

T_LIGHTS = ws(33) - 0.08


@shot(T_SWEATER, T_LIGHTS)
def s_sweater(c, t):
    k = Cam([(T_SWEATER, dict(zoom=1.35, cx=560, cy=1150)), (T_LIGHTS, dict(zoom=1.5, cx=560, cy=1140), 'io')],
            [(ws(32), 10, 0.3)]).apply(c, t)
    M.living(c, t)
    dad(c, t, 820, 1.0, expr='deadpan', facing=-0.6, talk_now=t < we(32))
    u = seg(t, ws(31), ws(32) + 0.1, eout)
    on = t >= ws(32) + 0.1
    style = dict(MAX, top='#c0504d') if on else MAX
    person(c, t, style, 330, 1.0, G, expr='sad' if not on else 'blank', facing=0.4)
    if not on:
        sx, sy = lerp(700, 330, u), lerp(1250, 1120, u) - 300 * math.sin(math.pi * u)
        S.rrect(c, sx - 80, sy - 60, 160, 120, 20, '#c0504d', 7)
        S.line(c, sx - 60, sy - 20, sx + 60, sy - 20, 6, '#ffffff')
    tag(c, k, 'THE DAD ANSWER', t, ws(32), 1560, '#ffffff', '#2fbf71', 64)


sfx(ws(31), 'whoosh_up', -10)
sfx(ws(32) + 0.1, 'pop', -6)


# ===================================================================== 4. Every light in the house: OFF. Click. Click. Click. (match cuts)
T_XMAS = ws(43) - 0.08
CLICKS = [ws(39), ws(40), ws(41), ws(42)]


@shot(T_LIGHTS, T_XMAS)
def s_lights(c, t):
    n = sum(1 for x in CLICKS if t >= x)
    if n == 0:
        k = Cam([(T_LIGHTS, dict(zoom=1.2, cx=540, cy=1100)), (CLICKS[0], dict(zoom=1.35, cx=600, cy=1100), 'io')]
                ).apply(c, t)
        M.kitchen(c, t)
        L.sunbeams(c, 300, 400, t, 4, 1500, '#fff3c0', 0.12, 26)
        dad(c, t, lerp(1100, 760, seg(t, T_LIGHTS, CLICKS[0])), 1.0, expr='focus', facing=-0.6,
            **S.walk_angles(t * 1.8), walk_amp=1.0)
        switch(c, 560, 1000, 0.8, True)
        tag(c, k, 'EVERY. LIGHT.', t, ws(34), 1560, '#ffffff', '#141418', 70)
        return
    rooms = (M.kitchen, M.living, M.master_bedroom, M.upstairs_hall)
    t0 = CLICKS[n - 1]
    k = Cam([(t0, dict(zoom=1.0, cx=540, cy=960)), (t0 + 0.6, dict(zoom=1.08, cx=540, cy=960), 'eout')],
            [(t0, 12, 0.2)]).apply(c, t)
    rooms[(n - 1) % 4](c, t)
    dark(c, 0.55 * seg(t, t0, t0 + 0.06))
    switch(c, 540, 960, 2.2, False)
    PK.finger(c, 600, 1180, -20, 1.6, oily=False)
    screen(c, k, lambda cc: label(cc, ('OFF.', 'CLICK.', 'CLICK.', 'CLICK.')[n - 1], W / 2, 1560, 96, '#ffffff',
                                  '#141418', (-4, 3, -3, 4)[n - 1]))


for x in CLICKS:
    sfx(x, 'switch_click', -3)
    IMPACTS.append(x + 0.01)


# ===================================================================== 5. Noon: Christmas lights. One bulb out, all out. 3 hours later. The first one.
T_LATER = ws(56) - 0.08
DARKSTR = ws(51)


@shot(T_XMAS, T_LATER)
def s_xmas(c, t):
    k = Cam([(T_XMAS, dict(zoom=1.0, cx=540, cy=1050)), (DARKSTR, dict(zoom=1.15, cx=520, cy=1000), 'io'),
             (T_LATER, dict(zoom=1.5, cx=600, cy=900), 'io')], [(DARKSTR, 10, 0.3)]).apply(c, t)
    house_dusk(c, t, lit=0.0)
    ladder(c, 760, 1560, 760)
    dad(c, t, 760, 1.0, ground=1180, expr='happy' if t < ws(47) else ('shock' if t < DARKSTR + 0.3 else 'sad'),
        facing=0.2, hr=(820, 820), hr_w=1.0, shadow=False)
    if ws(46) <= t < DARKSTR:
        c.drawCircle(720, 640, 60, S.stroke('#ff2d55', 8))
    tag(c, k, '1 BULB OUT = ALL OUT', t, DARKSTR, 1560, '#ffffff', '#ff2d55', 60)


sfx(T_XMAS + 0.05, 'jingle', -12)
sfx(DARKSTR, 'wah_wah', -8)
IMPACTS.append(DARKSTR + 0.02)

T_FIRST = ws(62) - 0.08


@shot(T_LATER, T_FIRST)
def s_later(c, t):
    k = Cam([(T_LATER, dict(zoom=1.25, cx=560, cy=1050)), (T_FIRST, dict(zoom=1.45, cx=600, cy=1000), 'io')]
            ).apply(c, t)
    u = seg(t, T_LATER, T_FIRST)
    house_dusk(c, t * 8, lit=0.0)
    dark(c, 0.35 * u)
    c.drawCircle(lerp(-200, 1300, u), lerp(300, 200, u), 90, fill('#fff3a8'))
    bulbs = int(13 * u)
    xd = lerp(930, 150, u)
    ladder(c, xd, 1560, 760)
    dad(c, t, xd, 1.0, ground=1180, expr='strain', facing=-0.5, sweat=1.0, hr=(xd - 60, 820), hr_w=1.0, shadow=False)
    secs = int(3 * 3600 * u)
    screen(c, k, lambda cc: H.timer_label(cc, '%d:%02d:%02d' % (secs // 3600, secs // 60 % 60, secs % 60), W / 2, 1560,
                                          1.0, '#ff8a3a'))


sfx(T_LATER, 'tick', -10)
sfx(T_LATER + 0.4, 'tick', -10)

BURST = ws(65)
LAND_T = BURST
REP_T0, REP_T1, REP_RATE = BURST - 0.6, BURST + 0.5, 0.85


@shot(T_FIRST, REPLAY0)
def s_first(c, t):
    k = Cam([(T_FIRST, dict(zoom=1.4, cx=220, cy=1180)), (BURST, dict(zoom=1.5, cx=200, cy=1150), 'io'),
             (BURST + 0.45, dict(zoom=0.92, cx=540, cy=930), 'eout'), (REPLAY0, dict(zoom=0.95, cx=540, cy=940))], [(BURST, 16, 0.5)]).apply(c, t)
    lit = seg(t, BURST, BURST + 0.15)
    house_dusk(c, t, lit=lit, flash=1 - seg(t, BURST, BURST + 0.5) if t >= BURST else 0)
    person(c, t, M.MOMS, 200, 1.0, G, who='mom', expr='smug', facing=-0.3, hl=(40, 1150), hl_w=1.0)
    p, j = dad(c, t, 620, 1.0, expr='dead' if t < BURST else 'shock', facing=-0.5, eye_pop=lit)
    c.drawCircle(-110, 980, 30, S.stroke('#ff2d55', 7) if t < BURST else fill('#ffd23f', 0))


sfx(BURST, 'bass_hit', -5)
sfx(BURST + 0.05, 'chime', -6)
IMPACTS.append(BURST + 0.02)


def replay_overlay(c, ts):
    if ts >= BURST:
        K.sticker(c, 'skull', 860, 700, 110 * seg(ts, BURST, BURST + 0.12, back), 10)
        label(c, 'THE FIRST. ONE.', W / 2, 1560, 78, '#ffffff', '#ff2d55', -4, seg(ts, BURST, BURST + 0.1, back))


# ===================================================================== 6. The chair, the game, asleep in ten seconds
T_ASLEEP = ws(78) - 0.08


def tv_room(c, t, lamp=1.0):
    living_warm(c, t, lamp)
    tv(c, 980, 1100, t)


@shot(REPLAY1, T_ASLEEP)
def s_chair(c, t):
    k = Cam([(REPLAY1, dict(zoom=1.3, cx=460, cy=1150)), (T_ASLEEP, dict(zoom=1.45, cx=440, cy=1150), 'io')],
            [(ws(69), 8, 0.25)]).apply(c, t)
    tv_room(c, t)
    sat = t >= ws(69)
    rec = seg(t, ws(73), ws(73) + 0.3, back)
    recliner(c, 380, G, 25 * rec)
    if sat:
        dad(c, t, 380, 1.0, seated_y=1270, expr='happy', facing=0.5, rot=-10 * rec, ll1=-80, lr1=-70, ll2=-90,
            lr2=-80)
    else:
        x = lerp(900, 400, seg(t, REPLAY1, ws(69)))
        dad(c, t, x, 1.0, expr='happy', facing=-0.5, **S.walk_angles(t * 1.8), walk_amp=1.0)


sfx(ws(69), 'thud', -8)
sfx(ws(73), 'creak', -8)

T_CHANNEL = ws(83) - 0.08


@shot(T_ASLEEP, T_CHANNEL)
def s_asleep(c, t):
    k = Cam([(T_ASLEEP, dict(zoom=2.2, cx=420, cy=1040)), (T_CHANNEL, dict(zoom=2.5, cx=420, cy=1030), 'io')]
            ).apply(c, t)
    tv_room(c, t)
    recliner(c, 380, G, 25)
    zz = seg(t, ws(80), ws(81))
    dad(c, t, 380, 1.0, seated_y=1270, expr='happy' if zz < 0.5 else 'sleep', facing=0.5, rot=-10, ll1=-80, lr1=-70,
        ll2=-90, lr2=-80, jaw=0.5 if zz >= 0.5 else 0)
    if zz >= 0.5:
        E1.zzz(c, 520, 860, t)
    n = max(0, 10 - int(10 * seg(t, T_ASLEEP, ws(82))))
    screen(c, k, lambda cc: H.timer_label(cc, '0:%02d' % n, W / 2, 1560, 1.0, '#2fbf5b'))


sfx(ws(81), 'snore', -8)


# ===================================================================== 7. "Can I change the channel?" "I'm WATCHING it!" (freeze: asleep)
@shot(T_CHANNEL, FREEZE0 + 0.001)
def s_channel(c, t):
    if t < ws(88) - 0.05:
        k = Cam([(T_CHANNEL, dict(zoom=1.35, cx=560, cy=1150)), (ws(88), dict(zoom=1.5, cx=560, cy=1140), 'io')]
                ).apply(c, t)
        tv_room(c, t)
        recliner(c, 380, G, 25)
        dad(c, t, 380, 1.0, seated_y=1270, expr='sleep', facing=0.5, rot=-10, ll1=-80, lr1=-70, ll2=-90, lr2=-80,
            jaw=0.5)
        E1.zzz(c, 520, 860, t)
        reach = seg(t, ws(85), ws(87))
        person(c, t, MAX, 700, 1.0, G, who='son', expr='happy', facing=-0.5, hl=(lerp(600, 520, reach), 1150),
               hl_w=1.0)
        return
    k = Cam([(ws(88) - 0.05, dict(zoom=2.6, cx=420, cy=1030)), (FREEZE0, dict(zoom=2.9, cx=420, cy=1030), 'io')],
            [(ws(89), 14, 0.4)]).apply(c, t)
    tv_room(c, t)
    recliner(c, 380, G, 25)
    dad(c, t, 380, 1.0, seated_y=1270, expr='sleep', facing=0.5, rot=-10, ll1=-80, lr1=-70, ll2=-90, lr2=-80,
        talk_now=True, al1=-120, al2=-150)


sfx(ws(89), 'bass_hit', -6)
IMPACTS.append(ws(89) + 0.02)
FREEZE_FOCUS = (420, 1030)
FREEZE_LABEL = 'HE WAS ASLEEP.'


# ===================================================================== 8. Next morning: me again. "Dad, I'm hungry." "Hi Hungry, I'm Dad."
T_HUNGRY = ws(97) - 0.08
POOF_T = ws(94)


@shot(FREEZE1, T_HUNGRY)
def s_morning(c, t):
    k = Cam([(FREEZE1, dict(zoom=1.4, cx=420, cy=1150)), (T_HUNGRY, dict(zoom=1.55, cx=420, cy=1140), 'io')],
            [(POOF_T, 8, 0.3)]).apply(c, t)
    PK.f_bedroom(c, t)
    L.sunbeams(c, 860, 380, t, 4, 1500, '#fff3c0', 0.16, 26)
    if t < POOF_T:
        dad(c, t, 420, 1.0, expr='sleep', facing=0.3)
    else:
        person(c, t, M.BOY, 420, 1.0, G, expr='shock' if t < POOF_T + 0.4 else 'happy', facing=0.3,
               hr=(520, 1000), hr_w=seg(t, POOF_T + 0.3, POOF_T + 0.6))
    E1.poof(c, 420, 1150, 260, seg(t, POOF_T, POOF_T + 0.5), '#bfe6ff')
    L.dust(c, t, 0, 1080, 500, 1500)
    tag(c, k, 'ME AGAIN!', t, POOF_T + 0.3, 1560, '#ffffff', '#2fbf71', 70)


sfx(POOF_T, 'poof_big', -4)

T_JOKE = ws(100) - 0.06


@shot(T_HUNGRY, T_JOKE)
def s_hungry(c, t):
    k = Cam([(T_HUNGRY, dict(zoom=1.3, cx=540, cy=1150)), (T_JOKE, dict(zoom=1.42, cx=560, cy=1140), 'io')]
            ).apply(c, t)
    M.kitchen(c, t)
    L.sunbeams(c, 310, 420, t, 4, 1500, '#fff3c0', 0.14, 26)
    person(c, t, M.BOY, 330, 1.0, G, who='kid', expr='sad', facing=0.5, hl=(300, 1250), hl_w=1.0)
    p, j = person(c, t, DAD, 780, 1.0, G, expr='normal', facing=-0.5, hr=(700, 1150), hr_w=1.0)
    L.moustache(c, j, 1.0, -0.5)
    L.glasses(c, j, 1.0, -0.5)
    M.mug(c, 690, 1160, 0.8, 1.0, t, '#2fbf71', 'DAD')


T_SEND = ws(104) - 0.08
GROAN = we(103) + 0.05


@shot(T_JOKE, T_SEND)
def s_joke(c, t):
    k = Cam([(T_JOKE, dict(zoom=2.6, cx=780, cy=1080)), (GROAN - 0.05, dict(zoom=2.8, cx=780, cy=1070), 'io'),
             (GROAN, dict(zoom=1.3, cx=560, cy=1150)), (T_SEND, dict(zoom=1.4, cx=560, cy=1150), 'io')],
            [(GROAN, 10, 0.3)]).apply(c, t)
    M.kitchen(c, t)
    L.sunbeams(c, 310, 420, t, 4, 1500, '#fff3c0', 0.14, 26)
    person(c, t, M.BOY, 330, 1.0, G, expr='deadpan' if t >= GROAN else 'sad', facing=0.5,
           hr=(360, 1040) if t >= GROAN else None, hr_w=1.0 if t >= GROAN else 0.0)
    p, j = person(c, t, DAD, 780, 1.0, G, who='dad', expr='grin' if t < GROAN else 'excited', facing=-0.5,
                  hr=(700, 1150), hr_w=1.0)
    L.moustache(c, j, 1.0, -0.5)
    L.glasses(c, j, 1.0, -0.5)
    M.mug(c, 690, 1160, 0.8, 1.0, t, '#2fbf71', 'DAD')
    if t >= GROAN:
        S.sparkle(c, 820, 980, 40 * seg(t, GROAN, GROAN + 0.2, back), '#ffd23f')
        tag(c, k, 'DAD JOKE', t, GROAN, 1560, '#141418', '#ffd23f', 76, -4)


sfx(GROAN, 'rimshot', -4)
IMPACTS.append(GROAN + 0.02)


@shot(T_SEND, END0 + 0.01)
def s_send(c, t):
    k = Cam([(T_SEND, dict(zoom=1.4, cx=560, cy=1150)), (END0, dict(zoom=1.6, cx=580, cy=1130), 'io')]).apply(c, t)
    M.kitchen(c, t)
    L.sunbeams(c, 310, 420, t, 4, 1500, '#fff3c0', 0.14, 26)
    person(c, t, M.BOY, 430, 1.0, G, expr='happy', facing=0.5, hr=(560, 1160), hr_w=1.0, arms_front=True)
    p, j = person(c, t, DAD, 680, 1.0, G, expr='happy', facing=-0.4, hl=(560, 1150), hl_w=1.0, arms_front=True)
    L.moustache(c, j, 1.0, -0.4)
    L.glasses(c, j, 1.0, -0.4)
    for i in range(4):
        u = ((t - T_SEND) * 0.7 + i * 0.25) % 1.0
        S.heart(c, 560 + math.sin(i * 2 + t) * 160, 1000 - 400 * u, 22)
    tag(c, k, 'SEND THIS TO YOUR DAD', t, ws(104), 1560, '#ffffff', '#ff2d55', 62, -3)


STICKERS += [(ws(32) + 0.1, T_LIGHTS, 'laugh', 860, 660, 105, -8),
             (ws(104), END0, 'heart', 860, 660, 110, 10)]


def end_card(c, t):
    u = seg(t, END0, END0 + 0.25, back)
    c.drawRect(skia.Rect.MakeXYWH(0, 0, W, Hh), fill('#000000', 0.35 * clamp((t - END0) / 0.25)))
    c.save()
    c.translate(W / 2, 760)
    c.scale(u, u)
    S.text(c, 'I WOKE UP AS', 0, -60, 100, '#ffffff', outline=18)
    S.text(c, 'MY DAD', 0, 100, 150, '#8fe0ff', outline=24)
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
