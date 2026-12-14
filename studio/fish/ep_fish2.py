"""IF I WERE A FISH - part B: rapid fire (rules 8-19), the ending, rule #20 twist and the question (69 - 124 s)."""
import math

import numpy as np
import skia

import ep_fish as A
import fishkit as F
from common_f import (ASK0, END0, GAG, GB, RAPID0, RAPID1, S, TAIL0, TOTAL, big_text, gag_t0, say, sfx, shot, ws, we)
from stick import C, Cam, back, clamp, eout, ein, elastic, fill, io, lerp, lin, qin, qout, seg, smooth, stroke

SAND = F.SAND
HS = A.HS
IMPACTS = []
STICKERS = []
LABELS = []
ABOVE = []
hero = A.hero


def water(c, t, seed=30, deep=0.0, night=0.0, reef_seed=31):
    F.ocean(c, t, x0=-500, x1=1600, deep=deep, night=night, seed=seed)
    F.reef(c, t, -400, 1500, seed=reef_seed)


def cam_at(c, t, t0, z0, z1, cx=540, cy=1250, shakes=()):
    Cam([(t0, dict(zoom=z0, cx=cx, cy=cy)), (t0 + GB, dict(zoom=z1, cx=cx, cy=cy))], list(shakes)).apply(c, t)


GS = GAG / GB


def gag_shot(T):
    """A rapid-fire gag: written on a GB-second local clock, shown over GAG seconds (slower, calmer)."""
    def deco(fn):
        def run(c, t):
            fn(c, T + (t - T) / GS)
        run.__name__ = fn.__name__
        shot(T, T + GAG)(run)
        return fn
    return deco


def greal(T, tl):
    """Timeline time of a moment written on a gag's local clock."""
    return T + (tl - T) * GS


def gsfx(T, tl, name, g=0.0):
    sfx(greal(T, tl), name, g)


# ============================================================================================ RAPID FIRE title
@shot(RAPID0, gag_t0(0))
def s_rapid(c, t):
    u = t - RAPID0
    c.clear(C('#16a7d8'))
    c.save()
    c.translate(540, 960)
    c.rotate(u * 40)
    for k in range(18):
        c.save()
        c.rotate(k * 20)
        S.shape(c, [(0, 0), (1500, -130), (1500, 130)], '#1fb8ea' if k % 2 else '#139ccb', 0)
        c.restore()
    c.restore()
    F.bubbles(c, 540, 1900, t, 18, 500, 1700, 26, seed=40)
    big_text(c, 'RAPID', 540, 820, 190, '#ffd23f', -6, seg(t, RAPID0, RAPID0 + 0.2))
    big_text(c, 'FIRE!', 540, 1030, 220, '#ffffff', -6, seg(t, RAPID0 + 0.12, RAPID0 + 0.32))
    v = seg(t, RAPID0 + 0.35, RAPID0 + 0.5)
    if v > 0:
        c.save()
        c.translate(540, 1250)
        c.scale(back(v), back(v))
        S.rrect(c, -300, -60, 600, 104, 52, '#141418', 0)
        S.text(c, '12 MORE RULES', 0, 16, 56, '#ffd23f', outline=0)
        c.restore()
    hero(c, 540, 2050 - 420 * eout(seg(t, RAPID0 + 0.25, RAPID0 + 0.55)), t, s=1.5, expr='excited', mouth='open',
         mo=0.7, swim=1.5, extras=('bandage',))


sfx(RAPID0, 'whoosh_up', -4)
sfx(RAPID0 + 0.05, 'bass_hit', -6)
sfx(RAPID0 + 0.15, 'ding', -6)
sfx(RAPID0 + 0.4, 'bubbles', -6)

# ============================================================================================ #8 OCTOPUS = INK BOMB
T8 = gag_t0(0)
BOO8, INK8 = T8 + 0.55, T8 + 0.95


@gag_shot(T8)
def s_octopus(c, t):
    cam_at(c, t, T8, 1.55, 1.7, 560, 1290, [(INK8, 14, 0.35)])
    water(c, t, 41, reef_seed=42)
    scared = seg(t, BOO8 + 0.15, BOO8 + 0.3)
    gone = seg(t, INK8 + 0.1, INK8 + 0.5)
    if gone < 1:
        F.octopus(c, lerp(700, 1100, gone), lerp(1310, 1180, gone), t, 0.75, scared, look=(-0.6, 0))
    inked = t >= INK8 + 0.15
    hx = lerp(260, 470, seg(t, T8, BOO8, io))
    hero(c, hx, 1300, t, expr='excited' if t < INK8 else ('blank' if inked else 'shock'),
         mouth='open' if t < INK8 else 'flat', mo=0.7, look=(0.7, 0), extras=('ink',) if inked else ())
    F.ink_cloud(c, 650, 1300, seg(t, INK8, INK8 + 1.4), 230)
    if BOO8 <= t < INK8 + 0.1:
        say(c, 'BOO!', hx + 60, 1140, 46, seg(t, BOO8, BOO8 + 0.12), tail=(-1, 1))
    if t >= T8 + 2.0:
        S.text(c, '*cough*', hx + 20, 1150, 36, '#ffffff', outline=7)


gsfx(T8, BOO8, 'pop', -6)
gsfx(T8, INK8, 'ink', -2)
gsfx(T8, T8 + 2.0, 'cough', -6)
IMPACTS.append(greal(T8, INK8))

# ============================================================================================ #9 PUFFER FOOTBALL
T9 = gag_t0(1)
HEAD9 = (380, 1200)
FR9 = (800, 1200)
HIT9 = [T9 + 0.75 * i for i in range(4)]      # hero, friend, hero, friend


def ball9(t):
    """Puffer ball headed back and forth: it touches the hero's head at even hits, the friend's at odd ones."""
    k = (t - T9) / 0.75
    i = min(int(k), 2)
    u = k - i
    a, b = (HEAD9, FR9) if i % 2 == 0 else (FR9, HEAD9)
    ax, ay = a[0] + (50 if a is HEAD9 else -45), a[1] - (130 if a is HEAD9 else 118)
    bx, by = b[0] + (50 if b is HEAD9 else -45), b[1] - (130 if b is HEAD9 else 118)
    return lerp(ax, bx, u), lerp(ay, by, u) - 190 * math.sin(u * math.pi)


