"""IF I WERE A FISH - part A: cold open, waking up in the ocean, fish rules 1-7 (0 - 69 s)."""
import math

import numpy as np
import skia

import fishkit as F
from common_f import (COLD, E1, FISHER, FREEZES, RAPID0, REPLAYS, S, big_text, fisher_hat, mustache, say, sfx,
                      shot, soft_shadow, ws, we)
from stick import C, Cam, back, clamp, eout, ein, elastic, fill, io, lerp, lin, qin, qout, seg, smooth, stroke

SAND = F.SAND
HS = 0.72           # hero scale
IMPACTS = []
STICKERS = []
LABELS = []


def hero(c, x, y, t, **kw):
    kw.setdefault('s', HS)
    s = kw.pop('s')
    F.fish(c, x, y, s, t, **kw)


def zzz_bubbles(c, x, y, t):
    for k in range(3):
        a = ((t * 0.8 + k / 3.0) % 1.0)
        S.text(c, 'z' if k % 2 else 'Z', x + k * 22 + 10 * math.sin(t * 3 + k), y - a * 120, 30 + k * 8,
               '#ffffff', outline=6, alpha=1 - a)


# ================================================================================ SHARK CHASE (also the cold open)
CHASE0 = ws(106) - 0.12          # "SWIM!"
FZ0, FZ1 = CHASE0 + 0.95, CHASE0 + 1.75   # freeze: "OH. THAT'S HOW."
FREEZES.append((FZ0, FZ1, "OH. THAT'S HOW.", (540, 900)))
IDEA = ws(109)
HOOK_X = 760
PASS = ws(113) + 0.1
CHOMP = we(117) - 0.15
YANK = CHOMP + 0.25
UP0 = YANK + 0.35                # above water


def chase_tau(t):
    if t < FZ0:
        return t
    if t < FZ1:
        return FZ0
    return t - (FZ1 - FZ0)


def chase_pos(tt):
    """Hero and shark during the chase (world coords, the camera tracks them)."""
    k = tt - CHASE0
    hx = 300 + 520 * k
    hy = 1180 + 60 * math.sin(k * 5)
    sx = hx - 520 + 40 * math.sin(k * 3)
    sy = hy + 40
    return hx, hy, sx, sy


