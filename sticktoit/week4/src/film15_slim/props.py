"""The iron: insults are plates. The gym, the stage, the lifter seen from the front."""
from rbase import *
CREAM = rgb('#ffe7b0'); IR = rgb('#2c344c'); WORDS = ['WEAK', 'POOR', 'LOSER', 'NOBODY']; PC = [rgb('#38507e'), rgb('#3d6b58'), rgb('#6a4a80'), rgb('#7c3a44')]; CHC = rgb('#ff8a4a'); RICHC = rgb('#6fc7ff'); COC = rgb('#b9a0ff'); LANC = rgb('#ffd25e'); PH = 272.; PW = 80.
def plate(c, x, y, w, rot=0., s=1., gold=0., crack=0., a=1.):
    """an iron plate seen on its edge, the word on it"""
    if a < 1: c.push_group()
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); col = mixc(PC[WORDS.index(w)] if w in WORDS else IR, GOLD, gold); box(c, -PW/2, -PH/2, PW, PH, col, 15, INK, 10); box(c, -PW/2 + 8, -PH/2 + 10, 13, PH - 20, (1, 1, 1, .20), 6); box(c, PW/2 - 20, -PH/2 + 10, 12, PH - 20, (0, 0, 0, .22), 6)
    if w and gold < .5: c.save(); c.rotate(-PI/2); text(c, w, 0, 21, 62 if len(w) < 6 else 56, CREAM, font="Anton", sp=5, out=0); c.restore()
    if crack: ln(c, [(-PW/2, -40), (-8, -14), (10, -52), (PW/2, -20)], 7, INK); ln(c, [(-8, -14), (4, 40), (-20, 90)], 6, INK)
    c.restore()
    if a < 1: c.pop_group_to_source(); c.paint_with_alpha(a)
def barbell(c, x, y, pl, flex=0., rot=0., gold=0., crack=0., front=True):
    """y = height of the bar at the hands; pl = words, inside to outside; flex > 0: the ends hang"""
    c.save(); c.translate(x, y); c.rotate(rot); n = len(pl); X = 232 + 86*n + 50; f = lambda q: flex*(abs(q)/330.)**2; L = [(q, f(q)) for q in np.linspace(-X, X, 25)]; ln(c, L, 27, INK); ln(c, L, 16, rgb('#cfd8ea')); ln(c, [(p[0], p[1] - 4) for p in L], 4, W1)
    for i, w_ in enumerate(pl):
        for sg in (-1, 1): q = sg*(272 + 86*i); plate(c, q, f(q), w_, sg*min(.16, flex*.0016), gold=gold, crack=crack)
    for sg in (-1, 1): q = sg*(272 + 86*n - 18); box(c, q - 15, f(q) - 30, 30, 60, rgb('#cfd8ea'), 6, INK, 7)
    c.restore()
BY = [136., 205., 335., 455.]; HP = [.215, .452, .445, .458]
def lifter(c, x, u, pl, t, col=None, name='YOU', h=Hm, shake=0., flex=None, rot=0., dip=0., y=0., head=0., gold=0., crack=0., grip=True, lcol=None, foot=.15):
    """front view. u: 0 floor, 1 hips, 2 shoulders, 3 overhead. returns bar height"""
    i = min(2, int(u)); g = ease(u - i); by = lerp(BY[i], BY[i + 1], g); hp = lerp(HP[i], HP[i + 1], g) - dip; by -= dip*h*(1 if u > .9 else 0); r = shake*math.sin(t*57); r2 = shake*math.cos(t*43); s_ = hp + .27; hx = lerp(.20, .165, clamp(u - 2))
    fx = min(20 + 12*len(pl), max(0, by - PH/2)/max(.68, ((272 + 86*(len(pl) - 1))/330.)**2)) if flex is None else flex; shadow(c, x, y + 4, h, .45); y0 = y
    p = P(hip=hp, lean=.006*r, head=.02*r + head*0, n=(hx, s_ - by/h), f=(-hx, s_ - by/h), nf=(foot + .02*r2*.2, 0), ff=(-foot, 0)); p['ab'] = 1; p['kb'] = -1
    behind = u < 1.9
    def B(): barbell(c, x + r*1.6, y0 - by + r2*1.2, pl, fx, rot + .004*r, gold, crack)
    behind or B(); J = man(c, x + r*1.4, y0, h, p, 1, col=col or WHITE, label=name, lab_col=lcol or W1, lsize=min(h*.095, 46), lab_dy=-78*clamp((u - 2)*3))
    u > 1.6 and (circ(c, *J['head'], .083*h + 3, INK), circ(c, *J['head'], .083*h, col or WHITE)); behind and B()
    if grip: [(circ(c, x + sg*hx*h + r*1.6, y0 - by + r2, 19, INK), circ(c, x + sg*hx*h + r*1.6, y0 - by + r2, 13, col or WHITE)) for sg in (-1, 1)]
    return J
