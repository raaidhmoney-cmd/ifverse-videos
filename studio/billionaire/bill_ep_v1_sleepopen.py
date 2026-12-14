"""IF I WERE A BILLIONAIRE - every shot keyed to the narration (same engine and look as the Girl video).
About 25 shots of ~2-3 s, a punch on every joke, a freeze on "Nine zeros." and a slow-mo replay of Mom NOT fainting."""
import json
import math
import sys

sys.path.insert(0, '/home/claude/stick')
sys.path.insert(0, '/home/claude/stick/boy')
sys.path.insert(0, '/home/claude/stick/baby')
sys.path.insert(0, '/home/claude/stick/billionaire')
import skia  # noqa: E402

import baby_kit as BB  # noqa: E402
import bill_kit as BK  # noqa: E402
import ep as E1  # noqa: E402
import kit as K  # noqa: E402
import stick as S  # noqa: E402
from stick import Cam, back, clamp, eout, fill, figure, io, lerp, qin, seg, stroke  # noqa: E402

WD = json.load(open('/home/claude/stick/billionaire/vo/words_final.json'))
META = json.load(open('/home/claude/stick/billionaire/vo/meta.json'))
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
        SHOTS.append((t0, t1, fn))
        return fn
    return deco


def sfx(t, name, g=0.0):
    EVENTS.append((t, name, g))


P = E1.P
J = E1.joints_of
shadow = E1.shadow
G2 = E1.G2
FLOOR = 1560
LIE_HEAD = E1.LIE_HEAD
BOY_PJ = E1.BOY_PJ
MOM = dict(E1.MOM)
RICH = BK.HERO_RICH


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


def hero(c, t, x, ground=G2, s=1.0, mode=1.0, tie=True, apron=False, **kw):
    """The same hero as the Girl video, in the billionaire look (navy suit, gold tie, gold watch, shades)."""
    p = P(x=x, y=0, s=s, ground=ground, facing=kw.pop('facing', 0.3), expr=kw.pop('expr', 'smug'), **RICH)
    p.update(kw)
    j = figure(c, p, t)
    BK.rich(c, p, j, t, mode, tie=tie, apron_on=apron)
    return p, j


def person(c, t, style, x, ground=G2, s=1.0, **kw):
    p = P(x=x, y=0, s=s, ground=ground, facing=kw.pop('facing', 0.0), expr=kw.pop('expr', 'normal'), **style)
    p.update(kw)
    return p, figure(c, p, t)


def seated(style, x, seat_y, s=0.95, **kw):
    p = P(x=x, y=seat_y - 6, s=s, ground=None, thk=0.32, ll1=-30, ll2=-4, lr1=30, lr2=4, al1=-30, al2=-8, ar1=30, ar2=8,
          expr='smile', facing=0, **style)
    p.update(kw)
    return p


def clap_pose(p, k, depth=36.0):
    j = J(p)
    f = 1 if p.get('facing', 0) >= 0 else -1
    cx, cy = j['sh'][0] + f * depth * 0.5, j['sh'][1] + 40 * p['s']
    gap = (5 + 22 * abs(math.sin(k * 15))) * p['s']
    p.update(hl=(cx - gap, cy), hr=(cx + gap, cy), hl_w=1, hr_w=1, arms_front=True)
    return p


def lying_rich(c, t, style, s=0.95, at=LIE_HEAD, blanket=BK.GOLD, **kw):
    p = P(x=0, y=0, s=s, ground=None, rot=-86.0, pivot='hip', al1=-8, al2=-4, ar1=8, ar2=4, ll1=-3, ll2=-3, lr1=3,
          lr2=3, **style)
    p.update(kw)
    j0 = J(p)
    p['x'] = at[0] - j0['head'][0]
    p['y'] = at[1] - j0['head'][1]
    j = J(p)
    figure(c, p, t, j)
    x0 = max(j['shl'][0], j['shr'][0]) + 22
    K.blanket_body(c, x0, 586, 1330, blanket, chest=78, legs=50)
    figure(c, dict(p, only_arms=True), t, j)
    return p, j


# ===================================================================================== 1. the change (0.0 s)
T1 = ws(9) - 0.1
POOF = 0.5
_LP = P(x=0, y=0, s=0.95, ground=None, rot=-86.0, pivot='hip', **RICH)
_LJ = J(_LP)
LIE_HIP = (LIE_HEAD[0] - _LJ['head'][0], LIE_HEAD[1] - _LJ['head'][1])
REVEAL = POOF + 0.3
SITUP = ws(5) - 0.05


@shot(0.0, T1)
def s_change(c, t):
    cam = Cam([(0, dict(zoom=1.95, cx=330, cy=1225)), (REVEAL, dict(zoom=1.95, cx=330, cy=1225)),
               (SITUP + 0.25, dict(zoom=1.5, cx=430, cy=1170), 'eout'), (T1, dict(zoom=1.42, cx=440, cy=1160))],
              [(POOF + 0.1, 10, 0.3), (SITUP + 0.05, 8, 0.25)])
    cam.apply(c, t)
    if t < REVEAL:
        E1.bedroom_set(c, t, mirror=False)
        shrink = seg(t, 0.0, REVEAL, io)
        E1.lying(c, t, BOY_PJ, s=0.95, expr='sleep', head=4 * math.sin(t * 5) - 4 * shrink)
        E1.zzz(c, LIE_HEAD[0] + 40, LIE_HEAD[1] - 70, t, max(0.0, 1 - t / 0.5))
    else:
        BK.mansion_bedroom(c, t, FLOOR)
        BK.gold_bed(c)
        K.pillow(c, 70, 1250, 200, 80)
        if t < SITUP:
            p, j = lying_rich(c, t, RICH, expr='smug')
            BK.shades(c, p, j, 1.0)
        else:
            up = seg(t, SITUP, SITUP + 0.26, back)
            arms = seg(t, SITUP + 0.14, SITUP + 0.36, back)
            hx, hy = LIE_HIP
            p = P(x=hx, y=hy, s=0.95, ground=None, facing=0.4, expr='excited', torso=lerp(-86, 4, up),
                  ll1=88, ll2=84, lr1=86, lr2=86, thk=0.6, al1=lerp(-8, -150, arms), al2=lerp(-4, -172, arms),
                  ar1=lerp(8, 150, arms), ar2=lerp(4, 172, arms), **RICH)
            j = figure(c, p, t)
            BK.rich(c, p, j, t, 1.0)
            K.blanket_body(c, hx - 34, 586, 1330, BK.GOLD, chest=40, legs=40)
        BK.money_rain(c, t, -100, 1100, 250, 1700, n=30, a=seg(t, REVEAL, REVEAL + 0.3))
    if t < POOF + 0.15:
        for k in range(8):
            a = t * 9 + k * 0.8
            S.sparkle(c, LIE_HEAD[0] + 130 + math.cos(a) * 195, LIE_HEAD[1] + 10 + math.sin(a) * 85,
                      15 + 6 * math.sin(t * 20 + k), '#ffd23f')
    E1.poof(c, LIE_HEAD[0] + 150, LIE_HEAD[1] + 10, 240, seg(t, POOF, POOF + 0.55), BK.GOLD_L, 3)
    if t >= ws(6) - 0.05:
        label(c, 'NET WORTH: $1,000,000,000', 420, 1500, 34, '#ffffff', '#2e7d32', -3, seg(t, ws(6) - 0.05, ws(6) + 0.15, back))


