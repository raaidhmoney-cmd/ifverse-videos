"""RICH DAD vs POOR DAD. 16:9, 44.3 s, no subtitles. Two sons, the same fall, two fathers; one storm shows what each of them was given."""
from body import *
import s2
BT = .4612; b = lambda k: k*BT; DUR = b(96); RDC = rgb('#ffc23d'); PDC = rgb('#5fb0ff'); HSC = rgb('#ffa06a'); SVC = rgb('#8a94b0'); LRD = rgb('#ffe3a0'); LPD = rgb('#bfe0ff'); LHS = rgb('#ffd3b8'); NOTE = rgb('#6fc27a')
DAY = ('#4a97da', '#a9d6f2', '#ffeccb'); NIGHT = ('#060a1c', '#131f45', '#2a3a6c'); STORM = ('#0a0f22', '#1b2748', '#33456f'); RISE = ('#3a3a80', '#e07a80', '#ffd79a'); GOLDEN = ('#e79a4a', '#ffd08a', '#fff0cf')
RG2 = [ridge(2400, 330, .25, .85, 200, (1, 1, 1, .20), (1, 1, 1, .12), 4), ridge(2400, 210, .25, .85, 240, (0, 0, 0, .16), (0, 0, 0, .22), 7)]
def sky(c, t, m, n=None, u=0., cx=0., hy=760., sun=None, moon=None, clouds=1.):
    q = [mixc(rgb(p), rgb(r), u) for p, r in zip(m, n or m)]; c.save(); c.identity_matrix(); vgrad(c, 0, 0, W, H, [(0, q[0]), (.45, q[1]), (.80, q[2]), (1, q[2])]); r = random.Random(3); st = max(0., 1 - sum(q[0][:3])*1.7)
    st > .02 and [circ(c, r.uniform(0, W), r.uniform(0, 620), r.uniform(1., 2.8), (1, 1, 1, st*r.uniform(.3, 1))) for _ in range(120)]
    if sun: circ(c, *sun, 74, (1, .96, .80, 1))
    if moon: circ(c, *moon, 46, (.93, .96, 1, 1)); circ(c, moon[0] - 13, moon[1] - 10, 9, (.80, .85, .95, 1))
    for i in range(9): x = (r.uniform(-300, W + 300) + t*10*(1 + i % 3) + 300) % (W + 600) - 300; y = r.uniform(70, 520); w = r.uniform(170, 330); [box(c, x + w*o, y + d_, w*k_, 18, (*mixc(q[2], W1, .4)[:3], .26*clouds), 9) for o, d_, k_ in ((0, 0, 1.), (.18, -15, .5), (.3, 15, .6))]
    for im, yb, p in zip(RG2, (0, 40), (.05, .11)): c.set_source_surface(im, -240 - (cx*p) % 200, hy - im.get_height() + yb); c.paint()
    c.set_source_rgba(0, 0, 0, .07); c.rectangle(0, hy, W, H); c.fill(); c.restore()
SPL = [W/2.]
def half(c, t, L, cx, cy, z, fn, shake=(0, 0)):
    """one side of the picture, with its own camera"""
    x0, x1 = (0, SPL[0]) if L else (SPL[0], W)
    if x1 - x0 < 6: return
    c.save(); c.rectangle(x0, 0, x1 - x0, H); c.clip(); c.translate((x0 + x1)/2 - W/2, 0); view(c, t, cx + shake[0], cy + shake[1], z); fn(c); c.restore(); c.restore()
def line_(c, a=1.):
    x = SPL[0]
    if 6 < x < W - 6: box(c, x - 13, -10, 26, H + 20, (*INK[:3], a)); box(c, x - 6, -10, 12, H + 20, (1, 1, 1, a))
def nm(c, J, s_, col=W1, dy=0., h=400, size=42): text(c, s_, J['head'][0], J['head'][1] - .083*h - 26 + dy, size, col, sp=3)
def rd(c, x, y, p, t, f=1, name=True, h=410, dy=0): J = man(c, x, y, h, alive(p, t, 1.), f, col=RDC); y > -5 and p['hip'] > .3 and None; name and nm(c, J, 'RICH DAD', LRD, dy, h); return J
def pd(c, x, y, p, t, f=1, name=True, h=410, dy=0): J = man(c, x, y, h, alive(p, t, 2.), f, col=PDC); name and nm(c, J, 'POOR DAD', LPD, dy, h); return J
def hs(c, x, y, p, t, f=1, name=True, h=400, dy=0): J = man(c, x, y, h, alive(p, t, 3.), f, col=HSC); name and nm(c, J, 'HIS SON', LHS, dy, h, 42 if h > 300 else 36); return J
def yo(c, x, y, p, t, f=1, name=True, h=400, dy=0): J = man(c, x, y, h, alive(p, t), f, col=WHITE); name and nm(c, J, 'YOU', W1, dy, h, 44 if h > 300 else 38); return J
sd = lambda c, x, h=400, y=0: shadow(c, x, y, h, .4)
POINT = P(hip=.46, lean=.03, n=(.355, -.02), f=(-.03, .33), nf=(.07, 0), ff=(-.07, 0), head=0); STD = P(hip=.46, lean=.02, n=(.05, .33), f=(-.04, .33), nf=(.05, 0), ff=(-.06, 0), head=0); BEND = P(hip=.38, lean=.85, n=(.20, .28), f=(.16, .30), nf=(.10, 0), ff=(-.12, 0), head=.2)
DOWN = P(hip=.075, lean=-.20, n=(-.10, .28), f=(.18, .20), nf=(.36, 0), ff=(.28, 0), head=.15); ASK = P(DOWN, n=(.26, -.14), f=(.24, -.08), lean=.0, head=-.25); FLYF = P(hip=.42, lean=.9, n=(.26, -.10), f=(.22, -.20), nf=(-.18, .14), ff=(-.26, .10), head=-.4)
LYB = P(hip=.07, lean=-1.45, n=(.10, .10), f=(-.16, .02), nf=(.44, .01), ff=(.40, .0), head=.0); COLL = P(hip=.24, lean=.75, n=(.10, .24), f=(.06, .16), nf=(.12, 0), ff=(-.22, .02), head=.45); KNL = P(hip=.255, lean=.30, n=(.22, .20), f=(.18, .22), nf=(.20, 0), ff=(-.22, .02), head=.3)
def finger(c, J, h=410, col=PDC, up=False):
    x, y = J['nh']; f = 1 if x > J['sh'][0] else -1; e = (x + (0 if up else f*.055*h), y - (.055*h if up else 0)); ln(c, [(x, y), e], .040*h + 6, INK); ln(c, [(x, y), e], .040*h, col)
def bike(c, x, y, col, rot=0., s=1., down=0., spin=0.):
    """y = ground. down 1 = lies on its side"""
    c.save(); c.translate(x, y); c.scale(s, s*lerp(1., .30, down)); c.rotate(rot); a, bk = (62, -34), (-62, -34)
    for q in (a, bk): c.new_sub_path(); c.arc(*q, 33, 0, 2*PI); c.set_source_rgba(*INK); c.set_line_width(17); c.stroke(); c.new_sub_path(); c.arc(*q, 33, 0, 2*PI); c.set_source_rgba(.78, .82, .90, 1); c.set_line_width(7); c.stroke(); [ln(c, [q, (q[0] + 28*math.cos(spin + i*2.09), q[1] + 28*math.sin(spin + i*2.09))], 3.4, (.78, .82, .9, 1)) for i in range(3)]
    F_ = [[bk, (-10, -34), (34, -92), (-26, -88), bk], [(-10, -34), (-30, -104)], [a, (32, -112)]]
    for w, cc in ((17, INK), (9, col)): [ln(c, L, w, cc) for L in F_]
    ln(c, [(-48, -106), (-14, -106)], 17, INK); ln(c, [(-48, -106), (-14, -106)], 8, rgb('#39415c')); ln(c, [(32, -112), (50, -122)], 15, INK); ln(c, [(32, -112), (50, -122)], 6, rgb('#cfd8ea')); c.restore()