def nod(t, hits):
    """Head-butt: up and back for 0.16 s around each hit."""
    d = min(abs(t - h) for h in hits)
    return max(0.0, 1 - d / 0.16)


@gag_shot(T9)
def s_football(c, t):
    cam_at(c, t, T9, 1.45, 1.5, 590, 1180)
    water(c, t, 43, reef_seed=44)
    k = t - T9
    nh = nod(t, HIT9[0::2])
    nf = nod(t, HIT9[1::2])
    hero(c, HEAD9[0], HEAD9[1] - 26 * nh, t, dir=1, ang=-16 * nh, expr='excited', mouth='open', mo=0.6,
         look=(0.6, -0.8), extras=('bandage',))
    F.friend(c, 0, FR9[0], FR9[1] - 26 * nf, t, dir=-1, ang=16 * nf, expr='excited' if k < 2.4 else 'shock',
             mouth='open', mo=0.6, look=(-0.6, -0.8))
    if k < 2.25:
        bx, by = ball9(t)
        F.puffer(c, bx, by, t, 0.55, 1.0, dir=1, expr='happy' if k < 1.5 else 'worried', ang=k * 400)
    else:
        u = seg(k, 2.25, 2.65, qin)
        bx, by = FR9[0] - 45, FR9[1] - 118
        px, py = lerp(bx, 600, u), lerp(by, 1500, u)
        F.puffer(c, px, py, t, 0.55, 1.0 - u, dir=1, expr='dizzy', ang=k * 400)
        S.stars_ring(c, px, py - 70, 50, t)


for _h in HIT9:
    gsfx(T9, _h, 'boing', -6)
gsfx(T9, T9 + 2.3, 'whistle_down', -8)

# ============================================================================================ #10 STARFISH HUG
T10 = gag_t0(2)
LAND10 = T10 + 0.7
BONK10 = T10 + 2.1
ROCK10 = (920, 380, 430)          # x, w, h of the rock he swims into


@gag_shot(T10)
def s_starfish(c, t):
    cam_at(c, t, T10, 1.6, 1.72, 560, 1260, [(LAND10, 10, 0.25), (BONK10, 14, 0.3)])
    water(c, t, 45, reef_seed=46)
    k = t - T10
    hx = 470 + lerp(0, 260, seg(k, 1.2, 2.1, ein))
    hy = 1260 + 14 * math.sin(k * 7) * (t > LAND10)
    bump = t >= BONK10
    if bump:
        hx -= 30 * seg(t, BONK10, BONK10 + 0.15, eout)
    F.rock(c, ROCK10[0], SAND + 8, ROCK10[1], ROCK10[2])
    hero(c, hx, hy, t, expr='panic' if t >= LAND10 else 'happy', mouth='scream' if t >= LAND10 else 'smile',
         mo=1.0, swim=2.5 if t >= LAND10 else 0.6, ang=-20 if bump else 0, extras=('bandage',))
    if t < LAND10:
        u = seg(t, T10, LAND10, qin)
        F.starfish(c, lerp(560, hx + 50, u), lerp(760, hy - 10, u), t, 0.8, t * 120)
    else:
        F.starfish(c, hx + 48, hy - 10, t, 0.85, 10 * math.sin(t * 6) - (20 if bump else 0))
        if k < 1.2:
            say(c, 'HUG!', hx + 160, hy - 170, 40, seg(t, LAND10, LAND10 + 0.12), tail=(-1, 1))
        elif not bump:
            S.text(c, 'MMPH!!', hx - 40, hy - 120, 40, '#ffffff', outline=8)
    if bump:
        S.burst(c, hx + 115, hy - 10, 70 * (1 - seg(t, BONK10, BONK10 + 0.3)), '#ffffff', 10, 5)
        S.stars_ring(c, hx, hy - 110, 60, t)


gsfx(T10, LAND10, 'squish', -2)
gsfx(T10, LAND10 + 0.1, 'scream_short', -8)
gsfx(T10, BONK10, 'bonk', -2)
IMPACTS.append(greal(T10, BONK10))

# ============================================================================================ #11 HIDE & SEEK
T11 = gag_t0(3)
TURN11 = T11 + 1.45
FOUND11 = T11 + 1.6
HIDE11 = (700, 1480)


@gag_shot(T11)
def s_hide(c, t):
    cam_at(c, t, T11, 1.55, 1.62, 560, 1320)
    water(c, t, 47, reef_seed=48)
    k = t - T11
    hx, hy = HIDE11
    if k < 0.5:
        u = seg(k, 0, 0.5, io)
        hero(c, lerp(470, hx, u), lerp(1260, hy, u), t, expr='grin', mouth='grin', extras=('bandage',))
    else:
        hero(c, hx, hy, t, expr='smug' if t < FOUND11 + 0.3 else 'shock', mouth='smile' if t < FOUND11 + 0.3
             else 'o', mo=0.5, swim=0.25, eye_pop=0.6 * seg(t, FOUND11 + 0.3, FOUND11 + 0.4), extras=('bandage',))
    F.seaweed_patch(c, hx + 30, SAND + 10, t, 6, 330, 150, '#2f9e5f', 3)
    fx, fy = 400, 1290
    turned = t >= TURN11
    F.friend(c, 0, fx, fy, t, dir=1 if turned else -1, expr='sleep' if not turned else 'grin',
             mouth='smile' if not turned else 'grin', look=(0.6, 0.6))
    if k < TURN11 - T11:
        n = 3 - int(k * 2.1)
        say(c, '%d...' % max(1, n), fx - 20, 1110, 40, 1.0, tail=(0, 1))
    elif t >= FOUND11:
        say(c, 'FOUND YOU!', fx + 60, 1100, 40, seg(t, FOUND11, FOUND11 + 0.12), tail=(0, 1))
    if t >= FOUND11 + 0.35:
        S.text(c, '?!', hx + 40, hy - 250, 54, '#ffd23f', outline=8)


gsfx(T11, T11 + 0.1, 'swish', -8)
gsfx(T11, FOUND11, 'ding', -4)
gsfx(T11, FOUND11 + 0.35, 'boing', -8)