def mop(c, x, y, an=0., L=330, up=0.):
    c.save(); c.translate(x, y); c.rotate(an); ln(c, [(0, up), (0, L)], 19, INK); ln(c, [(0, up), (0, L)], 10, rgb('#d9a566')); [ln(c, [(q*.4, L - 6), (q, L + 52)], 17, INK) for q in range(-46, 47, 15)]; [ln(c, [(q*.4, L - 6), (q, L + 52)], 9, rgb('#e6ecf7')) for q in range(-46, 47, 15)]; box(c, -30, L - 24, 60, 28, rgb('#4fb4ff'), 6, INK, 7); c.restore()
def bucket(c, x, y, s=1.): c.save(); c.translate(x, y); c.scale(s, s); shp(c, [(-64, -100), (64, -100), (48, 0), (-48, 0)], rgb('#4fb4ff'), 9); box(c, -70, -112, 140, 22, rgb('#8fd0ff'), 8, INK, 7); c.restore()
def disc(c, x, y, r, col): circ(c, x, y, r + 5, INK); circ(c, x, y, r, col); circ(c, x, y, r*.66, mixc(col, (0, 0, 0, 1), .25)); circ(c, x, y, r*.16, INK)
def gym(c, m, t, cx, z, lamp=1., wet=0., rainy=False, clock=None):
    """m = 'day' 'night' 'rise': what the window shows"""
    lv = lamp if m == 'night' else 1.; x0, x1 = cx - W/2/z - 200, cx + W/2/z + 200; k = .62*(1 - lv); q = lambda s: dk(rgb(s), k); vgrad(c, x0, -1700, x1 - x0, 1700, [(0, q('#1c2746')), (.55, q('#33436e')), (1, q('#3d5080'))])
    for r_ in range(17):
        for i in range(int(x0//210) - 1, int(x1//210) + 2): (r_*7 + i*13) % 5 == 0 and box(c, 210*i + 105*(r_ % 2), -100*r_ - 96, 196, 84, (1, 1, 1, .035), 6)
    box(c, x0, -250, x1 - x0, 14, q('#1b2440')); 
    # window
    wx, wy, ww, wh = -1010, -900, 560, 480; S_ = {'day': ('#6db6ee', '#cfeaff'), 'night': ('#0b1330', '#2a3c74'), 'rise': ('#ff9a6a', '#ffd9a0')}[m]; box(c, wx - 22, wy - 22, ww + 44, wh + 44, q('#7f8fb8'), 8, INK, 11); c.save(); c.rectangle(wx, wy, ww, wh); c.clip(); vgrad(c, wx, wy, ww, wh, [(0, rgb(S_[0])), (1, rgb(S_[1]))])
    if m == 'night': [circ(c, wx + 37*i % ww, wy + (i*71) % 330, 3, (1, 1, 1, .8)) for i in range(18)]; circ(c, wx + 420, wy + 120, 52, (.95, .97, 1, 1)); circ(c, wx + 398, wy + 108, 46, rgb(S_[0]))
    if m == 'rise': circ(c, wx + 280, wy + 330, 96, (1, .93, .7, 1))
    [box(c, wx + 95*i - 20, wy + wh - 120 - (i*53) % 130, 84, 300, rgb('#141d3c' if m == 'night' else '#5e6d9a')) for i in range(7)]; m == 'night' and [box(c, wx + 95*(i % 7) + 6*(i % 3), wy + wh - 90 - (i*37) % 90, 12, 16, (1, .85, .5, .9)) for i in range(15)]
    if rainy: [ln(c, [(wx + (i*47 + t*300) % ww, wy + (i*89 + t*1500) % wh), (wx + (i*47 + t*300) % ww - 10, wy + (i*89 + t*1500) % wh + 54)], 4, (.8, .9, 1, .6)) for i in range(26)]
    c.restore(); ln(c, [(wx + ww/2, wy), (wx + ww/2, wy + wh)], 14, INK); ln(c, [(wx, wy + wh/2), (wx + ww, wy + wh/2)], 14, INK)
    # rack, poster, clock
    for i, X in enumerate((560, 700, 840, 980, 1120)): disc(c, X, -470, 62, q(('#3f74b5', '#4c9a74', '#c08a3c', '#7b62b5', '#a14b57')[i])); disc(c, X, -290, 74, q('#46526f'))
    for Y in (-396, -208): box(c, 470, Y, 740, 22, q('#8c9bc2'), 4, INK, 7)
    [box(c, X, -640, 26, 640, q('#8c9bc2'), 4, INK, 8) for X in (470, 1190)]; box(c, 660, -960, 360, 230, q('#ffcf5c'), 8, INK, 11); text(c, 'GYM', 840, -792, 170, INK, font="Anton", sp=14, out=0)
    if clock is not None: circ(c, -230, -790, 92, INK); circ(c, -230, -790, 80, q('#f4f7ff')); [ln(c, [(-230, -790), (-230 + L*math.sin(a), -790 - L*math.cos(a))], w_, INK) for a, L, w_ in ((clock/12*2*PI, 42, 13), (clock*2*PI, 64, 8))]
    # floor
    vgrad(c, x0, 0, x1 - x0, 1300, [(0, q('#59658c')), (.25, q('#414c70')), (1, q('#171d33'))]); ln(c, [(x0, 0), (x1, 0)], 9, INK); poly(c, [(-640, 12), (640, 12), (760, 150), (-760, 150)], q('#b9854d')); [ln(c, [(X, 12), (X*1.19, 150)], 4, (0, 0, 0, .25)) for X in range(-520, 640, 130)]; ln(c, [(-640, 12), (640, 12), (760, 150), (-760, 150)], 8, INK, True)
    if m == 'night': c.set_operator(cairo.OPERATOR_OVER); poly(c, [(-1000, -880), (-460, -880), (420, 260), (-520, 260)], (.62, .74, 1, .10 + .06*(1 - lamp)))
    if m == 'rise': poly(c, [(-1000, -880), (-460, -880), (700, 300), (-420, 300)], (1, .8, .5, .22))
    if lamp > .05: cone(c, 0, -1500, 120, 60, 760, (1, .92, .72), .20*lamp if m == 'night' else .08)
def dk(col, k): return (*mixc(col, (.03, .04, .10, 1), k)[:3], col[3])
def stage(c, t, cx, z, lamps_=(None, None, None), crowd=1., laugh=0., stand=0., spot=1., lit=0., seed=4):
    """the contest: dark hall, people, three lamps above. white = good lift, orange = no"""
    x0, x1 = cx - W/2/z - 200, cx + W/2/z + 200; vgrad(c, x0, -2200, x1 - x0, 2300, [(0, rgb('#070a18')), (1, mixc(rgb('#1a2248'), rgb('#3a4f9a'), lit))]); r = random.Random(seed)
    for row in range(6, -1, -1):
        for i in range(-26, 27):
            u, v, kc_ = r.random(), r.random(), r.randrange(8); X = 112*i + 56*(row % 2); Y = -170 - row*118
            if not x0 < X < x1: continue
            br = (.22 + .15*lit)*(1 - .06*row); box(c, X - 44, Y - 6, 88, 124, mixc((0, 0, 0, 1), rgb('#3a4a86'), br), 12, (0, 0, 0, .7), 4)
            if u > crowd: continue
            bob = 22*laugh*abs(math.sin(t*11 + v*7)) + 62*stand*eout(clamp(stand*1.6 - v*.6)) + 26*stand*abs(math.sin(t*PI/BT + v*2)); cc = mixc((0, 0, 0, 1), mixc(CP[kc_], W1, .12), br + .18); Yb = Y - bob; box(c, X - 29, Yb - 4, 58, 130 + bob, cc, 24); circ(c, X, Yb - 34, 30, (0, 0, 0, .6)); circ(c, X, Yb - 34, 26, cc)
            if stand > .3: ln(c, [(X - 24, Yb + 14), (X - 38, Yb - 62)], 15, cc); ln(c, [(X + 24, Yb + 14), (X + 38, Yb - 62)], 15, cc)
            elif laugh > .2 and v < .5: ln(c, [(X + 22, Yb + 18), (X + (40 if X < 0 else -4), Yb + 2), (X + (74 if X < 0 else -74), Yb + 12)], 14, cc)
    box(c, x0, -120, x1 - x0, 122, mixc(rgb('#151b36'), rgb('#33438a'), lit), 0, INK, 9); vgrad(c, x0, 0, x1 - x0, 1300, [(0, mixc(rgb('#3a3358'), rgb('#7a6aa8'), lit)), (.3, mixc(rgb('#2a2544'), rgb('#574b80'), lit)), (1, rgb('#0c0a18'))]); ln(c, [(x0, 0), (x1, 0)], 9, INK); shp(c, [(-700, 10), (700, 10), (840, 170), (-840, 170)], mixc(rgb('#6d5236'), rgb('#c99055'), .35 + .5*spot), 9); [ln(c, [(X, 14), (X*1.2, 166)], 4, (0, 0, 0, .25)) for X in range(-560, 700, 140)]
    box(c, -300, -1010, 600, 176, rgb('#10142a'), 22, INK, 12)
    for i, L in enumerate(lamps_): X = -190 + 190*i; col = {None: rgb('#2a3152'), 'w': (1, 1, 1, 1), 'r': rgb('#ff6a2a')}[L]; box(c, X - 62, -984, 124, 124, col, 20, INK, 9); L == 'r' and (ln(c, [(X - 28, -950), (X + 28, -894)], 17, INK), ln(c, [(X + 28, -950), (X - 28, -894)], 17, INK)); L == 'w' and ln(c, [(X - 30, -924), (X - 8, -900), (X + 32, -948)], 17, INK)
    if spot: [cone(c, X, -1700, 90, 50, 420, (1, .95, .8), .22*spot, dx=-X*.92) for X in (-900, 900)]; cone(c, 0, -1700, 120, 70, 560, (1, .95, .8), .20*spot)
def big(c, x, p, t, col, name, face_=1, y=0, h=520, a=1.):
    """the strong ones: wider lines"""
    p['hip'] > .02 and shadow(c, x, y, h, .4); return man(c, x, y, h, alive(p, t, 1.), face_, col=col, label=name, lab_col=mixc(col, W1, .6), lsize=44, lw=.092, a=a)
def load(c, J, W_, h=Hm, s=.66):
    """plates riding on his back, side view, with straps"""
    (sx, sy), (hx, hy) = J['sh'], J['hip']; f = 1 if J['nh'][0] >= sx - 60 and True else 1; an = math.atan2(sx - hx, hy - sy); d = J.get('d', 1); c.save(); c.translate(lerp(hx, sx, .58), lerp(hy, sy, .58)); c.rotate(an); [ln(c, [(0, y), (-d*(54 + 54*len(W_)), y)], 9, INK) for y in (-34, 30)]; [plate(c, -d*(52 + 55*i), -6, w_, s=s) for i, w_ in enumerate(W_)]; c.restore()
def fly(c, t, t0, d, w, x0, y0, x1, y1, s=.66):
    """an insult leaves a mouth and lands as iron"""
    u = (t - t0)/d
    if 0 <= u < 1: v = u**1.3; plate(c, lerp(x0, x1, v), lerp(y0, y1, v) - 190*math.sin(PI*v), w, (1 - v)*7., lerp(.16, s, min(1, v*1.7)))
