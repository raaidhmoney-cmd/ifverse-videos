"""I WOKE UP AS MY FRIEND'S PHONE - every shot keyed to the narration (same engine and look as the Girl video,
bright Billionaire-level light). A whole new world: the friend's room, bathroom, kitchen, the school bus, the
classroom, the hallway, the schoolyard. No Mom faint, no hero house. ~25 shots, a punch on every joke, a freeze on
"Not recognized" and a slow-mo replay of the drop."""
import json
import math
import sys

sys.path.insert(0, '/home/claude/stick')
sys.path.insert(0, '/home/claude/stick/ghost')
sys.path.insert(0, '/home/claude/stick/hero')
sys.path.insert(0, '/home/claude/stick/phone')
import skia  # noqa: E402

import ep as E1  # noqa: E402
import gw_kit as GW  # noqa: E402
import hero_kit as H  # noqa: E402
import kit as K  # noqa: E402
import phone_kit as PK  # noqa: E402
import stick as S  # noqa: E402
from stick import Cam, back, clamp, eout, fill, figure, io, lerp, seg  # noqa: E402

VO = '/home/claude/stick/phone/vo/'
WD = json.load(open(VO + 'words_final.json'))
META = json.load(open(VO + 'meta.json'))
TOTAL = META['total']
FREEZE0, FREEZE1 = META['freeze0'], META['freeze1']
REPLAY0, REPLAY1 = META['replay0'], META['replay1']
END0 = META['end0']


def ws(i):
    return WD[i]['s']


def we(i):
    return WD[i]['e']


SHOTS = []
EVENTS = []
IN_REPLAY = [False]
IMPACTS = []
STICKERS = []


def shot(t0, t1):
    def deco(fn):
        def run(c, t):
            PK.CLOCK[0] = clk(t)
            return fn(c, t)
        run.__name__ = fn.__name__
        SHOTS.append((t0, t1, run))
        return fn
    return deco


def clk(t):
    """The time of day on the phone, so the day moves forward with the story."""
    out = '6:00'
    for t0, s_ in ((FREEZE1, '6:40'), (T_BFAST, '7:15'), (T_REELS, '7:40'), (T_LIFE, '8:05'), (T_POCKET, '9:10'),
                   (T_MOM, '10:20'), (T_TEXT, '12:30'), (REPLAY1, '8:05'), (T_RENAME, '8:06')):
        if t >= t0:
            out = s_
    return out


def sfx(t, name, g=0.0):
    EVENTS.append((t, name, g))


P = E1.P
J = E1.joints_of
G = PK.G
shadow = E1.shadow
W, Hh = S.W, S.H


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
    """A big screen-space label (low on the screen, above the Shorts buttons) that pops in at t0."""
    if t < t0 or IN_REPLAY[0]:
        return
    screen(c, k, lambda cc: label(cc, txt, W / 2, y, size, col, bg, rot, seg(t, t0, t0 + 0.16, back)))


def burst(c, x, y, u, r0=180, r1=620, col='#ffe066'):
    if not 0 <= u < 1:
        return
    r = lerp(r0, r1, eout(u))
    c.drawCircle(x, y, r, S.stroke(col, 18 * (1 - u) + 2, 1 - u))
    c.drawCircle(x, y, r * 0.78, S.stroke('#ffffff', 8 * (1 - u) + 1, 0.8 * (1 - u)))


def wob(t, a=3.0, b=14.0):
    """Hand-held feel for the phone close-ups: a small tilt and bob."""
    return a * math.sin(t * 2.3) + 0.6 * a * math.sin(t * 5.1 + 1.0), b * math.sin(t * 1.9 + 0.5)


def comic_bubble(c, x, y, w, h, txt, size, u, tail=(0, 1), col='#ffffff'):
    if u <= 0:
        return
    c.save()
    c.translate(x, y)
    c.scale(u, u)
    pts = []
    n = 22
    for i in range(n):
        a = i / n * math.tau
        r = 1.0 + (0.12 if i % 2 else 0.0)
        pts.append((math.cos(a) * w / 2 * r, math.sin(a) * h / 2 * r))
    S.shape(c, pts, col, 8)
    S.shape(c, [(-30 + tail[0] * 40, h / 2 - 10), (tail[0] * 120, h / 2 + 90 * tail[1]), (30 + tail[0] * 40,
                                                                                         h / 2 - 10)], col, 8)
    S.text(c, txt, 0, size * 0.35, size, '#ff2d2d', outline=0)
    c.restore()


def fr(c, t, x, s=1.0, ground=G, expr='normal', facing=0.3, cap_on=True, hold=None, ph=None, ph_s=0.2,
       seat=None, **kw):
    """The friend. hold: 'chest' (phone in both hands, screen to us), 'ear', or None. seat: hip y when seated."""
    if seat is not None:
        p = PK.seated(PK.FRIEND, x, seat, s, expr=expr, facing=facing)
        p.update(kw)
    else:
        p = PK.friend_pose(x, s, ground, expr=expr, facing=facing, **kw)
    j0 = J(p)
    px = py = None
    f = 1 if facing >= 0 else -1
    if hold == 'chest':
        px, py = j0['sh'][0] + f * 40 * s, j0['sh'][1] + 64 * s
        p.update(hr=(px + 18 * s, py + 44 * s), hl=(px - 18 * s, py + 44 * s), hr_w=1.0, hl_w=1.0, arms_front=True)
    elif hold == 'ear':
        px, py = j0['head'][0] + f * 50 * s, j0['head'][1] + 12 * s
        p.update(hr=(px, py + 34 * s), hr_w=1.0)
    j = J(p)
    if seat is None:
        shadow(c, x, ground, 120 * s)
    figure(c, p, t, j)
    if cap_on:
        PK.cap(c, p, j)
    if hold and ph is not None:
        PK.phone(c, px, py, ph_s * s, t, **ph)
    return p, j, (px, py)