# ============================================================================================ #12 TREASURE?!
T12 = gag_t0(4)
OPEN12 = T12 + 0.8
NOPE12 = T12 + 1.35


@gag_shot(T12)
def s_treasure(c, t):
    cam_at(c, t, T12, 1.6, 1.75, 600, 1380, [(NOPE12, 14, 0.3)])
    water(c, t, 49, reef_seed=50)
    lid = seg(t, OPEN12, OPEN12 + 0.25, back)
    if t >= OPEN12:
        # the crab rises out of the chest: drawn before the chest so the box hides its legs
        up = seg(t, OPEN12 + 0.1, OPEN12 + 0.35, eout)
        F.crab(c, 640, lerp(SAND + 20, SAND - 70, up), t, 0.6, -1, awake=1.0, pinch=seg(t, NOPE12 - 0.1, NOPE12), expr='angry',
               reach_k=0.0)
    F.chest(c, 640, SAND + 10, t, 1.0, lid)
    if OPEN12 <= t < OPEN12 + 0.45:
        for k in range(5):
            S.sparkle(c, 560 + k * 40, SAND - 140 - 40 * (k % 2) - 120 * seg(t, OPEN12, OPEN12 + 0.45), 16,
                      '#ffd23f', 1 - seg(t, OPEN12 + 0.2, OPEN12 + 0.45))
    k = t - T12
    if t < NOPE12:
        hx = lerp(360, 455, seg(k, 0, 0.6, io)) + 18 * seg(t, OPEN12 - 0.12, OPEN12, eout)
        hero(c, hx, SAND - 140, t, expr='excited' if t < OPEN12 + 0.3 else 'shock', mouth='open', mo=0.7,
             look=(0.7, 0.5), eye_pop=0.6 * seg(t, OPEN12 + 0.3, OPEN12 + 0.4), extras=('bandage',))
    else:
        u = seg(t, NOPE12, NOPE12 + 0.6, qin)
        hx = lerp(470, -500, u)
        hero(c, hx, SAND - 140 - 120 * u, t, dir=-1, expr='scream', mouth='scream', mo=1.0, swim=3.0,
             extras=('bandage',))
        say(c, 'NOPE!', 470, SAND - 330, 50, seg(t, NOPE12, NOPE12 + 0.12), tail=(-1, 1))
        if u > 0.25:
            S.speed_lines(c, hx + 140, SAND - 140, hx + 300, SAND - 140, 4, 50)


gsfx(T12, OPEN12, 'door_open', -6)
gsfx(T12, OPEN12 + 0.05, 'sparkle', -8)
gsfx(T12, NOPE12 - 0.1, 'pinch', -4)
gsfx(T12, NOPE12, 'zip_in', -4)

# ============================================================================================ #13 BUBBLE RIDE
T13 = gag_t0(5)
IN13 = T13 + 0.55
POP13 = T13 + 1.85


@gag_shot(T13)
def s_bubble(c, t):
    k = t - T13
    rise = seg(t, IN13, POP13, io)
    by = lerp(1380, 520, rise)
    Cam([(T13, dict(zoom=1.4, cx=560, cy=1250)), (IN13, dict(zoom=1.4, cx=560, cy=1250)),
         (POP13, dict(zoom=1.3, cx=560, cy=700), 'io'), (T13 + GB, dict(zoom=1.25, cx=560, cy=900))],
        [(POP13, 10, 0.25)]).apply(c, t)
    water(c, t, 51, reef_seed=52)
    if t < POP13:
        r = lerp(60, 150, seg(t, T13, IN13))
        if t < IN13:
            hero(c, lerp(300, 540, seg(k, 0, 0.55, io)), 1380, t, expr='excited', mouth='open', mo=0.6,
                 extras=('bandage',))
        else:
            hero(c, 560, by, t, expr='happy', mouth='smile', swim=0.3, extras=('bandage',))
        c.drawCircle(560, by if t >= IN13 else 1380, r, fill('#e8fbff', 0.18))
        c.drawCircle(560, by if t >= IN13 else 1380, r, stroke('#ffffff', 6, 0.9))
        c.drawCircle(560 - r * 0.4, (by if t >= IN13 else 1380) - r * 0.4, r * 0.18, fill('#ffffff', 0.9))
        if t >= IN13 + 0.3:
            S.text(c, 'WHEEE!', 790, by + 20, 44, '#ffffff', outline=8)
    else:
        u = seg(t, POP13, POP13 + 0.8, qin)
        hero(c, 560, lerp(520, 1150, u), t, ang=90 * u, expr='deadpan', mouth='flat', swim=0.2,
             extras=('bandage',))
        if t < POP13 + 0.25:
            S.burst(c, 560, 520, 170 * (1 - seg(t, POP13, POP13 + 0.25)), '#ffffff', 12, 5)


gsfx(T13, T13 + 0.1, 'bubbles', -6)
gsfx(T13, IN13, 'boing', -8)
gsfx(T13, POP13, 'pop', 0)
gsfx(T13, POP13 + 0.2, 'whistle_down', -6)
IMPACTS.append(greal(T13, POP13))

# ============================================================================================ #14 NOT FOOD!
T14 = gag_t0(6)
STOP14 = T14 + 1.05


