"""WHO ESCAPES THE PHONE? 9:16, 39.7 s. Four men climb a feed. Every swipe of the thumb throws them back towards the shredder. The way out is the red button on top."""
from body import *
import s2
BT = .4612; b = lambda k: k*BT; END = 86; DUR = b(END)
S, Hm_, YB = 236., 210., 1480.                              # a video in the feed, a man, the teeth
NM = ['MOTIVATION', 'EGO', 'DISCIPLINE', 'LATER']; CC = [rgb('#ffcf3d'), rgb('#ff5f4f'), W1, rgb('#7fb2ff')]; CX = [160., 372., 572., 772.]
SW = [(-.22, 1), (2, 1), (4, 1), (6, 1), (12, 1), (16, 1), (20, 1), (24, 1), (34, 1), (38, 1), (42, 1), (46, 1), (50, 1), (54, 1), (56, 1), (58, 1), (66, 1), (68, 1)]
def F(k): return sum(n*eout(seg(k, a - .08, a + .46)) for a, n in SW)
# climbs: (start, length, how long he only hangs first)
CL = {0: (3 + 0, [(.7, .8, 0), (2.6, .7, 0), (4.6, .6, 0), (5.3, .6, 0), (7.1, .9, 0)]),
      1: (2 + 0, [(.8, .9, 0), (2.7, .9, 0), (4.7, .9, 0), (7.2, .9, 0), (8.6, .9, 0), (13.0, 1., 0), (17.0, 1., 0), (21.0, 1., 0), (25.0, 1., 0)]),
      2: (1 + 0, [(-.22, .8, 1.15), (2.0, .75, 1.05), (4.0, .8, .95), (6.0, .8, .95), (8.6, 1., 0), (10.2, 1., 0), (13.2, 1.1, 0), (17.2, 1.1, 0), (21.2, 1.1, 0), (25.2, 1.1, 0), (35.2, 1.1, 0), (39.2, 1.1, 0), (43.2, 1.1, 0), (47.2, 1.1, 0), (51.2, 1.1, 0), (58.0, .5, 6.0), (64.7, .55, 0), (66.45, .55, 0), (67.15, .55, 0), (68.5, .55, 0)]),
      3: (3 + 0, [(.8, 1., 0), (2.8, 1., 0), (4.8, 1., 0), (8.0, 1.1, 0)])}
def st(i, k):
    """(ledge he left, how far he is to the next one)"""
    n, L = CL[i]; u = 0.
    for a, d, hd in L:
        if k < a: break
        if hd: u = .2*ease(seg(k, a, a + .25)) + .8*ease(seg(k, a + hd, a + hd + d))
        else: u = seg(k, a, a + d)
        if u >= 1: n += 1; u = 0.
    return n, u
def lev(i, k): n, u = st(i, k); return n + u - F(k)
DEAD = {0: 24.35, 1: 50.35, 3: 20.35}
# ---------------------------------------------------------------- the poses
def climb(u, t, i, one_hand=0.):
    """feet height (px above the ledge he left) and the pose: the hands stay on the next ledge"""
    B = S*K(u, [(0, 0.), (.14, .03), (.20, .10), (.60, .60), (1, 1.)]); hp = K(u, [(0, .46), (.10, .39), (.20, .45), (.60, .40), (.80, .30), (1, .46)]); rel = ease(seg(B/S, .60, .86)); qy = hp + .27 - (S - B)/Hm_; w = math.sin(t*19 + i)
    ph, pl = (.15, min(.36, qy)), (.12, .30); n = tuple(lerp(p, q, rel) for p, q in zip(ph, pl)); f = (-n[0], n[1]); hang = 1 - seg(u, .5, .7); n0 = seg(u, 0, .10); n = tuple(lerp(p, q, n0) for p, q in zip((.10, .32), n)); f = tuple(lerp(p, q, n0) for p, q in zip((-.10, .32), f))
    kn = clamp((S - B)/Hm_, 0, .36); nf = (.14, lerp(kn, .14 + .07*w, hang)*n0); ff = (-.13, lerp(0., .12 - .07*w, hang)*n0)
    if one_hand: f = (lerp(f[0], -.22, one_hand), lerp(f[1], .28 + .03*w, one_hand))
    p = P(hip=hp, lean=.05*math.sin(t*6 + i)*hang*n0, n=n, f=f, nf=nf, ff=ff, head=0); p['ab'] = 1; p['kb'] = -1; return B, p
def FR(**k): p = P(hip=.46, lean=0, n=(.09, .33), f=(-.09, .33), nf=(.09, 0), ff=(-.09, 0), head=0); p.update(k); p['ab'] = p.get('ab', 1); p['kb'] = -1; return p
READY = FR(hip=.42, n=(.13, .18), f=(-.13, .18), nf=(.13, 0), ff=(-.13, 0)); PANIC = lambda t: FR(hip=.42, n=(.20, -.28 + .05*math.sin(t*40)), f=(-.20, -.28 - .05*math.sin(t*40)), nf=(.16, .03), ff=(-.16, .0))
SIT = P(hip=.10, lean=-.06, n=(.18, .10), f=(.16, .14), nf=(.30, .0), ff=(.24, .0), head=.05); LIE = P(hip=.085, lean=-1.05, n=(-.10, -.10), f=(.10, .10), nf=(.42, .0), ff=(.36, .02), head=.35)
# ---------------------------------------------------------------- the feed
def _sc(fn, cols):
    s_, c = surf(2000, 2*S); c.scale(2, 2); vgrad(c, 0, 0, 1000, S, [(0, rgb(cols[0])), (1, rgb(cols[1]))]); fn(c); g = cairo.LinearGradient(0, S*.45, 0, S); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, .03, .55); c.set_source(g); c.rectangle(0, 0, 1000, S); c.fill(); c.set_source_rgba(0, 0, .05, .30); c.paint(); return s_
