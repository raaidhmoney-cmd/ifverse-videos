"""2. THE BILL CAME. One table, eight friends, one who stays. FUNK DE BELEZA 106 bpm: loud party, the music leaves with the friends, drop at 12.0."""
from people import *
B = .5662; D = 12.0; b = lambda k: D + k*B; DUR = b(35); GRADE.update(sh=(.0, -.01, .04), hi=(.09, .03, -.07), sat=1.10)
WAL, CLO = rgb('#5b2230'), rgb('#f0e4d2'); AMB = rgb('#ffbf6a')
def rest(c, t, L=1., own=0.):                                # the restaurant ; L = how much light is left
    m = lambda q: mixc(rgb(q), rgb('#0a0a16'), .82*(1 - L)); vgrad(c, -2600, -1700, 5200, 1700, [(0, m('#2a0f1c')), (.6, m('#6b2a36')), (1, m('#7d3a3c'))]); [box(c, -2600 + 200*k, -1700, 100, 1700, (1, .8, .6, .030*L + .006)) for k in range(26)]
    box(c, -2600, -330, 5200, 330, m('#4a2026'), 0, INK, 8); [box(c, -2580 + 200*k, -300, 160, 260, m('#5b2a2e'), 6, (*INK[:3], .8), 6) for k in range(26)]
    for k in range(-6, 7):                                   # pictures of food on the wall, windows with the night
        x = k*430 + 215
        if k % 2: outside(c, x - 100, -980, 200, 300, 'night', t); [box(c, *q, m('#c99a5a'), 0, INK, 6) for q in ((x - 116, -996, 232, 18), (x - 116, -690, 232, 18), (x - 116, -996, 18, 320), (x + 98, -996, 18, 320), (x - 7, -980, 14, 300))]
        else: box(c, x - 90, -930, 180, 180, m('#c99a5a'), 8, INK, 8); box(c, x - 70, -910, 140, 140, m('#f0e4d2'), 4, INK, 5); circ(c, x, -840, 46, m('#ffffff')); circ(c, x, -840, 32, m('#e0793c')); circ(c, x - 8, -848, 12, m('#ffcf5c'))
    vgrad(c, -2600, 0, 5200, 900, [(0, m('#3a1c1e')), (1, m('#120a10'))])
def lampz(c, xs, L, t, y=-820):
    for i, x in enumerate(xs):
        on = L(i, x) if callable(L) else L; ln(c, [(x, -1800), (x, y - 60)], 7, INK); on > .02 and cone(c, x, y + 10, 40, 60, 330, AMB, .30*on); shp(c, [(x - 74, y + 8), (x - 26, y - 66), (x + 26, y - 66), (x + 74, y + 8)], mixc(rgb('#d9762c'), rgb('#3a2a30'), 1 - on), 8); box(c, x - 40, y + 4, 80, 14, mixc((1, .95, .75, 1), rgb('#2a2230'), 1 - on), 6)
def cloth(c, x0, x1, L=1., top=-236):
    m = lambda q: mixc(rgb(q), rgb('#101020'), .74*(1 - L)); vgrad(c, x0, top + 22, x1 - x0, -top - 30, [(0, m('#e4d5bf')), (1, m('#a98f7c'))]); n = int((x1 - x0)/90)
    for k in range(n): x = x0 + 90*k; c.set_source_rgba(.35, .2, .2, .16); c.move_to(x + 30, top + 24); c.curve_to(x + 50, -120, x + 20, -60, x + 44, -8); c.line_to(x + 66, -8); c.curve_to(x + 50, -80, x + 66, -140, x + 52, top + 24); c.close_path(); c.fill()
    c.move_to(x0, -8); [c.curve_to(x0 + 90*k + 25, 14, x0 + 90*k + 65, 14, x0 + 90*k + 90, -8) for k in range(n)]; c.set_source_rgba(*INK); c.set_line_width(8); c.stroke(); box(c, x0 - 16, top, x1 - x0 + 32, 28, m('#fff6e6'), 6, INK, 9)
