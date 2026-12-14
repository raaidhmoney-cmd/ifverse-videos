"""IF I WERE A BABY - every shot keyed to the narration's word times (same engine and look as the Girl video)."""
import json
import math
import sys

sys.path.insert(0, '/home/claude/stick')
sys.path.insert(0, '/home/claude/stick/boy')
sys.path.insert(0, '/home/claude/stick/baby')
import skia  # noqa: E402

import baby_kit as BB  # noqa: E402
import boy_kit as BK  # noqa: E402
import ep as E1  # noqa: E402
import ep2 as E2  # noqa: E402
import kit as K  # noqa: E402
import stick as S  # noqa: E402
from stick import Cam, back, clamp, eout, fill, figure, io, lerp, qin, seg, stroke  # noqa: E402

WD = json.load(open('/home/claude/stick/baby/vo/words_final.json'))
META = json.load(open('/home/claude/stick/baby/vo/meta.json'))
TOTAL = META['total']
FREEZE0, FREEZE1 = META['freeze0'], META['freeze1']
END0 = META['end0']


def ws(i):
    return WD[i]['s']


def we(i):
    return WD[i]['e']


SHOTS = []
EVENTS = []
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
shadow = E1.shadow
G2 = E1.G2                       # 1600: where grown-ups stand
BOY_PJ = E1.BOY_PJ
MOM = dict(E1.MOM)
DAD = dict(hair='boy', hair_col='#3b2a20', top='#f4f4f4', pants='#3f5a8a')
AUNT1 = dict(hair='bun', hair_col='#6b3e26', dress='#8e5cf0')
AUNT2 = dict(hair='pony', hair_col='#d08a3c', dress='#ff9f43')
AUNT3 = dict(hair='girl', hair_col='#2b2b33', dress='#ff6fa8')
LIE_HEAD = E1.LIE_HEAD
BS = 0.85                        # the baby's scale
BR = 50 * BS                     # his head radius
HEAD_UP = 40 * BS + BR * 0.92    # body centre -> head centre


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


def pop_text(c, txt, x, y, size, u, col='#ffd23f', rot=-8):
    if u <= 0:
        return
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    sc = back(clamp(u))
    c.scale(sc, sc)
    S.text(c, txt, 0, 0, size, col, outline=size * 0.18)
    c.restore()


def hold(c, p, t, at, bkw):
    """A grown-up holding the baby (body centre `at`) in front of them: figure, baby, then their hands on top."""
    bx, by = at
    tilt = bkw.get('tilt', 0.0)
    a = math.radians(tilt)
    sides = []
    for sd in (-1, 1):
        lx, ly = sd * 36 * BS, -4 * BS
        sides.append((bx + lx * math.cos(a) - ly * math.sin(a), by + lx * math.sin(a) + ly * math.cos(a)))
    p = dict(p)
    p.update(hl=sides[0], hr=sides[1], hl_w=1, hr_w=1)
    j = figure(c, p, t)
    b = BB.baby(c, bx, by, BS, t, **bkw)
    S.hands_on_top(c, p, j, 'lr')
    return j, b


def chest_of(p, dx=0.0, dy=110.0):
    """Where a grown-up holds the baby: in front of the chest."""
    j = J(p)
    return j['sh'][0] + dx, j['sh'][1] + dy


def phone_up(p, side, u):
    """Raise one hand in front of the face, as if filming. Returns p (changed)."""
    if u <= 0:
        return p
    j = J(p)
    sg = -1 if side == 'l' else 1
    rest = j['hand' + side]
    tgt = (j['head'][0] + sg * 62 * p['s'], j['head'][1] + 52 * p['s'])
    p['h' + side] = (lerp(rest[0], tgt[0], u), lerp(rest[1], tgt[1], u))
    p['h' + side + '_w'] = 1.0
    return p


def draw_phone(c, j, side, s, t, u, rec=True):
    if u > 0.35:
        sg = -1 if side == 'l' else 1
        hx, hy = j['hand' + side]
        BB.rec_phone(c, hx + sg * 2, hy - 30 * s, 0.85 * s, sg * 8, rec=rec, t=t)


def clap(p, k, depth=40.0):
    """Both hands meet in front of the chest; k = time since the claps started."""
    j = J(p)
    f = 1 if p.get('facing', 0) >= 0 else -1
    cx, cy = j['sh'][0] + f * depth * 0.6, j['sh'][1] + 46
    gap = 6 + 22 * abs(math.sin(k * 15))
    p.update(hl=(cx - gap, cy), hr=(cx + gap, cy), hl_w=1, hr_w=1, arms_front=True)
    return p


def cheer(p, k, jump=46.0):
    """Arms up, hopping (Dad when he hears 'Dada')."""
    h = jump * abs(math.sin(k * 8.5))
    p.update(al1=-150, al2=-168 + 12 * math.sin(k * 17), ar1=150, ar2=168 - 12 * math.sin(k * 17),
             ll1=-14, ll2=4, lr1=14, lr2=-4, ground=G2 - h, expr='excited')
    return p


def faint_pose(x, u, lean=0.0, **kw):
    """Mom fainting backwards exactly like in the Girl video: pivot on the feet, rot 88 * u (falls to the right)."""
    p = P(x=x, y=0, s=1.0, ground=None, facing=-1, pivot='feet', rot=88 * u, torso=lean * (1 - u),
          al1=-17, al2=-9, ar1=17, ar2=9, **MOM)
    p.update(kw)
    j0 = J(dict(p, rot=0, pivot='hip', y=0))
    p['y'] = G2 - max(j0['ftl'][1], j0['ftr'][1]) - 6
    return p


def bedroom(c, t, mirror=True):
    return E1.bedroom_set(c, t, mirror=mirror)


# ===================================================================================== 1. the change (0.0 s)
T1 = ws(9) - 0.1
SPARK1 = 0.5
POOF = 0.5
REVEAL = POOF + 0.3
GASP = ws(5) - 0.05
BABY_ON_BED = (330, 1262)


def baby_in_pj(c, t, **kw):
    x, y = BABY_ON_BED
    BB.giant_pj(c, x, y + 24, 0.58)
    b = BB.baby(c, x, y, BS, t, legs='none', **kw)
    BB.giant_pj_front(c, x, y + 8, 0.58)
    return b