def beach(c): circ(c, 720, 120, 58, rgb('#fff0a8')); box(c, 0, 150, 1000, 100, rgb('#1f7f9e')); [ln(c, [(x, 172 + 16*(i % 3)), (x + 70, 172 + 16*(i % 3))], 5, (1, 1, 1, .35)) for i, x in enumerate(range(20, 980, 105))]; ln(c, [(250, 236), (272, 90)], 16, rgb('#5a3a2a')); [ln(c, [(272, 90), (272 + 92*math.cos(a), 90 + 52*math.sin(a))], 15, rgb('#1f6b45')) for a in (-2.8, -2.1, -1.0, -.3, .35, 2.8)]
def cars(c): [box(c, x, 60 + (i*37) % 60, 60, 160, rgb('#241848')) for i, x in enumerate(range(0, 1000, 74))]; box(c, 0, 176, 1000, 70, rgb('#171226')); [box(c, x, 206, 60, 8, rgb('#ffd34d')) for x in range(10, 1000, 120)]; shp(c, [(380, 178), (420, 128), (560, 124), (620, 152), (690, 160), (700, 186), (370, 186)], rgb('#ff3f6a'), 7); poly(c, [(436, 150), (452, 134), (550, 132), (586, 152)], rgb('#a8e8ff')); [(circ(c, x, 188, 27, INK), circ(c, x, 188, 13, rgb('#d8dcec'))) for x in (445, 632)]
def burger(c): [box(c, 340, y, 320, hh_, cc, r, INK, 7) for y, hh_, cc, r in ((164, 46, '#d98a3a', 20), (142, 26, '#6b3420', 10), (122, 24, '#ffce3a', 6), (104, 24, '#5fbf4a', 10))] if 0 else [box(c, 340, y, 320, hh_, rgb(cc), r, INK, 7) for y, hh_, cc, r in ((164, 46, '#d98a3a', 20), (142, 26, '#6b3420', 10), (122, 24, '#ffce3a', 6), (104, 24, '#5fbf4a', 10))]; c.move_to(335, 108); c.curve_to(350, 20, 650, 20, 665, 108); c.close_path(); c.set_source_rgba(*rgb('#eba049')); c.fill_preserve(); c.set_source_rgba(*INK); c.set_line_width(7); c.stroke(); [circ(c, x, y, 5, rgb('#fff1cf')) for x, y in ((430, 72), (480, 56), (540, 60), (590, 80), (510, 84))]
def money(c): r = random.Random(3); [(c.save(), c.translate(r.uniform(20, 980), r.uniform(10, 220)), c.rotate(r.uniform(-.7, .7)), box(c, -44, -22, 88, 44, rgb('#4fc07a'), 5, INK, 5), circ(c, 0, 0, 12, rgb('#d9ffe4')), c.restore()) for _ in range(26)]
def game(c):
    [ln(c, [(x, 0), (x - 120, S)], 3, (1, 1, 1, .07)) for x in range(0, 1200, 60)]; c.move_to(400, 70); c.curve_to(470, 44, 530, 44, 600, 70); c.curve_to(690, 80, 730, 210, 680, 222); c.curve_to(640, 230, 620, 170, 580, 166); c.line_to(420, 166); c.curve_to(380, 170, 360, 230, 320, 222); c.curve_to(270, 210, 310, 80, 400, 70); c.close_path(); c.set_source_rgba(*rgb('#e9ecff')); c.fill_preserve(); c.set_source_rgba(*INK); c.set_line_width(9); c.stroke(); box(c, 372, 106, 66, 20, INK, 5); box(c, 395, 83, 20, 66, INK, 5); [circ(c, x, y, 13, rgb(q)) for x, y, q in ((598, 92, '#5dff9a'), (624, 116, '#ff5a6a'), (572, 116, '#5ab4ff'), (598, 140, '#ffd84d'))]; [circ(c, x, 150, 19, rgb('#555a78')) for x in (462, 538)]
def ball(c): box(c, 0, 150, 1000, 100, rgb('#3f9a4e')); [ln(c, [(x, 40), (x, 150)], 3, (1, 1, 1, .4)) for x in range(560, 900, 26)]; [ln(c, [(560, y), (890, y)], 3, (1, 1, 1, .4)) for y in range(44, 150, 22)]; ln(c, [(560, 156), (560, 40), (890, 40), (890, 156)], 12, W1); circ(c, 330, 120, 44, INK); circ(c, 330, 120, 37, W1); [circ(c, 330 + 25*math.cos(a), 120 + 25*math.sin(a), 9, INK) for a in np.arange(0, 6.2, 1.256)]; circ(c, 330, 120, 10, INK)
def dance(c): [poly(c, [(x, 0), (x + 40, 0), (x + 150, S), (x - 110, S)], (*rgb(q)[:3], .35)) for x, q in ((130, '#ff4fd0'), (400, '#4fe0ff'), (680, '#ffe24f'), (880, '#8a5cff'))]; [man(c, x, 226, 176, FR(n=(.24, -.24*s_), f=(-.24, .24*s_), nf=(.16, 0), ff=(-.06, .1)), 1, col=rgb('#140c2c'), lw=.09, outline=False) for x, s_ in ((260, 1), (480, -1), (700, 1))]
def fire_(c): r = random.Random(9); [[ln(c, [(x + 22*math.cos(a), y + 22*math.sin(a)), (x + R*math.cos(a), y + R*math.sin(a))], 6, rgb(q)) for a in np.arange(0, 6.28, .449)] for x, y, R, q in ((180, 90, 76, '#ff6a8a'), (470, 80, 66, '#ffe26a'), (740, 104, 88, '#6ae0ff'), (930, 60, 50, '#b98aff'))]
def cat(c): c.save(); c.translate(500, 236); shp(c, [(-96, -120), (-84, -206), (-30, -160), (30, -160), (84, -206), (96, -120), (60, 0), (-60, 0)], rgb('#ffb25a'), 8); [circ(c, x, -108, 17, INK) or circ(c, x + 5, -114, 6, W1) for x in (-38, 38)]; [ln(c, [(sg*18, -72), (sg*110, -78 + 20*q)], 4, INK) for sg in (-1, 1) for q in (0, 1)]; circ(c, 0, -80, 8, INK); c.restore()
def gymv(c): [box(c, x, 20, 6, 200, (1, 1, 1, .10)) for x in range(0, 1000, 60)]; box(c, 0, 206, 1000, 40, rgb('#3a1c10'))
def bedv(c): r = random.Random(2); [circ(c, r.uniform(0, 1000), r.uniform(8, 150), r.uniform(1.5, 4), W1) for _ in range(60)]; circ(c, 260, 70, 40, rgb('#ffeeb0')); circ(c, 278, 60, 36, rgb('#1b2350'))
CARDS = [_sc(*q) for q in ((beach, ('#ff9a6a', '#ffd9a0')), (game, ('#1c1440', '#2b1f66')), (burger, ('#e2483a', '#ff8a4a')), (cars, ('#5a2aa0', '#ff6ab0')), (cat, ('#4fb8b0', '#8fe0c8')), (money, ('#0f5a3a', '#1f8a55')), (ball, ('#6fc0f0', '#d8f0ff')), (dance, ('#2a1050', '#5a1a80')), (fire_, ('#0a1030', '#26306a')))]; GYMC = _sc(gymv, ('#8a3a12', '#ff9a2a')); BEDC = _sc(bedv, ('#10163a', '#2c3a80'))
CARDC = [rgb(q) for q in ('#ff9a6a', '#6a55d0', '#ff6a4a', '#c04ab0', '#5fc8b8', '#2fa066', '#7fd070', '#9a3ad0', '#4a5ab0')]
def rowy(n, k): return YB - (n - F(k))*S
def row(c, n, k, t):
    y = rowy(n, k); im = GYMC if n == 8 else BEDC if n == 7 else CARDS[(n*4 + 1) % 9]; c.save(); c.translate(40, y - S + 20); rr(c, 0, 0, 1000, S - 22, 20); c.clip_preserve(); c.save(); c.scale(.5, .5); c.set_source_surface(im, 0, 0); c.get_source().set_filter(cairo.FILTER_BILINEAR); c.paint(); c.restore()
    if n == 8 and k > 9.4:                                   # the video that stops MOTIVATION
        lit = seg(k, 9.4, 9.8); c.new_path(); rep = .5 + .5*math.sin(t*2*PI/(2*BT)); x = 330; hy = 200; hb = lerp(118, 24, rep); [flame(c, x_, 214, 26, t + x_, col=rgb('#ff5a2a'), tall=1.5) for x_ in (196, 464)]; pp = FR(hip=lerp(.36, .46, rep), nf=(.13, 0), ff=(-.13, 0)); sy_ = hy - (pp['hip'] + .27)*170; pp['n'] = (.17, (hb - sy_)/170); pp['f'] = (-.17, (hb - sy_)/170); man(c, x, hy, 170, pp, 1, col=rgb('#2a120a'), lw=.10, outline=False); ln(c, [(x - 116, hb), (x + 116, hb)], 9, W1); [box(c, x + q*96 - 12, hb - 40, 24, 80, rgb('#ffd24a'), 6, INK, 5) for q in (-1, 1)]
    c.restore(); c.new_path(); box(c, 40, y - S + 20, 1000, S - 22, (0, 0, 0, 0), 20, INK, 7)
    box(c, 34, y - 4, 1012, 20, rgb('#dfe5f5'), 9, INK, 6); box(c, 42, y + 1, 1012*((t*.12 + n*.31) % 1)*.96, 8, rgb('#ff4a4a'), 4)
