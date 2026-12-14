"""IF I WERE A GHOST - every shot keyed to the narration (same engine and look as the Girl video).
Owner, 14 Dec 2026: the whole story happens in the GHOST world; no family. ~22 shots, a punch on every joke,
a freeze on "I got stuck. Halfway." and a slow-mo replay of the fall (human again, in mid-air)."""
import json
import math
import sys

sys.path.insert(0, '/home/claude/stick')
sys.path.insert(0, '/home/claude/stick/baby')
sys.path.insert(0, '/home/claude/stick/ghost')
import skia  # noqa: E402

import baby_kit as BB  # noqa: E402
import ep as E1  # noqa: E402
import ghost_kit as GK  # noqa: E402
import gw_kit as W  # noqa: E402
import stick as S  # noqa: E402
from stick import Cam, back, clamp, eout, fill, figure, io, lerp, qin, seg  # noqa: E402

VO = '/home/claude/stick/ghost/vo_gw/'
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
IN_REPLAY = [False]     # the edit sets this while it draws the instant replay
IMPACTS = []
STICKERS = []


def shot(t0, t1):
    def deco(fn):
        def run(c, t):
            W.t_now[0] = t
            return fn(c, t)
        run.__name__ = fn.__name__
        SHOTS.append((t0, t1, run))
        return run
    return deco


def sfx(t, name, g=0.0):
    EVENTS.append((t, name, g))


P = E1.P
J = E1.joints_of
G = W.G
BOY = GK.BOY_PJ
INK_A = '#141418'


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
    """Draw fn in screen coordinates (1080 x 1920) under the current camera state k."""
    z = k['zoom']
    c.save()
    c.translate(k['cx'] - (S.W / 2) / z, k['cy'] - (S.H / 2) / z)
    c.scale(1 / z, 1 / z)
    fn(c)
    c.restore()


def burst(c, x, y, u, r0=120, r1=520):
    if not 0 <= u < 1:
        return
    r = lerp(r0, r1, eout(u))
    c.drawCircle(x, y, r, S.stroke('#bff3ff', 18 * (1 - u) + 2, 1 - u))
    c.drawCircle(x, y, r * 0.78, S.stroke('#ffffff', 8 * (1 - u) + 1, 0.8 * (1 - u)))
    for k in range(10):
        a = k * 0.628
        d = lerp(r0 * 0.9, r1 * 0.7, eout(u))
        S.sparkle(c, x + math.cos(a) * d, y + math.sin(a) * d * 0.75, 22 * (1 - u) + 6, '#bff3ff', 1 - u)


def human(c, t, x, y, s=1.0, expr='happy', facing=0.2, **kw):
    """The hero back to normal: his own colours, solid, no glow."""
    p = P(x=x, y=y, s=s, ground=None, facing=facing, expr=expr, **BOY)
    p.update(kw)
    j = figure(c, p, t)
    return p, j


def kids_row(c, t, xs, y=1270, exprs=None, facing=0.35, desks=True, s=0.9, bob=0.0, ks=None):
    out = []
    for i, x in enumerate(xs):
        e = exprs[i] if exprs else 'happy'
        k = ks[i] if ks else i
        p, j = W.npc(c, t, x, y - bob * abs(math.sin(t * 13 + i)), k, s, e, facing)
        out.append(j)
        if desks:
            W.desk(c, x + 10, G, 0.95)
    return out


# ===================================================================================== 1. the change (0.0 s)
# Frame 0 already shows the NEW character in the NEW world (owner + channel data): the hero, a pale glowing
# ghost, in the purple ghost town, with a cold burst as the change "just happened". Then pull back: GHOST WORLD.
T1 = ws(9) - 0.1
T2 = ws(13) - 0.12
JOY = ws(5) - 0.05


@shot(0.0, T2)
def s_world(c, t):
    k = Cam([(0, dict(zoom=1.3, cx=540, cy=1110)), (0.5, dict(zoom=1.62, cx=540, cy=1090), 'eout'),
             (T1, dict(zoom=1.3, cx=540, cy=1120), 'io'), (T1 + 1.1, dict(zoom=0.84, cx=570, cy=1040), 'eout'),
             (T2, dict(zoom=0.8, cx=560, cy=1035))],
            [(0.0, 8, 0.3), (JOY + 0.03, 6, 0.25), (ws(11), 5, 0.2)]).apply(c, t)
    W.sky(c, t, moon=(860, 520), moon_r=150)
    W.town(c, t)
    W.ground_band(c)
    W.signpost(c, 960, G, 'GHOST', 'WORLD', -6, 1.0)
    W.fog(c, t)
    W.npc(c, t, -260 + 30 * t, 860, 0, 0.6, 'smile', 0.5, glow=0.6)
    W.npc(c, t, 1240 - 40 * t, 820, 3, 0.55, 'happy', -0.5, glow=0.6)
    W.npc(c, t, 140 + 20 * t, 980, 1, 0.65, 'happy', 0.4, glow=0.6)
    W.npc(c, t, 1180 - 25 * t, 1120, 2, 0.7, 'smile', -0.4, glow=0.6)
    for t0, y, d, kk in ((0.25, 900, 1, 1), (1.9, 1250, -1, 2), (3.0, 760, 1, 4)):
        u = seg(t, t0, t0 + 0.55)
        if 0 < u < 1:
            W.npc(c, t, lerp(-500, 1600, u) if d > 0 else lerp(1600, -500, u), y, kk, 1.5, 'excited', 0.8 * d,
                  rot=25 * d, glow=1.0)
    up = seg(t, JOY, JOY + 0.25, back)
    if t < JOY:
        kw = dict(al1=-60, al2=-112, ar1=60, ar2=112, eye_pop=0.6, look=(0.0, 0.5))
        expr = 'shock'
    else:
        kw = dict(al1=lerp(-60, -150, up), al2=lerp(-112, -172, up), ar1=lerp(60, 150, up), ar2=lerp(112, 172, up))
        expr = 'excited'
    W.hero_ghost(c, t, 540, 1200 - 40 * up, 1.0, expr, 0.05, rot=360 * io(seg(t, JOY + 0.05, JOY + 0.6)), **kw)
    burst(c, 540, 1110, seg(t, 0.0, 0.45), 210, 660)
    vo = 1.0 - seg(t, 1.2, 1.8)
    if vo > 0:                               # spirit lights swirling round him as the change happens
        for i in range(26):
            a = t * (5.5 + (i % 3)) + i * 0.7
            r = 170 + (i * 37) % 160
            x, y = 540 + math.cos(a) * r, 1110 + math.sin(a) * r * 0.8
            W.glow_dot(c, x, y, 16, '#bff3ff', 0.5 * vo)
            c.drawCircle(x, y, 6, fill('#ffffff', 0.95 * vo))
    if t >= ws(7) - 0.05:
        screen(c, k, lambda cc: W.timer_label(cc, '24:00:00', 540, 1500, seg(t, ws(7) - 0.05, ws(7) + 0.12), '#2fbf5b'))