def rideP(ph): a = lambda q: (.10 + .075*math.cos(q), .12 + .075*math.sin(q)); return P(hip=.43, lean=.30, n=(.24, .14), f=(.22, .15), nf=a(ph), ff=a(ph + PI), head=-.1)
def rider(c, x, t, col, who, h=250, spin=None, wob=0., name=True, y=0., f=1):
    sp = x/33. if spin is None else spin; c.save(); c.translate(x, y); c.rotate(wob); shadow(c, 0, 0, 330, .4); J = None; bike(c, 0, 0, col, 0, 1., 0, sp); J = who(c, -30, -2, rideP(sp*.5), t, 1, name, h); c.restore(); return J
def kcar(c, x, t, col=GOLD, sp=0.):
    shadow(c, x, 0, 760, .5); c.save(); c.translate(x, 0); shp(c, [(-190, -40), (-196, -110), (-120, -128), (-20, -128), (30, -170), (50, -168), (24, -122), (150, -112), (192, -82), (192, -40)], col, 10); box(c, -186, -84, 372, 12, (1, 1, 1, .5), 5); circ(c, 176, -86, 12, (1, 1, .9, 1)); [(circ(c, q, -36, 42, INK), circ(c, q, -36, 31, rgb('#39415c')), circ(c, q, -36, 15, rgb('#dfe6f4')), ln(c, [(q, -36), (q + 26*math.cos(sp), -36 + 26*math.sin(sp))], 6, INK)) for q in (-118, 116)]; c.restore()
def money(c, x, y, n=3, s=1.): [(box(c, x - 46*s, y - 24*s*(i + 1), 92*s, 24*s, NOTE, 4, INK, 6*s), box(c, x - 12*s, y - 24*s*(i + 1) + 3*s, 24*s, 18*s, W1, 2)) for i in range(n)]
def note(c, x, y, a, s=1.): c.save(); c.translate(x, y); c.rotate(a); c.scale(s, s*(.4 + .6*abs(math.cos(a*1.7)))); box(c, -26, -14, 52, 28, NOTE, 4, INK, 5); circ(c, 0, 0, 8, W1); c.restore()
def bill(c, t, n=16, seed=3, x0=-900, x1=900, v=700): r = random.Random(seed); [note(c, (r.uniform(x0, x1) + t*v*r.uniform(.7, 1.3) - x0) % (x1 - x0) + x0, r.uniform(-700, -60) + 40*math.sin(t*5 + i), t*r.uniform(3, 9) + i, 1.) for i in range(n)]
# ---- places
def yard(c, rich, t):
    G = rgb('#74b069') if rich else rgb('#a98563'); x0, x1 = -2600, 3200
    if rich:
        box(c, -560, -640, 760, 640, rgb('#fff3dc'), 0, INK, 11); poly(c, [(-620, -640), (240, -640), (-190, -840)], rgb('#c96b52')); ln(c, [(-620, -640), (240, -640), (-190, -840), (-620, -640)], 11, INK); [box(c, X, -590, 90, 150, rgb('#8fd0f4'), 6, INK, 8) for X in (-500, -330, -60, 90)]; [box(c, X, -340, 90, 170, rgb('#8fd0f4'), 6, INK, 8) for X in (-500, 90)]; box(c, -260, -330, 150, 330, GOLD, 8, INK, 9); circ(c, -136, -160, 9, INK); [box(c, X, -400, 34, 400, W1, 4, INK, 8) for X in (-330, -78)]; box(c, -350, -424, 330, 34, W1, 4, INK, 8)
        [(circ(c, X, -70, 86, INK), circ(c, X, -70, 78, rgb('#4f9a58'))) for X in (330, 450, 570, 1500, 1640)]
    else:
        box(c, -470, -330, 430, 330, rgb('#c9a27c'), 0, INK, 11); [box(c, -470 + 66*i, -330, 6, 330, (0, 0, 0, .13)) for i in range(1, 7)]; shp(c, [(-530, -322), (-440, -450), (-60, -450), (20, -322)], rgb('#8d99ad'), 11); [ln(c, [(-440 + 64*i, -444), (-500 + 74*i, -330)], 5, (0, 0, 0, .2)) for i in range(1, 7)]; box(c, -300, -240, 110, 240, rgb('#7a5a44'), 4, INK, 9); box(c, -150, -220, 80, 80, rgb('#8fd0f4'), 4, INK, 8); ln(c, [(-110, -220), (-110, -140)], 6, INK); box(c, -430, -190, 74, 60, rgb('#dcc09a'), 2, INK, 6)
        [box(c, X, -118, 20, 122, rgb('#96755a'), 3, INK, 6) for X in range(180, 760, 96)]; ln(c, [(170, -88), (690, -80)], 20, INK); ln(c, [(170, -88), (690, -80)], 9, rgb('#96755a'))
    vgrad(c, x0, 0, x1 - x0, 1000, [(0, mixc(G, W1, .12)), (.12, G), (.6, mixc(G, (0, 0, 0, 1), .45)), (1, mixc(G, (0, 0, 0, 1), .7))]); ln(c, [(x0, 0), (x1, 0)], 10, INK)
    if rich: poly(c, [(x0, 34), (x1, 34), (x1, 150), (x0, 150)], rgb('#e6ddcf')); [ln(c, [(X, 34), (X - 30, 150)], 4, (0, 0, 0, .15)) for X in range(x0, x1, 170)]
    else: r = random.Random(5); [box(c, r.uniform(x0, x1), r.uniform(26, 300), r.uniform(20, 60), r.uniform(9, 20), (0, 0, 0, .13), 8) for _ in range(90)]