def hero(c, t, x, s=1.0, ground=G, expr='happy', facing=0.3, **kw):
    p = P(x=x, y=0, s=s, ground=ground, expr=expr, facing=facing, **PK.HERO)
    p.update(kw)
    shadow(c, x, ground, 120 * s)
    j = J(p)
    figure(c, p, t, j)
    return p, j


# ================================================================================ 1. HOOK: his friend's phone at 6 AM
T_TEASE = ws(10) - 0.1
DRIP0 = 1.45
SPLAT = 1.85


@shot(0.0, T_TEASE)
def s_hook(c, t):
    k = Cam([(0.0, dict(zoom=1.55, cx=560, cy=1150)), (0.6, dict(zoom=1.74, cx=560, cy=1165), 'eout'),
             (T_TEASE, dict(zoom=1.88, cx=560, cy=1170), 'io')],
            [(0.0, 10, 0.35), (SPLAT, 12, 0.35)]).apply(c, t)
    PK.f_bedroom(c, t)
    sway = math.sin(t * 3.0) * 9
    R = 2.4 * 58
    PK.morning_face(c, t, 520 + sway, 1000, 2.4, 'sleep' if t < 1.0 else 'yawn', -8 + sway * 0.5,
                    drool=0.0)
    expr = 'panic' if t < 1.2 else ('scream' if t < SPLAT else 'dead')
    PK.phone(c, 560, 1235, 0.5, t, expr=expr, look=(-0.2, -0.8) if t < SPLAT else (0, 0),
             shake=1.0 if t < SPLAT else 0.15, sweat=1.0 if t < SPLAT else 0.0, banner_txt='Alarm  6:00',
             banner_u=seg(t, 0.1, 0.4))
    mx, my = 520 + sway + 6, 1000 + R * 0.5
    if t < SPLAT:
        u = seg(t, 0.15, DRIP0)
        dl = 30 + 70 * u
        c.drawLine(mx, my, mx, my + dl, S.stroke('#7fc8ff', 13, 0.95))
        dy = my + dl if t < DRIP0 else my + dl + 3000 * (t - DRIP0) ** 2
        c.drawCircle(mx, min(dy, 1175), 15 + 7 * u, fill('#7fc8ff', 0.95))
        c.drawCircle(mx - 5, min(dy, 1175) - 6, 5, fill('#ffffff', 0.9))
    else:
        u = seg(t, SPLAT, SPLAT + 0.12, back)
        S.oval(c, mx, 1180, 56 * u, 32 * u, '#7fc8ff', 0, alpha=0.9)
        for d in (-1, 1):
            c.drawCircle(mx + d * 62 * u, 1166, 12 * u, fill('#7fc8ff', 0.9))
            c.drawCircle(mx + d * 30 * u, 1150, 8 * u, fill('#7fc8ff', 0.9))
    tag(c, k, "HE DOESN'T KNOW IT'S ME", t, -0.2, 1540, '#ffd23f', '#141418', 58)


sfx(0.0, 'vibrate', -6)
sfx(0.05, 'alarm', -13)
sfx(1.0, 'yawn', -8)
sfx(SPLAT, 'squish', -4)


# ================================================================================ 2. ...what he really thinks of me
T_UNLOCK = ws(19) - 0.1


@shot(T_TEASE, T_UNLOCK)
def s_tease(c, t):
    k = Cam([(T_TEASE, dict(zoom=1.0, cx=540, cy=960)), (T_UNLOCK, dict(zoom=1.1, cx=540, cy=980), 'io')],
            [(ws(15), 6, 0.2)]).apply(c, t)
    PK.bokeh_bg(c, t, '#7b5cff', '#ff8fb8')
    a, dy = wob(t, 4.0, 18.0)
    PK.phone(c, 540, 1070 + dy, 1.55, t, ang=-3 + a, mode='contact')
    for x, y, d in ((200, 760, 0.0), (880, 820, 0.3), (230, 1380, 0.6)):
        sc = seg(t, T_TEASE + d * 0.5, T_TEASE + d * 0.5 + 0.2, back)
        if sc > 0.02:
            S.icon(c, '?', x, y, sc, t)
    tag(c, k, 'MY NAME IN HIS PHONE...', t, T_TEASE + 0.1, 1560, '#ffffff', '#ff2d55', 54)


sfx(T_TEASE, 'sting', -9)


# ================================================================================ 3. Face unlock. His morning face? Not recognized.
T_POV = ws(21) - 0.1
NOT_T = ws(24)
BED_X = 60