def plate(c, x, y, k=0, L=1.):
    m = lambda q: mixc(rgb(q), rgb('#101020'), .74*(1 - L)); c.save(); c.translate(x, y)
    if k % 4 == 0: box(c, -56, -12, 112, 14, m('#ffffff'), 7, INK, 6); c.new_sub_path(); c.arc(0, -12, 38, PI, 2*PI); c.close_path(); c.set_source_rgba(*m('#d9762c')); c.fill_preserve(); c.set_source_rgba(*INK); c.set_line_width(6); c.stroke()
    if k % 4 == 1: c.move_to(-20, -84); c.line_to(20, -84); c.line_to(14, -44); c.line_to(4, -36); c.line_to(4, -10); c.line_to(20, -2); c.line_to(-20, -2); c.line_to(-4, -10); c.line_to(-4, -36); c.line_to(-14, -44); c.close_path(); c.set_source_rgba(1, 1, 1, .4*L + .1); c.fill_preserve(); c.set_source_rgba(*INK); c.set_line_width(5); c.stroke(); poly(c, [(-17, -72), (17, -72), (13, -46), (4, -39), (-4, -39), (-13, -46)], m('#ffb03a'))
    if k % 4 == 2: box(c, -70, -12, 140, 14, m('#ffffff'), 7, INK, 6); [circ(c, x_, -24 - 6*(i % 2), 17, INK) for i, x_ in enumerate((-36, -12, 12, 36))]; [circ(c, x_, -24 - 6*(i % 2), 12, m('#e0533c') if i % 2 else m('#ffcf5c')) for i, x_ in enumerate((-36, -12, 12, 36))]
    if k % 4 == 3: box(c, -18, -110, 36, 108, m('#2f6b4a'), 10, INK, 6); box(c, -8, -146, 16, 40, m('#2f6b4a'), 4, INK, 6); box(c, -18, -76, 36, 40, m('#f0e4d2'), 2)
    c.restore()
ITEMS = ["STEAK x9 ........ $540", "WINE x7 ......... $610", "LOBSTER x4 ...... $380", "CAKE x9 ......... $126", "\"IT'S ON HIM\" ... $184"]
def receipt(c, x, y, s, rot=0., prog=1., curl=0.):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); hh_ = 640*prog + 60; pts = [(-190, 0)] + [(190, 0), (190, hh_)] + [(190 - 38*(k + 1), hh_ + (18 if k % 2 == 0 else 0)) for k in range(10)]; c.save(); c.translate(14, 16); poly(c, pts, (0, 0, 0, .35)); c.restore(); shp(c, pts, rgb('#fbf7ee'), 7); c.save(); c.rectangle(-190, 0, 380, hh_ - 6); c.clip(); text(c, "THE BILL", 0, 84, 66, INK, font="Anton", sp=3, out=0); ln(c, [(-160, 112), (160, 112)], 4, INK)
    [text(c, s_, 0, 172 + 62*i, 25, rgb('#3a3440'), font="DejaVu Sans Mono", sp=0, out=0) for i, s_ in enumerate(ITEMS)]; ln(c, [(-160, 460), (160, 460)], 4, INK); text(c, "TOTAL", -160, 524, 44, INK, font="Anton", sp=2, out=0, align=0); text(c, "$1,840", 160, 596, 84, rgb('#d8232f'), font="Anton", sp=2, out=0, align=1); c.restore(); c.restore()
def hand_(c, x, y, s, col, an=0.): glove(c, x, y, an, s, [.15, .2, .25, .3], col)
def top_(c, t, sl):                                          # looking down on the table
    vgrad(c, 0, 0, W, H, [(0, rgb('#efe2cd')), (1, rgb('#c9b196'))]); c.set_source_rgba(.75, .2, .2, .20); [c.rectangle(k*180, 0, 90, H) for k in range(7)]; c.fill(); [c.rectangle(0, k*180, W, 90) for k in range(11)]; c.fill(); j = 26*math.exp(-9*max(0, t - sl))*abs(math.sin((t - sl)*30)) if t > sl else 0
    for i, (x, y, r) in enumerate(((160, 330, 150), (930, 420, 170), (120, 1560, 165), (960, 1500, 150))): sx = 1 + j/200; circ(c, x + 12, y + 16 + j, r*sx, (0, 0, 0, .22)); circ(c, x, y - j, r + 6, INK); circ(c, x, y - j, r, W1); circ(c, x, y - j, r*.68, rgb('#ece6da')); circ(c, x, y - j, r*.48, [rgb('#d9762c'), rgb('#7aa84a'), rgb('#e0533c'), rgb('#ffcf5c')][i]); circ(c, x + 20, y - 14 - j, r*.16, [rgb('#ffe08a'), rgb('#e0533c'), rgb('#ffcf5c'), rgb('#b5452c')][i])