sfx(0.0, 'ghost', -6)
sfx(0.02, 'sparkle', -9)
sfx(0.05, 'poof', -10)
sfx(JOY, 'gasp_ding', -8)
IMPACTS.append(JOY + 0.03)
sfx(ws(7) - 0.05, 'pop', -12)
sfx(T1 + 0.05, 'whoosh', -10)
sfx(ws(11), 'ghost', -14)


# ===================================================================================== 2. ghosts still have SCHOOL
T3 = ws(19) - 0.12
BUS_IN = ws(16)
SLUMP = ws(18) - 0.05


@shot(T2, T3)
def s_bus(c, t):
    Cam([(T2, dict(zoom=0.9, cx=620, cy=1080)), (SLUMP, dict(zoom=1.08, cx=440, cy=1120), 'io'),
         (T3, dict(zoom=1.25, cx=360, cy=1140), 'io')], [(SLUMP + 0.02, 6, 0.25)]).apply(c, t)
    W.sky(c, t, moon=(140, 420), moon_r=120)
    W.town(c, t, houses=False)
    W.school(c, 700, G, 1.0, t, 0.0)
    W.ground_band(c)
    W.fog(c, t)
    bx = lerp(1750, 780, eout(seg(t, T2, BUS_IN)))
    W.bus(c, bx, 1330 + 10 * math.sin(t * 3), 0.9, t, seg(t, ws(17) - 0.1, ws(17) + 0.2))
    sl = seg(t, SLUMP, SLUMP + 0.3, eout)
    if t < SLUMP:
        W.hero_ghost(c, t, 230, 1270, 1.0, 'happy', 0.5)
    else:
        W.hero_ghost(c, t, 230, 1270 + 25 * sl, 1.0, 'sad', 0.5, head=14 * sl, al1=-10, al2=-6, ar1=10, ar2=6,
                     torso=8 * sl)


sfx(T2 + 0.1, 'whoosh', -10)
sfx(BUS_IN - 0.2, 'squeak', -10)
sfx(ws(17) - 0.1, 'ding', -14)
sfx(SLUMP, 'wah_wah', -6)


# ===================================================================================== 3. first class: walking through walls
T4 = ws(24) - 0.12
DEMO0, DEMO1, BACK1 = ws(21) - 0.1, ws(23) + 0.25, ws(23) + 0.75


def teacher_x_demo(t):
    return lerp(380, 900, io(seg(t, DEMO0, DEMO1)))


@shot(T3, T4)
def s_demo(c, t):
    Cam([(T3, dict(zoom=1.12, cx=250, cy=1080)), (DEMO0, dict(zoom=1.0, cx=330, cy=1060), 'io'),
         (DEMO1, dict(zoom=1.05, cx=470, cy=1075), 'io'), (T4, dict(zoom=1.0, cx=460, cy=1070), 'io')]).apply(c, t)
    W.class_cut(c, t, ('WALKING', 'THROUGH WALLS'), 'wall')
    amazed = t >= DEMO0 + 0.3
    kids_row(c, t, (-260, -60), exprs=['excited' if amazed else 'happy'] * 2, facing=0.5, bob=10 if amazed else 0)
    W.desk(c, 170, G, 0.95)
    W.hero_ghost(c, t, 160, 1250, 0.95, 'excited' if amazed else 'happy', 0.5)
    tx = teacher_x_demo(t)
    W.teacher(c, t, tx, 1220, 1.05, 'smug', 0.6 if t < DEMO1 else -0.6)
    W.wall_slab(c)


sfx(T3 + 0.05, 'scribble', -14)
sfx(DEMO0 + 0.05, 'swish', -8)
sfx(DEMO1 + 0.1, 'swish', -10)


# ===================================================================================== 4. I got stuck. Halfway.
STUCK_Y = 1150
LIFT = T4 + 0.05
LAUNCH = ws(25) - 0.02
BONK = ws(26) - 0.02
PAN = ws(27) - 0.12


def stuck_pose(t, expr='strain'):
    k = math.sin(t * 15)
    p = GK.ghost_pose(W.WALL_X, STUCK_Y, 1.0, t, legs=True, expr=expr, facing=0.0, rot=90, al1=-150, al2=-165,
                      ar1=150, ar2=165)
    p.update(y=STUCK_Y, ll1=-12 + 34 * k, ll2=-8 + 46 * k, lr1=12 - 34 * k, lr2=8 - 46 * k)
    return p


def hero_stuck(c, t, expr='strain'):
    p = stuck_pose(t, expr)
    GK.ghost_hero(c, p, t, tail=False, tint=W.HERO_TINT)
    return p