sfx(0.0, 'sparkle', -8)
sfx(0.05, 'snore', -12)
sfx(POOF + 0.02, 'poof', -4)
sfx(REVEAL, 'ka_ching', -4)
IMPACTS.append(REVEAL)
sfx(REVEAL + 0.05, 'money_flutter', -8)
sfx(SITUP, 'gasp_ding', -8)
sfx(ws(6) - 0.05, 'pop', -12)


# ===================================================================================== 2. flash-forward: 400 dishes
T2 = ws(22) - 0.12
T2B = ws(16) - 0.08
REWIND0 = T2 - 0.45


def kitchen_scene(c, t, scrub=1.0, sad=True, mountain=(760, 1250, 560, 640), sign='KITCHEN 1', hx=400, seed=4,
                  expr=None):
    BK.gold_kitchen(c, t, sign=sign)
    top = BK.sink(c, 540, G2)
    BK.dish_mountain(c, mountain[0], mountain[1], mountain[2], mountain[3], seed=seed, t=t, wobble=0.3)
    k = t * 9
    ex = expr or ('sad' if sad else 'deadpan')
    p = P(x=hx, y=0, s=1.0, ground=G2, facing=0.6, expr=ex, sweat=1.0 if ex in ('sad', 'strain') else 0.0,
          tears=1.0 if ex == 'cry' else 0.0, **RICH)
    px, py = 470 + 30 * math.sin(k) * scrub, top - 40 + 10 * math.cos(k * 2) * scrub
    p.update(hr=(px, py), hl=(px - 50, py + 10), hr_w=1, hl_w=1, arms_front=True)
    shadow(c, hx, G2, 120)
    j = figure(c, p, t)
    BK.rich(c, p, j, t, 'up', apron_on=True)
    S.oval(c, px + 10, py - 4, 40, 11, '#ffffff', 4)
    c.drawOval(skia.Rect.MakeXYWH(px - 20, py - 10, 60, 12), stroke(BK.GOLD, 3))
    for b in range(4):
        u = (t * 1.3 + b / 4) % 1.0
        c.drawCircle(px - 30 + b * 22, py - 30 - u * 60, 8 * (1 - u * 0.5), fill('#ffffff', 1 - u))
        c.drawCircle(px - 30 + b * 22, py - 30 - u * 60, 8 * (1 - u * 0.5), stroke(INK_A, 2, 1 - u))


INK_A = '#141418'


@shot(T1, T2B)
def s_flash_wide(c, t):
    cam = Cam([(T1, dict(zoom=1.05, cx=600, cy=1060)), (T2B, dict(zoom=1.22, cx=600, cy=1100))])
    cam.apply(c, t)
    kitchen_scene(c, t)
    label(c, 'TONIGHT...', 600, 830, 64, '#ffffff', '#e53935', -4, seg(t, T1 + 0.1, T1 + 0.3, back))


@shot(T2B, T2)
def s_flash_close(c, t):
    cam = Cam([(T2B, dict(zoom=2.1, cx=470, cy=1100)), (T2, dict(zoom=2.35, cx=470, cy=1090))], [(ws(20), 6, 0.3)])
    cam.apply(c, t)
    kitchen_scene(c, t, scrub=1.4)
    if t >= ws(20) - 0.05:
        for k in range(4):
            S.sparkle(c, 380 + k * 70, 1180 + (k % 2) * 30, 16 + 6 * math.sin(t * 14 + k), '#ffd23f')


sfx(T1 + 0.05, 'dishes', -8)
sfx(T2B, 'scrub', -10)
sfx(ws(11), 'sting', -12)


# ===================================================================================== 3. the butler brushes my teeth
T3 = ws(28) - 0.12
BRUSH0 = ws(25) - 0.1


@shot(T2, T3)
def s_butler(c, t):
    cam = Cam([(T2, dict(zoom=1.35, cx=560, cy=1200)), (ws(24), dict(zoom=1.45, cx=560, cy=1180), 'io'),
               (BRUSH0, dict(zoom=1.9, cx=500, cy=1130), 'io'), (T3, dict(zoom=2.05, cx=500, cy=1120))],
              [(we(27) - 0.1, 5, 0.25)])
    cam.apply(c, t)
    BK.gold_bathroom(c, t)
    hx = 420
    p = P(x=hx, y=0, s=1.0, ground=G2, facing=0.3, expr='smug', **RICH)
    p.update(al1=-40, al2=-120, ar1=40, ar2=120)
    brushing = t >= BRUSH0
    if brushing:
        p['expr'] = 'deadpan'
    shadow(c, hx, G2, 120)
    jh = figure(c, p, t)
    BK.rich(c, p, jh, t, 1.0)
    bx = 690
    pb = P(x=bx, y=0, s=1.0, ground=G2, facing=-0.6, expr='smile', **BK.BUTLER)
    if brushing:
        k = (t - BRUSH0) * 22
        mx, my = jh['head'][0] + 8, jh['head'][1] + 22
        pb.update(hr=(mx + 70 + 18 * math.sin(k), my + 10), hr_w=1, torso=-12)
    elif t >= ws(24) - 0.1:
        pb.update(torso=-25 * seg(t, ws(24) - 0.1, ws(24) + 0.2, io) * (1 - seg(t, BRUSH0 - 0.25, BRUSH0, io)))
    shadow(c, bx, G2, 120)
    jb = figure(c, pb, t)
    BK.butler_extras(c, pb, jb)
    if brushing:
        hxr, hyr = jb['handr']
        BK.toothbrush(c, hxr - 10, hyr - 6, -96, 0.75, seg(t, BRUSH0 + 0.2, BRUSH0 + 0.5))
        for b in range(3):
            u = ((t - BRUSH0) * 1.6 + b / 3) % 1.0
            c.drawCircle(jh['head'][0] + 30 - b * 18, jh['head'][1] + 30 - u * 50, 7, fill('#ffffff', 1 - u))
    if t >= we(27) - 0.15:
        S.sparkle(c, jh['head'][0] + 4, jh['head'][1] + 30, 26 * seg(t, we(27) - 0.15, we(27) + 0.05, back), '#ffffff')


