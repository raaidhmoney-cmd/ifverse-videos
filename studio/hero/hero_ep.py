"""IF I WERE A SUPERHERO - every shot keyed to the narration (same engine and look as the Girl video, bright
Billionaire-level light). Only the hero changes; the family stays normal. ~24 shots, a punch on every joke,
a freeze on Mom fainting (again) and a slow-mo replay of the cat hissing at me."""
import json
import math
import sys

sys.path.insert(0, '/home/claude/stick')
sys.path.insert(0, '/home/claude/stick/baby')
sys.path.insert(0, '/home/claude/stick/ghost')
sys.path.insert(0, '/home/claude/stick/hero')
import skia  # noqa: E402

import baby_kit as BB  # noqa: E402
import ep as E1  # noqa: E402
import ghost_kit as GK  # noqa: E402
import hero_kit as H  # noqa: E402
import props_cat as PC  # noqa: E402
import stick as S  # noqa: E402
from stick import Cam, back, clamp, eout, fill, figure, io, lerp, qin, seg  # noqa: E402

VO = '/home/claude/stick/hero/vo/'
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
        SHOTS.append((t0, t1, fn))
        return fn
    return deco


def sfx(t, name, g=0.0):
    EVENTS.append((t, name, g))


P = E1.P
J = E1.joints_of
G = H.G
shadow = E1.shadow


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
    c.translate(k['cx'] - (S.W / 2) / z, k['cy'] - (S.H / 2) / z)
    c.scale(1 / z, 1 / z)
    fn(c)
    c.restore()


def burst(c, x, y, u, r0=180, r1=620, col='#ffe066'):
    if not 0 <= u < 1:
        return
    r = lerp(r0, r1, eout(u))
    c.drawCircle(x, y, r, S.stroke(col, 18 * (1 - u) + 2, 1 - u))
    c.drawCircle(x, y, r * 0.78, S.stroke('#ffffff', 8 * (1 - u) + 1, 0.8 * (1 - u)))
    for k in range(10):
        a = k * 0.628
        d = lerp(r0 * 0.9, r1 * 0.7, eout(u))
        S.sparkle(c, x + math.cos(a) * d, y + math.sin(a) * d * 0.75, 22 * (1 - u) + 6, col, 1 - u)


def hero_float(c, t, x, y, s=1.0, expr='smug', facing=0.3, wind=1.0, glow=0.0, **kw):
    p = H.hero_pose(x, y + 8 * math.sin(t * 3), s, None, facing=facing, expr=expr,
                    ll1=-6, ll2=-12, lr1=8, lr2=-2)
    p.update(kw)
    j = H.superhero(c, p, t, wind, glow)
    return p, j


def hero_stand(c, t, x, s=1.0, expr='smug', facing=0.3, ground=G, **kw):
    p = H.hero_pose(x, 0, s, ground, facing=facing, expr=expr)
    p.update(kw)
    shadow(c, x, ground, 120 * s)
    j = H.superhero(c, p, t, 0.6)
    return p, j


def faint_pose(x, u, lean=0.0, ground=G, side=-1, **kw):
    """Mom fainting backwards like in the Girl video: pivot on the feet, rot 88 * u; side -1 falls to the left
    (into the room, so she stays in the picture)."""
    p = P(x=x, y=0, s=1.0, ground=None, facing=-side, pivot='feet', rot=side * 88 * u, torso=lean * (1 - u),
          al1=-17, al2=-9, ar1=17, ar2=9, **H.MOM)
    p.update(kw)
    j0 = J(dict(p, rot=0, pivot='hip', y=0))
    p['y'] = ground - max(j0['ftl'][1], j0['ftr'][1]) - 6
    return p


def mom(c, t, x, expr='normal', facing=-0.4, ground=G, **kw):
    p = P(x=x, y=0, s=1.0, ground=ground, facing=facing, expr=expr, **H.MOM)
    p.update(kw)
    shadow(c, x, ground, 120)
    j = figure(c, p, t)
    return p, j


def door(c, x=900):
    """The bedroom door frame on the right, open."""
    S.rrect(c, x - 140, 900, 280, 660, 8, '#c98b52', 7)
    S.rrect(c, x - 112, 928, 224, 632, 4, '#f3e3cc', 0)
    S.shape(c, [(x + 112, 928), (x + 200, 960), (x + 200, 1540), (x + 112, 1560)], '#a8744c', 6)