def flat_blanket(c, u=1.0):
    K.blanket_body(c, 175, 586, 1330, '#7fa8ff', chest=lerp(40, 18, u), legs=lerp(30, 12, u), feet=False)


@shot(0.0, T1)
def s_change(c, t):
    cam = Cam([(0, dict(zoom=1.95, cx=330, cy=1225)), (T1, dict(zoom=2.15, cx=326, cy=1212))], [(POOF + 0.1, 10, 0.3)])
    cam.apply(c, t)
    bedroom(c, t, mirror=False)
    if t < REVEAL:
        shrink = seg(t, 0.0, REVEAL, io)
        E1.lying(c, t, BOY_PJ, s=0.95 - 0.14 * shrink, expr='sleep', head=4 * math.sin(t * 5))
        E1.zzz(c, LIE_HEAD[0] + 40, LIE_HEAD[1] - 70, t, max(0.0, 1 - t / 0.5))
    else:
        flat_blanket(c, seg(t, REVEAL, REVEAL + 0.25, eout))
        if t < GASP:
            kw = dict(expr='blank', look=(0.3, -0.3), hands='down')
        else:
            kw = dict(expr='gasp', hands='up', look=(0.0, -0.1))
        baby_in_pj(c, t, **kw)
        if t >= GASP:
            S.icon(c, '!', BABY_ON_BED[0] + 80, BABY_ON_BED[1] - 165, 0.75, t)
    if t < SPARK1 + 0.15:
        for k in range(7):
            a = t * 9 + k * 0.9
            S.sparkle(c, LIE_HEAD[0] + 130 + math.cos(a) * 195, LIE_HEAD[1] + 10 + math.sin(a) * 85,
                      15 + 6 * math.sin(t * 20 + k), '#ffe36b')
    E1.poof(c, LIE_HEAD[0] + 150, LIE_HEAD[1] + 10, 230, seg(t, POOF, POOF + 0.55))
    if t >= ws(6) - 0.05:
        label(c, 'AGE: 11 MONTHS', 330, 1452, 34, '#ffffff', '#141418', -3, seg(t, ws(6) - 0.05, ws(6) + 0.15, back))


sfx(0.0, 'sparkle', -8)
sfx(0.05, 'snore', -12)
sfx(POOF + 0.02, 'poof', -4)
sfx(GASP, 'gasp_ding', -6)
sfx(ws(6) - 0.05, 'pop', -12)


# ===================================================================================== 2/8. the big moment (shared staging)
RUG_X = 430
BABY_RUG = (380, 1560)
MOMX = 545
DADX = 140
BACK = [(770, AUNT1, 'l'), (935, AUNT3, 'l')]


def moment(c, t, phones=1.0, lean=1.0, fall=0.0, mom_kw=None, baby_kw=None, dad=None, aunt_expr='excited',
           aunt_hands=0.0, bubbles=(), mom_dy=0.0, mom_phone=None, mom_has_phone=None):
    """The family on the rug around the baby. dad: None (he is filming us), ('film', u) or ('cheer', k)."""
    E2.living_set(c, plant=True)
    BB.rug(c, RUG_X, G2)
    for ax, st, side in BACK:
        pa = P(x=ax, y=0, s=0.84, ground=1572, facing=0.35 if side == 'r' else -0.35, expr=aunt_expr, **st)
        if aunt_hands > 0:
            ja = J(pa)
            pa.update(hl=(ja['head'][0] - 46, ja['head'][1] + 34), hr=(ja['head'][0] + 46, ja['head'][1] + 34),
                      hl_w=aunt_hands, hr_w=aunt_hands, arms_front=True)
        else:
            phone_up(pa, side, phones)
        ja = figure(c, pa, t)
        if aunt_hands <= 0:
            draw_phone(c, ja, side, 0.84, t, phones)
    if dad is not None:
        pd = P(x=DADX, y=0, s=1.0, ground=G2, facing=0.5, expr='excited', **DAD)
        if dad[0] == 'film':
            phone_up(pd, 'r', dad[1])
        else:
            cheer(pd, dad[1])
        shadow(c, DADX, G2, 120)
        jd = figure(c, pd, t)
        if dad[0] == 'film':
            draw_phone(c, jd, 'r', 1.0, t, dad[1])
    bkw = dict(expr='normal', hands='down', look=(0.6, -0.4))
    bkw.update(baby_kw or {})
    bx = BABY_RUG[0] + bkw.pop('dx', 0.0)
    BB.baby(c, bx, BABY_RUG[1], BS, t, **bkw)
    mk = dict(expr='love')
    mk.update(mom_kw or {})
    pm = faint_pose(MOMX, fall, lean=-32 * lean, **mk)
    pm['y'] -= mom_dy
    mp = phones if mom_phone is None else mom_phone
    if fall < 0.5:
        phone_up(pm, 'l', mp * (1 - 2 * fall))
    shadow(c, MOMX + 200 * fall, G2, 120 + 120 * fall)
    jm = figure(c, pm, t)
    if fall < 0.35:
        has = mp > 0.35 if mom_has_phone is None else mom_has_phone
        draw_phone(c, jm, 'l', 1.0, t, 1.0 if has else 0.0)
    for txt, x, y, size, u, tail, col in bubbles:
        BB.bubble(c, txt, x, y, size, u, tail=tail, col=col)
    return jm


T2 = ws(18) - 0.12
FF_TRY = ws(11) - 0.05
FF_SAY = ws(13) - 0.05
FF_TALK = ws(15) - 0.1
FF_POP = ws(16) - 0.15
FF_FALL = ws(16) - 0.02
FF_LAND = FF_FALL + 0.3
REWIND0 = T2 - 0.45