def draw_chase(c, t, tt, freeze=False):
    """The chase: hero ahead, shark behind with open jaws."""
    hx, hy, sx, sy = chase_pos(tt)
    cam = Cam([(CHASE0, dict(zoom=1.25, cx=hx - 170, cy=1170))], [] if freeze else [(CHASE0, 14, 0.3)])
    cam.apply(c, tt)
    F.ocean(c, tt, x0=hx - 1400, x1=hx + 1400, deep=0.45, seed=4)
    F.reef(c, tt, hx - 1200, hx + 1200, seed=int(hx // 900) + 7)
    F.shark(c, sx, sy, tt, 0.95, 1, jaw=0.75 + 0.25 * math.sin(tt * 9), expr='angry', look=(0.6, -0.2))
    for g in range(3, 0, -1):
        hero(c, hx - g * 26, hy, tt, alpha=0.18, expr='scream', mouth='scream', mo=1.0, swim=2.6, eye_pop=0.8,
             extras=('bandage',))
    hero(c, hx, hy, tt, expr='scream', mouth='scream', mo=1.0, swim=2.6, eye_pop=0.9, look=(-0.6, 0),
         extras=('bandage',))
    S.speed_lines(c, hx - 260, hy, hx - 120, hy, 5, 80, '#e8fbff', 0.7)
    F.bubbles(c, hx - 120, hy, tt, 8, 30, 200, 9, seed=5)


COLD_T = FZ0


@shot(0.0, COLD)
def s_cold(c, t):
    if t < 1.25:
        tau = COLD_T
        z = 1.0 + 0.08 * eout(t / 1.25)
    else:
        tau = lerp(COLD_T, COLD_T - 0.5, seg(t, 1.25, COLD, io))
        z = 1.08
    c.save()
    c.translate(540, 960)
    c.scale(z, z)
    c.translate(-540, -960)
    draw_chase(c, t, tau, freeze=True)
    c.restore()


sfx(0.0, 'scratch_rec', 2)
sfx(0.02, 'bass_hit', 0)
sfx(1.25, 'rewind', -3)

# ===================================================================================== WAKE UP (1.7 - 6.1)
WAKE_END = ws(8) - 0.12
OPEN = ws(2) - 0.05
LOOK = ws(5) - 0.05
POP = ws(7) - 0.02
WX, WY = 540, SAND - 60


@shot(COLD, WAKE_END)
def s_wake(c, t):
    cam = Cam([(COLD, dict(zoom=2.2, cx=540, cy=SAND - 120)), (POP, dict(zoom=2.3, cx=540, cy=SAND - 130)),
               (POP + 0.12, dict(zoom=2.7, cx=560, cy=SAND - 150), 'eout'), (WAKE_END, dict(zoom=2.75, cx=560,
                                                                                         cy=SAND - 150))],
              [(POP, 12, 0.35)])
    cam.apply(c, t)
    F.ocean(c, t, x0=-200, x1=1300, seed=1)
    F.coral(c, 300, SAND + 10, 0.9, '#ff7aa8', t)
    F.kelp(c, 820, SAND + 10, 380, t)
    lying = t < LOOK
    if t < OPEN:
        hero(c, WX, WY + 14, t, ang=-8, expr='sleep', mouth='flat', swim=0.15)
        zzz_bubbles(c, WX + 60, WY - 80, t)
    elif t < POP:
        k = seg(t, LOOK, LOOK + 0.25, io)
        look = (0.0, 0.7) if t >= LOOK else (0.3, 0.0)
        hero(c, WX, WY + 14 - 30 * k, t, ang=-8 + 8 * k, expr='blank' if t >= LOOK else 'normal', mouth='o', mo=0.2,
             look=look, swim=0.5 + k)
        if t >= LOOK + 0.2:
            for sx in (-1, 1):
                S.text(c, '?', WX + sx * 30, WY - 120, 40, '#ffffff', outline=7, alpha=seg(t, LOOK + 0.2, LOOK + 0.4))
    else:
        k = t - POP
        spin = 360 * seg(k, 0.55, 1.15, io)
        cx = WX + 110 * math.sin(seg(k, 0.55, 1.15) * math.pi * 2)
        cy = WY - 30 - 60 * math.sin(seg(k, 0.55, 1.15) * math.pi)
        if k < 0.3:
            S.burst(c, WX + 40, WY - 30, 150 * (1 - k / 0.3), '#ffffff', 10, 6)
        hero(c, cx, cy, t, dir=1 if math.cos(seg(k, 0.55, 1.15) * math.pi * 2) >= 0 or k < 0.55 else -1,
             expr='shock', mouth='scream', mo=1.0, eye_pop=elastic(seg(k, 0.0, 0.4)), swim=2.0)
        F.bubbles(c, WX, WY - 40, t, 10, 60, 300, 12, seed=2, a=1 - seg(k, 0.4, 1.0))


sfx(OPEN, 'eyes_open', -6)
sfx(LOOK + 0.2, 'tick', -12)
sfx(POP, 'boing', -4)
sfx(POP + 0.05, 'bubbles', -2)
sfx(POP + 0.55, 'swish', -8)

# ===================================================================================== OCEAN REVEAL (6.1 - 8.9)
R1_START = ws(14) - 0.1


@shot(WAKE_END, R1_START)
def s_reveal(c, t):
    u = seg(t, WAKE_END, we(13) + 0.3, io)
    z = lerp(2.4, 0.5, u)
    cam = Cam([(WAKE_END, dict(zoom=z, cx=560, cy=lerp(SAND - 330, 980, u)))])
    cam.apply(c, t)
    F.ocean(c, t, x0=-1400, x1=2500, seed=2)
    F.reef(c, t, -1300, 2400, seed=4)
    # far school of fish and a whale silhouette for scale
    for k in range(14):
        x = -900 + k * 60 + 40 * math.sin(t * 2 + k)
        y = 300 + 30 * math.sin(k * 1.7)
        S.oval(c, x + t * 60, y, 20, 9, '#2a6fa0', 0, alpha=0.6)
    wx = 1700 - t * 40
    S.shape(c, [(wx - 420, 520), (wx - 200, 380), (wx + 260, 420), (wx + 420, 520), (wx + 200, 620), (wx - 260, 600)],
            '#1d5d8e', 0, smooth_k=0.25, alpha=0.55)
    S.shape(c, [(wx - 420, 520), (wx - 560, 430), (wx - 540, 610)], '#1d5d8e', 0, alpha=0.55)
    hero(c, 560, SAND - 330, t, expr='worried' if t > we(13) else 'shock', mouth='o', mo=0.4, swim=0.8,
         eye_pop=0.0)
    if t > we(13) + 0.2:
        say(c, 'gulp', 560 + 150, SAND - 520, 54, seg(t, we(13) + 0.2, we(13) + 0.35), tail=(-1, 1))


sfx(WAKE_END, 'whoosh', -8)
sfx(WAKE_END + 0.3, 'whale', -8)
sfx(we(13) + 0.25, 'gulp', -6)

# ======================================================================== RULE 1: food / thinks I'm food (8.9 - 22.1)
SNATCH = ws(30) - 0.75
ZAP = we(34) + 0.32
R1_END = ws(38) - 0.12
BIG_IN = ws(23) - 0.2


def r1_hero(t):
    """Hero position/look for rule 1."""
    if t < ws(27) - 0.1:
        look = (0.6, 0.4) if t < ws(22) else ((-0.7, 0.0) if t >= BIG_IN + 0.2 else (0.3, 0.2))
        return dict(x=560, y=1290, expr='worried' if t >= BIG_IN + 0.3 else 'normal', look=look, mouth='smile'
                    if t < BIG_IN + 0.3 else 'o', dir=1)
    if t < SNATCH + 0.1:
        u = seg(t, ws(27) - 0.1, SNATCH, io)
        return dict(x=lerp(560, 700, u), y=lerp(1290, 1350, u), expr='excited', look=(0.8, 0.3), mouth='open', mo=0.6,
                    dir=1, swim=2.0)
    if t < ws(31) - 0.1:
        return dict(x=700, y=1350, expr='deadpan', mouth='open', mo=0.5, look=(0.6, -0.4), dir=1, swim=0.4)
    if t < ZAP:
        u = seg(t, ws(31) - 0.1, ZAP - 0.08, io)
        return dict(x=lerp(700, 800, u), y=lerp(1350, 1185, u), expr='excited', mouth='open', mo=0.7,
                    look=(0.8, -0.6), dir=1, swim=2.0)
    return dict(x=800, y=1185, expr='dizzy', mouth='open', mo=0.4, dir=1, swim=0.2, extras=('soot',))


@shot(R1_START, R1_END)
def s_rule1(c, t):
    cam = Cam([(R1_START, dict(zoom=1.5, cx=600, cy=1250)), (BIG_IN, dict(zoom=1.5, cx=600, cy=1250)),
               (BIG_IN + 0.25, dict(zoom=1.22, cx=580, cy=1220), 'eout'), (ws(27), dict(zoom=1.4, cx=660, cy=1260)),
               (SNATCH, dict(zoom=1.55, cx=700, cy=1290)), (ws(31), dict(zoom=1.5, cx=740, cy=1240)),
               (ZAP, dict(zoom=1.85, cx=800, cy=1200), 'eout'), (R1_END, dict(zoom=1.9, cx=800, cy=1200))],
              [(SNATCH + 0.12, 10, 0.25), (ZAP, 26, 0.5)])
    cam.apply(c, t)
    F.ocean(c, t, x0=-400, x1=1500, seed=3)
    F.reef(c, t, -200, 1300, seed=5)
    h = r1_hero(t)
    if t < SNATCH + 0.12:
        F.shrimp(c, 830 + 10 * math.sin(t * 2), 1360 + 8 * math.sin(t * 3), t, 0.9, -1)
    if t >= BIG_IN:
        if t < SNATCH:
            bx = lerp(-200, 300, seg(t, BIG_IN, BIG_IN + 0.5, eout))
            F.bigfish(c, bx, 1110, t, 1.3, dir=1, expr='smug', mouth='grin', look=(0.7, 0.3))
        elif t < SNATCH + 0.6:
            k = seg(t, SNATCH, SNATCH + 0.18, qin)
            bx = lerp(300, 830, k) + 800 * max(0.0, t - SNATCH - 0.2)
            F.bigfish(c, bx, lerp(1110, 1320, k), t, 1.3, dir=1, expr='smug', mouth='chew' if k >= 1 else 'open',
                      mo=0.9, swim=2.5)
    if t >= ws(31) - 0.2:
        F.jelly(c, 910, 1070, t, 0.55, '#7ff0ff', glow=1.0, zap=1.0 if ZAP <= t < ZAP + 0.5 else 0.0)
    extras = h.pop('extras', ())
    swim = h.pop('swim', 1.0)
    if ZAP <= t < ZAP + 0.35 and int(t * 20) % 2 == 0:
        c.drawRect(skia.Rect.MakeLTRB(-900, -900, 2000, 2800), fill('#0b1030', 0.55))
        skel(c, h['x'], h['y'], HS)
    else:
        ang = 180 * seg(t, ZAP + 0.6, ZAP + 1.0, io) if t >= ZAP + 0.6 else 0
        hero(c, h['x'], h['y'], t, ang=ang, swim=swim, extras=extras + (('zap',) if ZAP <= t < ZAP + 0.6 else ()),
             **{k: v for k, v in h.items() if k not in ('x', 'y')})
    if t >= ZAP + 0.35:
        for k in range(3):
            a = ((t - ZAP) * 0.9 + k / 3) % 1.0
            c.drawCircle(h['x'] - 20 + k * 20, h['y'] - 80 - a * 120, 12 + 10 * a, fill('#9aa3ad', 0.5 * (1 - a)))
    if t >= SNATCH + 0.6 and t < ws(31):
        say(c, '...', h['x'] + 70, h['y'] - 140, 44, seg(t, SNATCH + 0.6, SNATCH + 0.75), tail=(-1, 1))


def skel(c, x, y, s):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawOval(skia.Rect.MakeLTRB(-104, -66, 104, 66), stroke('#ffffff', 6))
    c.drawLine(-90, 0, 70, 0, stroke('#ffffff', 8))
    for k in range(6):
        xx = -70 + k * 24
        c.drawLine(xx, -40, xx + 6, 40, stroke('#ffffff', 5))
    c.drawCircle(60, -14, 22, stroke('#ffffff', 6))
    S.shape(c, [(-90, 0), (-150, -50), (-150, 50)], None, 6, ink='#ffffff')
    c.restore()


sfx(ws(22), 'tick', -14)
sfx(BIG_IN, 'sting', -8)
sfx(ws(27), 'swish', -8)
sfx(SNATCH, 'gulp', -2)
sfx(SNATCH + 0.05, 'swish', -6)
sfx(ws(31), 'sparkle', -8)
sfx(ZAP, 'zap', 0)
sfx(ZAP + 0.5, 'cough', -6)
IMPACTS.append(ZAP)
STICKERS.append((ZAP + 0.6, R1_END, 'skull', 300, 760, 96, -10))

# ================================================================================== RULE 2: the hook (22.1 - 32.2)
HOOK_IN = ws(38) - 0.1
EAT0, EAT1 = ws(45) + 0.15, ws(50) + 0.2
LIFT = we(53) + 0.15
UP2 = LIFT + 0.45
R2_END = ws(58) - 0.12
HX2, HY2 = 640, 1150


def worm_left(t):
    return 1.0 - seg(t, EAT0, EAT1, lin)


@shot(R1_END, UP2)
def s_hook(c, t):
    cam = Cam([(R1_END, dict(zoom=1.7, cx=600, cy=1170)), (EAT0, dict(zoom=2.0, cx=610, cy=1180), 'io'),
               (LIFT, dict(zoom=2.05, cx=610, cy=1160)), (UP2, dict(zoom=1.7, cx=610, cy=1000), 'qin')],
              [(LIFT, 8, 0.25)])
    cam.apply(c, t)
    F.ocean(c, t, x0=-300, x1=1400, seed=6)
    F.reef(c, t, -200, 1300, seed=8)
    drop = seg(t, HOOK_IN, HOOK_IN + 0.6, eout)
    hy = lerp(500, HY2, drop) - 900 * qin(seg(t, LIFT, UP2))
    wl = worm_left(t)
    F.hook(c, HX2, hy, t, worm=wl if wl > 0.02 else False, line_top=-600, s=1.1)
    if t < EAT0 - 0.2:
        hero(c, 400, 1200, t, expr='focus' if t > ws(42) else 'normal', mouth='flat', look=(0.8, -0.2), swim=0.6,
             eyes=None)
        if t > ws(43):
            S.icon(c, '?', 400, 1060, 0.6, t)
    elif t < EAT1:
        k = seg(t, EAT0 - 0.2, EAT0, io)
        bob = 10 * math.sin(t * 30) * (t >= EAT0)
        hero(c, lerp(400, HX2 - 112, k) + bob, lerp(1200, hy + 18, k), t, expr='happy', mouth='chew', swim=1.0)
    else:
        hero(c, HX2 - 150, hy + 30 if t < LIFT else HY2 + 30, t, expr='smug', mouth='smile', look=(0.7, -0.6),
             swim=0.6)
    if EAT0 <= t < EAT1:
        for k in range(2):
            ph = ((t - EAT0) * 3 + k * 0.5) % 1.0
            S.text(c, 'NOM', HX2 - 220 + k * 50, HY2 + 120 + ph * 40, 34, '#ffffff', outline=7, alpha=1 - ph)


@shot(UP2, R2_END)
def s_fisher_miss(c, t):
    k = t - UP2
    cam = Cam([(UP2, dict(zoom=1.5, cx=600, cy=720)), (R2_END, dict(zoom=1.6, cx=600, cy=710))],
              [(UP2 + 0.35, 10, 0.3)])
    cam.apply(c, t)
    F.above(c, t)
    fisher_scene(c, t, reel=seg(k, 0, 0.35), empty=True, angry=seg(k, 0.35, 0.5))


def fisher_scene(c, t, reel=0.0, empty=True, angry=0.0, catch=None, rock=0.0, scared=0.0, faint=0.0):
    """Boat on the sea surface, the fisherman with his rod. catch: callable drawing what hangs on the line."""
    bx, by = 560, F.WATER_Y + 10
    F.boat(c, bx, by, t, 1.0, rock)
    p = E1.P(x=500, y=0, s=0.95, ground=by - 60, facing=1, expr='normal', **FISHER)
    hand = (620, by - 330)
    tip = (900 - 60 * reel, by - 560 + 120 * reel)
    p.update(hr=hand, hl=(hand[0] - 40, hand[1] + 30), hr_w=1, hl_w=1, torso=-8 * reel)
    if empty:
        p.update(expr='shock' if angry < 0.5 else 'angry', look=(0.8, 0.3))
    if scared > 0:
        p.update(expr='scream', eye_pop=scared, torso=-25 * scared, look=(0.8, 0.0))
    if faint > 0:
        p.update(expr='dead', torso=-60 * faint, rot=-30 * faint, hr_w=1 - faint, hl_w=1 - faint)
    j = S.figure(c, p, t)
    fisher_hat(c, j, 0.95, -6 * faint)
    mustache(c, j, 0.95, 0.0)
    end = (tip[0] + 10, by + 40) if catch is None else catch(tip)
    F.rod_line(c, j['handr'], tip, end, taut=1.0 if catch is not None else 0.0)
    S.hands_on_top(c, p, j, 'lr')
    if empty and reel > 0.9:
        c.save()
        c.translate(tip[0] + 10, tip[1] + 160)
        F.hook(c, 0, 0, t, worm=False, line_top=-160, s=1.0)
        c.restore()
    return j


sfx(HOOK_IN, 'plop', -8)
sfx(EAT0, 'crunch', -6)
sfx(EAT0 + 0.35, 'crunch', -8)
sfx(EAT0 + 0.7, 'crunch', -8)
sfx(we(53) - 0.1, 'ting', -10)
sfx(LIFT, 'reel', -4)
sfx(UP2, 'splash', -6)
sfx(UP2 + 0.4, 'angry', -6)
LABELS.append(('SCORE', ws(54) - 0.05, R2_END))

# ================================================================================== RULE 3: friends + tag (32.2 - 37.8)
R3_END = ws(88) - 0.12          # tag runs straight into the crab rule
R4_END = R5_END = R3_END
TAG = ws(62) - 0.05
FR = [(820, 1180), (930, 1300), (760, 1380)]


@shot(R2_END, R3_END)
def s_friends(c, t):
    cam = Cam([(R2_END, dict(zoom=1.5, cx=640, cy=1250)), (TAG, dict(zoom=1.6, cx=660, cy=1260)),
               (TAG + 0.1, dict(zoom=1.85, cx=640, cy=1260), 'eout'), (ws(63), dict(zoom=1.85, cx=640, cy=1260)),
               (ws(63) + 0.2, dict(zoom=1.35, cx=620, cy=1240), 'eout'), (R3_END, dict(zoom=1.3, cx=620, cy=1230))],
              [(TAG, 10, 0.25)])
    cam.apply(c, t)
    F.ocean(c, t, x0=-300, x1=1500, seed=7)
    F.reef(c, t, -200, 1400, seed=9)
    play = t >= ws(63)
    if not play:
        u = seg(t, R2_END, R2_END + 0.6, eout)
        for k, (fx, fy) in enumerate(FR):
            F.friend(c, k, lerp(fx + 500, fx, u), fy + 10 * math.sin(t * 3 + k), t, dir=-1, expr='happy',
                     mouth='smile', look=(-0.5, 0))
        puff = seg(t, TAG + 0.05, TAG + 0.2, back)
        F.puffer(c, lerp(1150, 700, u), 1250 + 8 * math.sin(t * 2.5), t, 0.75, puff, dir=-1,
                 expr='shock' if puff > 0.3 else 'happy', eye_pop=0.5 * puff)
        hx = 470 if t < TAG - 0.25 else lerp(470, 580, seg(t, TAG - 0.25, TAG, io))
        hero(c, hx, 1250, t, expr='happy' if t < TAG else 'excited', mouth='smile' if t < TAG else 'open', mo=0.6,
             look=(0.6, 0))
        if TAG <= t < TAG + 0.25:
            S.burst(c, 640, 1240, 60 * (1 - seg(t, TAG + 0.05, TAG + 0.25)), '#ffffff', 8, 5)
    else:
        k = t - ws(63)
        for i in range(4):
            a = k * 2.2 + i * math.pi / 2
            x = 620 + math.cos(a) * 330
            y = 1240 + math.sin(a) * 190
            d = -1 if math.sin(a) > 0 else 1
            if i == 0:
                hero(c, x, y, t, dir=d, expr='happy', mouth='open', mo=0.6, swim=2.0)
            elif i == 3:
                F.puffer(c, x, y, t, 0.75, 1.0 - seg(k, 1.4, 1.8), dir=d, expr='determined')
            else:
                F.friend(c, i - 1, x, y, t, dir=d, expr='happy', mouth='open', mo=0.6, swim=2.0)
        for i in range(3):
            ph = (k * 1.5 + i / 3) % 1.0
            S.text(c, 'HA', 380 + i * 220, 900 - ph * 80, 40, '#ffffff', outline=7, alpha=1 - ph)


sfx(R2_END + 0.1, 'bubbles', -10)
sfx(TAG, 'boing', -2)
sfx(TAG + 0.05, 'puff', -2)
sfx(ws(63) + 0.2, 'giggle', -6)
sfx(ws(63) + 0.9, 'swish', -8)

# ================================================================================== RULE 6: the crab (49.6 - 55.5)
BUMP = ws(91)
WAKES = we(94) - 0.1
PINCH = we(94) + 0.25
R6_END = ws(99) - 0.12
CRAB_X = 640
CRAB_Y = SAND - 92                       # hero height: tail level with the crab's raised claw
BUMP_X = CRAB_X - 0.9 * 135 - HS * 112  # hero centre so the tail fin meets the claw


@shot(R5_END, ws(95) - 0.12)
def s_crab(c, t):
    cam = Cam([(R5_END, dict(zoom=1.7, cx=560, cy=1420)), (BUMP, dict(zoom=1.75, cx=580, cy=1430)),
               (WAKES, dict(zoom=2.05, cx=620, cy=1450), 'eout'), (PINCH, dict(zoom=2.1, cx=600, cy=1450)),
               (PINCH + 0.15, dict(zoom=1.6, cx=640, cy=1380), 'eout'), (ws(95), dict(zoom=1.6, cx=700, cy=1360))],
              [(PINCH, 26, 0.5)])
    cam.apply(c, t)
    F.ocean(c, t, x0=-300, x1=1500, seed=15)
    F.reef(c, t, -200, 1400, seed=16)
    awake = seg(t, WAKES, WAKES + 0.15)
    pinch = seg(t, PINCH, PINCH + 0.08)
    F.crab(c, CRAB_X, SAND + 6, t, 0.9, dir=-1, awake=awake, pinch=pinch, reach_k=0.0)
    if awake < 0.5:
        zzz_bubbles(c, CRAB_X + 40, SAND - 180, t)
    if t < BUMP:
        u = seg(t, R5_END, BUMP, io)
        hero(c, lerp(200, BUMP_X, u), CRAB_Y, t, expr='dizzy', mouth='o', mo=0.3, swim=0.6, dir=-1)
    elif t < PINCH:
        hero(c, BUMP_X, CRAB_Y, t, expr='dizzy' if t < WAKES else 'shock', mouth='o', mo=0.3 + 0.6 * awake,
             dir=-1, eye_pop=0.6 * awake, swim=0.4)
    else:
        k = t - PINCH
        x = CAT_SHOOT(k)
        hero(c, x, CRAB_Y - 260 * seg(k, 0, 0.6, eout), t, expr='scream', mouth='scream', mo=1.0, dir=-1,
             eye_pop=1.0, swim=3.0)
        if k < 0.3:
            S.burst(c, CRAB_X - 120, SAND - 90, 90 * (1 - k / 0.3), '#ffd23f', 10, 6)
        S.speed_lines(c, x + 160, SAND - 80, x + 320, SAND - 80, 4, 60)


def CAT_SHOOT(k):
    return BUMP_X - 1600 * seg(k, 0.05, 0.9, qin)


@shot(ws(95) - 0.12, R6_END)
def s_hurts(c, t):
    cam = Cam([(ws(95) - 0.12, dict(zoom=2.0, cx=520, cy=1440)), (R6_END, dict(zoom=2.1, cx=520, cy=1445))])
    cam.apply(c, t)
    F.ocean(c, t, x0=-200, x1=1300, seed=17)
    F.rock(c, 520, SAND + 8, 300, 120)
    hero(c, 520, SAND - 175, t, expr='sad', mouth='frown', swim=0.25, extras=('bandage',), tears=1.0)


sfx(BUMP, 'boink', -4)
sfx(WAKES, 'angry', -4)
sfx(PINCH, 'pinch', 0)
sfx(PINCH + 0.03, 'scream_short', -4)
sfx(PINCH + 0.1, 'zip_in', -6)
sfx(ws(95), 'aww', -10)
IMPACTS.append(PINCH)
STICKERS.append((PINCH + 0.2, ws(95) - 0.15, 'scream', 300, 760, 96, -8))

# ================================================================================== RULE 7: the shark (55.5 - 69)
SHADOW = ws(101)
EYES = ws(104)


@shot(R6_END, CHASE0)
def s_shark_in(c, t):
    cam = Cam([(R6_END, dict(zoom=1.4, cx=560, cy=1200)), (EYES, dict(zoom=1.45, cx=600, cy=1150)),
               (EYES + 0.15, dict(zoom=2.0, cx=760, cy=1080), 'eout'), (CHASE0, dict(zoom=2.05, cx=770, cy=1080))],
              [(EYES, 10, 0.3)])
    cam.apply(c, t)
    dark = seg(t, SHADOW - 0.2, EYES, io)
    F.ocean(c, t, x0=-400, x1=1500, deep=0.5 * dark, seed=18)
    F.reef(c, t, -300, 1400, seed=19)
    hero(c, 400, 1300, t, expr='happy' if t < SHADOW else 'worried', mouth='smile' if t < SHADOW else 'o',
         mo=0.3 + 0.6 * dark, look=(0.7, -0.3) if t >= SHADOW else (0, 0), swim=0.5, extras=('bandage',))
    sx = lerp(1700, 980, seg(t, SHADOW, EYES + 0.2, eout))
    F.shark(c, sx, 1050, t, 1.0, -1, jaw=0.0, expr='happy' if t < EYES + 0.1 else 'angry', look=(0.6, 0.4))
    c.drawRect(skia.Rect.MakeLTRB(-900, -900, 2000, 2800), fill('#020a1c', 0.25 * dark))


@shot(CHASE0, IDEA - 0.1)
def s_chase(c, t):
    tt = chase_tau(t)
    draw_chase(c, t, tt)


def hook2_y(t):
    return 1060 - 1500 * qin(seg(t, YANK, UP0))


def plan_hero(t):
    """Hero centre and whether he has turned round to watch."""
    if t < PASS:
        u = seg(t, IDEA - 0.1, PASS)
        return lerp(470, 520, u) + 20 * math.sin((t - IDEA) * 6), 1180, False
    u = seg(t, PASS, CHOMP - 0.15, io)
    return lerp(520, 960, u), 1180 + 110 * math.sin(u * math.pi), t >= CHOMP - 0.15


def plan_mouth(t):
    """Front of the shark's mouth: always behind the hero's tail, ending on the worm at CHOMP."""
    def tail(tt):
        return plan_hero(tt)[0] - HS * 162
    if t < PASS:
        gap = lerp(140, 50, seg(t, IDEA - 0.1, PASS))
        return tail(t) - gap, 1150
    m0 = tail(PASS) - 50
    u = seg(t, PASS, CHOMP, io)
    return lerp(m0, HOOK_X, u), lerp(1150, 1112, u)


@shot(IDEA - 0.1, UP0)
def s_plan(c, t):
    k = t - IDEA
    cam = Cam([(IDEA - 0.1, dict(zoom=1.15, cx=560, cy=1150)), (PASS, dict(zoom=1.15, cx=600, cy=1140)),
               (CHOMP, dict(zoom=1.35, cx=720, cy=1110), 'io'), (UP0, dict(zoom=1.15, cx=720, cy=800), 'qin')],
              [(CHOMP, 24, 0.5)])
    cam.apply(c, t)
    F.ocean(c, t, x0=-400, x1=1600, deep=0.45, seed=20)
    F.reef(c, t, -300, 1500, seed=21)
    hy = hook2_y(t)
    hooked = t >= CHOMP
    if not hooked:
        F.hook(c, HOOK_X, hy, t, worm=True, line_top=-700, s=1.1)
    # hero flees, spots the hook, dips under it; the shark stays right behind his tail and bites the worm
    hx, hy0, turn = plan_hero(t)
    if t < CHOMP:
        mx, my = plan_mouth(t)
        jaw = 0.6 + 0.4 * math.sin(t * 8) if t < CHOMP - 0.3 else 1.0 - 0.9 * seg(t, CHOMP - 0.08, CHOMP)
        F.shark(c, mx - 334, my - 19, t, 0.95, 1, jaw=jaw, expr='angry', look=(0.7, 0))
    else:
        F.shark(c, HOOK_X - 340, hy + 70, t, 0.95, 1, jaw=0.15, expr='scared', ang=-35 * seg(t, YANK, YANK + 0.2),
                hooked=True)
    if t < PASS:
        hero(c, hx, hy0, t, expr='scream' if t < ws(110) else 'grin', mouth='scream' if t < ws(110) else 'grin',
             mo=1.0, look=(0.6, -0.6), swim=2.4, extras=('bandage',))
        if t >= ws(110):
            S.icon(c, 'idea', hx + 10, 1040, 0.8, t)
    else:
        hero(c, hx, hy0, t, dir=-1 if turn else 1,
             expr='grin', mouth='grin' if t < ws(114) else 'open', mo=0.6, swim=2.8 if not turn else 0.8,
             extras=('bandage',), look=(-0.6, -0.5) if turn else (0.5, -0.6))
    if CHOMP <= t < CHOMP + 0.25:
        S.burst(c, HOOK_X, 1100, 120 * (1 - seg(t, CHOMP + 0.05, CHOMP + 0.25)), '#ffffff', 10, 6)
        big_text(c, 'CHOMP!', HOOK_X - 200, 1420, 70, '#ffd23f', -8, seg(t, CHOMP, CHOMP + 0.08))


SHARK_POP = UP0 + 0.45


@shot(UP0, RAPID0)
def s_catch(c, t):
    k = t - UP0
    cam = Cam([(UP0, dict(zoom=1.35, cx=620, cy=760)), (SHARK_POP, dict(zoom=1.4, cx=640, cy=750)),
               (SHARK_POP + 0.12, dict(zoom=1.25, cx=660, cy=720), 'eout'), (RAPID0, dict(zoom=1.3, cx=660, cy=730))],
              [(SHARK_POP, 26, 0.6), (SHARK_POP + 1.3, 20, 0.5)])
    cam.apply(c, t)
    F.above(c, t)
    pop = seg(t, SHARK_POP - 0.1, SHARK_POP + 0.2, eout)
    fall = seg(t, SHARK_POP + 0.9, SHARK_POP + 1.3, qin)

    def catch(tip):
        if pop <= 0:
            return tip[0] + 10, F.WATER_Y + 30
        sy = lerp(F.WATER_Y + 320, 880, pop) + 900 * fall
        sx = tip[0] + 10
        sw = 8 * math.sin(t * 9)
        F.shark(c, sx, sy, t, 0.7, 1, jaw=0.9 if fall <= 0 else 0.3, expr='scared', ang=-90 + sw, swim=2.0)
        r = math.radians(-90 + sw)
        mx, my = 352 * 0.7, 20 * 0.7
        return sx + mx * math.cos(r) - my * math.sin(r), sy + mx * math.sin(r) + my * math.cos(r)
    j = fisher_scene(c, t, reel=1.0, empty=False, catch=catch if fall < 1 else None,
                     rock=8 * math.sin(k * 9) * seg(k, 0.4, 0.6) * (1 - seg(k, 2.0, 2.5)),
                     scared=seg(t, SHARK_POP, SHARK_POP + 0.1), faint=seg(t, SHARK_POP + 1.0, SHARK_POP + 1.4, io))
    if pop > 0 and fall <= 0:
        big_text(c, 'AAAAH!!', 560, 560, 70, '#ffd23f', -6, seg(t, SHARK_POP, SHARK_POP + 0.12))
    if SHARK_POP + 1.3 <= t < SHARK_POP + 1.8:
        S.burst(c, 940, F.WATER_Y, 160 * (1 - seg(t, SHARK_POP + 1.4, SHARK_POP + 1.8)), '#bfe9ff', 12, 6)


sfx(SHADOW, 'shark_theme', -2)
sfx(EYES, 'sting', -4)
sfx(CHASE0, 'swish', -2)
sfx(CHASE0 + 0.1, 'chomp_air', -4)
sfx(CHASE0 + 0.6, 'chomp_air', -6)
sfx(ws(109), 'ding', -6)
sfx(PASS, 'swish', -4)
sfx(CHOMP, 'chomp', 0)
sfx(YANK, 'reel', -2)
sfx(UP0, 'splash', -4)
sfx(SHARK_POP, 'splash', 0)
sfx(SHARK_POP + 0.05, 'scream', -4)
sfx(SHARK_POP + 1.3, 'splash', -2)
sfx(SHARK_POP + 1.4, 'thud_soft', -8)
IMPACTS += [CHOMP, SHARK_POP]
STICKERS.append((SHARK_POP + 1.45, RAPID0, 'laugh', 860, 700, 96, 10))


# above-water spans (the underwater ambience is muted there)
ABOVE = [(UP2, R2_END), (UP0, RAPID0)]