SL = .10
def s1(c, t):                                                # 0 slam
    z = 1.05 + .10*ease(t/1.5); sx, sy = shk(t, SL, 40, 7); c.save(); c.translate(W/2 + sx, H/2 + sy); c.scale(z, z); c.translate(-W/2, -H/2); top_(c, t, SL); u = eout(seg(t, -.08, SL)); k = lerp(1.9, 1.24, u); receipt(c, 545, 470 + 200*(1 - u), k, -.05, 1.); e_ = ein(seg(t, .55, 1.25)); hx_, hy_ = 700 + 700*e_, 1040 + 900*e_
    def wait_(q): [ln(q, [(hx_ + 60, hy_ + 70), (hx_ + 900, hy_ + 1050)], w_, c_) for w_, c_ in ((250, INK), (222, rgb('#171a28')))]; [ln(q, [(hx_ + 60, hy_ + 70), (hx_ + 96, hy_ + 112)], w_, c_) for w_, c_ in ((236, INK), (206, W1))]; hand_(q, hx_, hy_, 5.0, rgb('#e9b99a'), PI*1.24)
    act(c, wait_, cast=None, rim=(1, .85, .5, .8), d=(-7, -6)); burst(c, 560, 1000, t, SL, (1, 1, 1, 1), 700, 22, 1, .4); c.restore(); cap(c, t, "The bill came.", .12, 1.66, 1690, 116)
XS = [-1230, -960, -690, -420, 420, 690, 960, 1230]; EXC = ["\"My mom's calling!\"", "\"Bathroom!\"", "\"Forgot my wallet.\"", "\"Next time, bro.\"", "\"Left my phone...\"", "\"I only had water.\"", "\"My ride's here!\"", None]
ORD = [0, 1, 2, 3, 4, 5, 6]; TG = [1.70 + .72*i for i in range(7)]; BX = 1230                       # friend 7 is the one who stays
def seat(c, x, L=1.): m = mixc(rgb('#7d3a24'), rgb('#101020'), .7*(1 - L)); box(c, x - 74, -420, 148, 400, m, 22, INK, 9); box(c, x - 50, -396, 100, 150, mixc(m, W1, .12), 14, INK, 6)
SITB_ = P(hip=.30, lean=.03, n=(.16, .14), f=(.14, .16), nf=(.2, 0), ff=(.16, 0))
def party(c, t, L=1., cam=None, gone=True):
    rest(c, t, L); lt = (lambda i, x: L if L > .99 else L); lampz(c, [-1200, -720, -240, 240, 720, 1200], lt, t); [seat(c, x, L) for x in XS + [0]]
    def ppl(q):
        for i, x in enumerate(XS[:7]):
            g = t - TG[i] if gone else -9
            if g > .5: continue
            if g < -.45: pal(q, i, x, 0, P(SITB_, n=(.20, -.02 + .03*math.sin(t*5 + i))), F(o=1.1, m=1., mo=.45*(math.sin(t*9 + i) > 0)), 1 if x < 0 else -1, 560, t)
            elif g < 0: pal(q, i, x, 0, P(SITB_, n=(.1, .1)), F(o=1.3, b=.8, m=-.2, lx=-.5, mo=.3), 1 if x < 0 else -1, 560)
            else: d_ = -1 if x < 0 else 1; e = ein(g/.5); pal(q, i, x + d_*(30 + 1100*e), -30*abs(math.sin(g*18)), gait(900*g*1.6, 560, True), F(o=1.2, b=.3, m=.1), d_, 560)
    act(c, ppl, rim=(*AMB[:3], .8*L), d=(0, -8)); [dust(c, x, -200, t, TG[i], 12, i, (.95, .85, .7, 1), 150, .7, 0, .5) for i, x in enumerate(XS[:7]) if gone]
def sb2(c, t):                                               # they leave, one by one, on the beat
    i = min(6, max(0, int((t - 1.62)/.72))); u = ease(clamp((t - 1.62 - .72*i)/.30)); tx = lambda k: XS[ORD[k]]; x = lerp(tx(max(0, i - 1)), tx(i), u) if i else tx(0); c.save(); dx, dy = hh(t, 4); ca(c, x + (60 if x < 0 else -60) + dx, -390 + dy, 1.42); party(c, t); act(c, lambda q: me(q, 0, 0, SITB_, F(o=1.2, b=.9, m=-.3, lx=math.sin(t*6)), -1 if x < 0 else 1, 590, t, sh=False), rim=(*AMB[:3], .8), d=(0, -8)); buddy(c, BX, 0, SITB_, F(m=.0, lx=.3), -1, 570, t); cloth(c, -1500, 1500); [plate(c, -1400 + 150*k, -236, k) for k in range(20)]; c.restore()
    k = i; s_ = EXC[ORD[k]]; cap(c, t, [(s_, W1)], TG[k] - .02, TG[k] + .66, 420, 92)