def rock(c, x): shp(c, [(x - 34, 0), (x - 26, -26), (x - 4, -40), (x + 20, -30), (x + 34, 0)], rgb('#8d93a8'), 8)
SW, SH = 112., 60.; NS = 22; XT, YT = NS*SW, -NS*SH
def stairs(c, dkn, wet=0., hosp=True, gold=False, lit=1.):
    A, B_ = dk(rgb('#9aa4c4' if not gold else '#d9c08a'), dkn), dk(rgb('#5b668c' if not gold else '#9a7c4c'), dkn); G = dk(rgb('#6d7690'), dkn); vgrad(c, -3000, 0, 3000, 1500, [(0, G), (.3, dk(rgb('#474f68'), dkn)), (1, rgb('#11141f'))]); ln(c, [(-3000, 0), (0, 0)], 10, INK)
    P_ = [(0, 0)]; [P_.extend([(i*SW, -(i + 1)*SH), ((i + 1)*SW, -(i + 1)*SH)]) for i in range(NS)]; P_ += [(XT + 3000, YT), (XT + 3000, 1500), (0, 1500)]; c.move_to(*P_[0]); [c.line_to(*q) for q in P_[1:]]; c.close_path(); g = cairo.LinearGradient(0, YT, 0, 900); g.add_color_stop_rgba(0, *B_); g.add_color_stop_rgba(1, *mixc(B_, (0, 0, 0, 1), .72)); c.set_source(g); c.fill()
    for i in range(NS): box(c, i*SW - 7, -(i + 1)*SH - 5, SW + 12, 19, A, 4, INK, 6); ln(c, [(i*SW, -(i + 1)*SH + 14), (i*SW, -i*SH - 4)], 8, INK); (i % 2) and box(c, i*SW + 16, -(i + 1)*SH + 52, 74, 30, (0, 0, 0, .10), 5)
    ln(c, [(XT - 8, YT), (XT + 3000, YT)], 12, INK); [(ln(c, [(i*SW + 60, -(i + 1)*SH), (i*SW + 60, -(i + 1)*SH - 118)], 9, dk(rgb('#3b4668'), dkn))) for i in range(0, NS, 3)]; ln(c, [(60, -SH - 118), ((NS - 1)*SW + 60, -NS*SH - 118)], 17, INK); ln(c, [(60, -SH - 118), ((NS - 1)*SW + 60, -NS*SH - 118)], 8, dk(rgb('#8c9ac4'), dkn))
    if hosp:
        X = XT + 330; box(c, X, YT - 560, 1100, 560, dk(rgb('#e9eef8'), dkn*.6), 0, INK, 12); box(c, X + 60, YT - 330, 210, 330, (1, .93, .70, 1), 4, INK, 10); ln(c, [(X + 165, YT - 330), (X + 165, YT)], 8, INK); [box(c, X + q, YT - 300, 130, 130, (1, .93, .70, 1), 4, INK, 9) for q in (360, 560, 760)]; box(c, X + 30, YT - 510, 620, 130, rgb('#2f6fd0'), 14, INK, 10); text(c, 'HOSPITAL', X + 340, YT - 408, 104, W1, font='Anton', sp=8, out=0); poly(c, [(X + 60, YT), (X + 270, YT), (X - 60, YT + 6), (X - 330, YT + 6)], (1, .9, .62, .30*lit)); poly(c, [(X + 60, YT - 330), (X + 60, YT), (X - 330, YT)], (1, .9, .62, .16*lit))
def step(q):
    """body and feet on the stairs; q = steps climbed, 0 = both feet on the ground"""
    i = math.floor(q); u = q - i; e = ease(clamp(u/.85)); gx = lambda j: (j - .5)*SW + SW*.5*0; f = lambda j: (gx(j), -max(0, j)*SH); A_ = f(i); B0, B1 = f(i - 1), f(i + 1); Bf = (lerp(B0[0], B1[0], e), lerp(B0[1], B1[1], e) - 34*math.sin(PI*e)); X = lerp((i - .5), (i + .5), u)*SW - SW*.5 + SW*.5; X = lerp(A_[0] - SW*.5, A_[0] + SW*.5, u); Y = lerp((A_[1] + B0[1])/2, (A_[1] + B1[1])/2, u); return X, Y, A_, Bf, i % 2
def climber(who, c, q, t, h, base, name=True, dy=0., f=1):
    X, Y, A_, B_, par = step(q); a = ((A_[0] - X)/h, -(A_[1] - Y)/h); b_ = ((B_[0] - X)/h, -(B_[1] - Y)/h); p = P(base, nf=a if par else b_, ff=b_ if par else a); return who(c, X, Y, p, t, f, name, h, dy), X, Y
CLB = P(hip=.445, lean=.22, n=(.10, .28), f=(.02, .30), head=-.05); PIG = P(hip=.42, lean=.42, n=(-.06, .20), f=(-.02, .22), head=-.12)
def onback(c, who, J, Y, t, h=400, name=True, lift=None, dy=0.):
    """he rides on the back. lift 0..1: the arm comes up and points"""
    hx, hy = J['hip']; sx, sy = J['sh']; x, y = hx - .215*h, hy - .085*h; p = P(hip=.30, lean=.40, n=(.33, .05), f=(.31, .08), nf=(.30, .14), ff=(.27, .18), head=.10)
    if lift is not None: p = blend(p, P(p, n=(.30, -.21), head=-.15), lift)
    return who(c, x, y + .30*h, p, t, 1, name, h, dy)
def sack(c, x, y, s=1., rot=0.): c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); shp(c, [(-58, 0), (-66, -40), (-44, -76), (44, -80), (66, -42), (56, 0)], rgb('#d8b684'), 9); ln(c, [(-30, -58), (-14, -20)], 6, (0, 0, 0, .18)); ln(c, [(24, -62), (34, -24)], 6, (0, 0, 0, .18)); c.restore()
# ---- 1. the same fall
RK = 60.
def fallkid(c, t, k, who, col, name=True):
    """k in beats, 0 = the front wheel is on the stone"""
    if k < .95: u = clamp(k/.95); bike(c, RK - 60 + 40*u, 0, col, .55*math.sin(PI*min(1, u*1.1)) + .2*u, 1., 0, k*6); X = lerp(RK - 40, RK + 215, u); return who(c, X, -(150*math.sin(PI*(.25 + .75*u)))*(1 - u**6) , P(FLYF, rot=.5*u), t, 1, name, 250)
    bike(c, RK - 30, 0, col, .05, 1., 1.); return None