def rec_ui(c, t):
    """Phone-camera overlay in screen space: frame corners, REC dot, timer."""
    w, h = S.W, S.H
    m = 70
    for (x, y, sx, sy) in ((m, 300, 1, 1), (w - m, 300, -1, 1), (m, h - 300, 1, -1), (w - m, h - 300, -1, -1)):
        c.drawLine(x, y, x + sx * 90, y, stroke('#ffffff', 9))
        c.drawLine(x, y, x, y + sy * 90, stroke('#ffffff', 9))
    if (t * 2) % 1.0 < 0.65:
        c.drawCircle(m + 30, 380, 17, fill('#ff2d55'))
    S.text(c, 'REC', m + 66, 394, 44, '#ffffff', outline=7, align='left')
    S.text(c, '00:0%d' % (4 + int(t - T1)), w - m - 10, 394, 40, '#ffffff', outline=7, align='right')


@shot(T1, T2)
def s_flash(c, t):
    cam = Cam([(T1, dict(zoom=1.42, cx=500, cy=1335)), (FF_SAY, dict(zoom=1.5, cx=500, cy=1350), 'io'),
               (FF_FALL, dict(zoom=1.55, cx=505, cy=1355)), (FF_LAND + 0.15, dict(zoom=1.25, cx=720, cy=1420, rot=-9), 'eout'),
               (T2, dict(zoom=1.2, cx=740, cy=1440, rot=-14))], [(FF_LAND, 22, 0.45)])
    c.save()
    cam.apply(c, t)
    fall = seg(t, FF_FALL, FF_LAND, qin)
    mk = dict(expr='love')
    if t >= FF_POP:
        mk = dict(expr='shock', eye_pop=0.8 * seg(t, FF_POP, FF_POP + 0.1))
    if fall >= 1:
        k = t - FF_LAND
        mk = dict(expr='dead')
        mk['y_bounce'] = 14 * abs(math.sin(k * 16)) * math.exp(-k * 8)
    yb = mk.pop('y_bounce', 0.0)
    if t < FF_TRY:
        bk = dict(expr='normal', look=(0.7, -0.5))
    elif t < FF_TALK:
        bk = dict(expr='strain', sweat=1.0, dx=3 * math.sin(t * 60))
    else:
        bk = dict(expr='happy', blush=0.9, look=(0.6, -0.4))
    bub = []
    if FF_SAY <= t < FF_POP + 0.1:
        bub.append(('Say Mama!', MOMX - 120, 1120, 40, seg(t, FF_SAY, FF_SAY + 0.15), 1, '#ffffff'))
    jm = moment(c, t, phones=1.0, lean=1.0 - 0.6 * seg(t, FF_POP, FF_FALL), fall=fall, mom_kw=mk, baby_kw=bk,
                dad=None, aunt_expr='excited' if t < FF_POP else 'shock', bubbles=bub, mom_dy=yb)
    if fall >= 1:
        S.stars_ring(c, jm['head'][0], jm['head'][1] - 75, 60, t, 3, 16)
    c.restore()
    rec_ui(c, t)


sfx(T1 + 0.03, 'phone_blip', -6)
sfx(FF_TRY, 'strain', -10)
sfx(FF_SAY, 'pop', -12)
sfx(FF_POP, 'gasp_ding', -8)
sfx(FF_FALL, 'faint_whistle', -6)
sfx(FF_LAND, 'thud', -2)
IMPACTS.append(FF_LAND)


# ===================================================================================== 3. tiny hands, the scream
T3 = ws(31) - 0.12
SEE = ws(20) - 0.1
TINY = ws(22) - 0.05
SCREAM = ws(25) - 0.05
CRY = ws(30) - 0.05


@shot(T2, T3)
def s_hands(c, t):
    cam = Cam([(T2, dict(zoom=2.15, cx=330, cy=1215)), (TINY, dict(zoom=2.55, cx=330, cy=1185), 'io'),
               (SCREAM, dict(zoom=2.6, cx=330, cy=1185)), (SCREAM + 0.12, dict(zoom=2.25, cx=332, cy=1205), 'eout'),
               (CRY, dict(zoom=2.3, cx=332, cy=1200)), (CRY + 0.1, dict(zoom=2.05, cx=335, cy=1215), 'eout'),
               (T3, dict(zoom=2.0, cx=340, cy=1220))],
              [(SCREAM, 8, 0.4), (CRY, 18, 0.7)])
    cam.apply(c, t)
    bedroom(c, t, mirror=False)
    flat_blanket(c)
    x, y = BABY_ON_BED
    hy = y - HEAD_UP
    if t < SEE:
        kw = dict(expr='confused', look=(0.0, 0.3), hands='down')
    elif t < SCREAM:
        u = seg(t, SEE, SEE + 0.3, io)
        wig = 5 * math.sin(t * 26) * u
        hl = (lerp(x - 44 * BS, x - 84 * BS, u) + wig, lerp(y + 18 * BS, hy + BR * 0.75, u) - wig)
        hr = (lerp(x + 44 * BS, x + 84 * BS, u) - wig, lerp(y + 18 * BS, hy + BR * 0.8, u) + wig)
        side = -0.9 if (t - SEE) % 0.9 < 0.45 else 0.9
        kw = dict(expr='confused', look=(side * u, 0.45), hands=(hl, hr))
        if t >= TINY:
            kw.update(expr='shock', look=(side, 0.45))
    elif t < CRY:
        inflate = seg(t, SCREAM, SCREAM + 0.25, eout)
        kw = dict(expr='scream', jaw=6 * inflate + 2 * math.sin(t * 30), hands='up', eye_pop=0.8 * inflate)
    else:
        kw = dict(expr='cry', jaw=8 + 3 * math.sin(t * 24), hands='up', tears=1.0)
    baby_in_pj(c, t, **kw)
    if TINY <= t < SCREAM:
        label(c, 'TINY.', x + 140, hy - 40, 34, '#ffffff', '#ff2d55', 6, seg(t, TINY, TINY + 0.18, back))
    if t >= SCREAM:
        k = t - SCREAM
        for i in range(3):
            r = 70 + ((k * 300 + i * 60) % 180)
            a = max(0.0, 1 - r / 250) * (1.0 if t >= CRY else 0.5)
            for sd in (-1, 1):
                c.drawArc(skia.Rect.MakeXYWH(x - r, hy - r, 2 * r, 2 * r), (-60 if sd > 0 else -120) - 25, 50,
                          False, stroke('#ffffff', 7, a))