def gear(c, x, y, R, a, col):
    c.save(); c.translate(x, y); c.rotate(a); n = 9; pts = []
    for i in range(n): an = 2*PI*i/n; pts += [(R*.74*math.cos(an - .20), R*.74*math.sin(an - .20)), (R*math.cos(an + .10), R*math.sin(an + .10)), (R*.74*math.cos(an + .22), R*.74*math.sin(an + .22))]
    shp(c, pts, col, 9); circ(c, 0, 0, R*.46, mixc(col, INK, .45)); circ(c, 0, 0, R*.20, INK); c.restore()
def teeth(c, t, k):
    vg = 1.6*t + 2.2*F(k); vgrad(c, 0, 1592, W, 340, [(0, rgb('#1a0a12')), (1, rgb('#08040a'))]); [gear(c, -10 + 183*i, 1592, 116, (vg if i % 2 else -vg) + i*.35, rgb('#aeb6cc') if i % 2 else rgb('#8d96b0')) for i in range(7)]
    r0 = [(a, CARDC[(n*4 + 1) % 9]) for n, (a, _) in enumerate(SW)] + [(DEAD[i] + .5 + .25*q, CC[i]) for i in DEAD for q in range(5)]
    for j, (a, cc) in enumerate(r0):
        e = (k - a)*BT
        if 0 < e < 1.1: r = random.Random(j); [(c.save(), c.translate(r.uniform(20, 1060), 1668 + r.uniform(-20, 20) + 260*e*r.uniform(.6, 1.3) + 200*e*e), c.rotate(r.uniform(-.5, .5) + 3*e*r.uniform(-1, 1)), box(c, -6, -30, 13, 60, cc, 0, INK, 3), c.restore()) for _ in range(20)]
    box(c, 0, 1716, W, 220, rgb('#1b1420')); box(c, 0, 1708, W, 14, rgb('#c23a3a'), 0, INK, 5)
def heart_(c, x, y, r, col=rgb('#ff3f6a'), an=0.): 
    c.save(); c.translate(x, y); c.rotate(an); c.scale(r/50., r/50.); c.move_to(0, 46); c.curve_to(-70, 0, -56, -52, -24, -48); c.curve_to(-8, -46, 0, -34, 0, -26); c.curve_to(0, -34, 8, -46, 24, -48); c.curve_to(56, -52, 70, 0, 0, 46); c.close_path(); c.set_source_rgba(*col); c.fill_preserve(); c.set_source_rgba(*INK); c.set_line_width(8); c.stroke(); c.save(); c.translate(-22, -24); c.rotate(-.6); c.scale(1.5, 1); circ(c, 0, 0, 8, (1, 1, 1, .75)); c.restore(); c.restore()
def thumb(c, x, y, an=-.62, press=1., s=1.):
    """tip at x, y; it lies on the glass, coming from the lower right"""
    c.save(); c.translate(x, y); c.rotate(an); c.scale(s, s); L = 3600; sk, ds = rgb('#f7f8fc'), rgb('#b4bcd4'); w = 118
    c.move_to(-w, 120); c.curve_to(-w - 6, -20, -70, -74, 0, -74); c.curve_to(70, -74, w + 6, -20, w, 120); c.curve_to(w - 14, 260, w + 30, 420, w + 44, L); c.line_to(-w - 44, L); c.curve_to(-w - 30, 420, -w + 14, 260, -w, 120); c.close_path(); g = cairo.LinearGradient(-w, 0, w, 0); g.add_color_stop_rgba(0, *sk); g.add_color_stop_rgba(.6, *sk); g.add_color_stop_rgba(1, *ds); c.set_source(g); c.fill_preserve(); c.set_source_rgba(*INK); c.set_line_width(13); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    c.move_to(-64, 96); c.curve_to(-72, -10, -46, -46, 0, -46); c.curve_to(46, -46, 72, -10, 64, 96); c.curve_to(40, 124, -40, 124, -64, 96); c.close_path(); c.set_source_rgba(*rgb('#dfe5f6')); c.fill_preserve(); c.set_source_rgba(*rgb('#8a93b0')); c.set_line_width(7); c.stroke(); [ln(c, [(-50 + 6*q, 290 + 24*q), (0, 304 + 24*q), (50 - 6*q, 290 + 24*q)], 7, rgb('#98a1bd')) for q in (0, 1)]; c.restore()