@shot(T4, FREEZE0 + 0.001)
def s_stuck(c, t):
    Cam([(T4, dict(zoom=1.0, cx=460, cy=1070)), (LAUNCH, dict(zoom=1.0, cx=400, cy=1080), 'io'),
         (BONK + 0.05, dict(zoom=1.12, cx=360, cy=1100), 'io'), (PAN, dict(zoom=1.14, cx=362, cy=1100)), (PAN + 0.3, dict(zoom=1.45, cx=780, cy=1100), 'io'),
         (FREEZE0, dict(zoom=1.5, cx=785, cy=1100))], [(BONK, 16, 0.35)]).apply(c, t)
    W.class_cut(c, t, ('WALKING', 'THROUGH WALLS'), 'wall')
    laugh = t >= BONK + 0.2
    kids_row(c, t, (-260, -60), exprs=['happy' if laugh else 'shock'] * 2, facing=0.5, bob=12 if laugh else 0)
    W.desk(c, 170, G, 0.95)
    W.teacher(c, t, 900, 1220, 1.05, 'deadpan' if t >= BONK + 0.3 else 'normal', -0.6)
    if t < LAUNCH:
        u = seg(t, LIFT, LAUNCH, io)
        W.hero_ghost(c, t, lerp(160, 240, u), lerp(1250, 1170, u), 0.95, 'determined', 0.8)
    elif t < BONK:
        u = seg(t, LAUNCH, BONK, qin)
        p = GK.ghost_pose(lerp(240, W.WALL_X, u), lerp(1170, STUCK_Y, u), 1.0, t, legs=True, expr='determined',
                          facing=0.0, rot=lerp(20, 90, seg(t, LAUNCH, LAUNCH + 0.08)), al1=-150, al2=-165, ar1=150,
                          ar2=165)
        p.update(ll1=-6, ll2=-6, lr1=6, lr2=6)
        GK.ghost_hero(c, p, t, tail=False, tint=W.HERO_TINT)
    else:
        hero_stuck(c, t, 'pain' if t < BONK + 0.25 else 'strain')
    W.wall_slab(c, crack_y=STUCK_Y if t >= BONK else None, u=seg(t, BONK, BONK + 0.15, eout))
    if BONK <= t < BONK + 0.5:
        S.stars_ring(c, W.WALL_X + 260, STUCK_Y - 70, 50, t, 3, 14)


sfx(LIFT, 'whoosh', -12)
sfx(LAUNCH, 'zip_in', -6)
sfx(BONK, 'bonk', -2)
sfx(BONK + 0.02, 'crack', -8)
sfx(BONK + 0.25, 'laugh_girls', -9)
sfx(PAN, 'swish', -10)
sfx(ws(27), 'strain', -10)
IMPACTS.append(BONK)
FREEZE_FOCUS_WORLD = (W.WALL_X + 230, STUCK_Y)


# ===================================================================================== 5. the teacher hung his hat on my foot
T6 = ws(36) - 0.12
T_IN = ws(29) + 0.1
HAT_OFF = ws(30)
HANG0, HANG1 = ws(32) - 0.05, ws(35)


def hat_hook(pf):
    """Where the hat hangs on the hero's foot (the left foot, the one closest to the camera's left)."""
    jf = J(pf)
    fx, fy = jf['ftl']
    return fx - 6, fy - 30


@shot(FREEZE1, T6)
def s_hat(c, t):
    Cam([(FREEZE1, dict(zoom=1.32, cx=300, cy=1110)), (HANG0, dict(zoom=1.42, cx=300, cy=1100), 'io'),
         (HANG1 - 0.121, dict(zoom=1.45, cx=298, cy=1099)), (HANG1 - 0.12, dict(zoom=2.1, cx=360, cy=1110)),
         (T6, dict(zoom=2.25, cx=360, cy=1105))], [(HANG1, 6, 0.25)]).apply(c, t)
    W.class_cut(c, t, ('WALKING', 'THROUGH WALLS'), 'wall')
    kids_row(c, t, (-260, -60), exprs=['happy'] * 2, facing=0.5, bob=8)
    W.desk(c, 170, G, 0.95)
    pf = stuck_pose(t)
    hx, hy = hat_hook(pf)
    tx = lerp(40, 190, io(seg(t, FREEZE1, T_IN)))
    pt = GK.ghost_pose(tx, 1230, 1.05, t + 3.3, legs=False, expr='deadpan', facing=0.6, style=W.TEACHER)
    jt = J(pt)
    head_top = (jt['head'][0], jt['head'][1] - 58 * 1.05 * 0.78)
    hat_on = t < HAT_OFF + 0.12
    carry = None
    if HAT_OFF <= t < HANG1:
        if t < HANG0:
            target = head_top
        else:
            u = io(seg(t, HANG0, HANG1))
            target = (lerp(head_top[0], hx, u), lerp(head_top[1], hy, u))
        pt.update(hr=target, hr_w=seg(t, HAT_OFF - 0.15, HAT_OFF, eout))
        if not hat_on:
            carry = target
    elif t >= HANG1:
        pt.update(hr=(hx, hy), hr_w=1.0 - seg(t, HANG1 + 0.1, HANG1 + 0.4, eout), facing=lerp(0.6, -0.5, seg(t, HANG1 + 0.3, HANG1 + 0.6)))
    GK.ghost_hero(c, pt, t + 3.3, alpha=0.92, glow=0.8, tail=True, tint=W.LAV, glow_col='#d7c2ff',
                  extras=W.teacher_extras(hat_on))
    GK.ghost_hero(c, pf, t, tail=False, tint=W.HERO_TINT)
    W.wall_slab(c, crack_y=STUCK_Y)
    if carry is not None:
        W.hat(c, carry[0], carry[1] + 10, 0.95, -10)
    elif t >= HANG1:
        sw = 24 * math.sin((t - HANG1) * 9) * math.exp(-(t - HANG1) * 1.2) + 10 * math.sin(t * 15)
        W.hat(c, hx, hy, 0.95, sw)


sfx(FREEZE1 + 0.05, 'whoosh', -14)
sfx(HAT_OFF, 'pop', -12)
sfx(HANG1, 'boing', -8)


