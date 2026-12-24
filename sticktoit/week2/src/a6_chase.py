"""6. Stop Chasing. 26 s. FUNK UNIVERSO drop 75.05 -> 9.0"""
from sets import *
DUR = 26.; DROP = 9.; HM = 560; B = .4644
MD = [(0, 'sunset'), (1.5, 'sunset'), (3.6, 'night'), (5.2, 'night'), (5.9, 'rain'), (8.9, 'rain'), (9.4, 'night'), (12.4, 'night'), (14.2, 'dawn'), (17.4, 'dawn'), (18.8, 'day'), (99, 'day')]
# he runs right after them, falls, then turns and runs left
X = Path([(0, 0), (1.5, 880), (3.0, 1720), (4.0, 2120), (4.55, 2310), (4.9, 2370), (8.8, 2370), (9.05, 2340), (9.8, 1800), (12.0, -350), (14.5, -3100), (17., -5900), (20., -9100), (23., -12300), (26., -15500)], DUR)
EN = lambda t: K(t, [(0, 62.), (1.0, 50., lin), (2.0, 34., lin), (3.0, 18., lin), (4.5, 3., lin), (8.6, 1.), (9.0, 1.), (19.5, 100., lin)])
FC = [rgb('#ff7a59'), rgb('#4fb4ff'), rgb('#c792ff')]
lead = lambda t: K(t, [(0, 420.), (3.0, 640.), (4.6, 1150.), (5.8, 2300.)], lin)
runp = lambda q: gait(X.d(q), HM, True); tired = lambda q: P(gait(X.d(q)*1.05, HM, True, lean=.42), head=.25)
TH = (.42, 1.35, 2.3, 3.2); GIFT = (("TIME", rgb('#4fb4ff')), ("MONEY", rgb('#4fd08a')), ("LOVE", rgb('#ff5d7e')), ("SLEEP", rgb('#9b7bff')))
HERO = [(0, P(gait(0, HM, True), n=(-.12, -.30)))]
for q in TH: HERO += [(q - .22, runp if q < 2 else tired), (q - .08, P(gait(X.d(q), HM, True), n=(-.14, -.30))), (q + .04, P(gait(X.d(q), HM, True, lean=.4), n=(.36, -.08)), eout), (q + .16, P(gait(X.d(q), HM, True, lean=.4), n=(.34, .02))), (q + .36, runp if q < 2 else tired)]
HERO += [(4.05, tired), (4.35, P(THROWN, hip=.5, rot=.4)), (4.6, FLAT, ein), (5.6, FLAT), (6.1, PUSHUP), (6.7, KNEE), (7.4, P(KNEE, head=.6)), (8.0, P(KNEE, head=.1)), (8.3, FIST), (8.85, FIST), (9.08, runp, eout)]
JMP = P(hip=.82, lean=.35, n=(.28, -.08), f=(-.25, .02), nf=(.26, .74), ff=(-.34, .64), head=-.15); SM = P(hip=.44, lean=.62, n=(.20, .06), f=(.16, .10), nf=(.22, 0.), ff=(-.34, .04), head=.05)
for q, pp in ((11.4, SM), (13.3, JMP), (15.1, SM)): HERO += [(q - (.3 if pp is JMP else .22), runp), (q - .05, pp), (q + .07, pp), (q + .32, runp)]
HERO += [(99, runp)]
face = lambda t: 1 if t < 8.95 else -1
CAM = smooth([(0, (230, -270, 1.12)), (1.5, (1160, -275, 1.08)), (3.0, (2010, -275, 1.06)), (4.2, (2420, -260, 1.12)), (4.8, (2470, -210, 1.32)), (6.4, (2440, -200, 1.40)), (8.7, (2400, -215, 1.62)), (9.05, (2340, -215, 1.60)), (9.8, (1660, -280, 1.20)), (12., (-520, -285, 1.24)), (14.5, (-3260, -285, 1.22)), (17., (-5980, -290, 1.12)), (18.6, (-7450, -290, 1.04)), (20., (-8860, -290, 1.02)), (23., (-12060, -290, 1.04)), (26, (-15240, -290, 1.10))])
SH = shaker([(4.6, 28), (9, 26), (11.4, 28), (15.1, 28)])
def gift(c, x, y, rot, i, s=1., a=1.):
    n, col = GIFT[i % 4]; c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); a < 1 and c.push_group(); box(c, -52, -44, 104, 88, col, 8, INK, 7); box(c, -10, -44, 20, 88, (1, 1, 1, .85)); box(c, -60, -56, 120, 28, mixc(col, (1, 1, 1, 1), .25), 6, INK, 6); text(c, n, 0, 24, 34, font="Anton", sp=1, out=.14)
    if a < 1: c.pop_group_to_source(); c.paint_with_alpha(a)
    c.restore()