sfx(T2 + 0.02, 'whoosh', -12)
sfx(ws(24), 'ding', -14)
sfx(BRUSH0 + 0.1, 'scrub', -6)
sfx(we(27) - 0.1, 'ting', -6)


# ===================================================================================== 4. the bank app, the drop
T4 = ws(38) - 0.1
T4B = ws(34) - 0.15
DROP = ws(35)
LANDT = DROP + 0.45


@shot(T3, T4B)
def s_bank(c, t):
    cam = Cam([(T3, dict(zoom=1.55, cx=560, cy=1150)), (ws(32), dict(zoom=1.9, cx=560, cy=1110), 'io'),
               (T4B, dict(zoom=2.0, cx=560, cy=1105))])
    cam.apply(c, t)
    BK.mansion_bedroom(c, t, FLOOR)
    BK.gold_bed(c)
    K.pillow(c, 70, 1250, 200, 80)
    BK.gold_blanket(c, 175, 586, 1330, 0)
    p = P(x=600, y=0, s=1.0, ground=G2, facing=0.0, expr='normal', look=(0.0, 0.7), **RICH)
    j0 = J(p)
    hold = (j0['sh'][0] + 40, j0['sh'][1] + 70)
    p.update(hr=hold, hl=(hold[0] - 60, hold[1] + 10), hr_w=1, hl_w=1, arms_front=True)
    if t >= ws(32):
        p['expr'] = 'confused'
    shadow(c, 600, G2, 120)
    j = figure(c, p, t)
    BK.rich(c, p, j, t, 'down' if t >= ws(33) else 1.0)
    glow = 0.10 + 0.12 * seg(t, ws(32), ws(32) + 0.3)
    c.drawCircle(hold[0] - 20, hold[1] - 40, 95, fill('#c8f5cc', glow))
    BK.phone_big(c, hold[0] - 20, hold[1] - 40, 0.32, 'bank', zeros_lit=0)


@shot(T4B, T4)
def s_drop(c, t):
    cam = Cam([(T4B, dict(zoom=1.85, cx=600, cy=1100)), (DROP, dict(zoom=1.9, cx=600, cy=1100)),
               (LANDT, dict(zoom=1.55, cx=600, cy=1260), 'eout'), (T4, dict(zoom=1.5, cx=600, cy=1270))],
              [(LANDT, 14, 0.35)])
    cam.apply(c, t)
    BK.mansion_bedroom(c, t, FLOOR)
    p = P(x=600, y=0, s=1.0, ground=G2, facing=0.0, expr='shock', **RICH)
    j0 = J(p)
    hold = (j0['sh'][0] + 40, j0['sh'][1] + 70)
    if t < DROP:
        p.update(hr=hold, hl=(hold[0] - 60, hold[1] + 10), hr_w=1, hl_w=1, arms_front=True, expr='shock')
    else:
        o = seg(t, DROP, DROP + 0.15, eout)
        p.update(hr=(hold[0] + 60 * o, hold[1] - 40 * o), hl=(hold[0] - 120 * o, hold[1] - 30 * o), hr_w=1, hl_w=1,
                 arms_front=True, eye_pop=0.0)
    shadow(c, 600, G2, 120)
    j = figure(c, p, t)
    BK.rich(c, p, j, t, 'down')
    if t < DROP:
        BK.phone_big(c, hold[0] - 20, hold[1] - 40, 0.32, 'bank', zeros_lit=0)
    else:
        u = seg(t, DROP, LANDT, qin)
        y = lerp(hold[1] - 40, G2 + 40, u)
        ang = 540 * u
        if t >= LANDT:
            k = t - LANDT
            y = G2 + 40 - 30 * abs(math.sin(k * 14)) * math.exp(-k * 7)
            ang = 90
        c.save()
        c.translate(hold[0] - 20 + 40 * u, y)
        c.rotate(ang)
        BK.phone_big(c, 0, 0, 0.32, 'bank', zeros_lit=0)
        c.restore()
        if t >= LANDT:
            pop_text(c, 'CLACK!', hold[0] + 120, G2 - 40, 50, seg(t, LANDT, LANDT + 0.12), '#ffffff', 8)


sfx(T3 + 0.02, 'whoosh', -12)
sfx(ws(30), 'phone_blip', -8)
sfx(ws(33), 'gasp_ding', -8)
sfx(DROP, 'whistle_down', -8)
sfx(LANDT, 'phone_clack', -2)
IMPACTS.append(LANDT)


# ===================================================================================== 5. Nine zeros (floor shot), freeze
T5 = ws(40) - 0.12
ZERO0, ZERO1 = ws(38), we(39) - 0.1