@gag_shot(T14)
def s_bag(c, t):
    cam_at(c, t, T14, 1.5, 1.6, 600, 1220, [(STOP14, 10, 0.25)])
    water(c, t, 53, reef_seed=54)
    k = t - T14
    bag_x = 860 + 220 * seg(t, STOP14 + 0.9, T14 + GB, ein)
    F.plastic_bag(c, bag_x, 1150, t, 1.0)
    if t < STOP14:
        hx = lerp(330, 560, seg(k, 0, 0.95, io))
    else:
        hx = 560 - 60 * seg(t, STOP14, STOP14 + 0.2, eout)
    hero(c, hx, 1200, t, expr='excited' if t < STOP14 else ('shock' if t < STOP14 + 0.9 else 'sad'),
         mouth='open' if t < STOP14 + 0.9 else 'frown', mo=0.9 if t < STOP14 else 0.4, look=(0.8, -0.2),
         eye_pop=0.5 * seg(t, STOP14, STOP14 + 0.1) * (t < STOP14 + 0.9), extras=('bandage',))
    # the friend darts up from below, between him and the bag, facing him
    v = seg(t, STOP14 - 0.3, STOP14, eout)
    fx, fy = lerp(980, 720, v), lerp(1950, 1200, v)
    F.friend(c, 2, fx, fy, t, dir=-1, s=0.6, expr='angry' if t < STOP14 + 0.9 else 'happy', mouth='open',
             mo=0.6, swim=2.0 if v < 1 else 0.6)
    if t >= STOP14:
        say(c, 'NOT FOOD!', fx + 10, 1000, 50, seg(t, STOP14, STOP14 + 0.12), tail=(0, 1), col='#ffe1e6')
        u = seg(t, STOP14 + 0.1, STOP14 + 0.25)
        if u > 0:
            c.save()
            c.translate(bag_x, 1160)
            sc = back(u)
            c.scale(sc, sc)
            for a in (45, -45):
                c.save()
                c.rotate(a)
                S.rrect(c, -95, -14, 190, 28, 14, '#ff2d55', 5)
                c.restore()
            c.restore()
    if t >= STOP14 + 0.9:
        say(c, 'ohh...', hx - 10, 1050, 38, seg(t, STOP14 + 0.9, STOP14 + 1.0), tail=(0, 1))


gsfx(T14, T14 + 0.2, 'swish', -8)
gsfx(T14, STOP14, 'buzzer', -6)
gsfx(T14, STOP14 + 0.05, 'slam', -6)

# ============================================================================================ #15 FISH TRAFFIC
T15 = gag_t0(7)
_r15 = np.random.default_rng(57)
SWARM15 = [(_r15.uniform(0, 0.6), _r15.uniform(-200, 200), _r15.uniform(-260, 260), _r15.uniform(0.28, 0.4))
           for _ in range(54)]


@gag_shot(T15)
def s_traffic(c, t):
    cam_at(c, t, T15, 1.25, 1.3, 560, 1200, [(T15 + 0.6, 10, 0.4)])
    water(c, t, 55, reef_seed=56)
    k = t - T15
    caught = 0.55 <= k < 1.9
    for i, (r0, dx, dy, sc) in enumerate(SWARM15):
        x = 1500 - (k - r0) * 1300 + dx
        y = 1200 + dy
        if -300 < x < 1400:
            F.fish(c, x, y, sc, t + i * 0.37, dir=-1, body='#59a8ff', belly='#cfe6ff', fin='#3c7fd1',
                   tuft=False, expr='normal', mouth='smile', swim=1.5)
    if k < 0.55:
        hero(c, 520, 1200, t, expr='shock', mouth='o', mo=0.6, look=(0.8, 0), eye_pop=0.5 * seg(k, 0.2, 0.4),
             extras=('bandage',))
    elif caught:
        u = seg(k, 0.55, 1.9)
        hero(c, lerp(520, -100, u), 1200 + 60 * math.sin(u * 12), t, ang=u * 720, expr='dizzy', mouth='scream',
             mo=1.0, extras=('bandage',))
    else:
        u = seg(k, 1.9, 2.3, eout)
        hero(c, lerp(-100, 300, u), 1250, t, expr='dizzy', mouth='o', mo=0.3, swim=0.4, extras=('bandage',))
        S.stars_ring(c, lerp(-100, 300, u), 1150, 50, t)


gsfx(T15, T15 + 0.3, 'tornado', -4)
gsfx(T15, T15 + 0.55, 'scream_short', -8)
gsfx(T15, T15 + 1.9, 'dizzy', -8)

# ============================================================================================ #16 SLEEP = EYES OPEN
T16 = gag_t0(8)
POKE16 = T16 + 1.2
AWAKE16 = T16 + 1.45


@gag_shot(T16)
def s_sleep(c, t):
    cam_at(c, t, T16, 1.75, 1.85, 580, 1420, [(AWAKE16, 14, 0.3)])
    water(c, t, 58, night=0.75, reef_seed=59)
    awake = t >= AWAKE16
    hero(c, 650, SAND - 120, t, expr='blank' if not awake else 'shock', mouth='flat' if not awake else 'scream',
         mo=0.8, swim=0.15, eye_pop=0.8 * awake, extras=('bandage',))
    if not awake:
        for k in range(3):
            a = ((t * 0.8 + k / 3.0) % 1.0)
            S.text(c, 'Z', 730 + k * 22, SAND - 230 - a * 110, 30 + k * 8, '#ffffff', outline=6, alpha=1 - a)
    p = seg(t, POKE16 - 0.3, POKE16, io) * (1 - seg(t, AWAKE16 + 0.05, AWAKE16 + 0.3))
    F.friend(c, 1, lerp(400, 495, p), SAND - 150 - 60 * seg(t, AWAKE16, AWAKE16 + 0.2), t, dir=1,
             expr='worried' if not awake else 'scream', mouth='o' if not awake else 'scream', mo=0.8,
             eye_pop=0.8 if awake else 0.0)
    if T16 + 0.4 <= t < AWAKE16:
        say(c, 'is he... dead?', 440, SAND - 330, 34, seg(t, T16 + 0.4, T16 + 0.55), tail=(-1, 1))
    if awake:
        say(c, "I'M AWAKE!", 650, SAND - 340, 44, seg(t, AWAKE16, AWAKE16 + 0.12), tail=(0, 1))


gsfx(T16, T16, 'snore', -8)
gsfx(T16, POKE16, 'boink', -6)
gsfx(T16, AWAKE16, 'gasp_wake', -2)
gsfx(T16, AWAKE16 + 0.05, 'scream_short', -6)

# ============================================================================================ #17 BREAD RAIN
T17 = gag_t0(9)
CHECK17 = T17 + 0.5
EAT17 = T17 + 1.25


_r17 = np.random.default_rng(62)
BREAD17 = [(_r17.uniform(260, 860), _r17.uniform(0, 1.6), _r17.uniform(0, 360)) for _ in range(16)]
CRUMB17 = (640, 1180)            # the piece he inspects, right in front of his face


