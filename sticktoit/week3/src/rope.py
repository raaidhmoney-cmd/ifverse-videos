"""7. FIVE FRIENDS HELD HIS ROPE. ONE DIDN'T LET GO. Funk Universo slowed 92.5 bpm; quiet at "Let go!", drop at 12.4 on "You didn't."
x = 0 is the lip of the cliff, the ground lies left of it at y = 0, the drop is on the right."""
from people import *
B = .6485; D = 12.4; b = lambda k: D + k*B; DUR = b(30); DOF['r'] = 2.2; GRADE.update(sh=(-.03, .0, .07), hi=(.09, .02, -.06), sat=1.14)
RX = 86; TAN = rgb('#e3b26a'); Hm = 540; Hb = 440
HANG = P(hip=.46, lean=.0, n=(.06, -.352), f=(.06, -.262), nf=(.02, .0), ff=(-.07, .05), head=-.12)
PULL = P(hip=.38, lean=-.42, n=(.33, .02), f=(.24, .06), nf=(.24, .0), ff=(-.02, .0), head=.35)
_bud = buddy
def buddy(c, x, y, p, f, *a, **k): f = dict(f); f['ly'] = 1.7 + .5*f['ly']; f['o'] = min(f['o'], .95); return _bud(c, x, y, p, f, *a, **k)      # his eyes sit below the hat
def mm(a, b_, u): return mixc(rgb(a), rgb(b_), clamp(u))
def rope(c, pts, w=15, a=1.):
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    def pth(): c.new_path(); c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]
    pth(); c.set_source_rgba(*INK[:3], a); c.set_line_width(w + 9); c.stroke(); pth(); c.set_source_rgba(*TAN[:3], a); c.set_line_width(w); c.stroke(); c.set_line_cap(cairo.LINE_CAP_BUTT); c.set_dash([w*.42, w*.75], 0); pth(); c.set_source_rgba(.45, .27, .10, .75*a); c.set_line_width(w*.92); c.stroke(); c.set_dash([])
def sky_(c, t, u=0., cy=0.):
    """u: 0 night .. 1 sunrise; cy = camera height in the world"""
    vgrad(c, 0, 0, W, H, [(0, mm('#0d1433', '#4468b8', u)), (.45, mm('#2a3a72', '#ff9d6b', u)), (.8, mm('#4d5a94', '#ffd592', u)), (1, mm('#6b74ac', '#ffe9b8', u))]); r = random.Random(4); [circ(c, r.uniform(0, W), r.uniform(0, 1000), r.uniform(1.5, 3.6), (1, 1, 1, (1 - u)*r.uniform(.3, .9)*(.7 + .3*math.sin(t*3 + i)))) for i in range(46)]
    if u > .3: circ(c, 760, 860 - cy*.02, 150, (1, .96, .8, (u - .3)/.7))
    elif u < .2: (c.push_group(), circ(c, 830, 330, 74, (1, .98, .88, .95)), c.set_operator(cairo.OPERATOR_DEST_OUT), circ(c, 804, 314, 66, (0, 0, 0, 1)), c.set_operator(cairo.OPERATOR_OVER), c.pop_group_to_source(), c.paint())
    for lay in range(4):
        q = random.Random(11 + lay); base = 1090 + 200*lay - cy*(.10 + .07*lay); c.move_to(-60, H + 40); n = 9
        for i in range(n + 1): x = -60 + 1200*i/n; c.line_to(x, base - q.uniform(20, 250 - 30*lay)); c.line_to(x + 66, base + q.uniform(0, 60))
        c.line_to(W + 60, H + 40); c.close_path(); c.set_source_rgba(*mixc(mm('#4a5690', '#d98a86', u), mm('#121a3a', '#6a3f5e', u), lay/3.)); c.fill(); [shade(c, (q.uniform(-200, 1300) + t*(8 + 5*lay)) % 1500 - 200, base + q.uniform(40, 150), 330, mm('#8d9ad0', '#ffe2b8', u), .26, ry=60) for _ in range(4)]
def cliff(c, u=0., y1=5200):
    q = random.Random(9); P_ = [(-5200, 0), (RX - 24, 0), (RX - 4, 26), (RX - 26, 84), (RX - 78, 150), (RX - 110, 260)]; y = 260
    while y < y1: y += q.uniform(90, 200); P_.append((RX - 116 + q.uniform(-46, 34), y))
    P_ += [(-5200, y1)]; c.move_to(*P_[0]); [c.line_to(*p) for p in P_[1:]]; c.close_path(); g = cairo.LinearGradient(0, 0, 0, 1500); g.add_color_stop_rgba(0, *mm('#4b5278', '#b97b62', u)); g.add_color_stop_rgba(.4, *mm('#2c3258', '#7f4c4c', u)); g.add_color_stop_rgba(1, *mm('#1a1f3e', '#4e2f3f', u)); c.set_source(g); c.fill_preserve(); c.set_source_rgba(*INK); c.set_line_width(12); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke(); [ln(c, [P_[i], P_[i + 1]], 7, (*mm('#aab6ff', '#ffd9a0', u)[:3], .55)) for i in range(1, 5)]
    for i in range(90): x = RX - 170 - abs(q.gauss(0, 420)); y = q.uniform(90, min(y1, 4600)); L = q.uniform(40, 130); ln(c, [(x, y), (x + L*.5, y + L*.3), (x + L*.4, y + L)], 6, (0, 0, .03, .26)); ln(c, [(x + 7, y + 5), (x + L*.5 + 7, y + L*.3 + 5)], 4, (1, 1, 1, .07))
    box(c, -5200, -9, 5200 + RX - 26, 20, mm('#7d8ac0', '#ffc88e', u), 6, INK, 6); [ln(c, [(x, -8), (x + q.uniform(-10, 10), -8 - q.uniform(14, 34))], 5, mm('#38477c', '#7a5a3c', u)) for x in [q.uniform(-3000, RX - 60) for _ in range(90)]]