@shot(T4, T5)
def s_zeros(c, t):
    cam = Cam([(T4, dict(zoom=1.0, cx=540, cy=960)), (ZERO1, dict(zoom=1.08, cx=540, cy=980), 'io'),
               (T5, dict(zoom=1.08, cx=540, cy=980))], [(ZERO1, 8, 0.3)])
    cam.apply(c, t)
    c.drawRect(skia.Rect.MakeLTRB(-200, -200, 1300, 2200), fill(BK.CREAM))
    BK.chandelier(c, 880, 170, 1.0, t)
    BK.marble_floor(c, 1080, -200, 1300)
    lit = 0
    if t >= ZERO0:
        lit = 1 + int(8 * clamp((t - ZERO0) / max(0.1, ZERO1 - ZERO0)))
    k = math.sin(t * 9) * (0.4 + 0.6 * (lit / 9.0))
    p = P(x=540, y=0, s=1.9, ground=1545, facing=0.0, expr='shock', eye_pop=0.12 + 0.12 * (lit / 9.0), look=(0, 0.8),
          al1=-58 + 6 * k, al2=-118, ar1=58 - 6 * k, ar2=118, **RICH)
    j = figure(c, p, t)
    BK.rich(c, p, j, t, 'down')
    BK.phone_big(c, 540, 1405, 1.9, 'bank', zeros_lit=lit)
    if lit >= 1:
        # every new zero pops
        S.sparkle(c, 540 + (lit - 5) * 34, 1330, 22 * (1 - ((t - ZERO0) * 8.5 % 1.0)), '#ffd23f')
    if lit >= 9:
        pop_text(c, '9 ZEROS!', 540, 1885, 84, seg(t, ZERO1, ZERO1 + 0.12), '#2e7d32', -4)
        BK.money_rain(c, t, -100, 1180, 0, 1900, n=18, seed=11, a=seg(t, ZERO1, ZERO1 + 0.2))


for _k in range(9):
    sfx(ZERO0 + _k * (ZERO1 - ZERO0) / 8.5, 'tick', -10)
sfx(ZERO1, 'ka_ching', -2)


# ===================================================================================== 6. the phone wouldn't stop ringing
T6 = ws(46) - 0.12


@shot(T5, T6)
def s_ringing(c, t):
    cam = Cam([(T5, dict(zoom=1.75, cx=600, cy=1040)), (ws(44), dict(zoom=1.85, cx=610, cy=1030), 'io'),
               (T6, dict(zoom=2.0, cx=610, cy=1020))], [(ws(42), 4, 1.2)])
    cam.apply(c, t)
    BK.mansion_bedroom(c, t, FLOOR)
    p = P(x=560, y=0, s=1.0, ground=G2, facing=0.0, expr='deadpan', **RICH)
    j0 = J(p)
    hold = (j0['sh'][0] + 60, j0['head'][1] + 40)
    p.update(hr=hold, hr_w=1)
    shadow(c, 560, G2, 120)
    j = figure(c, p, t)
    BK.rich(c, p, j, t, 'up')
    buzz = 6 * math.sin(t * 70)
    notes = int(lerp(12, 400, seg(t, T5, T6)))
    BK.phone_big(c, hold[0] + 80 + buzz, hold[1] - 110, 0.8, 'calls', notes=notes)
    BK.ring_waves(c, hold[0] + 80, hold[1] - 110, t, 210)
    if t >= ws(44):
        S.icon(c, 'vein', j['head'][0] - 60, j['head'][1] - 80, 0.9, t)


sfx(T5, 'ringtone', -6)
sfx(T5 + 0.9, 'buzz', -10)
sfx(ws(44), 'ringtone', -8)


# ===================================================================================== 7. cousins at the gold door
T7 = ws(54) - 0.12
T7B = ws(51) - 0.12
DOOR0 = ws(46) - 0.05
DOORX = 640


def cousins(c, t, n=10, x0=440, x1=840, base=1500, s=0.82, burst=1.0, dollars=0.0):
    for k in range(n):
        row = 0 if k < 5 else 1
        x = lerp(x0, x1, (k % 5 + (0.5 if row else 0)) / 4.5)
        g = base - 50 * (1 - row) + 60 * row
        st = BK.cousin_style(k)
        p = P(x=x, y=0, s=s * (0.92 if row == 0 else 1.0), ground=g - 30 * abs(math.sin(t * 7 + k)) * burst, facing=0,
              expr='excited', **st)
        j0 = J(p)
        if k % 2 == 0:
            p.update(hr=(j0['sh'][0] + 40, j0['head'][1] - 60 - 20 * math.sin(t * 12 + k)), hr_w=1)
        j = figure(c, p, t)
        if dollars > 0:
            BK.dollar_eyes(c, j, p['s'], dollars)


@shot(T6, T7B)
def s_door(c, t):
    cam = Cam([(T6, dict(zoom=1.15, cx=560, cy=1150)), (DOOR0 + 0.4, dict(zoom=1.25, cx=600, cy=1170), 'eout'),
               (T7B, dict(zoom=1.3, cx=600, cy=1180))], [(DOOR0 + 0.2, 10, 0.4)])
    cam.apply(c, t)
    BK.rich_room(c, FLOOR, 330)
    BK.chandelier(c, 300, 420, 1.0, t)
    op = seg(t, DOOR0, DOOR0 + 0.3, eout)
    BK.gold_door(c, DOORX, FLOOR, 400, 760, op)
    if op > 0.1:
        cousins(c, t, 10, 470, 810, 1500, 0.78, burst=op, dollars=seg(t, DOOR0 + 0.5, DOOR0 + 0.7))
    p, j = hero(c, t, 240, facing=0.6, expr='shock' if op > 0.5 else 'smug', mode='up' if op > 0.5 else 1.0)


@shot(T7B, T7)
def s_bro(c, t):
    cam = Cam([(T7B, dict(zoom=1.7, cx=560, cy=1140)), (ws(52), dict(zoom=1.85, cx=560, cy=1120), 'io'),
               (T7, dict(zoom=1.9, cx=560, cy=1115))], [(ws(51), 8, 0.3), (ws(52), 8, 0.3)])
    cam.apply(c, t)
    BK.rich_room(c, FLOOR, 330)
    BK.gold_door(c, DOORX, FLOOR, 400, 760, 1.0)
    cousins(c, t, 10, 420, 860, 1560, 0.95, dollars=1.0)
    for k in range(5):
        a = t * 3 + k * 1.3
        S.text(c, '$', 300 + k * 130 + 20 * math.sin(a), 980 - ((t * 160 + k * 90) % 260), 44, '#2e7d32', outline=8)


sfx(T6 + 0.02, 'whoosh', -12)
sfx(DOOR0, 'creak', -6)
sfx(DOOR0 + 0.2, 'crowd_cheer', -6)
IMPACTS.append(DOOR0 + 0.2)
sfx(ws(51), 'pop', -10)
sfx(ws(52), 'pop', -10)