sfx(REWIND0, 'rewind', -4)
sfx(SEE, 'boing', -14)
sfx(TINY, 'gasp_ding', -8)
sfx(SCREAM, 'jaw_drop', -10)
IMPACTS.append(CRY)


# ===================================================================================== 4. Mom: "Who's a cutie?"
T4 = ws(40) - 0.12
RUN0 = T3
ARRIVE = ws(33) - 0.15
LIFT0, LIFT1 = ws(33) - 0.05, ws(34) - 0.02
CALM = LIFT1 + 0.25
MOMX4 = 560


@shot(T3, T4)
def s_mom(c, t):
    cam = Cam([(T3, dict(zoom=1.45, cx=560, cy=1245)), (ARRIVE, dict(zoom=1.5, cx=500, cy=1240), 'io'),
               (LIFT1 + 0.2, dict(zoom=1.85, cx=520, cy=1185), 'io'), (T4, dict(zoom=1.92, cx=520, cy=1180))])
    cam.apply(c, t)
    bedroom(c, t, mirror=True)
    flat_blanket(c)
    run = seg(t, RUN0, ARRIVE, eout)
    mx = lerp(1300, MOMX4, run)
    lean = seg(t, ARRIVE - 0.1, LIFT0, io) * (1 - seg(t, LIFT0 + 0.1, LIFT1 + 0.1, io))
    pm = P(x=mx, y=0, s=1.0, ground=G2, facing=-1, torso=-34 * lean, expr='love', **MOM)
    if run < 1:
        pm.update(walk=(t - RUN0) * 3.4, run_amp=1.0 - run * 0.8)
    lift = seg(t, LIFT0, LIFT1, io)
    sway = 10 * math.sin((t - LIFT1) * 5) * seg(t, LIFT1, LIFT1 + 0.3)
    held = chest_of(dict(pm, torso=0), dx=-50, dy=112)
    at = (lerp(BABY_ON_BED[0], held[0] + sway, lift), lerp(BABY_ON_BED[1], held[1], lift) - 60 * math.sin(math.pi * lift))
    crying = t < CALM
    bkw = dict(legs='dangle' if lift > 0.4 else 'none', expr='cry' if crying else 'deadpan',
               jaw=8 if crying else 0.0, tears=1.0 if crying else max(0.0, 1 - (t - CALM) * 2.5),
               hands='up' if crying else 'down', look=(0.0, 0.0) if crying else (0.75, -0.2), tilt=sway * 0.6)
    shadow(c, mx, G2, 120)
    if lift <= 0:
        figure(c, pm, t)
        BB.giant_pj(c, BABY_ON_BED[0], BABY_ON_BED[1] + 24, 0.58)
        bk = dict(bkw)
        bk.pop('legs')
        BB.baby(c, BABY_ON_BED[0], BABY_ON_BED[1], BS, t, legs='none', **bk)
        BB.giant_pj_front(c, BABY_ON_BED[0], BABY_ON_BED[1] + 8, 0.58)
    else:
        BB.giant_pj(c, BABY_ON_BED[0], BABY_ON_BED[1] + 24, 0.58)
        BB.giant_pj_front(c, BABY_ON_BED[0], BABY_ON_BED[1] + 8, 0.58)
        hold(c, pm, t, at, bkw)
    jm = J(pm)
    if t >= ws(34) - 0.05:
        for k in range(3):
            u = ((t - ws(34)) * 0.9 + k / 3) % 1.0
            S.heart(c, mx + 95 + k * 45, jm['head'][1] + 60 - u * 150, 16 + 4 * math.sin(u * 6), '#ff3d6e', 4)
        txt = "Who's a cutie?" if t < ws(37) - 0.05 else "You're a cutie!"
        t0 = ws(34) - 0.05 if t < ws(37) - 0.05 else ws(37) - 0.05
        BB.bubble(c, txt, mx - 10, jm['head'][1] - 135, 42, seg(t, t0, t0 + 0.15), tail=0)
    if t >= ws(37) + 0.2:
        S.icon(c, 'vein', at[0] + 46, at[1] - HEAD_UP - 40, 0.9, t)


sfx(RUN0 + 0.05, 'heel_steps', -10)
sfx(LIFT0, 'swish', -8)
sfx(ws(34) - 0.05, 'aww', -10)
sfx(ws(37) - 0.05, 'pop', -12)


# ===================================================================================== 5. breakfast: airplane peas, the burp
T5 = ws(54) - 0.12
HC_X = 540
PLANE0 = ws(45) - 0.1
INMOUTH = ws(47) - 0.12
BURP = we(48) - 0.02
CLAP = ws(49) - 0.08
HUH = ws(51) - 0.05
MOMX5, DADX5 = 830, 250