@gag_shot(T17)
def s_bread(c, t):
    cam_at(c, t, T17, 1.45, 1.5, 560, 1170)
    water(c, t, 60, reef_seed=61)
    k = t - T17
    eaten = t >= EAT17
    for i, (x, d, a) in enumerate(BREAD17):
        y = 480 + (k + d) * 260
        if y < 1560 and not (eaten and i % 3 == 0):
            F.bread(c, x, y, 1.0, a + k * 60)
    cx, cy = CRUMB17
    cy = lerp(700, cy, seg(k, 0, 0.5, eout)) + 6 * math.sin(k * 3)
    if t < EAT17 + 0.15:
        F.bread(c, cx, cy, 1.3, 10)
    if t < CHECK17:
        hero(c, 540, 1250, t, expr='excited', mouth='open', mo=0.6, look=(0.4, -0.8), extras=('bandage',))
    elif t < CHECK17 + 0.5:
        hero(c, 540, 1250, t, expr='focus', mouth='flat', look=(0.8, -0.4), extras=('bandage',))
        S.text(c, 'hook?', 540, 1110, 40, '#ffffff', outline=7)
    elif t < EAT17:
        hero(c, 540, 1250, t, expr='excited', mouth='open', mo=0.6, look=(0.6, -0.4), extras=('bandage',))
        S.text(c, 'no hook!', 540, 1110, 40, '#5bd17a', outline=7)
    else:
        hero(c, 560, 1230 - 20 * abs(math.sin(k * 8)), t, expr='happy', mouth='chew', extras=('bandage',))
        for i in range(2):
            F.friend(c, i, 330 + i * 470, 1300, t, dir=1 if i == 0 else -1, expr='happy', mouth='chew')
        big_text(c, 'FREE FOOD!', 560, 1480, 64, '#ffd23f', -4, seg(t, EAT17, EAT17 + 0.15))


gsfx(T17, T17 + 0.1, 'plop', -8)
gsfx(T17, T17 + 0.4, 'plop', -10)
gsfx(T17, CHECK17, 'tick', -8)
gsfx(T17, EAT17, 'cheer_pop', -6)
gsfx(T17, EAT17 + 0.2, 'crunch', -4)
gsfx(T17, EAT17 + 0.6, 'crunch', -6)

# ============================================================================================ #18 SEAGULL!
T18 = gag_t0(10)
JUMP18 = T18 + 0.35
GRAB18 = T18 + 0.95
DIVE18 = T18 + 1.6
ABOVE.append((T18, T18 + GAG))


def above_water_path(t, x0=-900, x1=2000):
    """Everything above the wavy sea surface (same curve as fishkit.waves), for clipping."""
    pa = skia.Path()
    pa.moveTo(x0, -1500)
    for i in range(121):
        x = lerp(x0, x1, i / 120)
        pa.lineTo(x, F.WATER_Y + 14 * math.sin(x * 0.02 + t * 3) + 8 * math.sin(x * 0.05 - t * 2))
    pa.lineTo(x1, -1500)
    pa.close()
    return pa


def jump18(t):
    u = seg(t, JUMP18, JUMP18 + 1.1)
    return lerp(380, 700, u), F.WATER_Y + 60 - 520 * math.sin(u * math.pi), lerp(-50, 60, u)


@gag_shot(T18)
def s_seagull(c, t):
    Cam([(T18, dict(zoom=1.2, cx=560, cy=900)), (T18 + GB, dict(zoom=1.25, cx=600, cy=880))],
        [(DIVE18 + 0.25, 14, 0.4)]).apply(c, t)
    F.above(c, t)
    k = t - T18
    if JUMP18 <= t < JUMP18 + 1.1:
        hx, hy, ang = jump18(t)
        hero(c, hx, hy, t, ang=ang, expr='excited' if t < GRAB18 - 0.1 else 'scream',
             mouth='open' if t < GRAB18 - 0.1 else 'scream', mo=0.8, extras=('bandage',))
        if t < GRAB18:
            S.text(c, 'WHEE!', hx - 40, hy - 150, 40, '#ffffff', outline=7)
    if t < DIVE18 + 0.25:
        gx = lerp(1300, 760, seg(t, T18 + 0.4, GRAB18, io)) - 120 * seg(t, GRAB18, DIVE18, qin)
        gy = lerp(300, 640, seg(t, T18 + 0.4, GRAB18, io)) + 600 * seg(t, GRAB18 + 0.1, DIVE18 + 0.25, qin)
        F.seagull(c, gx, gy, t, 1.1, -1, flap=1.0, dive=seg(t, GRAB18, DIVE18))
    else:
        F.seagull(c, 620, F.WATER_Y - 30 + 6 * math.sin(t * 3), t, 1.0, -1, flap=0.1)
        F.kelp(c, 640, F.WATER_Y - 70, 50, t, '#2f9e5f', 0.5, 1.0, 3, 16)
        say(c, '...', 720, F.WATER_Y - 230, 58, seg(t, DIVE18 + 0.4, DIVE18 + 0.5), tail=(-1, 1))
        # the hero peeks out further away and laughs at it
        pk = seg(t, DIVE18 + 0.45, DIVE18 + 0.7, eout)
        if pk > 0:
            c.save()
            c.clipPath(above_water_path(t))
            hero(c, 300, F.WATER_Y + 60 - 60 * pk, t, ang=-25, expr='grin', mouth='grin', swim=0.3,
                 extras=('bandage',))
            c.restore()
            if t >= DIVE18 + 0.75:
                S.text(c, 'HA!', 280, F.WATER_Y - 150, 48, '#ffd23f', outline=8)
    if DIVE18 <= t < DIVE18 + 0.4:
        S.burst(c, 640, F.WATER_Y, 120 * (1 - seg(t, DIVE18 + 0.1, DIVE18 + 0.4)), '#bfe9ff', 12, 6)


gsfx(T18, JUMP18, 'splash', -6)
gsfx(T18, T18 + 0.5, 'caw', -2)
gsfx(T18, GRAB18, 'chomp_air', -4)
gsfx(T18, JUMP18 + 1.1, 'splash', -6)
gsfx(T18, DIVE18 + 0.15, 'splash', 0)
gsfx(T18, DIVE18 + 0.75, 'giggle', -6)
IMPACTS.append(greal(T18, DIVE18 + 0.15))

# ============================================================================================ #19 DISCO JELLY
T19 = gag_t0(11)
DISCO = ['#ff5fa8', '#5fd2ff', '#ffe25f', '#9b7bff', '#5fff9b']


