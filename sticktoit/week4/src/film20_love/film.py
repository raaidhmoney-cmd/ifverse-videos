"""SHE LEFT. WHO GETS UP? 9:16, 31.9 s. The same broken heart, heavy as a rock, falls on four men. Three let it win; one trains with it."""
from body import *
import s2
BT = .4688; b = lambda k: k*BT; END = 65; DUR = b(END)
NM = ['OBSESSION', 'ANGER', 'HOPE', 'DISCIPLINE']; CC = [rgb('#c792ff'), rgb('#ff4a45'), rgb('#ffcf3d'), W1]; GY = 1480.
HR, HRD, HRL = rgb('#c8344e'), rgb('#7d1c34'), rgb('#ee6a7e')
def hpath(c):
    c.new_path(); c.move_to(0, 92); c.curve_to(-62, 46, -104, 8, -104, -36); c.curve_to(-104, -88, -34, -104, 0, -52); c.curve_to(34, -104, 104, -88, 104, -36); c.curve_to(104, 8, 62, 46, 0, 92); c.close_path()
CRK = [(4, -54), (-16, -28), (14, -6), (-12, 18), (10, 42), (0, 90)]
def heart(c, x, y, r, an=0., crack=1., split=0., live=0.):
    """the broken heart: a rock. r = half its width"""
    c.save(); c.translate(x, y); c.rotate(an); c.scale(r/104., r/104.); lw = max(5, min(11, 9*104/r**1.0*1.4)); c.set_line_join(cairo.LINE_JOIN_ROUND)
    hpath(c); g = cairo.LinearGradient(-60, -100, 50, 90); g.add_color_stop_rgba(0, *mixc(HRL, rgb('#ff5a70'), live)); g.add_color_stop_rgba(.45, *mixc(HR, rgb('#ff3a56'), live)); g.add_color_stop_rgba(1, *mixc(HRD, rgb('#d9203e'), live)); c.set_source_rgba(*INK); c.set_line_width(lw*2); c.stroke_preserve(); c.set_source(g); c.fill()
    if live < .5:
        c.save(); hpath(c); c.clip(); [poly(c, q, (0, 0, .05, a)) for q, a in (([(-104, -20), (-50, 4), (-64, 60), (-104, 60)], .16), ([(30, 30), (90, -10), (104, 40), (40, 90)], .22), ([(40, -84), (96, -60), (70, -30)], .10))]; [poly(c, q, (1, 1, 1, a)) for q, a in (([(-92, -56), (-60, -84), (-30, -70), (-66, -38)], .20), ([(22, -52), (52, -80), (66, -58), (34, -36)], .12))]; [ln(c, q, 4, (0, 0, .05, .32)) for q in ([(-92, 0), (-58, -8), (-40, 14)], [(96, -30), (62, -14), (54, 10)], [(-46, 48), (-24, 36)])]; c.restore()
        crack > 0 and (ln(c, CRK, 15*crack + 5, INK), ln(c, [(p + 3, q) for p, q in CRK], 5*crack, rgb('#4a0c1c')))
    else: c.save(); c.translate(-46, -48); c.rotate(-.6); c.scale(1.7, 1); circ(c, 0, 0, 13, (1, 1, 1, .8)); c.restore()
    c.restore()