@shot(T_UNLOCK, T_POV)
def s_unlock(c, t):
    Cam([(T_UNLOCK, dict(zoom=1.45, cx=230, cy=1080)), (T_POV, dict(zoom=1.6, cx=200, cy=1060), 'io')]).apply(c, t)
    PK.f_bedroom(c, t)
    p, j, (px, py) = fr(c, t, BED_X, 1.0, expr='sleep', facing=0.5, cap_on=False, seat=1300, hold=None,
                        hr=(BED_X + 120, 1080), hr_w=1.0, hl=(BED_X + 90, 1110), hl_w=1.0, arms_front=True)
    PK.morning_face(c, t, j['head'][0], j['head'][1], 1.0, 'sleep', -4, drool=0.6)
    K.blanket(c, -260, 330, 1290, 0.0, '#2fbf71', 0.0)
    ph = seg(t, T_UNLOCK, T_UNLOCK + 0.3, eout)
    PK.phone(c, BED_X + 160, lerp(1200, 1060, ph), 0.22, t, ang=-10, back=True)


sfx(T_UNLOCK, 'phone_blip', -10)


@shot(T_POV, FREEZE0 + 0.001)
def s_pov(c, t):
    k = Cam([(T_POV, dict(zoom=1.0, cx=540, cy=960)), (FREEZE0, dict(zoom=1.12, cx=540, cy=990), 'io')],
            [(NOT_T, 14, 0.35)]).apply(c, t)
    c.save()
    c.translate(0, 320)
    PK.f_bedroom(c, t)
    c.restore()
    c.drawRect(skia.Rect.MakeLTRB(-600, -800, 1700, 2800), fill('#000000', 0.07))
    fail = seg(t, NOT_T, NOT_T + 0.1)
    PK.morning_face(c, t, 540 + math.sin(t * 2.6) * 26, 1010 + math.sin(t * 1.7) * 14, 5.0,
                    'yawn' if t < NOT_T else 'confused', -6 + math.sin(t * 2) * 5, drool=1.0)
    PK.scan_brackets(c, 540, 1010, 380, 1.0, fail, t)
    tag(c, k, 'NOT RECOGNIZED', t, NOT_T, 1560, '#ffffff', '#ff2d2d', 76, -4)


sfx(T_POV + 0.05, 'phone_blip', -12)
sfx(NOT_T, 'unlock_fail', -3)
IMPACTS.append(NOT_T + 0.02)
FREEZE_FOCUS = (540, 1000)


# ================================================================================ 4. Toilet: forty minutes.
T_SEARCH = ws(29) - 0.1
FORTY = ws(27)


@shot(FREEZE1, T_SEARCH)
def s_toilet(c, t):
    k = Cam([(FREEZE1, dict(zoom=1.3, cx=540, cy=1150)), (T_SEARCH, dict(zoom=1.5, cx=530, cy=1130), 'io')],
            [(FORTY, 6, 0.2)]).apply(c, t)
    PK.bathroom(c, t)
    GW.wall_clock(c, 260, 640, 70, t, spin=seg(t, FREEZE1, T_SEARCH) * 0.7)
    swing = math.sin(t * 7) * 12
    fr(c, t, 520, 1.0, expr='grin' if t < FORTY else 'blank', facing=0.0, cap_on=False, seat=PK.TOILET_SEAT,
       hold='chest', ph=dict(mode='reels', scroll=(t - FREEZE1) * 3), ph_s=0.2, ll1=-30 + swing, lr1=30 - swing)
    mins = int(40 * seg(t, FREEZE1 + 0.1, FORTY + 0.5))
    screen(c, k, lambda cc: H.timer_label(cc, '%d MIN' % mins, W / 2, 1540, 1.0, '#ff8a00'))


sfx(FREEZE1 + 0.05, 'tick', -12)
sfx(FREEZE1 + 0.35, 'tick', -12)
sfx(FORTY, 'tick', -9)
sfx(we(28) + 0.05, 'flush', -12)


# ================================================================================ 5. He deleted his search: "how to look cool."
T_REMEMBER = ws(37) - 0.1
DEL_T = ws(30)
COOL = ws(33)


@shot(T_SEARCH, T_REMEMBER)
def s_search(c, t):
    k = Cam([(T_SEARCH, dict(zoom=1.0, cx=540, cy=960)), (T_REMEMBER, dict(zoom=1.12, cx=540, cy=920), 'io')],
            [(DEL_T, 6, 0.2)]).apply(c, t)
    PK.bokeh_bg(c, t, '#1fae6b', '#5ad1ff')
    cleared = seg(t, DEL_T + 0.15, DEL_T + 0.9)
    a, dy = wob(t, 3.0, 16.0)
    PK.phone(c, 540, 1060 + dy, 1.6, t, mode='search', typed=seg(t, T_SEARCH, DEL_T - 0.2), cleared=cleared,
             ang=2 + a)
    fx = lerp(1200, 620, seg(t, DEL_T - 0.5, DEL_T, eout)) if t < DEL_T + 0.4 else lerp(620, 1200,
                                                                                        seg(t, DEL_T + 0.4,
                                                                                            DEL_T + 0.7))
    PK.finger(c, fx, 1520, -30, 1.3, oily=False)
    tag(c, k, '"HOW TO LOOK COOL"', t, COOL, 1560, '#141418', '#ffd23f', 62)


sfx(DEL_T, 'key_tap', -6)
sfx(DEL_T + 0.15, 'trash', -6)


# ================================================================================ 6. I remember everything!
T_BFAST = ws(40) - 0.1
EVERY = ws(39)