def s1(c, t):
    k = t/BT; SPL[0] = W/2; z = K(k, [(0, 1.34), (1.6, 1.24), (5, 1.20), (12, 1.22)]); cy = K(k, [(0, -232.), (1.6, -245.), (12, -262.)]); sh_ = shk(t, b(.95), 20, 7)
    def L(c):
        sky(c, t, DAY, cx=0, hy=790, sun=(150, 150)); yard(c, True, t); X = RK + 215; car = K(k, [(5.2, -900.), (7.0, 60.), (8.3, 60.), (12, 640.)], ein)
        if k < 4.4: rock(c, RK)
        if k < 1.0: sd(c, -175, 410); rd(c, -175, 0, P(STD, n=(.22, -.10), f=(.14, -.06), head=-.05), t, 1)
        if k < .95: fallkid(c, t, k, hs, rgb('#e0584a')); return
        if k < 5.0: v = clamp((k - 4.3)/.6); bike(c, RK - 30 - 1100*v, -260*math.sin(PI*v*.9), rgb('#e0584a'), -5*v, 1., 1 - clamp(v*6), 0)
        DX = K(k, [(1.0, -175.), (2.5, RK + 95.), (3.9, RK + 95.), (4.3, RK - 40.), (6.6, RK - 170.)])
        up = ease(seg(k, 2.9, 3.6)); dn_ = ease(seg(k, 3.9, 4.3)); inn = k >= 8.0; carn = lambda: kcar(c, car, t, GOLD, car/42.)
        if k > 5.1 and inn: hs(c, car - 40, -52, P(hip=.20, lean=-.06, n=(.26, .10), f=(.22, .12), nf=(.30, .02), ff=(.28, .0), head=0), t, 1, True, 250); 
        if k > 5.1: carn()
        if not inn: p = blend(DOWN, ASK, ease(seg(k, 1.6, 2.2))); y = -150*up*(1 - dn_); p = blend(p, P(STD, n=(.16, -.05), f=(-.12, -.02)), max(up*.8, dn_)); p = blend(p, P(UP, n=(.2, -.28), f=(-.1, -.30)), ease(seg(k, 5.6, 6.2))) if k > 5.5 else p; hs(c, X + (0 if k < 7 else (car - X)*ease(seg(k, 7.2, 8.0))), y - 120*math.sin(PI*seg(k, 7.2, 8.0)), p, t, 1, True, 250); y > -8 and sd(c, X, 250)
        g = P(STD, n=(.22, -.10), f=(.14, -.06), head=-.05) if k < 1.0 else gait(DX, 410, True) if k < 2.5 else blend(blend(blend(STD, P(BEND, lean=.55, n=(.27, .14), f=(.25, .16)), ease(seg(k, 2.5, 2.9))), P(STD, n=(.28, -.06), f=(.26, .0)), up), P(STD, n=(.18, -.24), f=(-.05, .3)), dn_) if k < 5.6 else P(STD, n=(.16 + .06*math.sin(t*9), -.31), f=(-.05, .3)) if k > 8.3 else P(POINT, n=(.30, .02)); k >= 1.0 and (sd(c, DX, 410), rd(c, DX, 0, g, t, 1))
    def R(c):
        sky(c, t, DAY, cx=300, hy=790, sun=(1790, 150)); yard(c, False, t); rock(c, RK); col = rgb('#4a86c9'); X = RK + 215
        if k < .95: sd(c, -175, 410); pd(c, -175, 0, STD, t, 1); fallkid(c, t, k, yo, col); return
        DX = K(k, [(1.3, -175.), (2.9, -80.)], lin); st_ = ease(seg(k, 3.5, 4.2)); sd(c, DX, 410)
        dp = STD if k < 1.3 else gait(DX, 410) if k < 2.9 else blend(blend(STD, BEND, ease(seg(k, 3.0, 3.5))), POINT, ease(seg(k, 3.9, 4.5)))
        # the boy: asks to be lifted; gets up himself; falls again; rides
        if k < 5.9: bike(c, RK - 30 + 60*st_, 0, col, .05*(1 - st_), 1., 1 - st_)
        J = pd(c, DX, 0, dp, t, 1); k > 4.4 and finger(c, J)
        if k < 5.9:
            p = blend(blend(DOWN, ASK, ease(seg(k, 1.7, 2.3))*(1 - ease(seg(k, 4.5, 4.9)))), STD, ease(seg(k, 4.9, 5.5))); xk = lerp(X, RK + 20, ease(seg(k, 5.3, 5.9))); yo(c, xk, 0, p, t, 1 if k < 5.2 else -1, True, 250); sd(c, xk, 250)
        elif k < 7.6: x = lerp(RK + 30, RK + 330, ease((k - 5.9)/1.7)); rider(c, x, t, col, yo, wob=.13*math.sin(k*9)*seg(k, 5.9, 7.4))
        elif k < 8.4: u = (k - 7.6)/.8; x = RK + 330; bike(c, x + 30*u, 0, col, -.2*u, 1., ease(u*1.2)); yo(c, x + 130*u, -90*math.sin(PI*(.2 + .8*u)), P(FLYF, rot=.6*u), t, 1, True, 250)
        elif k < 9.8: st2 = ease(seg(k, 8.9, 9.4)); x = RK + 360; bike(c, x, 0, col, 0, 1., 1 - st2); xk = lerp(x + 130, x + 10, ease(seg(k, 9.2, 9.8))); yo(c, xk, 0, blend(DOWN, STD, ease(seg(k, 8.7, 9.2))), t, 1, True, 250); sd(c, xk, 250)
        else: x = RK + 370 + 540*((k - 9.8)/2.2)**1.4; rider(c, x, t, col, yo, wob=.05*math.sin(k*8)*(1 - seg(k, 9.8, 11)))
        [dust(c, q, 0, t, b(j), 10, i, (.86, .72, .56, 1), 130, .7) for i, (q, j) in enumerate(((X, .95), (RK + 460, 8.35)))]
    pan = K(k, [(6., 0.), (8.2, 95.), (9.8, 105.), (12, 560.)]); C0 = K(k, [(0, 30.), (1.6, 60.), (4.5, 105.)]); half(c, t, True, C0 + (0 if k < 8.4 else 260*ease(seg(k, 8.4, 12))), cy, z, L, sh_); half(c, t, False, C0 + pan, cy, z, R, sh_ if k < 3 else shk(t, b(8.35), 14, 8)); line_(c)