def lipro(xe, ye, y1, sag=0.):
    """rope from a hand at (xe, ye) over the lip straight down to y1"""
    return [(xe, ye), (lerp(xe, RX - 40, .5), lerp(ye, -20, .5) + sag), (RX - 36, -20), (RX - 8, -12), (RX + 6, 20), (RX + 8, 90), (RX + 8, y1)]
def climber(c, t, hy, p=HANG, f=None, sw=0., top=-400, tail=700, face_=-1, h=Hm, who=None, rp=True):
    """hy = y of his upper hand on the rope"""
    x = RX + 8 + .06*h*(1 if face_ < 0 else -1); y = hy + (p['hip'] + .27 - p['n'][1])*h; c.save(); c.translate(RX + 8, top); c.rotate(sw); c.translate(-RX - 8, -top); R = [(RX + 8, top), (RX + 8, hy + 40), (RX + 10 + 8*math.sin(t*3), hy + tail*.6), (RX + 8 + 26*math.sin(t*2.6), hy + tail)]
    pr = (lambda c_, nh, fh, hd: None); rp and rope(c, R); J = (who or (lambda k: me(k, x, y, p, f or F(), face_, h, t, sh=False)))(c); [(circ(c, *J[k], h*.047, INK), circ(c, *J[k], h*.036, MAN if not who else rgb('#8fd8a6'))) for k in ('fh', 'nh')]; c.restore(); return J
def sweat(c, x, y, t, s=1.): [circ(c, x + (60 + 90*u)*(1 if i % 2 else -1)*s, y - 60*s + (-90*u + 210*u*u)*s, 9*s*(1 - .4*u), (.75, .9, 1, .9*(1 - u))) for i in range(4) for u in (((t*1.5 + i*.27) % 1.),)]
def wind(c, t, a=.16, n=16, up=True):
    r = random.Random(5)
    for i in range(n): x = r.uniform(20, W - 20); y = H - (t*r.uniform(900, 1700) + r.uniform(0, 2400)) % 2500 + 200; ln(c, [(x, y), (x, y + r.uniform(90, 240))], r.uniform(2, 4), (1, 1, 1, a))
# ================= SHOTS
def s1(c, t):                                                # 0 hanging over nothing
    q = t; slip = 190*back(seg(q, .62, .86)); hy = 560 + slip; sky_(c, t, 0., 500 + slip*2); c.save(); sx, sy = shk(t, .84, 34, 6); dx, dy = hh(t, 5); ca(c, 50 + dx + sx, 900 + slip*.86 + dy + sy, lerp(1.42, 1.62, ease(q/2.2)), .02*math.sin(t*1.3)); cliff(c); fear = .45 + .4*math.sin(t*16)*(q > .6); kick = math.sin(t*8.5)
    act(c, lambda k: climber(k, t, hy, P(HANG, nf=(.10 + .07*kick, .06), ff=(-.12 + .07*kick, .10 - .03*kick), head=-.3 if q < .6 else -.05), F(o=1.25, b=1., m=-.7, mo=fear, lx=.6, ly=-.9 if q < .6 or q > 1.4 else .9), .035*math.sin(t*2.1)), rim=(.72, .82, 1, .85), d=(7, -6)); [dust(c, RX + 4, 90 + 60*i, t, .62 + .05*i, 6, i, (.7, .72, .85, 1), 90, .7, 60) for i in range(3)]; debris(c, RX - 60, 500, t, .66, 9, 3, rgb('#5a628c'), 300, 24, None, 1.6, .5); c.restore(); wind(c, t, .14); cap(c, t, [("Five friends", GOLD)], -.2, 2.2, 1610, 116); cap(c, t, "held his rope.", -.2, 2.2, 1730, 104)
S2 = 2.27; REL = [S2 + .62 + 1.08*i for i in range(4)]        # one after another they open their hands
FX = [-330, -600, -870, -1130]; FI = [0, 3, 1, 5]; BX0 = -1400
LINE = ["\"My hands hurt.\"", "\"I have plans.\"", "\"He'll be fine.\"", "\"Sorry...\""]
def topline(c, t, nrel, u=0., bx=BX0, bp=None, bf=None):
    jy = [0, 0]; slide = sum(70*back(seg(t, x + .1, x + .32)) for x in REL)*(nrel is not None); J = {}
    def fn(k):
        far = []
        for j, (x, i) in enumerate(zip(FX, FI)):
            e = t - REL[j]
            if e < .06: st = 5*math.sin(t*31 + j*2); J[j] = pal(k, i, x + slide*.6 + st*.4, 10, P(PULL, lean=-.42 + .02*math.sin(t*9 + j)), F(o=1., b=-.6 if j != nrel else .5, m=-.4, mo=.15, lx=.6), 1, 500, t)
            elif e < 2.2: J[j] = None; g = clamp(e/.35); pal(k, i, x + slide*.4 - 520*max(0, e - .42), 40, P(UP, lean=-.05, n=(lerp(.33, .20, g), lerp(.02, .02 if j != 3 else .2, g)), f=(lerp(.24, -.12, g), lerp(.06, .06, g))) if e < .42 else gait(520*(e - .42) + 200, 500), F(o=1., b=.4, m=-.2 if j == 3 else .3, lx=-.4 if e < .42 else .7), 1 if e < .42 else -1, 500, t)
        J['b'] = buddy(k, bx + slide*.5 + 3*math.sin(t*33), 10, bp or P(PULL, lean=-.46), bf or F(o=1., b=-.9, m=-.6, mo=.2, lx=.7), 1, Hb, t)
        hs = sorted([J[j]['nh'] for j in range(4) if J.get(j)] + [J['b']['nh'], J['b']['fh']]); tail = J['b']['fh']; rope(k, [(tail[0] - 420, -10), (tail[0] - 150, -18), (tail[0] - 40, tail[1] + 50)] + [(x_, y_) for x_, y_ in hs] + lipro(*hs[-1], 1500)[1:])
        for p_ in [J[j] for j in range(4) if J.get(j)]: [circ(k, *p_[h_], 21, INK) for h_ in ('nh', 'fh')]
        [(circ(k, *J[j][h_], 16, PC[FI[j]])) for j in range(4) if J.get(j) for h_ in ('nh', 'fh')]; [(circ(k, *J['b'][h_], 20, INK), circ(k, *J['b'][h_], 15, rgb('#8fd8a6'))) for h_ in ('nh', 'fh')]
    act(c, fn, rim=(.72, .82, 1, .8), d=(6, -6)); return J