@shot(T_REMEMBER, T_BFAST)
def s_remember(c, t):
    k = Cam([(T_REMEMBER, dict(zoom=1.0, cx=540, cy=960)), (T_BFAST, dict(zoom=1.15, cx=540, cy=980), 'io')],
            [(EVERY, 16, 0.4)]).apply(c, t)
    PK.bokeh_bg(c, t, '#ff3b30', '#ffb02e')
    u = seg(t, T_REMEMBER, T_BFAST)
    for i in range(14):
        a = i * 2.4 + t * 0.6
        d = 300 + 420 * ((u * 1.3 + i * 0.07) % 1.0)
        x, y = 540 + math.cos(a) * d, 1040 + math.sin(a) * d * 1.1
        label(c, 'how to look cool', x, y, 30, '#141418', '#ffffff', (i % 5 - 2) * 6, 0.8)
    burst(c, 540, 1040, seg(t, EVERY, EVERY + 0.5), 300, 900)
    PK.phone(c, 540, 1060, 1.7, t, expr='angry', shake=1.0, ang=math.sin(t * 30) * 1.5)


sfx(EVERY, 'bass_hit', -5)
IMPACTS.append(EVERY + 0.02)


# ================================================================================ 7. Breakfast: pizza fingers on my face.
T_REELS = ws(46) - 0.1
FING_T = ws(42) - 0.08


@shot(T_BFAST, FING_T)
def s_bfast(c, t):
    Cam([(T_BFAST, dict(zoom=1.3, cx=560, cy=1150)), (FING_T, dict(zoom=1.42, cx=600, cy=1170), 'io')]).apply(c, t)
    PK.kitchen(c, t)
    PK.chair_front(c, 600, 1400, 1.0, '#ff8a3a')
    p, j, _ = fr(c, t, 600, 1.0, expr='happy', facing=-0.2, seat=1390,
                 hr=(640, 1180), hr_w=1.0, hl=(520, 1300), hl_w=1.0, arms_front=True)
    PK.slice_(c, j['handr'][0] + 4, j['handr'][1] + 6, 0.9, -20 + math.sin(t * 6) * 8, bitten=seg(t, T_BFAST,
                                                                                                 FING_T))
    top = 1330
    PK.table_top(c, 280, 900, top)
    PK.pizza_box(c, 420, top, 0.9)
    PK.phone(c, 720, top - 70, 0.22, t, ang=8, expr='worried')


@shot(FING_T, T_REELS)
def s_finger(c, t):
    Cam([(FING_T, dict(zoom=1.0, cx=540, cy=960)), (T_REELS, dict(zoom=1.1, cx=540, cy=990), 'io')]).apply(c, t)
    PK.bokeh_bg(c, t, '#ffb02e', '#ff6b6b')
    oil = seg(t, FING_T + 0.1, FING_T + 0.9)
    a, dy = wob(t)
    PK.phone(c, 540, 1060 + dy, 1.65, t, expr='pain' if t > FING_T + 0.2 else 'shock', oil=oil, ang=-2 + a)
    fx = lerp(1000, 120, seg(t, FING_T + 0.05, FING_T + 0.95, io))
    PK.finger(c, fx, 900 + 300 * seg(t, FING_T + 0.05, FING_T + 0.95), 20, 1.5, oily=True)


sfx(FING_T + 0.1, 'rub', -8)
sfx(FING_T + 0.5, 'squish', -10)


# ================================================================================ 8. A hundred reels.
T_LIFE = ws(49) - 0.1


@shot(T_REELS, T_LIFE)
def s_reels(c, t):
    k = Cam([(T_REELS, dict(zoom=1.32, cx=540, cy=1170)), (T_LIFE, dict(zoom=1.5, cx=545, cy=1150), 'io')],
            [(ws(47), 6, 0.2)]).apply(c, t)
    PK.bus_inside(c, t, 1.0)
    for x, kk in ((150, 1), (930, 3)):
        PK.bus_seat(c, x, 1170, 280, '#2f9e6b')
        p = P(s=0.95, expr='happy', facing=0.2 if x < 540 else -0.2, **PK.KIDS[kk])
        S.head_only(c, p, x, 1115 + math.sin(t * 3 + x) * 4, 0, t)
    PK.bus_seat(c, 540, 1150, 300, '#2f9e6b')
    n = int(lerp(1, 100, seg(t, T_REELS + 0.1, T_LIFE - 0.15)))
    fr(c, t, 540, 1.0, expr='grin' if n < 60 else 'dizzy', facing=0.0, seat=1330, hold='chest',
       ph=dict(mode='reels', scroll=(t - T_REELS) * 9, heat=seg(t, T_REELS, T_LIFE)), ph_s=0.22)
    tag(c, k, 'REEL #%d' % n, t, T_REELS + 0.05, 1540, '#ffffff', '#7b5cff', 64, 0)


for i in range(7):
    sfx(T_REELS + 0.1 + i * 0.22, 'swish', -16)


# ================================================================================ 9. Bro, I'm a phone, not your life support!
T_POCKET = ws(57) - 0.1
SUPPORT = ws(56)


