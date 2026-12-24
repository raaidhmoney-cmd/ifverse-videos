"""2. THEY THREW STONES. HE BUILT STAIRS. FUNK DE BELEZA 106 bpm: loud while they throw, the music sinks while he lies under them, drop at 12.0."""
from classic import *
B = .5662; D = 12.0; b = lambda k: D + k*B; DUR = b(35.5); MODE[:] = [(-1, 'night'), (6.72, 'night'), (6.8, 'rain'), (D, 'rain'), (D + .1, 'night'), (b(2) - .3, 'night'), (b(2), 'snow'), (b(4) - .4, 'snow'), (b(4), 'rain'), (b(6) - .4, 'rain'), (b(6), 'sunset'), (b(14), 'sunset'), (b(17), 'dawn'), (999, 'dawn')]
WORDS = ["LOSER", "TOO SLOW", "GIVE UP", "TOO POOR", "YOU'LL FAIL", "NOBODY", "TOO LATE", "NOT YOU", "DREAMER", "TOO YOUNG", "CRAZY", "WHO ARE YOU?", "TOO WEAK", "GO HOME", "NO TALENT", "IMPOSSIBLE"]
N = 16; SW, SH_ = 150, 132; WX = 1500; X0 = WX - N*SW; HT = N*SH_ + 40        # step i: x from X0 + i*SW, top at -(i + 1)*SH_
def stone(c, x, y, s=1., word="LOSER", seed=0, gold=0., rot=0., a=1.):
    """block with a word cut into it; x, y = middle"""
    r = random.Random(seed*7 + 3); w, h = SW*1.02, SH_*1.0; pts = [(-w/2 + r.uniform(0, 12), -h/2 + r.uniform(0, 8)), (r.uniform(-20, 20), -h/2 - r.uniform(-4, 4)), (w/2 - r.uniform(0, 12), -h/2 + r.uniform(0, 8)), (w/2 - r.uniform(-3, 5), r.uniform(-14, 14)), (w/2 - r.uniform(0, 12), h/2 - r.uniform(0, 6)), (r.uniform(-20, 20), h/2 - r.uniform(-3, 3)), (-w/2 + r.uniform(0, 12), h/2 - r.uniform(0, 6)), (-w/2 + r.uniform(-3, 5), r.uniform(-14, 14))]
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); c.set_line_join(cairo.LINE_JOIN_ROUND); c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.close_path(); k = r.uniform(.9, 1.1); base = tuple(min(1, v*k) for v in rgb('#7b8296')[:3]) + (1,); g = cairo.LinearGradient(0, -h/2, 0, h/2); g.add_color_stop_rgba(0, *mixc(mixc(base, W1, .25), rgb('#ffe08a'), gold)); g.add_color_stop_rgba(1, *mixc(mixc(base, INK, .30), rgb('#d9822c'), gold)); c.set_source(g); c.fill_preserve(); c.set_source_rgba(*INK); c.set_line_width(8); c.stroke(); ln(c, [(-w*.36, -h*.36), (w*.1, -h*.38)], 5, (1, 1, 1, .35)); ln(c, [(w*.20, h*.36), (w*.30, h*.16), (w*.38, h*.24)], 4, (0, 0, 0, .28)); c.select_font_face("Anton"); sz = 58; c.set_font_size(sz); tw = c.text_extents(word)[4] + 2*len(word); sz = min(58, 58*(w*.86)/tw); text(c, word, 0, sz*.42, sz, mixc(rgb('#e9ecf5'), rgb('#5a2a08'), gold), font="Anton", sp=1.2, out=.07 if gold < .5 else 0); c.restore()
def sky_(c, t, dawn=0., dy=0.): pass
def wall_(c, t, dawn=0.):
    m = lambda a, b_: mixc(rgb(a), rgb(b_), dawn); r = random.Random(5); box(c, WX, -HT, 1400, HT + 60, m('#3a4058', '#8f6f74'), 0, INK, 12)
    for j in range(int(HT/110) + 1):
        for i in range(6): x = WX + 14 + 210*i - (105 if j % 2 else 0); y = -HT + 14 + 110*j; k = r.uniform(.88, 1.1); q = m('#4a5170', '#a8848a'); box(c, max(WX + 6, x), y, 198, 98, tuple(min(1, v*k) for v in q[:3]) + (1,), 8, (*INK[:3], .55), 5)
    box(c, WX - 34, -HT - 44, 1500, 60, m('#5a6384', '#c9a094'), 8, INK, 11)
