"""2. Nobody Is Coming. Climb. 28 s, track FUNK DE BELEZA drop 54.43 -> 9.0"""
from sets import *
DUR = 28.; DROP = 9.; B = 60/106.; HM = 560; PX = 105.   # px per metre
BOT = 0.; TOP = -30*PX; WX = 330                             # wall x (right), shaft -330..330
DEP = smooth([(0, -.6), (.12, 1.2), (.9, 28.5), (1.0, 30), (4.35, 30), (4.7, 29.5), (6.1, 27.2), (6.5, 27.4), (7.3, 28.2), (7.6, 28.1), (8.7, 27.6), (9.05, 27.2), (11.2, 20.5), (13.6, 12.6), (14.0, 12.4), (14.75, 17.6), (15.0, 17.8), (15.5, 17.7), (16.0, 16.8), (18.0, 8.4), (19.7, 1.3), (20.1, 1.0), (28, 1.0)])
hy = lambda t: TOP + DEP(t)*PX if t < 20.1 else TOP
T_ = np.arange(0, 21, 1/240.); V_ = np.array([DEP(t)*PX for t in T_]); D_ = np.concatenate([[0], np.cumsum(np.maximum(0, -np.diff(V_)))]); climbed = lambda t: float(np.interp(t, T_, D_))
def climb(t):
    D = .80*HM; ph = climbed(t)/D
    def hold(p, up, S):                    # planted while the body rises
        p %= 1.
        if p < .5: return up + S*(p/.5)
        u = ease((p-.5)/.5); return up + S*(1-u)
    S = .40; ha, hb = hold(ph, -.32, S), hold(ph+.5, -.32, S); fa, fb = hold(ph+.5, -.36, S), hold(ph, -.36, S)
    r = lambda p: .20 - .07*math.sin(PI*clamp(((p % 1)-.5)/.5)) if (p % 1) > .5 else .20
    return P(hip=.46, lean=.04 + .10*math.sin(2*PI*ph), n=(r(ph), ha), f=(r(ph+.5), hb), nf=(r(ph+.5)-.0, -fa), ff=(r(ph), -fb), head=-.35)