@shot(T_LIFE, T_POCKET)
def s_life(c, t):
    k = Cam([(T_LIFE, dict(zoom=1.0, cx=540, cy=960)), (T_POCKET, dict(zoom=1.14, cx=540, cy=980), 'io')],
            [(SUPPORT, 12, 0.3)]).apply(c, t)
    PK.bokeh_bg(c, t, '#e03a52', '#ffb02e')
    a, dy = wob(t, 3.0, 16.0)
    PK.phone(c, 540, 1080 + dy, 1.6, t, ang=a, expr='dizzy' if t < SUPPORT else 'angry', heat=1.0, batt=0.04,
             banner_txt='Battery 3%', banner_u=seg(t, T_LIFE + 0.2, T_LIFE + 0.5), sweat=1.0,
             shake=0.3 if t < SUPPORT else 0.9)
    base = 1430
    pts = []
    ph = (t * 1.6) % 1.0
    for i in range(61):
        x = 330 + i * 7
        u = i / 60.0
        d = u - ph
        y = base - (90 * math.exp(-(d * 18) ** 2) if abs(d) < 0.2 else 0)
        pts.append((x, y))
    c.drawPath(S.path_of(pts), S.stroke('#35ff7a', 8))


sfx(T_LIFE + 0.05, 'ecg', -8)
sfx(T_LIFE + 0.3, 'sizzle', -14)
sfx(SUPPORT, 'bass_hit', -9)


# ================================================================================ 10. Back pocket. Then he sat on me.
T_SIT = ws(59) - 0.1
SAT_T = ws(61)
T_MOM = ws(64) - 0.1
CHAIR_X = 520


@shot(T_POCKET, T_SIT)
def s_pocket(c, t):
    Cam([(T_POCKET, dict(zoom=1.8, cx=580, cy=1290)), (T_SIT, dict(zoom=2.0, cx=590, cy=1320), 'io')]).apply(c, t)
    PK.classroom(c, t)
    p, j, _ = fr(c, t, 520, 1.0, expr='happy', facing=-0.7, hr=(600, 1330), hr_w=1.0)
    u = seg(t, T_POCKET, T_POCKET + 0.35, eout)
    hx, hy = j['hip'][0] + 30, j['hip'][1] + 30
    PK.phone(c, hx, lerp(hy - 90, hy, u), 0.17, t, ang=8, expr='worried', look=(0.5, -0.4))
    S.rrect(c, hx - 34, hy + 4, 68, 70, 10, PK.FRIEND['pants'], 5)
    c.drawLine(hx - 28, hy + 14, hx + 28, hy + 14, S.stroke('#ffb347', 3))


sfx(T_POCKET + 0.1, 'fwump', -10)


@shot(T_SIT, T_MOM)
def s_sit(c, t):
    if t < SAT_T:
        Cam([(T_SIT, dict(zoom=1.25, cx=540, cy=1170)), (SAT_T, dict(zoom=1.35, cx=540, cy=1200), 'io')]
            ).apply(c, t)
        PK.classroom(c, t)
        PK.chair_front(c, CHAIR_X, 1400)
        u = seg(t, T_SIT + 0.25, SAT_T, io)
        if u <= 0:
            fr(c, t, CHAIR_X, 1.0, expr='happy', facing=0.0)
        else:
            fr(c, t, CHAIR_X, 1.0, expr='smile', facing=0.0, seat=lerp(1390, 1400, u))
        return
    k = Cam([(SAT_T, dict(zoom=1.0, cx=540, cy=960)), (T_MOM, dict(zoom=1.1, cx=540, cy=1000), 'io')],
            [(SAT_T, 20, 0.45)]).apply(c, t)
    PK.pocket(c, t, light=0.75)
    sq = lerp(0.6, 0.78, seg(t, SAT_T + 0.15, SAT_T + 0.6))
    PK.phone(c, 540, 1060, 1.6, t, expr='pain', squash=sq, sweat=1.0, ang=-4)
    for i in range(3):
        x0 = 330 + i * 190
        pts = [(x0 + math.sin(t * 5 + i + yy * 0.02) * 22, 760 - yy) for yy in range(0, 260, 20)]
        c.drawPath(S.path_of(pts, False, 0.3), S.stroke('#9be36b', 10, 0.8))
    tag(c, k, 'SQUISH!', t, SAT_T + 0.02, 1580, '#ffffff', '#ff2d55', 80, 5)


sfx(SAT_T, 'thud', -2)
sfx(SAT_T + 0.04, 'squish', -4)
sfx(SAT_T + 0.2, 'oof', -7)
IMPACTS.append(SAT_T + 0.02)


# ================================================================================ 11. His mom called eleven times. He said "No signal." Five bars!
T_NOSIG = ws(69) - 0.1
ELEVEN = ws(67)
T_BARS = ws(73) - 0.1
T_TEXT = ws(75) - 0.1


