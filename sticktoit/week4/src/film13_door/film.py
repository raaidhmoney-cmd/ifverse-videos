"""100 PEOPLE WERE TRAPPED. NOBODY TRIED THE DOOR. 16:9, 28 s, no subtitles. FUNK DE BELEZA: loud, drop 16, hole 22, drop 33."""
from rbase import *
import s2
OR = rgb('#ff8a2a'); ST = rgb('#3f5570'); ST2 = rgb('#2b3b52'); DU = rgb('#7d6f5e'); LIGHT = (1, .90, .62)
MC = [mixc(q, rgb('#5f7597'), .52) for q in CP]
def dk(col, k): return (*mixc(col, (.02, .04, .08, 1), k)[:3], col[3])
WL = lambda t: K(t, [(0, 34.), (b(1), 60.), (b(5), 96.), (b(11), 150.), (b(16), 196.), (b(22), 318.), (b(33), 330.), (b(39), 336.)], lin)
buoy = lambda t: max(0, WL(t) - 222)
def wave(x, t): return 7*math.sin(x*.011 + t*3.1) + 5*math.sin(x*.023 - t*4.3)
def water(c, t, x0, x1, wl, a=.60, deep=1300):
    pts = [(x, -wl + wave(x, t)) for x in np.arange(x0, x1 + 40, 40)]; c.move_to(x0, deep); [c.line_to(*p) for p in pts]; c.line_to(x1 + 40, deep); c.close_path(); g = cairo.LinearGradient(0, -wl, 0, 500); g.add_color_stop_rgba(0, .16, .52, .72, a*.86); g.add_color_stop_rgba(1, .03, .12, .24, min(1, a*1.35)); c.set_source(g); c.fill(); ln(c, pts, 11, (.80, .95, 1, .85)); ln(c, [(x, y + 13) for x, y in pts], 5, (.55, .82, .95, .45))
def splash(c, x, y, t, t0, R=300, n=26, seed=0):
    u = (t - t0)/.75
    if not 0 <= u < 1: return
    r = random.Random(seed + 3)
    for _ in range(n): a = r.uniform(-1.25, 1.25); v = R*r.uniform(.45, 1.35); X = x + math.sin(a)*v*u*1.3; Y = y - math.cos(a)*v*2.1*u + 1.9*R*u*u; q = r.uniform(7, 21)*(1 - u*.7); circ(c, X, Y, q + 3, (.10, .30, .45, .8*(1 - u))); circ(c, X, Y, q, (.82, .95, 1, 1 - u*.6))
def gush(c, x, y, L, t, w=70, d=1):
    """water shooting out of a pipe"""
    box(c, x - 60 if d > 0 else x - 60, y - 66, 120, 132, rgb('#5b6f8c'), 12, INK, 11); r = random.Random(int(t*24)); g = [(x + d*(40 + 150*u), y + L*u*u) for u in np.linspace(0, 1, 10)]; ln(c, g, w + 14, (.10, .30, .45, .9)); ln(c, g, w, (.36, .72, .88, 1)); ln(c, [(p[0] + r.uniform(-14, 14), p[1]) for p in g], w*.34, (.86, .97, 1, .9)); [circ(c, g[-1][0] + r.uniform(-120, 120), g[-1][1] + r.uniform(-70, 14), r.uniform(8, 22), (.86, .97, 1, .8)) for _ in range(12)]