# ===================================================================================== 6. SCARING 101: my BOO made him yawn
T7 = ws(39) - 0.12
T8 = ws(44) - 0.12
T9 = ws(46) - 0.12
BOO = ws(40)
YAWN0, YAWN1 = ws(43) - 0.05, we(43) + 0.35
CARD0 = ws(44) - 0.05
FSLAM = ws(45) - 0.02


@shot(T6, T7)
def s_scare_class(c, t):
    Cam([(T6, dict(zoom=0.95, cx=470, cy=1030)), (T7, dict(zoom=1.22, cx=430, cy=1000), 'io')]).apply(c, t)
    W.classroom(c, t, ('SCARING', '101'), 'scare')
    tap = abs(math.sin((t - T6) * 9))
    W.teacher(c, t, 800, 1220, 1.05, 'smug', -0.6, hr=(610 + 20 * tap, 770 - 30 * tap), hr_w=1.0)
    kids_row(c, t, (100, 320), exprs=['excited', 'happy'], facing=0.5, bob=10)
    W.hero_ghost(c, t, 570, 1250, 0.95, 'determined', 0.6)
    W.desk(c, 580, G, 0.95)


def boo_scene(c, t, card=0.0):
    W.classroom(c, t, ('SCARING', '101'), 'scare')
    lunge = seg(t, BOO - 0.12, BOO + 0.05, back) * (1 - seg(t, BOO + 0.6, BOO + 0.9))
    hexpr = 'scream' if BOO - 0.1 <= t < BOO + 0.7 else ('sad' if t >= FSLAM else 'determined')
    arms = dict(al1=-150, al2=-120, ar1=150, ar2=120) if BOO - 0.15 <= t < BOO + 0.8 else dict()
    W.hero_ghost(c, t, 330 + 60 * lunge, 1240, 1.0, hexpr, 0.7, **arms)
    y = seg(t, YAWN0, YAWN0 + 0.3, eout) * (1 - seg(t, YAWN1 - 0.2, YAWN1, io))
    texpr = 'yawn' if y > 0.3 else 'deadpan'
    tkw = dict(al1=lerp(-17, -150, y), al2=lerp(-9, -175, y), ar1=lerp(17, 150, y), ar2=lerp(9, 175, y))
    if card > 0:
        tkw = dict(hr=(660, 980 - 80 * eout(card)), hr_w=1.0)
    pt, jt = W.teacher(c, t, 770, 1220, 1.05, texpr, -0.6, **tkw)
    if BOO - 0.05 <= t < BOO + 0.8:
        BB.bubble(c, 'BOO!', 330, 880, 64, seg(t, BOO - 0.05, BOO + 0.08), 1, '#ffffff')
    if card > 0:
        W.report_card(c, 660, 930 - 80 * eout(card), 0.7, 8, 'F', card)
    return pt, jt


@shot(T7, T8)
def s_boo(c, t):
    Cam([(T7, dict(zoom=1.3, cx=550, cy=1080)), (YAWN0 - 0.101, dict(zoom=1.36, cx=590, cy=1070), 'io'),
         (YAWN0 - 0.1, dict(zoom=2.0, cx=760, cy=1040)), (T8 - 0.001, dict(zoom=2.12, cx=760, cy=1035))],
        [(BOO, 7, 0.25)]).apply(c, t)
    boo_scene(c, t)


@shot(T8, T9)
def s_grade(c, t):
    k = Cam([(T8, dict(zoom=1.42, cx=600, cy=1060)), (T9, dict(zoom=1.5, cx=590, cy=1050))],
            [(FSLAM, 14, 0.35)]).apply(c, t)
    boo_scene(c, t, seg(t, CARD0, CARD0 + 0.3))
    if t >= FSLAM:
        screen(c, k, lambda cc: W.stamp(cc, 'F', 540, 1180, seg(t, FSLAM, FSLAM + 0.2), '#e5243b', -12, 260))


sfx(T6, 'scribble', -12)
sfx(BOO - 0.05, 'pop', -8)
sfx(YAWN0, 'yawn', -4)
sfx(YAWN1 - 0.1, 'crickets', -10)
sfx(CARD0, 'swish', -12)
sfx(FSLAM, 'stamp', -3)
sfx(FSLAM + 0.05, 'buzzer', -8)
IMPACTS.append(FSLAM + 0.02)


# ===================================================================================== 7. lunch: everybody watched my burrito go down
T10 = ws(49) - 0.12
T11 = ws(58) - 0.12
BITE = ws(49) - 0.05
GULP0, GULP1 = ws(55) - 0.1, ws(57) + 0.35
EWW = ws(57)