@shot(T_MOM, T_NOSIG)
def s_mom(c, t):
    if t < ELEVEN - 0.05:
        Cam([(T_MOM, dict(zoom=1.35, cx=560, cy=1100)), (ELEVEN, dict(zoom=1.5, cx=580, cy=1090), 'io')]
            ).apply(c, t)
        PK.hallway(c, t)
        missed = int(seg(t, T_MOM + 0.1, ELEVEN) * 8)
        fr(c, t, 540, 1.0, expr='smug', facing=0.2, hold='chest',
           ph=dict(mode='call', missed=missed, shake=0.5), ph_s=0.24)
        return
    k = Cam([(ELEVEN - 0.05, dict(zoom=1.0, cx=540, cy=960)), (T_NOSIG, dict(zoom=1.1, cx=540, cy=980), 'io')]
            ).apply(c, t)
    PK.bokeh_bg(c, t, '#2fbf71', '#1f8a5f')
    missed = 8 + int(seg(t, ELEVEN - 0.05, ELEVEN + 0.4) * 3)
    a, dy = wob(t, 4.0, 16.0)
    PK.phone(c, 540, 1060 + dy, 1.6, t, mode='call', missed=missed, shake=0.8, ang=2 + a)
    tag(c, k, 'x11', t, ELEVEN + 0.1, 1560, '#ffffff', '#ff3b30', 84, -6)


sfx(T_MOM, 'ringtone', -12)
for i in range(4):
    sfx(T_MOM + 0.25 + i * 0.3, 'phone_blip', -13)
sfx(ELEVEN, 'buzz', -10)


@shot(T_NOSIG, T_BARS)
def s_nosig(c, t):
    k = Cam([(T_NOSIG, dict(zoom=1.55, cx=600, cy=1060)), (T_BARS, dict(zoom=1.7, cx=610, cy=1050), 'io')]).apply(c, t)
    PK.hallway(c, t)
    p, j, _ = fr(c, t, 560, 1.0, expr='worried' if t < ws(71) else 'smug', facing=0.5, hold='ear',
                 ph=dict(back=True, ang=80), ph_s=0.2)
    u = seg(t, ws(71) - 0.05, ws(71) + 0.12, back)
    comic_bubble(c, 700, 880, 300, 150, 'NO SIGNAL!', 44, u, tail=(-1, 1))


sfx(T_NOSIG + 0.05, 'phone_blip', -10)


@shot(T_BARS, T_TEXT)
def s_bars(c, t):
    k = Cam([(T_BARS, dict(zoom=1.0, cx=540, cy=960)), (T_TEXT, dict(zoom=1.16, cx=560, cy=900), 'io')],
            [(ws(73), 10, 0.3)]).apply(c, t)
    PK.bokeh_bg(c, t, '#2f6bff', '#7b5cff')
    PK.phone(c, 430, 1456, 3.0, t, expr='deadpan', look=(0.6, -0.6), ang=0)
    for i in range(5):
        S.sparkle(c, 430 + 3.0 * (31 + i * 8), 1456 - 3.0 * 258,
                  30 * seg(t, ws(73) + i * 0.04, ws(73) + i * 0.04 + 0.15, back), '#ffffff')
    tag(c, k, 'FULL SIGNAL', t, ws(73), 1030, '#141418', '#35ff7a', 72, 3)


sfx(ws(73), 'gasp_ding', -6)
sfx(we(74) + 0.15, 'rimshot', -9)
IMPACTS.append(ws(73) + 0.02)


# ================================================================================ 12. He texted me: "Bro, where are you?" I was in his hand.
T_HAND = ws(82) - 0.1
SENT = we(81) + 0.15


@shot(T_TEXT, T_HAND)
def s_text(c, t):
    Cam([(T_TEXT, dict(zoom=1.0, cx=540, cy=960)), (T_HAND, dict(zoom=1.12, cx=540, cy=1040), 'io')]).apply(c, t)
    PK.bokeh_bg(c, t, '#5ad1ff', '#bfe8ff')
    typed = seg(t, ws(78), we(81))
    a, dy = wob(t, 3.0, 16.0)
    PK.phone(c, 540, 1100 + dy, 1.7, t, mode='chat', name=None, typed=typed, sent=seg(t, SENT, SENT + 0.25), ang=a)
    if t < SENT:
        PK.finger(c, 640 + math.sin(t * 26) * 70, 1530 + abs(math.sin(t * 13)) * 40, -18, 1.3, oily=False)


for i in range(6):
    sfx(ws(78) + i * 0.13, 'key_tap', -9)
sfx(SENT, 'send', -7)


@shot(T_HAND, ws(87) - 0.1)
def s_hand(c, t):
    k = Cam([(T_HAND, dict(zoom=1.3, cx=540, cy=1080)), (ws(87) - 0.1, dict(zoom=1.48, cx=540, cy=1060), 'io')]
            ).apply(c, t)
    H.school_front(c, t)
    look = 0.8 * math.sin((t - T_HAND) * 6)
    p, j, (px, py) = fr(c, t, 540, 1.0, expr='worried', facing=look, hold='chest',
                        ph=dict(expr='gasp', look=(0, -0.8), shake=0.4), ph_s=0.26)
    if t >= ws(85):
        u = seg(t, ws(85), ws(85) + 0.15, back)
        screen(c, k, lambda cc: label(cc, "I'M RIGHT HERE!", W / 2 + 160, 1560, 56, '#141418', '#ffd23f', 4, u))


sfx(ws(85), 'boink', -8)


# ================================================================================ 13. My name in his phone? "Don't Answer."
T_NAME = ws(87) - 0.1
NAME_T = ws(92)
T_YELL = ws(94) - 0.1
CRY_T = we(93) + 0.15