FALL = lambda t: P(hip=.6, lean=-.3, n=(.12 + .1*math.sin(t*30), -.3), f=(-.2, -.28 + .08*math.sin(t*26)), nf=(.25, .5 + .08*math.sin(t*24)), ff=(-.1, .3), rot=-.5 - 1.1*t)
CALL = P(UP, n=(.20, -.02), head=.12); THROW = P(UP, lean=.35, n=(.34, -.05)); HANG = P(hip=.46, lean=-.05, n=(.10, -.36), f=(-.05, .30), nf=(.02, .0), ff=(-.08, .02), head=-.3)
SLIDE = P(hip=.46, lean=-.25, n=(.10, -.34), f=(-.15, -.25), nf=(.1, .15), ff=(-.12, .05), head=-.3)
HERO = [(0, FALL), (.92, FALL), (1.0, FLAT, ein), (1.45, FLAT), (1.85, KNEE), (2.15, CALL), (3.85, CALL), (4.0, P(WIND, n=(-.2, -.2))), (4.1, THROW, eout), (4.25, THROW), (4.55, climb), (6.2, climb), (6.4, SLIDE), (7.25, SLIDE), (7.4, P(SLIDE, ff=(-.05, -.12), nf=(.2, .1))), (7.7, climb), (13.5, climb), (13.75, SLIDE), (14.75, SLIDE), (14.95, HANG), (15.5, HANG), (15.8, climb), (19.7, climb), (20.05, P(hip=.10, lean=.9, n=(.2, .06), f=(.22, .08), nf=(-.1, -.35), ff=(-.12, -.3), head=-.5)), (20.5, PUSHUP), (20.9, KNEE), (21.4, UP), (21.6, lambda t: gait(SX.d(t), HM)), (23.2, lambda t: gait(SX.d(t), HM)), (23.5, P(UP, n=(-.2, -.1), lean=-.05)), (23.75, P(THROW, n=(.33, .16))), (24.3, P(hip=.40, lean=.30, n=(.30, .16), f=(.24, .20), nf=(.2, 0), ff=(-.2, 0)))]
PULL = lambda t: P(hip=.39, lean=.10 - .28*abs(math.sin((t-24.3)*3.4)), n=(.30 - .22*abs(math.sin((t-24.3)*3.4)), .12), f=(.26 - .18*abs(math.cos((t-24.3)*3.4)), .16), nf=(.22, 0), ff=(-.18, 0), head=.12)
HERO += [(24.5, PULL), (28.5, PULL)]
SX = Path([(0, 40), (20.0, 215), (20.5, 330), (21.4, 470), (21.8, 520), (23.2, 1010), (28, 1010)], DUR)
hx = lambda t: K(t, [(0, 60.), (.9, -60.), (4.2, -60.), (4.55, 218.), (20.0, 218.)]) if t < 20.0 else SX(t)
CAM = smooth([(0, (60, -240, 1.10)), (.45, (0, -240, 1.02)), (1.0, (0, -250, 1.22)), (2.1, (-20, -355, 1.36)), (3.9, (0, -355, 1.38)), (4.8, (40, -290, 1.2)), (6.4, (60, -335, 1.26)), (7.4, (60, -370, 1.32)), (8.7, (80, -400, 1.42)), (9.6, (40, -330, 1.12)), (13.4, (30, -340, 1.08)), (14.6, (50, -250, 1.12)), (15.2, (70, -300, 1.38)), (16.2, (40, -330, 1.12)), (19.4, (60, -330, 1.06)), (20.6, (240, -250, 1.14)), (21.8, (500, -260, 1.2)), (23.6, (1130, -240, 1.14)), (28., (1190, -200, 1.2))])
SH = shaker([(1.0, 34), (4.32, 16), (7.32, 18), (9.0, 24), (11.6, 26), (13.65, 20), (14.9, 26)])
N = 3500
def _dirt(w, h, c0, c1, seed, dens):
    s, c = surf(w, h); vgrad(c, 0, 0, w, h, [(0, c0), (.35, mixc(c0, c1, .55)), (1, c1)]); r = random.Random(seed)
    for i in range(dens):
        x, y, q = r.uniform(0, w), r.uniform(0, h), r.uniform(14, 60); k = r.choice((-.05, -.03, .04, .06)); pts = [(x + q*r.uniform(.6, 1)*math.cos(a), y + q*.6*r.uniform(.7, 1)*math.sin(a)) for a in (0, 1, 2, 3.1, 4.2, 5.2)]
        poly(c, pts, (1, 1, 1, k) if k > 0 else (0, 0, 0, -k*3))
    for y in range(120, h, 260): c.set_source_rgba(0, 0, 0, .13); c.set_line_width(14); c.move_to(0, y); c.curve_to(w*.3, y + r.uniform(-40, 40), w*.6, y + r.uniform(-40, 40), w, y); c.stroke()
    return s
BACK = _dirt(1300, N + 300, rgb('#6b4a45'), rgb('#1a1626'), 3, 420); SIDE = _dirt(900, N + 900, rgb('#8a5a48'), rgb('#241a2c'), 5, 420)
SKYM = sky_img([(0, rgb('#24305e')), (.45, rgb('#8d5f8c')), (.66, rgb('#f0a07a')), (.8, rgb('#ffd9a0'))], stars=40, sun=(780, 980, 110, rgb('#ffe0a8')), clouds=8, ccol=(1, .85, .8, .07))
CC = [rgb('#4fb4ff'), rgb('#ffd54f'), rgb('#ff7a59'), rgb('#6fd39a'), rgb('#c792ff')]
def pit(c, x0, x1, ybot):
    y0 = TOP; c.save(); c.rectangle(x0 - 40, y0, x1 - x0 + 80, ybot - y0 + 60); c.clip(); c.translate((x0 + x1)/2 - 650, y0); c.set_source_surface(BACK, 0, 0); c.paint(); c.restore()