QU = 6.75
def sb3(c, t):                                               # the lights go, the music goes
    q = t - QU; n = [clamp((t - (QU + .35 + .30*i))/.05) for i in range(6)]; od = [0, 5, 1, 4, 2, 3]; Lm = {od[i]: 1 - n[i] for i in range(6)}; Lm[3] = 1.; Lg = lerp(1, .10, ease(seg(q, .3, 2.0))); z = lerp(1.02, 1.30, ease(q/3.)); c.save(); dx, dy = hh(t, 3); ca(c, lerp(-60, 20, ease(q/3)) + dx, -380 + dy, z); rest(c, t, Lg); xs = [-1200, -720, -300, 0, 720, 1200]; lampz(c, xs, lambda i, x: 1. if x == 0 else Lm.get(i, 0), t); [seat(c, x, Lg) for x in XS + [0]]
    f = fmix(F(o=1.1, b=.8, m=-.4, lx=.8), F(o=.7, b=1.2, m=-.7, ly=.8), seg(q, .8, 1.8)); op = seg(q, 1.5, 1.8)
    act(c, lambda k: me(k, 0, 0, P(SITB_, head=lerp(0, .22, seg(q, .8, 1.8)), n=(lerp(.16, .13, op), lerp(.14, .04, op)), f=(.13, lerp(.16, .05, op))), f, 1, 590, t, sh=False), rim=(*AMB[:3], .95), d=(0, -9)); cloth(c, -1500, 1500, lerp(1, .42, 1 - Lg)); [plate(c, -1400 + 150*k, -236, k, Lg) for k in range(20) if abs(-1400 + 150*k) > 120 or k % 4 == 1]
    if op > 0:                                               # the wallet: one moth
        c.save(); c.translate(86, -262); shp(c, [(-58, -36*op), (0, -10), (58, -36*op), (58, 18), (0, 30), (-58, 18)], rgb('#6b4030'), 7); c.restore(); e = max(0, q - 1.8); mx, my = 86 + 60*math.sin(e*3), -300 - 150*e; w = 16*abs(math.sin(t*26)) + 4; [poly(c, [(mx, my), (mx + s_*w, my - 14), (mx + s_*w, my + 12)], rgb('#cfc3a8')) for s_ in (-1, 1)]
    c.restore(); cap(c, t, "Eight friends came.", QU + .1, QU + 1.55, 1600, 88); cap(c, t, [("Then came ", W1), ("the bill.", RED)], QU + 1.62, 9.75, 1600, 92)
CO = 9.8
def sb4(c, t):                                               # one chair scrapes
    q = t - CO; c.save(); dx, dy = hh(t, 3); u = ease(seg(q, .25, 1.0)); ca(c, lerp(40, 150, u) + dx, -400 + dy, 1.55); rest(c, t, .10); lampz(c, [0, 330], lambda i, x: 1. if i == 0 else seg(q, .3, .4), t); [seat(c, x, .3) for x in (0, 420)]; x = lerp(700, 300, u)
    act(c, lambda k: (me(k, 0, 0, SITB_, fmix(F(o=.7, b=1.1, m=-.7, ly=.8), F(o=1.2, b=.8, m=.1, lx=1., ly=-.2), seg(q, .2, .5)), 1, 590, t, sh=False), buddy(k, x, 0, P(gait(x*1.2, 570), n=(.22, .04)) if u < 1 else P(UP, n=(.30, lerp(.0, .14, seg(q, 1.0, 1.15))), lean=.12), F(o=1.05, b=.4, m=.5, lx=.8), -1, 590, t)), rim=(*AMB[:3], .95), d=(0, -9)); cloth(c, -1500, 1500, .8); [plate(c, -1400 + 150*k, -236, k, .5) for k in range(20) if not -60 < -1400 + 150*k < 260]; cl = q - 1.12
    if cl > 0: [(circ(c, 130 + (i*37 % 90) - 20, -248 - 9*(i % 3) - 60*abs(math.sin(min(1, cl*2.2 - i*.05)*PI))*(cl < .5), 13, INK), circ(c, 130 + (i*37 % 90) - 20, -248 - 9*(i % 3) - 60*abs(math.sin(min(1, cl*2.2 - i*.05)*PI))*(cl < .5), 9, GOLD)) for i in range(9)]
    c.restore(); cap(c, t, [("\"I've got ", rgb('#a8eebb')), ("12 dollars", GOLD), (".\"", rgb('#a8eebb'))], CO + 1.05, D - .02, 1600, 88)
# ---- D : one long move to the right, two people pushing the same work through the years
def kitchen(c, x, t):
    box(c, x - 760, -1500, 1520, 1500, rgb('#2f5d6b')); [box(c, x - 760 + 95*i, -1500 + 95*j, 89, 89, rgb('#3a7080') if (i + j) % 2 else rgb('#356877')) for i in range(16) for j in range(16)]; box(c, x - 760, 0, 1520, 900, rgb('#1b3038'))
    ln(c, [(x - 60, -1500), (x - 60, -900)], 7, INK); shp(c, [(x - 140, -830), (x - 90, -910), (x - 30, -910), (x + 20, -830)], rgb('#c9d2da'), 8); cone(c, x - 60, -824, 60, 60, 420, (1, .97, .85), .30)