@shot(T4, T5)
def s_breakfast(c, t):
    cam = Cam([(T4, dict(zoom=1.3, cx=540, cy=1240)), (ws(42), dict(zoom=1.55, cx=570, cy=1170), 'io'),
               (PLANE0, dict(zoom=1.75, cx=610, cy=1110)), (INMOUTH, dict(zoom=1.85, cx=590, cy=1090), 'io'),
               (BURP + 0.05, dict(zoom=1.9, cx=545, cy=1110), 'eout'), (CLAP, dict(zoom=1.85, cx=545, cy=1110)),
               (CLAP + 0.2, dict(zoom=1.25, cx=540, cy=1230), 'eout'), (HUH, dict(zoom=1.3, cx=540, cy=1220)),
               (HUH + 0.15, dict(zoom=1.7, cx=545, cy=1120), 'eout'), (T5, dict(zoom=1.72, cx=545, cy=1118))],
              [(BURP, 10, 0.35)])
    cam.apply(c, t)
    E2.living_set(c, plant=True)
    # Dad at the table on the left
    pd = P(x=DADX5, y=0, s=1.0, ground=G2, facing=0.5, expr='smile', **DAD)
    if t >= CLAP:
        clap(pd, t - CLAP)
        pd['expr'] = 'excited'
    elif t >= BURP:
        pd['expr'] = 'shock'
    shadow(c, DADX5, G2, 120)
    figure(c, pd, t)
    seat = BB.high_chair(c, HC_X, G2, 1.0)
    bx, by = HC_X, seat - 34
    hy = by - HEAD_UP
    if t < ws(42):
        bk = dict(expr='normal', look=(0.7, 0.2))
    elif t < PLANE0:
        bk = dict(expr='deadpan', look=(0.5, 0.6))
    elif t < INMOUTH:
        bk = dict(expr='confused', look=(0.8 * math.sin((t - PLANE0) * 4.0), -0.3 * math.cos((t - PLANE0) * 8.0)))
    elif t < BURP:
        bk = dict(expr='deadpan', jaw=3, look=(0.0, 0.0))
    elif t < BURP + 0.45:
        bk = dict(expr='scream', jaw=4 * (1 - seg(t, BURP + 0.2, BURP + 0.45)), look=(0.0, 0.0))
    elif t < HUH:
        bk = dict(expr='happy', blush=1.0)
    else:
        bk = dict(expr='confused', look=(-0.6, -0.3))
    BB.baby(c, bx, by, BS, t, legs='none', hands='down', **bk)
    tray = BB.high_chair_tray(c, HC_X, G2, 1.0)
    BB.bowl(c, HC_X - 70, tray - 4, 0.8)
    # Mom with the airplane spoon
    pm = P(x=MOMX5, y=0, s=1.0, ground=G2, facing=-1, expr='excited', **MOM)
    if t < CLAP:
        k = t - T4
        if t < PLANE0:
            sx, sy = 700 + 10 * math.sin(k * 3), 1205
            ang = 6
        else:
            kk = t - PLANE0
            sx = bx + 150 + 80 * math.sin(kk * 4.2)
            sy = hy + 10 + 45 * math.sin(kk * 8.4)
            ang = 24 * math.cos(kk * 8.4)
            u = seg(t, INMOUTH - 0.35, INMOUTH, io)
            sx, sy, ang = lerp(sx, bx + 34, u), lerp(sy, hy + BR * 0.4, u), lerp(ang, 0, u)
            if t >= INMOUTH:
                back_u = seg(t, INMOUTH + 0.15, INMOUTH + 0.4, io)
                sx, sy = lerp(bx + 34, 690, back_u), lerp(hy + BR * 0.4, 1210, back_u)
        pm.update(hl=(sx + 98, sy + 6), hl_w=1)
        if t >= BURP:
            pm['expr'] = 'shock'
        shadow(c, MOMX5, G2, 120)
        figure(c, pm, t)
        BB.spoon(c, sx, sy, ang, 0.9, peas=t < INMOUTH + 0.05)
        if PLANE0 <= t < INMOUTH:
            kk = t - PLANE0
            S.speed_lines(c, sx + 140, sy - 10, sx + 290, sy + 10 * math.cos(kk * 8.4), 3, 46, '#8f97a3', 0.7, 5)
            pop_text(c, 'NYOOM~', bx + 200, hy - 95, 40, seg(t, PLANE0, PLANE0 + 0.15), '#ffffff', -6)
    else:
        clap(pm, t - CLAP + 0.03)
        shadow(c, MOMX5, G2, 120)
        figure(c, pm, t)
        BB.confetti(c, 120, 980, 760, t, CLAP, 46)
    if BURP <= t < HUH + 0.2:
        BB.bubble(c, 'BURP!', bx - 130, hy - 110, 40, seg(t, BURP, BURP + 0.15), tail=1, col='#d9f99d')
    if t >= HUH:
        S.icon(c, '?!', bx + 110, hy - 120, 0.6, t)


sfx(T4 + 0.25, 'ding', -12)
sfx(PLANE0, 'airplane', -6)
sfx(INMOUTH - 0.02, 'slurp', -10)
sfx(BURP, 'baby_burp', 3)
sfx(CLAP, 'applause', -5)
sfx(CLAP + 0.02, 'party_pop', -8)
sfx(HUH, 'boing', -12)
IMPACTS.append(BURP)


# ===================================================================================== 6. the bath: five ducks staring
T6 = ws(65) - 0.12
TUB_X = 540
DUCKS0 = ws(58) - 0.05
STARE = ws(61) - 0.08
DUCKS = [(332, -1), (390, -1), (446, -1), (636, 1), (694, 1)]


@shot(T5, T6)
def s_bath(c, t):
    cam = Cam([(T5, dict(zoom=2.05, cx=540, cy=1040)), (DUCKS0, dict(zoom=2.2, cx=540, cy=1020), 'io'),
               (STARE, dict(zoom=2.25, cx=540, cy=1015)), (STARE + 0.5, dict(zoom=2.6, cx=540, cy=995), 'io'),
               (T6, dict(zoom=2.65, cx=540, cy=992))])
    cam.apply(c, t)
    BK.bathroom(c, t)
    water = BB.sink_back(c, TUB_X, G2)
    by = water - 18
    if t < DUCKS0:
        bk = dict(expr='happy', hands='up', look=(0.0, 0.0))
    elif t < STARE:
        bk = dict(expr='normal', hands='down', look=(-0.6, 0.3))
    else:
        side = -0.85 if ((t - STARE) * 1.4) % 2 < 1 else 0.85
        bk = dict(expr='deadpan', hands='down', look=(side, 0.2), sweat=seg(t, STARE + 0.4, STARE + 0.7))
    BB.baby(c, TUB_X, by, BS, t, legs='none', **bk)
    BB.sink_front(c, TUB_X, G2, foam=1.0, t=t)
    for i, (dx, side) in enumerate(DUCKS):
        t0 = DUCKS0 + i * 0.1
        if t < t0:
            continue
        sc = 0.62 * back(seg(t, t0, t0 + 0.15))
        turn = seg(t, STARE + i * 0.07, STARE + i * 0.07 + 0.1)
        look = side if turn < 0.5 else -side
        BB.rubber_duck(c, dx, water - 30 + 5 * math.sin(t * 3 + i), sc, look, judge=turn)
    if t < T5 + 0.45:
        k = (t - T5) / 0.45
        for i in range(9):
            a = math.radians(-160 + i * 18)
            d = 60 + 220 * k
            px, py = TUB_X + math.cos(a) * d, water - 20 + math.sin(a) * d + 380 * k * k
            c.drawCircle(px, py, 11 * (1 - k * 0.5), fill('#b9e3ff'))
            c.drawCircle(px, py, 11 * (1 - k * 0.5), stroke('#141418', 3))
    if t >= STARE + 0.35:
        label(c, 'JUDGED.', TUB_X, water + 120, 40, '#ffffff', '#141418', 4, seg(t, STARE + 0.35, STARE + 0.55, back))