def s2_(c, t):
    q = t - S2; j = min(3, sum(t >= x + .74 for x in REL)); sky_(c, t, 0., -300); c.save(); sx, sy = shks(t, [(x + .2, 20, 8) for x in REL]); dx, dy = hh(t, 3); cx = K(t, [(S2, -640.), (S2 + .45, FX[0] + 40.), (REL[0] + .62, FX[0] + 20.), (REL[0] + .92, FX[1] + 40.), (REL[1] + .62, FX[1] + 20.), (REL[1] + .92, FX[2] + 40.), (REL[2] + .62, FX[2] + 20.), (REL[2] + .92, FX[3] + 20.), (99, FX[3] - 60.)]); z = K(t, [(S2, .92), (S2 + .5, 1.42), (99, 1.42)]); ca(c, cx + dx + sx, -330 + 60*(1.42 - z) + dy + sy, z); cliff(c); topline(c, t, j); [dust(c, FX[i] + 120, -4, t, x + .12, 9, i, (.75, .75, .88, 1), 130, .6, 200) for i, x in enumerate(REL)]; c.restore()
    [cap(c, t, [(LINE[i], W1)], x - .30, x + .66, 1680, 108) for i, x in enumerate(REL)]
S3 = REL[3] + .80; ST = S3 + 1.75                             # 6.93 the smallest one, dragged to the edge
def s3(c, t):
    q = t - S3; u = seg(t, S3 + .1, ST); X = lerp(BX0 + 140, -250, u**1.5 if u < 1 else 1) + (18*math.exp(-7*(t - ST))*math.sin(t*50) if t > ST else 0); sky_(c, t, 0., -200); c.save(); sx, sy = shks(t, [(ST, 40, 6)]); jit = 5*(0 < u < 1)*math.sin(t*47); dx, dy = hh(t, 3); ca(c, X + lerp(60, 110, u) + dx + sx, -270 + dy + sy + jit, lerp(1.45, 1.62, ease(q/2.4))); cliff(c)
    [ln(c, [(BX0 + 230, y_), (X + .24*Hb - 6 + o_, y_)], 13, (0, 0, .03, .5)) for y_, o_ in ((-2, 0), (8, -90))]; box(c, -250 + .24*Hb + 26, -58, 74, 62, rgb('#6b749f'), 18, INK, 9)
    def fn(k):
        J = buddy(k, X, 8, P(PULL, lean=-.62 if t < ST else -.50, hip=.34, nf=(.26, .02), ff=(.10, .0), n=(.33, .04)), F(o=1.1 if t < ST else .05 if t < ST + .3 else 1., b=-1.3, m=-.8, mo=.55, lx=.7, sw=1.), 1, Hb, t); rope(k, [(J['fh'][0] - 330, -8), (J['fh'][0] - 60, J['fh'][1] + 60), J['fh'], J['nh']] + lipro(*J['nh'], 1500)[1:]); [(circ(k, *J[h_], 20, INK), circ(k, *J[h_], 15, rgb('#8fd8a6'))) for h_ in ('nh', 'fh')]; sweat(k, J['head'][0], J['head'][1], t, .6)
    act(c, fn, rim=(.72, .82, 1, .85), d=(7, -6)); [dust(c, lerp(BX0 + 140, -250, ((x_ - S3 - .1)/1.65)**1.5) + 100, -2, t, x_, 7, i, (.78, .76, .88, 1), 120, .6, -120, .5) for i, x_ in enumerate(np.arange(S3 + .15, ST, .11))]; debris(c, RX - 20, -20, t, ST, 14, 2, rgb('#6b749f'), 420, 24, None, 1.3, .7); burst(c, -130, -30, t, ST, W1, 260, 14, 2, .3); c.restore(); speedlines(c, t, .30*(0 < u < 1), 3, 14, 500, 1500); cap(c, t, "The smallest one", S3 + .1, S4 - .03, 1590, 100); cap(c, t, [("held on.", GOLD)], ST + .05, S4 - .03, 1720, 132)
S4 = 9.62; S5 = 11.10
def s4(c, t):                                                # he sees who is up there, and wants him to live
    q = t - S4; sky_(c, t, .0, 900); c.save(); dx, dy = hh(t, 5); ca(c, 64 + dx, 905 + dy, lerp(2.0, 2.2, ease(q/1.5)), .02*math.sin(t*1.6)); cliff(c); act(c, lambda k: climber(k, t, 640, P(HANG, head=-.55), F(o=1.15, b=1.1, m=-.6, mo=.55 + .4*math.sin(t*17), lx=.4, ly=-1.2, tear=.0), .02*math.sin(t*2.2)), rim=(.72, .82, 1, .9), d=(9, -7)); c.restore(); wind(c, t, .12); cap(c, t, "\"Let go!", S4 + .02, S5 - .03, 1570, 120); cap(c, t, [("You'll fall too!\"", W1)], S4 + .5, S5 - .03, 1700, 104)
