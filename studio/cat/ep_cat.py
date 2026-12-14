"""IF I WERE A CAT - part A: cold open, flashback, the cat wakes up, voiced rules 1-7 (0 - 55.9 s)."""
import math

import numpy as np
import skia

from common import (CG, COLD, E1, EVENTS, K, PC, Q, RAPID0, S, bag_point, big_text, bookcase, food_bag, fridge,  # noqa
                    glow_eyes, kitty, lump, mom, night, say, sfx, shards, shot, solve_cat, ws, we, BOY, MOM)
from stick import C, Cam, back, clamp, eout, ein, elastic, fill, io, lerp, lin, qin, qout, seg, smooth, stroke

FREEZES = []     # (t0, t1, label, focus)  picture held by the shot itself; the edit adds the look
REPLAYS = []     # (T0, T1, src_t0, rate)  slow-motion replay shown by the edit


def soft(c, x, y, w):
    PC.soft_shadow(c, x, y, w)


# ======================================================================================== TV (used by the cold open)
STAND_X, STAND_W, STAND_Y = 380, 560, 1330
TV_X = STAND_X - STAND_W / 2 + 180            # TV left edge 10 px inside the stand
TV_PUSH = ws(33)                              # "TV."
TIP1 = TV_PUSH + 0.72                         # tipped 60 degrees
TV_FALL = 0.30
R1C_END = ws(34) - 0.25


def _tv_matrix(t):
    """skia.Matrix placing the TV (drawn at its own origin) in the world, plus its state."""
    m = skia.Matrix()
    m.setTranslate(TV_X, STAND_Y)
    if t < TV_PUSH:
        return m, 'ok', False
    th = 60.0 * ein(seg(t, TV_PUSH, TIP1)) if t < TIP1 else 60.0
    th1 = 10.3
    pf = (TV_X - 60, STAND_Y)                                  # foot corner
    pb_local = (-170.0, -20.0)
    r = skia.Matrix()
    if th <= th1:
        r.setRotate(-th, pf[0], pf[1])
        m = skia.Matrix.Concat(r, m)
    else:
        r1 = skia.Matrix()
        r1.setRotate(-th1, pf[0], pf[1])
        m1 = skia.Matrix.Concat(r1, m)
        pb = m1.mapXY(*pb_local)
        r2 = skia.Matrix()
        r2.setRotate(-(th - th1), pb.x(), pb.y())
        m = skia.Matrix.Concat(r2, m1)
    if t < TIP1:
        return m, 'ok', False
    k = t - TIP1
    k = min(k, TV_FALL)
    u = k / TV_FALL
    extra = 30.0 * u
    com = m.mapXY(0, -125)
    r3 = skia.Matrix()
    r3.setRotate(-extra, com.x(), com.y())
    m = skia.Matrix.Concat(r3, m)
    land_dy = _LAND['dy']
    tr = skia.Matrix()
    tr.setTranslate(-60 * u, land_dy * u * u)
    m = skia.Matrix.Concat(tr, m)
    return m, ('static' if u < 1 else 'broken'), u >= 1


def _land():
    """How far the TV drops so that its lowest corner lands on the floor."""
    m0 = skia.Matrix()
    m0.setTranslate(TV_X, STAND_Y)
    globals()['_LAND'] = dict(dy=0.0)
    m, _, _ = _tv_matrix(TIP1 + TV_FALL)
    low = max(m.mapXY(x, y).y() for x, y in ((-170, -230), (170, -230), (170, -20), (-170, -20)))
    return dict(dy=1606 - low)


_LAND = dict(dy=0.0)
_LAND = _land()
TV_LAND = TIP1 + TV_FALL


def tv_cat(t):
    """The cat on the stand, front paw on the TV's right side."""
    p = kitty(x=0, y=0, s=0.82, dir=-1, ground=STAND_Y, **Q.stand(expr='smug', look=(-0.4, 0.1), facing=0.5))
    reach = seg(t, TV_PUSH - 0.4, TV_PUSH - 0.15, io)
    shove = seg(t, TV_PUSH - 0.05, TV_PUSH + 0.12, back)
    p.update(fn1=lerp(-6, 42, reach) + 14 * shove * (1 - seg(t, TV_PUSH + 0.4, TV_PUSH + 0.7)),
             fn2=lerp(6, 62, reach) + 10 * shove * (1 - seg(t, TV_PUSH + 0.4, TV_PUSH + 0.7)), tail_a=40,
             tail_curl=-50)
    if t >= TV_PUSH + 0.6:
        down = seg(t, TV_PUSH + 0.6, TV_PUSH + 0.9, io)
        p.update(fn1=lerp(p['fn1'], -6, down), fn2=lerp(p['fn2'], 6, down))
    if t >= TV_LAND + 0.25:
        p.update(facing=0.0, look=(0, 0), expr='smug')
    j0 = solve_cat(dict(p, fn1=42, fn2=62), t)
    tip = j0['fn_p'][0] - 13 * 0.82
    p['x'] = (TV_X + 172) - tip
    return p


def tv_scene(c, t, cam_t=None, shake=True):
    ct = t if cam_t is None else cam_t
    cam = Cam([(R1C_END - 2.7, dict(zoom=1.5, cx=470, cy=1240)), (TV_PUSH, dict(zoom=1.6, cx=455, cy=1250)),
               (TV_LAND, dict(zoom=1.2, cx=275, cy=1330), 'eout'), (R1C_END, dict(zoom=1.24, cx=285, cy=1320))],
              [(TV_LAND, 34, 0.6)] if shake else [])
    cam.apply(c, ct)
    PC.living_hq(c)
    PC.rug(c, 760, 1690)
    PC.soft_shadow(c, STAND_X, 1596, 280)
    PC.tv_stand(c, STAND_X, STAND_Y, STAND_W)
    m, state, landed = _tv_matrix(t)
    if landed:
        lo = m.mapXY(0, -125)
        PC.soft_shadow(c, lo.x(), 1604, 150)
    c.save()
    c.concat(m)
    PC.tv(c, 0, 0, 0, state, t)
    c.restore()
    p = tv_cat(t)
    soft(c, p['x'], STAND_Y + 2, 70)
    Q.cat(c, p, t)
    if landed:
        k = t - TV_LAND
        scr = m.mapXY(0, -125)
        if k < 0.25:
            S.burst(c, scr.x(), 1560, 200 * eout(seg(k, 0, 0.08)) * (1 - seg(k, 0.1, 0.25)), '#fff3a0', 12, 6)
        for i in range(5):
            if (int(t * 20) + i * 3) % 7 < 3:
                a = i * 1.3 + t * 3
                S.sparkle(c, scr.x() + math.cos(a) * 70, scr.y() + math.sin(a) * 60, 16, '#ffe36b')
        S.puff(c, scr.x() + 40, scr.y() - 90, 70, (k * 0.8) % 1.0, '#9aa3ad', 5, 4)
    PC.fg_blur_plant(c, 1040, 1900, 1.6, 12)


FREEZE_T = TV_PUSH + 0.55


# ===================================================================================== COLD OPEN (0 - 1.4)
@shot(0.0, COLD)
def s_cold(c, t):
    if t < 1.0:
        tau = FREEZE_T
        z = 1.0 + 0.1 * eout(t / 1.0)
    else:
        u = seg(t, 1.0, COLD, io)
        tau = lerp(FREEZE_T, TV_PUSH - 0.6, u)
        z = 1.1
    c.save()
    c.translate(540, 960)
    c.scale(z, z)
    c.translate(-540, -960)
    tv_scene(c, tau, cam_t=FREEZE_T, shake=False)
    c.restore()


sfx(0.0, 'scratch_rec', 2)
sfx(0.02, 'bass_hit', 0)
sfx(1.0, 'rewind', -3)

# ======================================================================== FLASHBACK to Ep 1 (1.4 - 4.25)
A1_END = ws(8) - 0.08
_R1 = {}