def stack(c, x, n, t, sw=1.):
    for i in range(n): dx = 9*math.sin(i*.6 + t*3)*sw*i/n*2.4; box(c, x - 74 + dx, -258 - 24*i, 148, 20, W1 if i % 3 else rgb('#d6e6ee'), 10, INK, 6)
def sk(c, t):                                                # dishes
    q = t - D; c.save(); dx, dy = hh(t, 4); sx, sy = shk(t, D, 26, 6); ca(c, lerp(-60, 60, ease(q/4)) + dx + sx, -430 + dy + sy, lerp(1.42, 1.26, ease(q/1.))); kitchen(c, 0, t); stack(c, -330, int(lerp(26, 12, seg(q, 0, 4))), t); stack(c, 390, int(lerp(2, 20, seg(q, 0, 4))), t); kid_(c, 24, -120, 1., -1, t, F(o=1.2, m=.8, bh=.6)) if 2.2 < q < 3.3 else None
    fly = (q/(2*B)) % 1.; wa = lambda s_: P(UP, lean=.18, n=(.22 + .04*math.sin(t*14 + s_), .16 + .03*math.cos(t*14 + s_)), f=(.20 - .04*math.sin(t*14 + s_), .18), head=.12*math.sin(t*2*PI/(2*B)))
    act(c, lambda k: (me(k, -160, 40, wa(0), F(o=1., m=1., mo=.5*(math.sin(t*7) > 0), lx=.5, happy=1. if q > 1.4 else 0), 1, 600, t, sh=False), buddy(k, 200, 40, wa(2), F(o=1., m=1., mo=.5*(math.sin(t*8 + 1) > 0), happy=1. if q > 2.2 else 0), -1, 580, t)), rim=(1, .97, .85, .9), d=(0, -8)); box(c, -260, -240, 560, 330, rgb('#9fb0bd'), 10, INK, 10); box(c, -230, -214, 500, 26, rgb('#6f8391'), 8); r = random.Random(3)
    for i in range(46): u = (t*r.uniform(.3, .8) + r.random()) % 1; x = r.uniform(-240, 280); y = -240 - 26*math.sin(i) - u*r.uniform(0, 330)*(i % 3 == 0); R = r.uniform(12, 40)*(1 - .5*u*(i % 3 == 0)); circ(c, x, y, R + 3, (*INK[:3], .5)); circ(c, x, y, R, (.93, .98, 1, .95)); circ(c, x - R*.3, y - R*.3, R*.25, W1)
    px, py = lerp(-150, 330, fly), -330 - 420*math.sin(PI*fly); c.save(); c.translate(px, py); c.rotate(fly*7); c.scale(1, .5 + .5*abs(math.cos(fly*9))); circ(c, 0, 0, 62, INK); circ(c, 0, 0, 54, W1); circ(c, 0, 0, 34, rgb('#d6e6ee')); c.restore(); c.restore(); cap(c, t, "So they washed dishes.", D + .1, D + 2.2, 1660, 88); cap(c, t, [("Both", GOLD), (" of them.", W1)], D + 2.3, b(8) - .02, 1660, 96)