def lunch_scene(c, t, close=False):
    W.cafeteria(c, t)
    pl = GK.ghost_pose(1010, 1200, 1.0, t + 5.0, legs=False, expr='smile', facing=-0.4, style=W.LUNCH)
    GK.ghost_hero(c, pl, t + 5.0, alpha=0.92, glow=0.7, tail=True, tint=W.PEACH, glow_col='#ffd2b8')
    W.counter(c, 760, 1300)
    stare = seg(t, ws(52) - 0.1, ws(52) + 0.15) if close else 0.0
    e1 = 'shock' if stare > 0.5 else 'happy'
    e2 = 'deadpan' if t >= EWW else e1
    W.npc(c, t, 230 + 40 * stare, 1260, 2, 0.95, e1, 0.6, head=-10 * stare, eye_pop=0.6 * stare)
    W.npc(c, t, 640 - 40 * stare, 1260, 1, 0.95, e2, -0.6, head=10 * stare, eye_pop=0.6 * stare)
    p0 = GK.ghost_pose(430, 1250, 1.0, t, legs=True, facing=0.3)
    j0 = J(p0)
    R = 58
    mouth = (j0['head'][0] + 0.3 * R * 0.3, j0['head'][1] + R * 0.42)
    near = seg(t, BITE - 0.25, BITE, io) * (1 - seg(t, BITE + 0.35, BITE + 0.6, io))
    hand = (lerp(j0['sh'][0] + 110, mouth[0] + 40, near), lerp(j0['sh'][1] + 60, mouth[1] + 10, near))
    chew = BITE + 0.1 <= t < GULP0
    expr = 'happy' if t < BITE else ('smile' if chew else ('happy' if t < EWW else 'smug'))
    p, j = W.hero_ghost(c, t, 430, 1250, 1.0, expr, 0.3, hr=hand, hr_w=1.0, jaw=6 * abs(math.sin(t * 14)) if chew else 0.0)
    if GULP0 <= t < GULP1 + 0.2:
        u = clamp((t - GULP0) / (GULP1 - GULP0))
        pts = [mouth, j['neck'], j['sh'], ((j['sh'][0] + j['hip'][0]) / 2, (j['sh'][1] + j['hip'][1]) / 2),
               (j['hip'][0], j['hip'][1] - 40)]
        segs = len(pts) - 1
        f = min(segs - 1e-6, u * segs)
        i = int(f)
        v = f - i
        cx = lerp(pts[i][0], pts[i + 1][0], v)
        cy = lerp(pts[i][1], pts[i + 1][1], v)
        W.chunk(c, cx, cy, 1.35)
    W.table(c, 40, 760)
    W.tray(c, 230, 1340, 0.9)
    W.tray(c, 640, 1340, 0.9)
    W.burrito(c, hand[0] + 18, hand[1] - 6, 0.62, -25, 1.0 if t >= BITE + 0.08 else 0.0)
    if t >= EWW and close:
        BB.bubble(c, 'EWW', 640, 960, 44, seg(t, EWW, EWW + 0.1), -1, '#ffffff')


@shot(T9, T10)
def s_lunch(c, t):
    Cam([(T9, dict(zoom=0.9, cx=640, cy=1030)), (T10, dict(zoom=1.25, cx=480, cy=1080), 'io')]).apply(c, t)
    lunch_scene(c, t)


@shot(T10, T11)
def s_burrito(c, t):
    LEAN = ws(52) - 0.08
    Cam([(T10, dict(zoom=1.8, cx=430, cy=1060)), (LEAN - 0.001, dict(zoom=1.9, cx=440, cy=1060)),
         (LEAN, dict(zoom=1.3, cx=440, cy=1100)), (GULP0 - 0.051, dict(zoom=1.36, cx=440, cy=1100)),
         (GULP0 - 0.05, dict(zoom=1.8, cx=440, cy=1120)), (T11, dict(zoom=1.9, cx=440, cy=1140))],
        [(EWW, 5, 0.2)]).apply(c, t)
    lunch_scene(c, t, close=True)


sfx(T9 + 0.05, 'ting', -14)
sfx(BITE + 0.05, 'crunch', -6)
sfx(GULP0 + 0.05, 'gulp', -4)
sfx(ws(57), 'slurp', -8)
sfx(EWW + 0.05, 'aww', -12)


# ===================================================================================== 8. picture day: just empty chairs
T12 = ws(62) - 0.12
T13 = ws(65) - 0.12
SNAP = T12 - 0.06


def photo_class(c, t):
    W.backdrop(c, t)
    W.chairs(c)
    for k, x in enumerate(W.CHAIR_XS):
        if k == 2:
            W.hero_ghost(c, t, x, 1300, 0.9, 'grin', 0.0, ar1=150, ar2=165)
        else:
            W.npc(c, t, x, 1300, (k + 1) % 5, 0.85, 'smile', 0.0)


@shot(T11, T12)
def s_picture(c, t):
    POSE = ws(60) - 0.08
    k = Cam([(T11, dict(zoom=1.15, cx=540, cy=1120)), (POSE - 0.001, dict(zoom=1.22, cx=540, cy=1125)),
             (POSE, dict(zoom=1.75, cx=540, cy=1120)), (T12, dict(zoom=1.85, cx=540, cy=1118))]).apply(c, t)
    photo_class(c, t)

    def vf(cc):
        for sx, sy in ((90, 560), (990, 560), (90, 1560), (990, 1560)):
            dx = 1 if sx < 540 else -1
            dy = 1 if sy < 960 else -1
            cc.drawLine(sx, sy, sx + dx * 90, sy, S.stroke('#ffffff', 10))
            cc.drawLine(sx, sy, sx, sy + dy * 90, S.stroke('#ffffff', 10))
        if (t * 2) % 1 < 0.6:
            cc.drawCircle(150, 640, 14, fill('#ff2d2d'))
    screen(c, k, vf)
    if t >= SNAP:
        c.drawRect(skia.Rect.MakeLTRB(-400, -400, 1500, 2400), fill('#ffffff', 0.9 * seg(t, SNAP, T12)))


@shot(T12, T13)
def s_photo(c, t):
    Cam([(T12, dict(zoom=0.95, cx=540, cy=960)), (T13, dict(zoom=1.18, cx=540, cy=1010), 'io')]).apply(c, t)
    photo_class(c, t)
    c.drawRect(skia.Rect.MakeLTRB(-400, -400, 1500, 2400), fill('#141418', 0.45))
    W.photo(c, 540, 1060, lerp(1.04, 1.12, seg(t, T12, T13)), lerp(-6, -3, seg(t, T12, T13)), t)
    if t >= we(64) - 0.15:
        label(c, 'EVERY. YEAR.', 540, 1520, 64, '#ffffff', '#7a5ac8', -4, seg(t, we(64) - 0.15, we(64), back))


sfx(T11 + 0.05, 'whoosh', -12)
sfx(SNAP - 0.05, 'shutter', -4)
sfx(ws(63), 'sting', -10)
sfx(we(64) - 0.15, 'pop', -10)
STICKERS.append((we(64) - 0.05, T13, 'laugh', 880, 640, 90, -10))


