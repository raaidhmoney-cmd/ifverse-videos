"""3. Same $100. 30 s. ELECTROSOULS drop 108.5 -> 9.0"""
from sets import *
DUR = 30.; DROP = 9.; HM = 500
SP, BU = rgb('#ff5d5d'), WHITE
DAY = lambda t: K(t, [(0, 1.), (4.4, 2., lin), (9.0, 14., lin), (19.2, 365., lin)]) if t < 27.2 else 1
MB = lambda t: K(t, [(0, 100.), (3.1, 100.), (3.35, 0.), (7.3, 0.), (7.4, 1.), (9., 1.), (11., 60., lin), (13.4, 900., lin), (16.4, 4200., lin), (19.2, 12000., lin)])
MS = lambda t: K(t, [(0, 100.), (1.75, 100.), (1.9, 40.), (3.0, 40.), (3.15, 15.), (4.1, 15.), (4.25, 0.)])
MODT = [(0, 'day'), (4.3, 'day'), (5.0, 'rain'), (8.6, 'rain'), (9.1, 'day'), (10.6, 'day'), (11.1, 'night'), (11.8, 'night'), (12.3, 'sunset'), (13.2, 'sunset'), (13.7, 'snow'), (15.2, 'snow'), (15.7, 'night'), (16.4, 'night'), (16.9, 'day'), (18.2, 'day'), (19.4, 'sunset'), (27, 'sunset'), (28, 'dawn'), (99, 'dawn')]
def bill(c, x, y, s=1., rot=0., txt="$100"):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); box(c, -62, -32, 124, 64, rgb('#7ddc9c'), 7, INK, 6); circ(c, 0, 0, 23, rgb('#4fae72')); text(c, txt, 0, 11, 30, font="Anton", sp=1, out=.12); c.restore()
def plate(c, s, x, y, size, a=1.):
    c.select_font_face("Anton"); c.set_font_size(size); w = sum(c.text_extents(q)[4] + 3 for q in s) + size*.5
    if a > 0: box(c, x - w/2, y - size*1.06, w, size*1.28, (.03, .035, .08, .88*a), size*.22, (1, 1, 1, .16*a), 4)
def purse(c, x, y, v, col): x = 132 if v < 1000 else x; plate(c, f"${v:,.0f}", x, y, 78); text(c, f"${v:,.0f}", x, y, 78, col, font="Anton", sp=3, out=.09)
def shopfront(c, x, w, name, col, h=430):
    box(c, x, -50 - h, w, h, mixc(col, (0, 0, 0, 1), .25), 10, INK, 8); box(c, x + 22, -50 - h + 118, w - 44, h - 175, (.92, .96, 1, .55), 8, INK, 6); box(c, x - 14, -50 - h + 70, w + 28, 46, col, 8, INK, 7); text(c, name, x + w/2, -50 - h + 54, 50, font="Anton", sp=4)
def person(c, x, p, col, h=460, face=1, y=6, **k): shadow(c, x, y, h); return man(c, x, y, h, p, face, col=col, **k)
# ---- top panel ----
PS = Path([(0, 60), (.7, 120), (1.6, 520), (1.95, 560), (2.7, 900), (3.1, 930), (3.9, 1290), (4.2, 1310), (5.0, 1700), (30, 1700)], DUR)
def bags(n):
    def f(c, nh, fh, hd):
        for i in range(n): hx, hy = (nh, fh)[i % 2]; box(c, hx - 34 + 8*i, hy + 8, 62, 66, (rgb('#ff8a4c'), rgb('#4fb4ff'), rgb('#ffcf5c'))[i], 6, INK, 5)
    return f