def ep1_image(t1):
    if not _R1:
        import render as R1
        _R1['R'] = R1
        _R1['sf'] = skia.Surface(S.W, S.H)
    cc = _R1['sf'].getCanvas()
    cc.save()
    _R1['R'].scene(cc, t1, drift=False)
    cc.restore()
    return _R1['sf'].makeImageSnapshot()


def sepia():
    m = [0.393, 0.769, 0.189, 0, 0.03, 0.349, 0.686, 0.168, 0, 0.02, 0.272, 0.534, 0.131, 0, -0.02, 0, 0, 0, 1, 0]
    p = skia.Paint()
    p.setColorFilter(skia.ColorFilters.Matrix(m))
    return p


def flash_src(t):
    if t < 2.75:
        return 0.40 + (t - COLD)
    return min(5.08, 4.30 + (t - 2.75) * 0.5)


@shot(COLD, A1_END)
def s_flash(c, t):
    img = ep1_image(flash_src(t))
    c.clear(C('#241d2c'))
    pad, top, bot = 60, 330, 1640
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(pad, top, S.W - pad, bot), 44, 44)
    c.save()
    c.clipRRect(rr, skia.ClipOp.kIntersect, True)
    u = seg(t, COLD, A1_END)
    z = 1.0 + 0.06 * u
    c.translate(S.W / 2, (top + bot) / 2)
    c.scale(z, z)
    c.translate(-S.W / 2, -(top + bot) / 2 + (S.H / 2 - (top + bot) / 2) * 0.0)
    c.drawImage(img, 0, (top + bot) / 2 - S.H / 2, skia.SamplingOptions(skia.FilterMode.kLinear), sepia())
    c.restore()
    rng = np.random.default_rng(int(t * 24))
    for k in range(3):
        x = rng.uniform(pad + 30, S.W - pad - 30)
        c.drawLine(x, top, x + rng.uniform(-8, 8), bot, stroke('#ffffff', 2, 0.18))
    for k in range(40):
        c.drawCircle(rng.uniform(pad, S.W - pad), rng.uniform(top, bot), rng.uniform(1, 3), fill('#ffffff', 0.25))
    c.drawRRect(rr, stroke('#f4e4c4', 14))
    S.rrect(c, pad + 34, top + 34, 190, 72, 22, '#ff2d55', 6, '#141418')
    S.text(c, 'EP 1', pad + 129, top + 86, 48, '#ffffff', outline=0)


sfx(COLD, 'whoosh', -6)
sfx(COLD + 0.33, 'poof', -10)
sfx(3.55, 'scream_short', -12)

# ======================================================================= WAKE: tiny lump, a cat (4.25 - 6.45)
POP = ws(15) - 0.02
MIRROR_T = 6.45


@shot(A1_END, MIRROR_T)
def s_wake(c, t):
    cam = Cam([(A1_END, dict(zoom=1.85, cx=360, cy=1240)), (POP, dict(zoom=2.05, cx=300, cy=1250)),
               (POP + 0.15, dict(zoom=2.45, cx=260, cy=1265), 'eout'), (MIRROR_T, dict(zoom=2.5, cx=258, cy=1265))],
              [(POP + 0.05, 10, 0.3)])
    cam.apply(c, t)
    E1.bedroom_set(c, 99.0, mirror=False)
    out = seg(t, POP, POP + 0.16, back)
    hx = lerp(296.0, 226.0, out)
    hy = lerp(1352.0, 1266.0, out)
    q = kitty(s=0.95, dir=-1, expr='sleep', facing=0.4)
    if t >= POP:
        q.update(expr='shock', eye_pop=elastic(seg(t, POP + 0.05, POP + 0.45)), ears=0.6, facing=0.1, look=(0, 0))
        if t > POP + 0.5:
            q.update(eye_pop=1.0, expr='shock', look=(-0.3 * math.sin(t * 9), 0.3))
    if t >= POP:
        Q.head(c, q, hx, hy, 46 * 0.95, t)
    K.blanket(c, 250, 600, 1330, 0, '#7fa8ff')
    wig = math.sin(t * 13)
    lx = lerp(540, 318, seg(t, A1_END + 0.25, POP - 0.25, io))
    lump(c, lx, 1330, 58, 30 + 4 * wig * seg(t, A1_END + 0.2, POP - 0.1))
    if t < A1_END + 0.3:
        E1.zzz(c, 520, 1230, t)


sfx(A1_END + 0.3, 'rustle', -10)
sfx(POP, 'pop', -2)
sfx(POP + 0.06, 'boing', -12)
sfx(POP + 0.25, 'gasp_ding', -6)

# ============================================================================ MIRROR: "mew" (6.45 - 8.40)
A2_END = ws(16) - 0.2
SCREAM = MIRROR_T + 0.42
CAT_M = 548


@shot(MIRROR_T, A2_END)
def s_mirror(c, t):
    cam = Cam([(MIRROR_T, dict(zoom=1.85, cx=690, cy=1330)), (SCREAM, dict(zoom=1.95, cx=690, cy=1330)),
               (SCREAM + 0.12, dict(zoom=2.35, cx=680, cy=1360), 'eout'), (A2_END, dict(zoom=2.4, cx=680, cy=1360))],
              [(SCREAM, 14, 0.45)])
    cam.apply(c, t)
    g = E1.bedroom_set(c, 99.0, mirror=True)
    p = kitty(x=CAT_M, y=0, s=1.0, dir=1, ground=1600, **Q.sit(expr='blank', look=(0.6, 0), facing=0.5))
    if t >= SCREAM:
        u = elastic(seg(t, SCREAM, SCREAM + 0.4))
        p.update(expr='scream', mouth='hiss', eye_pop=u, puff=seg(t, SCREAM, SCREAM + 0.12), ears=1.0, tail_a=-20,
                 tail_curl=40)
    if t >= SCREAM + 1.0:
        k = seg(t, SCREAM + 1.0, SCREAM + 1.2, io)
        p.update(expr='deadpan', mouth=None, eye_pop=0.0, puff=0.0, ears=0.0, facing=0.5 * (1 - k), look=(0, 0))
    E1.reflect(c, g, E1.AXIS, lambda cc: Q.cat(cc, p, t))
    K.mirror_shine(c, g)
    soft(c, CAT_M, 1602, 110)
    j = Q.cat(c, p, t)
    if SCREAM + 0.06 <= t < SCREAM + 1.0:
        hx, hy = j['head']
        say(c, 'mew', hx - 30, hy - 150, 34, seg(t, SCREAM + 0.06, SCREAM + 0.2), tail=(0.3, 1))


sfx(SCREAM, 'mew', 0)

# ================================================================================ RULE 1: the cup (8.4 - 13.6)
R1_END = ws(30) - 0.18
TABLE_X, TABLE_Y, TABLE_W = 700, 1420, 480
EDGE = TABLE_X + TABLE_W / 2
CUP_S = 1.3
CUP0 = 915.0
X1 = 790.0
PAW_UP = ws(20) - 0.05
PUSH0, PUSH1 = ws(24) - 0.1, ws(29) + 0.1
CUP_FLOOR = 1604.0
PUSH_K = 0.69


def r1_cat(t, after_tip=False):
    p = kitty(x=X1, y=0, s=0.82, dir=1, ground=TABLE_Y, **Q.sit(expr='smug', look=(0.0, 0.0), facing=0.15,
                                                                  tail_a=-15, tail_curl=70))
    if t >= PAW_UP - 0.35:
        st = seg(t, PAW_UP - 0.35, PAW_UP - 0.05, io)
        s0 = Q.sit()
        s1 = Q.stand()
        for kk in ('pitch', 'fn1', 'fn2', 'ff1', 'ff2', 'bn1', 'bn2', 'bf1', 'bf2', 'stretch'):
            p[kk] = lerp(s0.get(kk, Q.BASE.get(kk)), s1.get(kk, Q.BASE.get(kk)), st)
        p.update(tail_a=lerp(-15, 50, st), tail_curl=lerp(70, -70, st))
        reach = seg(t, PAW_UP, PAW_UP + 0.35, io)
        push = seg(t, PUSH0, PUSH1, lin)
        p.update(fn1=lerp(-6, 36, reach) + 17 * PUSH_K * push, fn2=lerp(6, 56, reach) + 11 * PUSH_K * push,
                 facing=lerp(0.55, 0.0, seg(t, PAW_UP + 0.3, PAW_UP + 0.6)), look=(0.0, 0.0), expr='smug')
        p['x'] = X1 + 11 * PUSH_K * push
        if t >= T_TIP + 0.5:
            dn = seg(t, T_TIP + 0.5, T_TIP + 0.8, io)
            p.update(fn1=lerp(p['fn1'], -6, dn), fn2=lerp(p['fn2'], 6, dn))
        if T_TIP + 0.05 <= t < T_TIP + 0.7:
            p.update(look=(0.6, 0.8), facing=0.35)
    return p