# ===================================================================================== 8. helicopter to school
T8 = ws(62) - 0.12
T8B = ws(58) + 0.2
LAND_H = we(61) - 0.2


@shot(T7, T8B)
def s_fly(c, t):
    cam = Cam([(T7, dict(zoom=1.0, cx=540, cy=900)), (T8B, dict(zoom=1.05, cx=560, cy=880))], [(T7 + 0.1, 6, 1.0)])
    cam.apply(c, t)
    c.drawRect(skia.Rect.MakeLTRB(-400, -400, 1500, 2400), fill('#9fd8ff'))
    for k, (cx, cy, sc) in enumerate(((100, 500, 1.2), (800, 1200, 1.5), (300, 1500, 1.0), (900, 400, 0.9))):
        dx = -((t * 900 * (0.6 + 0.2 * k)) % 1800) + 1300
        for d in (-1, 0, 1):
            S.oval(c, cx + dx + d * 60 * sc, cy - (16 * sc if d == 0 else 0), 70 * sc, 44 * sc, '#ffffff', 0)
    x = lerp(-260, 540, eout(seg(t, T7, T7 + 0.55))) + 90 * seg(t, T7 + 0.55, T8B)
    BK.helicopter(c, x, 900 + 30 * math.sin(t * 3), 1.3, t, -8, pilot=True)
    BK.wind_lines(c, x - 400, 900, t, 500, 7)


@shot(T8B, T8)
def s_land(c, t):
    cam = Cam([(T8B, dict(zoom=1.05, cx=540, cy=1050)), (LAND_H, dict(zoom=1.15, cx=560, cy=1120), 'io'),
               (T8, dict(zoom=1.2, cx=560, cy=1130))], [(LAND_H, 12, 0.4)])
    cam.apply(c, t)
    BK.sky_school(c, t)
    u = seg(t, T8B, LAND_H, eout)
    hy = lerp(900, 1335, u)
    for k, x in enumerate((140, 300, 860, 1000)):
        st = BK.cousin_style(k + 3)
        p = P(x=x, y=0, s=0.7, ground=1640, facing=0.8 if x < 540 else -0.8, expr='shock', torso=(-12 if x < 540 else 12) * u,
              **st)
        figure(c, p, t)
    BK.helicopter(c, 600, hy, 1.0, t, -4 * (1 - u), pilot=True)
    BK.wind_lines(c, 600, 1500, t, 900, 5, '#ffffff', 0.7 * u)
    if t >= LAND_H:
        k = t - LAND_H
        S.puff(c, 600, 1520, 200, min(1.0, k * 2), '#efe8dc', 6, 4)


sfx(T7 + 0.02, 'heli', -4)
sfx(LAND_H, 'thud_soft', -6)


# ===================================================================================== 9. the teacher calls me "sir"
T9 = ws(67) - 0.12
BOW = ws(64) - 0.1


@shot(T8, T9)
def s_teacher(c, t):
    cam = Cam([(T8, dict(zoom=1.25, cx=540, cy=1290)), (BOW, dict(zoom=1.32, cx=560, cy=1285), 'io'),
               (ws(66), dict(zoom=1.7, cx=600, cy=1245), 'io'), (T9, dict(zoom=1.75, cx=600, cy=1240))], [(ws(66), 6, 0.25)])
    cam.apply(c, t)
    BK.classroom(c, t)
    for k, x in enumerate((120, 290, 790, 960)):
        st = BK.cousin_style(k + 5)
        p = seated(st, x, 1430, 0.72, facing=0.4 if x < 540 else -0.4, expr='shock' if t >= BOW else 'normal')
        figure(c, p, t)
        BK.desk(c, x, 1525, 0.78)
    hero(c, t, 420, facing=0.4, expr='smug')
    bow = seg(t, BOW, BOW + 0.3, io)
    pt = P(x=690, y=0, s=1.0, ground=G2, facing=-0.6, torso=-48 * bow, expr='happy', **BK.TEACHER)
    shadow(c, 690, G2, 120)
    figure(c, pt, t)
    if t >= ws(65) - 0.1:
        BB.bubble(c, 'Good morning, SIR!', 620, 1010, 44, seg(t, ws(65) - 0.1, ws(65) + 0.05), tail=0)


sfx(T8 + 0.02, 'whoosh', -12)
sfx(BOW, 'swish', -10)
sfx(ws(66), 'ding', -8)


# ===================================================================================== 10-12. the joke, the ovation, the waiter
T10 = ws(74) - 0.1
T11 = ws(76) - 0.12
T12 = ws(80) - 0.12
SEAT_Y = G2 - 190
TBL_X = 540


def restaurant_table(c, t, stand=0.0, clap_k=None, hero_expr='smug', friends_expr='normal', bill=None, pats=None,
                     point=0.0):
    BK.restaurant(c, t)
    # other diners at the back (they stand up too)
    for k, x in enumerate((120, 960)):
        st = BK.cousin_style(k + 1)
        if stand > 0:
            p = P(x=x, y=0, s=0.78, ground=1590 - 20 * stand, facing=0.3 if x < 540 else -0.3, expr='excited', **st)
            if clap_k is not None:
                clap_pose(p, clap_k + k)
        else:
            p = seated(st, x, 1420, 0.78, facing=0.3 if x < 540 else -0.3)
        figure(c, p, t)
    poses = []
    for k, x in enumerate((300, 540, 780)):
        st = BK.FRIENDS[k]
        if stand > 0.5:
            p = P(x=x, y=0, s=0.95, ground=G2, facing=0.0, expr='excited', **st)
            if clap_k is not None:
                clap_pose(p, clap_k + k * 0.7)
        else:
            p = seated(st, x, SEAT_Y, 0.95, facing=-0.3 if x > 540 else 0.3, expr=friends_expr)
            if pats is not None:
                j0 = J(p)
                ph = pats + k * 0.4
                yy = j0['sh'][1] + (40 if int(ph * 3) % 2 == 0 else 110)
                p.update(hl=(j0['sh'][0] - 30, yy), hr=(j0['sh'][0] + 30, yy + 20), hl_w=1, hr_w=1, arms_front=True,
                         expr='worried')
            if point > 0:
                j0 = J(p)
                p.update(hl=(lerp(j0['sh'][0] - 40, 900, point), lerp(j0['sh'][1] + 60, j0['sh'][1], point)), hl_w=1,
                         expr='smile')
        poses.append(p)
        figure(c, p, t)
    top = BK.dining_table(c, TBL_X, G2, 640)
    # the hero sits at the head of the table (right)
    ph = seated(RICH, 930, SEAT_Y + 10, 0.95, facing=-0.4, expr=hero_expr)
    if stand > 0.5:
        ph.update(al1=-150, al2=-170, ar1=150, ar2=170, expr='smug')
    jh = figure(c, ph, t)
    BK.rich(c, ph, jh, t, 1.0)
    if bill is not None:
        BK.bill_folder(c, 760, top - 30, 0.9, -6, bill)
    return top