@gag_shot(T19)
def s_disco(c, t):
    cam_at(c, t, T19, 1.35, 1.45, 560, 1180)
    k = t - T19
    col = DISCO[int(k * 6) % len(DISCO)]
    water(c, t, 63, night=0.6, reef_seed=64)
    for i in range(5):
        a = k * 3 + i * 1.3
        p = skia.Paint(AntiAlias=True)
        p.setColor(C(DISCO[(i + int(k * 6)) % 5], 0.22))
        c.drawPath(S.path_of([(560, 880), (560 + 900 * math.cos(a) - 120, 880 + 900 * math.sin(a) + 700),
                              (560 + 900 * math.cos(a) + 120, 880 + 900 * math.sin(a) + 700)], True), p)
    F.jelly(c, 560, 900, t, 1.1, col, glow=1.0)
    bob = 30 * math.sin(k * 10)
    hero(c, 360, 1250 + bob, t, ang=12 * math.sin(k * 10), expr='happy', mouth='open', mo=0.6, extras=('bandage',))
    F.friend(c, 0, 760, 1250 - bob, t, dir=-1, expr='happy', mouth='open', mo=0.6, ang=-12 * math.sin(k * 10))
    F.puffer(c, 560, 1420 + bob * 0.5, t, 0.5, 0.5 + 0.5 * math.sin(k * 10), expr='happy', ang=k * 200)
    for i in range(3):
        ph = ((k * 1.2 + i / 3.0) % 1.0)
        S.text(c, '~', 300 + i * 220, 1000 - ph * 80, 50, col, outline=6, alpha=1 - ph)


gsfx(T19, T19, 'disco', -2)

# ================================================================================================ ENDING
E_HON = RAPID1
E_HARD = ws(119) - 0.07
E_SHARK = ws(123) - 0.09
E_HOOK = ws(124) - 0.1
E_SNACK = ws(125) - 0.1
E_EVERY = ws(127) - 0.1
E_PLAY = ws(130) - 0.07
E_TEN = ws(136) - 0.1
E_AGAIN = ws(140) - 0.08


@shot(E_HON, E_SHARK)
def s_honest(c, t):
    Cam([(E_HON, dict(zoom=2.0, cx=540, cy=1420)), (E_SHARK, dict(zoom=2.15, cx=540, cy=1430))]).apply(c, t)
    F.ocean(c, t, x0=-200, x1=1300, seed=70)
    F.rock(c, 540, SAND + 8, 320, 130)
    sigh = t >= E_HARD
    hero(c, 540, SAND - 180 + 8 * sigh * math.sin(t * 2), t, expr='sad' if sigh else 'normal',
         mouth='frown' if sigh else 'flat', swim=0.25, look=(0, 0), facing=0.0, extras=('bandage',))
    if sigh:
        F.bubbles(c, 600, SAND - 260, t, 3, 10, 160, 9, seed=71)


@shot(E_SHARK, E_HOOK)
def s_flash_shark(c, t):
    Cam([(E_SHARK, dict(zoom=1.9, cx=700, cy=1080)), (E_HOOK, dict(zoom=2.1, cx=720, cy=1080))]).apply(c, t)
    F.ocean(c, t, x0=-300, x1=1500, deep=0.6, seed=72)
    F.shark(c, 560, 1100, t, 1.0, 1, jaw=0.8, expr='angry', look=(0.8, 0.2))


@shot(E_HOOK, E_SNACK)
def s_flash_hook(c, t):
    Cam([(E_HOOK, dict(zoom=2.2, cx=560, cy=1100)), (E_SNACK, dict(zoom=2.4, cx=560, cy=1100))]).apply(c, t)
    F.ocean(c, t, x0=-200, x1=1300, deep=0.3, seed=73)
    F.hook(c, 560 + 20 * math.sin(t * 3), 1120, t, worm=True, line_top=-300, s=1.3)


@shot(E_SNACK, E_EVERY)
def s_snacks(c, t):
    Cam([(E_SNACK, dict(zoom=1.9, cx=560, cy=1350)), (E_EVERY, dict(zoom=2.0, cx=560, cy=1350))]).apply(c, t)
    F.ocean(c, t, x0=-200, x1=1300, seed=74)
    F.reef(c, t, -100, 1200, seed=75)
    k = t - E_SNACK
    F.shrimp(c, lerp(700, 1300, seg(k, 0.2, 1.2, ein)), 1330, t, 0.9, 1)
    hero(c, 500, 1340, t, expr='sad', mouth='open', mo=0.4, look=(0.8, 0), swim=0.3, extras=('bandage',))
    if k > 0.4:
        S.text(c, 'grrrowl', 470, 1500, 34, '#ffffff', outline=7, alpha=seg(k, 0.4, 0.6))


@shot(E_EVERY, E_TEN)
def s_play(c, t):
    Cam([(E_EVERY, dict(zoom=1.35, cx=600, cy=1200)), (E_PLAY, dict(zoom=1.3, cx=600, cy=1200)),
         (E_TEN, dict(zoom=1.25, cx=600, cy=1200))]).apply(c, t)
    F.ocean(c, t, x0=-400, x1=1600, seed=76)
    F.reef(c, t, -300, 1500, seed=77)
    p = skia.Paint(AntiAlias=True)
    p.setColor(C('#fff3c4', 0.18))
    c.drawRect(skia.Rect.MakeLTRB(-900, -900, 2000, 2800), p)
    k = t - E_EVERY
    for i in range(4):
        a = k * 2.0 + i * math.pi / 2
        x = 600 + math.cos(a) * 330
        y = 1210 + math.sin(a) * 190
        d = -1 if math.sin(a) > 0 else 1
        if i == 0:
            hero(c, x, y, t, dir=d, expr='happy', mouth='open', mo=0.6, swim=2.0, extras=('bandage',))
        elif i == 3:
            F.puffer(c, x, y, t, 0.7, 0.0, dir=d, expr='happy')
        else:
            F.friend(c, i - 1, x, y, t, dir=d, expr='happy', mouth='open', mo=0.6, swim=2.0)
    if t >= E_PLAY:
        for i in range(3):
            ph = ((k * 1.3 + i / 3) % 1.0)
            S.text(c, 'HA', 400 + i * 200, 1480 - ph * 90, 42, '#ffffff', outline=7, alpha=1 - ph)