sfx(T5 + 0.02, 'splash', -5)
for _i in range(5):
    sfx(DUCKS0 + _i * 0.1, 'squeak', -14)
for _i in range(5):
    sfx(STARE + _i * 0.07, 'squeak', -9)
sfx(STARE + 0.35, 'sting', -10)


# ===================================================================================== 7. the aunties
T7 = ws(90) - 0.12
AX = [250, 540, 830]
AUNTS = [AUNT1, AUNT2, AUNT3]
FACE = [0.45, 0.0, -0.45]
ARRIVE7 = ws(69) + 0.1
PICK0, PICK1 = ws(72) - 0.12, ws(72) + 0.12
FLY1 = (PICK1, PICK1 + 0.3)              # centre -> right
FLY2 = (FLY1[1] + 0.22, FLY1[1] + 0.62)  # right -> left, over everyone
SQZ = ws(75) - 0.1
STEP = (SQZ - 0.3, SQZ - 0.02)
SQX = 410
PHOTO = ws(78) - 0.08
SAY = [ws(83) - 0.05, ws(85) - 0.05, ws(87) - 0.05]
BABY7 = (540, 1560)


def aunt_x(i, t):
    if i == 0:
        x0 = -260
    else:
        x0 = 1350 + 200 * (i == 1)
    u = seg(t, T6 + 0.05 * i, ARRIVE7 + 0.12 * i, eout)
    x = lerp(x0, AX[i], u)
    if i == 1:
        x = lerp(x, SQX, seg(t, *STEP, io)) if t < PHOTO - 0.1 else lerp(SQX, AX[1], seg(t, PHOTO - 0.1, PHOTO + 0.2, io))
    return x, u


def aunt_pose(i, t):
    x, u = aunt_x(i, t)
    p = P(x=x, y=0, s=1.0, ground=G2, facing=FACE[i] if u >= 1 else (0.8 if i == 0 else -0.8), expr='love', **AUNTS[i])
    if u < 1:
        p.update(walk=(t - T6) * 2.8 + i * 0.3, walk_amp=1.0 - u * 0.3)
    if i == 1 and STEP[0] <= t < PHOTO - 0.1:
        p['facing'] = -0.6
    return p


def held_at(i, t):
    p = aunt_pose(i, t)
    dx = {0: 34, 1: 0, 2: -34}[i]
    return chest_of(p, dx=dx, dy=112)


def baby_where(t):
    """('rug', pos) | ('held', i, pos) | ('fly', pos)."""
    if t < PICK0:
        return ('rug', BABY7)
    if t < PICK1:
        u = seg(t, PICK0, PICK1, io)
        h = held_at(1, t)
        return ('held', 1, (lerp(BABY7[0], h[0], u), lerp(BABY7[1], h[1], u)))
    for (a, b), (i0, i1), hgt in ((FLY1, (1, 2), 150), (FLY2, (2, 0), 330)):
        if a <= t < b:
            u = seg(t, a, b, io)
            p0, p1 = held_at(i0, t), held_at(i1, t)
            return ('fly', (lerp(p0[0], p1[0], u), lerp(p0[1], p1[1], u) - hgt * math.sin(math.pi * u)))
        if t < a:
            return ('held', i0, held_at(i0, t))
    return ('held', 0, held_at(0, t))


