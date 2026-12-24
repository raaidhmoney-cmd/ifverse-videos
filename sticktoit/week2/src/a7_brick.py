"""7. One Brick a Day. 30 s. FUNK DE BELEZA drop 90.65 -> 9.0"""
from sets import *
DUR = 30.; DROP = 9.; HM = 540; B = 60/106.
TOM, TOD = rgb('#ff6a5c'), WHITE
DAY = lambda t: K(t, [(0, 1.), (1.6, 1.), (5.6, 30., lin), (6.6, 30.), (9.0, 34., lin), (19.3, 365., lin)]) if t < 26.6 else 1
NB = lambda t: K(t, [(0, 0.), (.12, 0.), (.13, 1.), (1.6, 1.), (5.6, 20., lin), (5.95, 20.), (5.96, 5.), (7.0, 5.), (9.0, 14., lin), (16.6, 130., lin)])
MD = [(0, 'day'), (1.7, 'day'), (2.3, 'sunset'), (2.9, 'night'), (3.4, 'night'), (3.9, 'dawn'), (4.6, 'day'), (9.2, 'day'), (9.8, 'sunset'), (10.4, 'night'), (11.0, 'dawn'), (11.6, 'day'), (12.4, 'rain'), (13.1, 'rain'), (13.7, 'day'), (14.5, 'night'), (15.1, 'snow'), (16.4, 'snow'), (17.0, 'dawn'), (17.7, 'day'), (18.6, 'day'), (19.4, 'rain'), (25.4, 'rain'), (26.8, 'dawn'), (99, 'dawn')]
CAM = smooth([(0, (450, -215, .92)), (.75, (452, -212, .94)), (1.35, (690, -195, 1.26)), (2.0, (440, -235, .90)), (3.6, (440, -235, .92)), (5.4, (440, -235, .94)), (6.0, (640, -200, 1.24)), (7.4, (780, -200, 1.36)), (8.8, (780, -200, 1.36)), (9.5, (450, -250, .90)), (12.5, (460, -270, .88)), (16.3, (500, -320, .84)), (17.6, (560, -350, .78)), (19.0, (540, -330, .80)), (20.4, (280, -260, 1.08)), (22.2, (210, -240, 1.14)), (23.5, (560, -240, 1.10)), (24.5, (985, -240, 1.18)), (25.6, (985, -240, 1.24)), (27.0, (520, -220, 1.14)), (30, (500, -210, 1.22))])
SH = shaker([(.13, 22), (5.95, 24), (9, 24), (16.6, 20), (20.9, 24), (22.3, 18), (25.3, 14)] + [(9 + k*B, 5) for k in range(1, 14)])
HX, BW, BH, NX, NY = 760, 62, 40, 9, 14           # house left edge, bricks
r0 = random.Random(3); BC = [mixc(rgb('#d9694a'), rgb('#a8452f'), r0.random()) for _ in range(300)]
OPEN = lambda i, j: (j < 7 and 5 <= i <= 6) or (6 <= j < 10 and 1 <= i <= 2)
CELLS = [(i, j) for j in range(NY) for i in range(NX) if not OPEN(i, j)]
def brick(c, x, y, k, rot=0): c.save(); c.translate(x, y); c.rotate(rot); box(c, -BW/2, -BH/2, BW, BH, BC[k % 300], 5, INK, 5); c.set_source_rgba(1, 1, 1, .16); c.rectangle(-BW/2 + 7, -BH/2 + 6, BW - 14, 6); c.fill(); c.restore()
def pos(k): i, j = CELLS[min(k, len(CELLS)-1)]; return HX + i*BW + BW/2, -(j*BH + BH/2)
TOP_ = lambda t: (CELLS[min(int(NB(t)), len(CELLS)-1)][1])
def house(c, t):
    n = int(NB(t)*len(CELLS)/130.) if NB(t) > 20 else int(NB(t)); full = t >= 16.6
    if n > 40: box(c, HX + 5*BW + 4, -7*BH, 2*BW - 8, 7*BH, rgb('#2c1c1c')); box(c, HX + BW + 4, -10*BH, 2*BW - 8, 4*BH, rgb('#2c1c1c'))
    for k in range(min(n, len(CELLS))): brick(c, *pos(k), k)
    if full:
        lit = m_lit(t); g = back(seg(t, 16.6, 17.0)); y = -NY*BH; w = NX*BW
        c.save(); c.translate(HX + w/2, y); c.scale(g, g); box(c, w*.22, -300, 74, 200, rgb('#8d3b2b'), 4, INK, 7); poly(c, [(-w/2 - 60, 8), (0, -250), (w/2 + 60, 8)], rgb('#34507a')); c.move_to(-w/2 - 60, 8); c.line_to(0, -250); c.line_to(w/2 + 60, 8); c.close_path(); c.set_source_rgba(*INK); c.set_line_width(10); c.stroke(); circ(c, 0, -96, 46, INK); circ(c, 0, -96, 37, lit); c.restore()
        box(c, HX + BW + 2, -10*BH, 2*BW - 4, 4*BH, lit, 0, INK, 8); c.set_line_width(6); c.set_source_rgba(*INK); c.move_to(HX + 2*BW, -10*BH); c.line_to(HX + 2*BW, -6*BH); c.move_to(HX + BW, -8*BH); c.line_to(HX + 3*BW, -8*BH); c.stroke()
        o = ease(seg(t, 23.2, 23.6))*(1 - ease(seg(t, 25.2, 25.5))); box(c, HX + 5*BW, -7*BH, 2*BW, 7*BH, rgb('#ffe6a6'), 0, INK, 8); o < .98 and box(c, HX + 5*BW + 2*BW*o*.85, -7*BH, 2*BW*(1 - o*.85), 7*BH, rgb('#7a4a2e'), 0, INK, 8)
        for i in range(8):
            q = (t*.35 + i/8.) % 1; shade(c, HX + w*.22 + w/2 + 37 + 50*q + 14*math.sin(i + t*2), y - 300 - 240*q, 34 + 60*q, (.9, .9, .95), .30*(1-q)*g)