T3 = b(8)                                                    # 16.53
WX = lambda t: K(t, [(T3, 0.), (T3 + 6*B, 2300., lin), (T3 + 9*B, 3150., eout)])
def years(c, t):
    X = WX(t); q = t - T3; z = 1.12; md = ('rain', 'dawn', 'day', 'sunset'); i = min(3, int(q/(2*B) + 1e-6)); a = md[i]; u = seg(q - i*2*B, 1.55*B, 2*B) if i < 3 else 0; n = md[min(3, i + 1)]; cam = Cam(X, 60, z); city(c, cam, a, n, u, road=True); c.save(); cam.apply(c); x = X
    # the shop that grows : cart -> stall -> shop -> restaurant, always beside them
    g = i; bx = x + 190; pop = back(seg(q, g*2*B, g*2*B + .28)); c.save(); c.translate(bx, 40); c.scale(1 if g == 0 else lerp(.86, 1, pop), 1 if g == 0 else lerp(.7, 1, pop)); wh = X/60.
    if g == 0: box(c, -170, -250, 340, 150, rgb('#d8783a'), 10, INK, 10); [poly(c, [(-190 + 76*k, -470), (-114 + 76*k, -470), (-114 + 76*k, -420), (-190 + 76*k, -420)], W1 if k % 2 else rgb('#e0533c')) for k in range(5)]; ln(c, [(-190, -470), (190, -470), (190, -420), (-190, -420)], 8, INK, True); [ln(c, [(s_, -420), (s_, -250)], 10, INK) for s_ in (-160, 160)]; text(c, "SOUP $2", 0, -158, 60, W1, font="Anton", sp=3, out=.05); [wheel_(c, s_, -52, 58, wh) for s_ in (-110, 110)]
    if g == 1: box(c, -210, -560, 420, 540, rgb('#e8c27a'), 8, INK, 10); [poly(c, [(-240 + 80*k, -480), (-160 + 80*k, -480), (-150 + 78*k, -400), (-232 + 78*k, -400)], W1 if k % 2 else rgb('#3a8f7a')) for k in range(6)]; box(c, -170, -390, 340, 190, rgb('#4a2a20'), 6, INK, 9); box(c, -190, -210, 380, 24, rgb('#7d4a2a'), 4, INK, 8); text(c, "TWO BOWLS", 0, -500, 62, INK, font="Anton", sp=3, out=0)
    if g >= 2: w = 330 if g == 2 else 420; hh_ = 760 if g == 2 else 980; box(c, -w, -hh_, 2*w, hh_ + 10, rgb('#7a3040') if g == 3 else rgb('#5f7f9c'), 6, INK, 11); [box(c, -w + 40 + 150*k, -hh_ + 220, 110, 150, (1, .86, .55, 1), 6, INK, 8) for k in range(int((2*w - 60)/150))]; box(c, -w + 40, -330, 2*w - 260, 250, (1, .88, .60, 1), 6, INK, 9); box(c, w - 190, -370, 140, 380, rgb('#4a2a20'), 6, INK, 9); box(c, -w + 30, -hh_ + 50, 2*w - 60, 120, INK, 14, INK, 6); text(c, "TWO BOWLS", 0, -hh_ + 146, 100 if g == 3 else 84, GOLD, font="Anton", sp=6, out=0)
    c.restore(); shoeh = X*1.
    if g < 1: pose = lambda s_: P(gait(X + s_, 540, lean=.20), n=(.26, .06), f=(.24, .08))
    else: pose = lambda s_: P(gait(X + s_, 540))
    lx = 0 if g < 1 else -40
    act(c, lambda k: (buddy(k, x - 330 + lx*2, 60, pose(120), F(o=.7 if g == 0 else 1, b=-.3 if g == 0 else 0, m=.3 + .7*(g > 0), happy=float(g == 3)), 1, 540, t, 'chef' if g else 'beanie'), me(k, x - 150 + lx*2, 60, pose(0), F(o=.7 if g == 0 else 1, b=-.4 if g == 0 else 0, m=.2 + .8*(g > 0), happy=float(g == 3)), 1, 555, t)), rim=((.8, .9, 1, .7) if g == 0 else (1, .85, .5, .9)), d=(-7, -4)); c.restore()
    if a == 'rain' or n == 'rain': rain(c, t, .8*(1 - u)); mirror(c, 1400, .30, 400, 6, t)
    speedlines(c, t, .14, 3, 14, 200, 1700); [flash(c, t, T3 + 2*B*k, .35, .10) for k in (1, 2, 3)]; cap(c, t, [("One pushed. ", W1), ("One pulled.", rgb('#a8eebb'))], T3 + .05, T3 + 3.8*B, 1660, 84); cap(c, t, [("Every ", W1), ("single", GOLD), (" day.", W1)], T3 + 4*B, T4 - .02, 1660, 92)
def wheel_(c, x, y, r, an): circ(c, x, y, r + 5, INK); circ(c, x, y, r, rgb('#5d3b28')); circ(c, x, y, r*.74, rgb('#d9a66b')); [ln(c, [(x - r*.8*math.cos(an + k*PI/4), y - r*.8*math.sin(an + k*PI/4)), (x + r*.8*math.cos(an + k*PI/4), y + r*.8*math.sin(an + k*PI/4))], 7, rgb('#5d3b28')) for k in range(4)]; circ(c, x, y, r*.18, INK)
T4 = b(17)                                                   # 21.6 they are back
def small(c, L=1.): box(c, -190, -240, 380, 26, rgb('#fff6e6'), 8, INK, 9); vgrad(c, -170, -214, 340, 150, [(0, rgb('#e4d5bf')), (1, rgb('#b89c86'))]); box(c, -170, -214, 340, 150, (0, 0, 0, 0), 0, INK, 8); box(c, -16, -64, 32, 70, rgb('#5d3b28'), 0, INK, 7); box(c, -90, -6, 180, 18, rgb('#5d3b28'), 8, INK, 7)
def peek(c, t, u=1.):                                        # noses against the glass
    c.save(); c.rectangle(-315, -980, 200, 300); c.clip(); [pal(c, i, x_, lerp(-160, -420, u) + 10*math.sin(t*5 + i), P(CHEER, n=(.10, -.10), f=(-.10, -.12)), F(o=1.2, b=1., m=-.5, lx=1., ly=.6), 1, 470, t) for i, x_ in ((4, -300), (1, -250), (0, -190), (5, -135))]; c.set_source_rgba(.5, .7, 1, .16); c.paint(); c.restore(); [box(c, *q, rgb('#c99a5a'), 0, INK, 6) for q in ((-331, -996, 232, 18), (-331, -690, 232, 18), (-331, -996, 18, 320), (-117, -996, 18, 320), (-222, -980, 14, 300))]