def thumb_at(k):
    """where the thumb is: it drags the feed with it"""
    if k >= 69.0:
        q = K(k, [(69.0, (1360., 420.)), (69.55, (1010., 250.)), (69.95, (640., 700.)), (70.6, (640., 700.)), (71.1, (640., 690.)), (71.25, (640., 716.)), (72, (760., 860.)), (73, (900., 1100.))]); return (*q, 1.)
    if 27.2 < k < 32.4: a = K(k, [(27.2, 0.), (27.8, 1.), (31.6, 1.), (32.4, 0.)]); hit = max(math.exp(-abs(k - j)*7) for j in (28, 29, 30, 31)); return (lerp(1380, 500 - 34*hit, a), rowy(st(1, k)[0], k) + 74 - 24*hit, a)
    best = None
    for a, n in SW:
        if -1.0 < k - a < 1.1: best = a
    if best is None: return None
    d = k - best; y0 = 640; into = ease(seg(d, -1.0, -.2)); out = ease(seg(d, .5, 1.1)); nx = [a for a, _ in SW if a > best]; out *= 0 if nx and nx[0] - best < 2.2 and d > .5 and nx[0] - k < 1. else 1
    y = y0 + S*eout(seg(d, -.08, .46)); return (lerp(lerp(1420, 950, into), 1420, out), y - 80*(1 - into) + 60*out, into*(1 - out))
def button(c, t, k):
    u = back(seg(k, 6.5, 7.1)); y = 236; pr = seg(k, 71.95, 72.02)
    if u <= .01: return
    pul = 1 + .05*math.exp(-((k % 1)*5)); c.save(); c.translate(540, y); c.scale(u*pul, u*pul); circ(c, 0, 6, 84, INK); circ(c, 0, 0, 78, INK); circ(c, 0, 6*pr, 68, rgb('#ff2f3f')); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for w_, cc in ((14, W1),): c.new_path(); c.arc(0, 4, 32, -PI/2 + .62, 1.5*PI - .62); c.set_source_rgba(*cc); c.set_line_width(w_); c.stroke(); ln(c, [(0, -38), (0, 0)], w_, cc)
    c.restore()
# ---------------------------------------------------------------- who does what
def egop(k): return K(k, [(32, 3.0), (33, 3.35, eout), (36, 3.9), (39.4, 4.12), (48, 4.12)]), K(k, [(32, 385.), (39.4, 350.), (48, 350.)])
def hearts(c, x, y, k, t):
    """three likes carry him"""
    for j, (dx, dy, on, off) in enumerate(((-86, -330, 28, 46), (10, -372, 29, 47), (96, -322, 30, 48))):
        if on <= k < off: u = back(seg(k, on, on + .4)); X, Y = x + dx + 8*math.sin(t*3 + j), y + dy + 8*math.sin(t*4 + j*2); ln(c, [(x, y - 150), (lerp(x, X, .5) + 8*math.sin(t*5 + j), lerp(y - 150, Y, .5)), (X, Y + 40)], 5, W1); heart_(c, X, Y, 54*u, an=.08*math.sin(t*3 + j))
        burst(c, x + dx, y + dy, t, b(off), rgb('#ff7a9a'), 230, 14, j, .3); 0 < k - off < 1.4 and [heart_(c, x + dx + 300*(k - off)*math.cos(a), y + dy + 220*(k - off)*math.sin(a) + 240*(k - off)**2, 13) for a in (.4, 1.9, 3.3, 4.9)]
def name(c, i, x, y, a=1.):
    if NOW[0] < b(4.2) and c.user_to_device(x, y)[1] < 385: return
    text(c, NM[i], keep_in(c, NM[i], x, y, 36, sp=2, m=34), y, 35, CC[i], sp=2, out=.17, a=a)