# ===================================================================================== 1. the change (0.0 s)
# Frame 0 already shows the NEW character: the hero in his superhero suit, floating over his bed in a golden burst.
T1 = ws(9) - 0.1
JOY = ws(5) - 0.05


@shot(0.0, T1)
def s_wake(c, t):
    Cam([(0, dict(zoom=1.25, cx=420, cy=1120)), (0.5, dict(zoom=1.55, cx=420, cy=1090), 'eout'),
         (T1, dict(zoom=1.32, cx=440, cy=1080), 'io')], [(0.0, 8, 0.3), (JOY + 0.03, 7, 0.25)]).apply(c, t)
    H.bedroom(c, t)
    up = seg(t, JOY, JOY + 0.25, back)
    if t < JOY:
        kw = dict(al1=-40, al2=10, ar1=40, ar2=-10, eye_pop=0.5)        # hands on hips... then the big moment
        expr = 'shock'
    else:
        kw = dict(al1=lerp(-40, -150, up), al2=lerp(10, -172, up), ar1=lerp(40, 150, up), ar2=lerp(-10, 172, up))
        expr = 'excited'
    hero_float(c, t, 380, 1130 - 30 * up, 1.0, expr, 0.15, wind=1.4, glow=1.0 - 0.6 * seg(t, 0.4, 1.4), **kw)
    burst(c, 380, 1080, seg(t, 0.0, 0.45))
    for k in range(8):
        a = t * 2.2 + k * 0.8
        S.sparkle(c, 380 + math.cos(a) * 260, 1000 + math.sin(a) * 200, 14 + 6 * math.sin(t * 9 + k), '#ffe066')


sfx(0.0, 'sparkle', -6)
sfx(0.02, 'whoosh_up', -8)
sfx(JOY, 'gasp_ding', -8)
IMPACTS.append(JOY + 0.03)


# ===================================================================================== 2. I stretched... and punched right through the ceiling
STRETCH = ws(10) - 0.05
PUNCH = ws(13)
ROOF0 = ws(15) - 0.05
T2 = ws(17) - 0.12
HOLE_X = 470


def stretch_kw(t):
    st = seg(t, STRETCH, STRETCH + 0.4, io)
    return dict(al1=lerp(-40, -150, st), al2=lerp(10, -170, st), ar1=lerp(40, 150, st), ar2=lerp(-10, 170, st))


@shot(T1, ROOF0)
def s_punch(c, t):
    Cam([(T1, dict(zoom=1.1, cx=480, cy=880)), (PUNCH - 0.05, dict(zoom=1.2, cx=470, cy=600), 'io'),
         (ROOF0, dict(zoom=1.28, cx=470, cy=580))], [(PUNCH, 18, 0.4)]).apply(c, t)
    H.bedroom(c, t)
    rise = seg(t, STRETCH, PUNCH, io)
    y = lerp(1100, 640, rise)
    if t < PUNCH - 0.12:
        hero_float(c, t, 420, y, 1.0, 'sleep' if t < STRETCH + 0.5 else 'happy', 0.1, **stretch_kw(t))
    else:
        hit = seg(t, PUNCH - 0.12, PUNCH, qin)
        hero_float(c, t, 420, y, 1.0, 'shock' if t >= PUNCH + 0.1 else 'determined', 0.1, al1=-40, al2=-20,
                   ar1=lerp(150, 176, hit), ar2=lerp(170, 179, hit), eye_pop=0.6 if t >= PUNCH + 0.1 else 0.0)
        H.ceiling_hole(c, HOLE_X, seg(t, PUNCH, PUNCH + 0.05), t, PUNCH)


sfx(STRETCH, 'strain', -12)
sfx(PUNCH - 0.08, 'whoosh', -6)
sfx(PUNCH, 'crash', -1)
sfx(PUNCH + 0.05, 'debris', -6)
IMPACTS.append(PUNCH)


@shot(ROOF0, T2)
def s_roof(c, t):
    Cam([(ROOF0, dict(zoom=1.35, cx=480, cy=980)), (T2, dict(zoom=1.0, cx=540, cy=1000), 'eout')],
        [(ROOF0 + 0.05, 14, 0.35)]).apply(c, t)
    H.roof(c, t, seg(t, ROOF0, ROOF0 + 0.9), seg(t, ROOF0 + 0.1, T2))