def cup_contact_x(t):
    j = solve_cat(r1_cat(t), t)
    px, py = j['fn_p']
    h = clamp((TABLE_Y - py) / (44 * CUP_S))
    half = (17 + 5 * h) * CUP_S
    return px + 13 * 0.82 + half


def _tip():
    t = PAW_UP
    while t < PUSH1:
        if cup_contact_x(t) >= EDGE + 6:
            return t
        t += 1 / 240.0
    return PUSH1


T_TIP = 99.0
T_TIP = _tip()
X_TIP = max(CUP0, cup_contact_x(T_TIP))
CUP_LAND = T_TIP + 0.05 + math.sqrt(2 * (CUP_FLOOR - 4 - TABLE_Y) / 3600.0)


def cup_state(t):
    """(x, y, angle) of the cup, or None once it broke."""
    if t < T_TIP:
        x = max(CUP0, cup_contact_x(t)) if t >= PAW_UP else CUP0
        return x, TABLE_Y, 0.0
    k = t - T_TIP
    y = TABLE_Y + 0.5 * 3600 * max(0.0, k - 0.05) ** 2
    if t >= CUP_LAND:
        return None
    return X_TIP + 150 * k, min(y, CUP_FLOOR - 4), 40 * seg(k, 0, 0.1) + 380 * max(0.0, k - 0.1)


@shot(A2_END, R1_END)
def s_rule1(c, t):
    cam = Cam([(A2_END, dict(zoom=1.72, cx=800, cy=1250)), (PAW_UP, dict(zoom=1.85, cx=850, cy=1300)),
               (T_TIP, dict(zoom=2.05, cx=880, cy=1330)), (CUP_LAND, dict(zoom=1.78, cx=880, cy=1390), 'eout'),
               (R1_END, dict(zoom=1.85, cx=860, cy=1340))], [(CUP_LAND, 18, 0.35)])
    cam.apply(c, t)
    PC.living_hq(c)
    PC.rug(c, 640, 1690)
    soft(c, TABLE_X, 1598, 270)
    PC.coffee_table(c, TABLE_X, TABLE_Y, TABLE_W)
    PC.vase(c, 560, TABLE_Y, 0, 0.85)
    PC.remote(c, 650, TABLE_Y - 12, 4)
    p = r1_cat(t)
    soft(c, p['x'], TABLE_Y + 2, 70)
    cs = cup_state(t)
    Q.cat(c, p, t)
    if cs is not None:
        PC.cup(c, cs[0], cs[1], cs[2], CUP_S)
    else:
        k = t - CUP_LAND
        x1 = X_TIP + 150 * (CUP_LAND - T_TIP)
        shards(c, x1, CUP_FLOOR - 8, k, 11, '#ff8f6b', 240, 5)
        if k < 0.25:
            S.burst(c, x1, CUP_FLOOR - 30, 110 * eout(seg(k, 0, 0.07)) * (1 - seg(k, 0.1, 0.25)), '#ffffff', 10, 5)
        for i in range(4):
            d = (-70, -30, 40, 85)[i]
            S.shape(c, [(x1 + d, CUP_FLOOR - 2), (x1 + d + 18, CUP_FLOOR - 9), (x1 + d + 12, CUP_FLOOR + 3)],
                    '#ff8f6b', 3, alpha=seg(k, 0.2, 0.4))
    PC.fg_blur_plant(c, 1230, 1960, 1.35, 12)


sfx(PAW_UP + 0.3, 'tap', -8)
sfx(PUSH0 + 0.1, 'scrape', -10)
sfx(T_TIP, 'whoosh', -10)
sfx(CUP_LAND, 'glass_crack', 0)
sfx(CUP_LAND, 'crash_far', -6)

# ------------------------------------------------------------------ "Everything." three quick swats
R1B_END = 14.86
SW = [(R1_END, 14.03, 'vase'), (14.03, 14.45, 'bottle'), (14.45, R1B_END, 'plant')]
SWAT_DT = 0.16


def swat_pose(t, t0):
    p = kitty(x=620, y=0, s=0.82, dir=1, ground=TABLE_Y, **Q.stand(expr='determined', look=(0.5, 0.2), facing=0.4))
    u = seg(t, t0 + SWAT_DT - 0.1, t0 + SWAT_DT, qin) - seg(t, t0 + SWAT_DT + 0.08, t0 + SWAT_DT + 0.25, io)
    p.update(fn1=lerp(-6, 46, u), fn2=lerp(6, 64, u), tail_a=45, tail_curl=-60)
    return p


def swat_contact(t0):
    j = solve_cat(swat_pose(t0 + SWAT_DT, t0), 0.0)
    return j['fn_p']


def draw_item(c, kind, x, y, ang):
    if kind == 'vase':
        PC.vase(c, x, y, ang, 0.85)
    elif kind == 'bottle':
        c.save()
        c.translate(x, y)
        c.rotate(ang)
        S.shape(c, [(-20, 0), (-20, -70), (-9, -92), (-9, -118), (9, -118), (9, -92), (20, -70), (20, 0)],
                '#7ad3a8', 5)
        S.rrect(c, -20, -60, 40, 26, 4, '#ffffff', 4)
        c.restore()
    else:
        c.save()
        c.translate(x, y)
        c.rotate(ang)
        S.shape(c, [(-30, -56), (30, -56), (22, 0), (-22, 0)], '#d9773f', 5)
        for k in range(5):
            a = math.radians(-150 + k * 30)
            S.shape(c, [(0, -56), (math.cos(a) * 40 - 8, -56 + math.sin(a) * 60), (math.cos(a) * 40 + 8,
                    -56 + math.sin(a) * 60)], '#4caf7a', 4)
        c.restore()


ITEM_HALF = dict(vase=26, bottle=20, plant=27)


@shot(R1_END, R1B_END)
def s_everything(c, t):
    for k, (t0, t1, kind) in enumerate(SW):
        if t0 <= t < t1:
            break
    cams = [dict(zoom=1.9, cx=760, cy=1300, rot=0), dict(zoom=2.2, cx=800, cy=1320, rot=-6),
            dict(zoom=2.6, cx=790, cy=1330, rot=4)]
    cm = dict(cams[k])
    cm['zoom'] *= 1 + 0.06 * seg(t, t0, t1)
    cam = Cam([(t0, cm)], [(t0 + SWAT_DT, 12, 0.2)])
    cam.apply(c, t)
    PC.living_hq(c)
    PC.rug(c, 640, 1690)
    soft(c, TABLE_X, 1598, 270)
    PC.coffee_table(c, TABLE_X, TABLE_Y, TABLE_W)
    p = swat_pose(t, t0)
    Q.cat(c, p, t)
    px, py = swat_contact(t0)
    x0 = px + 13 * 0.82 + ITEM_HALF[kind]
    tc = t0 + SWAT_DT
    if t < tc:
        draw_item(c, kind, x0, TABLE_Y, 0)
    else:
        kk = t - tc
        x = x0 + 1100 * kk
        y = TABLE_Y - 420 * kk + 1700 * kk * kk
        draw_item(c, kind, x, y, 1000 * kk)
        if kk < 0.12:
            S.speed_lines(c, x - 200, y - 40, x - 60, y - 40, 3, 50)
            S.burst(c, px + 20, py, 40 * (1 - kk / 0.12), '#ffffff', 8, 4)
    PC.fg_blur_plant(c, 1060, 1900, 1.6, 12)