def fig(c, i, t):
    k = t/BT; n, u = st(i, k); x = CX[i]; y = rowy(n, k); col = CC[i]; sw = max((4*q*(1 - q) for a, _ in SW for q in (seg(k, a - .02, a + .72),)), default=0.); fc = 1; prop = None; sx = 0.
    dd = DEAD.get(i, 999)
    if k >= dd + 2.2: return None
    if k >= dd:                                              # into the teeth
        e = k - dd; y = YB + 34 + 200*ease(e/1.9); sx = 9*math.sin(t*70)*(e < 1.7); p = PANIC(t); man(c, x if i != 1 else 350, 0, 1, p, 1) if 0 else None; J = man(c, (x if i != 1 else 352) + sx, y, Hm_, p, 1, col=col, lw=.082); e < 1.3 and name(c, i, J['head'][0], J['head'][1] - 34); return J
    if i == 2 and k >= 69.55:                                # over the thumb, to the button
        tx, ty, _ = thumb_at(k); y3 = rowy(st(2, k)[0], k)
        if k < 70.35: q = seg(k, 69.55, 70.35); x, y = lerp(590, 566, q), lerp(y3, 628, q) - 210*math.sin(PI*q)*1.0; p = FR(hip=.42, n=(.22, -.26), f=(-.22, -.26), nf=(.17, .16), ff=(-.17, .16))
        elif k < 71.25: q = seg(k, 70.35, 71.25); x, y = 566 + 6*math.sin(t*20)*0, ty - 72; d_ = K(q, [(0, .30), (.35, .34), (.85, .24), (1, .28)]); p = FR(hip=d_, n=(.20, .06), f=(-.20, .06), nf=(.17, 0), ff=(-.17, 0))
        else: q = seg(k, 71.25, 72.0); x, y = lerp(566, 540 - 26, eout(q)), lerp(628, 492, eout(q)); p = FR(hip=.46, n=(lerp(.18, .12, q), lerp(.10, -.36, eout(q))), f=(-.20, .16), nf=(.06, 0), ff=(-.17, .16), lean=.05)
        J = man(c, x, y, Hm_, p, 1, col=col, lw=.082); name(c, i, x + (0 if k < 71.25 else -190), J['head'][1] - 34 + (0 if k < 71.25 else 90), 1 - seg(k, 69.6, 69.8)); return J
    if i == 1 and k >= 32:                                   # carried by likes
        R, x = egop(k); y = YB - R*S + 10*math.sin(t*4)
        if k >= 48: q = (k - 48)/2.35; y = lerp(YB - 4.12*S, YB + 20, min(1, q**1.7)); c.save(); c.translate(x, y - 105); c.rotate(5.5*q); man(c, 0, 105, Hm_, PANIC(t), 1, col=col, lw=.082); c.restore(); name(c, i, x, y - 250); return None
        hearts(c, x, y, k, t); y -= 0; fl = max((math.exp(-(k - j)*4) if k >= j else 0) for j in (41, 43, 45)); po = FR(hip=.46, n=(.10, -.33), f=(-.20, .02), nf=(.10, .05), ff=(-.12, .0)) if k < 40 else FR(hip=.46, n=(.26, -.16), f=(-.16, -.22 if int(k) % 4 < 2 else .05), nf=(.14, .06), ff=(-.12, .0), lean=-.10)
        if k >= 46: sx = 4*math.sin(t*60); y += 60*sum(ease(seg(k, j, j + .4)) for j in (46, 47)); po = PANIC(t)
        J = man(c, x + sx, y, Hm_, po, 1, col=col, lw=.082)
        if 40 <= k < 46: hx, hy = J['nh']; box(c, hx - 8, hy - 52, 38, 62, INK, 7); box(c, hx - 3, hy - 47, 28, 50, rgb('#3a4260'), 4); circ(c, hx + 5, hy - 38, 6, rgb('#bfe8ff')); [burst(c, hx + 5, hy - 38, t, b(j), W1, 150, 10, j, .25) for j in (41, 43, 45)]
        name(c, i, x, y + 44); return J
    if i == 3 and k > 9.9:                                   # just a little sleep
        q = ease(seg(k, 9.9, 10.6)); p = blend(P(STAND), LIE, q); box(c, x - 104, y - 40*q, 92, 40, W1, 16, INK, 6) if q > .3 else None; J = man(c, x + 10, y - 30*sw - 6, Hm_, alive(p, t*.6, 1), 1, col=col, lw=.082)
        [text(c, 'Z', J['head'][0] + 24 + 26*v*2.4, J['head'][1] - 24 - 96*v, 30 + 34*v, W1, font='Anton', out=.12, a=min(1, 4*v)*(1 - v)) for v in (((k*.5 + j/3.) % 1.) for j in range(3))] if k > 10.8 else None
        name(c, i, x + 26, y - 118 if k > 10.6 else J['head'][1] - 34); return J
    if i == 0 and k > 9.3:                                   # he watches somebody else work
        up = k > 22.7; q = ease(seg(k, 9.6, 10.3)); clap = .5 + .5*math.sin(t*2*PI/BT*2)
        p = PANIC(t) if up else blend(P(STAND, head=.1), P(SIT, n=(.20, -.02 + .05*clap), f=(.20, .03 + .05*(1 - clap) + .04)), q); J = man(c, x - 40, y - 30*sw, Hm_, alive(p, t, 0), 1, col=col, lw=.082)
        if not up and k > 10.3: box(c, x + 58, y - 54, 44, 54, rgb('#ff4a4a'), 4, INK, 6); [box(c, x + 66 + 14*j, y - 52, 6, 50, W1) for j in range(3)]; [circ(c, x + 64 + 9*j, y - 58 - 5*(j % 2), 9, INK) or circ(c, x + 64 + 9*j, y - 58 - 5*(j % 2), 7, rgb('#fff2c0')) for j in range(5)]; j_ = (k % 2.); j_ < 1 and circ(c, lerp(x + 80, J['head'][0], j_), lerp(y - 66, J['head'][1], j_) - 60*math.sin(PI*j_), 7, rgb('#fff2c0'))
        name(c, i, J['head'][0] + (14 if not up else 0), J['head'][1] - 34); return J
    R = lev(i, k); i == 1 and k >= 28 and hearts(c, x, y, k, t)
    if u > 0: B, p = climb(u, t, i, ease(seg(k, 60.0, 60.2))*(1 - ease(seg(k, 63.2, 63.6))) if i == 2 and 58 < k < 64 else 0.); y -= B; sx = (5 if k < 60 else 7)*math.sin(t*48)*(i == 2 and R < .9 and u < .3)
    else: p = READY if sw < .05 else blend(READY, FR(hip=.40, n=(.21, -.24), f=(-.21, -.24), nf=(.18, .06), ff=(-.18, .04)), sw); y -= 34*sw
    J = man(c, x + sx, y, Hm_, alive(p, t, i), 1, col=col, lw=.082); name(c, i, x, J['head'][1] - 34 if not (u > .02 and u < .75) else y - 1.12*Hm_ + 226 + 0*(1) if False else J['head'][1] - 34); return J
def feed(c, t):
    k = t/BT; c.set_source_rgba(*rgb('#0c0e18')); c.paint(); lo = int(math.floor(F(k))) - 1; [row(c, n, k, t) for n in range(lo, lo + 8) if rowy(n, k) - S < 1600]
    vgrad(c, 0, 0, W, 430, [(0, (.03, .04, .09, 1)), (.72, (.03, .04, .09, .92)), (1, (.03, .04, .09, 0))])
    order = [3, 0, 1, 2]
    for i in order: k < DEAD.get(i, 999) and fig(c, i, t)
    for i in DEAD: DEAD[i] <= k and fig(c, i, t)
    teeth(c, t, k); button(c, t, k)
    for a, n in SW:                                          # sparks when a video goes in
        0 <= k - a < .9 and [burst(c, x, 1560, t, b(a) + .03*j, rgb('#ffd27a'), 150, 9, j + int(a*3), .26) for j, x in enumerate((140, 420, 700, 960))]
    [burst(c, CX[i] if i != 1 else 352, 1520, t, b(DEAD[i]), W1, 330, 18, i, .3) for i in DEAD]
    if 20.35 < k < 23: r = random.Random(6); e = (k - 20.35)*BT; [(c.save(), c.translate(800 + r.uniform(-260, 200)*min(1, e*2.4) + 26*math.sin(t*3 + j), 1440 - r.uniform(120, 460)*min(1, e*2.2) + 150*e*e), c.rotate(math.sin(t*3 + j)), c.scale(2.2, .8), circ(c, 0, 0, 9, INK), circ(c, 0, 0, 7, W1), c.restore()) for j in range(16)]
    if 24.35 < k < 26.6: e = (k - 24.35)*BT; r = random.Random(8); [circ(c, 200 + r.uniform(-300, 420)*e, 1440 - r.uniform(500, 1100)*e + 1500*e*e, 9, rgb('#fff2c0')) for _ in range(18)]
    q = thumb_at(k)
    if q:
        X, Y, A = q
        if k >= 69.9: r = random.Random(3); [ln(c, [(640 + 60*math.cos(a), 700 + 60*math.sin(a)), (640 + 150*math.cos(a + .1), 700 + 150*math.sin(a + .1)), (640 + 260*math.cos(a - .08), 700 + 260*math.sin(a - .08))], 6, (1, 1, 1, .9)) for a in np.arange(0, 6.2, .7)]
        thumb(c, X, Y, an=-.62 if k < 69 else -.50)
        if 27.8 < k < 31.6: [burst(c, X - 20, Y - 60, t, b(j), rgb('#ff7a9a'), 200, 12, j, .3) for j in (28, 29, 30, 31)]
        if k >= 69.55: fig(c, 2, t)
    box(c, 0, 0, W, H, (0, 0, 0, 0), 60, INK, 26)