def crowd(c, t, xs, face, k0=0):
    for i, x in enumerate(xs):
        bob = .015*math.sin(t*6 + i*1.9); p = P(hip=.45, lean=.14 + bob, n=(.27, -.03 + bob), f=(.22, .06), nf=(.06, 0), ff=(-.07, 0), head=.18)
        shadow(c, x, TOP, 520); J = man(c, x, TOP + 4, 520 + 14*(i % 3), p, face, col=CC[(i + k0) % 5])
        px, py = J['nh']; box(c, px - 12 + 8*face, py - 46, 26, 54, INK, 6); box(c, px - 7 + 8*face, py - 40, 16, 42, (.75, .88, 1, 1), 3)
        if (t*1.7 + i*.37) % 1 < .08: burst(c, px + 12*face, py - 30, .02, 0, (1, 1, 1, 1), 90, n=8)
def rock(c, x, y, r_, rot, s):
    c.save(); c.translate(x, y); c.rotate(rot); r = random.Random(4); pts = [(r_*r.uniform(.8, 1.08)*math.cos(a), r_*r.uniform(.8, 1.05)*math.sin(a)) for a in np.arange(0, 6.2, .7)]
    c.move_to(*pts[0]); [c.line_to(*q) for q in pts[1:]]; c.close_path(); c.set_source_rgba(*rgb('#8b7f8f')); c.fill_preserve(); c.set_source_rgba(*INK); c.set_line_width(9); c.stroke(); poly(c, [(q[0]*.55 - 12, q[1]*.55 - 16) for q in pts], (1, 1, 1, .10)); c.restore(); text(c, s, x, y + 14, 40, font="Anton", sp=3)