sfx(ROOF0 + 0.02, 'boom', -4)
sfx(ROOF0 + 0.15, 'tweet', -10)


# ===================================================================================== 3. Mom saw the hole, and fainted. Again.
MOM_IN = ws(17) - 0.25
SEE = ws(18)
FALL0 = ws(22) - 0.05
LAND = FALL0 + 0.42
COUNT = ws(23) - 0.05
MOMX = 860


def bedroom_hole(c, t, hole=1.0):
    H.bedroom(c, t)
    door(c, 900)
    H.ceiling_hole(c, HOLE_X, hole, t, -10)


@shot(T2, FREEZE0 + 0.001)
def s_faint(c, t):
    Cam([(T2, dict(zoom=1.0, cx=600, cy=1000)), (SEE, dict(zoom=1.06, cx=620, cy=1010), 'io'),
         (FALL0, dict(zoom=1.1, cx=640, cy=1060)), (LAND + 0.05, dict(zoom=1.0, cx=620, cy=1120), 'eout'),
         (FREEZE0, dict(zoom=1.04, cx=620, cy=1110))], [(LAND, 18, 0.4)]).apply(c, t)
    bedroom_hole(c, t)
    sheep = seg(t, T2, T2 + 0.6, io)
    hero_float(c, t, 420, lerp(640, 1050, sheep), 1.0, 'worried', 0.3, sweat=1.0, al1=-40, al2=-20, ar1=40, ar2=20)
    walk = seg(t, MOM_IN, SEE, io)
    if t < FALL0:
        look_up = t >= SEE
        mom(c, t, lerp(1060, MOMX, walk), 'shock' if look_up else 'normal', -0.5, head=-14 if look_up else 0,
            eye_pop=0.8 if look_up else 0.0, look=(-0.4, -0.9) if look_up else (0, 0))
    else:
        fall = seg(t, FALL0, LAND, qin)
        yb = 0.0
        if t >= LAND:
            k = t - LAND
            yb = 14 * abs(math.sin(k * 16)) * math.exp(-k * 8)
        pm = faint_pose(MOMX, fall, expr='dizzy' if t < FALL0 + 0.05 else 'dead')
        pm['y'] -= yb
        jm = figure(c, pm, t)
        if fall >= 1:
            S.stars_ring(c, jm['head'][0], jm['head'][1] - 75, 60, t, 3, 16)
    if t >= COUNT:
        label(c, 'FAINT COUNT: 4', 600, 1430, 54, '#ffffff', '#ff2d55', -4, seg(t, COUNT, COUNT + 0.15, back))


sfx(MOM_IN, 'heel_steps', -9)
sfx(SEE, 'gasp_ding', -6)
sfx(FALL0, 'faint_whistle', -6)
sfx(LAND, 'thud', -2)
sfx(LAND + 0.25, 'tweet', -12)
sfx(COUNT, 'ding', -8)
IMPACTS.append(LAND)


# ===================================================================================== 4. fixed it with super speed. One second.
T5 = ws(33) - 0.12
FIX0, FIX1 = ws(26) - 0.1, ws(30) + 0.35
ONE = ws(31) - 0.05


@shot(FREEZE1, T5)
def s_fix(c, t):
    k = Cam([(FREEZE1, dict(zoom=1.0, cx=600, cy=980)), (FIX0, dict(zoom=1.08, cx=560, cy=760), 'io'),
             (FIX1, dict(zoom=1.12, cx=540, cy=760)), (T5, dict(zoom=1.22, cx=520, cy=980), 'io')]).apply(c, t)
    bedroom_hole(c, t, 1.0 - seg(t, FIX0 + 0.2, FIX1))
    pm = faint_pose(MOMX, 1.0, expr='dizzy')
    jm = figure(c, pm, t)
    S.stars_ring(c, jm['head'][0], jm['head'][1] - 75, 60, t, 3, 16)
    if FIX0 <= t < FIX1:
        def at(cc, tau):
            u = (tau - FIX0) * 9
            hero_float(cc, tau, HOLE_X + 160 * math.cos(u), 660 + 60 * math.sin(u * 1.3), 1.0, 'determined', 0.2,
                       wind=2.0, al1=-150, al2=-170, ar1=150, ar2=170)
        H.afterimages(c, t, at, 4, 0.03)
        at(c, t)
        for i in range(6):
            S.sparkle(c, HOLE_X + 120 * math.cos(t * 20 + i), 360 + 40 * math.sin(t * 17 + i), 18, '#ffffff')
    else:
        land = seg(t, FIX1, FIX1 + 0.3, eout)
        x, y = (HOLE_X, 660) if t < FIX0 else (lerp(HOLE_X + 160, 380, land), lerp(660, 1100, land))
        if t < FIX0:
            x, y = 420, 1050
        thumbs = t >= ONE
        hero_float(c, t, x, y, 1.0, 'smug' if thumbs else 'determined', 0.4, al1=-40, al2=-20,
                   ar1=120 if thumbs else 40, ar2=160 if thumbs else 20)
    if t >= ONE:
        screen(c, k, lambda cc: H.timer_label(cc, '1 SEC', 540, 1450, seg(t, ONE, ONE + 0.15)))