def cam(k):
    y2 = rowy(st(2, k)[0], k) - 100
    return K(k, [(-1, (520., 1200., 1.17)), (.9, (530., 1210., 1.19)), (2.0, (540., 1130., 1.06)), (3.8, (540., 1130., 1.06)), (4.5, (560., 1290., 1.34)), (5.5, (560., 1300., 1.38)), (6.4, (540., 960., 1.0)), (9.2, (540., 960., 1.0)), (10.0, (300., 640., 1.75)), (12.6, (300., 700., 1.80)), (13.4, (780., 900., 1.72)), (16.6, (780., 1080., 1.76)), (17.4, (540., 960., 1.0)), (19.4, (540., 960., 1.0)), (20.0, (760., 1330., 1.62)), (21.6, (760., 1360., 1.66)), (22.4, (260., 1180., 1.60)), (24.8, (260., 1330., 1.66)), (26.0, (540., 960., 1.0)), (27.4, (540., 960., 1.0)), (28.0, (440., 760., 1.62)), (31.8, (440., 720., 1.70)), (32.8, (540., 960., 1.0)), (39.2, (540., 900., 1.0)), (40.2, (420., 440., 1.80)), (45.6, (420., 440., 1.88)), (47.8, (420., 480., 1.70)), (48.5, (540., 960., 1.0)), (52.4, (540., 960., 1.0)), (55.4, (540., 960., 1.02)), (57.8, (590., 1240., 1.45)), (59.6, (590., 1330., 1.90)), (63.7, (590., 1330., 2.05)), (64.6, (560., 1000., 1.08)), (68.6, (540., 900., 1.06)), (69.6, (560., 640., 1.30)), (71.2, (560., 540., 1.42)), (72., (535., 380., 2.10)), (74, (535., 380., 2.10))])
def s_feed(c, t):
    k = t/BT; x, y, z = cam(k); sx, sy = shks(t, [(b(a), 20 if a < 12 else 15, 8) for a, _ in SW] + [(b(q), 24, 6) for q in DEAD.values()] + [(b(69.95), 34, 6), (b(7), 12, 8), (b(28), 8, 9), (b(29), 8, 9), (b(30), 8, 9), (b(31), 8, 9)]); x = clamp(x, W/2/z, W - W/2/z); y = clamp(y, H/2/z, H - H/2/z)
    c.save(); c.translate(W/2 + sx, H/2 + sy); zz = z*1.022; c.scale(zz, zz); c.translate(-x, -y); feed(c, t); c.restore(); v = sum(4*q*(1 - q) for a, _ in SW for q in (seg(k, a - .08, a + .40),))
    if v > .05: r = random.Random(int(t*30)); [ln(c, [(X, Y), (X, Y + L_)], 6, (1, 1, 1, .30*min(1, v))) for X, Y, L_ in [(r.uniform(0, W), r.uniform(-200, 1500), r.uniform(200, 600)) for _ in range(14)]]
    a = 1 - seg(k, 4.0, 4.3)
    if a > 0: y_ = 190; text(c, 'WHO ESCAPES', W/2, y_ + 4, 118, W1, font='Anton', sp=4, out=.07, a=a); text(c, 'THE PHONE?', W/2, y_ + 132, 118, rgb('#ff4a55'), font='Anton', sp=4, out=.07, a=a)
    fl = seg(k, 72.0, 72.03)*(1 - seg(k, 72.03, 72.22)); fl > 0 and (c.set_source_rgba(1, 1, 1, .85*fl), c.paint())
def s_off(c, t):
    """the picture itself switches off"""
    k = t/BT; u = seg(k, 72.22, 72.62); s_, q = surf(W, H); s_feed(q, b(72.21)); c.set_source_rgba(0, 0, 0, 1); c.paint(); hy = lerp(1, .004, ein(u)**.5 if u < 1 else 1); hx = 1. if u < .75 else lerp(1, 0, (u - .75)*4)
    if u < 1: c.save(); c.translate(W/2, H/2); c.scale(max(.002, hx), max(.003, hy)); c.translate(-W/2, -H/2); c.rectangle(0, 0, W, H); c.clip(); c.set_source_surface(s_, 0, 0); c.paint(); c.set_source_rgba(1, 1, 1, .9*u); c.paint(); c.restore()
# ---------------------------------------------------------------- outside
FY = 1500.
def s_hand(c, t):
    """out of the black screen: a phone, and the thumb is his own"""
    k = t/BT; z = K(k, [(73.0, 1.0), (73.25, .97), (74.2, .50), (75, .47)]); a_ = seg(k, 73.0, 73.5); vgrad(c, 0, 0, W, H, [(0, rgb('#141b38')), (1, rgb('#232c58'))]); c.save(); c.translate(540, 900); c.scale(z, z); c.translate(-540, -960); c.rotate(-.05*(1 - z)); [ln(c, [(-1500 + 330*q, 3400), (-500 + 330*q, -1400)], 120, (1, 1, 1, .035)) for q in range(14)]
    [(c.save(), c.translate(-40, 880 + 300*q), c.rotate(-.10 + .03*q), box(c, -120, -104, 420, 208, rgb('#dfe4f2'), 100, INK, 15), c.restore()) for q in range(3)]
    box(c, -46, -46, W + 92, H + 92, INK, 110); box(c, -34, -34, W + 68, H + 68, rgb('#39415e'), 100); box(c, -14, -14, W + 28, H + 28, rgb('#05060a'), 84); poly(c, [(620, 0), (900, 0), (240, H), (-40 + 40, H), (0, 1700)], (1, 1, 1, .035)); [ln(c, [(640 + 60*math.cos(a), 700 + 60*math.sin(a)), (640 + 150*math.cos(a + .1), 700 + 150*math.sin(a + .1)), (640 + 260*math.cos(a - .08), 700 + 260*math.sin(a - .08))], 5, (1, 1, 1, .0)) for a in np.arange(0, 6.2, .7)]
    lift = ease(seg(k, 73.9, 74.3)); thumb(c, 760 + 40*lift, 860 + 20*lift, an=-.50); c.restore(); a_ < 1 and (c.set_source_rgba(0, 0, 0, 1 - a_), c.paint())