def name(c, i, x, y, s_=46, a=1.): text(c, NM[i], keep_in(c, NM[i], x, y, s_, sp=3, m=26), y, s_, CC[i], sp=3, out=.15, a=a)
# ---------------------------------------------------------------- the street
N_, D_ = ('#0d1130', '#3a2a66', '#8a4a86', '#1c1a3c', '#2b2854', '#2a2740', '#3a3654'), ('#4f8fd8', '#ffb27a', '#ffe2a8', '#8a6a94', '#6a5a84', '#6d6470', '#8d8490')
def street(c, t, X, L=0., wall=False, lamps=True):
    """X = how far the camera has gone; L 0 night, 1 morning"""
    q = [mixc(rgb(a), rgb(z), L) for a, z in zip(N_, D_)]; vgrad(c, -400, -400, 1900, 1900, [(0, q[0]), (.55, q[1]), (1, q[2])]); r = random.Random(3)
    if L < .9: [circ(c, r.uniform(-300, 1400), r.uniform(-300, 900), r.uniform(1.4, 3.6), (1, 1, 1, (1 - L)*r.uniform(.2, .8))) for _ in range(70)]
    circ(c, 830 - X*.02, lerp(420, 640, L), 92, mixc(rgb('#f4ecd0'), rgb('#fff6cf'), L))
    for lay, (sp, cc, base, w) in enumerate(((.12, q[3], GY - 150, 150), (.30, q[4], GY - 60, 190))):
        for i in range(-2, 12): x = i*w*1.06 - (X*sp) % (w*1.06); j = i + int(X*sp//(w*1.06)); rr_ = random.Random(j*7 + lay); hh_ = rr_.uniform(180, 520) - 130*lay; box(c, x - 60, base - hh_, w, hh_ + 260, cc); [box(c, x - 60 + 22 + 40*a, base - hh_ + 26 + 54*d, 18, 26, (1, .84, .52, .75 - .45*L)) for a in range(int((w - 30)/40)) for d in range(int(hh_/60)) if rr_.random() < .42]
    box(c, -400, GY - 34, 1900, 900, q[5], 0, INK, 10); vgrad(c, -400, GY + 40, 1900, 700, [(0, (0, 0, .02, .0)), (1, (0, 0, .02, .55))]); [ln(c, [((i*240 - X) % 2160 - 480, GY - 30), ((i*240 - X) % 2160 - 560, GY + 60)], 6, (0, 0, 0, .30)) for i in range(9)]; box(c, -400, GY + 60, 1900, 14, mixc(q[6], W1, .15), 0, INK, 5)
    if lamps: [(ln(c, [(x, GY - 34), (x, GY - 660), (x + 80, GY - 690)], 26, INK), ln(c, [(x, GY - 34), (x, GY - 660), (x + 80, GY - 690)], 12, rgb('#5a6488')), box(c, x + 58, GY - 706, 88, 30, mixc(rgb('#ffe6a0'), rgb('#d8dbe6'), L), 10, INK, 8)) for x in [((i*760 - X) % 2280 - 560) for i in range(3)]]
LYF = P(hip=.075, lean=1.53, n=(.30, .02), f=(.18, .05), nf=(-.44, .015), ff=(-.43, .0), head=-.25)
def crushed(c, i, x, t, h, r, k0, k, face_=1):
    """flat under it"""
    q = max(0., k - k0); w_ = .05*math.sin(t*13 + i*2)*(1 if q > .5 else 0); p = P(LYF, n=(.30, .02 + abs(w_)*.8), ff=(-.42, .02 + abs(w_)), nf=(-.44, .015 + max(0, -w_))); shadow(c, x, GY + 14, h*2.2, .5); J = man(c, x - .16*h*face_, GY + 14, h, p, face_, col=CC[i], lw=.080); sq = 1 + .10*math.exp(-q*6)*math.cos(q*22); c.save(); c.translate(x, GY - 8); c.scale(sq, 2 - sq); heart(c, 0, -r*.93, r, .05*math.sin(i*3 + 1) + .012*math.sin(t*13)); c.restore(); return J
def suit(c, x, y, s_=1.): box(c, x - 40*s_, y - 86*s_, 80*s_, 74*s_, rgb('#3f8fb0'), 10*s_, INK, 8*s_); box(c, x - 20*s_, y - 112*s_, 40*s_, 28*s_, (0, 0, 0, 0), 8*s_, INK, 9*s_); [circ(c, x + d*s_, y - 6*s_, 8*s_, INK) for d in (-26, 26)]
def her(c, x, y, h, d, face_=1, case=True, p=None): J = girl(c, x, y, h, p or P(gait(d, h), f=(-.12, .30)), None, face_, coat=rgb('#e2557a')); case and suit(c, J['fh'][0] - 22*face_, y, h/420.); return J
# ---------------------------------------------------------------- 1. it falls on all four
XS = (142., 402., 668., 934.)
def s_hook(c, t):
    k = t/BT; sx, sy = shks(t, [(b(j), 30, 7) for j in range(4)]); z = K(k, [(0, 1.0), (3.0, 1.03), (4.4, 1.0), (7, 1.05)]); c.save(); c.translate(W/2 + sx, 1300 + sy); c.scale(z, z); c.translate(-W/2, -1300); street(c, t, 0.)
    gx = 610 + (k + .4)*92; her(c, gx, GY - 40, 260, gx*1.0, 1); h = 300.; r = 124.
    for i in range(4):
        x = XS[i]; k0 = i*1.
        if k < k0:
            fall = k0 - k; look = P(STAND, n=(.30, -.10), f=(.02, .31), head=-.05) if fall > .55 else P(hip=.40, lean=-.20, n=(.14, -.34), f=(-.10, -.32), nf=(.13, 0), ff=(-.14, 0), head=-.45); shadow(c, x, GY + 14, h, .4 + .3*(fall < .7)); J = man(c, x, GY + 14, h, alive(look, t, i), 1, col=CC[i], lw=.078); y = GY - r*.93 - 40 - 2300*fall*max(.0, 1)*.62
            if fall < 1.3: heart(c, x, y, r, .2*fall); [ln(c, [(x + d, y - r*1.1), (x + d, y - r*1.1 - 260)], 7, (1, 1, 1, .35)) for d in (-70, 0, 70)]
            fall > .5 and name(c, i, x, J['head'][1] - 40, 34)
        else: crushed(c, i, x, t, h, r, k0, k); name(c, i, x, GY + 118, 38); dust(c, x, GY, t, b(k0), 14, i, (.8, .72, .86, 1), 190, .55); burst(c, x, GY - 40, t, b(k0), W1, 330, 16, i, .24)
    c.restore(); a = 1 - seg(k, 5.0, 5.3); text(c, 'SHE LEFT.', W/2, 210, 128, W1, font='Anton', sp=4, out=.07, a=a); text(c, 'WHO GETS UP?', W/2, 350, 128, rgb('#ff5a70'), font='Anton', sp=4, out=.07, a=a)
# ---------------------------------------------------------------- 2. OBSESSION runs after her
EDGE = 5150.
def taxi(c, x, y, t):
    y -= 3*abs(math.sin(t*17)); shp(c, [(x - 230, y - 40), (x - 226, y - 120), (x - 150, y - 132), (x - 96, y - 212), (x + 70, y - 212), (x + 132, y - 132), (x + 226, y - 116), (x + 234, y - 40)], rgb('#ffc93a'), 11); poly(c, [(x - 128, y - 134), (x - 86, y - 196), (x - 18, y - 196), (x - 18, y - 134)], rgb('#bfe4ff')); poly(c, [(x + 0, y - 134), (x + 0, y - 196), (x + 60, y - 196), (x + 104, y - 134)], rgb('#bfe4ff')); circ(c, x - 66, y - 158, 25, INK); circ(c, x - 66, y - 158, 19, rgb('#f3b7a0')); ln(c, [(x - 84, y - 168), (x - 92, y - 136)], 15, rgb('#2b2238')); box(c, x - 34, y - 238, 66, 24, W1, 5, INK, 7); [box(c, x - 220 + 34*j, y - 92, 17, 17, INK) for j in range(13)]; [(circ(c, x + d, y - 34, 42, INK), circ(c, x + d, y - 34, 20, rgb('#cfd6ea'))) for d in (-134, 138)]
def chain(c, a, z, sag, n=13):
    for w_, cc in ((15, INK), (7, rgb('#c3cbe0'))): c.set_dash([15, 11]) if w_ == 7 else c.set_dash([]); ln(c, [(lerp(a[0], z[0], u), lerp(a[1], z[1], u) + sag*4*u*(1 - u)) for u in [q/n for q in range(n + 1)]], w_, cc); c.set_dash([])
def s_obs(c, t):
    k = t/BT; e = k - 6; v = 640.; X = K(k, [(6, 0.), (12.3, EDGE - 58)], lambda u: u if u < .86 else .86 + .14*(1 - (1 - (u - .86)/.14)**2)); fall = max(0., k - 13.35); cam = min(X - 560, EDGE - 700) + 0*t; sx, sy = shks(t, [(b(12.3), 12, 7), (b(13.0), 20, 7)]); z = K(k, [(6, 1.22), (8, 1.12), (12, 1.10), (13, 1.20), (14.6, 1.20)]); dy = 260*ease(seg(k, 13.3, 14.3)); c.save(); c.translate(W/2 + sx, 1240 + sy); c.scale(z, z); c.translate(-W/2, -1240 - dy)
    street(c, t, cam + 0., lamps=k < 11); ex = EDGE - cam
    if ex < 1500:                                            # the road ends here
        vgrad(c, ex, GY - 34, 1500, 1400, [(0, rgb('#241c4a')), (1, rgb('#05040c'))]); shp(c, [(ex - 900, GY - 34), (ex, GY - 34), (ex - 24, GY + 90), (ex - 8, GY + 300), (ex - 60, GY + 620), (ex - 40, GY + 1300), (ex - 900, GY + 1300)], rgb('#33304a'), 11); [ln(c, [(ex - 30 - 30*(j % 3), GY + 60 + 120*j), (ex - 130 - 40*(j % 2), GY + 90 + 120*j)], 7, (0, 0, 0, .35)) for j in range(8)]; box(c, ex - 1200, GY - 34, 1190, 94, mixc(rgb('#2a2740'), W1, .06)); ln(c, [(ex - 1200, GY - 34), (ex - 2, GY - 34)], 10, INK); shp(c, [(ex - 250, GY - 34), (ex - 250, GY - 190), (ex - 236, GY - 190), (ex - 236, GY - 34)], rgb('#c3cbe0'), 6); shp(c, [(ex - 330, GY - 260), (ex - 243, GY - 350), (ex - 156, GY - 260), (ex - 243, GY - 170)], rgb('#ffc93a'), 9); ln(c, [(ex - 243, GY - 304), (ex - 243, GY - 246)], 14, INK); circ(c, ex - 243, GY - 216, 9, INK)
    tx = K(k, [(6, 900.), (7.6, 880.), (8.6, 960.), (10.4, 1900.), (15, 2500.)]); k < 10.4 and taxi(c, tx, GY + 10, t); k < 10 and [dust(c, tx - 240, GY + 6, t, b(6.2 + .5*j), 6, j, (.7, .66, .8, 1), 70, .5, vx=-160) for j in range(8)]
    mx = X - cam; h = 420.; hx = K(k, [(6, mx - 330), (12.2, mx - 330)]) if k < 12.3 else K(k, [(12.3, ex - 390), (13.05, ex + 130, ein)]) ; 
    if k < 12.25: hy = GY - 104 - 26*abs(math.sin(k*5.2)); hx = mx - 330; ha = -.35 + .25*math.sin(k*5.2)
    elif k < 13.05: hy = GY - 104; ha = -.2 + 2.6*seg(k, 12.3, 13.05)
    else: q = k - 13.05; hy = GY - 104 + 620*q*q; hx = ex + 130 + 40*q; ha = 2.4 + q
    if k < 11.9: p = P(gait(X, h, True, lean=.46), n=(.34, -.04 + .03*math.sin(t*20))); y = GY + 14
    elif k < 12.35: p = blend(SKID, SKID, 0); y = GY + 14
    elif k < 13.1: p = P(hip=.44, lean=-.16 + .06*math.sin(t*20), n=(.26, -.12 + .1*math.sin(t*26)), f=(-.26, -.12 - .1*math.sin(t*26)), nf=(.08, 0), ff=(-.10, 0), head=-.1); y = GY + 14      # phew
    else: p = P(hip=.42, lean=.9, n=(.10, -.35), f=(.0, -.36), nf=(-.2, .16), ff=(-.3, .06), head=-.3); q = max(0., k - 13.1); mx += 210*min(1, q*1.6); y = GY + 14 + 640*q*q
    wrist = (mx - .02*h, y - .52*h); chain(c, (hx + 40, hy - 60), wrist, 46 if k < 12.3 else 90*(1 - seg(k, 12.6, 13.1)))
    k < 13.1 and shadow(c, mx, GY + 14, h, .45); heart(c, hx, hy, 118, ha); J = man(c, mx, y, h, alive(p, t), 1, col=CC[0], lw=.070); k < 13.6 and name(c, 0, J['head'][0], J['head'][1] - 66)
    if k < 12.2: r = random.Random(int(t*24)); [ln(c, [(hx - 50 + r.uniform(-20, 20), GY), (hx - 50 - r.uniform(60, 190), GY - r.uniform(10, 120))], 5, rgb('#ffd27a')) for _ in range(6)]
    c.restore(); k < 12 and spd_(c, t)
def spd_(c, t): r = random.Random(int(t*30)); [ln(c, [(x, y), (x + L_, y)], 5, (1, 1, 1, .20)) for x, y, L_ in [(r.uniform(-200, W), r.uniform(560, 1500), r.uniform(200, 620)) for _ in range(12)]]
# ---------------------------------------------------------------- 3. ANGER throws it
AT = ((15.6, 16.0, 16.8), (17.6, 18.0, 18.7), (19.5, 19.9, 20.7))          # let go, wall, back in his face
def s_ang(c, t):
    k = t/BT; sx, sy = shks(t, [(b(q[1]), 16, 8) for q in AT] + [(b(q[2]), 32, 6) for q in AT]); z = K(k, [(14.4, 1.1), (15.4, 1.0), (19.2, 1.02), (20.7, 1.12), (22.4, 1.16)]); c.save(); c.translate(W/2 + sx, 1240 + sy); c.scale(z, z); c.translate(-W/2, -1240); street(c, t, 900., lamps=False)
    bx = 850; box(c, bx, -300, 700, GY + 266, rgb('#7a3a40'), 0, INK, 11); [[box(c, bx + 8 + 96*j - (48 if i % 2 else 0) + (0 if i % 2 == 0 or j else 48), -290 + 52*i, 88 - (48 if i % 2 and j == 0 else 0), 44, rgb(('#94484c', '#8a4046', '#9c5252')[(i*3 + j) % 3])) for j in range(5)] for i in range(34)]; box(c, bx - 16, -300, 26, GY + 266, rgb('#5a2a32'), 0, INK, 8)
    n_ = sum(1 for q in AT if k > q[1]); [ln(c, [(bx + 6, GY - 420), (bx + 40 + 50*math.cos(a + j), GY - 420 + 90*math.sin(a + j)), (bx + 40 + 130*math.cos(a), GY - 420 + 170*math.sin(a))], 7, INK) for j in range(n_) for a in (-1.2 + .5*j, -.3 + .4*j, .7 + .3*j, 1.3)]
    h = 430.; x0 = 330.; rs = (112., 160., 224., 330.); mode = 'hold'; i = n = 0; col = CC[1]
    for j, (a, w_, r_) in enumerate(AT):
        if k >= r_: n = j + 1
    last = AT[n - 1][2] if n else 14.0; nxt = AT[n] if n < 3 else None; r = rs[n]; rise = seg(k, last + .15, last + .62) if n else 1.
    if n == 3: crushed(c, 1, x0 + 40, t, h, r, last, k); name(c, 1, x0 + 40, GY + 130); hx = None
    else:
        a, w_, r_ = nxt; down = n > 0 and k < last + .25
        if down: q = seg(k, last, last + .25); p = blend(P(hip=.36, lean=-.75, n=(-.1, -.2), f=(-.2, -.1), nf=(.34, .10), ff=(.2, .16), head=-.4), P(hip=.10, lean=-.9, n=(-.1, .16), f=(-.2, .12), nf=(.40, .02), ff=(.34, .05), head=.1), q); hx, hy, an = x0 + 150 - 40*q, GY - r - 60 + 60*q, q
        elif k < a - .22: q = ease(rise if n else 1.); p = blend(P(hip=.24, lean=.8, n=(.24, .20), f=(.22, .22), nf=(.14, 0), ff=(-.14, 0), head=-.2), P(hip=.44, lean=-.05, n=(.12, -.34), f=(-.02, -.35), nf=(.12, 0), ff=(-.14, 0), head=-.1), q); hx, hy, an = lerp(x0 + 170, x0 + 24, q), lerp(GY - r*.93, GY - .80*h - r*1.08 - .20*h, q), .3 + 3*math.sin(t*40)*.01
        elif k < a: q = seg(k, a - .22, a); p = P(hip=.44, lean=lerp(-.28, .35, q), n=(lerp(-.06, .34, q), -.24), f=(lerp(-.12, .28, q), -.24), nf=(.20, 0), ff=(-.22, .02), head=0); hx, hy, an = lerp(x0 - 40, x0 + 190, q), GY - .95*h - r*lerp(1.0, .6, q), 0
        elif k < w_: q = seg(k, a, w_); p = P(hip=.42, lean=.42, n=(.34, -.02), f=(.28, .04), nf=(.24, 0), ff=(-.24, .02)); hx, hy, an = lerp(x0 + 190, bx - r*.8, q), lerp(GY - .95*h - r*.6, GY - 430, q), 4*q
        else: q = seg(k, w_, r_); r = lerp(rs[n], rs[n + 1], q); p = P(hip=.44, lean=-.15, n=(.24, -.22), f=(.20, -.18), nf=(.16, 0), ff=(-.18, 0), head=-.2); hx, hy, an = lerp(bx - r*.8, x0 + 120 + r*.2, q), lerp(GY - 430, GY - .62*h - 0*r, q) - 90*math.sin(PI*q), 4 - 7*q
        shadow(c, x0, GY + 14, h, .5); behind = k < a - .22 and not down
        J = anger(c, x0, GY + 14, h, p, t, 1, label=None, fl=.9, sh=False); heart(c, hx, hy, r, an); k > 14.5 and name(c, 1, x0 - 30 if hy > GY - 560 else x0 - 60, J['head'][1] - 120 if hy > GY - 700 and not (k < a and not down) else GY + 130)
    [burst(c, bx - 20, GY - 430, t, b(q[1]), W1, 260, 14, j, .22) for j, q in enumerate(AT)]; [burst(c, x0 + 60, GY - 260, t, b(q[2]), rgb('#ffd0a0'), 420, 18, j + 5, .26) for j, q in enumerate(AT)]; [debris(c, bx - 10, GY - 430, t, b(q[1]), 9, j, rgb('#94484c'), 520, 30, GY, 1., -.7) for j, q in enumerate(AT)]; dust(c, x0 + 40, GY, t, b(20.7), 18, 4, (.85, .7, .7, 1), 330, .7); c.restore()
# ---------------------------------------------------------------- 4. HOPE waits
def s_hope(c, t):
    k = t/BT; u = (k - 22.4)/7.8; yr = (k - 22.4)*.5; ph = yr % 1.; se = int(yr) % 4; L = .5 + .5*math.sin(2*PI*((k - 22.4) % 1.) - PI/2 + 1.2); z = K(k, [(22.4, 1.02), (30.2, 1.30)]); c.save(); c.translate(W/2, 1150); c.scale(z, z); c.translate(-W/2 - 0, -1150); street(c, t, 400., L*.9, lamps=False); x = 540.
    # the tree and its seasons
    ln(c, [(870, GY - 30), (856, GY - 330), (900, GY - 520)], 60, INK); ln(c, [(870, GY - 30), (856, GY - 330), (900, GY - 520)], 40, rgb('#6a4634')); ln(c, [(858, GY - 340), (760, GY - 520)], 40, INK); ln(c, [(858, GY - 340), (760, GY - 520)], 24, rgb('#6a4634')); lf = [rgb('#ff9ac0'), rgb('#4fae5f'), rgb('#f08a3a'), None][se]
    if lf: [circ(c, 830 + dx, GY - 610 + dy, r_ + 8, INK) for dx, dy, r_ in ((-130, 40, 120), (0, -60, 150), (140, 20, 126), (10, 60, 130))]; [circ(c, 830 + dx, GY - 610 + dy, r_, mixc(lf, W1, .08*j)) for j, (dx, dy, r_) in enumerate(((-130, 40, 120), (140, 20, 126), (10, 60, 130), (0, -60, 150)))]
    else: [ln(c, [(858, GY - 420), (858 + dx, GY - 640 + dy)], 16, INK) for dx, dy in ((-140, 60), (-40, -30), (70, -40), (170, 30))]
    # bench
    [box(c, x + d, GY - 116, 24, 132, rgb('#4a5272'), 0, INK, 8) for d in (-190, 160)]; box(c, x - 230, GY - 140, 460, 34, rgb('#a8683f'), 8, INK, 9); box(c, x - 230, GY - 330, 460, 40, rgb('#a8683f'), 8, INK, 9); box(c, x - 230, GY - 264, 460, 40, rgb('#a8683f'), 8, INK, 9); [box(c, x + d, GY - 340, 20, 210, rgb('#4a5272'), 0, INK, 7) for d in (-186, 164)]
    se == 3 and [box(c, x - 232, y0 - 18*ph, 464, 20*ph + 4, W1, 8, INK, 4) for y0 in (GY - 330, GY - 138)]
    h = 420.; st_ = seg(k, 26.4, 29.4); col = mixc(CC[2], rgb('#8f95a6'), ease(st_)); p = P(hip=.10, lean=.42, n=(.30, .10), f=(.22, .16), nf=(.30, -.28), ff=(.24, -.28), head=.62); p = alive(p, t*(1 - st_)); y = GY - 118
    J = man(c, x - 60, y, h, p, 1, col=col, lw=.074); hx, hy = J['nh']; on = k < 28.4; box(c, hx - 4, hy - 44, 30, 54, INK, 6); box(c, hx + 1, hy - 39, 20, 42, (.75, .92, 1, 1) if on else rgb('#2a3048'), 3); sh = J['sh']; heart(c, sh[0] - 66, sh[1] - 74, 122, -.42)
    if st_ > .25: q = seg(st_, .25, 1.); [ln(c, [(x - 70 + 30*j, y + 6), (x - 96 + 34*j + 14*math.sin(j*2), lerp(y, y - 150 - 40*(j % 3), q))], 10, rgb('#3f8a4a')) for j in range(5)]; [circ(c, x - 96 + 34*j + 14*math.sin(j*2) + dx, lerp(y, y - 150 - 40*(j % 3), q*f_), 11*q, rgb('#56b062')) for j in range(5) for f_, dx in ((.4, 9), (.7, -9), (1, 0))]
    if st_ > .5: hd = J['head']; [ln(c, a, 4, INK) for a in ([(hd[0] - 20, hd[1] - 30), (hd[0] - 4, hd[1] - 6), (hd[0] - 14, hd[1] + 14)], [(sh[0], sh[1] + 20), (sh[0] + 14, sh[1] + 50), (sh[0] - 4, sh[1] + 74)])]
    if k > 28.6: hd = J['head']; q = eout(seg(k, 28.6, 29.2)); bx, by = lerp(hd[0] + 420, hd[0] + 6, q), lerp(hd[1] - 420, hd[1] - 44, q); fl = math.sin(t*50)*(q < 1); circ(c, bx, by - 18, 25, INK); circ(c, bx, by - 18, 19, rgb('#5ab4ff')); circ(c, bx + 18, by - 38, 17, INK); circ(c, bx + 18, by - 38, 12, rgb('#5ab4ff')); shp(c, [(bx + 30, by - 42), (bx + 48, by - 36), (bx + 30, by - 31)], rgb('#ffb03a'), 4); shp(c, [(bx - 6, by - 26), (bx - 34, by - 30 - 26*fl), (bx - 10, by - 12)], rgb('#3a8ad0'), 5); circ(c, bx + 22, by - 41, 3, INK)
    name(c, 2, x - 20, J['head'][1] - 196 if False else GY + 130); r = random.Random(9)
    for j in range(46): fx, fy = (r.uniform(-60, 1140) + 40*math.sin(t*2 + j)), (r.uniform(0, 1700) + t*r.uniform(500, 900)*(1.8 if se == 1 else .55)) % 1700 - 100; (ln(c, [(fx, fy), (fx - 12, fy + 50)], 4, (.8, .9, 1, .5)) if se == 1 else circ(c, fx, fy, r.uniform(5, 10), W1 if se == 3 else lf))
    c.restore()
# ---------------------------------------------------------------- 5. DISCIPLINE uses it
def pushp(u): sh = lerp(.13, .30, u); return P(hip=lerp(.085, .185, u), lean=lerp(1.42, 1.16, u), n=(.05, sh), f=(.09, sh - .01), nf=(-.43, .0), ff=(-.45, .0), head=-.35)
REP = lambda k, a, z, per: sum(1 for q in np.arange(a, z, per) if k >= q)
def s_dis(c, t):
    k = t/BT; L = K(k, [(30.2, 0.), (46, .15), (50, .9), (54.4, 1.)]); m = K(k, [(30.2, 0.), (34, .02), (40, .38), (46, .82), (48, 1.), (55, 1.)]); sx, sy = shks(t, [(b(31.9), 16, 7), (b(48), 40, 5), (b(49.0), 20, 7)] + [(b(j), 7, 9) for j in (34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45)]); z = K(k, [(30.2, 1.12), (33, 1.22), (37.6, 1.10), (38, 1.16), (46, 1.14), (47.8, 1.24), (48.3, 1.0), (51, 1.06), (53, 1.36), (54.4, 1.40)]); fy = K(k, [(30, 1300.), (37.6, 1300.), (38, 1150.), (48, 1100.), (53, 1180.)]); c.save(); c.translate(W/2 + sx, fy - 60 + sy); c.scale(z, z); c.translate(-W/2, -fy); street(c, t, 120., L, lamps=k < 48); x = 540.
    if k < 37.8:                                             # push ups with it on his back
        u = K(k, [(30.2, 0.), (30.8, .0), (31.5, .55), (31.75, .5), (31.9, 0.), (32.6, 0.), (33.4, .5), (34, 1.)]) if k < 34 else .5 + .5*math.cos((k - 34)*2*PI); u = max(0, u); tr = (4*math.sin(t*50) if .1 < u < .9 and k < 34 else 0); h = 520.; r = lerp(150, 142, seg(k, 34, 38)); p = pushp(u); shadow(c, x, GY + 14, h*1.9, .5); y = GY + 14; J = buff(c, x - 40 + tr, y, h, p, m, False, 1, col=W1, shadow_=False); bx, by = (J['sh'][0] + J['hip'][0])/2, (J['sh'][1] + J['hip'][1])/2; heart(c, bx + tr - 8, by - r*.90 - 16, r, lerp(.10, -.16, u)); name(c, 3, x, GY + 130)
        for j in (31.9,): dust(c, x, GY, t, b(j), 14, 3, (.8, .76, .9, 1), 230, .6)
        sweat = random.Random(int(t*8)); 1.0 > u > .1 and [circ(c, J['head'][0] + sweat.uniform(-10, 60), J['head'][1] + sweat.uniform(-50, 40), 6, rgb('#9fe0ff')) for _ in range(3)]
    elif k < 42:                                             # squats
        d = .5 - .5*math.cos((k - 38)*2*PI); h = 640.; p = FP(hip=lerp(.46, .27, d), n=(.17, -.03), f=(-.17, -.03), nf=(lerp(.11, .17, d), 0), ff=(-lerp(.11, .17, d), 0)); p['ab'] = 1; r = 176; sh_ = GY + 14 - (p['hip'] + .30)*h; heart(c, x, sh_ - r*.35, r, .03*math.sin(t*3)); J = buff(c, x, GY + 14, h, p, m, True, 1, col=W1); name(c, 3, x, GY + 130)
    elif k < 48:                                             # overhead
        d = .5 + .5*math.cos((k - 42)*2*PI) if k < 46 else 1 - ease(seg(k, 46, 47.4)); tr = 4*math.sin(t*52)*(k > 46.4); h = 640.; dp = .14*seg(k, 46, 47.4); p = FP(hip=.46 - dp - .03*(1 - d), n=(lerp(.15, .10, d), lerp(-.127, -.35, d)), f=(-lerp(.15, .10, d), lerp(-.127, -.35, d)), nf=(.14, 0), ff=(-.14, 0), head=0); r = 172; sh_ = GY + 14 - (p['hip'] + .27)*h; J = buff(c, x + tr, GY + 14, h, p, m, True, 1, col=W1); heart(c, x + tr, sh_ + lerp(-.127, -.35, d)*h - r*.84, r, PI*ease(seg(k, 41.9, 42.25))); name(c, 3, x, GY + 130)
    else:                                                    # he throws it up, hits it, the rock breaks
        h = 640.; e = k - 48; h0 = GY + 14 - .73*h
        if e < 1.0: q = e; p = FP(hip=.47, n=(lerp(.07, .10, q), -.36), f=(-.07, lerp(-.36, -.05, seg(q, .5, .9))), nf=(.13, 0), ff=(-.13, 0)); hy = h0 - .355*h - 140 - 360*4*q*(1 - q)*.9; J = buff(c, x, GY + 14 - 40*math.sin(PI*clamp(q*1.4)), h, p, 1., True, 1, col=W1); heart(c, x, hy, 172, PI + PI*q)
        else:
            q = clamp((e - 1)/2.2); p = blend(FP(hip=.47, n=(.10, -.36), f=(-.16, .12), nf=(.13, 0), ff=(-.13, 0)), FP(hip=.46, n=(.12, -.04), f=(-.12, .30), nf=(.12, 0), ff=(-.12, 0)), ease(seg(e, 1.9, 2.8))); p = blend(p, FP(hip=.46, n=(-.03, .08), f=(-.13, .28), nf=(.12, 0), ff=(-.12, 0)), ease(seg(e, 3.5, 4.2))); J = buff(c, x, GY + 14, h, p, 1., True, 1, col=W1); hy0 = h0 - .355*h - 110; hx, hy = J['nh']; hop = (hy0 - 150*math.sin(PI*seg(e, 1, 2.0)), lerp(hy0, hy - 30, seg(e, 1, 2)))[1] - 190*math.sin(PI*seg(e, 1, 2.1)); live_x = lerp(x + 60, hx, seg(e, 1, 2)); pul = 1 + .16*math.exp(-((k % 1)*5))
            if e < 4.2: heart(c, live_x, hop if e < 2.1 else hy - 34, 40*pul, 0., 0., 0., 1.)
            else: heart(c, x + 26, GY + 14 - .665*h, 34*pul, 0., 0., 0., 1.)
            debris(c, x, hy0 - 20, t, b(49), 26, 3, HR, 900, 62, GY + 20, 2.2, 0.); debris(c, x, hy0 - 20, t, b(49), 16, 8, HRD, 700, 46, GY + 20, 2.2, 0.); burst(c, x, hy0, t, b(49), W1, 620, 22, 2, .34)
        name(c, 3, x, GY + 130)
    c.restore()
# ---------------------------------------------------------------- 6. he walks past
def s_walk(c, t):
    k = t/BT; e = k - 54.6; X = 430*e; cam = X - 470 + 40*ease(seg(k, 60.5, 64)); sx = 0; z = K(k, [(54.6, 1.24), (57, 1.12), (59.6, 1.22), (61, 1.18), (65, 1.08)]); c.save(); c.translate(W/2, 1240); c.scale(z, z); c.translate(-W/2, -1240); street(c, t, cam, 1.)
    bx = 960 - cam; h0 = 420.; y = GY - 118
    if -500 < bx < 1700:                                     # HOPE is still there
        [box(c, bx + d, GY - 116, 24, 132, rgb('#4a5272'), 0, INK, 8) for d in (-190, 160)]; box(c, bx - 230, GY - 140, 460, 34, rgb('#a8683f'), 8, INK, 9); box(c, bx - 230, GY - 330, 460, 40, rgb('#a8683f'), 8, INK, 9); [box(c, bx + d, GY - 340, 20, 210, rgb('#4a5272'), 0, INK, 7) for d in (-186, 164)]; J = man(c, bx - 60, y, h0, P(hip=.10, lean=.42, n=(.30, .10), f=(.22, .16), nf=(.30, -.28), ff=(.24, -.28), head=.62), 1, col=rgb('#8f95a6'), lw=.074); hx, hy = J['nh']; box(c, hx - 4, hy - 44, 30, 54, INK, 6); heart(c, J['sh'][0] - 66, J['sh'][1] - 74, 122, -.42); [ln(c, [(bx - 70 + 30*j, y + 6), (bx - 96 + 34*j, y - 150 - 40*(j % 3))], 10, rgb('#3f8a4a')) for j in range(5)]
    gx = 2240 - cam; near = seg(X, 1650, 2030); past = X > 2240                                    # she is back
    if -400 < gx < 1600: shadow(c, gx, GY + 14, 440, .4); p = blend(P(STAND, f=(-.12, .30)), P(STAND, n=(.32, -.02), f=(-.12, .30), lean=.10), near); J = girl(c, gx, GY + 14, 440, alive(p, t), None, 1 if past else -1, coat=rgb('#e2557a')); suit(c, gx + 84, GY + 14, 1.05)
    h = 540.; mx = X - cam; run = k > 60.8; D = X*1.0; p = gait(D, h) if not run else gait(D*1.0, h, True, lean=.22); shadow(c, mx, GY + 26, h, .5); J = buff(c, mx, GY + 26, h, P(p, hip=p['hip']), 1., False, 1, col=W1, shadow_=False); pul = 1 + .16*math.exp(-((k % 1)*5)); q = (lerp(J['sh'][0], J['hip'][0], .30) + 12, lerp(J['sh'][1], J['hip'][1], .30)); heart(c, *q, 30*pul, .1, 0., 0., 1.); c.restore()
SH_ = [(-1, s_hook), (b(6), s_obs), (b(14.4), s_ang), (b(22.4), s_hope), (b(30.2), s_dis), (b(54.6), s_walk)]
draw = timed(shots(SH_)); ED.HITS = []; ED.BEAT = BT; ED.DROP = 0.; ED.END = b(54); ED.SPEED = lambda t: 0.
if __name__ == "__main__":
    m = sys.argv[1]
    if m == 'pv':
        T = [b(float(x)) for x in sys.argv[2].split(',')]; n = int(sys.argv[3]) if len(sys.argv) > 3 else 6; w = 1920//n; ims = []
        for t in T: im = cv2.resize(s2.frame(draw, t), (w, w*16//9), interpolation=cv2.INTER_AREA); cv2.putText(im, f'{t/BT:.1f}', (5, 18), 0, .55, (0, 255, 255), 2); ims.append(im)
        while len(ims) % n: ims.append(np.zeros_like(ims[0]))
        cv2.imwrite('/tmp/pvl.jpg', np.vstack([np.hstack(ims[i:i + n]) for i in range(0, len(ims), n)]), [1, 88])
    if m == 'go': render(draw, DUR, '/home/claude/neon2/out3/Q_v.mp4'); print('video ok')