sfx(FIX0, 'zip_in', -4)
sfx(FIX0 + 0.15, 'speed_clean', -6)
sfx(FIX1 - 0.1, 'sparkle', -8)
sfx(ONE, 'ding', -8)
IMPACTS.append(FIX0)


# ===================================================================================== 5. ten more chores / done in one second / fifty
T6 = ws(40) - 0.12
T7 = ws(44) - 0.12
T8 = ws(49) - 0.12
LIST10 = ws(37) - 0.05
FIFTY = ws(48) - 0.05


def living(c, t):
    PC.living_hq(c, night=False, t=t, sunbeam=True)


@shot(T5, T6)
def s_ten(c, t):
    Cam([(T5, dict(zoom=1.15, cx=560, cy=1080)), (T6, dict(zoom=1.35, cx=600, cy=1060), 'io')],
        [(LIST10, 5, 0.2)]).apply(c, t)
    living(c, t)
    hero_stand(c, t, 330, 1.0, 'smug' if t < LIST10 + 0.2 else 'deadpan', 0.5)
    pm, jm = mom(c, t, 760, 'smug', -0.5, hl=(620, 1230), hl_w=seg(t, LIST10 - 0.2, LIST10, eout))
    if t >= LIST10:
        H.chore_list(c, jm['handl'][0] - 40, jm['handl'][1] - 40, 10, seg(t, LIST10, LIST10 + 0.15), 'CHORES x10',
                     lerp(60, 340, seg(t, LIST10, LIST10 + 0.5, eout)))


CHORE_CUTS = [T6, T6 + 0.45, T6 + 0.9, T6 + 1.3]


@shot(T6, T7)
def s_done(c, t):
    i = sum(1 for tc in CHORE_CUTS if t >= tc) - 1
    cams = [dict(zoom=1.6, cx=300, cy=1200), dict(zoom=1.6, cx=800, cy=1250), dict(zoom=1.5, cx=500, cy=1200),
            dict(zoom=1.1, cx=560, cy=1080)]
    k = Cam([(CHORE_CUTS[i], cams[i])], [(CHORE_CUTS[i], 6, 0.2)]).apply(c, t)
    living(c, t)
    u = (t - T6)
    if i == 0:
        H.dishes(c, 300, 1330, 1.2, 8)
    elif i == 1:
        H.basket(c, 820, G, 1.3)
    elif i == 2:
        PC.vacuum(c, 300 + 400 * ((u * 3) % 1), G, 1.0, 1, True, t)
    else:
        H.trash(c, 900, G, 1.1)
    if i < 3:
        H.speed_lines(c, -300, 900, 1400, 1500, t, 18, 1 if i % 2 == 0 else -1, '#ffffff', 0.9, 4 + i)

        def at(cc, tau):
            hero_stand(cc, tau, 200 + ((tau - T6) * 1600) % 700, 1.0, 'determined', 0.8, run_amp=1.0,
                       walk=(tau - T6) * 9)
        H.afterimages(c, t, at, 4, 0.025, 0.4)
        at(c, t)
    else:
        hero_stand(c, t, 330, 1.0, 'smug', 0.5, ar1=120, ar2=160)
        mom(c, t, 760, 'shock', -0.5, eye_pop=0.6)
        screen(c, k, lambda cc: H.timer_label(cc, '1 SEC', 540, 1450, seg(t, CHORE_CUTS[3], CHORE_CUTS[3] + 0.15)))