HOLDS = random.Random(9)
def draw(c, t):
    cx, cy, z = CAM(t); s = SH(t); y = hy(t); foll = y if t < 20 else TOP; cam = Cam(cx, foll + cy + 330 - 0, z, *s); cam.y = foll + cy + 330
    c.set_source_surface(SKYM, 0, clamp((TOP - foll)*.05, -200, 0)); c.paint(); c.save(); cam.apply(c)
    vis = lambda yy: abs((yy - cam.y)) < 1700
    pit(c, -330, 330, BOT); 
    g = cairo.LinearGradient(0, TOP, 0, TOP + 1500); g.add_color_stop_rgba(0, 1, .85, .6, .30); g.add_color_stop_rgba(1, 1, .85, .6, 0); c.set_source(g); c.move_to(-330, TOP); c.line_to(330, TOP); c.line_to(200, TOP + 1500); c.line_to(-330, TOP + 1500); c.close_path(); c.fill()
    pit(c, 1190, 1560, TOP + 1500)
    def solid(x0, w_, y0=TOP): c.save(); c.rectangle(x0, y0, w_, N + 1400); c.clip(); c.translate(x0, y0); 
    for x0, w_ in ((-1230, 900), (330, 860), (1560, 900)):
        solid(x0, w_); c.set_source_surface(SIDE, 0, 0); c.paint(); c.restore(); c.set_source_rgba(*INK); c.set_line_width(9)
        c.move_to(x0 if x0 > 0 else x0 + w_, TOP); c.line_to(x0 if x0 > 0 else x0 + w_, BOT); c.stroke(); box(c, x0, TOP - 8, w_, 34, rgb('#6f8f55'), 10, INK, 6)
        if x0 == 330: c.set_source_rgba(*INK); c.set_line_width(9); c.move_to(1190, TOP); c.line_to(1190, TOP + 1500); c.stroke()
    r = random.Random(9)
    for i in range(46):                                     # holds on the wall
        yy = TOP + 140 + i*70; w_ = r.uniform(34, 62)
        if yy < -30 and vis(yy) and not (t > 13.6 and abs(yy - (TOP + 12*PX - 260)) < 60): box(c, 330 - w_*.75, yy, w_, 26, rgb('#a27a68') if i % 2 else rgb('#8c6a62'), 9, INK, 5)
    for d in range(5, 30, 5):
        if vis(TOP + d*PX): text(c, f"-{d} M", -262, TOP + d*PX, 44, (1, 1, 1, .5), font="Anton", out=0)
    if vis(TOP):
        crowd(c, t, (-560, -430), 1); [crowd(c, t + i, (xc,), -1 if hx(t) < xc + 30 or t < 20 else 1, i + 2) for i, xc in enumerate((560, 700, 850))]
    # FEAR drags him by the foot
    if 5.3 < t < 8.3:
        up = K(t, [(5.3, 500.), (6.25, 0.), (7.32, 0.), (7.9, 700., ein)]); fy = hy(t) + 725 + up
        J = foe(c, 60, fy, 760, P(hip=.44, lean=.10, n=(.18, -.35), f=(.12, -.33), nf=(.06, 0), ff=(-.06, 0), head=-.25), name="FEAR", col=rgb('#a3283f'), lab=rgb('#ff9aa8')) if t < 7.9 else None
    c.save(); c.rectangle(-1230, BOT, 1560 + 1000, 1500); c.clip(); c.translate(-1230, BOT - 1000); c.set_source_surface(SIDE, 0, 0); c.set_source_rgba(*rgb('#241a2c')); c.paint(); c.restore(); box(c, -330, BOT - 4, 660, 26, rgb('#3a2c40'), 8, INK, 6)
    # rock
    if 10.3 < t < 11.6: q = seg(t, 10.3, 11.6); yy = lerp(hy(11.6) - 2300, hy(11.6) - 640, q*q*.4 + q*.6); rock(c, 200, yy, 100, t*5, "TOO HARD")
    P0 = seq(t, HERO); x = hx(t); fc = 1
    if t < 1.2: P0 = P0
    if t >= 1.0 and t < 4.3 or t > 20.3: shadow(c, x, y + 4, HM)
    if 10.95 < t < 11.95: P0 = blend(P0, P(P0, f=(-.02, -.37), lean=-.12), seg(t, 11.3, 11.5)*(1-seg(t, 11.7, 11.95)))
    if t > 21.0:
        vy = K(t, [(24.6, 760.), (27.5, -110.)]); hang = P(hip=.46, lean=.0, n=(.04, -.36), f=(-.04, -.34), nf=(.05, .05), ff=(-.07, .02), head=-.35); wait = P(UP, n=(.12, -.34), f=(-.12, -.32 + .05*math.sin(t*9)), head=-.4)
        man(c, 1350, TOP + vy + 560, 530, seq(t, [(24.2, wait), (24.55, hang)]), -1, col=rgb('#ff9d3b'), label="HELP" if t < 24.4 else None, lab_col=rgb('#ffd3a0'))
    J = man(c, x, y + 4, HM, P0, fc, label="YOU")
    if 23.75 <= t:                                          # rope to the next one
        gx, gy = J['nh']
        vy = K(t, [(23.75, 760.), (24.6, 760.), (27.5, -110.)]) + 0; ln = eout(seg(t, 23.75, 24.3)); ey = TOP + vy + 15; c.set_source_rgba(*INK); c.set_line_width(17); c.set_line_cap(cairo.LINE_CAP_ROUND)
        for wd, cl in ((17, INK), (10, rgb('#e0b070'))): c.set_source_rgba(*cl); c.set_line_width(wd); c.move_to(gx, gy); c.curve_to(gx + 90, gy - 20, 1330, min(TOP - 60, ey - 80), 1350, min(TOP + 10, ey)); c.line_to(1350, lerp(TOP + 10, ey, ln) if ey > TOP + 10 else ey); c.stroke()
    # phone calls
    if 2.1 < t < 4.1: px, py = J['nh']; box(c, px - 6, py - 58, 40, 76, INK, 8); box(c, px, py - 51, 28, 62, rgb('#9fd0ff'), 4)
    if 4.1 <= t < 4.32: q = seg(t, 4.1, 4.32); box(c, lerp(140, 300, q), y - 420 - 40*q, 34, 66, INK, 8)
    debris(c, 300, y - 440, t, 4.32, n=12, seed=2, col=(.6, .8, 1, 1), v=420, size=26, ground=0, dirx=-.5)
    for i, (t0, s_) in enumerate(((2.45, "HELP ME!"), (2.85, "SEEN"), (3.2, "BUSY"), (3.55, "LATER"))):
        a = back(seg(t, t0, t0 + .18))*(1 - seg(t, 4.05, 4.2))
        if a > .02:
            me = i == 0; bx, by = (-235, y - 530 + i*88); w_ = 215 if me else 180
            c.save(); c.translate(bx, by); c.scale(a, a); box(c, -w_/2, -40, w_, 70, rgb('#2f80ff') if me else rgb('#e9ebf2'), 26, INK, 6); text(c, s_, 0, 8, 36, (1, 1, 1, 1) if me else rgb('#c02840'), sp=1, out=0); c.restore()
    dust(c, x, y, t, 1.0, n=18, seed=2, R=190, col=(.6, .48, .45, 1)); [dust(c, 60 + k*30, -10, t, 5.45 + k*.12, n=8, seed=k, R=110, col=(.5, .38, .42, 1)) for k in range(-2, 3)]; burst(c, 70, hy(7.32) + 20, t, 7.32, rgb('#ff9aa8'), 260, seed=4)
    burst(c, 200, hy(11.6) - 640, t, 11.6, rgb('#e8dcef'), 360, seed=6); debris(c, 200, hy(11.6) - 660, t, 11.6, n=26, seed=7, col=(.6, .55, .62, 1), v=760, size=52, dirx=-.1)
    debris(c, 300, hy(13.65) - 500, t, 13.65, n=12, seed=9, col=(.64, .48, .4, 1), v=380, size=30, dirx=-.5)
    if 13.8 < t < 15: 
        for k in range(6): dust(c, 305, hy(13.9 + k*.15) - 380, t, 13.9 + k*.15, n=6, seed=k, R=70, life=.6, col=(.8, .65, .55, 1))
    c.restore()
    d = 0 if t > 20.1 else max(0, DEP(t)); dark = clamp((d - 12)/30)*.16
    if dark: c.set_source_rgba(.02, .01, .06, dark); c.paint()
    if t < .95: speed = .5*(1 - seg(t, .8, .95)); r = random.Random(1); [(c.set_source_rgba(1, 1, 1, speed*r.uniform(.2, .9)), c.set_line_width(r.uniform(2, 6)), c.move_to((X_ := r.uniform(60, 1020)), (Y_ := 2300 - ((t*5200 + r.uniform(0, 2600)) % 2700))), c.line_to(X_, Y_ + 260), c.stroke()) for _ in range(22)]
    counter(c, f"{-round(d):d} M" if round(d) else "0 M", "TO THE TOP" if t > 1 else "DOWN", col=mixc(rgb('#ff6b78'), rgb('#ffcf5c'), 1 - clamp(d/30)), pct=1 - d/30 if t > .9 else 1 - d/30)
    flash(c, t, DROP)