# ---- 2. the same exam
def desk(c, x, w=300, y=-150): box(c, x, y, w, 26, rgb('#a8703f'), 5, INK, 8); [box(c, x + q, y + 24, 22, -y - 24, rgb('#875a34'), 3, INK, 7) for q in (18, w - 40)]
def aplus(c, x, y, s, a=1.): c.save(); c.translate(x, y); c.scale(s, s); c.rotate(-.06); box(c, -62, -78, 124, 156, W1, 6, INK, 9); text(c, 'A+', 0, 34, 88, rgb('#2f9a55'), font='Anton', sp=2, out=0); c.restore()
def s2_(c, t):
    k = (t - b(12))/BT; SPL[0] = W/2; z = lerp(1.10, 1.17, k/3.4) if k < 3.4 else lerp(1.34, 1.42, (k - 3.4)/2.4) if k < 5.8 else lerp(1.12, 1.20, (k - 5.8)/3.2); nod = ease(seg(k, 2.6, 4.0))*(1 - eout(seg(k, 4.55, 4.75))); tap = ease(seg(k, 4.1, 4.5))*(1 - ease(seg(k, 4.8, 5.2))); fin = back(seg(k, 6.0, 6.5))
    def L(c):
        c.save(); c.identity_matrix(); vgrad(c, 0, 0, W, H, [(0, rgb('#8a4a3a')), (.7, rgb('#c07a4c')), (1, rgb('#c07a4c'))]); c.restore(); [box(c, X, -900, 60, 900, (1, 1, 1, .06)) for X in range(-700, 800, 150)]; box(c, -420, -740, 230, 170, rgb('#ffe9bd'), 6, GOLD, 18); text(c, '$', -305, -608, 130, rgb('#c99a2e'), font='Anton', out=0); vgrad(c, -1200, 0, 2600, 900, [(0, rgb('#7a3f34')), (1, rgb('#2b1518'))]); ln(c, [(-1200, 0), (1400, 0)], 10, INK); box(c, -520, 20, 1000, 60, rgb('#b23a48'), 20, INK, 6)
        ln(c, [(-40, -900), (-40, -770)], 8, INK); shp(c, [(-110, -700), (-70, -774), (-10, -774), (30, -700)], GOLD, 9); poly(c, [(-110, -700), (30, -700), (330, 0), (-410, 0)], (1, .92, .6, .13))
        # sofa and the boy with his phone
        box(c, -430, -190, 60, 190, rgb('#3e6fb0'), 16, INK, 9); box(c, -420, -110, 330, 110, rgb('#4f86cc'), 18, INK, 9); J = hs(c, -300, -112, P(hip=.075, lean=-.75, n=(.16, -.12), f=(.13, -.08), nf=(.40, .10 + .02*math.sin(t*9)), ff=(.34, .02), head=.75), t, 1, True, 300, 0); phone_(c, *J['nh'], t)
        tx = 210; man(c, tx + 100, 0, 390, alive(P(hip=.27, lean=.34, n=(.20 + .02*math.sin(t*31), .12), f=(.16, .16), nf=(.18, 0), ff=(.12, 0), head=.4), t), -1, col=SVC, label='TUTOR', lab_col=rgb('#d5dcee'), lsize=36); desk(c, 40, 260); box(c, 160, -166, 90, 14, W1, 2, INK, 5)
        mz = seg(k, 1.4, 1.9); g = blend(blend(P(STD, n=(.18, -.06)), P(STD, n=(.27, .06)), ease(seg(k, .9, 1.4))), P(STD, n=(.14, -.10), f=(.10, -.06)), ease(seg(k, 2.4, 3.0))*(1 - ease(seg(k, 3.5, 3.8))) + ease(seg(k, 5.4, 5.9))); sd(c, -60, 410); rd(c, -60, 0, g, t, 1); money(c, 92, -150, (int(1 + 3*mz) + int(k > 3.8) + int(k > 4.3) + int(k > 4.8) + int(k > 5.3)) if mz > 0 else 0, .8); fin > 0 and aplus(c, -300, -400, fin)
    def R(c):
        sky(c, t, NIGHT, cx=100, hy=800, moon=(1090, 170)); vgrad(c, -1500, 0, 3200, 900, [(0, rgb('#3a4463')), (.3, rgb('#262e48')), (1, rgb('#0d1020'))]); ln(c, [(-1500, 0), (1700, 0)], 10, INK); [box(c, X, -h_, 210, h_, rgb('#151d3c'), 0, INK, 7) for X, h_ in ((-900, 520), (-660, 380), (420, 460), (660, 560))]; [box(c, X, Y, 30, 40, (1, .85, .5, .85), 2) for X, Y in ((-840, -430), (-760, -300), (470, -380), (560, -250), (720, -470))]
        lx = 250; box(c, lx - 11, -700, 22, 700, rgb('#3c4767'), 4, INK, 8); ln(c, [(lx, -690), (lx - 130, -716)], 26, INK); ln(c, [(lx, -690), (lx - 130, -716)], 13, rgb('#3c4767')); shp(c, [(lx - 190, -690), (lx - 160, -730), (lx - 100, -730), (lx - 70, -690)], rgb('#5a688f'), 8); poly(c, [(lx - 185, -688), (lx - 75, -688), (lx + 190, 0), (lx - 520, 0)], (1, .90, .55, .20)); circ(c, lx - 130, -688, 20, (1, .96, .75, 1))
        kx = 60; box(c, kx + 40, -96, 150, 96, rgb('#a8703f'), 4, INK, 8); ln(c, [(kx + 40, -50), (kx + 190, -50)], 6, (0, 0, 0, .25)); wr = .02*math.sin(t*33)*(k < 6); J = yo(c, kx - 30, 0, blend(P(hip=.17, lean=.30 + .16*nod, n=(.27 + wr*(1 - nod), .05), f=(.22, .08), nf=(.18, 0), ff=(.12, 0), head=.45 + .55*nod), P(hip=.17, lean=.0, n=(.16, -.32), f=(.22, .08), nf=(.18, 0), ff=(.12, 0), head=-.2), ease(seg(k, 6., 6.5))), t, 1, True, 300, 0); box(c, kx + 60, -112, 90, 14, W1, 2, INK, 5)
        shv = 2.5*math.sin(t*40); px = -150; sd(c, px, 410); J2 = pd(c, px + shv, 0, P(hip=.45, lean=.12 + .10*tap, n=(.28, -.08), f=(lerp(-.02, .26, tap), lerp(.20, .20, tap)), nf=(.05, 0), ff=(-.06, 0), head=.3), t, 1); ux, uy = J2['nh']; tipx, tipy = ux + 54, uy - 190; ln(c, [(ux - 6, uy + 26), (tipx, tipy)], 15, INK); ln(c, [(ux - 6, uy + 26), (tipx, tipy)], 6, rgb('#cfd8ea')); c.save(); c.translate(tipx, tipy); c.rotate(.18); c.move_to(-190, 30); c.curve_to(-150, -90, 150, -90, 190, 30); [c.curve_to(190 - 76*i - 20, 2, 190 - 76*i - 56, 2, 190 - 76*(i + 1), 30) for i in range(5)]; c.close_path(); c.set_source_rgba(*rgb('#d8483f')); c.fill_preserve(); c.set_source_rgba(*INK); c.set_line_width(10); c.stroke(); c.restore()
        fin > 0 and aplus(c, *(lambda q: (q[0] + 62, q[1] - 48))(J['nh']), fin*.9); [(ln(c, [(x, y), (x - 10, y + 24)], 5, (.8, .9, 1, .8))) for i in range(6) for x, y in [(px - 70 + 30*i % 90, -400 + (i*67 + t*700) % 380)]]
    mid = 3.4 <= k < 5.8; half(c, t, True, 40 if mid else -70, -255 if mid else -300, z, L); half(c, t, False, 0 if mid else 20, -255 if mid else -300, z, lambda c: (R(c), rain(c, t, .42, 120))); line_(c)
def phone_(c, x, y, t): box(c, x - 13, y - 34, 26, 48, rgb('#141824'), 5, INK, 5); box(c, x - 8, y - 28, 16, 36, (.7, .9, 1, 1), 2)
# ---- 3. the same stairs
def s3(c, t):
    k = (t - b(21))/BT; SPL[0] = W/2; q = 1.6 + k*.98; X, Y, *_ = step(q); z = 1.06
    def L(c):
        sky(c, t, GOLDEN, cx=X, hy=830, sun=(170, 170)); stairs(c, .0, hosp=False, gold=True)
        J1, x1, y1 = climber(lambda *a: man(a[0], a[1], a[2], 380, a[3], 1, col=SVC), c, q + 1.6, t, 380, P(CLB, n=(-.02, -.10), f=(-.06, -.08), lean=.05)); J2, x2, y2 = climber(lambda *a: man(a[0], a[1], a[2], 380, a[3], 1, col=SVC), c, q - .9, t, 380, P(CLB, n=(.10, -.10), f=(.06, -.08), lean=.05)); a, b_ = J1['nh'], J2['nh']; ln(c, [(a[0] + 50, a[1] - 20), (b_[0] - 50, b_[1] + 14)], 27, INK); ln(c, [(a[0] + 50, a[1] - 20), (b_[0] - 50, b_[1] + 14)], 14, GOLD); mx, my = (a[0] + b_[0])/2, (a[1] + b_[1])/2; box(c, mx - 92, my - 150, 30, 150, rgb('#b23a48'), 8, INK, 8); box(c, mx - 92, my - 34, 170, 36, rgb('#b23a48'), 8, INK, 8); J = hs(c, mx - 26, my - 30, P(hip=.075, lean=-.12, n=(.18, -.02), f=(.15, .02), nf=(.26, -.10), ff=(.22, -.12), head=.55), t, 1, True, 330); phone_(c, *J['nh'], t)
        J3, *_ = climber(rd, c, q - 3.0, t, 410, P(CLB, n=(.25, .02), f=(-.05, .30), lean=.08), True); money(c, J3['nh'][0] + 8, J3['nh'][1] - 6, 3, .8); [note(c, J3['nh'][0] - 60*u, J3['nh'][1] + 260*u, u*7 + i, .9) for i in range(3) for u in ((t*1.1 + i/3.) % 1.,)]
    def R(c):
        sky(c, t, GOLDEN, cx=X + 300, hy=830, sun=(1780, 170)); stairs(c, .06, hosp=False); g = ease(seg(k, 4.0, 4.7))
        J3, *_ = climber(pd, c, q - 2.5, t, 410, P(CLB, lean=.42, n=(.05, -.12), f=(.0, -.10), head=.0), False, 0); text(c, 'POOR DAD', J3['head'][0] + 112, J3['head'][1] - 52, 42, LPD, sp=3); sx, sy = J3['sh']; sack(c, sx - 52, sy + 6, 1., -.3); k < 4.7 and None; J3h = (sx - 60, sy - 62)
        J, *_ = climber(yo, c, q + .9, t, 340, P(CLB, lean=.40, n=(.05, -.12), f=(.0, -.10), head=.0), False, 0); text(c, 'YOU', J['head'][0] + 84, J['head'][1] - 30, 44, W1, sp=3); ux, uy = J['sh']; sack(c, ux - 48, uy + 8, .95, -.3); g < 1 and g > 0 or None; sack(c, lerp(J3h[0], ux - 52, g), lerp(J3h[1], uy - 58, g) - 90*math.sin(PI*g), .95, -.3); [(ln(c, [(J['head'][0] + 34 + 26*i, J['head'][1] - 10 - 16*i + 60*u), (J['head'][0] + 40 + 26*i, J['head'][1] + 8 - 16*i + 60*u)], 6, (.8, .92, 1, 1 - u))) for i in range(2) for u in ((t*1.7 + i*.4) % 1.,)]
    half(c, t, True, X - 40, Y - 225, z, L); half(c, t, False, X - 60, Y - 215, z, R); line_(c)