def sback(c, t):
    q = t - T4; c.save(); dx, dy = hh(t, 4)
    if t < b(22):                                            # the door bursts open, all seven of them
        ca(c, lerp(-40, 30, ease(q/2.8)) + dx, -380 + dy, 1.14); rest(c, t); lampz(c, [-480, 0, 480], 1., t); box(c, -330, -760, 660, 770, rgb('#0e1a38'), 8, INK, 14); outside(c, -310, -740, 620, 740, 'night', t); u = ease(seg(q, 0, .45)); [box(c, x0_ if s_ < 0 else x0_, -760, 330*(1 - .72*u), 770, rgb('#7d3a24'), 6, INK, 10) for s_, x0_ in ((-1, -330), (1, 330 - 330*(1 - .72*u)))]
        def crowd(k): [pal(k, i, lerp(x_*.35, x_, ease(seg(q, .1, .7))), 40 + 14*(i % 2) - 34*abs(math.sin(q*7 + i))*(q > .4), P(CHEER, n=(.20, -.28), f=(-.18, -.26)), F(o=1.15, m=1., mo=.8*(math.sin(t*11 + i*2) > -.3)), 1 if x_ < 0 else -1, 500 + 14*(i % 3), t) for i, x_ in ((3, -250), (4, 260), (6, 20), (0, -430), (1, 420), (2, -130), (5, 140))]
        act(c, crowd, rim=(*AMB[:3], .9), d=(0, -8), cast=(960 + (52 + 380)*1.14, .5, .22, .4)); c.restore(); cap(c, t, "\"BROOO!\"", T4 + .2, T4 + 1.35, 1640, 120); cap(c, t, "\"We always believed in you!\"", T4 + 1.4, b(22) - .02, 1640, 84)
    else:                                                    # a small table: two chairs
        e = t - b(22); ca(c, lerp(0, 20, e/2) + dx, -360 + dy, lerp(1.62, 1.36, ease(e/1.6))); rest(c, t); peek(c, t, seg(e, .3, .7)); lampz(c, [0], 1., t); [seat(c, x_) for x_ in (-250, 250)]; L_ = seg(e, .5, 1.)
        act(c, lambda k: (me(k, -235, 0, P(SITB_, hip=.32), fmix(F(o=1., m=.1, lx=1.), F(o=.9, m=.8, b=-.2, lx=1), L_), 1, 560, t, sh=False), buddy(k, 235, 0, P(SITB_, hip=.32), fmix(F(o=1.1, b=.4, m=.0), F(o=1., m=1., happy=0), L_), -1, 545, t, 'chef')), rim=(*AMB[:3], .9), d=(0, -8)); small(c); plate(c, -80, -240, 0); plate(c, 80, -240, 0); plate(c, 0, -240, 1); c.restore(); cap(c, t, [("\"Sorry. Table for ", W1), ("two.", GOLD), ("\"", W1)], b(22) + .25, b(27) - .03, 1640, 88)