EV = [(0, 'whoosh', 1), (.4, 'whoosh', .7), (1.0, 'impact', 1), (1.02, 'thud', 1), (2.45, 'pop', 1), (2.85, 'no', .8), (3.2, 'no', .8), (3.55, 'no', .9), (4.05, 'whoosh', .8), (4.32, 'clank', .9), (6.3, 'thud', .8), (6.4, 'whoosh', .5), (7.32, 'impact', .9), (7.5, 'riser', .8), (9, 'impact', 1), (11.6, 'impact', 1), (11.62, 'clank', .7), (13.65, 'clank', .9), (13.8, 'whoosh', .8), (14.9, 'thud', 1), (20.05, 'thud', .7), (23.7, 'whoosh', .8)] + [(9.1 + i*.29, 'step', .7) for i in range(16)] + [(16 + i*.27, 'step', .7) for i in range(14)] + [(20.8 + i*.37, 'click', .5) for i in range(7)]
ED.HITS = [1.0, 7.32, 11.6, 14.9]; ED.BEAT = 60/106.; ED.DROP = 9.0; ED.END = 20.0; ED.FG = None; ED.SPEED = lambda t: abs(hy(t + .008) - hy(t - .008))/.016 if t < 20.05 else 0
if __name__ == "__main__":
    if sys.argv[1] == 'sheet': sheet(draw, [0, .15, .6, 1.05, 1.6, 2.6, 3.7, 4.2, 4.6, 5.7, 6.6, 7.35, 8.6, 9.3, 10.6, 11.4, 11.7, 13.2, 13.8, 14.6, 15.1, 17, 19.2, 20.1, 20.7, 22, 23.8, 24.6, 26, 27.8], '/tmp/a.jpg')
    else: render(draw, DUR, 'out/a2_v.mp4'); mux('out/a2_v.mp4', EV, "816f267a-FUNK_DE_BELEZA_SLOWED.mp3", 54.43 - DROP, DUR, 'out/2 - Nobody Is Coming.mp4'); print('ok')