# ---- 4. the storm
def flash_(c, t, t0): d = t - t0; 0 <= d < .30 and (c.set_source_rgba(.86, .92, 1, .40*math.exp(-d*14)), c.paint())
def bolt(c, t, t0, x, seed=1):
    d = t - t0
    if not 0 <= d < .22: return
    r = random.Random(seed); P_ = [(x, -10)]; [P_.append((P_[-1][0] + r.uniform(-70, 70), P_[-1][1] + r.uniform(50, 110))) for _ in range(7)]; ln(c, P_, 18, (.75, .86, 1, .5)); ln(c, P_, 8, (1, 1, 1, 1))
DKN = .52
def night(c, t, X, hosp=True): sky(c, t, STORM, cx=X, hy=850, clouds=.6); stairs(c, DKN, hosp=hosp)
QF = 13.6; SLP = 57.
def qyou(k):
    if k < 36.4: return 0.
    if k < SLP: return K(k, [(36.4, 0.), (SLP, QF)], lin)
    if k < 64: return QF - 3.6
    return K(k, [(64, QF - 3.6), (70.6, NS + .0)], lin)
def youclimb(c, t, k, name=True):
    """YOU with his father on his back"""
    q = qyou(k); h = 400
    if k < 36.4:
        u = ease(seg(k, 33.2, 34.6)); up = ease(seg(k, 34.9, 36.0)); X = lerp(-120, -56, up)
        if k < 34.6: J0 = pd(c, lerp(-250, -200, u), 0, blend(LYB, P(hip=.12, lean=.25, n=(.26, .10), f=(.2, .12), nf=(.30, 0), ff=(.26, 0), head=.5), u), t, 1, k < 34.2); yo(c, K(k, [(30, -40.), (32.4, -40.), (33.2, -90.)]), 0, blend(STD, KNL, ease(seg(k, 32.4, 33.2))), t, -1); return None
        J = yo(c, X, 0, blend(P(KNL, lean=.5, n=(-.04, .18), f=(.0, .2)), P(PIG, nf=(.06, 0), ff=(-.10, 0)), up), t, 1, True, h, -2); onback(c, pd, J, 0, t, name=False); return J
    if SLP <= k < 64:                                        # the wet stone
        X0, Y0, *_ = step(QF); X1, Y1, *_ = step(QF - 3.6); u = ein(seg(k, SLP + .4, SLP + 1.7)); v = ease(seg(k, 62.9, 63.9)); X, Y = lerp(X0, X1 + 20, u), lerp(Y0, Y1 + 26, u); lie = blend(PIG, P(hip=.20, lean=1.05, n=(.28, .12), f=(.24, .16), nf=(-.02, .0), ff=(-.30, -.10), head=.45), ease(seg(k, SLP + .2, SLP + 1.0))); lie = blend(lie, P(hip=.30, lean=.62, n=(.14, .26), f=(.10, .26), nf=(.14, .06), ff=(-.18, -.06), head=-.1), v); J = yo(c, X, Y, lie, t, 1, True, h, -2 if k < 60 else -2); onback(c, pd, J, Y, t, name=False, lift=ease(seg(k, 60.7, 61.4))); return J
    hard = seg(k, 44, 56); base = P(PIG, lean=.42 + .16*hard, hip=.42 - .03*hard, head=-.12 + .35*hard); J, X, Y = climber(yo, c, q, t, h, base, True, -2); onback(c, pd, J, Y, t, name=False); return J
def leftstorm(c, t, k):
    """he was given everything but this"""
    dx, dy_ = -230., 0.
    pull = k > 35.0; tr = [(35.4, 38.4), (40.4, 43.2), (45.4, 48.0)]; q = 0.; s_ = 0
    X = -40.; bk = 1
    if k < 32.4: p = STD; f = -1
    elif k < 35.0: p = P(STD, n=(.20, -.16 + .03*math.sin(t*12)), f=(-.02, .32), head=.35); f = 1
    else:
        f = 1; p = blend(P(hip=.34, lean=.55, n=(-.24, .24), f=(-.20, .26), nf=(.20, 0), ff=(-.10, 0), head=.2), P(hip=.36, lean=.75, n=(-.28, .20), f=(-.24, .22), nf=(.26, 0), ff=(-.12, 0), head=.2), .5 + .5*math.sin(t*13)); X = -52.
        for a, z_ in tr:
            if z_ - .5 <= k < z_ + 1.4: p = blend(p, P(hip=.075, lean=-.35, n=(-.14, .26), f=(.14, .22), nf=(.36, .02), ff=(.26, .0), head=.2), ease(seg(k, z_ - .5, z_)))
        dx += 8*sum(ease(seg(k, a, z_ - .5)) for a, z_ in tr)
        if k > 49.2: p = blend(p, P(hip=.075, lean=.34, n=(.16, -.02), f=(.14, .0), nf=(.24, 0), ff=(.18, 0), head=.65), ease(seg(k, 49.2, 50.2)))
    rd(c, dx, 0, blend(COLL, LYB, 1.) if k > 32 else LYB, t, 1, True, 410, 0); J = hs(c, X, 0, p, t, f)
    32.4 <= k < 35.0 and phone_(c, *J['nh'], t)
def s4(c, t):                                                # 30 lightning, both fall at the same moment
    k = t/BT; SPL[0] = W/2; u = ease(seg(k, 30.5, 31.6)); sh_ = shks(t, [(b(30), 16, 7), (b(31.5), 14, 8)]); z = lerp(1.22, 1.34, seg(k, 30, 32))
    def one_(who, son, c, cx):
        night(c, t, cx); p = blend(blend(STD, COLL, ease(seg(k, 30.4, 31.0))), LYB, ease(seg(k, 31.0, 31.6))); sd(c, -270); who(c, -270, 0, p, t, 1); son(c, -40, 0, blend(STD, P(STD, lean=.15, n=(.28, .02), f=(.2, .05)), ease(seg(k, 31, 31.5))), t, -1)
    half(c, t, True, -160, -215, z, lambda c: (one_(rd, hs, c, 0), bill(c, t, 14)), sh_); half(c, t, False, -160, -215, z, lambda c: one_(pd, yo, c, 200), sh_); line_(c); rain(c, t, .40, 170); bolt(c, t, b(30), 520, 2); bolt(c, t, b(30.1), 1480, 5); flash_(c, t, b(30)); flash_(c, t, b(30.6))