@shot(T7, T8)
def s_fifty(c, t):
    Cam([(T7, dict(zoom=1.2, cx=600, cy=1080)), (FIFTY, dict(zoom=1.25, cx=620, cy=1100), 'io'),
         (T8, dict(zoom=1.0, cx=560, cy=1150), 'eout')], [(FIFTY, 10, 0.3)]).apply(c, t)
    living(c, t)
    jaw = t >= FIFTY
    hero_stand(c, t, 330, 1.0, 'shock' if jaw else 'smug', 0.5, eye_pop=0.8 if jaw else 0.0, jaw=12 if jaw else 0)
    pm, jm = mom(c, t, 760, 'smug', -0.5, hl=(620, 1230), hl_w=1.0)
    ln = lerp(80, 1500, seg(t, FIFTY - 0.1, T8, eout))
    H.chore_list(c, jm['handl'][0] - 40, jm['handl'][1] - 40, 50, 1.0, 'CHORES x50', ln)


sfx(LIST10, 'paper', -6)
for _k, _t in enumerate(CHORE_CUTS[:3]):
    sfx(_t, 'zip_in', -5)
sfx(CHORE_CUTS[0] + 0.1, 'dishes', -10)
sfx(CHORE_CUTS[2] + 0.05, 'dryer', -12)
sfx(CHORE_CUTS[3], 'ding', -8)
sfx(FIFTY, 'boing', -4)
IMPACTS.append(FIFTY)


# ===================================================================================== 6. so I flew away, to school. Three seconds. Two hours early.
T9 = ws(55) - 0.12
T10 = ws(57) - 0.12
T11 = ws(60) - 0.12
BLAST = ws(51) - 0.05
THREE = ws(55) - 0.05


@shot(T8, T9)
def s_blast(c, t):
    Cam([(T8, dict(zoom=1.0, cx=540, cy=1000)), (BLAST, dict(zoom=1.08, cx=540, cy=1080), 'io'),
         (T9, dict(zoom=0.82, cx=900, cy=620), 'io')], [(BLAST, 12, 0.35)]).apply(c, t)
    H.roof(c, t, 0.0, 0.0)
    u = seg(t, BLAST, T9, qin)
    if t < BLAST:
        hero_stand(c, t, 540, 0.9, 'determined', 0.4, ground=1560, al1=-150, al2=-170, ar1=40, ar2=20)
    else:
        p = H.fly_pose(lerp(540, 1300, u), lerp(1300, 300, u), 0.9, t, 1)
        p['rot'] = lerp(10, 60, seg(t, BLAST, BLAST + 0.2))
        H.speed_lines(c, -400, 200, 1500, 1500, t, 12, -1, '#ffffff', 0.7)
        H.superhero(c, p, t, 2.0)
        if u < 0.4:
            E1.poof(c, 540, 1500, 220, seg(t, BLAST, BLAST + 0.5), '#ffffff')


@shot(T9, T10)
def s_city(c, t):
    k = Cam([(T9, dict(zoom=1.0, cx=540, cy=960)), (T10, dict(zoom=1.08, cx=560, cy=960))]).apply(c, t)
    H.sky(c, -900, 2000, 2400, t * 6)
    c.save()
    c.translate(-((t - T9) * 1800) % 2400, 0)
    H.city(c, t, 2150, -1200, 4600)
    c.restore()
    H.speed_lines(c, -400, 300, 1500, 1600, t, 22, -1, '#ffffff', 0.85, 7)
    p = H.fly_pose(540, 900, 1.0, t, 1, 'excited')
    H.superhero(c, p, t, 2.4)
    screen(c, k, lambda cc: H.timer_label(cc, '3 SEC', 540, 1450, seg(t, THREE, THREE + 0.15)))


@shot(T10, T11)
def s_early(c, t):
    k = Cam([(T10, dict(zoom=0.95, cx=540, cy=1080)), (T11, dict(zoom=1.32, cx=760, cy=1180), 'io')]).apply(c, t)
    H.school_front(c, t, 1560, closed=True)
    hero_stand(c, t, 860, 1.0, 'deadpan', -0.3, ground=1600, al1=-40, al2=10, ar1=40, ar2=-10,
               head=5 * math.sin(t * 7))
    screen(c, k, lambda cc: H.timer_label(cc, '6:00 AM', 540, 1450, seg(t, ws(57), ws(57) + 0.15), '#ffd23f'))