# ===================================================================================== 9. last class: flying. I finally got it!
T14 = ws(68) - 0.12
T15 = ws(73) - 0.12
RISE0, RISE1 = T14 + 0.1, ws(71)
LOOP0, LOOP1 = ws(70) - 0.1, ws(71) + 0.15


def flyers(c, t, cheer=False, cx=700, cy=600, r=230):
    for i in range(3):
        a = t * 1.6 + i * 2.1
        x, y = cx + math.cos(a) * r, cy + math.sin(a) * r * 0.5
        W.npc(c, t, x, y, i + 2, 0.7, 'happy' if not cheer else 'excited', -0.5 if math.sin(a) > 0 else 0.5,
              rot=20 * math.cos(a))


@shot(T13, T14)
def s_fly_try(c, t):
    Cam([(T13, dict(zoom=0.8, cx=520, cy=1060)), (T14, dict(zoom=1.0, cx=600, cy=1120), 'io')],
        [(T13 + 0.6, 4, 0.5), (T13 + 1.3, 4, 0.5)]).apply(c, t)
    W.schoolyard(c, t)
    flyers(c, t)
    blow = ws(66) - 0.05 <= t < ws(66) + 0.5
    W.teacher(c, t, 150, 1240, 1.05, 'focus' if blow else 'normal', 0.6, whistle=True)
    wob = math.sin(t * 7)
    W.hero_ghost(c, t, 600 + 50 * math.sin(t * 3), 1330 + 30 * wob, 1.0, 'worried', 0.4, rot=16 * wob,
                 al1=-120 + 40 * wob, al2=-150, ar1=120 - 40 * wob, ar2=150)


@shot(T14, T15)
def s_fly_got(c, t):
    Cam([(T14, dict(zoom=0.92, cx=560, cy=1090)), (RISE1, dict(zoom=1.0, cx=600, cy=790), 'io'),
         (T15, dict(zoom=1.06, cx=610, cy=760))]).apply(c, t)
    W.schoolyard(c, t)
    flyers(c, t, cheer=t >= ws(72))
    W.teacher(c, t, 150, 1240, 1.05, 'happy' if t >= ws(72) else 'normal', 0.6, whistle=True)
    u = seg(t, RISE0, RISE1, io)
    x, y = lerp(600, 640, u), lerp(1330, 700, u)
    spin = 360 * io(seg(t, LOOP0, LOOP1))
    win = seg(t, ws(72) - 0.1, ws(72) + 0.15, back)
    kw = dict(al1=lerp(-100, -150, win), al2=lerp(-140, -172, win), ar1=lerp(100, 150, win), ar2=lerp(140, 172, win))
    W.hero_ghost(c, t, x, y, 1.0, 'excited' if t >= ws(71) else 'determined', 0.4, rot=spin, **kw)
    if t >= ws(72) - 0.1:
        for k in range(6):
            a = k * 1.05 + t * 3
            S.sparkle(c, x + math.cos(a) * 190, y - 120 + math.sin(a) * 140, 18, '#bff3ff')


sfx(T13 + 0.02, 'breeze', -12)
sfx(ws(66) - 0.05, 'whistle_ref', -8)
sfx(RISE0 + 0.1, 'whoosh_up', -6)
sfx(LOOP0, 'whoosh', -8)
sfx(ws(72) - 0.05, 'cheer_pop', -8)


# ===================================================================================== 10. right then, the day was over. Human again.
T16 = ws(78) - 0.1
T17 = ws(79) - 0.12
T18 = ws(83) - 0.12
SKY = (640, 640)
FLICK0 = ws(78)


@shot(T15, T16)
def s_bell(c, t):
    k = Cam([(T15, dict(zoom=1.65, cx=1240, cy=700)), (T16, dict(zoom=1.8, cx=1240, cy=690))],
            [(T15 + 0.1, 6, 0.3), (T15 + 0.6, 5, 0.3)]).apply(c, t)
    W.schoolyard(c, t, bell=0.9 * math.sin((t - T15) * 11) * math.exp(-(t - T15) * 0.6))
    screen(c, k, lambda cc: W.timer_label(cc, '00:00:00', 540, 1500, seg(t, T15 + 0.05, T15 + 0.2), '#ff4d4d', True, t))


def flicker(t):
    """1 = ghost, 0 = human, flickering faster and faster."""
    if t < FLICK0:
        return 1.0
    f = 6 + 30 * seg(t, FLICK0, T17)
    return 1.0 if math.sin((t - FLICK0) * f * 2 * math.pi) > -0.3 + 0.9 * seg(t, FLICK0, T17) else 0.0


@shot(T16, T17)
def s_flicker(c, t):
    Cam([(T16, dict(zoom=1.38, cx=640, cy=600)), (T17, dict(zoom=1.46, cx=640, cy=590))]).apply(c, t)
    W.schoolyard(c, t)
    kw = dict(al1=-60, al2=-110, ar1=60, ar2=110, look=(0.0, 0.5))
    if flicker(t) > 0.5:
        W.hero_ghost(c, t, SKY[0], SKY[1], 1.0, 'shock', 0.1, eye_pop=0.5, **kw)
    else:
        human(c, t, SKY[0], SKY[1], 1.0, 'shock', 0.1, eye_pop=0.5, **kw)


@shot(T17, T18)
def s_human(c, t):
    Cam([(T17, dict(zoom=1.3, cx=640, cy=600)), (T18, dict(zoom=1.62, cx=640, cy=575), 'io')], [(T17, 8, 0.3)]).apply(c, t)
    W.schoolyard(c, t)
    happy = t >= ws(81) - 0.1
    wig = 22 * math.sin(t * 16) if happy else 0.0
    human(c, t, SKY[0], SKY[1] + 4 * math.sin(t * 3), 1.0, 'happy' if happy else 'shock', 0.1,
          al1=-60 if not happy else -150 + wig, al2=-110 if not happy else -172 + wig,
          ar1=60 if not happy else 150 + wig, ar2=110 if not happy else 172 + wig, torso=0.3 * wig)
    E1.poof(c, SKY[0], SKY[1] - 80, 260, seg(t, T17, T17 + 0.45), '#e6fbff')