for _t0, _t1, _k in SW:
    sfx(_t0 + SWAT_DT - 0.02, 'swat', -3)
    sfx(_t0 + SWAT_DT + 0.25, 'crash_far', -12)


# ------------------------------------------------------------------------------------- "Even the TV."
@shot(R1B_END, R1C_END)
def s_tv(c, t):
    tv_scene(c, t)


sfx(TV_PUSH - 0.35, 'tap', -8)
sfx(TV_PUSH, 'creak', -4)
sfx(TV_PUSH + 0.2, 'slowmo', -10)
sfx(TV_LAND, 'crash', 0)
sfx(TV_LAND, 'glass_crack', -2)
sfx(TV_LAND + 0.08, 'sparks', -6)

# ================================================================================= RULE 2: the box
BOX_X, BOX_W, BOX_H = 660, 112, 80
WALK1 = ws(36) - 0.1
JUMP_IN = ws(39) - 0.1
LAND_IN = JUMP_IN + 0.3
RIP = 23.78
R2_END = ws(48) - 0.22
CAT_START = 430


def r2_cat(t):
    if t < WALK1:
        u = seg(t, R1C_END, WALK1, lin)
        x = lerp(70, CAT_START, u)
        p = kitty(x=x, y=0, s=1.0, dir=1, ground=CG, gait='walk' if u < 1 else None, phase=(x - 70) / 170.0,
                  **Q.stand(expr='normal', look=(0.6, 0.2)))
        return p
    if t < JUMP_IN:
        p = kitty(x=CAT_START, y=0, s=1.0, dir=1, ground=CG, **Q.crouch(expr='focus', look=(0.8, 0.5)))
        w = seg(t, WALK1 + 0.25, JUMP_IN - 0.05)
        p['x'] += 7 * math.sin(t * 42) * w
        p['tail_wave'] = 25 * w
        return p
    if t < LAND_IN:
        u = seg(t, JUMP_IN, LAND_IN)
        p = kitty(x=lerp(CAT_START, BOX_X, u), y=0, s=1.0, dir=1, ground=None, **Q.leap(expr='excited'))
        p['y'] = lerp(CG - 112, CG - 95, u) - 190 * 4 * u * (1 - u)
        return p
    sink = 30 * seg(t, RIP, RIP + 0.12, back)
    p = kitty(x=BOX_X, y=0, s=1.0, dir=1, ground=CG - 6 + sink, **Q.loaf(expr='happy'))
    sq = seg(t, LAND_IN, LAND_IN + 0.15, back)
    p.update(squash=lerp(1.0, 1.08, sq), stretch=lerp(1.0, 1.16, sq), tail_a=-10, tail_curl=60, facing=0.3)
    if t >= ws(41) - 0.1:
        p.update(expr='smug', facing=0.0, look=(0, 0))
    if t >= ws(45) - 0.1:
        p.update(expr='relief', facing=0.0)
    return p


@shot(R1C_END, R2_END)
def s_box(c, t):
    cam = Cam([(R1C_END, dict(zoom=1.55, cx=500, cy=1380)), (WALK1, dict(zoom=1.6, cx=540, cy=1400)),
               (LAND_IN, dict(zoom=1.75, cx=600, cy=1420)), (ws(41) - 0.1, dict(zoom=1.8, cx=630, cy=1440)),
               (ws(41) + 0.1, dict(zoom=2.35, cx=650, cy=1470), 'eout'), (RIP, dict(zoom=2.45, cx=655, cy=1470)),
               (RIP + 0.1, dict(zoom=2.15, cx=655, cy=1460), 'eout'), (R2_END, dict(zoom=2.2, cx=655, cy=1460))],
              [(LAND_IN, 10, 0.3), (RIP, 16, 0.35)])
    cam.apply(c, t)
    PC.living_hq(c)
    PC.rug(c, 600, 1690)
    inside = t >= LAND_IN
    bulge = 0.5 * seg(t, LAND_IN, LAND_IN + 0.12, back) + 0.4 * seg(t, ws(43), ws(44) + 0.1, back) \
        + 0.6 * seg(t, RIP, RIP + 0.1, back)
    torn = seg(t, RIP, RIP + 0.1)
    soft(c, BOX_X, CG + 2, 100)
    bh = BOX_H * (1 - 0.42 * seg(t, RIP, RIP + 0.12, back))
    PC.box(c, BOX_X, CG, BOX_W, bh, bulge, torn)
    p = r2_cat(t)
    if not inside:
        soft(c, p['x'], CG + 2, 100)
    Q.cat(c, p, t)
    if inside:
        PC.box_front(c, BOX_X, CG, BOX_W, bh, bulge)
        if ws(43) <= t < RIP:
            for sx in (-1, 1):
                x = BOX_X + sx * (BOX_W / 2 + 30)
                for k in range(3):
                    c.drawLine(x + sx * 6, CG - 60 + k * 18, x + sx * 26, CG - 64 + k * 18, stroke('#141418', 4))
        if RIP <= t < RIP + 0.3:
            for sx in (-1, 1):
                S.burst(c, BOX_X + sx * 100, CG - 45, 46 * (1 - seg(t, RIP + 0.05, RIP + 0.3)), '#ffd23f', 8, 4)
    PC.fg_blur_plant(c, 90, 1900, 1.5, 12)


sfx(R1C_END + 0.1, 'paw_steps', -10)
sfx(WALK1 + 0.25, 'wiggle', -10)
sfx(JUMP_IN, 'jump', -6)
sfx(LAND_IN, 'squish', -2)
sfx(ws(43), 'strain', -10)
sfx(ws(45), 'purr', -6)
sfx(RIP, 'rip', -1)

# =========================================================================== RULE 3: 3 AM zoomies
CLOCK = (260, 560)
EYES = ws(51) + 0.1
ZOOM_GO = ws(54) + 0.02
R3A_END = 28.24
CAT3 = 470


@shot(R2_END, R3A_END)
def s_3am(c, t):
    cam = Cam([(R2_END, dict(zoom=2.3, cx=270, cy=640)), (ws(51) - 0.3, dict(zoom=2.45, cx=262, cy=600)),
               (EYES, dict(zoom=2.1, cx=460, cy=1480), 'io'), (ws(53), dict(zoom=2.2, cx=470, cy=1490)),
               (ws(53) + 0.12, dict(zoom=2.7, cx=500, cy=1500), 'eout'), (R3A_END, dict(zoom=2.75, cx=500, cy=1500))],
              [(ZOOM_GO, 12, 0.25)])
    cam.apply(c, t)
    mm = lerp(57, 60, seg(t, ws(50) - 0.05, ws(50) + 0.15, back)) if t < ws(50) + 0.15 else 60
    hh, mm = (2, mm) if mm < 60 else (3, 0)
    if t < ws(50) - 0.05:
        mm = 57
    PC.living_hq(c, night=True, clock=None, sunbeam=False)
    PC.wall_clock(c, CLOCK[0], CLOCK[1], 74, (hh, mm), True)
    PC.rug(c, 470, 1690, night=True)
    p = kitty(x=CAT3, y=0, s=1.0, dir=1, ground=CG, **Q.loaf(expr='sleep'))
    if t >= EYES:
        p.update(Q.crouch(expr='excited', look=(0.8, 0.0), eye_pop=0.0))
        if t >= ws(53):
            w = seg(t, ws(53), ZOOM_GO)
            p['x'] += 8 * math.sin(t * 48) * w
            p.update(puff=0.4 * w, tail_wave=30 * w, eye_pop=0.6 * elastic(seg(t, ws(53), ws(53) + 0.3)))
    if t >= ZOOM_GO:
        k = t - ZOOM_GO
        p.update(Q.stand(), gait='run', phase=k * 5, x=CAT3 + 2600 * k * k + 300 * k, expr='excited', puff=0.3)
    Q.cat(c, p, t)
    night(c, 0.5)
    if EYES <= t < ws(53):
        j = solve_cat(p, t)
        glow_eyes(c, j['head'][0] + 10, j['head'][1] - 2, 20, 1.0)
    if t >= ZOOM_GO and t < ZOOM_GO + 0.2:
        S.speed_lines(c, p['x'] - 300, CG - 110, p['x'] - 100, CG - 110, 5, 120, '#c9d2ff')