PANIC = lambda t, s: P(STAND, n=(.12 + .05*math.sin(t*11 + s), -.30 + .06*math.sin(t*13 + s*2)), f=(-.12 + .05*math.sin(t*12 + s*3), -.30 + .06*math.cos(t*14 + s)), lean=.05*math.sin(t*6 + s), head=-.05)
def folk(c, i, x, y, p, t, face_=1, h=None, label=None, col=None): return man(c, x, y, h or (400 + (i*37) % 60), alive(p, t, i*1.7), face_, col=col or MC[i % 8], label=label, lab_col=mixc(col or MC[i % 8], W1, .6), lsize=42)
def me_(c, x, y, p, t, face_=1, label='YOU', h=Hm): return man(c, x, y, h, alive(p, t), face_, label=label, lsize=44)
def sign(c, x, y, s_='IMPOSSIBLE', rot=0., sc=1., lit=1.):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(sc, sc); lit and shade(c, 0, 0, 560, (1, .45, .1), .30*lit, ry=230); box(c, -330, -84, 660, 168, mixc(rgb('#3a1c10'), OR, .85*lit), 12, INK, 13); [circ(c, sx*300, sy*58, 9, INK) for sx in (-1, 1) for sy in (-1, 1)]; text(c, s_, 0, 41, 112, INK, font="Anton", sp=9, out=0); c.restore()
def walls(c, x0, x1, t, alarm=1.):
    vgrad(c, x0, -1900, x1 - x0, 1900, [(0, rgb('#0a1220')), (.6, rgb('#1a2a40')), (1, rgb('#22364f'))]); [box(c, 260*i + 130*(j % 2), -170*j - 160, 246, 156, (1, 1, 1, .028), 8) for j in range(11) for i in range(int(x0//260) - 1, int(x1//260) + 2) if (i*5 + j*3) % 4 == 0]
    [(box(c, 1040*i + 380, -1500, 90, 1500, rgb('#16243a'), 0, INK, 9), box(c, 1040*i + 395, -1500, 16, 1500, (1, 1, 1, .05))) for i in range(int(x0//1040) - 1, int(x1//1040) + 2)]
def rivets(c, x, y, w, h, st=130, r=10, k=0.):
    for X in np.arange(x + 34, x + w - 10, st): [(circ(c, X, Y, r + 3, INK), circ(c, X, Y, r, dk(rgb('#7f97b5'), k))) for Y in (y + 34, y + h - 34)]
def doorF(c, t, dust_=1., gap=0., marks_=()):
    """the door from the front: 1000 x 1250"""
    box(c, -560, -1300, 1120, 1300, rgb('#101a2a'), 10, INK, 16); gap > 0 and box(c, -500, -1250, 1000, 1250, (1, .92, .7, 1)); vgrad(c, -500, -1250, 1000, 1250, [(0, rgb('#4d6685')), (.5, ST), (1, ST2)]); box(c, -500, -1250, 1000, 1250, (0, 0, 0, 0), 0, INK, 13); [(box(c, -500, Y, 1000, 46, rgb('#58728f'), 0, INK, 9), rivets(c, -500, Y - 11, 1000, 68, 120)) for Y in (-1230, -860, -480, -90)]; ln(c, [(0, -1250), (0, 0)], 0.1, INK)
    c.save(); c.rectangle(-494, -1244, 988, 1240); c.clip(); c.push_group(); c.set_source_rgba(*DU[:3], .62*dust_); c.paint(); r = random.Random(4); [shade(c, r.uniform(-480, 480), r.uniform(-1230, 0), r.uniform(60, 190), (.62, .55, .46), .30*dust_) for _ in range(26)]
    c.set_operator(cairo.OPERATOR_DEST_OUT); [ln(c, m, w_, (1, 1, 1, 1)) for m, w_ in marks_]; c.set_operator(cairo.OPERATOR_OVER); c.pop_group_to_source(); c.paint(); c.restore()
    for X in (-150, 150): circ(c, X, -330, 62, INK); circ(c, X, -330, 48, rgb('#8aa0bb')); circ(c, X, -330, 24, INK)
    chain(c, [(-150, -330), (-110, -170), (0, -110), (110, -170), (150, -330)], 1.)
def chain(c, L, s=1.):
    ln(c, L, 25*s, INK); n = 0.
    for a, d in zip(L, L[1:]):
        D_ = math.hypot(d[0] - a[0], d[1] - a[1]); an = math.atan2(d[1] - a[1], d[0] - a[0])
        for q in np.arange(n, D_, 30*s): c.save(); c.translate(a[0] + (d[0] - a[0])*q/D_, a[1] + (d[1] - a[1])*q/D_); c.rotate(an); box(c, -13*s, -8*s, 26*s, 16*s, rgb('#c3d0e2'), 8*s, INK, 4*s); c.restore()
        n = (n - D_) % (30*s)
def v0(c, t, cx, cy, z, roll=0.): view(c, t, cx, cy, z, roll); return cx - W/2/z - 260, cx + W/2/z + 260
# ---- 1. everybody runs from the only door
def s_hook(c, t):
    sx, sy = shks(t, [(0., 26, 5), (b(1), 22, 6)]); z = K(t, [(0, .74), (b(1.6), .80), (b(3.4), 1.0), (b(5), 1.42)]); cx = K(t, [(0, 0.), (b(2), 0.), (b(5), 470.)]); cy = K(t, [(0, -600.), (b(1.6), -560.), (b(5), -330.)]); x0, x1 = v0(c, t, cx + sx, cy + sy, z); walls(c, x0, x1, t); doorF(c, t); sign(c, 0, -1130, sc=1.15, lit=.75 + .25*math.sin(t*9)); wl = WL(t); gush(c, -1010, -760, 760 - wl, t, 84, 1); gush(c, 1010, -760, 760 - wl, t, 84, -1)
    for i in range(26):
        sd = -1 if i % 2 else 1; k = i//2; go = 70*eout(seg(t, 0, b(2))); x = sd*(610 + 84*k*(1 if k < 9 else .6) + go + 22*math.sin(k*3.)); row = k % 3; y = -34 + 40*row
        if sd > 0 and k == 1: continue
        folk(c, i, x, y, PANIC(t, i), t, -sd)
    turn = ease(seg(t, b(2.2), b(2.8))); me_(c, 610, 56, blend(PANIC(t, 1), P(STAND, lean=.03, head=-.10), turn), t, -1); water(c, t, x0, x1, wl); [splash(c, sd*860, -wl, t, b(q), 260, 18, int(q*7)) for sd in (-1, 1) for q in (0, .5, 1, 1.5, 2, 2.6, 3.2, 3.8, 4.4)]; c.restore(); flash(c, t, 0., .3, .12)
# ---- side view: the door is on the right
def side_(c, t, x0, x1, a=0., wl=0., sg=True):
    walls(c, x0, x1, t); 
    if a > .004: g = cairo.LinearGradient(80, 0, -2600*min(1, .25 + a), 0); g.add_color_stop_rgba(0, *LIGHT, .85); g.add_color_stop_rgba(1, *LIGHT, 0); c.set_source(g); h_ = 1300; c.move_to(80, -h_); c.line_to(-2600, -h_ - 900*a); c.line_to(-2600, 500); c.line_to(80, 60); c.close_path(); c.fill()
    vgrad(c, x0, 0, x1 - x0, 1300, [(0, rgb('#2b405c')), (.3, rgb('#1a2940')), (1, rgb('#070d18'))]); ln(c, [(x0, 0), (x1, 0)], 9, INK)
    a > .004 and box(c, 40, -1300, 400, 1300, (1, .95, .78, 1)); box(c, 96 + 0, -1900, 900, 2000, rgb('#142033'), 0, INK, 14) if a < .97 or True else None; box(c, 30, -1900, 90, 600, rgb('#22344d'), 0, INK, 12)
    w_ = 64 + 470*math.sin(a*PI/2); shp(c, [(96, -1300), (96 - w_, -1300 - 60*a), (96 - w_, 26*a), (96, 0)], ST, 13); [ln(c, [(96, Y), (96 - w_, Y*(1 + .045*a))], 26, dk(rgb('#7088a6'), .1)) for Y in (-1180, -860, -500, -120)]; 
    a < .9 and w_ < 120 and poly(c, [(96 - w_, -1290), (96 - w_ + 12, -1290), (96 - w_ + 12, -10), (96 - w_, -10)], (*DU[:3], .8)); hx = 96 - w_ - 8; circ(c, hx + 6, -322, 36, INK); circ(c, hx + 6, -322, 25, rgb('#9db2cc'))
    sg and (ln(c, [(-520, -1500), (-520, -960)], 12, INK), ln(c, [(-120, -1500), (-120, -960)], 12, INK), sign(c, -320, -880, sc=.92, lit=.8 + .2*math.sin(t*9))); return hx
def s_hold(c, t):                                            # they pull him back
    fr_ = b(9.1); wl = WL(t); X = K(t, [(b(5), -1500.), (b(7), -1090.), (b(9), -1050.), (fr_, -1040.), (b(9.8), -800.), (b(11), -330.)]); cx = K(t, [(b(5), -1420.), (b(8), -1120.), (b(9.2), -1000.), (b(11), -430.)]); z = K(t, [(b(5), 1.05), (b(8.8), 1.30), (b(11), 1.10)]); sx, sy = shk(t, fr_, 18, 7); x0, x1 = v0(c, t, cx + sx, -330 + sy, z); side_(c, t, x0, x1)
    for i in range(13): folk(c, i, -1720 - 118*i + 20*math.sin(i*2.), -26 + 30*(i % 3), PANIC(t, i), t, 1)
    g = ease(seg(t, b(6.6), b(7.2))); rel = ease(seg(t, fr_, fr_ + .3)); reach = lambda x, k: P(STAND, lean=lerp(-.02, -.20, g)*(1 - rel) + .1*rel, n=(lerp(.1, .33, g)*(1 - rel) + .30*rel, lerp(.3, -.02, g)), f=(lerp(.0, .28, g), lerp(.3, .06, g)), head=.05)
    folk(c, 3, X - 190 if t < fr_ else -1235, -22, reach(0, 0), t, 1, 440, 'FRIEND', FRC); Ex = K(t, [(b(5.4), -300.), (b(6.8), -760.)]); ex = P(STAND, lean=-.02, n=(.34, -.10 + .03*math.sin(t*13)), f=(.10, .16), head=-.05 + .16*math.sin(t*15)*(t > b(6.8))) if t > b(6.8) else gait(-Ex, 440); Ex2 = Ex + (0 if t < fr_ else 90*rel); folk(c, 5, Ex2, -30, blend(ex, P(STAND, lean=-.35, n=(.2, -.2), f=(-.2, -.1)), rel*(1 - .6*seg(t, b(10), b(11)))), t, -1, 440, 'EXPERT', rgb('#b9a0ff'))
    p = P(gait(X, Hm), lean=.12) if t < b(7) or t > fr_ else P(STAND, lean=.26, nf=(.16, 0), ff=(-.18, 0), n=(.10, .24), f=(-.33, .02)); me_(c, X, 46, p, t); water(c, t, x0, x1, wl); splash(c, X, -wl, t, fr_, 210, 20, 2); c.restore()
# ---- 3. the first hand on it
BG = [b(14), b(16), b(17.4), b(18.7), b(20)]
def s_touch(c, t):
    if t < b(13.2):
        q = ease(seg(t, b(11), b(13.2))); x0, x1 = v0(c, t, lerp(-10, 60, q), lerp(-420, -520, q), lerp(1.55, 1.25, q)); walls(c, x0, x1, t); tc = b(12); s_ = eout(seg(t, tc, tc + .35)); y1 = lerp(-560, -470, s_); doorF(c, t, marks_=[([(14, -412), (14 + 66*s_, -412 + 62*s_)], 58)] if t > tc else ()); u = ease(seg(t, b(11.4), tc)); hnd = (lerp(.10, .17, u) + .155*s_, lerp(.2, -.32, u) + .145*s_); dn_ = ease(seg(t, b(12.65), b(12.95))); hnd = (lerp(hnd[0], .08, dn_), lerp(hnd[1], .30, dn_)); p = P(STAND, n=hnd, f=(-.06, .33), head=-.08); J = me_(c, -60, 36, p, t); t > tc and t < tc + .8 and dust(c, 60, -400, t, tc, 14, 4, (.7, .62, .5, 1), 90); water(c, t, x0, x1, WL(t)); c.restore(); return
    bang(c, t)
def bang(c, t):
    """shoulder against the door, again and again; the water climbs"""
    k = max([i for i, x in enumerate(BG) if t >= x - .42] or [0]); h_ = BG[k]; run = (240., 560., 640., 640., 560.)[k]; wl = WL(t); e = t - h_; Xd = -62.; sx, sy = shks(t, [(x, 26 + 3*i, 7) for i, x in enumerate(BG)])
    X = lerp(Xd - run, Xd, ein(seg(e, -.42, 0))) if e < 0 else Xd - (150 + 30*k)*eout(seg(e, .02, .42)); cam = ((-330, -330, 1.12), (-210, -300, 1.45), (-420, -360, 1.0), (-160, -330, 1.7), (-330, -360, 1.1))[k]; x0, x1 = v0(c, t, cam[0] + sx, cam[1] + sy, cam[2]*(1 + .05*seg(e, -.4, 1.)), (0, -.02, .025, 0, -.03)[k]); side_(c, t, x0, x1); la = seg(t, BG[0] + .2, BG[0] + .5)
    for i in range(15): x = -1080 - 96*i + 18*math.sin(i*2.); folk(c, i, x, -26 + 30*(i % 3) - buoy(t), P(STAND, lean=-.14*la, n=(.30, -.04) if i % 3 == 0 else (.08, .2), head=-.2*la + .1*math.sin(t*23 + i)*la) if k == 0 else PANIC(t, i), t, 1)
    folk(c, 3, -960, -20 - buoy(t), P(STAND, lean=-.05, n=(.12, .14), f=(.14, .12)) if k == 0 else P(STAND, n=(.26, -.12 + .04*math.sin(t*12)), f=(.1, .1), lean=.06), t, 1, 440, 'FRIEND', FRC); f_ = ein(seg(e, .05, .45)); p = P(gait(X*1.2, Hm, True), lean=.42, n=(.26, .10), f=(-.2, .1)) if e < 0 else blend(P(STAND, lean=.34, n=(.16, -.05), f=(.1, -.1), nf=(.02, 0), ff=(-.30, 0)), P(KNEE, lean=-.42, n=(-.14, .22), f=(-.2, .24), head=-.2), f_*(1 if k in (0, 2, 4) else .55)); me_(c, X, 46 - buoy(t)*.8, p, t); t > h_ and [dust(c, 20, -420 - 90*j, t, h_, 12, j + k, (.72, .64, .52, 1), 150) for j in range(3)]; burst(c, 14, -330 - buoy(t), t, h_, W1, 420, 20, k, .3); water(c, t, x0, x1, wl); splash(c, X, -wl, t, h_, 260, 26, k); c.restore()
# ---- 4. under the water he reads it
def s_under(c, t):
    q = (t - b(22))/BT
    if q < 1.3:                                              # he goes under
        x0, x1 = v0(c, t, -150, -190, lerp(1.5, 1.75, q/1.3)); side_(c, t, x0, x1, sg=False); y = lerp(-70, 30, ease(q/1.2)); me_(c, -150, y, P(hip=.30, lean=-.25, n=(.16, -.30), f=(-.18, -.26), nf=(.16, .06), ff=(-.10, .03), head=-.3), t, label='YOU'); c.set_source_rgba(.04, .24, .38, .55); c.rectangle(x0, -2000, x1 - x0, 4000); c.fill(); r = random.Random(3); [(circ(c, -150 + r.uniform(-70, 70), y - 330 - ((q*300 + 50*i) % 500), r.uniform(6, 15), (.85, .97, 1, .7))) for i in range(13)]; c.restore(); return
    x0, x1 = v0(c, t, 0, 0, lerp(1.0, 1.09, (q - 1.3)/2.7)); vgrad(c, x0, -900, x1 - x0, 1800, [(0, rgb('#5a7696')), (1, rgb('#344a66'))]); [(box(c, x0, Y, x1 - x0, 70, rgb('#6a86a5'), 0, INK, 9), rivets(c, x0, Y - 1, x1 - x0, 72, 190, 14)) for Y in (-440, 370)]
    text(c, 'PULL', 12, 158, 470, rgb('#22324a'), font="Anton", sp=44, out=0); text(c, 'PULL', 0, 146, 470, rgb('#ffd35a'), font="Anton", sp=44, out=.02)
    u = seg(q, 1.55, 3.05); wx = lerp(-620, 640, ease(u)); c.push_group(); c.set_source_rgba(*DU[:3], 1); c.paint(); r = random.Random(8); [shade(c, r.uniform(-1000, 1000), r.uniform(-560, 560), r.uniform(80, 260), (.60, .53, .43), .6) for _ in range(30)]; [shade(c, r.uniform(-1000, 1000), r.uniform(-560, 560), r.uniform(60, 180), (.35, .31, .26), .4) for _ in range(20)]; c.set_operator(cairo.OPERATOR_DEST_OUT); Z = [(-900, 60)] + [(x, 10 + 150*math.sin(x*.021)) for x in np.arange(-760, wx, 20)]; ln(c, Z if len(Z) > 1 else [(-900, 60), (-899, 60)], 330, (1, 1, 1, 1)); c.set_operator(cairo.OPERATOR_OVER); c.pop_group_to_source(); c.paint_with_alpha(.94)
    hy = 10 + 150*math.sin(wx*.021); ex = eout(seg(q, 3.05, 3.4)); hx = wx + 900*ex; [(ln(c, [(hx - 60, 900), (hx, hy + 40)], w_, cc)) for w_, cc in ((170, INK), (140, WHITE))]; circ(c, hx, hy, 118, INK); circ(c, hx, hy, 104, WHITE); [dust(c, wx - 60*j, hy + 40*j, t, b(23.3 + .5*j), 14, j, (.62, .55, .44, 1), 200, 1.1) for j in range(4)]
    c.set_source_rgba(.03, .26, .42, .20); c.paint(); [poly(c, [(X, -900), (X + 120, -900), (X - 260, 900), (X - 560, 900)], (.7, .95, 1, .07 + .03*math.sin(t*2 + X))) for X in (-700, -100, 620)]; r = random.Random(5); [circ(c, r.uniform(-950, 950) + 14*math.sin(t*3 + i), 560 - ((q*230 + i*97) % 1150), r.uniform(6, 20), (.85, .97, 1, .45)) for i in range(22)]; c.restore(); ex > 0 and flash(c, t, b(25.1), .25, .2)
# ---- 5. alone it moves one finger. then they come
G1 = b(28); HV = [b(33), b(34.5), b(36), b(37.3), b(38.4)]
PULLP = lambda e, s=0.: P(hip=.40 - .03*e, lean=-.22 - .24*e, n=(.33 - .06*e, .02), f=(.27 - .06*e, .05), nf=(.26, 0), ff=(-.06, 0), head=.12 + .10*e)
def opn(t):
    a = .035*eout(seg(t, G1, G1 + .3)); a = lerp(a, .012, ease(seg(t, b(28.8), b(29.3))))
    for i, x in enumerate(HV): a = lerp(a, (.09, .19, .33, .52, 1.)[i], eout(seg(t, x, x + (.40 if i < 4 else .28))))
    return a
def heave(t): return max([math.exp(-(t - x)*2.6) for x in HV if t >= x] or [0])
def s_pull(c, t):
    wl = WL(t); a = opn(t); by = buoy(t); n = 1 + sum(t >= x for x in (b(30.8), b(31.6))); many = t >= b(32); sx, sy = shks(t, [(G1, 12, 7)] + [(x, 24, 6) for x in HV]); cx = K(t, [(b(26), -240.), (b(28.6), -200.), (b(30), -420.), (b(32.4), -760.), (b(33), -820.), (b(36), -900.), (b(37.4), -520.), (b(39), -200.)]); z = K(t, [(b(26), 1.40), (b(28.6), 1.62), (b(30), 1.12), (b(32.4), .98), (b(33), .90), (b(36), .84), (b(37.4), 1.05), (b(39), 1.3)]); x0, x1 = v0(c, t, cx + sx, K(t, [(b(26), -330.), (b(33), -400.), (b(36), -420.), (b(39), -400.)]) + sy, z); hx = side_(c, t, x0, x1, a); pull = 0
    al = seg(t, b(26.8), G1); slip = ease(seg(t, b(28.8), b(29.2))); e = al*(1 - slip) if t < b(33) else .45 + .75*heave(t); Xy = -350. - 330*(a - .035)*(t > b(33)); HY = -.72*Hm - by + 46
    for i in range(16):                                       # the ones who only watch, then come
        if many: break
        folk(c, i, -1080 - 96*i, -26 + 30*(i % 3) - by, PANIC(t, i) if t < b(29.3) else P(STAND, lean=.03, head=-.08), t, 1)
    line = [(3, 'FRIEND', FRC, b(30.3)), (5, 'EXPERT', rgb('#b9a0ff'), b(31.1))]; L = []
    for j, (i, nm, cc, tg) in enumerate(line):
        xt = Xy - 170*(j + 1); X = K(t, [(tg, -960. - 200*j), (tg + .62, xt)]) if t < b(33) else xt; w_ = t < tg + .55; p = PULLP(e) if not w_ else (gait(X, 440, True) if t > tg else P(STAND, lean=.02)); L.append((X, i, p, nm, cc, 0))
    if many:
        for j in range(30): dl = b(32) + .022*j; xt = Xy - 170*3 - 112*(j//2) - (56 if j % 2 else 0); X = lerp(xt - 700, xt, eout(seg(t, dl, dl + .42))); L.append((X, j, PULLP(e*(.85 + .15*math.sin(j*2.))) if t > dl + .3 else gait(X, 420, True), None, None, j % 2))
    for X, i, p, nm, cc, rw in sorted(L, key=lambda q: -q[5]): rw and folk(c, i, X, -44 - by, p, t, 1)
    lx = min([q[0] for q in L if q[0] > -5000] + [Xy]); tgt = Xy + 118 - 22*e; sag = 120*(1 - al)*(t < G1) + 90*slip*(1 - seg(t, b(31), b(32))); L_ = [(hx, -322), ((hx + tgt)/2, (HY - 322)/2 + sag), (tgt, HY)] + ([(lx - 90 if n > 1 or many else Xy - 90, HY + 14)]); t > b(26.4) and chain(c, L_, 1.)
    for X, i, p, nm, cc, rw in L: rw or folk(c, i, X, 40 - by, p, t, 1, 440 if nm else None, nm if t < b(32.6) else None, cc)
    look = ease(seg(t, b(29.2), b(29.6)))*(1 - ease(seg(t, b(31.6), b(32)))); p = PULLP(e) if t < b(29.2) else blend(PULLP(e), P(STAND, lean=-.04, n=(-.30, .02), f=(.24, .10), head=-.35), look); me_(c, Xy, 46 - by, p, t); [splash(c, Xy - 85 - 260*i, -wl, t, x, 230, 14, i) for x in HV[:4] for i in range(5)]; a > .004 and shade(c, 40, -420, 260 + 1500*a, LIGHT, min(.85, .5 + a)); water(c, t, x0, x1, wl); burst(c, 30, -330, t, G1, LIGHT + (1,), 330, 16, 2, .4); [burst(c, hx, -330, t, x, LIGHT + (1,), 640, 24, i, .4) for i, x in enumerate(HV)]; c.restore(); c.set_source_rgba(1, .96, .84, ein(seg(t, b(38.4), b(39)))); c.paint()
# ---- 6. outside
CRK = b(42.4)
def outside(c, cx, cy, z):
    land(c, 'rise', cx, z, H/2 + (-420 - cy)*z); x0, x1 = cx - W/2/z - 260, cx + W/2/z + 260; vgrad(c, x0, -420, x1 - x0, 1700, [(0, rgb('#c9a35f')), (.22, rgb('#8fa04e')), (.45, rgb('#5d7f40')), (1, rgb('#20381f'))]); r = random.Random(2)
    for i in range(70): X, Y = r.uniform(-900, 4200), r.uniform(-360, 420); x0 < X < x1 and [ln(c, [(X + 9*j, Y), (X + 14*j, Y - 30*(Y + 520)/500)], 6, rgb('#a9bf5c')) for j in (-1, 0, 1)]
    return x0, x1
def block(c, x, open_, t):
    """the hall from outside"""
    box(c, x - 900, -1300, 1500, 1310, rgb('#2a3c55'), 10, INK, 15); [box(c, x - 900, Y, 1500, 40, rgb('#354a67'), 0, INK, 8) for Y in (-1180, -300)]; box(c, x - 60, -960, 560, 966, (.05, .08, .14, 1) if open_ else ST, 6, INK, 14)
    if not open_: [(box(c, x - 60, Y, 560, 40, rgb('#58728f'), 0, INK, 8), rivets(c, x - 60, Y - 14, 560, 68, 120)) for Y in (-930, -520, -80)]; box(c, x - 54, -954, 548, 954, (*DU[:3], .40)); circ(c, x + 220, -330, 56, INK); circ(c, x + 220, -330, 42, rgb('#8aa0bb')); circ(c, x + 220, -330, 20, INK)
SLIDE = lambda t, i: P(hip=.13, lean=-.42 + .12*math.sin(t*7 + i), n=(.10, -.32 + .05*math.sin(t*12 + i)), f=(-.16, -.30 + .05*math.cos(t*11 + i)), nf=(.40, .05), ff=(.33, .10), head=-.1)
GO = b(44.7); XE = 2560.
def s_out(c, t):
    cx = K(t, [(b(39), -60.), (b(41), 420.), (b(44.6), 600.), (b(46), 1000.), (b(48.4), 2300.), (b(50), 2360.)]); z = K(t, [(b(39), .95), (b(41.4), 1.10), (b(44.4), 1.24), (b(46), .92), (b(48.4), .88), (b(50), .94)]); cy = K(t, [(b(39), -420.), (b(41.4), -300.), (b(44.4), -250.), (b(46), -420.), (b(48.4), -540.), (b(50), -555.)]); view(c, t, cx, cy, z); x0, x1 = outside(c, cx, cy, z); block(c, -420, True, t); block(c, XE - 40, False, t); sign(c, XE + 180, -1030, lit=.8 + .2*math.sin(t*9), sc=.95); fl = 1 - ease(seg(t, b(40.2), b(42.4))); wl = 118*fl
    def body(i, X0, cap_):
        u = ease(seg(t, b(40.9) + .04*(i % 9), b(41.6) + .04*(i % 9))); X = lerp(X0 - 900, X0, eout(seg(t, b(39) - .1 + .015*i, b(41)))); v = t - GO - max(0, X0 - 240)/1000. - .16 - .03*(i % 5); st_ = P(CHEER, head=-.2) if i % 3 else P(STAND, head=-.1)
        if v <= 0: return X, blend(SLIDE(t, i), st_, u)
        X = X0 + 960*v; return (X, gait(X, 420, True)) if X < cap_ else (cap_, P(STAND, lean=.12, n=(.28, -.02), f=(.2, .06)))
    for i in range(24): X0 = -150 + 72*i; X, p = body(i, X0, XE - 330 - 62*((i*7) % 24)); folk(c, i, X, -78 + 34*(i % 2), p, t, 1)
    X, p = body(3, 40, XE - 190); folk(c, 3, X, 44, p, t, 1, 440, 'FRIEND', FRC); X, p = body(6, 1190, XE - 380); folk(c, 5, X, 60, p, t, 1, 440, 'EXPERT', rgb('#b9a0ff'))
    vy = max(0, t - GO); X = lerp(-560, 240, eout(seg(t, b(38.9), b(41)))) + min(1000*vy, XE - 240.); u = ease(seg(t, b(41), b(41.7))); hd = ease(seg(t, b(48.8), b(49.2))); p = blend(SLIDE(t, 2), P(STAND, head=.14), u) if vy <= 0 else gait(X, Hm, True) if X < XE - 2 else blend(P(STAND, lean=.05), P(STAND, lean=.10, n=(.34, -.10), head=-.1), hd); me_(c, X, 90, p, t); X > XE - 3 and burst(c, X + 180, -230, t, b(49.1), (1, .92, .6, 1), 260, 16, 4, .4)
    bx = K(t, [(b(39), -300.), (b(41.4), 720.)]); br = eout(seg(t, CRK, CRK + .35)); by = lerp(-150, -30, seg(t, b(40.6), b(41.9))) + 10*math.sin(t*5)*fl
    if t < CRK: sign(c, bx, by, rot=.10*math.sin(t*4)*fl - .03, sc=.95, lit=.6)
    else:
        c.save(); c.translate(bx, by); c.rotate(-.03); c.scale(.95, .95); g_ = br; c.save(); c.translate(-60*br, 60*br); c.rotate(-.55*br); box(c, -330, -84, 170, 168, rgb('#7a4a2c'), 10, INK, 13); text(c, 'IM', -246, 41, 112, INK, font="Anton", sp=9, out=0); c.restore(); shade(c, 90, 0, 520, (1, .85, .4), .55*g_, ry=260); box(c, -158, -84, 488, 168, mixc(OR, rgb('#ffe06a'), g_), 12, INK, 13); text(c, 'POSSIBLE', 86, 41, 112, INK, font="Anton", sp=9, out=0); c.restore()
    fl > .02 and water(c, t, x0, x1, wl, .5*fl + .1); burst(c, bx - 150, by, t, CRK, (1, .9, .5, 1), 460, 24, 3, .4); [splash(c, -100 + 260*i, -wl, t, b(39.1) + .1*i, 330, 22, i) for i in range(6)]; c.restore(); c.set_source_rgba(1, .96, .84, 1 - eout(seg(t, b(39), b(39.8)))); c.paint()
SH = [(-1, s_hook), (b(5), s_hold), (b(11), s_touch), (b(15.2), lambda c, t: bang(c, t)), (b(22), s_under), (b(26), s_pull), (b(39), s_out)]
draw = timed(shots(SH)); ED.HITS = [b(16), b(33), HV[4]]; ED.BEAT = BT; ED.DROP = b(16); ED.END = b(21); ED.SPEED = lambda t: 0.
if __name__ == "__main__":
    m = sys.argv[1]
    if m == 'pv':
        T = [b(float(x)) for x in sys.argv[2].split(',')]; n = int(sys.argv[3]) if len(sys.argv) > 3 else 4; w = 1920//n; ims = []
        for t in T: im = cv2.resize(s2.frame(draw, t), (w, w*9//16), interpolation=cv2.INTER_AREA); cv2.putText(im, f'{t/BT:.1f}', (5, 18), 0, .55, (0, 255, 255), 2); ims.append(im)
        while len(ims) % n: ims.append(np.zeros_like(ims[0]))
        cv2.imwrite('/tmp/pv.jpg', np.vstack([np.hstack(ims[i:i + n]) for i in range(0, len(ims), n)]), [1, 88])
    if m == 'go': render(draw, DUR, '/home/claude/neon2/out3/O_v.mp4'); print('video ok')