@shot(T_NAME, T_YELL)
def s_name(c, t):
    if t < CRY_T:
        u = seg(t, T_NAME, NAME_T - 0.05, io)
        k = Cam([(T_NAME, dict(zoom=1.0, cx=540, cy=1150)), (NAME_T - 0.05, dict(zoom=1.55, cx=470, cy=640), 'io'),
                 (CRY_T, dict(zoom=1.62, cx=470, cy=640))], [(NAME_T, 12, 0.35)]).apply(c, t)
        PK.bokeh_bg(c, t, '#6a4fe0', '#b38cff')
        PK.phone(c, 540, 1100, 1.7, t, mode='chat', name="Don't Answer" if t >= NAME_T else None, typed=1.0,
                 sent=1.0, kb=False)
        tag(c, k, "DON'T ANSWER", t, NAME_T, 1560, '#ffffff', '#ff2d2d', 84, -4)
        return
    k = Cam([(CRY_T, dict(zoom=1.0, cx=540, cy=960)), (T_YELL, dict(zoom=1.12, cx=540, cy=980), 'io')]).apply(c, t)
    PK.bokeh_bg(c, t, '#4f6bff', '#9ad7ff')
    a, dy = wob(t, 4.0, 20.0)
    PK.phone(c, 540, 1080 + dy, 1.7, t, expr='cry', cry=1.0, ang=a)


sfx(NAME_T, 'sting', -6)
sfx(NAME_T + 0.15, 'wah_wah', -7)
IMPACTS.append(NAME_T + 0.02)


# ================================================================================ 14. So I yelled: "Bro, it's ME!" He screamed, and dropped me.
ME_T = ws(97)
T_DROP = ws(100) - 0.1
SCREAM_T = ws(101)
DROP_T = ws(103)
LAND_T = DROP_T + 0.42
REP_T0, REP_T1 = LAND_T - 0.5, LAND_T + 0.2
REP_RATE = 0.5


@shot(T_YELL, T_DROP)
def s_yell(c, t):
    k = Cam([(T_YELL, dict(zoom=1.3, cx=540, cy=1060)), (ME_T, dict(zoom=1.55, cx=560, cy=1060), 'eout'),
             (T_DROP, dict(zoom=1.62, cx=560, cy=1050))], [(ME_T, 14, 0.4)]).apply(c, t)
    H.school_front(c, t)
    pop = seg(t, ME_T + 0.1, ME_T + 0.3)
    fr(c, t, 540, 1.0, expr='shock' if t >= ME_T else 'worried', facing=0.1, hold='chest', eye_pop=pop,
       ph=dict(expr='scream' if t >= ME_T else 'angry', shake=1.2), ph_s=0.27)
    comic_bubble(c, 680, 860, 330, 170, "IT'S ME!!", 52, seg(t, ME_T, ME_T + 0.15, back), tail=(-1, 1))


sfx(ws(99), 'bass_hit', -6)
IMPACTS.append(ws(99) + 0.02)


@shot(T_DROP, REPLAY0)
def s_drop(c, t):
    if t < LAND_T:
        k = Cam([(T_DROP, dict(zoom=1.25, cx=540, cy=1060)), (LAND_T, dict(zoom=1.2, cx=560, cy=1120), 'io')],
                [(SCREAM_T, 10, 0.4)]).apply(c, t)
        H.school_front(c, t)
        up = seg(t, SCREAM_T - 0.05, SCREAM_T + 0.2, back)
        p, j, _ = fr(c, t, 540, 1.0, expr='scream', facing=0.0, y=-60 * math.sin(math.pi * seg(t, SCREAM_T,
                                                                                              SCREAM_T + 0.5)),
                     al1=lerp(-20, 150, up), ar1=lerp(20, -150, up), al2=lerp(-10, 170, up), ar2=lerp(10, -170, up))
        u = seg(t, SCREAM_T, LAND_T)
        px = lerp(600, 760, u)
        py = lerp(1080, 1080, 0) - 520 * math.sin(math.pi * min(1.0, u * 1.25)) + 900 * max(0.0, u - 0.6) ** 2
        PK.phone(c, px, py, 0.27, t, ang=u * 720, expr='scream')
        return
    k = Cam([(LAND_T, dict(zoom=1.0, cx=540, cy=960)), (REPLAY0, dict(zoom=1.08, cx=540, cy=980), 'io')],
            [(LAND_T, 22, 0.5)]).apply(c, t)
    PK.ground_close(c, t)
    b = seg(t, LAND_T, LAND_T + 0.35)
    PK.phone(c, 540, 1230 - 60 * math.sin(math.pi * b) * (1 - b), 1.25, t, ang=82, expr='dizzy', crack=1.0)
    for i in range(6):
        a = i * 1.05
        d = 120 + 260 * seg(t, LAND_T, LAND_T + 0.4)
        S.sparkle(c, 540 + math.cos(a) * d, 1230 + math.sin(a) * d * 0.5, 24 * (1 - seg(t, LAND_T, LAND_T + 0.5)))
    tag(c, k, 'CRACK!', t, LAND_T + 0.02, 1580, '#ffffff', '#141418', 84, -5)


sfx(SCREAM_T, 'scream', -8)
sfx(DROP_T, 'whistle_down', -12)
sfx(LAND_T, 'glass_crack', -3)
sfx(LAND_T + 0.02, 'thud', -5)
IMPACTS.append(LAND_T + 0.02)


# ================================================================================ 15. Next day, I was human again, and renamed myself "Always Answer."
POOF_T = ws(109) - 0.05
T_RENAME = ws(111) - 0.1
EDIT0 = ws(112) - 0.05
EDIT1 = we(115)