@shot(T6, T7)
def s_aunties(c, t):
    cam = Cam([(T6, dict(zoom=1.15, cx=540, cy=1250)), (ARRIVE7, dict(zoom=1.2, cx=540, cy=1240), 'io'),
               (FLY2[1], dict(zoom=1.2, cx=520, cy=1230)), (SQZ, dict(zoom=2.15, cx=300, cy=1255), 'io'),
               (PHOTO, dict(zoom=2.25, cx=295, cy=1258)), (PHOTO + 0.15, dict(zoom=1.3, cx=470, cy=1240), 'eout'),
               (SAY[0], dict(zoom=1.3, cx=500, cy=1230)), (SAY[0] + 0.4, dict(zoom=1.17, cx=540, cy=1200), 'io'),
               (T7, dict(zoom=1.17, cx=540, cy=1200))])
    cam.apply(c, t)
    E2.living_set(c, plant=True)
    BB.rug(c, 540, G2)
    where = baby_where(t)
    bkw = dict(legs='dangle', expr='deadpan', hands='down', look=(0.0, 0.0))
    if where[0] == 'rug':
        bkw.update(legs='sit', expr='normal' if t < ws(68) - 0.05 else 'shock',
                   eye_pop=0.5 * seg(t, ws(68) - 0.05, ws(68) + 0.1) * (t < ARRIVE7 + 0.4), look=(0.4, -0.3))
        if t >= ARRIVE7 + 0.4:
            bkw.update(expr='worried', eye_pop=0.0)
    elif t < SQZ:
        bkw['expr'] = 'dizzy'
    elif t < PHOTO:
        bkw.update(squeeze=seg(t, SQZ + 0.05, SQZ + 0.22, io) * (0.82 + 0.18 * math.sin((t - SQZ) * 14)), expr='deadpan')
    elif t < SAY[0]:
        flashing = any(0 <= t - (PHOTO + 0.1 + k * 0.3) < 0.2 for k in range(5))
        bkw['expr'] = 'blank' if flashing else 'dizzy'
    else:
        bkw.update(expr='deadpan', look=(0.6, -0.2))
    held_by = where[1] if where[0] == 'held' else None
    squeezing = SQZ - 0.1 <= t < PHOTO - 0.1 and held_by == 0
    poses, hand_dots, phones = [], [], []
    for i in range(3):
        p = aunt_pose(i, t)
        if t >= PHOTO and i > 0:
            p['expr'] = 'excited'
            phone_up(p, 'l', seg(t, PHOTO, PHOTO + 0.2, io))
            phones.append(i)
        if held_by == i:
            bx, by = where[2]
            p.update(hl=(bx - 36 * BS, by - 4 * BS), hr=(bx + 36 * BS, by - 4 * BS), hl_w=1, hr_w=1)
            hand_dots.append(i)
        if i == 1 and squeezing:
            hb = held_at(0, t)
            sq = seg(t, SQZ + 0.05, SQZ + 0.22, io)
            off = BR * (1.0 - 0.17 * sq) * 0.96
            hyy = hb[1] - HEAD_UP + BR * 0.2
            p.update(hl=(hb[0] - off, hyy), hr=(hb[0] + off, hyy), hl_w=1, hr_w=1, expr='love')
            hand_dots.append(i)
        poses.append(p)
    joints = []
    for i, p in enumerate(poses):
        shadow(c, p['x'], G2, 120)
        joints.append(figure(c, p, t))
    if where[0] == 'rug':
        BB.baby(c, BABY7[0], BABY7[1], BS, t, **bkw)
    elif where[0] == 'fly':
        BB.baby(c, where[1][0], where[1][1], BS, t, legs='dangle', expr='dizzy', hands='out',
                tilt=25 * math.sin((t - PICK1) * 9))
    else:
        BB.baby(c, where[2][0], where[2][1], BS, t, **bkw)
    for i in hand_dots:
        S.hands_on_top(c, poses[i], joints[i], 'lr')
    for i in phones:
        draw_phone(c, joints[i], 'l', 1.0, t, seg(t, PHOTO, PHOTO + 0.2), rec=False)
    if ws(69) - 0.1 <= t < PICK0:
        for k in range(5):
            u = ((t - ws(69)) * 0.8 + k / 5) % 1.0
            S.heart(c, 200 + k * 170, 1100 - u * 160, 20, '#ff3d6e', 4)
    if t >= PHOTO:
        for k in range(5):
            tf = PHOTO + 0.1 + k * 0.3
            if tf <= t < tf + 0.2:
                BB.flash(c, 1 - (t - tf) / 0.2)
        if t < SAY[0]:
            label(c, 'x100', 330, 1480, 46, '#ffffff', '#ff2d55', -4, seg(t, ws(80) - 0.05, ws(80) + 0.15, back))
    for i in range(3):
        if t >= SAY[i]:
            p = aunt_pose(i, t)
            x = p['x'] + (60 if i == 0 else (0 if i == 1 else -60))
            y = 1000 if i != 1 else 880
            BB.bubble(c, "Who's a cutie?", x, y, 40, seg(t, SAY[i], SAY[i] + 0.15), tail=(-1, 0, 1)[i])
    if t >= ws(89) - 0.1:
        hb = held_at(0, t)
        S.icon(c, 'vein', hb[0] + 44, hb[1] - HEAD_UP - 40, 0.9, t)


sfx(T6 + 0.05, 'heel_steps', -10)
sfx(ws(68) - 0.05, 'gasp_ding', -10)
sfx(ws(69), 'aunties_aww', -8)
sfx(PICK0, 'swish', -10)
sfx(FLY1[0], 'whoosh', -10)
sfx(FLY1[1], 'pat', -12)
sfx(FLY2[0], 'whoosh', -8)
sfx(FLY2[1], 'pat', -12)
sfx(SQZ + 0.05, 'squish', -8)
sfx(SQZ + 0.45, 'squeak', -12)
for _k in range(5):
    sfx(PHOTO + 0.1 + _k * 0.3, 'shutter', -6)
for _t in SAY:
    sfx(_t, 'pop', -12)


# ===================================================================================== 8. the big moment
LIVE = ws(96) - 0.08
PHONES = (ws(99) - 0.1, ws(99) + 0.35)
WHISPER = ws(106) - 0.08
TRY = ws(108) - 0.05
ROLL = ws(112) - 0.05
DADA = ws(115) - 0.04
YES = we(115) - 0.1
FALL0 = ws(116) - 0.22
LAND = FALL0 + 0.3


DROP = DADA + 0.12
PHONE_FLOOR = (MOMX - 30, G2 + 22)


def dropped_phone(c, t):
    """Mom is so shocked she drops her phone: it falls next to the baby and stays there."""
    u = seg(t, DROP, DROP + 0.3, qin)
    x = lerp(MOMX - 95, PHONE_FLOOR[0], u)
    y = lerp(1262, PHONE_FLOOR[1], u)
    if u >= 1:
        k = t - DROP - 0.3
        y -= 10 * abs(math.sin(k * 18)) * math.exp(-k * 9)
    BB.rec_phone(c, x, y, 0.9, lerp(-8, -96, u), rec=False, t=t)