def s5(c, t):                                                # 32 one of them can carry
    k = t/BT; SPL[0] = W*K(k, [(37.6, .5), (39.4, .34), (47.8, .34), (50.6, .24), (54.6, .24), (56.4, .0)]); q = qyou(k); X, Y, *_ = step(q); cam = ease(seg(k, 36, 38.6)); z = K(k, [(32, 1.34), (36, 1.24), (40, 1.10), (46, 1.18), (52, 1.32), (56.5, 1.5)]); cx, cy = lerp(-140, X + 20, cam), lerp(-215, Y - 215, cam); FL = [33, 40, 46, 52.]; sh_ = shks(t, [(b(j), 9, 8) for j in FL] + [(b(37 + i), 4, 11) for i in range(20)])
    half(c, t, True, K(k, [(37.6, -130.), (39.4, -95.), (47.8, -85.), (50.6, -55.)]), -190, K(k, [(32, 1.30), (37.6, 1.34), (39.4, 1.16), (47.8, 1.16), (50.6, 1.25)]), lambda c: (night(c, t, 0), leftstorm(c, t, k), k < 42 and bill(c, t, 8)), shks(t, [(b(j), 10, 8) for j in (38.3, 43.1, 47.9)])); half(c, t, False, cx, cy, z, lambda c: (night(c, t, X), youclimb(c, t, k)), sh_); line_(c); rain(c, t, .44, 190); [bolt(c, t, b(j), xb, i + 3) for i, (j, xb) in enumerate(zip(FL, (420, 1500, 1300, 1050)))]; [flash_(c, t, b(j)) for j in FL]
def s6(c, t):                                                # 57 the wet stone, and the finger
    k = t/BT
    if 62.0 <= k < 62.9: return memory(c, t, k)
    q = QF; X0, Y0, *_ = step(QF); X1, Y1, *_ = step(QF - 3.6); u = ease(seg(k, 57.4, 59)); z = K(k, [(57, 1.5), (58.6, 1.45), (60, 1.6), (64, 1.95)]); cx, cy = lerp(X0 + 20, X1 + 10, u), lerp(Y0 - 215, Y1 - 165, u); SPL[0] = 0; view(c, t, cx + shk(t, b(58.7), 26, 7)[0], cy + shk(t, b(58.7), 26, 7)[1], z); night(c, t, X0); J = youclimb(c, t, k); dust(c, X1 + 60, Y1, t, b(58.7), 12, 4, (.7, .78, .95, 1), 150, .6); c.restore(); rain(c, t, .44, 190); bolt(c, t, b(57.1), 1500, 8); flash_(c, t, b(57.1))
def memory(c, t, k):
    """one beat of a sunny road"""
    SPL[0] = 0; view(c, t, 90, -215, 1.75); sky(c, t, GOLDEN, cx=300, hy=850, sun=(1500, 200)); yard(c, False, t); bike(c, RK + 40, 0, rgb('#4a86c9')); J = pd(c, -90, 0, POINT, t, 1); finger(c, J); yo(c, RK + 215, 0, blend(DOWN, STD, .15), t, -1, True, 250); c.restore(); c.set_source_rgba(1, .9, .65, .16 + .5*(1 - clamp((k - 62)/.25))); c.paint()
def s7(c, t):                                                # 64 up
    k = t/BT; q = qyou(k); X, Y, *_ = step(q); SPL[0] = 0
    if k < 70.6: cx, cy, z = lerp(X, X + 200, seg(k, 64, 70)), Y - 230, K(k, [(64, 1.55), (66, 1.15), (70.6, 1.0)])
    else: cx, cy, z = K(k, [(70.6, (XT + 150., YT - 230., 1.0)), (73, (XT + 230., YT - 230., 1.12))])
    sky(c, t, STORM, RISE, .35*seg(k, 68, 74), cx=X, hy=850, clouds=.6); view(c, t, cx + shks(t, [(b(64), 24, 7)] + [(b(64.5 + .5*i), 5, 12) for i in range(12)])[0], cy, z); stairs(c, DKN - .1*seg(k, 68, 74))
    if k < 70.6: youclimb(c, t, k)
    else: x = lerp(XT - 56, XT + 330, seg(k, 70.6, 73.2)); J = yo(c, x, YT, P(gait(x, 400), lean=.40, n=(-.06, .20), f=(-.02, .22)), t, 1, True, 400, -2); onback(c, pd, J, YT, t, name=False)
    c.restore(); rain(c, t, .44*(1 - seg(k, 69, 73)), 190); flash_(c, t, b(64)); burst(c, W/2, H/2, t, b(64), W1, 900, 26, 2, .35)
# ---- 5. he comes back for the other one
def s8(c, t):                                                # 73.2
    k = t/BT; cr = seg(k, 76.4, 76.5); SPL[0] = W/2
    def low(c):
        rd(c, -230, 0, blend(LYB, P(hip=.12, lean=.2, n=(.1, .2), f=(.05, .2), nf=(.30, 0), ff=(.26, 0), head=.3), ease(seg(k, 78.4, 79.4))), t, 1, True); g = ease(seg(k, 77.6, 78.6)); hs(c, -50, 0, blend(blend(P(hip=.075, lean=.34, n=(.16, -.02), f=(.14, .0), nf=(.24, 0), ff=(.18, 0), head=.65), P(hip=.10, lean=.05, n=(.26, -.16), f=(.10, .16), nf=(.26, 0), ff=(.2, 0), head=-.3), ease(seg(k, 76.8, 77.3))), P(STD, n=(.24, .0)), g), t, 1)
    if k < 76.4:
        half(c, t, True, -90, -200, 1.4, lambda c: (night(c, t, 0), low(c)));
        def R(c): sky(c, t, STORM, RISE, .4, cx=X_, hy=850); stairs(c, .40); yo(c, X_, Y_, P(STD, head=.3) if k < 74.4 else P(gait(-X_*.8, 400, True)), t, -1)
        q = K(k, [(73.2, float(NS)), (74.4, float(NS)), (76.4, 12.)], lin); X_, Y_, *_ = step(q); half(c, t, False, X_ - 60, Y_ - 215, 1.2, R); line_(c); rain(c, t, .30, 130); return
    e = k - 76.4; z = lerp(1.30, 1.42, seg(k, 76.4, 82)); view(c, t, lerp(20, -20, ease(e/2)), -205, z); sky(c, t, STORM, RISE, .45 + .1*e, cx=0, hy=850); stairs(c, .36); x = K(k, [(76.4, 330.), (77.2, 100.), (90, 100.)]); y = K(k, [(76.4, -150.), (77.2, 0.)], ein) if k < 77.2 else 0
    x2 = 118.; low(c); up = ease(seg(k, 79.2, 79.8)); p = P(gait(-x, 400, True)) if k < 77.2 else blend(blend(STD, P(STD, lean=.12, n=(.28, .02)), ease(seg(k, 77.2, 77.7))), STD, ease(seg(k, 78.6, 79.0))); f = -1
    if k > 79.0: f = 1; p = blend(STD, P(POINT, n=(.32, -.15)), up)
    J = yo(c, x2 + (x - 100), y, p, t, f); up > .5 and finger(c, J, 400, WHITE); c.restore(); rain(c, t, .28*(1 - seg(k, 77, 81)), 120)
    if e < 1.6:                                              # the white line breaks
        r = random.Random(5); [((c.save(), c.translate(W/2 + r.uniform(-1, 1)*900*e*BT*2, 45 + 90*i + 300*e*BT*r.uniform(-1, 1) + 1500*(e*BT)**2), c.rotate(r.uniform(-7, 7)*e*BT*2), box(c, -7, -46, 14, 92, (1, 1, 1, 1 - e/1.6), 0, (*INK[:3], 1 - e/1.6), 7), c.restore())) for i in range(12)]; burst(c, W/2, H/2, t, b(76.4), W1, 700, 22, 4, .35)