@shot(T9, T10)
def s_joke(c, t):
    cam = Cam([(T9, dict(zoom=1.3, cx=640, cy=1260)), (T10, dict(zoom=1.45, cx=700, cy=1250))])
    cam.apply(c, t)
    restaurant_table(c, t, friends_expr='deadpan')
    if t >= ws(69) - 0.1:
        BB.bubble(c, 'Knock knock!', 790, 1000, 46, seg(t, ws(69) - 0.1, ws(69) + 0.05), tail=1)


@shot(T10, T11)
def s_ovation(c, t):
    stand = seg(t, T10, T10 + 0.25, back)
    cam = Cam([(T10, dict(zoom=1.05, cx=540, cy=1180)), (T11, dict(zoom=1.12, cx=560, cy=1170))], [(T10 + 0.1, 10, 0.35)])
    cam.apply(c, t)
    restaurant_table(c, t, stand=stand, clap_k=(t - T10))
    BB.confetti(c, 60, 1020, 500, t, T10 + 0.1, 40)
    if t >= ws(75):
        label(c, 'STANDING OVATION', 540, 1700, 50, '#ffffff', '#e53935', -3, seg(t, ws(75), ws(75) + 0.15, back))


@shot(T11, T12)
def s_waiter(c, t):
    cam = Cam([(T11, dict(zoom=1.6, cx=560, cy=1150)), (T12, dict(zoom=1.75, cx=560, cy=1130))], [(ws(79), 5, 0.3)])
    cam.apply(c, t)
    BK.restaurant(c, t)
    p = P(x=560, y=0, s=1.0, ground=G2, facing=0.0, expr='excited', **BK.WAITER)
    clap_pose(p, (t - T11) * 1.1)
    j = figure(c, p, t)
    BK.shirt_v(c, j, 1.0, None, bow=True)
    BK.apron(c, j, 1.0)
    S.oval(c, j['head'][0] + 70, j['head'][1] + 5, 8, 12, '#7fd3ff', 3)
    if t >= ws(79) - 0.05:
        pop_text(c, 'BRAVO!', 700, 990, 60, seg(t, ws(79) - 0.05, ws(79) + 0.1), '#ffd23f', 8)


sfx(ws(69) - 0.1, 'pop', -12)
sfx(ws(71) + 0.05, 'rimshot', -4)
sfx(T10 + 0.05, 'applause', -2)
sfx(T10 + 0.12, 'cheer', -8)
sfx(T11, 'applause', -6)
IMPACTS.append(T10 + 0.05)


# ===================================================================================== 13-14. the bill, the wallets
T13 = ws(84) - 0.12
T14 = ws(89) - 0.12
BILL_DOWN = ws(82) - 0.05


@shot(T12, T13)
def s_bill(c, t):
    cam = Cam([(T12, dict(zoom=1.9, cx=740, cy=1330)), (ws(83), dict(zoom=2.1, cx=760, cy=1340), 'io'),
               (T13, dict(zoom=2.15, cx=760, cy=1340))], [(BILL_DOWN + 0.15, 6, 0.25)])
    cam.apply(c, t)
    u = seg(t, BILL_DOWN, BILL_DOWN + 0.15, qin)
    op = seg(t, ws(83) - 0.05, ws(83) + 0.25, eout)
    restaurant_table(c, t, friends_expr='normal', bill=None)
    if t >= BILL_DOWN - 0.3:
        y = lerp(1100, G2 - 260, u)
        BK.bill_folder(c, 760, y, 1.0, -6, op)


@shot(T13, T14)
def s_wallets(c, t):
    cam = Cam([(T13, dict(zoom=1.25, cx=600, cy=1260)), (ws(86), dict(zoom=1.3, cx=600, cy=1250), 'io'),
               (we(88), dict(zoom=1.5, cx=720, cy=1240), 'io'), (T14, dict(zoom=1.55, cx=740, cy=1235))])
    cam.apply(c, t)
    pats = (t - T13) * 2.2 if t < we(88) - 0.2 else None
    point = seg(t, we(88) - 0.2, we(88) + 0.1, io)
    restaurant_table(c, t, friends_expr='worried', bill=1.0, pats=pats, point=point, hero_expr='deadpan')
    if t >= ws(86):
        for k, x in enumerate((300, 540, 780)):
            if t >= ws(86) + k * 0.12:
                S.text(c, '?', x + 50, 1080 - 10 * math.sin(t * 6 + k), 60, '#ffd23f', outline=10)


sfx(T12 + 0.02, 'whoosh', -12)
sfx(BILL_DOWN + 0.15, 'thud_soft', -4)
IMPACTS.append(BILL_DOWN + 0.15)
sfx(ws(83), 'ka_ching', -6)
for _k in range(3):
    sfx(ws(85) + _k * 0.25, 'pat', -8)
sfx(ws(86), 'crickets', -10)


# ===================================================================================== 15-16. Mom comes home, does NOT faint
T15 = ws(93) - 0.12
MOM_IN = ws(90) - 0.1
WOBBLE0, WOBBLE1 = ws(94) - 0.1, ws(97)
STEADY = ws(97)
REP_T0, REP_T1 = WOBBLE0 + 0.15, STEADY + 0.27
REP_RATE = 0.55