@shot(T7, FREEZE1)
def s_moment(c, t):
    cam = Cam([(T7, dict(zoom=1.12, cx=520, cy=1255)), (ws(93), dict(zoom=1.2, cx=510, cy=1270), 'io'),
               (PHONES[0], dict(zoom=1.22, cx=500, cy=1280)), (PHONES[1] + 0.2, dict(zoom=1.45, cx=470, cy=1330), 'io'),
               (WHISPER, dict(zoom=1.55, cx=500, cy=1330), 'io'), (TRY, dict(zoom=1.6, cx=480, cy=1350)),
               (TRY + 0.6, dict(zoom=1.9, cx=420, cy=1360), 'io'), (ROLL, dict(zoom=1.95, cx=418, cy=1365)),
               (DADA - 0.02, dict(zoom=2.2, cx=412, cy=1385), 'io'), (DADA + 0.1, dict(zoom=1.32, cx=450, cy=1330), 'eout'),
               (FREEZE1, dict(zoom=1.3, cx=480, cy=1330))],
              [(DADA + 0.08, 10, 0.4)])
    cam.apply(c, t)
    phones = seg(t, *PHONES, io)
    lean = 0.35 + 0.65 * seg(t, ws(104), WHISPER, io)
    if t < TRY:
        bk = dict(expr='normal' if t < PHONES[0] else 'worried',
                  look=(0.6, -0.4) if t < PHONES[0] else ((-0.8 if (t * 1.6) % 2 < 1 else 0.8), -0.3),
                  sweat=seg(t, PHONES[1], PHONES[1] + 0.3))
    elif t < DADA:
        bk = dict(expr='strain', sweat=1.0, dx=3 * math.sin(t * 60))
    else:
        bk = dict(expr='happy', blush=1.0, hands='up', look=(0.0, -0.2))
    mk = dict(expr='love')
    if t >= DADA + 0.1:
        mk = dict(expr='shock', eye_pop=0.9 * seg(t, DADA + 0.1, DADA + 0.22))
    dad = ('film', phones) if t < YES else ('cheer', t - YES)
    bub = []
    if WHISPER <= t < TRY:
        bub.append(('Say Mama!', MOMX - 120, 1120, 36, seg(t, WHISPER, WHISPER + 0.15), 1, '#ffffff'))
    if t >= DADA:
        bub.append(('Dada.', BABY_RUG[0], BABY_RUG[1] - 215, 62, seg(t, DADA, DADA + 0.18), 0, '#ffd6e7'))
    if t >= YES + 0.1:
        bub.append(('YES!!', DADX + 165, 1075, 50, seg(t, YES + 0.1, YES + 0.25), -1, '#fff3b0'))
    moment(c, t, phones=phones, lean=lean, fall=0.0, mom_kw=mk, baby_kw=bk, dad=dad,
           aunt_expr='excited' if t < DADA + 0.1 else 'shock', bubbles=bub,
           mom_phone=phones * (1 - seg(t, DADA + 0.08, DADA + 0.28, io)), mom_has_phone=phones > 0.35 and t < DROP)
    if t >= DROP:
        dropped_phone(c, t)
    if t >= DADA:
        for k in range(3):
            u = ((t - DADA) * 1.2 + k / 3) % 1.0
            S.heart(c, BABY_RUG[0] + (-95, 95, -120)[k], BABY_RUG[1] - 60 - u * 120, 15, '#ff3d6e', 4)
    if LIVE <= t < PHONES[0]:
        label(c, 'LIVE: FIRST WORD', 520, 1010, 48, '#ffffff', '#ff2d55', -3, seg(t, LIVE, LIVE + 0.18, back))


sfx(T7 + 0.1, 'heel_steps', -14)
sfx(ws(93) - 0.05, 'gasp_ding', -10)
sfx(LIVE, 'sting', -12)
sfx(PHONES[0] + 0.1, 'phone_blip', -10)
sfx(PHONES[0] + 0.25, 'phone_blip', -12)
sfx(TRY, 'strain', -8)
sfx(ROLL, 'drumroll', -6)
sfx(DADA - 0.04, 'cute_chime', -10)
sfx(YES + 0.05, 'cheer', -5)
sfx(DROP + 0.3, 'pat', -10)
IMPACTS.append(DADA + 0.05)


# ===================================================================================== 9. Mom fainted. Again.
@shot(FREEZE1, END0 + 0.01)
def s_faint(c, t):
    cam = Cam([(FREEZE1, dict(zoom=1.3, cx=480, cy=1330)), (FALL0, dict(zoom=1.3, cx=485, cy=1330)),
               (LAND + 0.05, dict(zoom=1.0, cx=560, cy=1295), 'eout'), (END0, dict(zoom=1.02, cx=562, cy=1295))],
              [(LAND, 20, 0.4)])
    cam.apply(c, t)
    fall = seg(t, FALL0, LAND, qin)
    mk = dict(expr='shock', eye_pop=0.9)
    if t >= FALL0:
        mk = dict(expr='dizzy' if t < FALL0 + 0.05 else 'dead')
    yb = 0.0
    if fall >= 1:
        k = t - LAND
        yb = 14 * abs(math.sin(k * 16)) * math.exp(-k * 8)
    jm = moment(c, t, phones=1.0, lean=1.0 - fall, fall=fall, mom_kw=mk, mom_dy=yb, mom_phone=0.0, mom_has_phone=False,
           baby_kw=dict(expr='smug' if t >= LAND + 0.2 else 'happy', blush=1.0, look=(0.8, 0.1),
                        hands='down' if t >= LAND + 0.2 else 'up'),
           dad=('cheer', t - YES), aunt_expr='shock', aunt_hands=seg(t, FALL0, FALL0 + 0.2),
           bubbles=[('YES!!', DADX + 165, 1075, 50, 1.0, -1, '#fff3b0')] if t < FALL0 + 0.3 else [])
    dropped_phone(c, t)
    if fall >= 1:
        S.stars_ring(c, jm['head'][0], jm['head'][1] - 75, 60, t, 3, 16)
    if t >= ws(118) - 0.05:
        label(c, 'FAINT COUNT: 3', 600, 1700, 54, '#ffffff', '#ff2d55', -4, seg(t, ws(118) - 0.05, ws(118) + 0.15, back))


sfx(FALL0, 'faint_whistle', -6)
sfx(LAND, 'thud', -2)
sfx(LAND + 0.25, 'tweet', -12)
sfx(ws(118) - 0.05, 'ding', -8)
STICKERS.append((LAND + 0.15, END0, 'laugh', 920, 640, 80, 10))


def end_card(c, t):
    u = seg(t, END0, END0 + 0.3, back)
    c.drawRect(skia.Rect.MakeXYWH(0, 0, S.W, S.H), fill('#000000', 0.35 * clamp((t - END0) / 0.3)))
    c.save()
    c.translate(S.W / 2, 860)
    c.scale(u, u)
    S.text(c, 'IF I WERE', 0, -60, 110, '#ffffff', outline=18)
    S.text(c, 'A BABY', 0, 90, 150, '#ffb3d1', outline=22)
    c.restore()
    v = seg(t, END0 + 0.45, END0 + 0.75, back)
    c.save()
    c.translate(S.W / 2, 1290)
    c.scale(v, v)
    S.rrect(c, -360, -70, 720, 130, 65, '#ff2d55', 10)
    S.text(c, 'COMMENT + FOLLOW', 0, 22, 62, '#ffffff', outline=0)
    c.restore()