@shot(REPLAY1, T_RENAME)
def s_next(c, t):
    k = Cam([(REPLAY1, dict(zoom=1.2, cx=560, cy=1130)), (T_RENAME, dict(zoom=1.38, cx=560, cy=1130), 'io')],
            [(POOF_T, 8, 0.3)]).apply(c, t)
    PK.classroom(c, t, board=('', ''))
    PK.desk(c, 120)
    p, j, _ = fr(c, t, 380, 1.0, expr='sad' if t < POOF_T else ('shock' if t < POOF_T + 0.5 else 'happy'),
                 facing=0.5 if t >= POOF_T else 0.0, hold='chest',
                 ph=dict(mode='faceid', crack=1.0, clock='8:05'), ph_s=0.22)
    if t >= POOF_T:
        hero(c, t, 760, 1.0, expr='relief' if t < POOF_T + 0.6 else 'smug', facing=-0.4)
    E1.poof(c, 760, 1250, 220, seg(t, POOF_T, POOF_T + 0.5), '#bfe6ff')


sfx(REPLAY1 + 0.05, 'school_bell', -14)
sfx(POOF_T, 'poof_big', -4)
sfx(POOF_T + 0.4, 'relief_ding', -9)


@shot(T_RENAME, END0 + 0.01)
def s_rename(c, t):
    if t < EDIT1 + 0.1:
        k = Cam([(T_RENAME, dict(zoom=1.0, cx=540, cy=960)), (EDIT1, dict(zoom=1.12, cx=540, cy=900), 'io')]
                ).apply(c, t)
        PK.bokeh_bg(c, t, '#35c759', '#5ad1ff')
        a, dy = wob(t, 3.0, 16.0)
        if t < EDIT0:
            PK.phone(c, 540, 1080 + dy, 1.65, t, mode='faceid', ok=1.0, crack=1.0, clock='8:06', ang=a)
            tag(c, k, 'FACE ID: WELCOME BACK', t, T_RENAME + 0.05, 1560, '#ffffff', '#1fae6b', 52, -3)
        else:
            PK.phone(c, 540, 1080 + dy, 1.65, t, mode='edit', u=seg(t, EDIT0, ws(115)), crack=1.0, clock='8:06',
                     ang=a)
            if t >= ws(114):
                tag(c, k, 'ALWAYS ANSWER', t, ws(114), 1560, '#ffffff', '#1fae6b', 76, -4)
        return
    Cam([(EDIT1 + 0.1, dict(zoom=1.3, cx=560, cy=1120)), (END0, dict(zoom=1.42, cx=560, cy=1110), 'io')]).apply(c, t)
    PK.classroom(c, t, board=('', ''))
    hero(c, t, 760, 1.0, expr='smug', facing=-0.4)
    fr(c, t, 380, 1.0, expr='confused', facing=0.5, hold='chest', ph=dict(mode='edit', u=1.0, crack=1.0),
       ph_s=0.22)


sfx(T_RENAME, 'unlock_ok', -6)
for i in range(5):
    sfx(EDIT0 + 0.1 + i * 0.12, 'key_tap', -10)
sfx(ws(114), 'ding', -6)
IMPACTS.append(ws(114) + 0.02)
STICKERS += [(FORTY, FORTY + 1.0, 'laugh', 860, 660, 110, 12),
             (T_LIFE + 0.2, T_POCKET, 'fire', 870, 640, 110, -8),
             (SAT_T + 0.05, T_MOM, 'skull', 860, 660, 105, 10),
             (ws(73) + 0.05, T_TEXT, 'laugh', 860, 640, 105, -10),
             (CRY_T + 0.05, T_YELL, 'scream', 860, 650, 105, 8)]


def end_card(c, t):
    u = seg(t, END0, END0 + 0.3, back)
    c.drawRect(skia.Rect.MakeXYWH(0, 0, W, Hh), fill('#000000', 0.35 * clamp((t - END0) / 0.3)))
    c.save()
    c.translate(W / 2, 760)
    c.scale(u, u)
    S.text(c, 'I WOKE UP AS', 0, -60, 100, '#ffffff', outline=18)
    S.text(c, "MY FRIEND'S PHONE", 0, 80, 92, '#ffd23f', outline=20)
    c.save()
    c.translate(0, 330)
    c.scale(max(0.15, abs(math.cos((t - END0) * 3))), 1.0)
    PK.phone(c, 0, 0, 0.42, t, expr='happy')
    c.restore()
    c.restore()
    for i in range(18):
        x = (i * 137 + (t - END0) * (60 + i * 7)) % W
        y = (1900 - ((t - END0) * (220 + i * 23) + i * 97) % 1900)
        S.sparkle(c, x, y, 14 + (i % 4) * 6, ('#ffd23f', '#ffffff', '#ff8fb8')[i % 3], 0.9)
    v = seg(t, END0 + 0.45, END0 + 0.75, back)
    c.save()
    c.translate(W / 2, 1330)
    c.scale(v, v)
    S.rrect(c, -360, -70, 720, 130, 65, '#ff2d55', 10)
    S.text(c, 'COMMENT + FOLLOW', 0, 22, 62, '#ffffff', outline=0)
    c.restore()


SHOTS.sort(key=lambda s: s[0])