def score_card(c, x, y, s, txt, ang):
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    c.scale(s, s)
    c.drawLine(0, 30, 0, 170, stroke('#1d1d24', 14))
    c.drawLine(0, 30, 0, 170, stroke('#c98b52', 8))
    S.rrect(c, -150, -110, 300, 150, 20, '#ffffff', 8)
    S.text(c, txt, 0, -10, 92, '#ff2d55', outline=0)
    c.restore()


@shot(E_TEN, E_AGAIN)
def s_ten(c, t):
    Cam([(E_TEN, dict(zoom=1.9, cx=560, cy=1250)), (E_AGAIN, dict(zoom=2.0, cx=560, cy=1250))],
        [(E_TEN + 0.12, 8, 0.2)]).apply(c, t)
    F.ocean(c, t, x0=-200, x1=1300, seed=78)
    F.reef(c, t, -100, 1200, seed=79)
    up = seg(t, E_TEN, E_TEN + 0.18, back)
    hx, hy = 520, 1330
    hero(c, hx, hy, t, expr='proud', mouth='grin', facing=0.2, extras=('bandage',))
    # the fin grips the stick on his side; the card rises out of it
    gx, gy = hx + 40, hy + 8
    cx, cy = gx, gy - 119 * (0.35 + 0.65 * up)
    wob = 4 * math.sin(t * 3)
    c.save()
    c.clipRect(skia.Rect.MakeLTRB(-900, -900, 2000, gy + 4))
    score_card(c, cx, cy, 0.7, '10/10', wob)
    c.restore()
    S.oval(c, gx, gy, 26, 17, '#ff6a2a', 5)
    for k in range(3):
        a = t * 3 + k * 2.1
        S.sparkle(c, cx + math.cos(a) * 190, cy - 60 + math.sin(a) * 90, 18, '#ffd23f')


SLEEP_X, SLEEP_Y = 540, SAND - 158


def bed(c, t, night):
    """The quiet spot where he falls asleep: open sand, a flat rock, kelp far behind."""
    F.ocean(c, t, x0=-300, x1=1400, seed=80, night=night)
    for x, h, sd in ((300, 380, 1), (780, 430, 2), (835, 300, 3)):
        F.kelp(c, x, SAND + 10, h, t, '#2f9e5f', 1.0, 1.0, sd)
    F.coral(c, 330, SAND + 10, 0.7, '#b48cff', t)
    F.rock(c, SLEEP_X, SAND + 8, 360, 130)


@shot(E_AGAIN, TAIL0)
def s_again(c, t):
    Cam([(E_AGAIN, dict(zoom=1.85, cx=540, cy=1450)), (TAIL0, dict(zoom=2.05, cx=540, cy=1460))]).apply(c, t)
    bed(c, t, 0.3 * seg(t, E_AGAIN, TAIL0))
    k = t - E_AGAIN
    yawn = k < 0.55
    hero(c, SLEEP_X, lerp(SLEEP_Y - 120, SLEEP_Y, seg(k, 0.4, 0.9, io)), t, expr='yawn' if yawn else 'blank',
         mouth='open' if yawn else 'flat', mo=1.0, swim=0.3, extras=('bandage',))
    if k > 0.9:
        for i in range(3):
            a = ((t * 0.8 + i / 3.0) % 1.0)
            S.text(c, 'Z', SLEEP_X + 80 + i * 22, SLEEP_Y - 130 - a * 110, 30 + i * 8, '#ffffff', outline=6,
                   alpha=1 - a)


sfx(E_HON + 0.1, 'bubbles', -12)
sfx(E_HARD + 0.3, 'aww', -12)
sfx(E_SHARK, 'chomp_air', -4)
sfx(E_HOOK, 'ting', -6)
sfx(E_SNACK + 0.4, 'stomach', -4)
sfx(E_EVERY, 'sparkle', -8)
sfx(E_PLAY, 'giggle', -6)
sfx(E_TEN, 'cheer_pop', -6)
sfx(E_AGAIN, 'yawn', -6)

# ============================================================================================ TAIL: rule #20
SPARK = TAIL0 + 1.4
POOF = TAIL0 + 2.0
REVEAL = POOF + 0.5
NOT_AGAIN = REVEAL + 0.2
BANNER20 = (TAIL0 + 0.02, TAIL0 + 1.45)


@shot(TAIL0, ASK0 - 0.05)
def s_twist(c, t):
    Cam([(TAIL0, dict(zoom=2.05, cx=540, cy=1460)), (POOF, dict(zoom=1.9, cx=540, cy=1400)),
         (REVEAL, dict(zoom=1.75, cx=540, cy=1350), 'eout'), (ASK0, dict(zoom=1.8, cx=540, cy=1350))],
        [(NOT_AGAIN, 26, 0.6)]).apply(c, t)
    bed(c, t, 0.3)
    if t < POOF + 0.12:
        hero(c, SLEEP_X, SLEEP_Y, t, expr='blank', mouth='flat', swim=0.2, extras=('bandage',))
        if t < SPARK:
            for i in range(3):
                a = ((t * 0.8 + i / 3.0) % 1.0)
                S.text(c, 'Z', SLEEP_X + 80 + i * 22, SLEEP_Y - 130 - a * 110, 30 + i * 8, '#ffffff', outline=6,
                       alpha=1 - a)
        else:
            for k in range(6):
                a = t * 9 + k * 1.05
                S.sparkle(c, SLEEP_X + math.cos(a) * 160, SLEEP_Y - 60 + math.sin(a) * 100, 18, '#ffe36b')
    else:
        mystery(c, SLEEP_X, SLEEP_Y - 40, t, seg(t, REVEAL - 0.2, REVEAL + 0.2))
    E1poof(c, SLEEP_X, SLEEP_Y - 60, 230, seg(t, POOF - 0.05, POOF + 0.55))


def E1poof(c, x, y, r, u):
    import ep as E1
    E1.poof(c, x, y, r, u)