def s9(c, t):                                                # 82 both of them carry
    k = t/BT; q = (k - 82)*1.6 + 1; X, Y, *_ = step(q); z = lerp(1.15, 1.0, seg(k, 82, 87)); view(c, t, X - 10, Y - 220, z); sky(c, t, STORM, RISE, .9 + .1*seg(k, 82, 85), cx=X, hy=850, sun=(int(1500 - 40*(k - 82)), int(560 - 34*(k - 82)))); stairs(c, .16)
    hx, hy = X - 6, Y; J2, *_ = climber(hs, c, q - 1.35, t, 400, P(CLB, lean=.16, n=(.22, .0), f=(.20, .04)), True); J1, *_ = climber(yo, c, q + 1.35, t, 400, P(CLB, lean=.16, n=(-.17, .13), f=(-.20, .10)), True); mx, my = (J1['sh'][0] + J2['sh'][0])/2, (J1['sh'][1] + J2['sh'][1])/2; bob = 4*math.sin(k*2*PI); h = 400; p = P(hip=.40, lean=.06, n=((J1['sh'][0] - mx)/h - .02, -.03), f=((J2['sh'][0] - mx)/h + .02, .05), nf=(.05, .05), ff=(-.08, .02), head=.35); rd(c, mx, my + (.40 + .27)*h + bob, p, t, 1, False, 400, -6); c.restore()
def s10(c, t):                                               # 87 a new morning, a new fall
    k = t/BT; e = k - 87; z = K(k, [(87, 1.13), (90, 1.20), (96, 1.28)]); view(c, t, K(k, [(87, -70.), (90, -50.), (96, -10.)]), -240, z); sky(c, t, RISE, DAY, .25 + .5*seg(k, 87, 96), cx=0, hy=840, sun=(360, 250)); G = rgb('#74b069'); r = random.Random(2)
    [(box(c, X - 16, -260, 32, 262, rgb('#7a5a44'), 4, INK, 8), circ(c, X, -330, 128, INK), circ(c, X, -330, 119, rgb('#5a9a62'))) for X in (-820, 900)]; vgrad(c, -1500, 0, 3000, 900, [(0, mixc(G, W1, .12)), (.12, G), (1, mixc(G, (0, 0, 0, 1), .65))]); ln(c, [(-1500, 0), (1500, 0)], 10, INK); poly(c, [(-1500, 30), (1500, 30), (1500, 140), (-1500, 140)], rgb('#e6ddcf'))
    bx = -560; [box(c, bx + q, -78, 22, 80, rgb('#53618a'), 3, INK, 7) for q in (-130, 110)]; box(c, bx - 170, -186, 340, 30, rgb('#a8703f'), 8, INK, 8); box(c, bx - 170, -104, 340, 28, rgb('#a8703f'), 8, INK, 8); SITC = P(hip=.24, lean=.02, n=(.16, .16), f=(.14, .18), nf=(.20, 0), ff=(.16, 0), head=.0); rd(c, bx - 78, 0, P(SITC), t, 1, False); pd(c, bx + 72, 0, P(SITC), t, 1, False); text(c, 'DAD', bx - 74, -372, 42, LRD, sp=3); text(c, 'DAD', bx + 78, -372, 42, LPD, sp=3)
    pt = ease(seg(k, 90.6, 91.2)); KC = rgb('#ffcb3d'); X0 = 150.; J1 = hs(c, -262, 0, blend(STD, POINT, pt), t, 1); J2 = yo(c, -70, 0, blend(STD, POINT, pt), t, 1); pt > .5 and (finger(c, J1, 400, HSC), finger(c, J2, 400, WHITE)); [sd(c, x) for x in (-262, -70)]
    kid = lambda c_, x, y, p, t_, f=1, nm_=False, h=230, dy=0: man(c_, x, y, h, alive(p, t_), f, col=KC); col = rgb('#e0584a'); rk = 330.
    if k < 88.9: x = lerp(-20, rk - 70, ease((k - 87)/1.9)); rider(c, x, t, col, kid, 230, wob=.10*math.sin(k*8))
    elif k < 89.7: u = (k - 88.9)/.8; bike(c, rk - 60 + 40*u, 0, col, .3*math.sin(PI*u), 1., ease(u)); kid(c, rk + 190*u, -110*math.sin(PI*(.25 + .75*u)), P(FLYF, rot=.5*u), t)
    elif k < 92.6: s_ = ease(seg(k, 91.4, 92.0)); bike(c, rk - 20, 0, col, 0, 1., 1 - s_); kid(c, lerp(rk + 190, rk - 10, ease(seg(k, 91.9, 92.6))), 0, blend(DOWN, STD, ease(seg(k, 91.0, 91.6))), t)
    else: x = rk - 10 + 760*((k - 92.6)/3.4)**1.5; rider(c, x, t, col, kid, 230, wob=.05*math.sin(k*8)*(1 - seg(k, 92.6, 94)))
    k < 92.6 and rock(c, rk); dust(c, rk + 190, 0, t, b(89.65), 10, 3, (.9, .85, .7, 1), 130, .7); c.restore()
SH_ = [(-1, s1), (b(12), s2_), (b(21), s3), (b(30), s4), (b(32), s5), (b(57), s6), (b(64), s7), (b(73.2), s8), (b(82), s9), (b(87), s10)]
draw = timed(shots(SH_)); ED.HITS = []; ED.BEAT = BT; ED.DROP = b(32); ED.END = b(56); ED.SPEED = lambda t: 0.
if __name__ == "__main__":
    m = sys.argv[1]
    if m == 'pv':
        T = [b(float(x)) for x in sys.argv[2].split(',')]; n = int(sys.argv[3]) if len(sys.argv) > 3 else 4; w = 1920//n; ims = []
        for t in T: im = cv2.resize(s2.frame(draw, t), (w, w*9//16), interpolation=cv2.INTER_AREA); cv2.putText(im, f'{t/BT:.1f}', (5, 18), 0, .55, (0, 255, 255), 2); ims.append(im)
        while len(ims) % n: ims.append(np.zeros_like(ims[0]))
        cv2.imwrite('/tmp/pv.jpg', np.vstack([np.hstack(ims[i:i + n]) for i in range(0, len(ims), n)]), [1, 88])
    if m == 'go': render(draw, DUR, '/home/claude/neon2/out3/D_v.mp4'); print('video ok')