sfx(ws(50) + 0.1, 'tick', -4)
sfx(EYES, 'eyes_open', -6)
sfx(ws(53), 'wiggle', -8)
sfx(ZOOM_GO, 'zip_in', -2)

CEIL = 330
WALL_L, WALL_R = 70, 1010
COUCH_X, COUCH_S = 560, 0.85
SEAT = 1594 - 150 * COUCH_S + 2
STUCK_T = ws(58) + 0.3
HOLE_X = 640
R3_END = ws(59) - 0.29
ZK = [(R3A_END, 1180, CG, 0, -1, 'run'), (ws(55) + 0.02, 150, CG, 0, -1, 'run'),
      (ws(55) + 0.12, WALL_L, CG - 120, 90, -1, 'run'), (ws(56) - 0.04, WALL_L, 820, 90, -1, 'run'),
      (ws(56) + 0.12, 440, SEAT, 0, 1, 'leap'), (ws(57) - 0.1, 720, SEAT, 0, 1, 'run'),
      (ws(57) + 0.04, WALL_R, 1380, -90, 1, 'leap'), (ws(58) - 0.02, WALL_R, 760, -90, 1, 'run'),
      (ws(58) + 0.16, 820, 520, -130, 1, 'leap'), (STUCK_T, HOLE_X + 147, CEIL + 43, -90, 1, 'leap')]


def zoom_state(t):
    if t <= ZK[0][0]:
        return ZK[0][1:]
    for a, b in zip(ZK, ZK[1:]):
        if t <= b[0]:
            u = (t - a[0]) / max(1e-6, b[0] - a[0])
            uu = smooth(u) if b[5] == 'leap' else u
            x = lerp(a[1], b[1], uu)
            y = lerp(a[2], b[2], uu)
            if b[5] == 'leap':
                y -= 120 * 4 * u * (1 - u) * (1 if abs(b[3]) < 1 else 0.3)
            return x, y, lerp(a[3], b[3], uu), (b[4] if u > 0.5 else a[4]), b[5]
    return ZK[-1][1:]


def couch_squash(t):
    land = ws(56) + 0.12
    return 1.0 - 0.12 * math.sin(clamp((t - land) / 0.25) * math.pi) * (1 if t >= land else 0)


def side_walls(c):
    S.shape(c, [(-400, -600), (WALL_L, CEIL), (WALL_L, 1560), (-400, 2400)], '#262e55', 6)
    S.shape(c, [(1500, -600), (WALL_R, CEIL), (WALL_R, 1560), (1500, 2400)], '#262e55', 6)
    S.shape(c, [(-600, -900), (1700, -900), (1500, -600), (WALL_R, CEIL), (WALL_L, CEIL), (-400, -600)],
            '#1a2045', 6)


@shot(R3A_END, R3_END)
def s_zoomies(c, t):
    cam = Cam([(R3A_END, dict(zoom=0.93, cx=540, cy=1000)), (STUCK_T, dict(zoom=0.95, cx=540, cy=980)),
               (STUCK_T + 0.15, dict(zoom=1.55, cx=HOLE_X + 30, cy=640), 'eout'),
               (R3_END, dict(zoom=1.62, cx=HOLE_X + 30, cy=640))],
              [(ws(55) + 0.12, 8, 0.2), (ws(56) + 0.12, 12, 0.25), (ws(57) + 0.04, 8, 0.2), (STUCK_T, 34, 0.7)])
    cam.apply(c, t)
    PC.living_hq(c, night=True, clock=(3, 1), sunbeam=False)
    side_walls(c)
    K.couch(c, COUCH_X, 1594, COUCH_S, '#4a5a8a', couch_squash(t))
    if t < STUCK_T:
        for g in range(3, -1, -1):
            tg = t - g * 0.028
            x, y, rot, dr, mode = zoom_state(tg)
            c.save()
            c.translate(x, y)
            c.rotate(rot)
            pose = Q.leap(expr='excited') if mode == 'leap' else Q.stand(expr='excited')
            p = kitty(x=0, y=0, s=0.95, dir=dr, ground=0, gait='run' if mode == 'run' else None, phase=tg * 5.5,
                      alpha=1.0 if g == 0 else 0.22, **pose)
            Q.cat(c, p, t)
            c.restore()
    else:
        k = t - STUCK_T
        c.drawOval(skia.Rect.MakeLTRB(HOLE_X - 70, CEIL - 18, HOLE_X + 70, CEIL + 18), fill('#0b0d1c'))
        c.save()
        c.clipRect(skia.Rect.MakeLTRB(-900, CEIL + 4, 2000, 2800))
        c.translate(HOLE_X + 38, CEIL + 43)
        c.rotate(-90)
        kick = math.sin(k * 15)
        p = kitty(x=0, y=0, s=0.95, dir=1, ground=None, expr='dead', tail_a=0, tail_curl=25 * math.sin(k * 7),
                  tail_wave=15, fn1=-90 + 25 * kick, fn2=-90 + 15 * kick, ff1=-90 - 25 * kick, ff2=-90,
                  bn1=-90 + 30 * math.sin(k * 13 + 1), bn2=-90, bf1=-90 - 30 * math.sin(k * 13 + 1), bf2=-90)
        Q.cat(c, p, t)
        c.restore()
        for i in range(7):
            a = math.radians(-180 + i * 30 + 8)
            x0, y0 = HOLE_X + math.cos(a) * 72, CEIL + math.sin(a) * 18
            c.drawLine(x0, y0, x0 + math.cos(a) * 60, y0 + math.sin(a) * 16 + 10, stroke('#d8d0f0', 4))
        S.debris(c, HOLE_X, CEIL + 20, k, 9, 170, 2400, 3, '#8f8aa8', 13)
        S.burst(c, HOLE_X, CEIL, 160 * eout(seg(k, 0, 0.08)) * (1 - seg(k, 0.12, 0.35)), '#fff3a0', 12, 6)
    night(c, 0.22)


for _w in (55, 56, 57):
    sfx(ws(_w) + 0.1, 'thump', -6)
sfx(ws(56) + 0.12, 'boing', -10)
sfx(ws(58) + 0.02, 'whoosh_up', -6)
sfx(STUCK_T, 'crash', -1)
sfx(STUCK_T + 0.1, 'debris', -8)
REPLAYS.append((30.80, 31.80, STUCK_T - 0.38, 0.4, (800, 560), 1.75))

# ===================================================================== RULE 4: the vacuum, the final boss
VAC_S = 1.0
GRIP = (-38.0, -336.0)            # handle grip (vacuum mirrored: head facing right)
BOSS = ws(63) - 0.02
FLEE = 35.99
R4_END = ws(66) - 0.26
CAT4 = 880


def mom_x4(t):
    if t < ws(62):
        return lerp(-330, 190, seg(t, R3_END, ws(62), eout))
    if t < BOSS:
        return 190.0
    if t < FLEE:
        return lerp(190, 300, seg(t, BOSS + 0.3, FLEE, io))
    return lerp(300, 480, seg(t, FLEE, R4_END, lin))


def r4_mom(t):
    mx = mom_x4(t)
    vx = mx + 172
    grip = (vx + GRIP[0] * VAC_S, CG + GRIP[1] * VAC_S)
    moving = t < ws(62) or (BOSS + 0.3 < t < FLEE) or t >= FLEE
    pm = mom(x=mx, facing=1, expr='smile', hr=(grip[0] - 6, grip[1] + 2), hl=(grip[0] + 18, grip[1] - 2), hr_w=1,
             hl_w=1, walk=mx / 230.0, walk_amp=0.8 if moving else 0.0)
    if t >= FLEE + 1.4:
        pm.update(expr='confused', look=(0.6, -0.8))
    return pm, vx