sfx(T15 + 0.05, 'school_bell', -4)
for _k in range(5):
    sfx(FLICK0 + _k * 0.16, 'tick', -10)
sfx(T17, 'poof_big', -4)
sfx(ws(81), 'relief_ding', -9)
IMPACTS.append(T17 + 0.02)


# ===================================================================================== 11. in mid-air -> the fall (and its replay)
FALL0 = ws(84) + 0.2
LAND = FALL0 + 0.42
REP_T0, REP_T1 = FALL0 - 0.06, LAND + 0.15
REP_RATE = 0.5
LIE = (640, G - 70)
TEACH = (900, 1230)


def fallen(c, t, sit=0.0, expr='dizzy'):
    """The hero on the ground after the fall: lying on his back (sit 0) .. sitting up (sit 1)."""
    hx, hy = LIE
    p = P(x=hx, y=hy, s=1.0, ground=None, facing=0.3, expr=expr, torso=lerp(-86, 4, sit), ll1=88, ll2=84, lr1=86,
          lr2=86, thk=0.6, al1=-20, al2=-10, ar1=20, ar2=10, **BOY)
    j = figure(c, p, t)
    return p, j


@shot(T18, REPLAY0 + 0.001)
def s_fall(c, t):
    Cam([(T18, dict(zoom=1.56, cx=640, cy=580)), (ws(83), dict(zoom=1.5, cx=640, cy=590)),
         (FALL0, dict(zoom=0.82, cx=620, cy=975), 'io'), (REPLAY0, dict(zoom=0.84, cx=620, cy=990))],
        [(LAND, 22, 0.45)]).apply(c, t)
    W.schoolyard(c, t)
    W.teacher(c, t, TEACH[0], TEACH[1], 1.05, 'shock' if t >= LAND else 'normal', -0.6)
    if t < FALL0:
        human(c, t, SKY[0], SKY[1], 1.0, 'shock' if t >= ws(83) else 'happy', 0.1, look=(0.0, 1.0),
              eye_pop=0.7 if t >= ws(84) else 0.0, al1=-40, al2=-30, ar1=40, ar2=30)
    elif t < LAND:
        u = qin(seg(t, FALL0, LAND))
        fl = math.sin(t * 30)
        human(c, t, lerp(SKY[0], LIE[0], u), lerp(SKY[1], G - 230, u), 1.0, 'scream', 0.1, rot=8 * fl,
              al1=-150 + 20 * fl, al2=-170, ar1=150 - 20 * fl, ar2=170, ll1=-30, ll2=10, lr1=30, lr2=-10)
    else:
        p, j = fallen(c, t)
        S.stars_ring(c, j['head'][0], j['head'][1] - 70, 60, t, 3, 16)
    W.dust(c, LIE[0], G - 40, seg(t, LAND, LAND + 0.6))


sfx(ws(83), 'jaw_drop', -10)
sfx(FALL0, 'whistle_down', -4)
sfx(LAND, 'thud', -1)
sfx(LAND + 0.02, 'debris', -8)
IMPACTS.append(LAND)
sfx(REPLAY0 + 0.2 + (FALL0 - REP_T0) / REP_RATE, 'whistle_down', -8)
sfx(REPLAY0 + 0.2 + (LAND - REP_T0) / REP_RATE, 'thud', -3)


# ===================================================================================== 12. every ghost screamed: A HUMAN!
T19 = ws(90) - 0.12
SIT = REPLAY1 + 0.15
STARE = ws(86) - 0.05
SCREAM = ws(87) - 0.05
FLEE = ws(89)
GHOSTS = [(250, 1150, 0, -1.0), (1080, 960, 1, 1.0), (380, 860, 2, -1.0), (800, 820, 3, 1.0), (580, 720, 4, 0.2)]


@shot(REPLAY1, T19)
def s_scream(c, t):
    Cam([(REPLAY1, dict(zoom=1.0, cx=600, cy=1120)), (FLEE - 0.031, dict(zoom=1.1, cx=600, cy=1110), 'io'),
         (FLEE - 0.03, dict(zoom=0.8, cx=600, cy=1000)), (T19, dict(zoom=0.86, cx=600, cy=1020))],
        [(FLEE, 14, 0.4)]).apply(c, t)
    W.schoolyard(c, t)
    sit = seg(t, SIT, SIT + 0.35, back)
    expr = 'dizzy' if t < SIT + 0.4 else ('confused' if t < SCREAM else 'shock')
    p, j = fallen(c, t, sit, expr)
    if t < SIT + 0.4:
        S.stars_ring(c, j['head'][0], j['head'][1] - 70, 60, t, 3, 16)
    for x, y, k, d in GHOSTS:
        e = 'normal' if t < STARE else ('shock' if t < SCREAM else 'scream')
        fu = seg(t, FLEE, FLEE + 0.4, qin)
        fx = x + d * 1300 * fu
        fy = y - 500 * fu * (0.5 + 0.5 * (k % 2))
        face = -0.5 if x > 600 else 0.5
        if fu > 0:
            face = d * 0.7
        arms = dict(al1=-150, al2=-170, ar1=150, ar2=170) if t >= SCREAM else {}
        W.npc(c, t, fx, fy, k, 0.85, e, face, eye_pop=0.7 if t >= STARE else 0.0, **arms)
    W.teacher(c, t, TEACH[0], TEACH[1], 1.05, 'scream' if t >= SCREAM else ('shock' if t >= STARE else 'normal'), -0.6,
              eye_pop=0.8 if t >= STARE else 0.0, tremble=1.0 if t >= SCREAM else 0.0)