def land(c, dawn=0.): pass
def stairs(c, n, t, t_place=None, lit=None):
    """n columns are up (float: the last one is dropping in). column i holds i + 1 stones, the top one carries the word"""
    for i in range(min(N, int(math.ceil(n)))):
        u = clamp(n - i); x = X0 + (i + .5)*SW; off = -260*(1 - u)**2 if u < 1 else 0
        for j in range(i + 1): top = j == i; y = -(j + .5)*SH_ + (off if top else 0); stone(c, x, y, 1., WORDS[i] if top else WORDS[(i*3 + j*5) % 16], i*20 + j, (1. if (lit is None or i < lit) else 0.) if top else .0, 0) if top or u >= 1 or n > i + .02 else None
def step(i): return (X0 + (i + .5)*SW, -(i + 1)*SH_) if i >= 0 else (X0 - 90, 0)
CR = [(0, -520), (1, -380), (3, -250), (4, -640), (5, -760), (6, -880), (2, -120)]
def throwp(q): return blend(P(UP, lean=-.22, n=(-.22, -.24), f=(.18, -.02)), P(UP, lean=.34, n=(.34, -.04), f=(-.16, .10)), eout(seg(q, .0, .16)))
def crowd(c, t, xs=0., beat=None, laugh=1., face_=1, tired=0.):
    for j, (i, x) in enumerate(CR):
        ph = ((t - (beat or 0))/B + j*.37) % 2.; p = throwp((ph - .9)*B*1.0) if beat is not None and ph > .5 else (P(UP, lean=-.14 + .06*math.sin(t*15 + j), n=(.14, .06), f=(.05, .20), head=-.18 + .08*math.sin(t*15 + j)) if not tired else P(UP, lean=.16, n=(.06, .34), f=(.0, .34), head=.5)); pal(c, i, x + xs, 40 + 12*(j % 3), p, None, face_, 520, t, label="THEM" if j == 1 else None)
def fly(c, t, t0, d, x0, y0, x1, y1, word, seed, hgt=260, s=.8):
    u = (t - t0)/d
    if 0 <= u < 1: stone(c, lerp(x0, x1, u), lerp(y0, y1, u) - hgt*math.sin(PI*u), s, word, seed, 0, u*5 + seed)
# ================= SHOTS
def s1(c, t):                                                # 0 it hits him
    q = t; sky_(c, t); c.save(); sx, sy = shk(t, .10, 44, 6); dx, dy = hh(t, 4); ca(c, 30 + dx + sx, -400 + dy + sy, lerp(1.62, 1.36, eout(q/.8))); land(c); HX = 150; rec = math.exp(-4*max(0, q - .1)); act(c, lambda k: me(k, HX + 60*(1 - rec)*(q > .1), 20, P(UP, lean=.55*rec + .08, head=.5*rec, n=(.22, .05 + .2*(1 - rec)), f=(-.2*rec, .2), nf=(.16, 0), ff=(-.12, 0)), F(o=.05 if q < .35 else 1.1, b=1., m=-.6, mo=.7*rec), 1, 560, t, sh=True), rim=(.75, .85, 1, .8), d=(-6, -7))
    if q < .10: stone(c, lerp(-420, HX - 100, clamp((q + .16)/.26)), -480, .92, "LOSER", 0, 0, .3)
    else: e = q - .1; stone(c, HX - 105 - 230*e, -470 - 90*e + 1150*e*e if -470 - 90*e + 1150*e*e < -60 else -60, .92, "LOSER", 0, 0, .3 - 1.4*min(e, .62)); debris(c, HX - 60, -470, t, .10, 14, 3, rgb('#8d94a8'), 520, 22, 10, 1.2, -.3)
    burst(c, HX - 60, -470, t, .10, W1, 420, 18, 1); c.restore(); cap(c, t, "They threw", -.2, 1.66, 1560, 112); cap(c, t, [("stones.", RED)], .3, 1.66, 1690, 128)