def mystery(c, x, y, t, a):
    """A dark shape with glowing eyes: what will I be next?"""
    if a <= 0:
        return
    c.save()
    c.translate(x, y)
    w = 1 + 0.04 * math.sin(t * 5)
    c.scale(w, 1 / w)
    pts = []
    for k in range(14):
        ang = k / 14 * 2 * math.pi
        r = 150 + 30 * math.sin(k * 2.3 + t * 3)
        pts.append((math.cos(ang) * r, math.sin(ang) * r * 0.9 - 40))
    S.shape(c, pts, '#141418', 0, smooth_k=0.3, alpha=a)
    blink = 0.15 if (t % 2.3) < 0.12 else 1.0
    for sx in (-1, 1):
        S.oval(c, sx * 48, -60, 22, 28 * blink, '#ffffff', 0, alpha=a)
    c.restore()
    S.text(c, '?', x + 10 * math.sin(t * 4), y - 230, 150, '#ffd23f', outline=16, alpha=a)


@shot(ASK0 - 0.05, END0)
def s_ask(c, t):
    Cam([(ASK0 - 0.05, dict(zoom=1.8, cx=540, cy=1350)), (ASK0 + 0.4, dict(zoom=1.5, cx=540, cy=1300), 'io'),
         (END0, dict(zoom=1.56, cx=540, cy=1300))]).apply(c, t)
    bed(c, t, 0.3)
    mystery(c, SLEEP_X, SLEEP_Y - 40, t, 1.0)


def ask_overlay(c, t):
    if not (ASK0 - 0.05 <= t < END0):
        return
    u = seg(t, ASK0, ASK0 + 0.2)
    c.save()
    c.translate(540, 420)
    c.scale(back(u), back(u))
    S.rrect(c, -470, -150, 940, 290, 50, '#141418', 0)
    S.text(c, 'WHAT SHOULD I', 0, -40, 84, '#ffffff', outline=0)
    S.text(c, 'WAKE UP AS NEXT?', 0, 70, 84, '#ffd23f', outline=0)
    c.restore()
    v = seg(t, ASK0 + 0.5, ASK0 + 0.7)
    if v > 0:
        c.save()
        c.translate(540, 1560)
        c.scale(back(v), back(v))
        S.rrect(c, -330, -70, 660, 130, 65, '#ff2d55', 10)
        S.text(c, 'COMMENT BELOW', 0, 24, 66, '#ffffff', outline=0)
        c.restore()
        bob = 18 * math.sin(t * 8)
        S.shape(c, [(500, 1660 + bob), (580, 1660 + bob), (580, 1730 + bob), (620, 1730 + bob), (540, 1800 + bob),
                    (460, 1730 + bob), (500, 1730 + bob)], '#ffd23f', 8)


@shot(END0, TOTAL + 0.01)
def s_end(c, t):
    k = t - END0
    c.clear(C('#0f4c75'))
    c.save()
    c.translate(540, 960)
    c.rotate(k * 12)
    for i in range(16):
        c.save()
        c.rotate(i * 22.5)
        S.shape(c, [(0, 0), (1400, -110), (1400, 110)], '#135f91' if i % 2 else '#11567f', 0)
        c.restore()
    c.restore()
    F.bubbles(c, 540, 1950, t, 16, 520, 1900, 22, seed=90)
    u = seg(k, 0.0, 0.25)
    c.save()
    c.translate(540, 560)
    c.scale(back(u), back(u))
    S.text(c, 'IF I WERE', 0, 0, 100, '#ffffff', outline=16)
    S.text(c, 'A FISH', 0, 160, 170, '#ffb347', outline=22)
    c.restore()
    hero(c, 540, 1180 - 40 * abs(math.sin(k * 6)) + 400 * (1 - eout(seg(k, 0.1, 0.4))), t, s=1.5,
         ang=10 * math.sin(k * 6), expr='happy', mouth='open', mo=0.5, extras=('bandage',))
    v = seg(k, 0.4, 0.62)
    c.save()
    c.translate(540, 1500)
    c.scale(back(v), back(v))
    S.rrect(c, -340, -74, 680, 136, 68, '#ff2d55', 10)
    S.text(c, 'COMMENT + FOLLOW', 0, 22, 58, '#ffffff', outline=0)
    c.restore()
    w = seg(k, 0.7, 0.9)
    if w > 0:
        S.text(c, 'YOU DECIDE PART 4!', 540, 1690, 52, '#ffd23f', outline=8, alpha=w)


sfx(TAIL0 + 0.05, 'snore', -10)
sfx(SPARK, 'sparkle', -4)
sfx(SPARK + 0.1, 'cosmic', -8)
sfx(POOF, 'poof_big', 0)
sfx(REVEAL, 'sting', -4)
sfx(NOT_AGAIN, 'scream', -3)
sfx(NOT_AGAIN + 0.02, 'slam', -4)
sfx(ASK0, 'whoosh', -6)
sfx(ASK0 + 0.5, 'ding', -6)
sfx(END0, 'whoosh_up', -8)
IMPACTS.append(NOT_AGAIN)


def not_again(c, t):
    if not (NOT_AGAIN <= t < ASK0 - 0.05):
        return
    u = seg(t, NOT_AGAIN, NOT_AGAIN + 0.18)
    c.save()
    c.translate(540, 1580)
    c.rotate(-6 + 3 * math.sin(t * 30) * (1 - seg(t, NOT_AGAIN + 0.6, NOT_AGAIN + 1.0)))
    sc = back(u)
    c.scale(sc, sc)
    S.text(c, 'NOT', 0, -50, 100, '#ffffff', outline=16, ocol='#ff2d55')
    S.text(c, 'AGAIN!!', 0, 70, 130, '#ffd23f', outline=18, ocol='#141418')
    c.restore()


def overlay(c, t):
    ask_overlay(c, t)
    not_again(c, t)
    t0, t1 = BANNER20
    if t0 <= t < t1:
        u = seg(t, t0, t0 + 0.18)
        sc = (2.2 - 1.2 * eout(u)) * (1 - seg(t, t1 - 0.15, t1))
        c.save()
        c.translate(540, 420)
        c.rotate(-4)
        c.scale(sc, sc)
        S.rrect(c, -380, -96, 760, 250, 34, '#ff2d55', 12, '#141418')
        S.text(c, 'RULE #20', 0, 18, 96, '#ffffff', outline=0)
        S.text(c, 'NEVER FALL ASLEEP', 0, 110, 56, '#ffd23f', outline=0)
        c.restore()