def r4_cat(t):
    p = kitty(x=CAT4, y=0, s=1.0, dir=-1, ground=CG, **Q.stand(expr='normal', look=(-0.6, 0.1), facing=0.5))
    if t >= ws(62):
        p.update(expr='shock', ears=1.0, eye_pop=elastic(seg(t, ws(62), ws(62) + 0.4)) * 0.6)
    if t >= BOSS:
        p.update(Q.scared(expr='angry', mouth='hiss', look=(-0.6, 0)), x=CAT4, eye_pop=0.0)
        for ts in (ws(64) + 0.1, ws(65) + 0.05):
            if ts <= t < ts + 0.22:
                sw = math.sin(seg(t, ts, ts + 0.22) * math.pi)
                p.update(fn1=-14 + 95 * sw, fn2=-4 + 105 * sw, claws=1.0)
    return p


@shot(R3_END, FLEE)
def s_vacuum(c, t):
    cam = Cam([(R3_END, dict(zoom=1.02, cx=540, cy=1270)), (ws(62), dict(zoom=1.08, cx=560, cy=1280)),
               (BOSS, dict(zoom=1.1, cx=570, cy=1285)), (BOSS + 0.12, dict(zoom=1.32, cx=620, cy=1310), 'eout'),
               (FLEE, dict(zoom=1.36, cx=630, cy=1310))],
              [(BOSS, 14, 0.35), (ws(64) + 0.2, 8, 0.2), (ws(65) + 0.1, 10, 0.25)])
    cam.apply(c, t)
    PC.living_hq(c)
    PC.rug(c, 640, 1690)
    pm, vx = r4_mom(t)
    pc = r4_cat(t)
    soft(c, CAT4, CG + 2, 110)
    Q.cat(c, pc, t)
    soft(c, vx, CG + 4, 90)
    soft(c, pm['x'], CG + 6, 90)
    PC.vacuum(c, vx, CG, VAC_S, 1, True, t, seg(t, BOSS, BOSS + 0.3))
    jm = S.figure(c, pm, t)
    S.hands_on_top(c, pm, jm, 'lr')
    if t >= BOSS:
        for k in range(3):
            a = ((t - BOSS) * 2.2 + k / 3) % 1.0
            S.puff(c, vx + 110 + a * 60, CG - 30, 22, a, '#d9dde3', 4, k + 9)


def flee_state(t):
    k = t - FLEE
    if k < 0.16:
        u = k / 0.16
        return lerp(CAT4, 930, u), CG, 0.0, 'run'
    if k < 0.36:
        u = smooth((k - 0.16) / 0.2)
        return lerp(930, 960, u), lerp(CG, 980, u), lerp(0, -90, u), 'leap'
    if k < 0.62:
        u = eout((k - 0.36) / 0.26)
        return 960, lerp(980, 700, u), -90.0, 'run'
    return 960, 700, -90.0, 'cling'


@shot(FLEE, R4_END)
def s_flee(c, t):
    cam = Cam([(FLEE, dict(zoom=1.3, cx=660, cy=1250)), (FLEE + 0.55, dict(zoom=1.22, cx=700, cy=1060), 'io'),
               (R4_END, dict(zoom=1.25, cx=700, cy=1050))], [(FLEE, 16, 0.4)])
    cam.apply(c, t)
    PC.living_hq(c)
    PC.rug(c, 640, 1690)
    pm, vx = r4_mom(t)
    x, y, rot, mode = flee_state(t)
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    k = t - FLEE
    if mode == 'cling':
        sh = 4 * math.sin(t * 70)
        p = kitty(x=sh, y=0, s=1.0, dir=1, ground=0, pitch=0, arch=0.3, puff=1.0, expr='scream', mouth='hiss',
                  ears=1.0, claws=1.0, fn1=70, fn2=95, ff1=55, ff2=80, bn1=-60, bn2=-85, bf1=-45, bf2=-70,
                  tail_a=0, tail_curl=-10, tail_wave=6, sweat=1.0)
    else:
        pose = Q.leap(expr='panic') if mode == 'leap' else Q.scared(expr='panic')
        p = kitty(x=0, y=0, s=1.0, dir=1, ground=0, gait='run' if mode == 'run' else None, phase=k * 6, **pose)
        p['claws'] = 1.0
    Q.cat(c, p, t)
    c.restore()
    soft(c, vx, CG + 4, 90)
    PC.vacuum(c, vx, CG, VAC_S, 1, True, t, 1.0)
    jm = S.figure(c, pm, t)
    S.hands_on_top(c, pm, jm, 'lr')
    if t >= FLEE + 1.45:
        S.icon(c, '?', jm['head'][0] + 40, jm['head'][1] - 120, 0.6, t)


sfx(R3_END + 0.05, 'vacuum', -5)
sfx(BOSS, 'boss_sting', -1)
sfx(BOSS + 0.08, 'hiss', -3)
sfx(ws(64) + 0.12, 'swat', -6)
sfx(ws(65) + 0.07, 'swat', -6)
sfx(FLEE - 0.05, 'vroom', -2)
sfx(FLEE + 0.02, 'scramble', -4)
sfx(FLEE + 0.36, 'claw', -4)
sfx(FLEE + 0.7, 'meow_scared', -8)

# =============================================================================== RULE 5: 5 AM servants
SCREAM5 = ws(73) - 0.02
R5A_END = ws(74) - 0.12
X0_BLANKET = None


def blanket_y(x, x0):
    """Top of the blanket over a lying person at x (see kit.blanket_body: chest 78, legs 50)."""
    top = 1330
    pts = [(x0 - 10, top - 68), (x0 + 30, top - 78), (x0 + 110, top - 72), (x0 + 170, top - 54),
           (586 - 70, top - 50), (586 + 4, top + 12)]
    if x <= pts[0][0]:
        return pts[0][1]
    for (xa, ya), (xb, yb) in zip(pts, pts[1:]):
        if x <= xb:
            return lerp(ya, yb, (x - xa) / (xb - xa))
    return pts[-1][1]


@shot(R4_END, R5A_END)
def s_5am(c, t):
    cam = Cam([(R4_END, dict(zoom=1.75, cx=360, cy=1180)), (ws(70), dict(zoom=1.95, cx=320, cy=1190)),
               (SCREAM5, dict(zoom=2.0, cx=300, cy=1190)), (SCREAM5 + 0.1, dict(zoom=2.45, cx=270, cy=1200), 'eout'),
               (R5A_END, dict(zoom=2.5, cx=268, cy=1200))], [(SCREAM5, 18, 0.55)])
    cam.apply(c, t)
    E1.bedroom_set(c, 99.0, mirror=False)
    PC.wall_clock(c, 640, 760, 58, (5, 0), True)
    awake = t >= SCREAM5 + 0.12
    kw = dict(expr='sleep') if not awake else dict(expr='shock', eye_pop=elastic(seg(t, SCREAM5 + 0.12, SCREAM5 + 0.5)))
    pm, jm = E1.lying(c, t, MOM, **kw)
    x0 = max(jm['shl'][0], jm['shr'][0]) + 22
    walk_end = ws(69) + 0.2
    u = seg(t, R4_END + 0.1, walk_end, lin)
    cx = lerp(640, x0 + 105, u)
    gy = blanket_y(cx - 20, x0)
    p = kitty(x=cx, y=0, s=0.78, dir=-1, ground=gy, gait='walk' if 0 < u < 1 else None, phase=-cx / 110.0,
              **Q.stand(expr='normal', look=(-0.5, 0.1)))
    if u >= 1:
        p.update(Q.sit(expr='deadpan', look=(-0.7, 0.3), facing=0.6), ground=blanket_y(cx - 30, x0))
    if t >= SCREAM5:
        p.update(expr='scream', mouth='open', jaw=20, look=(-0.7, 0.2))
        p['head_tilt'] = 6 * math.sin(t * 50)
    Q.cat(c, p, t)
    if not awake:
        E1.zzz(c, 200, 1200, t)
    night(c, 0.38)
    if t >= SCREAM5:
        big_text(c, 'MEOW!!!', 300, 1140, 46, '#ffd23f', -8, seg(t, SCREAM5, SCREAM5 + 0.15))
        for k in range(3):
            r = 70 + ((t - SCREAM5) * 700 + k * 70) % 240
            c.drawCircle(cx - 70, gy - 140, r, stroke('#ffffff', 5, max(0.0, 0.55 * (1 - r / 310))))