def spender(c, t):
    m, n, u = modes(t, MODT); cx, cy, z = CS(t); cam = Cam(cx, cy, z, *SH(t)); city(c, cam, m, n, u, road=False); c.save(); cam.apply(c)
    shopfront(c, 330, 330, "SHOES", rgb('#e0475b')); shopfront(c, 760, 330, "BURGERS", rgb('#f0912f')); shopfront(c, 1190, 330, "GAMES", rgb('#7b5be0'))
    x = PS(t); bx = 1700
    box(c, bx - 190, -150, 380, 24, rgb('#8a5a3c'), 8, INK, 6); box(c, bx - 190, -250, 380, 22, rgb('#8a5a3c'), 8, INK, 6); [box(c, bx + d, -140, 18, 150, rgb('#39404f'), 0, INK, 5) for d in (-160, 142)]
    walk = lambda q: gait(PS.d(q), HM); n_ = (t > 1.85) + (t > 3.1) + (t > 4.2); got = P(UP, n=(.20, -.05), head=-.1)
    cheer = lambda q: P(CHEER, hip=.46 + .02*abs(math.sin(q*9)), n=(.1, -.33 + .03*math.sin(q*9)))
    sitp = lambda q: P(hip=.29, lean=.10, n=(.20, .04 + .008*math.sin(q*14)), f=(.19, .07), nf=(.25, 0), ff=(.18, 0), head=.45)
    sad = P(hip=.29, lean=.55, n=(.18, .20), f=(.16, .22), nf=(.24, 0), ff=(.16, 0), head=.75)
    pose = seq(t, [(0, got), (.6, got), (.8, walk), (1.65, walk), (1.8, HAND), (2.0, walk), (2.9, walk), (3.0, HAND), (3.2, walk), (4.0, walk), (4.15, HAND), (4.35, walk), (4.95, walk), (5.15, sitp), (6.3, sitp), (6.5, cheer), (7.9, cheer), (8.1, sitp), (12.4, sitp), (13., sad), (18.9, sad), (19.2, UP)])
    pr = bags(n_) if 1.85 < t < 5.0 else (lambda c, a, b, h_: (box(c, a[0] - 4, a[1] - 44, 30, 54, INK, 6), box(c, a[0], a[1] - 38, 20, 40, rgb('#9fd0ff'), 3))) if 5.1 < t < 6.4 or 8.05 < t < 12.4 else None
    yy = 6
    if t < 5: shadow(c, x, yy, HM)
    J = man(c, x, yy, HM, pose, 1, col=SP, label="SPENDER", prop=pr)
    if t > 1.85:                                            # new shoes, slowly wearing out
        cc = mixc(rgb('#ffd23f'), rgb('#6a5a4a'), seg(t, 9, 16))
        for k in ('ff', 'nf'): fx, fy = J[k]; box(c, fx - 16, fy - 20, 56, 32, cc, 12, INK, 5)
    if t > 5.0 and t < 10: [box(c, bx + 215 + 66*i, -70, 60, 64, (rgb('#ff8a4c'), rgb('#4fb4ff'), rgb('#ffcf5c'))[i], 6, INK, 5) for i in range(3)]
    if t < .8: bill(c, *K(t, [(0, (J['nh'][0] + 40, J['nh'][1] - 120)), (.18, (J['nh'][0] + 14, J['nh'][1] - 20), eout)]), 1.1, -.12); burst(c, *J['nh'], t, .12, rgb('#a8ffc4'), 200, seed=1)
    for t0, sx, s_ in ((1.8, 520, "-$60"), (3.05, 930, "-$25"), (4.15, 1310, "-$15")):
        a = 1 - seg(t, t0 + .5, t0 + .9); t > t0 and text(c, s_, sx + 60, -520 - 90*eout(seg(t, t0, t0 + .7)), 72, RED, font="Anton", a=a, sp=3)
    for i in range(14):                                     # bills pile up
        t0 = 10 + i*.62
        if t > t0: q = min(1, (t-t0)/.55); r = random.Random(i); px, py = bx + r.uniform(-210, 230), lerp(-950, 0 - 8*(i//4), q); c.save(); c.translate(px, py); c.rotate(r.uniform(-.4, .4) + (1-q)*4); box(c, -44, -28, 88, 56, (.96, .95, .9, 1), 4, INK, 5); text(c, "BILL", 0, 11, 30, rgb('#d0304a'), font="Anton", out=0, sp=2); c.restore()
    c.restore()
CS = smooth([(0, (200, -190, 1.18)), (1.6, (520, -210, 1.12)), (3.0, (900, -210, 1.12)), (4.3, (1330, -210, 1.14)), (5.2, (1690, -200, 1.22)), (9, (1720, -200, 1.32)), (13, (1710, -200, 1.26)), (19.2, (1710, -200, 1.34)), (30, (1710, -200, 1.34))])
SH = shaker([(.12, 12), (9., 20), (10.9, 16), (13.5, 18), (16.5, 22)])
# ---- bottom panel ----
SX = 1150
def cart(c, x, t, roll=0., s="TEA $1"):
    c.save(); c.translate(x, 0)
    for wx in (-70, 80): circ(c, wx, -30, 36, INK); circ(c, wx, -30, 20, rgb('#b98a5a')); [(c.set_source_rgba(*INK), c.set_line_width(5), c.move_to(wx + 19*math.cos(roll + k*PI/2), -30 + 19*math.sin(roll + k*PI/2)), c.line_to(wx - 19*math.cos(roll + k*PI/2), -30 - 19*math.sin(roll + k*PI/2)), c.stroke()) for k in range(2)]
    box(c, -130, -170, 270, 112, rgb('#d98b4a'), 10, INK, 7); text(c, s, 5, -98, 44, font="Anton", sp=2); box(c, -118, -350, 12, 184, rgb('#8a5a3c'), 0, INK, 4); box(c, 118, -350, 12, 184, rgb('#8a5a3c'), 0, INK, 4)
    for i in range(6): box(c, -150 + i*51, -400, 51, 62, rgb('#f4f1e8') if i % 2 else rgb('#e0475b'), 6, INK, 5)
    for i in range(3): box(c, -80 + i*52, -204, 30, 34, rgb('#fff4dc'), 6, INK, 4); shade(c, -64 + i*52 + 5*math.sin(t*3 + i), -240, 20, (1, 1, 1), .5, ry=34)
    c.restore()
def store(c, x, lvl, t, grow):
    if lvl == 0: return cart(c, x, t)
    c.save(); c.translate(x, -20); c.scale(1 + .10*(1-grow), max(.02, back(grow))); c.translate(-x, 20)
    if lvl == 1:
        box(c, x - 210, -390, 420, 370, rgb('#b8764a'), 8, INK, 8); box(c, x - 180, -300, 360, 130, rgb('#ffe9b8'), 6, INK, 6)
        for i in range(8): box(c, x - 240 + i*60, -430, 60, 80, rgb('#f4f1e8') if i % 2 else rgb('#e0475b'), 8, INK, 5)
        box(c, x - 210, -170, 420, 150, rgb('#d98b4a'), 6, INK, 7); text(c, "TEA HOUSE", x, -80, 66, font="Anton", sp=4)
    else:
        W2, H2 = (640, 520) if lvl == 2 else (820, 700); box(c, x - W2/2, -20 - H2, W2, H2, rgb('#c5643f') if lvl == 2 else rgb('#2c6e8f'), 10, INK, 9)
        for f_ in range(1 if lvl == 2 else 2):
            for i in range(4 if lvl == 2 else 5): box(c, x - W2/2 + 44 + i*(W2-60)/(4 if lvl == 2 else 5), -20 - H2 + 42 + f_*118, 96, 84, rgb('#ffe39a'), 6, INK, 6)
        yb = -300; box(c, x - W2/2 - 18, yb - 74, W2 + 36, 84, rgb('#ffcf5c'), 12, INK, 9); text(c, "TEA HOUSE", x, yb - 6, 60, INK, font="Anton", sp=8, out=0)
        box(c, x - W2/2 + 36, -258, W2 - 260, 170, rgb('#fff0c4'), 8, INK, 7); box(c, x + W2/2 - 200, -270, 150, 250, rgb('#ffe9b0'), 6, INK, 8); box(c, x + W2/2 - 184, -254, 118, 234, rgb('#5a3b2c'), 4, INK, 5) if lvl == 2 else box(c, x + W2/2 - 184, -254, 118, 234, rgb('#ffdf8a'), 4, INK, 5)
    c.restore()
PB = Path([(0, 60), (.7, 90), (2.6, 500), (3.4, 520), (3.7, 540), (6.0, 990), (30, 990)], DUR)
CB = smooth([(0, (110, -190, 1.16)), (1.4, (330, -205, 1.10)), (3.2, (540, -205, 1.12)), (6.1, (1010, -200, 1.12)), (9, (1030, -200, 1.20)), (10.8, (925, -205, 1.12)), (13.4, (985, -230, 1.02)), (16.4, (1110, -270, .92)), (19.3, (1080, -280, .88)), (21.5, (900, -330, .98)), (24.2, (470, -300, 1.22)), (26.6, (450, -300, 1.28)), (28, (300, -300, 1.14)), (30, (205, -300, 1.12))])
CUST = [rgb('#4fb4ff'), rgb('#ffd54f'), rgb('#6fd39a'), rgb('#c792ff'), rgb('#ff9a6b')]
WS = Path([(0, -500), (19.6, -560), (22.6, 250), (23.0, 280), (27.7, 280), (30, 90)], DUR)
def builder(c, t):
    m, n, u = modes(t, MODT); cx, cy, z = CB(t); cam = Cam(cx, cy, z, *SH(t)); city(c, cam, m, n, u, road=True); c.save(); cam.apply(c)
    x = PB(t); lvl = (t > 10.9) + (t > 13.5) + (t > 16.5); t0 = (0, 10.9, 13.5, 16.5)[lvl]
    if t < 3.4: cart(c, 760, t); box(c, 660, -560, 220, 110, (.97, .96, .92, 1), 10, INK, 7); text(c, "FOR SALE", 770, -518, 38, INK, font="Anton", out=0); text(c, "$100", 770, -470, 44, rgb('#2f9e5c'), font="Anton", out=0); box(c, 764, -450, 12, 70, rgb('#8a5a3c'), 0, INK, 4)
    elif t < 6.0: cart(c, x + 240, t, roll=(x - 520)/36.)
    else: store(c, SX + (80 if lvl else 80), lvl, t, seg(t, t0, t0 + .35) if lvl else 1)
    walk = lambda q: gait(PB.d(q), HM); push = lambda q: P(gait(PB.d(q), HM, lean=.22), n=(.27, .12), f=(.25, .15))
    wait = lambda q: P(UP, n=(.12, .2), head=.1 + .05*math.sin(q*3)); cold = lambda q: P(hip=.45, lean=.14, n=(.12, .12), f=(.10, .15), nf=(.05, 0), ff=(-.05, 0), head=.3 + .03*math.sin(q*22))
    serve = lambda q: P(hip=.455, lean=.10, n=(.30, .02 + .10*math.sin(q*13.5)), f=(.24, .12 - .10*math.sin(q*13.5)), nf=(.07, 0), ff=(-.07, 0), head=.1)
    out_ = Path_OUT; bx = out_(t) if t > 21.5 else (x if lvl == 0 else SX - 270 - 60*lvl)
    pose = seq(t, [(0, P(UP, n=(.20, -.05))), (.6, P(UP, n=(.2, -.05))), (.8, walk), (2.6, walk), (2.9, HAND), (3.3, HAND), (3.55, push), (5.9, push), (6.1, cold), (7.1, cold), (7.3, HAND), (7.6, P(CHEER)), (8.2, wait), (9.1, serve), (21.4, serve), (21.6, lambda q: gait(out_.d(q), HM)), (23.4, lambda q: gait(out_.d(q), HM)), (23.8, UP), (24.4, HAND), (26.6, HAND), (27.0, UP), (30, UP)])
    if lvl >= 1:                                            # customers stream past the counter
        k_ = (0, 2, 4, 6)[lvl]
        if t < 21.4:
            for i in range(k_):
                ph = (t*.33 + i/k_) % 1; qx = lerp(-300, SX - 420 - 60*lvl, ph) if t < 19.5 else SX - 420 - 60*lvl - i*150; person(c, qx, gait(qx + i*200, 440) if t < 19.5 else UP, CUST[i % 5], h=430 + 14*(i % 3), y=-4)
        else:
            for i in range(4): person(c, 950 + 150*i, P(UP, head=.05), CUST[i % 5], h=430 + 14*(i % 3), y=-14)
    if 6.6 < t < 9: person(c, K(t, [(6.6, 300.), (7.2, 690., lin), (7.9, 690.), (9., 100., lin)]), seq(t, [(6.6, lambda q: gait(q*650, 440)), (7.1, lambda q: gait(q*650, 440)), (7.3, HAND), (7.7, HAND), (8.0, lambda q: gait(q*540, 440))]), CUST[0], h=440, face=1 if t < 7.9 else -1)
    if 7.2 < t < 8.2: a = 1 - seg(t, 7.8, 8.2); circ(c, 830, -330 - 130*eout(seg(t, 7.2, 7.7)), 34, (*GOLD[:3], a)); text(c, "$1", 830, -316 - 130*eout(seg(t, 7.2, 7.7)), 40, INK, font="Anton", out=0, a=a)
    if not (9.05 < t < 21.5 and lvl >= 2 and False): shadow(c, bx, 6, HM)
    J = man(c, bx, 6, HM, pose, face=-1 if (t > 21.5 or 7.2 < t < 7.5) else 1, col=BU, label="BUILDER")
    if t < 3.0:
        p = K(t, [(0, (J['nh'][0] + 40, J['nh'][1] - 120)), (.18, (J['nh'][0] + 14, J['nh'][1] - 20), eout)]) if t < .2 else (J['nh'][0] + 14, J['nh'][1] - 20); bill(c, *p, 1.1, -.12); burst(c, *J['nh'], t, .12, rgb('#a8ffc4'), 200, seed=1)
    if 5.0 < t < 8.8 and lvl == 0: pass
    for tt in (10.9, 13.5, 16.5): burst(c, SX + 80, -260, t, tt, GOLD, 520, n=20, seed=int(tt)); [dust(c, SX - 200 + 90*k, 0, t, tt, n=6, seed=k, R=130, col=(.9, .8, .7, 1)) for k in range(7)]
    if 9 < t < 19.4:                                        # coins fly up on the beat
        for i in range(34):
            tc = 9.2 + i*.3; q = (t - tc)/.7
            if 0 <= q < 1: r = random.Random(i); cx_, cy_ = SX - 120 + r.uniform(-120, 200), -330 - 330*eout(q); circ(c, cx_, cy_, 26, (*INK[:3], 1-q)); circ(c, cx_, cy_, 21, (*GOLD[:3], 1-q)); text(c, "$", cx_, cy_ + 12, 32, INK, font="Anton", out=0, a=1-q)
    if t > 19.4:                                            # the spender arrives
        sx = WS(t); w = lambda q: P(gait(WS.d(q), HM, lean=.22), head=.45); tired = P(UP, lean=.18, head=.5)
        sp = seq(t, [(19.4, w), (22.8, w), (23.2, tired), (24.3, P(tired, head=.2)), (24.8, P(HAND, lean=.06)), (26.8, P(HAND, lean=.06, n=(.22, .0))), (27.2, P(UP, head=-.1)), (27.6, lambda q: P(gait(WS.d(q), HM, lean=.2), n=(.27, .12), f=(.25, .15)))])
        if t > 26.6: cart(c, sx - 240 if t > 27.4 else K(t, [(26.6, -420.), (27.4, 40.)]), t, roll=t*3, s="DAY 1")
        shadow(c, sx, 12, HM); JS = man(c, sx, 12, HM, sp, -1 if t > 27.15 else 1, col=SP, label="SPENDER")
        for k in ('ff', 'nf'): fx, fy = JS[k]; box(c, fx - (16 if t < 27.15 else 40), fy - 20, 56, 32, rgb('#6a5a4a'), 12, INK, 5)
        if t > 23.9:
            a_, b_ = J['nh'], JS['nh']; q = ease(seg(t, 25.0, 25.5)); t < 27.1 and bill(c, lerp(a_[0], b_[0], q), lerp(a_[1], b_[1], q) - 24, 1.15, .06); burst(c, b_[0], b_[1] - 24, t, 25.45, rgb('#a8ffc4'), 220, seed=8)
    c.restore()
Path_OUT = Path([(0, 700), (21.4, 700), (23.6, 640), (30, 640)], DUR)
def draw(c, t):
    k = ease(seg(t, 19.6, 20.8)); y0 = lerp(960, -120, k)    # divider slides away
    if k < 1: c.save(); c.rectangle(0, 0, W, max(0, y0)); c.clip(); c.translate(0, -735 - 300*k); spender(c, t); c.restore()
    c.save(); c.rectangle(0, y0, W, H - y0); c.clip(); c.translate(0, lerp(125, 0, k)); builder(c, t); m, n, u = modes(t, MODT); c.restore()
    rn = 1 if (m == 'rain' and n == 'rain') else (u if n == 'rain' else 1-u if m == 'rain' else 0); sn = 1 if (m == 'snow' and n == 'snow') else (u if n == 'snow' else 1-u if m == 'snow' else 0)
    rn > 0 and rain(c, t, .5*rn); sn > 0 and snow(c, t, .9*sn)
    if k < 1:
        box(c, 0, y0 - 74, W, 148, INK); box(c, 0, y0 - 74, W, 6, GOLD); box(c, 0, y0 + 68, W, 6, GOLD); d = DAY(t); text(c, f"DAY {d:.0f}", 540, y0 + 38, 108, font="Anton", sp=8, out=0, scale=1 + .05*max(0, 1 - (t % .45)/.15)*(t > 9))
        purse(c, 200, 330 if k == 0 else 330 - 1100*k, MS(t), mixc(rgb('#8df0ae'), RED, 1 - MS(t)/100)); 
    v = MB(t); a = 1 - seg(t, 22.4, 23.0)
    if a > 0 and k < .4: plate(c, f"${v:,.0f}", lerp(185, 540, k), lerp(1135, 330, k), 92 + 52*k, a*(1 - k/.4))
    if a > 0: text(c, f"${v:,.0f}", lerp(185, 540, k), lerp(1135, 330, k), 92 + 52*k, rgb('#8df0ae') if v > 0 else RED, font="Anton", sp=3, out=.09, a=a)
    if t > 27.2: text(c, "DAY 1", 540, 340, 150, font="Anton", sp=8, out=.07, scale=back(seg(t, 27.2, 27.5)))
    flash(c, t, DROP)
EV = [(0, 'whoosh', .8), (.12, 'coin', 1), (.14, 'thud', .8), (1.8, 'coin', .9), (3.05, 'coin', .9), (3.2, 'coin', .9), (4.15, 'coin', .9), (5.1, 'bus', .5), (6.5, 'bus', .5), (7.25, 'coin', 1.2), (7.6, 'riser', .8), (9, 'impact', 1), (10.9, 'impact', .9), (13.5, 'impact', .9), (16.5, 'impact', 1), (19.6, 'whoosh', 1), (25.45, 'coin', 1.2), (27.2, 'thud', .9), (27.22, 'ding', .6)] + [(9.2 + i*.3, 'coin', .35) for i in range(33)]
TT = [0, .2, 1.2, 1.9, 2.8, 3.3, 4.3, 5.2, 6.4, 7.4, 8.4, 9.2, 10.4, 11.0, 12.2, 13.6, 14.6, 16.6, 18.4, 19.3, 20.2, 20.9, 22.5, 23.6, 24.7, 25.6, 26.8, 27.4, 28.4, 29.8]
ED.HITS = [10.9, 13.5, 16.5, 25.45]; ED.BEAT = 60/134.; ED.DROP = 9.0; ED.END = 19.4; ED.FG = foreground('grass', CB, 21.2, 99, 1500); ED.SPEED = None
if __name__ == "__main__":
    if sys.argv[1] == 'sheet': sheet(draw, TT, '/tmp/a.jpg')
    else: render(draw, DUR, 'out/a3_v.mp4'); mux('out/a3_v.mp4', EV, "406091c0-ELECTROSOULS.mp3", 108.5 - DROP, DUR, 'out/3 - Same 100 Dollars.mp4'); print('ok')