def s5(c, t):                                                # one face, two words
    q = t - S5; vgrad(c, 0, 0, W, H, [(0, rgb('#0d1433')), (1, rgb('#3a4780'))]); [circ(c, x_, y_, 3, (1, 1, 1, .6)) for x_, y_ in ((120, 200), (880, 150), (700, 420), (240, 560), (960, 620))]; x, y = hh(t, 7); c.save(); ca(c, 130 + x, -1810 + y, lerp(1.0, 1.10, q/1.3)); dr = seg(q, .55, 1.15)
    def fn(k): J = buddy(k, 0, 0, P(STAND, lean=-.05, head=.22), F(o=1.15, b=.0, m=.35, mo=.30*(.35 < q < .95), lx=.5, ly=.35, tear=0.), 1, 2150, t); hx, hy = J['head']; dr > 0 and (ln(k, [(hx + 150, hy + 78), (hx + 152, hy + 78 + 105*dr)], 13, (.72, .88, 1, .85)), circ(k, hx + 152, hy + 84 + 105*dr, 17, (.86, .95, 1, 1)))
    act(c, fn, rim=(.72, .82, 1, .95), d=(10, -9)); c.restore(); cap(c, t, [("\"You ", W1), ("didn't.", GOLD), ("\"", W1)], S5 + .30, D - .02, 1560, 150)