def s_room(c, t):
    k = t/BT; L = ease(seg(k, 78.0, 78.6)); z = K(k, [(74.2, 1.78), (75.4, 1.62), (77, 1.26), (78, 1.24), (80, 1.34)]); fx = K(k, [(74.2, (400., 1150.)), (75.4, (500., 1170.)), (77, (640., 1090.)), (80, (650., 1060.))]); sx, sy = shks(t, [(b(75.0), 12, 8), (b(78.0), 18, 7)]); m = lambda a, q: mixc(rgb(a), rgb(q), L); fx = (clamp(fx[0], W/2/z, W - W/2/z), clamp(fx[1], H/2/z, H - H/2/z)); c.save(); c.translate(W/2 + sx, H/2 + sy); c.scale(z*1.03, z*1.03); c.translate(-fx[0], -fx[1])
    vgrad(c, -60, -60, 1200, 1600, [(0, m('#0d1226', '#e8b98a')), (1, m('#1d2748', '#ffdcae'))]); vgrad(c, -60, FY, 1200, 480, [(0, m('#2a2136', '#b97f55')), (1, m('#120d1a', '#7a4d38'))]); box(c, -60, FY - 26, 1200, 26, m('#151b34', '#f6e2c4'), 0, INK, 6)
    # window
    wx, wy, ww, wh = 660, 420, 340, 620; box(c, wx - 18, wy - 18, ww + 36, wh + 36, m('#3b4668', '#f7ead2'), 6, INK, 9); vgrad(c, wx, wy, ww, wh, [(0, rgb('#5a78c8')), (.55, rgb('#ff9f6a')), (1, rgb('#ffe3a0'))]); circ(c, wx + 170, wy + 430, 74, rgb('#fff6cf')); [box(c, wx + 48*i, wy + wh - 90 - (i*53) % 80, 48, 200, rgb('#7a4a6a')) for i in range(7)] if 0 else None; k >= 78 and box(c, wx + ww/2 - 6, wy, 12, wh, m('#3b4668', '#f7ead2'), 0, INK, 4)
    op = eout(seg(k, 78.0, 78.5)); cw = lerp(ww/2 + 26, 66, op)
    for sg, x0 in ((1, wx - 34), (-1, wx + ww + 34)):
        c.save(); c.translate(x0, wy - 50); c.scale(sg, 1); n = 5; pts = [(0, 0)] + [(cw*(j + .5)/n, 0) for j in range(n)] + [(cw, 0)] + [(cw*(n - j)/n + 0, wh + 96 + (12 if j % 2 else 0)) for j in range(n + 1)]; shp(c, pts, m('#4a2f5e', '#c4567a'), 9); [ln(c, [(cw*(j + .7)/n, 14), (cw*(j + .6)/n, wh + 84)], 6, (0, 0, 0, .28)) for j in range(n)]; c.restore()
    ln(c, [(wx - 60, wy - 54), (wx + ww + 60, wy - 54)], 20, INK); ln(c, [(wx - 60, wy - 54), (wx + ww + 60, wy - 54)], 9, m('#6a7396', '#d9b27a'))
    if L > 0: poly(c, [(wx, wy + wh), (wx + ww, wy + wh), (wx + 60, 1960), (wx - 700, 1960)], (1, .93, .72, .34*L)); poly(c, [(wx, wy), (wx, wy + wh), (wx - 760, 1960), (-300, 1300)], (1, .93, .72, .16*L))
    # on the wall, on the floor
    box(c, 120, 700, 190, 240, m('#2a3458', '#8d5a44'), 6, INK, 8); box(c, 138, 718, 154, 204, m('#1a2140', '#ffe9c4'), 2); poly(c, [(138, 922), (138, 880), (190, 800), (225, 850), (255, 815), (292, 880), (292, 922)], m('#33406e', '#c4794f')); box(c, 370, 790, 170, 16, m('#3a2a3c', '#8d5a44'), 4, INK, 6); [box(c, 384 + 26*q, 716 + 7*(q % 3), 22, 74 - 7*(q % 3), m(a_, z_), 3, INK, 5) for q, (a_, z_) in enumerate((('#4a3a6a', '#c4567a'), ('#2f4a6a', '#4f9ac0'), ('#5a4a3a', '#e0a040'), ('#2f5a4a', '#5aa06a'), ('#4a3a6a', '#8a5ac0')))]
    c.save(); c.translate(520, 1668); c.scale(1, .22); circ(c, 0, 0, 430, INK); circ(c, 0, 0, 418, m('#3a2c58', '#d9725a')); circ(c, 0, 0, 330, m('#4a3a70', '#f0a07a')); circ(c, 0, 0, 240, m('#3a2c58', '#d9725a')); c.restore()
    # bed and table
    box(c, -80, 960, 60 + 60, 540, m('#3a2a3c', '#8d5a44'), 14, INK, 9); box(c, 20, 1330, 560, 120, m('#46324a', '#a86f50'), 10, INK, 9); [box(c, x, 1440, 26, 62, m('#33243a', '#8d5a44'), 0, INK, 7) for x in (40, 536)]; box(c, 26, 1262, 552, 84, m('#7a86b0', '#fff6ea'), 30, INK, 9); box(c, 46, 1200, 150, 78, m('#98a4cc', '#ffffff'), 32, INK, 8)
    box(c, 612, 1300, 150, 22, m('#5a4254', '#c08a60'), 6, INK, 8); box(c, 632, 1322, 14, 178, m('#46324a', '#a86f50'), 0, INK, 6); box(c, 728, 1322, 14, 178, m('#46324a', '#a86f50'), 0, INK, 6)
    # him
    h = 520.; lay = P(LAZ_, n=(.27, -.09), f=(.22, -.03)); put = k >= 75.0; col = mixc(rgb('#b9c4e6'), W1, L)
    if k < 75.3: q = ease(seg(k, 74.45, 75.0)); p = blend(lay, P(hip=.085, lean=-.02, n=(.36, .04), f=(.12, .20), nf=(.40, .0), ff=(.33, .0), head=.25), q); x, y = lerp(325, 372, q), 1262
    elif k < 76.6: q = seg(k, 75.3, 76.6); p = seq(q, [(0, P(hip=.085, lean=-.02, n=(.36, .04), f=(.12, .20), nf=(.40, .0), ff=(.33, .0), head=.25)), (.45, P(hip=.22, lean=.55, n=(.22, .22), f=(.10, .24), nf=(.10, 0), ff=(-.02, 0), head=.0)), (1, P(STAND, lean=.05))]); x, y = lerp(372, 560, ease(q)), K(q, [(0, 1262.), (.45, 1530.), (1, 1530.)])
    elif k < 77.7: X = (k - 76.6)/1.1; p = gait(150*ease(X) + 40, h); x, y = lerp(560, 690, X), 1530.
    else: q = eout(seg(k, 78.0, 78.35)); p = blend(P(STAND, n=(.28, -.22), f=(.20, -.18), lean=.08), P(STAND, n=(.33, -.16), f=(-.32, -.16), lean=-.08, nf=(.13, 0), ff=(-.12, 0), head=-.10), q); x, y = 700, 1530.
    k > 75.6 and shadow(c, x, y, h, .45); J = man(c, x, y, h, alive(p, t), 1, col=col, lw=.066); text(c, 'YOU', keep_in(c, 'YOU', J['head'][0], J['head'][1], 54, sp=4, m=30), J['head'][1] - 76, 54, W1, sp=4)
    if not put: hx, hy = J['nh']; c.save(); c.translate(hx + 8, hy - 20); c.rotate(lerp(-.25, 1.45, ease(seg(k, 74.5, 75.0)))); box(c, -14, -56, 28, 108, INK, 8); box(c, -10, -50, 9, 96, rgb('#2a3048'), 3); c.restore()
    else: box(c, 636, 1284, 104, 16, INK, 6)
    dust(c, 688, 1296, t, b(75.0), 9, 2, (.8, .8, .95, 1), 80, .5)
    if L > 0: dot(c, t, 100, 1000, 500, 1500, 46, (1, .95, .75), .7, 24)
    c.restore()