def wall(c, x, t, tb, s_, col):
    if t < tb:
        for r_ in range(8):
            for k in range(3): box(c, x + (k*62) - (31 if r_ % 2 else 0) - 90, -78*(r_+1) + 30, 60, 76, mixc(col, mixc(col, (0, 0, 0, 1), .3), ((r_*5+k*3) % 7)/7), 5, INK, 5)
        text(c, s_, x, -640, 58, mixc(col, (1, 1, 1, 1), .55), font="Anton", sp=4)
def draw(c, t):
    m, n, u = modes(t, MD); cx, cy, z = CAM(t); cam = Cam(cx, cy, z, *SH(t)); city(c, cam, m, n, u); c.save(); cam.apply(c); lamps(c, Cam(cx, cy, z), n if u > .5 else m)
    x = X(t); f = face(t)
    if t < 6.2:                                             # THEM, never looking back
        for i in range(3):
            fx = x*0 + X(min(t, 4.0)) + (max(0, t-4.0)*650) + lead(t) - 420 + 420 + i*165 - 100; d = fx; look = .0
            shadow(c, fx, -6, 540); man(c, fx, -6, 520 + 20*(i % 2), P(gait(d*1.0 + i*170, 540, True), head=-.05), 1, col=FC[i], label="THEM" if i == 1 else None)
        for i, q in enumerate(TH):                          # gifts miss and fall
            if t > q:
                d = t - q; x0, y0 = X(q) + 120, -430; vx = X(q + .05)*0 + 1050; px = x0 + vx*min(d, .72); py = y0 - 330*d + 1150*d*d if d < .72 else 24
                gift(c, px, min(py, 24), d*5 if d < .72 else .35*(-1)**i + 3.6 - 3.6, i); dust(c, px, 40, t, q + .72, n=8, seed=i, R=80)
    WX = [(X(11.4) - 130, 11.4, "THEIR OPINION", rgb('#8a5bd6')), (X(15.1) - 130, 15.1, "THE PAST", rgb('#c0504f'))]
    for w in WX: t > 8.9 and abs(w[0] - cx) < 1400 and wall(c, w[0], t, w[1], w[2], w[3])
    BX = X(13.3)
    if t > 8.9 and abs(BX - cx) < 1400: [box(c, BX + dx - 9, -160, 18, 190, rgb('#c9ccd6'), 4, INK, 5) for dx in (-90, 90)]; box(c, BX - 150, -200, 300, 92, rgb('#ff9d3b'), 10, INK, 8); text(c, "LONELY?", BX, -134, 54, INK, font="Anton", sp=4, out=0)
    # phone in the rain
    p = seq(t, HERO)
    if 5.0 < t < 8.4: box(c, 2560, 0, 84, 44, INK, 9); box(c, 2566, 6, 72, 32, rgb('#9fd0ff'), 5); a = back(seg(t, 5.2, 5.4))*(1 - seg(t, 8.0, 8.2)); a > .02 and (c.save(), c.translate(2640, -90), c.scale(a, a), box(c, -115, -52, 230, 84, (1, 1, 1, 1), 30, INK, 7), text(c, "SEEN", 0, 8, 50, rgb('#c02840'), out=0), c.restore())
    # now they run after him
    if t > 16.4:
        for i in range(3):
            gap = K(t, [(16.4, 1500.), (18.6, 560.), (20.2, 430.), (21.4, 400.), (26., 640. if i else 640.)]) + i*170; 
            if i == 0 and t > 20.2: gap = K(t, [(20.2, 430.), (22.4, 215.), (26., 205.)])
            fx = x + gap; shadow(c, fx, -6 if i else 30, 540); lab = "THEM" if i == 1 else ("REAL ONE" if i == 0 and t > 21.8 else None)
            pp = gait(X.d(t) + i*190, 540, True); 
            if i and t > 18: pp = P(pp, n=(.32, -.02 + .03*math.sin(t*9 + i)))
            J = man(c, fx, -6 if i else 30, 520 + 20*(i % 2), pp, -1, col=FC[i], label=lab, lab_col=rgb('#ffd9a0') if i == 0 else None)
            if i and t > 18: gift(c, J['nh'][0] - 40, J['nh'][1] - 40, -.1, i, .8)
    hh = HM*(1 + .07*ease(seg(t, 9, 19)))
    shadow(c, x, 34, hh, .5 if p['hip'] < .6 else .25)
    if t > 9.1:
        for k, a_ in ((.09, .10), (.045, .18)): man(c, X(t-k), 34, hh, seq(t-k, HERO), f, a=a_, outline=False)
    if 8.9 <= t < 9.1: f = -1 if t > 9.0 else 1
    J = man(c, x, 34, hh, p, f, label="YOU" if not 4.3 < t < 5.7 else None)
    for i, q in enumerate(TH):
        if q - .3 < t <= q: gift(c, J['nh'][0] + 6, J['nh'][1] - 44, .1, i)
        if i == 0 and t <= q: gift(c, J['nh'][0] + 6, J['nh'][1] - 44, .1, 0) if t <= q - .3 else None
    dust(c, 2420, 30, t, 4.6, n=18, seed=5, R=170)
    for w in WX: burst(c, w[0] - 230 - 700*(t - w[1]), -340, t, w[1], mixc(w[3], (1, 1, 1, 1), .5), 420, seed=3); [debris(c, w[0] - 160 + dx_, yy_, t, w[1], n=9, seed=40 + k_, col=w[3], v=1050, size=66, ground=60, dirx=-.9) for k_, (dx_, yy_) in enumerate(((-60, -110), (60, -230), (-50, -350), (60, -470), (-50, -590), (50, -710)))]
    for k in range(66):
        tt = 9.05 + k*.25; tt < t and t - tt < .5 and dust(c, X(tt) + 40, 34, t, tt, n=5, seed=k, R=60, life=.45, col=(.7, .72, .85, 1))
    c.restore()
    rn = (1 if m == n == 'rain' else u if n == 'rain' else 1-u if m == 'rain' else 0); rn > 0 and rain(c, t, .7*rn, n=190, slant=.12)
    if t > 9: speedlines(c, 100 - t, .26*(1 - seg(t, 17, 19)), seed=3, col=(.8, .88, 1, 1))
    e = EN(t); counter(c, f"{e:.0f}%", "YOUR ENERGY", col=mixc(rgb('#ff4d62'), rgb('#7df0a6'), clamp(e/90)), pct=e/100, barcol=mixc(rgb('#ff4d62'), rgb('#7df0a6'), clamp(e/90)), scale=1 + .10*max(0, 1 - ((t - 9) % B)/.16)*(9 <= t < 19.5))
    flash(c, t, DROP)