sfx(R4_END + 0.15, 'paw_steps', -10)
sfx(SCREAM5, 'meow_loud', 0)
sfx(SCREAM5 + 0.14, 'gasp_wake', -6)

EAT = ws(75) + 0.25
R5_END = ws(76) - 0.3
BOWL5 = 520
BAG = (604, 1330, -118.0)


@shot(R5A_END, R5_END)
def s_feed(c, t):
    cam = Cam([(R5A_END, dict(zoom=1.55, cx=560, cy=1320)), (R5_END, dict(zoom=1.62, cx=540, cy=1330))])
    cam.apply(c, t)
    PC.living_hq(c, sunbeam=False)
    pour = seg(t, R5A_END, R5A_END + 0.2, io) * (1 - seg(t, ws(75) + 0.15, ws(75) + 0.4, io))
    ang = lerp(-20, BAG[2], pour)
    bx, by = BAG[0] + 40 * (1 - pour), BAG[1] + 30 * (1 - pour)
    h1 = bag_point(bx, by, ang, 0, 58)
    h2 = bag_point(bx, by, ang, 44, -40)
    pm = mom(x=716, expr='sleep', facing=-1, hr=h2, hl=h1, hr_w=1, hl_w=1)
    full = seg(t, R5A_END + 0.15, ws(75) + 0.1)
    PC.bowl(c, BOWL5, CG, 1.0, food=full)
    if t < EAT:
        p = kitty(x=BOWL5 - 160, y=0, s=0.95, dir=1, ground=CG, **Q.sit(expr='smug', look=(0.5, -0.6), facing=0.4))
    elif t < EAT + 0.35:
        p = kitty(x=BOWL5 - 95, y=0, s=0.95, dir=1, ground=CG, **Q.stand(expr='happy', pitch=-16, head_dy=44))
    else:
        u = seg(t, EAT + 0.35, R5_END, lin)
        x = lerp(BOWL5 - 95, 60, u)
        p = kitty(x=x, y=0, s=0.95, dir=-1, ground=CG, gait='walk', phase=-x / 150.0,
                  **Q.stand(expr='smug', tail_a=70, tail_curl=-60, facing=0.3))
    soft(c, p['x'], CG + 2, 100)
    Q.cat(c, p, t)
    soft(c, 716, CG + 6, 90)
    jm = S.figure(c, pm, t)
    food_bag(c, bx, by, ang, 1.0)
    S.hands_on_top(c, pm, jm, 'lr')
    if 0.6 < pour and t < ws(75) + 0.2:
        ox, oy = bag_point(bx, by, ang, 0, -72)
        for k in range(7):
            ff = ((t * 3.2 + k / 7.0) % 1.0)
            yy = oy + ff * (CG - 44 - oy)
            c.drawCircle(ox - 6 * ff + (k % 3) * 5, yy, 7, fill('#a0683f'))
    E1.zzz(c, jm['head'][0] + 20, jm['head'][1] - 80, t)
    c.drawRect(skia.Rect.MakeLTRB(-900, -900, 2000, 2800), fill('#1a2050', 0.16))
    if t >= EAT + 0.5:
        S.icon(c, '?', jm['head'][0] - 30, jm['head'][1] - 150, 0.55, t)


sfx(R5A_END + 0.1, 'pour', -4)
sfx(EAT, 'crunch', -2)
sfx(EAT + 0.45, 'paw_steps', -12)

# =========================================================================== RULE 6: the red dot
SHELF_X = 820
POUNCE = ws(82) - 0.05
UP = 47.92
SPLAT = 48.16
SLIDE0, SLIDE1 = 48.65, 49.30
R6_END = ws(90) - 0.3
CAT6 = 360


def dot_pos(t):
    if t < ws(78) - 0.05:
        return None
    if t < POUNCE:
        return 610 + 40 * math.sin(t * 3.1) + 14 * math.sin(t * 11), CG - 4
    if t < UP:
        u = seg(t, POUNCE, UP, lin)
        return 600 + 170 * math.sin(u * 11.0), CG - 4
    if t < SPLAT:
        u = seg(t, UP, SPLAT, io)
        return lerp(700, SHELF_X + 22, u), lerp(CG - 4, 1250, u)
    if t < ws(87):
        return SHELF_X + 22, 1250 + 20 * math.sin(t * 4)
    return None


def chase_x(t):
    u = seg(t, POUNCE, UP, lin)
    return 600 + 170 * math.sin(max(0.0, u * 11.0 - 0.6)) - 110


@shot(R5_END, R6_END)
def s_dot(c, t):
    cam = Cam([(R5_END, dict(zoom=1.42, cx=600, cy=1330)), (POUNCE, dict(zoom=1.5, cx=600, cy=1350)),
               (SPLAT, dict(zoom=1.55, cx=700, cy=1300), 'io'), (SLIDE1, dict(zoom=1.7, cx=700, cy=1400), 'io'),
               (R6_END, dict(zoom=1.85, cx=690, cy=1430))], [(SPLAT, 28, 0.5), (SLIDE1, 8, 0.2)])
    cam.apply(c, t)
    PC.living_hq(c)
    PC.rug(c, 520, 1690)
    soft(c, SHELF_X + 140, CG + 2, 170)
    bookcase(c, SHELF_X, CG)
    d = dot_pos(t)
    flat = None
    if t < POUNCE:
        wig = seg(t, ws(81), POUNCE - 0.05)
        p = kitty(x=CAT6, y=0, s=1.0, dir=1, ground=CG, **Q.crouch(expr='focus', look=(0.9, 0.7), facing=0.6))
        if t < ws(80):
            p.update(Q.stand(expr='normal', look=(0.8, 0.6)))
        p['x'] += 9 * math.sin(t * 40) * wig
        p['tail_wave'] = 30 * wig
        if t >= ws(81):
            p['expr'] = 'determined'
    elif t < UP:
        x = chase_x(t)
        dx = math.cos(max(0.0, seg(t, POUNCE, UP) * 11.0 - 0.6))
        p = kitty(x=x, y=0, s=1.0, dir=1 if dx >= 0 else -1, ground=CG, gait='run', phase=t * 5,
                  **Q.stand(expr='excited'))
    elif t < SPLAT:
        u = seg(t, UP, SPLAT)
        x0 = chase_x(UP)
        p = kitty(x=lerp(x0, SHELF_X - 92, u), y=lerp(CG - 112, 1215, u) - 60 * 4 * u * (1 - u), s=1.0, dir=1,
                  ground=None, **Q.leap(expr='excited'))
    elif t < SLIDE1:
        sl = eout(seg(t, SLIDE0, SLIDE1))
        p = kitty(x=SHELF_X - 92, y=lerp(1215, CG - 120, sl), s=1.0, dir=1, ground=None, expr='dead',
                  **{k: v for k, v in Q.leap().items() if k not in ('expr',)})
        flat = 0.42 + 0.1 * sl
    else:
        p = kitty(x=SHELF_X - 170, y=0, s=1.0, dir=-1, ground=CG, **Q.sit(expr='dizzy', facing=0.0))
    soft(c, p['x'], CG + 2, 100)
    if flat is not None:
        c.save()
        c.translate(SHELF_X, 0)
        c.scale(flat, 1.0)
        c.translate(-SHELF_X, 0)
        j = Q.cat(c, p, t)
        c.restore()
    else:
        j = Q.cat(c, p, t)
    if t >= SLIDE1:
        hx, hy = j['head']
        S.stars_ring(c, hx, hy - 70, 66, t)
        if ws(88) <= t < R6_END - 0.25:
            PC.laser(c, hx, hy - 30, t, 11)
    if d is not None:
        PC.laser(c, d[0], d[1], t)
    if SPLAT <= t < SPLAT + 0.3:
        S.burst(c, SHELF_X - 6, 1215, 140 * (1 - seg(t, SPLAT + 0.1, SPLAT + 0.3)), '#fff3a0', 12, 6)
    PC.fg_blur_plant(c, 80, 1900, 1.5, 12)