sfx(BLAST - 0.05, 'whoosh_up', -3)
sfx(BLAST + 0.05, 'boom', -8)
sfx(T9, 'whoosh', -6)
sfx(THREE, 'ding', -10)
sfx(T10 + 0.1, 'crickets', -8)
IMPACTS.append(BLAST)


# ===================================================================================== 7. everyone wanted a ride home -> I flew the whole school bus
T12 = ws(67) - 0.12
T13 = ws(74) - 0.12
LIFT = ws(69) - 0.05
MEXS = [(220, 0), (400, 1), (660, 2), (1020, 3), (1180, 4)]


@shot(T11, T12)
def s_rides(c, t):
    Cam([(T11, dict(zoom=0.98, cx=600, cy=1100)), (T12, dict(zoom=1.32, cx=700, cy=1180), 'io')],
        [(ws(62), 6, 0.3)]).apply(c, t)
    H.school_front(c, t, 1560)
    hero_stand(c, t, 860, 1.0, 'worried', 0.0, ground=1600, sweat=1.0)
    ask = seg(t, T11 + 0.1, ws(62) + 0.2)
    for i, (x, k) in enumerate(MEXS):
        if x == 860:
            continue
        hop = 36 * abs(math.sin(t * 9 + i)) * ask
        p = P(x=x, y=0, s=0.82, ground=1600, facing=0.4 if x < 860 else -0.4, expr='excited',
              al1=-150 if i % 2 else -30, al2=-170 if i % 2 else -20, ar1=150 if i % 2 == 0 else 30,
              ar2=170 if i % 2 == 0 else 20, **H.KIDS[k])
        p['y'] = -hop
        figure(c, p, t)
    if t >= ws(62):
        BB.bubble(c, 'ME!', 260, 980, 44, seg(t, ws(62), ws(62) + 0.1), 1)
        BB.bubble(c, 'ME FIRST!', 1060, 1000, 40, seg(t, ws(63), ws(63) + 0.1), -1)


@shot(T12, T13)
def s_bus(c, t):
    Cam([(T12, dict(zoom=0.9, cx=540, cy=1150)), (LIFT + 0.4, dict(zoom=0.85, cx=560, cy=900), 'io'),
         (T13, dict(zoom=0.9, cx=580, cy=860))], [(LIFT, 10, 0.3)]).apply(c, t)
    up = seg(t, LIFT, LIFT + 0.9, io)
    c.save()
    c.translate(0, 900 * up)
    H.school_front(c, t, 1560)
    c.restore()
    if up > 0.2:
        c.save()
        c.translate(-((t - LIFT) * 500) % 2400, 700 * (1 - up))
        H.city(c, t, 2350, -1200, 4600, 5)
        c.restore()
    hx, hy = 560, lerp(1380, 1000, up)
    p = H.hero_pose(hx, hy + 8 * math.sin(t * 3), 1.0, None, facing=0.2, expr='strain' if up < 0.5 else 'excited',
                    al1=-160, al2=-176, ar1=160, ar2=176, ll1=-6, ll2=-12, lr1=8, lr2=-2)
    j = H.superhero(c, p, t, 1.6)
    H.bus(c, hx, j['head'][1] - 250, 0.95, t, True, 3 * math.sin(t * 2), cheer=up)


sfx(ws(62), 'cheer', -10)
sfx(LIFT, 'strain', -8)
sfx(LIFT + 0.2, 'whoosh_up', -5)
sfx(LIFT + 0.5, 'crowd_cheer', -8)
IMPACTS.append(LIFT + 0.02)


# ===================================================================================== 8. an emergency: a cat stuck in a tree
T14 = ws(83) - 0.12
EMERG = ws(76) - 0.05
PARK = ws(77) - 0.12
SAVE = ws(84) - 0.05
HISS = ws(87) - 0.05
SCRATCH = ws(88)