def m_lit(t): return rgb('#ffe08a')
SOFA0 = 120
def sofa(c, x, y, rot=0, grime=0.):
    c.save(); c.translate(x, y); c.rotate(rot); col = mixc(rgb('#3f8f8a'), rgb('#4d5a4a'), grime); d = mixc(col, (0, 0, 0, 1), .3)
    box(c, -210, -270, 90, 250, col, 34, INK, 8); box(c, -190, -130, 400, 80, mixc(col, (1, 1, 1, 1), .12), 22, INK, 8); box(c, -200, -70, 420, 56, d, 14, INK, 8); box(c, 150, -170, 76, 156, col, 26, INK, 8); [box(c, q, -18, 22, 22, INK) for q in (-180, 180)]
    if grime > .3: 
        c.set_source_rgba(1, 1, 1, .35*grime); c.set_line_width(3)
        for k in range(5): c.move_to(-205, -262 + k*22); c.line_to(-205 + 110 - k*22, -266); c.stroke()
    c.restore()
def bubble(c, x, y, s, a, w=330):
    if a < .02: return
    c.save(); c.translate(x, y); c.scale(a, a); box(c, -w/2, -112, w, 84, (1, 1, 1, 1), 32, INK, 7); poly(c, [(-20, -32), (22, -32), (-14, 4)], (1, 1, 1, 1)); text(c, s, 0, -56, 44, INK, sp=1, out=0); c.restore()