S2 = 1.70; HI = [S2 + 1.15 + .62*i for i in range(6)]          # they hit him off the wall, again and again
def s2_(c, t):
    q = t - S2; sky_(c, t); c.save(); sx, sy = shks(t, [(h_, 16, 7) for h_ in HI]); dx, dy = hh(t, 3); k = sum(t >= h_ for h_ in HI); ca(c, lerp(WX - 480, WX - 330, ease(q/4.8)) + dx + sx, lerp(-560, -330, ease(seg(q, 2., 4.6))) + dy + sy, lerp(.86, 1.16, ease(seg(q, 1.4, 4.6)))); wall_(c, t); land(c)
    act(c, lambda j: crowd(j, t, WX - 330, HI[0] - .9*B), rim=(.75, .85, 1, .7), d=(-5, -6)); base = K(t, [(S2, 0.), (S2 + 1.1, 470.), (HI[0] + .2, 330.), (HI[1] - .05, 400.), (HI[1] + .2, 210.), (HI[2] - .05, 270.), (HI[2] + .28, 0.), (99, 0.)]); on = base > 8; X = WX - 62 if on or k < 3 else WX - 150; hit = any(0 <= t - h_ < .22 for h_ in HI); cyc = math.sin(t*9)
    pz = P(hip=.42, lean=.10, n=(.12, -.30 + .07*cyc), f=(.10, -.30 - .07*cyc), nf=(.12, .16 + .08*cyc), ff=(.10, .16 - .08*cyc)) if on and not hit else P(hip=.42, lean=-.30, n=(.10, -.28), f=(-.18, -.10), nf=(.10, .1), ff=(-.02, .05)) if on else (P(KNEE, head=.35, n=(.02, -.24), f=(.10, -.22)) if k < 5 else P(FLAT))
    pile = [(j, WX - 300 + 92*(j % 4) + 16*(j % 3), -52 - 96*(j//4), [.2, -.3, .1, .5, -.2, .3, -.1][j % 7]) for j in range(max(0, k - 0))]
    act(c, lambda j: me(j, X, 20 - base, pz, F(o=.06 if hit else 1.05, b=.9 if hit else -.5, m=-.5, mo=.6 if hit else .1, sw=1.), 1, 540, t, sh=not on), rim=(.75, .85, 1, .8), d=(-6, -6)); [stone(c, x_, y_, .78, WORDS[j], j, 0, r_) for j, x_, y_, r_ in pile]
    for j, h_ in enumerate(HI): fly(c, t, h_ - .5, .5, WX - 700 + 40*j, -440, X - 40, 20 - (base if j < 3 else 0) - 400 + (160 if j > 3 else 0), WORDS[j], j); burst(c, X - 30, 20 - base - 400 + (160 if j > 3 else 0), t, h_, W1, 260, 12, j, .3)
    c.restore(); cap(c, t, [("He wanted to get ", W1), ("over it.", GOLD)], S2 + .1, S2 + 1.9, 1640, 88); cap(c, t, "They wouldn't let him.", S2 + 2.1, S3 - .1, 1640, 88)
S3 = 6.72
def pile_(c, t, breathe=0., n=13, gap=False):
    q = random.Random(2); L = [(-250, 0), (-120, 0), (20, 0), (160, 0), (280, 0), (-190, 1), (-50, 1), (90, 1), (220, 1), (-120, 2), (20, 2), (150, 2), (20, 3)]
    for j, (x, row) in enumerate(L[:n]): stone(c, x + q.uniform(-10, 10), -58 - 104*row - breathe*3*row, .86, WORDS[(j*5) % 16], j + 3, 0, q.uniform(-.14, .14))
def s3(c, t):                                                # silence. rain. only a hand
    q = t - S3; sky_(c, t); c.save(); dx, dy = hh(t, 3); ca(c, lerp(0, 20, q/3) + dx, -330 + dy, lerp(1.08, 1.34, ease(q/3.))); land(c); act(c, lambda k: [pal(k, i, -330 - 60*j - 330*max(0, q - .5) + 80, 10, gait(4000 - 330*q*1.2 + 90*j, 500), F(o=1., m=.8, mo=.4*(math.sin(t*12 + j) > 0)), -1, 500, t) for j, i in enumerate((0, 3, 5))], rim=(.75, .85, 1, .7), d=(-5, -6)); tw = seg(q, 2.2, 2.35); hy = -200; [ln(c, [(205, -150), (232, -300 - 30*tw), (222 + 6*math.sin(t*2), -390 - 40*tw)], w_, cc) for w_, cc in ((50, INK), (38, MAN))]; glove(c, 222 + 6*math.sin(t*2), -392 - 40*tw, -PI/2 + .08*math.sin(t*2), 1.05, [lerp(.2, 1.1, tw)]*4, MAN); pile_(c, t, .5 + .5*math.sin(t*2.2)); c.restore(); rain(c, t, .8, 130); mirror(c, 1420, .22, 360, 5, t); dark(c, .22*ease(q/1.2)); cap(c, t, "\"He's done.\"", S3 + .25, S3 + 1.9, 1640, 108)
S4 = 9.75
def s4(c, t):                                                # under the stones: one of them is in his hands
    q = t - S4; vgrad(c, 0, 0, W, H, [(0, rgb('#0a0d1c')), (.55, rgb('#1d2546')), (1, rgb('#070a16'))]); c.save(); z = lerp(1., 1.14, ease(q/2.2)); c.translate(540, 1050); c.scale(z, z); c.translate(-540, -1050); gl = seg(q, 1.25, 1.7); u = ease(seg(q, .55, 1.15))
    [stone(c, x_, y_, s_, WORDS[k], k + 40, 0, r_) for x_, y_, s_, r_, k in ((90, 330, 2.5, .2, 2), (470, 230, 2.5, -.12, 5), (900, 320, 2.6, .1, 7), (-10, 720, 2.3, -.3, 10), (1120, 760, 2.3, .25, 12), (60, 1640, 2.8, -.1, 6), (540, 1700, 2.8, .06, 3), (1020, 1640, 2.7, -.15, 4))]; cone(c, 560, 420, 1500, 30, 330, (.75, .85, 1), .16 + .10*gl)
    p = P(KNEE, lean=lerp(.55, .16, u), head=lerp(.7, .12, u), n=(lerp(.16, .25, u), lerp(.25, .08, u)), f=(lerp(.02, .23, u), lerp(.30, .13, u))); J = me(c, 470, 1460, p, None, 1, 900, t); hx, hy = J['nh']; stone(c, hx + 62, hy - 30, 1.25, "LOSER", 0, gl, -.05 + .02*math.sin(t*3)); gl > 0 and burst(c, hx + 62, hy - 30, t, S4 + 1.3, (1, .85, .45, 1), 330, 16, 3, .5); c.restore(); cap(c, t, [("Then he had an ", W1), ("idea.", GOLD)], S4 + .9, D - .04, 1399, 104)
# ---- D : every beat one stone goes down
def placed(t):                                               # how many steps stand at time t
    if t < D: return 0.
    k = (t - D)/B
    if k < 8: return min(8., math.floor(k) + min(1., (k % 1)/.26))
    if k < 14: return 8. + sum(t >= x + .5*B for x in CT)
    return min(16., 11. + (k - 14)*2.6)
def sB(c, t):                                                # D .. b8 he builds, the seasons run
    q = t - D; n = placed(t); i = int(min(7, (t - D)/B)); u = ((t - D)/B) % 1.; dawn = [0, .1, .25, .1, .0, .15, .35, .5][i]; sky_(c, t, dawn); fx, fy = step(i - 1); gx, gy = step(i); X = lerp(step(i - 1)[0], gx, ease(seg(u, .55, .95))); Y = lerp(fy, gy, ease(seg(u, .5, .8))) - 60*math.sin(PI*seg(u, .5, .95)); CX = K(t, [(D, X0 - 20.), (b(8), step(7)[0] - 60, lin)]); CY = K(t, [(D, -330.), (b(8), step(7)[1] - 260, lin)]); c.save(); sx, sy = shks(t, [(D + B*j + .13, 26 if j == 0 else 15, 9) for j in range(8)]); dx, dy = hh(t, 3); ca(c, CX + dx + sx, CY + dy + sy, 1.22); wall_(c, t, dawn); land(c, dawn); stairs(c, n, t)
    lift = u < .22; pz = blend(P(UP, lean=.10, n=(.20, -.20), f=(.16, -.18)), P(hip=.36, lean=.55, n=(.30, .14), f=(.26, .16), nf=(.14, 0), ff=(-.14, 0)), ein(seg(u, .0, .24))) if u < .5 else blend(P(hip=.36, lean=.5, n=(.2, .1), f=(.1, .1), nf=(.2, .16), ff=(-.1, 0)), P(UP, lean=.1), seg(u, .5, .95)); act(c, lambda k: me(k, X, Y + 6, pz, F(o=1.05, b=-1.2, m=-.1, mo=.3*(u < .3), sw=1.), 1, 540, t, sh=False), rim=(1, .85, .55, .95), d=(6, -6)); [(dust(c, step(j)[0], step(j)[1] + SH_, t, D + B*j + .14, 9, j, (.9, .85, .8, 1), 130, .5, 0, .45), burst(c, step(j)[0], step(j)[1] + 40, t, D + B*j + .14, (1, .85, .45, 1), 190, 12, j, .3)) for j in range(8)]; c.restore()
    2 <= i <= 3 and snow(c, t, .8); i in (4, 5) and rain(c, t, .7); flash(c, t, D, .8, .16); cap(c, t, [("So he used ", W1), ("every", GOLD), (" stone.", W1)], D + .15, b(3.8), 1660, 92); cap(c, t, ["TOO POOR", "YOU'LL FAIL", "NOBODY", "TOO LATE", "NOT YOU"][max(0, min(4, i - 3))] if False else [("Every ", W1), ("single", GOLD), (" word.", W1)], b(4), b(8) - .03, 1660, 100)
T5 = b(8); CT = [b(9), b(11), b(13)]                         # 16.53 they come back with more; he catches them
def sC(c, t):
    q = t - T5; n = placed(t); i = min(10, int(n + .01)); k = max(0, sum(t >= x for x in CT) - 1); sky_(c, t, .5); base = step(7 + min(3, sum(t >= x + .5*B for x in CT))); X, Y = base; e = t - CT[k]; near = min((abs(t - x) for x in CT)); c.save(); sx, sy = shks(t, [(x, 22, 8) for x in CT]); dx, dy = hh(t, 3); ca(c, X - 40 + dx + sx, Y - 330 + dy + sy, 1.42 + .10*math.exp(-6*max(0, e))); wall_(c, t, .5); stairs(c, n, t); lob = [x - .55 for x in CT]
    nx = min(CT, key=lambda x: abs(x - t)); d_ = t - nx; hx, hy = X - 128, Y - 628; catch = -.18 < d_ < .5*B; put = seg(d_, .5*B*.4, .5*B); act(c, lambda j: me(j, X, Y + 6, P(UP, lean=-.06, n=(lerp(-.20, .30, put), lerp(-.27, .14, put)), f=(.12, .18), head=.05) if catch else P(UP, n=(.06, .20), f=(-.02, .24)), F(o=1.05, b=-.7, m=.7, lx=-1. if d_ < .05 else .6), 1, 560, t, sh=False), rim=(1, .85, .55, .95), d=(6, -6))
    for j, x in enumerate(CT):
        g = t - x
        if -.55 <= g < 0: u = (g + .55)/.55; stone(c, lerp(X - 760, hx, u), lerp(Y + 240, hy, u) - 330*math.sin(PI*u), .82, WORDS[8 + j], 8 + j, 0, 6*(1 - u))
        elif 0 <= g < .5*B: stone(c, lerp(hx, X + SW, put), lerp(hy, Y - SH_*.5, put) - 60*math.sin(PI*put), .82 + .18*put, WORDS[8 + j], 8 + j, seg(g, 0, .15), 0)
        burst(c, hx, hy, t, x, (1, .9, .6, 1), 330, 16, j, .35)
    c.restore(); cap(c, t, "They threw more.", T5 + .05, CT[0] - .02, 1660, 96); [cap(c, t, [("\"Thanks.\"", GOLD)], x + .02, x + 1.35*B, 1660, 130) for x in CT]
T6 = b(14)                                                   # 19.93 he runs up all of it
def sR(c, t):
    q = t - T6; dawn = lerp(.5, 1., ease(q/2.6)); n = placed(t); sky_(c, t, dawn, 260*(1 - ease(q/3.))); pr = lerp(0., 16.6, ease(seg(q, .1, 2.35))**.9); i0 = min(15, int(pr)); fr = pr - int(pr); a_, b_ = step(i0 - 1), step(min(15, i0)); top = (WX + 130, -HT - 44); X, Y = (lerp(a_[0], b_[0], fr), lerp(a_[1], b_[1], ease(fr)) - 34*math.sin(PI*fr)) if pr < 16 else (lerp(step(15)[0], top[0], clamp((pr - 16)/.6)), lerp(step(15)[1], top[1], clamp((pr - 16)/.3))); z = K(t, [(T6, 1.30), (T6 + 1.0, .78), (T6 + 2.4, .46), (T7, .43)]); cx = K(t, [(T6, step(1)[0]), (T6 + 1.2, X0 + 900.), (T6 + 2.4, X0 + 1250.), (T7, X0 + 1260.)]); cy = K(t, [(T6, -430.), (T6 + 1.2, -1000.), (T6 + 2.4, -1260.), (T7, -1270.)]); c.save(); dx, dy = hh(t, 3); ca(c, cx + dx, cy + dy, z); wall_(c, t, dawn); land(c, dawn); stairs(c, n, t); crowd(c, t, X0 - 120, None, 0., 1, 1.); act(c, lambda k: me(k, X, Y + 6, gait(pr*230 + 100, 540, True) if pr < 16.5 else P(CHEER), F(o=1.1, b=-.8, m=.5, mo=.4), 1, 560, t, sh=False), rim=(1, .9, .6, 1), d=(5, -5)); c.restore(); speed_dn(c, t, .20*(1 - seg(q, 1.6, 2.4))); cap(c, t, "They threw stones.", T6 + 1.0, T7 + 1.6, 1600, 92); cap(c, t, [("He built ", W1), ("stairs.", GOLD)], T6 + 1.75, T7 + 1.6, 1720, 116)
def speed_dn(c, t, a):
    r = random.Random(5)
    for i in range(22): x = r.uniform(30, W - 30); y = (t*r.uniform(2200, 3800) + r.uniform(0, 2400)) % 2500 - 300; ln(c, [(x, y), (x, y + r.uniform(120, 300))], r.uniform(2, 4), (1, 1, 1, a))
T7 = b(19)                                                   # 22.76 on top
def sT(c, t):
    q = t - T7; c.save(); dx, dy = hh(t, 4); ca(c, WX + 120 + dx, -HT - 330 + dy, lerp(.92, 1.16, ease(q/1.7))); wall_(c, t, 1.); u = eout(seg(q, .15, .5)); me(c, WX + 160, -HT - 40, blend(P(UP, lean=.1), P(CHEER, head=-.35), u), None, 1, 560, t, sh=False, label=None if q > .2 else 'YOU'); dot(c, t, WX - 500, WX + 900, -HT - 1100, -HT, 34, (1, .95, .8), .6, 40); c.restore()
T8 = b(22); T8B = b(25.3)                                    # 24.46 they want up as well. is it raining?
ME_ = (WX + 40, -HT - 40)
def pee(c, t, t0, x0, y0, L, up=70, seed=1):
    """a cartoon stream: it leaves (x0, y0), climbs a little, falls on the points in L"""
    for j, (x1, y1) in enumerate(L):
        g = clamp((t - t0 - .1*j)/.45)
        if g <= 0: continue
        P_ = [(lerp(x0, x1, u) , lerp(y0, y1, u**2.1) - up*4*u*(1 - u)*.5 + 5*math.sin(u*14 - t*26 + j)*u) for u in [k*g/22. for k in range(23)]]; ln(c, P_, 19, INK); ln(c, P_, 11, rgb('#ffd84a')); ln(c, [(a - 2, b_ - 3) for a, b_ in P_[:-2]], 3.5, (1, 1, .85, .8))
        if g >= 1:
            r = random.Random(seed + j)
            for k in range(11): v = (t*2.3 + r.random()) % 1.; a = r.uniform(-1, 1); circ(c, x1 + a*110*v, y1 - 70*v*(1 - abs(a)*.4) + 230*v*v, 9*(1 - .5*v) + 3, INK); circ(c, x1 + a*110*v, y1 - 70*v*(1 - abs(a)*.4) + 230*v*v, 9*(1 - .5*v), rgb('#ffd84a'))
WHO = [(12, 0), (11, 3), (10, 2), (9, 5)]
def mob(c, t, wet=0., climb=1.):
    H_ = []
    for j, (st_, i) in enumerate(WHO):
        q = (1 - climb)*2.4; pr = st_ - q; k = math.floor(pr); fr = pr - k; a_, b_ = step(int(k)), step(int(k) + 1); X, Y = (lerp(a_[0], b_[0], ease(fr)), lerp(a_[1], b_[1], ease(clamp(fr*1.6))) - 26*math.sin(PI*fr)) if climb < 1 else step(st_); up_ = seg(wet, .15, .5)
        p = blend(gait(pr*230, 500, False), P(UP, lean=-.06, n=(.27, .02 + .01*math.sin(t*9 + j)), f=(-.06, .30), head=-.50), up_) if j != 1 else blend(gait(pr*230, 500, False), P(UP, lean=.10, n=(.10, -.33), f=(-.02, -.31), head=.1), up_); J = pal(c, i, X, Y + 6, p, F(o=1.05, b=lerp(-1.1, .9, up_), m=lerp(-.5, -.2, up_), mo=.35*up_, lx=.6, ly=lerp(0, -1.1, up_)), 1, 500, t); H_.append((J['head'][0], J['head'][1] - 60))
    return H_
def drops(c, t, x0, x1, y0, y1, a, seed=4):
    r = random.Random(seed)
    for k in range(15): x = r.uniform(x0, x1); v = (t*r.uniform(1.5, 2.2) + r.random()) % 1.; y = lerp(y0, y1, v); k < 15*a and (ln(c, [(x, y), (x + 5, y - 34)], 15, INK), ln(c, [(x, y), (x + 5, y - 34)], 8, rgb('#ffd84a')))
def sK(c, t):                                                # they climb his stairs. something falls on them
    q = t - T8; sky_(c, t, 1., 60); c.save(); dx, dy = hh(t, 3); wet = q - .95; ca(c, step(11)[0] + 10 + dx, step(11)[1] - 330 + dy, lerp(1.16, 1.28, ease(q/1.9))); wall_(c, t, 1.); stairs(c, 16, t); act(c, lambda k: mob(k, t, wet, clamp(q/.95)), rim=(1, .9, .6, 1), d=(7, -6)); wet > -.1 and drops(c, t, step(9)[0] - 40, step(12)[0] + 70, step(12)[1] - 1050, step(11)[1] - 330, seg(wet, -.1, .5)); c.restore(); cap(c, t, "Now they wanted up.", T8 + .06, T8 + .98, 1660, 92); cap(c, t, "\"Is it raining?\"", T8 + 1.08, T8B - .03, 1660, 112)
def sW(c, t):                                                # the camera goes up to where it comes from
    q = t - T8B; sky_(c, t, 1., lerp(60, -60, ease(q/.6))); u = ease(q/.62); c.save(); dx, dy = hh(t, 3); ca(c, lerp(step(11)[0], WX - 250, u) + dx, lerp(step(11)[1] - 330, -HT - 300, u) + dy, lerp(1.28, 1.12, u) + .05*ease(seg(q, .7, 2.4))); wall_(c, t, 1.); stairs(c, 16, t); hx, hy = ME_[0] - .13*560, ME_[1] - .44*560
    def fn(k): H_ = mob(k, t, 2., 1.); pee(k, t, T8B - 1., hx + 6, hy, [H_[0], H_[1]]); me(k, ME_[0], ME_[1], P(UP, lean=-.16, n=(.125, .245), f=(.115, .235), nf=(.11, 0), ff=(-.13, 0), head=-.10 + .05*math.sin(t*5)), F(o=.05, m=.9, happy=1., mo=0.), -1, 560, t, sh=False)
    act(c, fn, rim=(1, .92, .65, 1), d=(8, -7)); [text(c, "\u266a", ME_[0] - 150 + 30*math.sin(t*3 + i*2) - 62*i, ME_[1] - 560 - 90*v, 60, (1, 1, 1, 1), font="DejaVu Sans", out=.12, a=min(1, 4*v, 3*(1 - v))) for i in range(3) for v in (((t*.8 + i*.33) % 1.),)]; c.restore(); cap(c, t, [("\"Nope.\"", GOLD)], T8B + .75, T9 - .03, 1660, 150)
T9 = b(29.5)                                                 # 28.7 "got any more?"
def sL(c, t):
    q = t - T9; c.save(); dx, dy = hh(t, 3); ca(c, WX + 40 + dx, -HT - 380 + dy, lerp(1.34, 1.62, ease(q/3.2))); wall_(c, t, 1.); u = eout(seg(q, .55, .85)); me(c, WX + 90, -HT - 40, blend(P(UP, lean=-.05, n=(.12, .24), f=(-.13, .22), head=-.1), P(UP, lean=-.10, n=(.36, -.03), f=(-.34, .02), head=-.25), u), None, -1, 560, t, sh=False); c.restore(); cap(c, t, [("\"Is that ", W1), ("all", GOLD), (" you've got?\"", W1)], T9 + .7, DUR - .3, 1600, 122); u = seg(t, DUR - .55, DUR); u > 0 and stone(c, lerp(-200, 560, u), lerp(1200, 900, u) - 200*math.sin(PI*u), lerp(1.4, 9., u**2.4), "LOSER", 0, 0, lerp(-2.2, 0, u))
SH = [(-1, s1), (S2, s2_), (S3, s3), (S4, s4), (D, sB), (T5, sC), (T6, sR), (T7, sT), (T8, sK), (T8B, sW), (T9, sL)]
draw = timed(shots(SH)); ED.HITS = [CT[0], CT[1], CT[2]]; ED.BEAT = B; ED.DROP = 0.; ED.END = 999
def snd(out):
    s = Snd(DUR); s.evs([('impact', .10, 1.), ('thud', .10, 1.), ('clank', .12, .4)]); [s.evs([('whoosh', h_ - .4, .45), ('thud', h_, 1.), ('clank', h_ + .02, .25)]) for h_ in HI]; [s.noise(x, x + .5, .06, 600, 2600, .05, .2) for x in np.arange(.3, S3, .6)]; s.noise(S3, D, .14, 800, 7000, .3, .1); s.evs([('step', S3 + .5 + .3*i, .4) for i in range(6)]); [s.heart(S4 + .2 + .62*i, 1.) for i in range(3)]; s.evs([('ding', S4 + 1.3, .4), ('riser', D - .9, .8), ('impact', D, 1.)]); [s.evs([('thud', b(j) + .13, 1.), ('clank', b(j) + .14, .35)]) for j in range(8)]; [s.evs([('whoosh', x - .45, .6), ('punch' if 'punch' in stk.SFX else 'thud', x, 1.), ('coin', x + .05, .5), ('thud', x + .5*B, .8)]) for x in CT]; [s.ev('step', T6 + .1 + .13*i, .6) for i in range(17)]; s.evs([('riser', T6 + 1., .6), ('impact', T7, .7), ('whoosh', T8, .6)]); [s.ev('step', T8 + .16*i, .5) for i in range(6)]; s.noise(T8 + .9, T9, .16, 1500, 6500, .15, .1); [s.ev('pop', T8 + 1. + .21*i, .22) for i in range(15)]; [s.tone(T8B + .7 + .19*i, .17, f_, f_*1.02, .16, dec=3) for i, f_ in enumerate((1318, 1568, 1760, 1568, 1318, 1175, 1318))]; s.evs([('whoosh', T9, .5), ('whoosh', DUR - .5, 1.)])
    s.mix('816f2', 54.41 - D, out, [(0, 1.), (6.4, 1.), (7.2, 1.2), (10.6, 1.2), (11.9, 1.), (12, 1.), (DUR, 1.)])
main(draw, DUR, '2 - He Built Stairs', snd)