@shot(T13, PARK)
def s_alarm(c, t):
    k = Cam([(T13, dict(zoom=1.3, cx=560, cy=1000)), (PARK, dict(zoom=1.45, cx=560, cy=980))],
            [(EMERG, 10, 0.3)]).apply(c, t)
    H.sky(c, t=t)
    H.city(c, t, 2150)
    p = H.fly_pose(560, 1000, 1.0, t, 1, 'shock' if t >= EMERG else 'happy', eye_pop=0.5 if t >= EMERG else 0.0)
    H.superhero(c, p, t, 1.6)
    if t >= EMERG:
        screen(c, k, lambda cc: H.emergency(cc, 540, 1450, seg(t, EMERG, EMERG + 0.15), t))


@shot(PARK, T14)
def s_tree(c, t):
    Cam([(PARK, dict(zoom=1.05, cx=620, cy=960)), (T14, dict(zoom=1.45, cx=720, cy=820), 'io')]).apply(c, t)
    H.park(c, t)
    H.big_tree(c)
    H.cat(c, H.BRANCH[0] + 40 + 4 * math.sin(t * 40), H.BRANCH[1] - 10, t, 0.8, 'scared', -1)
    arrive = seg(t, ws(80), T14, io)
    if arrive > 0:
        p = H.fly_pose(lerp(1500, 1100, arrive), 820, 1.0, t, -1, 'determined')
        H.superhero(c, p, t, 1.8)


sfx(EMERG, 'buzzer', -6)
sfx(PARK + 0.05, 'meow', -6)
sfx(ws(80), 'whoosh', -8)


# ===================================================================================== 9. I saved it. It hissed at me. (+ replay)
REP_T0, REP_T1 = HISS - 0.2, SCRATCH + 0.3
REP_RATE = 0.55


@shot(T14, REPLAY0 + 0.001)
def s_hiss(c, t):
    Cam([(T14, dict(zoom=1.35, cx=760, cy=800)), (SAVE + 0.3, dict(zoom=1.6, cx=820, cy=740), 'io'),
         (HISS - 0.01, dict(zoom=1.65, cx=820, cy=740)), (HISS, dict(zoom=2.2, cx=860, cy=700)),
         (REPLAY0, dict(zoom=2.3, cx=860, cy=705))], [(HISS, 14, 0.35), (SCRATCH, 10, 0.3)]).apply(c, t)
    H.park(c, t)
    H.big_tree(c)
    grab = seg(t, SAVE - 0.1, SAVE + 0.3, io)
    hx = lerp(1100, 960, grab)
    p = H.hero_pose(hx, 860 + 6 * math.sin(t * 3), 1.0, None, facing=-0.6,
                    expr='happy' if t < HISS else ('pain' if t >= SCRATCH else 'shock'),
                    al1=-100, al2=-120, ar1=-60, ar2=-90, ll1=-6, ll2=-12, lr1=8, lr2=-2, eye_pop=0.6 if t >= HISS else 0.0)
    j = H.superhero(c, p, t, 0.8)
    cx = lerp(H.BRANCH[0] + 40, j['head'][0] - 140, grab)
    cy = lerp(H.BRANCH[1] - 10, j['head'][1] + 40, grab)
    H.cat(c, cx, cy, t, 0.8, 'hiss' if t >= HISS else 'scared', 1)
    H.scratches(c, p, j, seg(t, SCRATCH, SCRATCH + 0.1))


sfx(SAVE, 'swish', -8)
sfx(HISS, 'hiss', -2)
sfx(SCRATCH, 'scratch', -4)
IMPACTS.append(HISS)
sfx(REPLAY0 + 0.2 + (HISS - REP_T0) / REP_RATE, 'hiss', -6)
sfx(REPLAY0 + 0.2 + (SCRATCH - REP_T0) / REP_RATE, 'scratch', -6)


# ===================================================================================== 10. superpowers can't fix a cat's attitude
T16 = ws(96) - 0.12


@shot(REPLAY1, T16)
def s_attitude(c, t):
    CATCUT = ws(94) - 0.08
    Cam([(REPLAY1, dict(zoom=1.6, cx=400, cy=1200)), (CATCUT - 0.001, dict(zoom=1.95, cx=400, cy=1165)),
         (CATCUT, dict(zoom=1.5, cx=700, cy=1380)), (T16, dict(zoom=1.6, cx=1000, cy=1390))]).apply(c, t)
    H.park(c, t)
    H.big_tree(c)
    p, j = hero_stand(c, t, 380, 1.0, 'deadpan', 0.4, ground=1500)
    H.scratches(c, p, j, 1.0)
    H.cat(c, lerp(560, 1000, seg(t, REPLAY1, T16)), 1500, t, 0.8, 'smug', 1, ground=1500)