def mom_hall(c, t, x, rot=0.0, expr='normal', eye_pop=0.0, bag=True, arms=None, door=1.0):
    BK.rich_room(c, FLOOR, 330)
    BK.chandelier(c, 540, 420, 1.0, t)
    BK.gold_door(c, 540, FLOOR, 400, 760, door)
    p = P(x=x, y=0, s=1.0, ground=None, facing=0.0, pivot='feet', rot=rot, expr=expr, eye_pop=eye_pop,
          al1=-17, al2=-9, ar1=17, ar2=9, **MOM)
    if arms:
        p.update(arms)
    j0 = J(dict(p, rot=0, pivot='hip', y=0))
    p['y'] = G2 - max(j0['ftl'][1], j0['ftr'][1]) - 6
    shadow(c, x, G2, 120)
    j = figure(c, p, t)
    if bag:
        BK.handbag(c, j['handr'][0] + 6, j['handr'][1] + 8, 1.0)
    return p, j


@shot(T14, T15)
def s_mom_home(c, t):
    cam = Cam([(T14, dict(zoom=1.15, cx=540, cy=1170)), (ws(92), dict(zoom=1.3, cx=540, cy=1150), 'io'),
               (T15, dict(zoom=1.5, cx=540, cy=1110))])
    cam.apply(c, t)
    door = seg(t, MOM_IN - 0.3, MOM_IN, eout)
    x = 540
    expr = 'normal' if t < ws(92) else 'shock'
    p, j = mom_hall(c, t, x, 0.0, expr, 0.6 * seg(t, ws(92), ws(92) + 0.15), door=door)
    if t >= ws(92) + 0.05:
        for k in range(6):
            a = k * 1.05 + t * 2
            S.sparkle(c, 540 + math.cos(a) * 300, 900 + math.sin(a) * 160, 18, '#ffd23f')


@shot(T15, REPLAY0 + 0.001)
def s_no_faint(c, t):
    cam = Cam([(T15, dict(zoom=1.5, cx=540, cy=1110)), (WOBBLE1, dict(zoom=1.55, cx=560, cy=1110), 'io'),
               (STEADY + 0.1, dict(zoom=1.7, cx=540, cy=1080), 'eout'), (REPLAY0, dict(zoom=1.72, cx=540, cy=1078))],
              [(STEADY + 0.05, 10, 0.3)])
    cam.apply(c, t)
    w = seg(t, WOBBLE0, WOBBLE0 + 0.45, io) * (1 - seg(t, STEADY - 0.15, STEADY + 0.08, back))
    rot = 30 * w + 4 * math.sin(t * 16) * w
    expr = 'dizzy' if w > 0.3 else ('angry' if t >= STEADY else 'shock')
    arms = dict(al1=-100 * w - 17, al2=-150 * w - 9, ar1=100 * w + 17, ar2=150 * w + 9) if w > 0.05 else None
    if t >= STEADY + 0.1:
        arms = dict(al1=-30, al2=-150, ar1=30, ar2=150)
    p, j = mom_hall(c, t, 540, rot, expr, 0.0, bag=w < 0.2, arms=arms)
    if w > 0.3:
        S.stars_ring(c, j['head'][0], j['head'][1] - 70, 60, t, 3, 14)
    if t >= ws(97) - 0.05 and not IN_REPLAY[0]:
        label(c, 'FAINT COUNT: STILL 3', 540, 1400, 46, '#ffffff', '#e53935', -3, seg(t, ws(97) - 0.05, ws(97) + 0.12, back))


sfx(MOM_IN - 0.3, 'creak', -8)
sfx(MOM_IN, 'heel_steps', -8)
sfx(ws(92), 'gasp_ding', -6)
sfx(WOBBLE0, 'wobble', -6)
sfx(STEADY, 'stamp', -4)
sfx(REPLAY0 + 0.35, 'wobble', -10)
sfx(REPLAY0 + 0.2 + (STEADY - REP_T0) / REP_RATE, 'stamp', -4)
IMPACTS.append(STEADY + 0.05)


# ===================================================================================== 17. "Nice. Now wash the dishes."
T17B = ws(102) - 0.12
T17 = ws(106) - 0.12


@shot(REPLAY1, T17B)
def s_nice(c, t):
    cam = Cam([(REPLAY1, dict(zoom=1.85, cx=540, cy=1060)), (T17B, dict(zoom=1.95, cx=540, cy=1050))])
    cam.apply(c, t)
    p, j = mom_hall(c, t, 540, 0.0, 'deadpan', arms=dict(al1=-30, al2=-150, ar1=30, ar2=150), bag=False)


@shot(T17B, T17)
def s_wash(c, t):
    cam = Cam([(T17B, dict(zoom=1.3, cx=600, cy=1180)), (ws(103), dict(zoom=1.38, cx=600, cy=1170), 'io'),
               (T17, dict(zoom=1.42, cx=600, cy=1165))], [(ws(103), 6, 0.25)])
    cam.apply(c, t)
    BK.rich_room(c, FLOOR, 330)
    BK.chandelier(c, 540, 420, 1.0, t)
    pm = P(x=760, y=0, s=1.0, ground=G2, facing=-0.6, expr='angry', **MOM)
    j0 = J(pm)
    pm.update(hl=(j0['sh'][0] - 170, j0['sh'][1] - 20), hl_w=seg(t, ws(102) - 0.1, ws(102) + 0.1, eout))
    shadow(c, 760, G2, 120)
    figure(c, pm, t)
    p, j = hero(c, t, 330, facing=0.5, expr='shock', mode='down')
    if t >= ws(103):
        S.icon(c, '!', j['head'][0] + 20, j['head'][1] - 110, 0.9, t)


sfx(REPLAY1 + 0.02, 'pop', -12)
sfx(ws(102), 'pop', -10)
sfx(ws(103), 'bass_hit', -8)


# ===================================================================================== 18. "Mom, we have fifty maids!"
T18 = ws(111) - 0.12


@shot(T17, T18)
def s_maids(c, t):
    cam = Cam([(T17, dict(zoom=1.3, cx=420, cy=1235)), (ws(109), dict(zoom=1.1, cx=620, cy=1260), 'io'),
               (T18, dict(zoom=1.08, cx=640, cy=1265))])
    cam.apply(c, t)
    BK.rich_room(c, FLOOR, 330, x0=-600, x1=1900)
    BK.chandelier(c, 900, 420, 1.0, t)
    wave = seg(t, ws(109) - 0.1, ws(109) + 0.2)
    for r, (g, sc, n) in enumerate(((1450, 0.5, 9), (1530, 0.56, 8), (1610, 0.62, 8))):
        for k in range(n):
            BK.maid(c, lerp(470, 1150, (k + 0.5 * (r % 2)) / (n - 0.5)), g, sc, t, k + r * 9, wave)
    pt = seg(t, T17 + 0.1, T17 + 0.35, back)
    p0 = P(x=260, y=0, s=1.0, ground=G2, facing=0.6, **RICH)
    j0 = J(p0)
    p, j = hero(c, t, 260, facing=0.6, expr='excited', mode='up', hr=(j0['sh'][0] + 170, j0['sh'][1] - 40), hr_w=pt)
    if t >= ws(109):
        label(c, 'x50', 860, 1030, 60, '#ffffff', '#141418', -4, seg(t, ws(109), ws(109) + 0.15, back))