sfx(ws(78), 'ting', -14)
sfx(ws(81), 'wiggle', -8)
sfx(POUNCE, 'pounce', -4)
sfx(POUNCE + 0.1, 'scramble', -7)
sfx(UP, 'whoosh_up', -8)
sfx(SPLAT, 'splat', 0)
sfx(SLIDE0, 'slide_down', -4)
sfx(SLIDE1, 'thud_soft', -6)
sfx(SLIDE1 + 0.1, 'dizzy', -8)

# ========================================================================= RULE 7: the cucumber
FRIDGE_X = 700
BOWL7 = 262
CAT7 = 384
CUKE_X = 585
TIPTOE0, BEND0, PLACE, RISE = R6_END, 52.05, 52.42, 52.55
MOM7 = CUKE_X + 190
TURN = ws(93) - 0.12
LEAP7 = ws(93) + 0.1
FZ0, FZ1 = 53.52, 54.12
LAND7 = 0.55
FTOP = CG - 1000


def tau7(t):
    if t < FZ0:
        return t
    if t < FZ1:
        return FZ0
    return t - (FZ1 - FZ0)


FREEZES.append((FZ0, FZ1, '10 FEET?!', (560, 900)))


def mom7(t):
    if t < BEND0:
        u = seg(t, TIPTOE0, BEND0 - 0.05, io)
        mx = lerp(1240, MOM7, u)
        pm = mom(x=mx, expr='smug', facing=-1, walk=mx / 200.0, walk_amp=0.6 * (1 if u < 1 else 0))
        pm.update(hr=(mx - 60, 1330), hr_w=1)
        return pm
    if t < RISE + 0.35:
        b = seg(t, BEND0, PLACE, io) * (1 - seg(t, RISE, RISE + 0.35, io))
        pm = mom(x=MOM7, expr='smug', facing=-1, torso=-78 * b, ll1=-30 * b, ll2=16 * b, lr1=-24 * b, lr2=20 * b)
        tgt = (CUKE_X + 10, CG - 50)
        hold = (MOM7 - 60, 1330)
        if t < PLACE:
            pm.update(hr=(lerp(hold[0], tgt[0], b), lerp(hold[1], tgt[1], b)), hr_w=1)
        else:
            pm.update(hr=tgt, hr_w=1.0 - seg(t, RISE, RISE + 0.2))
        return pm
    u = seg(t, RISE + 0.35, RISE + 0.75, io)
    mx = lerp(MOM7, MOM7 + 110, u)
    pm = mom(x=mx, expr='grin', facing=-1, walk=mx / 200.0, walk_amp=0.5 * (1 if u < 1 else 0))
    ph = (mx - 120, 1200)
    pm.update(hr=ph, hl=(ph[0] + 26, ph[1] + 10), hr_w=1, hl_w=1)
    if t >= LEAP7 + 0.2:
        pm.update(expr='happy', tremble=0.0)
    return pm, ph


def cuke7(t, jm):
    """Cucumber centre on the floor or in Mom's hand."""
    if t < PLACE:
        hx, hy = jm['handr']
        return hx - 10, hy + 50, -10 * (1 - seg(t, BEND0, PLACE))
    return CUKE_X, CG, 0.0


@shot(R6_END, RAPID0)
def s_cucumber(c, t):
    tt = tau7(t)
    cam = Cam([(R6_END, dict(zoom=1.5, cx=520, cy=1330)), (TURN, dict(zoom=1.58, cx=500, cy=1350)),
               (LEAP7, dict(zoom=1.6, cx=500, cy=1350)), (FZ0, dict(zoom=0.85, cx=600, cy=675), 'eout'),
               (LEAP7 + LAND7, dict(zoom=1.2, cx=640, cy=640), 'io'), (54.75, dict(zoom=1.25, cx=640, cy=600)),
               (55.25, dict(zoom=1.42, cx=640, cy=1250), 'io'), (RAPID0, dict(zoom=1.46, cx=640, cy=1260))],
              [(LEAP7, 18, 0.4), (LEAP7 + LAND7, 14, 0.3)])
    cam.apply(c, tt)
    PC.living_hq(c)
    soft(c, FRIDGE_X + 150, CG + 2, 170)
    fridge(c, FRIDGE_X, CG)
    PC.bowl(c, BOWL7, CG, 1.0, food=0.7)
    # Mom
    res = mom7(tt)
    pm, phone_at = (res if isinstance(res, tuple) else (res, None))
    jm = S.solve(pm)
    cx, cy, ca = cuke7(tt, jm)
    # cat
    if tt < TURN:
        p = kitty(x=CAT7, y=0, s=1.0, dir=-1, ground=CG, **Q.stand(expr='happy', pitch=-15, head_dy=44, facing=0.4))
        p['head_dy'] = 44 + 5 * math.sin(tt * 22)
    elif tt < LEAP7:
        p = kitty(x=CAT7, y=0, s=1.0, dir=1, ground=CG, **Q.stand(expr='shock', look=(0.9, 0.7)))
        p['eye_pop'] = elastic(seg(tt, TURN, LEAP7))
    else:
        u = seg(tt, LEAP7, LEAP7 + LAND7)
        x = lerp(CAT7, FRIDGE_X + 150, u)
        y = lerp(CG - 112, FTOP - 112, eout(u)) - 120 * math.sin(u * math.pi)
        if u < 1:
            p = kitty(x=x, y=y, s=1.0, dir=1, ground=None, **Q.scared(expr='scream', claws=1.0))
            p.update(fn1=40, fn2=60, ff1=30, ff2=50, bn1=-30, bn2=-20, bf1=-40, bf2=-30)
        else:
            sh = 3 * math.sin(tt * 60)
            p = kitty(x=FRIDGE_X + 150 + sh, y=0, s=1.0, dir=-1, ground=FTOP, **Q.scared(expr='scream', claws=1.0))
            p['sweat'] = 1.0
    if tt < LEAP7:
        soft(c, p['x'], CG + 2, 100)
    j = Q.cat(c, p, tt)
    PC.cucumber(c, cx, cy, 1.0, ca)
    soft(c, pm['x'], CG + 6, 90)
    jm = S.figure(c, pm, tt)
    if phone_at is not None:
        K.phone(c, jm['handr'][0] + 6, jm['handr'][1] - 30, -8, 0.85)
    S.hands_on_top(c, pm, jm, 'lr')
    if TURN <= tt < LEAP7 + 0.1:
        S.icon(c, '!', j['head'][0], j['head'][1] - 120, 0.8, tt)
    if LEAP7 <= tt < LEAP7 + 0.4:
        S.speed_lines(c, p['x'] - 30, p['y'] + 260, p['x'] - 30, p['y'] + 90, 4, 90)
    if tt >= 54.75:
        big_text(c, '...', cx, CG - 140, 64, '#ffffff', 0, seg(tt, 54.75, 54.9))


sfx(TIPTOE0 + 0.05, 'sneak', -6)
sfx(PLACE, 'thud_soft', -14)
sfx(TURN, 'gasp_ding', -4)
sfx(LEAP7, 'yowl', -1)
sfx(LEAP7 + 0.02, 'boing', -8)
sfx(FZ1 + LAND7 - (53.52 - LEAP7), 'claw', -6)