def scene(c, t):
    m, n, u = modes(t, MD); cx, cy, z = CAM(t); cam = Cam(cx, cy, z, *SH(t)); city(c, cam, m, n, u); c.save(); cam.apply(c); lamps(c, Cam(cx, cy, z), m)
    house(c, t); gr = seg(t, 9, 19)
    # TOMORROW and the sofa
    fly = seg(t, 20.9, 22.4); sx = SOFA0 + (0 if t < 19.6 else -40*ease(seg(t, 19.8, 20.9))); sy = 40
    if t >= 20.9: d = t - 20.9; sofa(c, sx - 760*d - 300*d*d, sy - 760*d + 260*d*d, -3.2*d, gr)
    else:
        sofa(c, sx, sy, 0, gr)
        for i in range(int(K(t, [(2, 0.), (6, 3., lin), (19, 13., lin)]))): r = random.Random(i); box(c, sx - 250 + r.uniform(0, 560), 26 + r.uniform(0, 40), 36, 44 if i % 2 else 22, (rgb('#d9b25a'), rgb('#e0475b'), rgb('#9aa6bd'))[i % 3], 6, INK, 5)
    lie = lambda q: P(hip=.36, lean=-.42, n=(.24, .06 + .008*math.sin(q*12)), f=(.22, .10), nf=(.36, .22), ff=(.30, .21), head=.55)
    laugh = lambda q: P(lie(q), n=(.32, .02), head=-.1 + .05*math.sin(q*24), lean=-.36 + .05*math.sin(q*24)); kick = P(hip=.40, lean=-.30, n=(.1, .2), f=(-.15, .2), nf=(.42, .34), ff=(.16, .16), head=.1)
    scare = lambda q: P(hip=.40, lean=.1, n=(.1, -.28 + .04*math.sin(q*30)), f=(-.1, -.28), nf=(.24, .16), ff=(.18, .16), head=-.1)
    ph = lambda c, a, b, h: (box(c, a[0] - 6, a[1] - 46, 32, 56, INK, 6), box(c, a[0] - 1, a[1] - 40, 22, 43, rgb('#9fd0ff'), 3))
    if t < 20.9: man(c, sx - 40, sy - 18, HM, seq(t, [(0, lie), (4.6, lie), (4.8, laugh), (5.55, laugh), (5.7, kick, eout), (5.95, kick), (6.2, laugh), (7.6, laugh), (7.9, lie), (19.5, lie), (19.8, scare)]), 1, col=TOM, label="TOMORROW", prop=ph if t < 4.6 or 7.9 < t < 19.6 else None)
    elif t < 26.4:                                          # blown away, holds the lamp post, then runs to the door
        LX = 200; hold = lambda q: P(hip=.5, lean=1.45, n=(.30, -.10), f=(.30, -.04), nf=(-.42, .52 + .05*math.sin(q*22)), ff=(-.40, .44 + .05*math.sin(q*22 + 1)), head=-.3)
        TX = PT(t); pose = seq(t, [(20.9, scare), (21.2, hold), (22.6, hold), (22.9, lambda q: P(gait(PT.d(q), HM, True, lean=.55), head=-.1)), (24.3, lambda q: P(gait(PT.d(q), HM, True, lean=.5), head=-.1)), (24.55, P(HAND, lean=.3)), (24.9, P(HAND, lean=.3)), (25.1, lambda q: gait(PT.d(q), HM))])
        a = 1 - seg(t, 25.0, 25.25); man(c, TX, 10, HM, pose, 1, col=TOM, label="TOMORROW", a=a) if a > 0 else None
    # ball that breaks the first wall
    if 5.6 < t < 6.6: q = seg(t, 5.62, 5.95); bx = lerp(330, HX + 60, q) if q < 1 else HX + 60 - 260*(t - 5.95); circ(c, bx, -120 - 160*math.sin(PI*q) if q < 1 else -60 + 300*(t-5.95)**2, 40, INK); circ(c, bx, -120 - 160*math.sin(PI*q) if q < 1 else -60 + 300*(t-5.95)**2, 33, rgb('#ff9d3b'))
    debris(c, HX + 60, -70, t, 5.95, n=17, seed=2, col=rgb('#c9583d'), v=620, size=60, ground=20, dirx=.3); burst(c, HX + 60, -90, t, 5.95, rgb('#ffd0b0'), 300, seed=2)
    # TODAY lays bricks: takes one from the pile on the right, sets it on the wall
    if t < 19.2:
        per = K(t, [(0, 1.)]); fast = t >= 9; T0 = 9 if fast else 1.6; pr = B if fast else .8; ph_ = ((t - T0)/pr) % 1 if t > T0 else (.62 if t > .13 else .55 + t)
        top = TOP_(t); sc = max(0, top - 4)*BH if t > 9 else 0; sc = max(0, K(t, [(9, 0.), (10.6, 0.), (16.4, (NY - 5)*BH*1., lin), (16.9, (NY-5)*BH*1.), (17.6, 0.)]))
        X0 = HX - 150; fy = 14 - sc
        if sc > 2: 
            for q in (-70, 60): box(c, X0 + q, fy, 12, sc + 6, rgb('#c9a26a'), 0, INK, 4)
            for k in range(1, int(sc/110) + 1): box(c, X0 - 70, 14 - k*110 + 20, 142, 10, rgb('#c9a26a'), 0, INK, 4)
            box(c, X0 - 110, fy, 220, 18, rgb('#e0bb80'), 4, INK, 6)
        tx, ty = pos(int(NB(t)*len(CELLS)/130.) if NB(t) > 20 else int(NB(t))); hh = clamp((fy - .74*HM - ty)/HM*-1, -.34, .34)
        pick = P(hip=.36, lean=.5, n=(-.02, .34), f=(.05, .34), nf=(.10, 0), ff=(-.12, 0), head=.3); lift = P(hip=.45, lean=-.04, n=(.16, .02), f=(.14, .08), nf=(.08, 0), ff=(-.08, 0)); put = P(hip=.44, lean=.26, n=(.31, clamp(hh, -.3, .25)), f=(.27, clamp(hh + .06, -.25, .3)), nf=(.12, 0), ff=(-.12, 0), head=.05)
        pose = seq(ph_, [(0, pick), (.18, pick), (.5, lift), (.72, put, eout), (.86, put), (1., pick)])
        if t < 1.7: pose = seq(t, [(0, P(hip=.44, lean=-.05, n=(.16, -.30), f=(.12, -.28), nf=(.12, 0), ff=(-.12, 0))), (.13, P(pick, n=(.26, .26), f=(.22, .30)), ein), (.8, P(pick, n=(.26, .26), f=(.22, .30))), (1.2, UP), (1.5, UP), (1.7, pick)])
        if 5.9 < t < 8.7: pose = seq(t, [(5.9, put), (6.05, P(UP, lean=-.25, n=(-.1, -.2), f=(-.15, -.1))), (6.5, P(UP, head=.5)), (7.2, P(UP, head=.5)), (7.5, FIST), (7.9, FIST), (8.2, pick), (8.6, lift), (8.7, lift)])
        if 16.6 < t: pose = seq(t, [(16.6, CHEER), (17.0, CHEER), (17.8, UP), (18.4, UP), (19.1, UP)]); 
        a = 1 - seg(t, 18.7, 19.1); X_ = X0 + (0 if t < 17.8 else 520*ease(seg(t, 17.8, 18.9)))
        if t > 17.8: pose = gait(X_ - X0, HM)
        has = (t < .13) or (t > 1.7 and .15 < ph_ < .74 and not 5.9 < t < 8.2 and t < 16.6)
        sc < 3 and shadow(c, X_, 14, HM); J = man(c, X_, fy, HM, pose, 1, col=TOD, label="TODAY", a=a, prop=(lambda c, nh, fh, h: brick(c, nh[0] + 22, nh[1] + 4, int(NB(t)))) if has else None)
        if t < 9.2 and sc < 3: [brick(c, X0 - 150 + (k % 3)*66 - 0, 16 - 40*(k//3), k + 50) for k in range(6)]
    burst(c, HX + BW/2, -30, t, .13, GOLD, 360, n=18, seed=1); dust(c, HX + 30, 0, t, .13, n=14, seed=1, R=150)
    for k in range(1, 14): tt = 9 + k*B - B*.28; kx, ky = pos(int(NB(tt)*len(CELLS)/130.)); burst(c, kx, ky, t, tt, GOLD, 130, n=8, seed=k, life=.25)
    burst(c, HX + 280, -NY*BH - 120, t, 16.6, GOLD, 560, n=24, seed=9)
    if t > 23.2 and t < 25.45: man(c, HX + 5.9*BW + 26*ease(seg(t, 24.95, 25.3)), 4, HM*.92, seq(t, [(23.2, UP), (24.2, UP), (24.5, HAND), (24.85, HAND), (25.1, UP)]), -1, col=TOD, label="TODAY", a=1 - seg(t, 25.05, 25.35))
    if t > 26.4:                                            # next morning
        g = ease(seg(t, 26.4, 27.0)); x1 = 250; p = seq(t, [(26.4, P(UP, n=(.16, .02), f=(.14, .08))), (27.1, P(UP, n=(.16, .02), f=(.14, .08))), (27.6, P(hip=.36, lean=.5, n=(.26, .26), f=(.22, .30), nf=(.10, 0), ff=(-.12, 0), head=.2), ein), (28.6, P(hip=.36, lean=.5, n=(.26, .26), f=(.22, .30), nf=(.10, 0), ff=(-.12, 0), head=.2)), (29.1, UP)])
        shadow(c, x1, 14, HM); man(c, x1, 14, HM, p, 1, col=TOM, label="TOMORROW" if t < 27.6 else "TODAY", prop=(lambda c, nh, fh, h: brick(c, nh[0] + 22, nh[1] + 4, 7)) if t < 27.6 else None)
        if t >= 27.6: brick(c, x1 + 200, 0, 7); burst(c, x1 + 200, -10, t, 27.6, GOLD, 320, n=18, seed=3)
        shadow(c, 700, 14, HM); man(c, 690, 14, HM, P(UP, head=.1, n=(.05, .30)), -1, col=TOD, label="TODAY" if t < 27.6 else None)
    b_ = lambda a, e: back(seg(t, a, a + .2))*(1 - seg(t, e - .15, e))
    bubble(c, 222, -480, "I'LL START TOMORROW", b_(-1, 1.0), 590); bubble(c, 250, -470, "TOMORROW.", b_(2.4, 4.4)); bubble(c, 270, -470, "ONE BRICK?? LOL", b_(4.6, 5.6), 460); bubble(c, 250, -470, "TOMORROW.", b_(10.2, 12)); bubble(c, 250, -470, "TOMORROW.", b_(13.6, 15.4)); bubble(c, 250, -470, "TOMORROW.", b_(17.4, 19.1))
    c.restore(); return m, n, u
PT = Path([(0, 120), (20.9, 80), (21.3, -95), (22.6, -95), (24.3, 850), (24.9, 870), (25.3, 1110), (31, 1110)], DUR)
def draw(c, t):
    m, n, u = scene(c, t); rn = (1 if m == n == 'rain' else u if n == 'rain' else 1-u if m == 'rain' else 0); sn = (1 if m == n == 'snow' else u if n == 'snow' else 1-u if m == 'snow' else 0)
    big = seg(t, 19.2, 20.4)*(1 - seg(t, 25.4, 26.4)); rn > 0 and rain(c, t, (.4 + .5*big)*rn, n=150 + int(170*big), slant=.25 - 0*big if big < .01 else .25); sn > 0 and snow(c, t, .9*sn)
    if big > 0:
        r = random.Random(4); 
        for i in range(26): y = r.uniform(300, 1700); x = ((-t*r.uniform(2000, 3400) + r.uniform(0, 3000)) % 2200) - 500; c.set_source_rgba(.85, .92, 1, .28*big*r.uniform(.3, 1)); c.set_line_width(r.uniform(2, 6)); c.move_to(x, y); c.curve_to(x + 120, y - 26, x + 240, y + 26, x + 380, y); c.stroke()
        for tt in (19.7, 21.6, 23.0): flash(c, t, tt, .5, .22)
    d = DAY(t); text(c, f"DAY {d:.0f}", 540, 340, 160, mixc((1, 1, 1, 1), GOLD, clamp(d/365)), font="Anton", sp=8, out=.07, scale=1 + .05*max(0, 1 - ((t - 9) % B)/.15)*(9 < t < 19.3) + .18*max(0, 1 - (t - 26.6)/.2)*(t >= 26.6))
    flash(c, t, DROP); flash(c, t, .13, .35, .1)
EV = [(0, 'whoosh', .6), (.13, 'impact', 1), (.14, 'clank', .9), (1.9, 'pop', .8), (4.6, 'pop', .8), (5.62, 'whoosh', .9), (5.95, 'impact', 1), (5.97, 'clank', .9), (7.6, 'riser', .8), (9, 'impact', 1), (10.2, 'pop', .7), (13.6, 'pop', .7), (17.4, 'pop', .7), (16.6, 'impact', 1), (19.7, 'impact', 1), (20.0, 'bus', .9), (20.9, 'whoosh', 1), (21.6, 'impact', .8), (22.0, 'bus', .9), (23.0, 'impact', .8), (23.2, 'door', .8), (25.3, 'door', 1), (27.6, 'impact', .9), (27.62, 'clank', .9)] + [(1.6 + .8*k + .58, 'clank', .55) for k in range(5)] + [(9 + B*k + .4, 'clank', .5) for k in range(13)]
TT = [0, .15, .9, 2.2, 3.5, 4.9, 5.65, 5.97, 6.6, 7.7, 8.7, 9.3, 10.5, 11.8, 13.0, 14.4, 15.8, 16.7, 18.2, 19.5, 20.6, 21.1, 22.0, 23.3, 24.0, 24.7, 25.4, 26.9, 27.7, 29.5]
ED.HITS = [.13, 5.95, 16.6, 27.6]; ED.BEAT = 60/106.; ED.DROP = 9.0; ED.END = 19.3; ED.FG = foreground('grass', CAM, 0, 99, 1900); ED.SPEED = speedof(CAM)
if __name__ == "__main__":
    if sys.argv[1] == 'sheet': sheet(draw, TT, '/tmp/a.jpg')
    else: render(draw, DUR, 'out/a7_v.mp4'); mux('out/a7_v.mp4', EV, "816f267a-FUNK_DE_BELEZA_SLOWED.mp3", 90.65 - DROP, DUR, 'out/7 - One Brick a Day.mp4'); print('ok')