sfx(T17 + 0.02, 'swish', -10)
sfx(ws(109), 'aww', -10)


# ===================================================================================== 19. "Wash. The. Dishes."
T19 = ws(114) - 0.12
PUNCH = [ws(111) - 0.03, ws(112) - 0.03, ws(113) - 0.03]
WORDS3 = ['WASH.', 'THE.', 'DISHES.']


@shot(T18, T19)
def s_three(c, t):
    k = sum(1 for p in PUNCH if t >= p)
    z = [1.35, 1.65, 2.1, 2.6][k]
    cam = Cam([(T18, dict(zoom=z, cx=540, cy=1150 - 40 * k))], [(PUNCH[i], 6 + 6 * i, 0.25) for i in range(3)])
    cam.apply(c, t)
    p, j = mom_hall(c, t, 540, 0.0, 'angry', arms=dict(al1=-30, al2=-150, ar1=30, ar2=150), bag=False)
    if k > 0:
        size = (150 + 15 * (k - 1)) / z      # screen size 150 / 165 / 180 px whatever the zoom
        pop_text(c, WORDS3[k - 1], 540, j['head'][1] - 330 / z, size, seg(t, PUNCH[k - 1], PUNCH[k - 1] + 0.1),
                 '#ffffff', -6 + 6 * k)


for _i, _t in enumerate(PUNCH):
    sfx(_t, 'bass_hit', -4 + 2 * _i)
IMPACTS.append(PUNCH[2])


# ===================================================================================== 20. all twelve kitchens
PULL = ws(115) - 0.1
PULL_D = 0.75
GRID_W, GRID_H = S.W / 4, S.H / 4            # 4 x 3 tiles of 9:16 kitchens
GRID_Y0 = (S.H - 3 * GRID_H) / 2
REF_TILE = (1, 1)                            # the tile we start in (column, row)
TILE_CAM = dict(zoom=1.4, cx=580, cy=980)
TILE_EXPR = ['sad', 'deadpan', 'cry', 'sad', 'strain', 'deadpan', 'sad', 'cry', 'deadpan', 'sad', 'strain', 'cry']


@shot(T19, END0 + 0.01)
def s_twelve(c, t):
    u = eout(seg(t, PULL, PULL + PULL_D))
    Z = lerp(4.0, 1.0, u)
    # zoom about the fixed point that maps the reference tile onto the full frame at Z=4 and the grid 1:1 at Z=1
    fx = 4.0 * REF_TILE[0] * GRID_W / 3.0
    fy = 4.0 * (GRID_Y0 + REF_TILE[1] * GRID_H) / 3.0
    c.drawRect(skia.Rect.MakeLTRB(-400, -400, S.W + 400, S.H + 400), fill('#141418'))
    order = [(i, r) for r in range(3) for i in range(4)]
    order.remove(REF_TILE)
    order.insert(0, REF_TILE)
    for num, (i, r) in enumerate(order):
        x0, y0 = i * GRID_W, GRID_Y0 + r * GRID_H
        sx0, sy0 = fx + (x0 - fx) * Z, fy + (y0 - fy) * Z
        sw, sh = GRID_W * Z, GRID_H * Z
        if sx0 > S.W + 60 or sy0 > S.H + 60 or sx0 + sw < -60 or sy0 + sh < -60:
            continue
        c.save()
        c.clipRect(skia.Rect.MakeXYWH(sx0, sy0, sw, sh))
        c.translate(sx0, sy0)
        c.scale(sw / S.W, sh / S.H)
        Cam([(0, TILE_CAM)]).apply(c, t)
        kitchen_scene(c, t + num * 0.37, scrub=1.2, sign='KITCHEN %d' % (num + 1), seed=4 + num, expr=TILE_EXPR[num])
        c.restore()
        c.drawRect(skia.Rect.MakeXYWH(sx0, sy0, sw, sh), stroke('#141418', 3 + 3 * Z))
    if t >= we(116) - 0.2:
        label(c, '12 KITCHENS', S.W / 2, S.H / 2, 86, '#ffffff', '#e53935', -6, seg(t, we(116) - 0.2, we(116) - 0.05, back))


sfx(T19 + 0.1, 'dishes', -8)
sfx(T19 + 0.15, 'scrub', -10)
sfx(PULL, 'whoosh_up', -6)
sfx(PULL + PULL_D - 0.1, 'dishes', -6)
sfx(we(116) - 0.2, 'sting', -6)
IMPACTS.append(we(116) - 0.2)


def end_card(c, t):
    u = seg(t, END0, END0 + 0.3, back)
    c.drawRect(skia.Rect.MakeXYWH(0, 0, S.W, S.H), fill('#000000', 0.35 * clamp((t - END0) / 0.3)))
    c.save()
    c.translate(S.W / 2, 860)
    c.scale(u, u)
    S.text(c, 'IF I WERE', 0, -60, 110, '#ffffff', outline=18)
    S.text(c, 'A BILLIONAIRE', 0, 90, 120, BK.GOLD, outline=22)
    c.drawCircle(0, 230, 46, fill(BK.GOLD))
    c.drawCircle(0, 230, 46, stroke(S.INK, 8))
    S.text(c, '$', 0, 252, 62, BK.GOLD_D, outline=0)
    c.restore()
    v = seg(t, END0 + 0.45, END0 + 0.75, back)
    c.save()
    c.translate(S.W / 2, 1290)
    c.scale(v, v)
    S.rrect(c, -360, -70, 720, 130, 65, '#ff2d55', 10)
    S.text(c, 'COMMENT + FOLLOW', 0, 22, 62, '#ffffff', outline=0)
    c.restore()