# ---- D: why he holds on
def warm(c): side(c, (1, .72, .3), .22, False, 900); c.set_source_rgba(1, .85, .55, .05); c.paint()
def m1(c, t):                                                # in the rain
    q = t - D; vgrad(c, 0, 0, W, H, [(0, rgb('#241c38')), (.7, rgb('#6d4a55')), (1, rgb('#8a5f58'))]); c.save(); dx, dy = hh(t, 3); ca(c, 0 + 40*q + dx, -300 + dy, 1.36 + .06*q); r = random.Random(2); [box(c, -900 + 260*i, -900 - r.uniform(0, 400), 236, 1500, rgb('#3b2c48'), 0, INK, 6) for i in range(8)]; [box(c, -880 + 260*i + 56*(j % 3), -780 + 120*(j//3), 34, 56, (1, .8, .45, .75 if r.random() > .45 else .12), 4) for i in range(8) for j in range(15)]; vgrad(c, -1200, 0, 2600, 800, [(0, rgb('#4d3a4c')), (1, rgb('#1c1426'))]); box(c, -1200, -6, 2600, 12, rgb('#8a6a72'), 0, INK, 4)
    d_ = 150*q
    def fn(k):
        J2 = buddy(k, 62 + d_, 10, P(gait(d_*1.1 + 60, Hb), head=.05), F(o=1., m=.7, lx=-.6), 1, Hb, t); J = me(k, -96 + d_, 10, P(gait(d_*1.1, Hm), n=(.24, -.10)), F(o=1., m=.8, lx=.9, b=.2), 1, Hm, t); hx, hy = J['nh']; ln(k, [(hx, hy + 40), (hx + 30, hy - 210)], 16, INK); ln(k, [(hx, hy + 40), (hx + 30, hy - 210)], 8, rgb('#c9c3b4')); ux, uy = hx + 48, hy - 190; k.save(); k.translate(ux, uy); k.rotate(.16); k.move_to(-190, 0); k.curve_to(-180, -170, 180, -170, 190, 0); [k.curve_to(190 - 95*i - 20, -34, 190 - 95*i - 75, -34, 190 - 95*(i + 1), 0) for i in range(4)]; k.close_path(); k.set_source_rgba(*rgb('#d8483f')); k.fill_preserve(); k.set_source_rgba(*INK); k.set_line_width(9); k.stroke(); k.restore(); circ(k, hx, hy, 24, INK); circ(k, hx, hy, 18, MAN)
        for i in range(7): v = (t*2.2 + i*.143) % 1.; circ(k, J['head'][0] - 60 + 14*i, J['head'][1] - 50 + 190*v, 5, (.8, .92, 1, .9*(1 - v)))
    act(c, fn, rim=(1, .8, .5, .9), d=(-7, -6)); c.restore(); rain(c, t, .9, 150); mirror(c, 1370, .30, 420, 5, t); warm(c); flash(c, t, D, .9, .22); cap(c, t, [("When it ", W1), ("rained.", GOLD)], D + .06, b(2) - .03, 1600, 112)
def m2(c, t):                                                # half of his bread, the bigger half
    q = t - b(2); vgrad(c, 0, 0, W, H, [(0, rgb('#f0b873')), (.62, rgb('#e08c5c')), (1, rgb('#8a4a42'))]); c.save(); dx, dy = hh(t, 3); ca(c, 0 + dx, -300 + dy, 1.62 + .08*q); [circ(c, x_, -560, 190, rgb('#b06a45')) for x_ in (-420, 380)]; [box(c, x_ - 22, -500, 44, 520, rgb('#7a4632'), 0) for x_ in (-420, 380)]; vgrad(c, -1200, 0, 2600, 800, [(0, rgb('#b0704e')), (1, rgb('#5a3030'))]); box(c, -330, -120, 660, 26, rgb('#8c5636'), 8, INK, 8); box(c, -330, -250, 660, 24, rgb('#8c5636'), 8, INK, 8); [box(c, x_, -250, 22, 256, rgb('#4e3040'), 0, INK, 7) for x_ in (-290, 268)]
    u = back(seg(q, .30, .62))
    def bread(k, x, y, s, rot=0.): k.save(); k.translate(x, y); k.rotate(rot); k.scale(s, s); rr(k, -46, -30, 92, 60, 26); k.set_source_rgba(*rgb('#e9b25c')); k.fill_preserve(); k.set_source_rgba(*INK); k.set_line_width(7); k.stroke(); [ln(k, [(-22 + 20*i, -18), (-12 + 20*i, 2)], 6, rgb('#b97a34')) for i in range(3)]; k.restore()
    def fn(k):
        J = me(k, -120, 10, P(SIT, n=(lerp(.12, .27, u), lerp(.10, .15, u)), f=(.10, .22), head=-.05), F(o=1., m=.9, lx=.9, b=.2), 1, Hm, t, sh=False); J2 = buddy(k, 185, 10, P(SIT, n=(lerp(.16, .10, u), .14), f=(.10, .15), head=.15), F(o=1.2 if q > .4 else .8, m=lerp(-.5, .9, seg(q, .4, .7)), b=.8, lx=.8, ly=.4), -1, Hb, t); bread(k, J['nh'][0] + 34, J['nh'][1] - 14, 1.15, -.1); bread(k, J['fh'][0] + 4, J['fh'][1] - 6, .55, .2); q < .32 and None
    act(c, fn, rim=(1, .93, .7, .95), d=(-7, -7)); c.restore(); warm(c); cap(c, t, [("When he was ", W1), ("hungry.", GOLD)], b(2) + .04, b(4) - .03, 1600, 108)
def m3(c, t):                                                # on his back, all the way home
    q = t - b(4); vgrad(c, 0, 0, W, H, [(0, rgb('#3a2350')), (.55, rgb('#c2606a')), (1, rgb('#ffb36b'))]); circ(c, 300, 900, 170, (1, .85, .55, .95)); d_ = 260*q; c.save(); dx, dy = hh(t, 3); ca(c, d_ + 10 + dx, -330 + dy, 1.36 + .06*q); r = random.Random(6); c.move_to(-1400, 0); [c.line_to(-1400 + 180*i, -60 - r.uniform(0, 200)) for i in range(20)]; c.line_to(2200, 0); c.close_path(); c.set_source_rgba(*rgb('#7a3a55')); c.fill(); vgrad(c, -1400, 0, 3800, 800, [(0, rgb('#6a3a48')), (1, rgb('#241426'))]); box(c, -1400, -6, 3800, 12, rgb('#ffb98a'), 0, INK, 4)
    def fn(k):
        g = gait(d_ + 100, Hm); bob = (g['hip'] - .445)*Hm; X = d_; buddy(k, X - 104, -168 - bob, P(hip=.30, lean=.30, n=(.24, .05), f=(.24, .08), nf=(.20, .10), ff=(.18, .16), head=.05), F(o=1., m=.4, b=.7, happy=1.), 1, Hb, t); J = me(k, X, 10, P(g, lean=.34, n=(-.10, .20), f=(-.06, .20), head=-.10), F(o=1., m=.5, b=-.4, mo=.15), 1, Hm, t); lx, ly = X + 6, -168 - bob - 30; ln(k, [(X - 78, -250 - bob), (lx + 30, -170 - bob)], 46, INK); ln(k, [(X - 78, -250 - bob), (lx + 30, -170 - bob)], 34, rgb('#ffe9c4')); [ln(k, [(lerp(X - 78, lx + 30, v) + 8, lerp(-250, -170, v) - bob - 17), (lerp(X - 78, lx + 30, v) - 8, lerp(-250, -170, v) - bob + 17)], 5, rgb('#c99a62')) for v in (.2, .4, .6, .8)]; ln(k, [(X - 116, -400 - bob), (X + 26, -372 - bob)], 38, INK); ln(k, [(X - 116, -400 - bob), (X + 26, -372 - bob)], 27, rgb('#8fd8a6')); sweat(k, J['head'][0], J['head'][1], t, .6)
    act(c, fn, rim=(1, .82, .5, .95), d=(-8, -6)); c.restore(); warm(c); cap(c, t, [("When he couldn't ", W1), ("walk.", GOLD)], b(4) + .04, b(6) - .03, 1600, 104)
T6 = b(6)
def sT(c, t):                                                # 16.29 his eyes
    q = t - T6; sky_(c, t, .12, 700); u = seg(q, .42, .62); act(c, lambda k: cu(k, t, fmix(F(o=.05, b=.7, m=-.3), F(o=1.1, b=-1.35, m=-.35, lx=.5, ly=-1.), u), 1, head=lerp(.12, -.22, ease(u)), z=1.0 + .10*ease(q/1.3) + .06*u, x0=30, y0=-1840), rim=(1, .82, .5, .3 + .65*u), d=(10, -9)); cap(c, t, "So he stopped", T6 + .08, T7 - .03, 1560, 104); cap(c, t, [("hanging.", GOLD)], T6 + .45, T7 - .03, 1690, 132)
T7 = b(8); STP = 150.
def hand(t):                                                 # height of his upper hand while he climbs: one pull per half beat
    k = (t - T7)/(B*.5); i = math.floor(k); return 1720 - STP*(i + ease((k % 1)/.62)), k
def climbing(c, t, u, cyoff=0., z=1.24, fr=0.):
    hy, k = hand(t); i = int(k); f_ = k % 1; hold = ease(f_/.62); al = i % 2; up, lo = (-.355, lerp(-.02, -.30, hold)); up = lerp(-.35, -.13, hold); g = lerp(-.02, -.35, hold); n_, f2 = ((.06, up), (.06, g)) if al else ((.06, g), (.06, up)); kn = lerp(.05, .20, 1 - abs(2*f_ - 1)); p = P(HANG, n=n_, f=f2, nf=(.10, kn if al else .04), ff=(-.02, .04 if al else kn), head=-.42, lean=.05)
    y = hy; x = RX + 8 + .06*Hm; Y = y + (.46 + .27 + .35)*Hm; c.save(); dx, dy = hh(t, 4); ca(c, 30 + dx, y + 330 + cyoff + dy, z, .015*math.sin(t*2.)); cliff(c, u)
    def fn(q): rope(q, [(RX + 8, y - 2600), (RX + 8, y + 900)]); J = me(q, x, Y, p, F(o=1.1, b=-1.4, m=-.5, mo=.25 + .2*math.sin(t*12), lx=.3, ly=-1.1, sw=1.), -1, Hm, t, sh=False); [(circ(q, *J[k_], 25, INK), circ(q, *J[k_], 19, MAN)) for k_ in ('nh', 'fh')]; sweat(q, *J['head'], t, .7)
    act(c, fn, rim=(1, .84, .55, .95), d=(8, -6)); [dust(c, RX - 60, hand(x_)[0] + 180, t, x_, 5, i_, (.85, .75, .7, 1), 90, .5, 40) for i_, x_ in enumerate(np.arange(T7, T7 + 5.2, B*.5)) if 0 <= t - x_ < .5]; c.restore()
def sC(c, t): sky_(c, t, lerp(.15, .45, (t - T7)/3.), 900 - 300*(t - T7)); climbing(c, t, .3, 40 - 60*(t - T7), lerp(1.34, 1.66, ease((t - T7)/2.))); wind(c, t, .22); flash(c, t, T7, .55, .14); cap(c, t, "And started", T7 + .04, T8 - .03, 1590, 104); cap(c, t, [("climbing.", GOLD)], T7 + .32, T8 - .03, 1720, 138)
T8 = b(11)
def sP(c, t):                                                # the small one pulls too
    q = t - T8
    if q < B: sky_(c, t, .5, 0); climbing(c, t, .5, -40, 2.0); wind(c, t, .2); cap(c, t, "One climbed.", T8 + .03, T9 - .03, 1590, 110); return
    u = (q/B) % 1.; h_ = 26*(1 - eout(u/.5)); X = -250 - 46*(int(q/B) + eout(u/.5)); sky_(c, t, .5, -200); c.save(); sx, sy = shks(t, [(T8 + B*i, 12, 9) for i in range(3)]); dx, dy = hh(t, 3); ca(c, X + 90 + dx + sx, -280 + dy + sy, 1.62); cliff(c, .5)
    def fn(k): J = buddy(k, X, 8, P(PULL, hip=lerp(.40, .33, eout(u/.5)), lean=lerp(-.25, -.72, eout(u/.5)), n=(lerp(.35, .26, eout(u/.5)), .04), f=(lerp(.26, .16, eout(u/.5)), .07), nf=(.28, .0), ff=(.06, .0)), F(o=.05 if u < .3 else 1., b=-1.4, m=-.9, mo=.7, lx=.7), 1, Hb, t); rope(k, [(J['fh'][0] - 300, -8), (J['fh'][0] - 50, J['fh'][1] + 60), J['fh'], J['nh']] + lipro(*J['nh'], 1500)[1:]); [(circ(k, *J[h2], 20, INK), circ(k, *J[h2], 15, rgb('#8fd8a6'))) for h2 in ('nh', 'fh')]; sweat(k, J['head'][0], J['head'][1], t, .6)
    act(c, fn, rim=(1, .84, .55, .95), d=(8, -6)); [dust(c, X + 130, -2, t, T8 + B*i, 9, i, (.9, .78, .7, 1), 150, .6, 120) for i in range(3)]; c.restore(); cap(c, t, "One climbed.", T8 + .03, T9 - .03, 1590, 110); cap(c, t, [("One ", W1), ("pulled.", GOLD)], T8 + B, T9 - .03, 1720, 128)
T9 = b(13.5); SN = [T9 + .12, T9 + .12 + B*.5, T9 + .12 + B, b(15)]
def sR(c, t):                                                # 21.15 the rope over the sharp stone
    q = t - T9; k = sum(t >= x for x in SN); sky_(c, t, .55, -100); c.save(); sx, sy = shks(t, [(x, 26, 9) for x in SN]); ca(c, RX - 30 + sx, 40 + sy, lerp(4.0, 4.8, ease(q/1.2))); cliff(c, .55); gap = max(0, t - SN[3])*900
    def fn(c_):
        w = [15, 11.5, 8, 4.5, 0][k]
        if k < 4: rope(c_, [(-400, -60), (RX - 60, -26), (RX - 20, -18)], 15); rope(c_, [(RX - 20, -18), (RX - 2, -8), (RX + 7, 18)], w); rope(c_, [(RX + 7, 18), (RX + 8, 60), (RX + 8, 900)], 15)
        else: rope(c_, [(-400, -60), (RX - 60 - gap*.3, -30 - gap*.1), (RX - 30 - gap*.4, -40 - gap*.2)], 15); rope(c_, [(RX + 10, 30 + gap), (RX + 8, 900 + gap)], 15)
        for i in range(min(k, 3)):
            for s_ in (-1, 1): a_ = (t - SN[i]); L = 26 + 5*i; an = -PI/2 + s_*(.7 + .25*i) + .25*math.sin(t*20 + i)*math.exp(-3*a_); x0, y0 = (RX - 20, -20) if s_ < 0 else (RX + 7, 16); ln(c_, [(x0, y0), (x0 + math.cos(an)*L*.6, y0 + math.sin(an)*L*.6), (x0 + math.cos(an + s_*.8)*L, y0 + math.sin(an + s_*.8)*L)], 6.5, INK); ln(c_, [(x0, y0), (x0 + math.cos(an)*L*.6, y0 + math.sin(an)*L*.6), (x0 + math.cos(an + s_*.8)*L, y0 + math.sin(an + s_*.8)*L)], 3.4, TAN)
    act(c, fn, rim=(1, .9, .65, .8), d=(5, -5)); [burst(c, RX, -4, t, x, (1, .93, .7, 1), 70, 12, i, .26) for i, x in enumerate(SN)]; [debris(c, RX, -4, t, x, 10, i, TAN, 160, 6, None, .7, .0) for i, x in enumerate(SN)]; c.restore(); [cap(c, t, [("SNAP.", RED if i == 3 else W1)], x, (SN + [T10 + .3])[i + 1] - .02, 1560, [110, 130, 150, 190][i]) for i, x in enumerate(SN)]
T10 = b(15.5); CL = b(16)                                     # 22.78 hands
def sH(c, t):
    q = t - T10; e = t - CL; sky_(c, t, .65, 300); c.save(); sx, sy = shk(t, CL, 44, 5); c.translate(540 + sx, 900 + sy); z = 1.5*(1 + .10*math.exp(-6*max(0, e)))*lerp(1., 1.08, clamp(e/1.2)); c.scale(z, z); c.rotate(.02*math.sin(t*3)); u = ein(seg(t, T10, CL)); dn = lerp(330, 0, u); up_ = lerp(-300, 0, u)
    def fn(k):
        for w_, cc in ((96, INK), (74, rgb('#8fd8a6'))): ln(k, [(-560, -900 + up_), (-150, -330 + up_), (-26, -36 + up_)], w_, cc)
        for w_, cc in ((104, INK), (82, MAN)): ln(k, [(420, 1000 + dn), (170, 420 + dn), (30, 46 + dn)], w_, cc)
        g = clamp(e/.06 + 1) if t >= CL - .03 else 0.; glove(k, 20, 40 + dn, -PI*.64, 2.5, [lerp(.05, .95, g)]*4, MAN); glove(k, -22, -34 + up_, PI*.36, 2.3, [lerp(.05, .95, g)]*4, rgb('#8fd8a6'))
    act(c, fn, rim=(1, .86, .55, .95), d=(9, -8)); burst(c, 0, 0, t, CL, (1, .95, .75, 1), 520, 22, 1, .42); debris(c, 0, 0, t, CL, 12, 4, (1, .9, .7, 1), 500, 16, None, .8, .0); c.restore(); wind(c, t, .2); flash(c, t, CL, .8, .16); cap(c, t, [("\"Got you.\"", GOLD)], CL + .18, T11 - .03, 1600, 136)
T11 = b(18)                                                  # 24.07 up. and guess who comes back
def sU(c, t):
    q = t - T11; sky_(c, t, 1., -300); c.save(); dx, dy = hh(t, 3); ca(c, K(t, [(T11, -120.), (T11 + 1.0, -150.), (T11 + 1.5, -330.), (99, -350.)]) + dx, -230 + dy, K(t, [(T11, 1.75), (T11 + 1., 1.36), (T11 + 1.5, 1.12), (99, 1.18)])); cliff(c, 1.); pant = .012*math.sin(t*13); look = seg(q, 1.35, 1.6); xf = lerp(-1500, -620, eout(seg(q, .95, 1.6)))
    def fn(k):
        [pal(k, i, xf - 175*j, 10, gait(-xf + 90*j, 500, True) if q < 1.55 else P(UP, n=(.22, -.18) if j == 0 else (.12, -.28), f=(.0, .2)), F(o=1., m=1., mo=.6, happy=float(j % 2)), 1, 500, t) for j, i in enumerate((0, 3, 1, 5))]; q > 1.5 and None
        me(k, -70, 10, P(SIT, hip=.085, nf=(.33, .0), ff=(.25, .0), lean=-.16 + pant*3, n=(.24, .13), f=(-.16, .24), head=.08), F(o=1.05 if look < .5 else .55, m=.6 if look < .5 else -.15, mo=.4*(look < .5), b=.0, lx=.6 if look < .5 else .8), 1 if look < .5 else -1, Hm, t); buddy(k, -300, 10, P(SIT, hip=.085, nf=(.33, .0), ff=(.25, .0), lean=-.20 + pant*4, n=(.22, .14), f=(-.17, .24), head=.1), F(o=1.05 if look < .5 else .55, m=.8 if look < .5 else -.15, mo=.4*(look < .5), lx=.8), 1 if look < .5 else -1, Hb, t)
    act(c, fn, rim=(1, .92, .62, 1), d=(8, -7)); c.restore(); cap(c, t, "\"We knew you'd make it!\"", T11 + 1.45, T12 - .03, 1640, 92)
T12 = b(22)                                                  # 26.67 two of them, a long way up
def sW(c, t):
    q = t - T12; sky_(c, t, 1., -500); c.save(); dx, dy = hh(t, 4); ca(c, 60 + dx, -60 + dy, lerp(.80, .92, ease(q/2.6))); cliff(c, 1.); act(c, lambda k: (me(k, RX - 70, -110, P(SIT, hip=.02, n=(-.10, .24), f=(.12, .20), nf=(.20, -.18), ff=(.14, -.20), head=-.10), F(o=1., m=.8, ly=-.2), 1, Hm, t, sh=False), buddy(k, RX - 290, -110, P(SIT, hip=.02, n=(.16, .12), f=(-.12, .22), nf=(.20, .02), ff=(.14, .04), head=-.10), F(o=1., m=.9, happy=1.), 1, Hb, t)) if False else (me(k, -60, 10, P(UP, n=(-.26, .02), f=(.02, .32), head=-.12), F(o=1., m=.8, ly=-.2), 1, Hm, t), buddy(k, -230, 10, P(UP, n=(.10, .30), f=(-.05, .31), head=-.10), F(o=1., m=.9, happy=1.), 1, Hb, t)), rim=(1, .92, .62, 1), d=(7, -6)); dot(c, t, -600, 900, -1200, 400, 34, (1, .94, .78), .6, 34); c.restore(); cap(c, t, "Remember who", T12 + .1, T13 - .03, 1600, 104); cap(c, t, [("held your ", W1), ("rope.", GOLD)], T12 + .5, T13 - .03, 1730, 116)
T13 = b(25.5)                                                # 28.94 now it is his turn to hold
def sZ(c, t):
    q = t - T13; g = seg(q, 1.05, 2.05); cy = lerp(-300, 900, ease(g)) + 2100*ein(seg(t, DUR - .42, DUR)); u = lerp(1., 0., seg(t, DUR - .5, DUR)); sky_(c, t, u, lerp(-200, 900, ease(g))); c.save(); dx, dy = hh(t, 3); ca(c, K(t, [(T13, -130.), (T13 + 1.05, -110.), (T13 + 2., 60.)]) + dx, cy + dy, lerp(1.5, 1.22, ease(g))); cliff(c, u); hy = 640 + 6*math.sin(t*3)
    def fn(k):
        J = me(k, -250, 8, P(PULL, lean=-.34, hip=.40), F(o=1., b=-.7, m=.6, lx=.8, ly=.6), 1, Hm, t); rope(k, [(J['fh'][0] - 300, -8), (J['fh'][0] - 50, J['fh'][1] + 60), J['fh'], J['nh']] + lipro(*J['nh'], 5200)[1:]); [(circ(k, *J[h2], 24, INK), circ(k, *J[h2], 18, MAN)) for h2 in ('nh', 'fh')]; climber(k, t, hy, None or P(HANG, head=-.35, nf=(.10 + .05*math.sin(t*5), .05), ff=(-.10, .08)), None, 0., h=Hb, rp=False, who=lambda z_: buddy(z_, RX + 8 + .06*Hb, hy + (.73 + .352)*Hb, P(HANG, head=-.35, nf=(.10 + .05*math.sin(t*5), .05), ff=(-.10, .08)), F(o=1.05, m=1., mo=.4, ly=-1., b=.3), -1, Hb, t))
    act(c, fn, rim=(1, .92, .62, 1.*u + .1), d=(8, -6)); c.restore(); cap(c, t, "Be the one who", T13 + .1, DUR - .30, 1600, 104); cap(c, t, [("doesn't let go.", GOLD)], T13 + .6, DUR - .30, 1730, 120)
SH = [(-1, s1), (S2, s2_), (S3, s3), (S4, s4), (S5, s5), (D, m1), (b(2), m2), (b(4), m3), (T6, sT), (T7, sC), (T8, sP), (T9, sR), (T10, sH), (T11, sU), (T12, sW), (T13, sZ)]
CUTS[:] = [(S2, 'u'), (S3, 'l'), (S4, 'u'), (S5, 'u'), (b(2), 'l'), (b(4), 'l'), (T6, 'o'), (T7, 'z'), (T8, 'z'), (T8 + B, 'u'), (T9, 'r'), (T10, 'z'), (T11, 'u'), (T12, 'o'), (T13, 'l')]
draw = shots(SH); ED.HITS = [CL]; ED.BEAT = B; ED.DROP = 0.; ED.END = 999
def snd(out):
    s = Snd(DUR); s.noise(0, 12.3, .05, 300, 1800, .1, .3); s.evs([('whoosh', .55, .8), ('thud', .84, 1.), ('clank', .86, .3)]); [s.evs([('pop', x, .7), ('whoosh', x + .08, .6), ('thud', x + .28, .7)]) for x in REL]; s.noise(S3 + .1, ST, .30, 300, 2600, .1, .06); s.evs([('impact', ST, 1.), ('thud', ST, 1.)]); [s.heart(S4 + .1 + .72*i, 1.) for i in range(4)]; s.evs([('riser', D - .95, .6), ('impact', D, 1.), ('whoosh', b(2) - .05, .7), ('whoosh', b(4) - .05, .7), ('ding', b(2) + .4, .3)]); s.noise(D, b(2), .10, 900, 7000, .05, .1); [s.ev('step', b(4) + .33*i, .7) for i in range(4)]; s.evs([('riser', T7 - .8, .7), ('impact', T7, .9)])
    [s.evs([('thud', x, .55), ('whoosh', x + .05, .25)]) for x in np.arange(T7, T8, B*.5)]; [s.evs([('thud', T8 + B*i, .9), ('step', T8 + B*i + .05, .6)]) for i in range(3)]; [s.evs([('clank', x, .5), ('pop', x, .9)]) for x in SN[:3]]; s.evs([('impact', SN[3], .9), ('whoosh', SN[3] + .02, .9), ('thud', CL, 1.), ('impact', CL, 1.), ('ding', T11 + .1, .3), ('no', T11 + 1.7, .35), ('whoosh', T12, .5), ('whoosh', T13 + 1., .5), ('whoosh', DUR - .42, .9)]); [s.ev('step', T11 + .95 + .11*i, .5) for i in range(6)]
    s.mix('de28f', 41.35 - D, out, [(0, 1.05), (9.5, 1.), (10.4, 1.25), (12.2, 1.25), (12.4, 1.), (DUR, 1.)])
main(draw, DUR, '7 - One Friend Held On', snd)