sfx(REPLAY1 + 0.05, 'pop', -12)


# ===================================================================================== 11. by night, I was back to normal
T17 = ws(103) - 0.12
POOF = ws(100) - 0.05


@shot(T16, T17)
def s_night(c, t):
    Cam([(T16, dict(zoom=1.0, cx=580, cy=1060)), (T17, dict(zoom=1.42, cx=520, cy=1100), 'io')],
        [(POOF, 8, 0.3)]).apply(c, t)
    GK.living_night(c, t)
    GK.floor_lamp(c, 120)
    if t < POOF:
        hero_stand(c, t, 520, 1.0, 'sleep' if t < POOF - 0.5 else 'shock', 0.3)
    else:
        p = P(x=520, y=0, s=1.0, ground=G, facing=0.3, expr='relief' if t < POOF + 0.6 else 'happy', **H.BOY)
        shadow(c, 520, G, 120)
        figure(c, p, t)
    H.poof_suit(c, 520, 1250, seg(t, POOF, POOF + 0.5))


sfx(T16 + 0.05, 'crickets', -14)
sfx(POOF, 'poof_big', -4)
sfx(POOF + 0.4, 'relief_ding', -9)
IMPACTS.append(POOF + 0.02)


# ===================================================================================== 12. Mom still wants my chores done in one second
LAST = ws(110) - 0.05


@shot(T17, END0 + 0.01)
def s_last(c, t):
    k = Cam([(T17, dict(zoom=1.05, cx=600, cy=1090)), (LAST, dict(zoom=1.38, cx=600, cy=1060), 'io'),
             (END0, dict(zoom=1.45, cx=600, cy=1055))], [(LAST, 8, 0.3)]).apply(c, t)
    GK.living_night(c, t)
    GK.floor_lamp(c, 120)
    p = P(x=380, y=0, s=1.0, ground=G, facing=0.5, expr='panic' if t >= LAST else 'worried', sweat=1.0, **H.BOY)
    shadow(c, 380, G, 120)
    figure(c, p, t)
    pm, jm = mom(c, t, 780, 'smug', -0.5, hl=(640, 1230), hl_w=1.0, head=4 * math.sin(t * 8))
    H.chore_list(c, jm['handl'][0] - 40, jm['handl'][1] - 40, 50, 1.0, 'CHORES x50', 700)
    if t >= LAST:
        screen(c, k, lambda cc: H.timer_label(cc, '1 SEC', 540, 1450, seg(t, LAST, LAST + 0.15), '#ff4d4d'))


sfx(T17 + 0.1, 'tick', -10)
sfx(T17 + 0.6, 'tick', -10)
sfx(LAST, 'stamp', -4)
IMPACTS.append(LAST + 0.02)


def end_card(c, t):
    u = seg(t, END0, END0 + 0.3, back)
    c.drawRect(skia.Rect.MakeXYWH(0, 0, S.W, S.H), fill('#000000', 0.35 * clamp((t - END0) / 0.3)))
    c.save()
    c.translate(S.W / 2, 860)
    c.scale(u, u)
    S.text(c, 'IF I WERE', 0, -60, 110, '#ffffff', outline=18)
    S.text(c, 'A SUPERHERO', 0, 90, 118, '#ffd23f', outline=22)
    c.save()
    c.translate(0, 250)
    c.scale(max(0.15, abs(math.cos((t - END0) * 3))), 1.0)
    c.drawCircle(0, 0, 62, fill(H.GOLD))
    c.drawCircle(0, 0, 62, S.stroke(S.INK, 8))
    S.text(c, 'IF', 0, 22, 62, H.TEAL_D, outline=0)
    c.restore()
    c.restore()
    v = seg(t, END0 + 0.45, END0 + 0.75, back)
    c.save()
    c.translate(S.W / 2, 1290)
    c.scale(v, v)
    S.rrect(c, -360, -70, 720, 130, 65, '#ff2d55', 10)
    S.text(c, 'COMMENT + FOLLOW', 0, 22, 62, '#ffffff', outline=0)
    c.restore()


SHOTS.sort(key=lambda s: s[0])
FREEZE_FOCUS = (620, 1150)