sfx(STARE, 'gasp_ding', -10)
sfx(SCREAM, 'ghost_scream', -3)
sfx(FLEE, 'whoosh', -6)
sfx(FLEE + 0.09, 'whoosh', -9)
sfx(FLEE + 0.18, 'whoosh', -11)
IMPACTS.append(FLEE)
STICKERS.append((FLEE + 0.05, T19, 'scream', 860, 640, 100, 12))


# ===================================================================================== 13. the teacher fainted
T20 = ws(93) - 0.12
FAINT0 = ws(92) - 0.05
LANDF = FAINT0 + 0.45


def teacher_down(c, t, u, expr='dead', card=None):
    """The teacher fainting backwards: u 0 (floating, upright) .. 1 (flat on the ground)."""
    x, y = TEACH
    pt, jt = W.teacher(c, t, x + 60 * u, lerp(y, G - 95, qin(u)), 1.05, expr, -0.6, rot=lerp(0, 86, qin(u)),
                       glow=0.8, al1=-17 - 60 * u, al2=-9 - 80 * u, ar1=17, ar2=9, **(card or {}))
    return pt, jt


@shot(T19, T20)
def s_faint(c, t):
    Cam([(T19, dict(zoom=1.35, cx=820, cy=1160)), (FAINT0, dict(zoom=1.4, cx=830, cy=1160), 'io'),
         (T20, dict(zoom=1.2, cx=820, cy=1240), 'io')], [(LANDF, 16, 0.4)]).apply(c, t)
    W.schoolyard(c, t)
    p, j = fallen(c, t, 1.0, 'shock' if t < LANDF + 0.2 else 'confused')
    u = seg(t, FAINT0, LANDF)
    expr = 'shock' if t < FAINT0 else ('dizzy' if t < LANDF else 'dead')
    pt, jt = teacher_down(c, t, u, expr)
    if t >= LANDF:
        S.stars_ring(c, jt['head'][0], jt['head'][1] - 70, 60, t, 3, 16)


sfx(FAINT0, 'faint_whistle', -6)
sfx(LANDF, 'thud_soft', -2)
sfx(LANDF + 0.25, 'tweet', -12)
IMPACTS.append(LANDF)


# ===================================================================================== 14. Scaring 101? A-plus!
CARDUP = ws(93) - 0.05
APLUS = ws(95) - 0.02


@shot(T20, END0 + 0.01)
def s_aplus(c, t):
    k = Cam([(T20, dict(zoom=1.1, cx=800, cy=1250)), (APLUS - 0.031, dict(zoom=1.38, cx=840, cy=1225), 'io'),
             (APLUS - 0.03, dict(zoom=1.65, cx=700, cy=1300)), (END0, dict(zoom=1.75, cx=700, cy=1295))],
            [(APLUS, 14, 0.4)]).apply(c, t)
    W.schoolyard(c, t)
    proud = t >= APLUS
    fallen(c, t, 1.0, 'proud' if proud else 'confused')
    lift = seg(t, CARDUP, CARDUP + 0.35, back)
    pt, jt = teacher_down(c, t, 1.0, 'dizzy')
    if lift > 0:
        hx, hy = jt['head'][0] - 170, jt['head'][1] - 90
        W.report_card(c, hx, hy - 150 * lift, 0.72, -8, 'A+', lift)
    S.stars_ring(c, jt['head'][0], jt['head'][1] - 70, 60, t, 3, 16)
    if t >= APLUS:
        BB.confetti(c, 300, 1300, 700, t, APLUS, 40, 7)
        screen(c, k, lambda cc: W.stamp(cc, 'A+', 540, 1180, seg(t, APLUS, APLUS + 0.2), '#2fbf5b', -10, 230))


sfx(CARDUP, 'pop', -8)
sfx(APLUS, 'stamp', -3)
sfx(APLUS + 0.03, 'ding', -8)
sfx(APLUS + 0.1, 'cheer_pop', -6)
IMPACTS.append(APLUS + 0.02)
STICKERS.append((APLUS + 0.15, END0, 'fire', 860, 640, 100, -8))


def end_card(c, t):
    u = seg(t, END0, END0 + 0.3, back)
    c.drawRect(skia.Rect.MakeXYWH(0, 0, S.W, S.H), fill('#000000', 0.35 * clamp((t - END0) / 0.3)))
    c.save()
    c.translate(S.W / 2, 860)
    c.scale(u, u)
    S.text(c, 'IF I WERE', 0, -60, 110, '#ffffff', outline=18)
    S.text(c, 'A GHOST', 0, 90, 130, '#bff3ff', outline=22)
    gx, gy = 0, 250 + 10 * math.sin(t * 4)
    W.glow_dot(c, gx, gy, 90, '#9fe8ff', 0.6)
    body = S.path_of([(gx - 52, gy + 60), (gx - 52, gy - 20), (gx - 30, gy - 62), (gx + 30, gy - 62), (gx + 52, gy - 20),
                      (gx + 52, gy + 60), (gx + 30, gy + 44), (gx + 10, gy + 62), (gx - 10, gy + 44),
                      (gx - 30, gy + 62)], True, 0.25)
    c.drawPath(body, fill('#ffffff'))
    c.drawPath(body, S.stroke(S.INK, 8))
    c.drawCircle(gx - 18, gy - 8, 9, fill(S.INK))
    c.drawCircle(gx + 18, gy - 8, 9, fill(S.INK))
    c.drawOval(skia.Rect.MakeXYWH(gx - 9, gy + 10, 18, 22), fill(S.INK))
    c.restore()
    v = seg(t, END0 + 0.45, END0 + 0.75, back)
    c.save()
    c.translate(S.W / 2, 1290)
    c.scale(v, v)
    S.rrect(c, -360, -70, 720, 130, 65, '#ff2d55', 10)
    S.text(c, 'COMMENT + FOLLOW', 0, 22, 62, '#ffffff', outline=0)
    c.restore()


SHOTS.sort(key=lambda s: s[0])