RIP = b(27) + 2.95
def send(c, t):                                              # and the bill comes again - now they fight over it
    q = t - b(27); c.save(); dx, dy = hh(t, 4); tug = 46*math.sin(q*2*PI/(1.5*B))*seg(q, .5, .9); ca(c, dx, -400 + dy, lerp(1.45, 1.70, ease(q/4.))); rest(c, t); peek(c, t); lampz(c, [0], 1., t); [seat(c, x_) for x_ in (-250, 250)]; g = seg(q, .35, .6); n_ = (lerp(.16, .32, g), lerp(.14, -.04, g))
    act(c, lambda k: (me(k, -235 + tug*.4, 0, P(SITB_, hip=.34, lean=-.06*math.sin(q*5)*g + .06, n=n_, f=(n_[0] - .02, n_[1] + .04)), F(o=1., m=1., mo=.55*(math.sin(t*9) > 0), happy=1.*(q > 1.5)), 1, 560, t, sh=False), buddy(k, 235 + tug*.4, 0, P(SITB_, hip=.34, lean=.06*math.sin(q*5)*g + .06, n=n_, f=(n_[0] - .02, n_[1] + .04)), F(o=1., m=1., mo=.55*(math.sin(t*9 + 2) > 0), happy=1.*(q > 2.2)), -1, 545, t, 'chef')), rim=(*AMB[:3], .9), d=(0, -8)); small(c); y_ = lerp(-760, -470, ease(seg(q, 0, .35))); e2 = max(0, t - RIP)
    if t < RIP: receipt(c, tug, y_, .30, .10*math.sin(q*6)*g, .92)
    else:
        for s_ in (-1, 1): c.save(); c.translate(s_*(16 + 34*eout(e2/.25)), y_ - 14*eout(e2/.2)); c.rotate(s_*.22*eout(e2/.25)); c.move_to(0, -30); [c.line_to(9*(-1)**k, 24*k) for k in range(11)]; c.line_to(s_*120, 240); c.line_to(s_*120, -30); c.close_path(); c.clip(); receipt(c, 0, 0, .30, 0, .92); c.restore()
        debris(c, 0, -400, t, RIP, 14, 3, W1, 380, 18, None, 1., 0, 900)
    c.restore(); cap(c, t, [("RRRIP. ", W1), ("Half each.", GOLD)], RIP + .04, RIP + 1.15, 420, 100)
    cap(c, t, "\"I got it.\"", b(27) + .55, b(27) + 1.5, 420, 100); cap(c, t, [("\"No. ", rgb('#a8eebb')), ("I", GOLD), (" got it.\"", rgb('#a8eebb'))], b(27) + 1.55, RIP - .02, 420, 100); cap(c, t, [("Who stayed for ", W1), ("yours?", GOLD)], RIP + .35, DUR - .24, 1640, 96)
    e = seg(t, DUR - .22, DUR)
    if e > 0: c.save(); c.translate(W/2, 700); k = lerp(.5, 2.2, ein(e)); receipt(c, 0, -330*k, k, -.05*e, 1.); c.restore()
SH = [(0, s1), (1.62, sb2), (QU, sb3), (CO, sb4), (D, sk), (T3, years), (T4, sback), (b(27), send)]
CUTS[:] = [(1.62, 'u'), (QU, 'o'), (CO, 'z'), (D, 'l'), (T3, 'l'), (T4, 'z'), (b(22), 'z'), (b(27), 'z')]
draw = shots(SH); ED.HITS = [RIP]; ED.BEAT = B; ED.DROP = 0.; ED.END = 999
def snd(out):
    s = Snd(DUR); s.noise(.2, QU, .05, 250, 2400); s.evs([('impact', SL, 1.), ('clank', SL + .02, .9), ('thud', SL, 1.)]); [s.evs([('pop', TG[i] - .05, .6), ('whoosh', TG[i], .7), ('step', TG[i] + .12, .7), ('step', TG[i] + .26, .7)]) for i in range(7)]
    [s.ev('click', QU + .35 + .30*i, 1.) for i in range(5)]; s.tone(QU + .2, 2.4, 110, 104, .10, dec=1.); s.evs([('pop', QU + 1.55, .5), ('swoosh_up', QU + 1.8, .25), ('clank', CO + .1, .3), ('step', CO + .4, .8), ('step', CO + .75, .8)]); [s.ev('coin', CO + 1.1 + .06*i, .5) for i in range(6)]; s.ev('riser', D - 1.0, .6)
    s.evs([('impact', D, 1.)]); s.noise(D, T3, .05, 1500, 7000); [s.ev('clank', D + B*k, .28) for k in range(1, 8)]; [s.ev('whoosh', D + 2*B*k, .35) for k in range(4)]; [s.evs([('impact', T3 + 2*B*k, .6), ('whoosh', T3 + 2*B*k - .1, .5)]) for k in range(4)]; s.noise(T3, T3 + 2*B, .16, 700, 8000, .05, .1)
    s.evs([('door', T4, 1.), ('ding', b(22), .3), ('whoosh', b(22) - .1, .6), ('door', b(22) + .1, .7), ('pop', b(27) + .35, .8), ('whoosh', RIP, .9), ('click', RIP, .8), ('pop', RIP + .02, .8), ('swoosh_up', DUR - .35, .8)]); s.noise(T4, b(22), .06, 400, 3000, .05, .1)
    s.noise(RIP, RIP + .22, .5, 1200, 9000, .01, .1)
    s.mix('816f2', 54.41 - D, out, [(0, 1.), (6.4, 1.), (7.2, 1.25), (10.6, 1.2), (11.9, 1.), (12, 1.), (DUR, 1.)])
main(draw, DUR, '2 - The Bill Came', snd)