EV = [(q, 'whoosh', .8) for q in TH] + [(q + .72, 'thud', .7) for q in TH] + [(q + .72, 'no', .5) for q in TH] + [(4.6, 'impact', .9), (4.62, 'thud', 1), (5.2, 'no', .9), (7.4, 'riser', .9), (9, 'impact', 1), (11.4, 'impact', 1), (11.42, 'clank', .7), (13.1, 'whoosh', .9), (15.1, 'impact', 1), (15.12, 'clank', .7), (21.8, 'ding', .8)] + [(.1 + i*.26, 'step', .4) for i in range(16)] + [(9.1 + i*.25, 'step', .4) for i in range(66)]
TT = [0, .3, .5, .9, 1.4, 2.35, 3.2, 3.9, 4.4, 4.8, 5.5, 6.8, 8.0, 8.8, 9.05, 9.5, 10.6, 11.35, 11.55, 13.3, 14.2, 15.2, 16.8, 18.2, 19.6, 21.0, 22.2, 23.4, 24.6, 25.9]
ED.HITS = [4.6, 11.4, 15.1]; ED.BEAT = .4644; ED.DROP = 9.0; ED.END = 26; ED.FG = foreground('grass', CAM); ED.SPEED = speedof(CAM)
if __name__ == "__main__":
    if sys.argv[1] == 'sheet': sheet(draw, TT, '/tmp/a.jpg')
    else: render(draw, DUR, 'out/a6_v.mp4'); mux('out/a6_v.mp4', EV, "a7f71fd9-Irokz_-_FUNK_UNIVERSO.mp3", 75.05 - DROP, DUR, 'out/6 - Stop Chasing.mp4'); print('ok')