LAZ_ = P(hip=.085, lean=-.62, n=(.20, -.08), f=(.17, -.04), nf=(.44, .0), ff=(.38, .02), head=.55)
def hills(c, base, amp, col, off, seed, step=8):
    r = random.Random(seed); ph = [r.uniform(0, 6) for _ in range(3)]; f = lambda x: base - amp*(.55*math.sin((x + off)*.0031 + ph[0]) + .30*math.sin((x + off)*.0083 + ph[1]) + .15*math.sin((x + off)*.019 + ph[2])); c.move_to(-20, 1990); [c.line_to(x, f(x)) for x in range(-20, W + 30, step)]; c.line_to(W + 20, 1990); c.close_path(); c.set_source_rgba(*col); c.fill(); return f
def s_run(c, t):
    k = t/BT; D = (k - 80)*420.; u = ease(seg(k, 80, 86)); sx, sy = shks(t, [(b(80), 16, 7)]); c.save(); c.translate(W/2 + sx, H/2 + sy); z = lerp(1.16, 1.03, ease(seg(k, 80, 82.5))); c.scale(z, z); c.translate(-W/2, -H/2); vgrad(c, -60, -60, 1200, 2040, [(0, rgb('#3f63b8')), (.34, rgb('#ff8f6a')), (.62, rgb('#ffe0a0')), (1, rgb('#ffe0a0'))]); sy_ = lerp(980, 820, u)
    for i in range(12): a = i*PI/6 + t*.10; poly(c, [(620, sy_), (620 + 2200*math.cos(a - .07), sy_ + 2200*math.sin(a - .07)), (620 + 2200*math.cos(a + .07), sy_ + 2200*math.sin(a + .07))], (1, .95, .75, .13))
    circ(c, 620, sy_, 172, rgb('#fff8dc')); [(lambda x, y, s_: [circ(c, x + dx*s_, y + dy*s_, r_*s_, (1, .92, .86, .85)) for dx, dy, r_ in ((0, 0, 44), (50, -18, 54), (104, 0, 42), (52, 12, 46))])((q*430 - D*.05) % 1500 - 200, 380 + 130*(q % 3), 1.1) for q in range(4)]
    hills(c, 1130, 90, rgb('#c07a86'), D*.10, 3); hills(c, 1230, 80, rgb('#8a5a80'), D*.22, 5)
    for q in range(9): x = (q*190 - D*.42) % 1500 - 200; hh_ = 120 + (q*71) % 190; box(c, x, 1330 - hh_, 110, 260, rgb('#5a3f6c')); [box(c, x + 16 + 30*(j % 3), 1330 - hh_ + 20 + 38*(j//3), 14, 20, (1, .85, .55, .8)) for j in range(9) if (j*7 + q) % 3]
    hills(c, 1370, 26, rgb('#4a5a3a'), D*.6, 8); GY_ = 1560; box(c, -60, GY_ - 34, 1200, 500, rgb('#3b3346'), 0, INK, 9); [box(c, (q*300 - D) % 1500 - 200, GY_ + 130, 150, 18, rgb('#ffd98a')) for q in range(5)]; [(ln(c, [((q*520 - D*1.0) % 1560 - 240, GY_ - 34), ((q*520 - D*1.0) % 1560 - 240, GY_ - 420)], 18, INK), ln(c, [((q*520 - D) % 1560 - 240, GY_ - 420), ((q*520 - D) % 1560 - 170, GY_ - 420)], 14, INK)) for q in range(3)]
    h = 640; x = 500; shadow(c, x, GY_ + 40, h, .5); J = man(c, x, GY_ + 40, h, alive(gait(D*2.05, h, True, lean=.30), t), 1, col=W1, lw=.066); [dust(c, x - 60, GY_ + 36, t, b(80 + .5*j) + .1, 7, j, (.95, .8, .65, 1), 90, .5, vx=-200) for j in range(12)]; c.restore(); r = random.Random(int(t*30)); [ln(c, [(X, Y), (X - L_, Y)], 5, (1, 1, 1, .22)) for X, Y, L_ in [(r.uniform(0, W + 300), r.uniform(500, 1500), r.uniform(200, 520)) for _ in range(8)]]
SH_ = [(-1, s_feed), (b(72.22), s_off), (b(73.0), s_hand), (b(74.25), s_room), (b(80), s_run)]
draw = timed(shots(SH_)); ED.HITS = []; ED.BEAT = BT; ED.DROP = 0.; ED.END = b(72); ED.SPEED = lambda t: 0.
if __name__ == "__main__":
    m = sys.argv[1]
    if m == 'lev': [print(k, ['%.1f' % lev(i, k) if k < DEAD.get(i, 999) else '-' for i in range(4)], end='  ') for k in np.arange(0, 72, 1.)]; print()
    if m == 'pv':
        T = [b(float(x)) for x in sys.argv[2].split(',')]; n = int(sys.argv[3]) if len(sys.argv) > 3 else 6; w = 1920//n; ims = []
        for t in T: im = cv2.resize(s2.frame(draw, t), (w, w*16//9), interpolation=cv2.INTER_AREA); cv2.putText(im, f'{t/BT:.1f}', (5, 18), 0, .55, (0, 255, 255), 2); ims.append(im)
        while len(ims) % n: ims.append(np.zeros_like(ims[0]))
        cv2.imwrite('/tmp/pv.jpg', np.vstack([np.hstack(ims[i:i + n]) for i in range(0, len(ims), n)]), [1, 88])
    if m == 'go': render(draw, DUR, '/home/claude/neon2/out3/P_v.mp4'); print('video ok')
