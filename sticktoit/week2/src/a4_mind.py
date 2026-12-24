"""4. Your Mind Fights Dirty. 28 s. EMPIRE drop 45.4 -> 9.0"""
from sets import *
DUR = 28.; DROP = 9.; HM = 560
SHC = rgb('#1b1030'); EYE = rgb('#ff3b52')
X = Path([(0, 330), (1.2, 330), (1.45, 420), (2.6, 430), (3.05, 520), (4.0, 560), (4.9, 700), (6.3, 730), (6.6, 730), (7.7, 330), (8.8, 320), (9.02, 330), (9.35, 400), (10.0, 520), (11.0, 1700), (12.6, 3400), (14.4, 5000), (14.9, 5140), (16.1, 5330), (16.6, 5560), (18.2, 7300), (19.6, 8420), (20.4, 8640), (21.9, 8660), (22.5, 8820), (24.2, 8820), (24.6, 8860), (25.3, 9080), (26.4, 9330), (28, 9400)], DUR)
DM = lambda t: K(t, [(0, 20.), (1.5, 20.), (6.4, 18., lin), (7.7, 22.), (9.2, 22.), (16., 12., lin), (20.4, 1., lin), (24.4, 1.), (26.4, 0.)])
SZ = lambda t: K(t, [(0, 1060.), (9.3, 1080.), (9.45, 940., eout), (14.9, 940.), (15.0, 760., eout), (15.4, 760.), (15.5, 580., eout), (15.9, 580.), (16.0, 400., eout), (20.6, 380.), (21.4, 380.)])
CHOKE = lambda t: P(hip=.95, lean=-.12, n=(.05, -.05), f=(.02, -.03), nf=(.10 + .08*math.sin(t*19), .30), ff=(-.10 - .08*math.sin(t*19 + 1), .34), head=-.35)
SMASH = P(hip=.44, lean=.55, n=(.34, -.10), f=(-.10, .10), nf=(.22, 0.), ff=(-.34, .04), head=0.); UPC = P(hip=.47, lean=.05, n=(.16, -.34), f=(-.12, .16), nf=(.14, 0), ff=(-.20, .02), head=-.3); KICK = P(hip=.47, lean=-.30, n=(.10, .10), f=(-.22, .06), nf=(.42, .52), ff=(-.02, 0), head=.1)
walk = lambda q: gait(X.d(q), HM); run = lambda q: gait(X.d(q), HM, True); low = lambda q: P(gait(X.d(q), HM, lean=.55), head=.2)
DRAG = P(hip=.12, lean=1.35, n=(.34, -.02), f=(.33, .10), nf=(-.44, .10), ff=(-.30, .03), head=-.5)
HERO = [(0, CHOKE), (1.15, CHOKE), (1.3, P(FLAT, hip=.4), ein), (1.42, FLAT, ein), (1.85, FLAT), (2.3, PUSHUP), (2.7, UP), (2.8, low), (3.0, low), (3.12, P(KNEE, lean=.7, head=.3), eout), (3.7, P(KNEE, lean=.6)), (4.0, low), (4.95, low), (5.07, P(PUSHUP, hip=.2), eout), (5.8, PUSHUP), (6.2, P(KNEE, head=0)), (6.5, KNEE), (6.65, DRAG, ein), (7.75, DRAG), (8.2, PUSHUP), (8.5, FIST), (8.85, FIST), (9.0, P(UPC, n=(-.1, .2), hip=.38)), (9.12, UPC, eout), (9.6, UPC), (9.85, run), (10.8, run), (10.95, WIND), (11.05, SMASH, eout), (11.2, SMASH), (11.4, run), (12.35, run), (12.6, KICK, eout), (12.72, KICK), (12.95, run), (14.6, run), (14.8, WIND), (14.9, PUNCH, eout), (15.1, PUNCH), (15.28, P(WIND, n=(.1, .2))), (15.4, UPC, eout), (15.6, UPC), (15.78, WIND), (15.9, KICK, eout), (16.15, KICK), (16.4, run), (20.1, run), (20.4, UP), (20.75, P(UP, head=-.1)), (21.6, UP), (21.75, walk), (22.5, walk), (22.75, HAND), (23.9, HAND), (24.2, UP), (24.45, P(HAND, n=(.30, .14))), (24.7, walk), (28.5, walk)]
CAM = smooth([(0, (260, -400, 1.10)), (1.2, (270, -390, 1.08)), (1.6, (330, -320, 1.10)), (3.1, (400, -310, 1.08)), (5.0, (500, -300, 1.06)), (6.6, (560, -310, 1.06)), (7.8, (330, -330, 1.04)), (8.8, (110, -310, 1.12)), (9.3, (120, -330, 1.12)), (9.95, (540, -330, 1.08)), (11., (1860, -290, 1.20)), (12.6, (3560, -290, 1.20)), (14.4, (5160, -330, 1.10)), (16., (5420, -300, 1.22)), (16.8, (5900, -280, 1.18)), (18.2, (7450, -280, 1.18)), (19.8, (8600, -280, 1.16)), (21.2, (8640, -230, 1.34)), (22.8, (8980, -270, 1.16)), (24.4, (9020, -270, 1.18)), (26.4, (9330, -290, 1.26)), (28, (9430, -300, 1.42))])
HITS = [(9.1, 1.), (14.9, .9), (15.4, .9), (15.9, 1.)]
SH = shaker([(1.42, 36), (3.08, 30), (5.03, 32), (6.6, 14), (9.08, 34), (11.05, 26), (12.6, 26), (14.9, 26), (15.4, 28), (15.9, 34)])
FXD = 9500                                                  # the door
def hall(c, cam, warm):
    z = cam.z; x0 = cam.x - 800/z; ww = 1600/z; k0 = math.floor(x0/620)
    c.save(); cam.apply(c); vgrad(c, x0, -2600, ww, 2600, [(0, rgb('#141a33')), (.5, rgb('#27305a')), (1, rgb('#39457a'))]); 
    c.restore()
    c.save(); cam.apply(c); k = k0
    c.new_path()
    while k*620 < x0 + ww: c.rectangle(k*620 + 120, -900, 380, 620); k += 1
    c.clip(); c.identity_matrix() if False else None; c.restore()
    k = k0
    while k*620 < x0 + ww:                                   # windows with a skyline moving behind them
        wx = k*620 + 120; c.save(); cam.apply(c); c.rectangle(wx, -900, 380, 620); c.clip(); vgrad(c, wx, -900, 380, 620, [(0, rgb('#24336e')), (.6, rgb('#8a78b4')), (1, rgb('#f0ae92'))])
        sh_ = (cam.x*.55) ; img = S('sunset')['mid']; o = ((wx - sh_) % 2400); c.translate(wx - o, -900); c.scale(1, 1); c.set_source_surface(img, 0, 60); c.get_source().set_extend(cairo.EXTEND_REPEAT); c.paint_with_alpha(.85); c.restore(); k += 1
    c.save(); cam.apply(c); k = k0
    while k*620 < x0 + ww:
        wx = k*620 + 120; c.set_source_rgba(*rgb('#121730')); c.set_line_width(16); c.rectangle(wx, -900, 380, 620); c.stroke(); c.set_line_width(8); c.move_to(wx + 190, -900); c.line_to(wx + 190, -280); c.move_to(wx, -640); c.line_to(wx + 380, -640); c.stroke()
        box(c, wx + 420, -1500, 160, 22, (1, .96, .82, 1), 8); g = cairo.LinearGradient(0, -1480, 0, 0); g.add_color_stop_rgba(0, 1, .93, .75, .16); g.add_color_stop_rgba(1, 1, .93, .75, .0); c.set_source(g); c.move_to(wx + 420, -1478); c.line_to(wx + 580, -1478); c.line_to(wx + 760, 0); c.line_to(wx + 240, 0); c.close_path(); c.fill()
        poly(c, [(wx - 40, 0), (wx + 340, 0), (wx + 200, 260), (wx - 260, 260)], (1, .75, .6, .07)); k += 1
    vgrad(c, x0, -34, ww, 40, [(0, rgb('#151b38')), (1, rgb('#0e1228'))]); vgrad(c, x0, 6, ww, 1400, [(0, rgb('#3c4676')), (.25, rgb('#222a52')), (1, rgb('#0d1024'))])
    k = math.floor(x0/310)
    while k*310 < x0 + ww: c.set_source_rgba(1, 1, 1, .05); c.set_line_width(4); c.move_to(k*310, 6); c.line_to(k*310 - (k*310 - cam.x)*-.35, 700); c.stroke(); k += 1
    c.restore()
def slab(c, x, y, s, rot=0., sc=1.):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(sc, sc); c.select_font_face("Anton"); c.set_font_size(76); w = sum(c.text_extents(q)[4] + 4 for q in s) + 60; box(c, -w/2, -62, w, 124, rgb('#2a1838'), 14, INK, 9); box(c, -w/2 + 9, -53, w - 18, 14, (1, 1, 1, .08), 6); text(c, s, 0, 28, 76, rgb('#ff5a6c'), font="Anton", sp=4, out=0); c.restore()
def mind(c, x, y, h, pose, face, t, a=1., rot=0., name=True):
    for i in range(12): r = random.Random(i); q = (t*.6 + i/12.) % 1; shade(c, x + r.uniform(-.2, .2)*h, y - h*(.05 + .95*q), h*(.10 + .10*q), (.16, .07, .27), .45*(1-q)*a)
    J = man(c, x, y, h, P(pose, rot=rot), face, col=SHC, far=rgb('#0e0719'), label="YOUR MIND" if name else None, lab_col=rgb('#ff8f9c'), lsize=max(34, h*.055), eyes=EYE, lw=.075, a=a)
    return J
def link(c, x0, x1, y):                                      # it grows out of his own shadow
    c.save(); g = cairo.LinearGradient(x0, 0, x1, 0); g.add_color_stop_rgba(0, .05, .02, .09, .75); g.add_color_stop_rgba(1, .05, .02, .09, .55); c.set_source(g); c.move_to(x0, y - 8); c.curve_to((x0+x1)/2, y - 34, (x0+x1)/2, y - 34, x1, y - 20); c.line_to(x1, y + 24); c.curve_to((x0+x1)/2, y + 30, (x0+x1)/2, y + 30, x0, y + 12); c.close_path(); c.fill(); c.restore()
FR = rgb('#ffb347')
def draw(c, t):
    cx, cy, z = CAM(t); cam = Cam(cx, cy, z, *SH(t)); hall(c, cam, 0); c.save(); cam.apply(c)
    x = X(t); y = 40; h = SZ(t); p = seq(t, HERO)
    # door
    o = ease(seg(t, 24.4, 24.9)); dx = FXD - 190
    if abs(cx - FXD) < 1500:
        if o > 0: 
            g = cairo.RadialGradient(dx + 170, -300, 60, dx + 170, -300, 900); g.add_color_stop_rgba(0, 1, .95, .8, .55*o); g.add_color_stop_rgba(1, 1, .95, .8, 0); c.set_source(g); c.rectangle(dx - 900, -1300, 2000, 1900); c.fill()
        box(c, dx - 26, -730, 392, 740, rgb('#171d3a'), 8, INK, 9); box(c, dx, -700, 340, 706, rgb('#fff6da') if o > 0 else rgb('#7a4a34'), 0, INK, 7)
        if o < .97: box(c, dx + 340*o*.85, -700, 340*(1 - .85*o), 706, rgb('#8a5638'), 0, INK, 8); circ(c, dx + 40 + 300*o*.85, -340, 15, GOLD)
        box(c, dx - 40, -880, 420, 110, rgb('#ffcf5c'), 14, INK, 9); text(c, "INTERVIEW", dx + 170, -800, 72, INK, font="Anton", sp=5, out=0)
        for i in range(2): box(c, 8960 + i*0, -190, 170, 20, rgb('#4a5a94'), 6, INK, 6); box(c, 8950, -370, 22, 200, rgb('#4a5a94'), 6, INK, 6); [box(c, q, -172, 14, 212, rgb('#2a3358'), 0, INK, 4) for q in (8966, 9104)]
        # the other one, with his own mind on his back
        fh = K(t, [(22.9, 900.), (23.6, 260., eout)]); fs = seq(t, [(0, P(SIT, hip=.31, lean=.5, head=.7, n=(.14, .14), f=(.12, .16))), (22.9, P(SIT, hip=.31, lean=.5, head=.7, n=(.14, .14), f=(.12, .16))), (23.5, P(SIT, hip=.31, lean=.05, head=-.15)), (24.9, P(SIT, hip=.31, lean=.05, head=-.1)), (25.6, P(UP, n=(.12, -.2)))])
        if t < 23.7: mind(c, 9010, y, fh, P(GRAB, n=(.16, .16), f=(.18, .14), lean=.30), 1, t, name=t < 22.9, a=1 - seg(t, 23.4, 23.7))
        man(c, 9050, y, HM, fs, 1 if t < 25 else 1, col=FR, label="HIM TOO" if t < 23 else None, lab_col=rgb('#ffd9a0'))
        burst(c, 9040, -330, t, 22.95, rgb('#ffe2a8'), 420, n=18, seed=5)
    # YOUR MIND
    hold = lambda q: P(hip=.45, lean=.12, n=(.31, -.05 + .01*math.sin(q*8)), f=(.27, .0), nf=(.10, 0), ff=(-.12, 0), head=.05); slam = P(hip=.42, lean=.5, n=(.24, .24), f=(.22, .22), nf=(.18, 0), ff=(-.2, 0), head=.2); laugh = lambda q: P(hip=.455, lean=-.10 + .03*math.sin(q*16), n=(.10, .16), f=(-.06, .18), nf=(.08, 0), ff=(-.08, 0), head=-.2 + .08*math.sin(q*16)); point = P(hip=.45, lean=.1, n=(.34, -.12), f=(-.05, .2), nf=(.10, 0), ff=(-.12, 0)); reach = P(hip=.36, lean=.85, n=(.26, .26), f=(.24, .28), nf=(.2, 0), ff=(-.22, 0), head=-.1); reel = P(hip=.44, lean=-.45, n=(-.1, -.2), f=(-.25, -.1), nf=(.18, 0), ff=(-.1, 0), head=-.4)
    if t < 14.2:
        mx = K(t, [(0, 0.), (1.4, 0.), (2.8, -20.), (6.4, 170.), (6.6, 200.), (7.7, -90.), (9.1, -60.), (9.6, -330., eout), (10.6, -500.)])
        mp = seq(t, [(0, hold), (1.12, hold), (1.35, slam, ein), (1.8, slam), (2.3, laugh), (2.75, point), (3.3, point), (3.7, laugh), (4.7, point), (5.3, point), (5.7, laugh), (6.2, laugh), (6.55, reach), (7.7, reach), (8.1, laugh), (9.0, laugh), (9.12, reel, eout), (10.6, reel)])
        aa = 1 - seg(t, 10.1, 10.6)
        if aa > 0: link(c, x, mx, y); mind(c, mx, y, h, mp, 1, t, a=aa)
    if 13.4 < t < 16.9:                                      # jumps in front of him
        bx = 5480; yy = y - (1500*(1 - ease(seg(t, 13.4, 14.1)))); k_ = 40*sum(eout(seg(t, q, q + .15)) for q, _ in HITS[1:])
        fly = max(0, t - 15.95); mp = seq(t, [(13.4, P(hold(t), n=(.2, -.3), f=(-.2, -.3), nf=(.2, .2), ff=(-.2, .2))), (14.15, P(GRAB, hip=.34)), (14.5, point), (14.85, point), (14.95, reel, eout), (15.3, point), (15.45, reel, eout), (15.8, point), (15.95, reel, eout)])
        mind(c, bx + k_*2 + 1500*fly, yy - 900*fly + 1100*fly*fly, h, mp, -1, t, a=1 - seg(t, 16.5, 16.9), rot=-7*fly, name=fly == 0); dust(c, 5480, y, t, 14.1, n=20, seed=8, R=240, col=(.3, .2, .42, 1))
    if 17.2 < t < 22.2:                                      # small now, runs behind him
        f_ = K(t, [(17.2, 900.), (18.6, 330.), (20.2, 260.), (21.0, 190.)]); q = ease(seg(t, 21.2, 21.9)); mx = x - f_
        if q < 1: c.save(); c.translate(mx, y); c.scale(1, 1 - .96*q); c.translate(-mx, -y); mind(c, mx, y, h, seq(t, [(17.2, lambda w: gait(X.d(w)*1.3, 380, True)), (20.0, lambda w: gait(X.d(w)*1.3, 380, True)), (20.5, UP), (21.2, P(UP, head=.5))]), 1, t, name=t > 18 and q == 0, a=1 - .5*q); c.restore()
    if t > 21.4: a = seg(t, 21.4, 21.9); c.save(); c.translate(x, y + 4); c.scale(-1, .16); c.rotate(-.9); man(c, 0, 0, HM*.8, p, -1, col=(.05, .02, .1, .55*a), far=(.05, .02, .1, .55*a), outline=False); c.restore()
    # word slabs
    for t0, s_, wx in ((3.08, "NOT GOOD ENOUGH", X(3.08) + 20), (5.03, "THEY'LL LAUGH", X(5.03) + 60)):
        if t0 - .4 < t < t0 + 1.6:
            q = seg(t, t0 - .4, t0); 
            if t < t0: slab(c, wx, lerp(-1500, -500, q*q), s_)
            else: d = t - t0; slab(c, wx + 260*d, min(-20, -500 - 240*d + 1500*d*d), s_, rot=min(.12, d*.5), sc=1) if d < 1.6 else None
        burst(c, wx, -480, t, t0, rgb('#ff9aa8'), 340, seed=int(t0)); dust(c, wx + 100, 40, t, t0 + .75, n=12, seed=3, R=150, col=(.4, .35, .6, 1))
    for t0, s_ in ((11.05, "YOU'LL FAIL"), (12.6, "GIVE UP")):
        wx = X(t0) + 230
        if t0 - .7 < t < t0: slab(c, wx, lerp(-1500, -340, ease(seg(t, t0 - .7, t0 - .15))), s_, rot=.04*math.sin(t*30))
        burst(c, wx - 40 + 500*(t - t0), -340, t, t0, rgb('#ff9aa8'), 460, n=20, seed=int(t0)); debris(c, wx, -340, t, t0, n=34, seed=int(t0), col=(.42, .24, .5, 1), v=1300, size=64, ground=60, dirx=.9)
    if t < .0: pass
    if t < 21.4: shadow(c, x, y, HM, .5 if p['hip'] < .6 else .15)
    if 9.9 <= t < 20.0 and not 14.6 < t < 16.3:
        for k, a_ in ((.09, .10), (.045, .18)): man(c, X(t-k), y, HM, seq(t-k, HERO), 1, a=a_, outline=False)
    hf = -1 if 8.95 < t < 9.75 or 20.6 < t < 21.6 else 1
    if t < 1.15: x_ = 330; yy = y - 30*math.sin(t*5)
    J = man(c, x, y, HM, p, hf, label="YOU" if not 1.2 < t < 2.0 and not 6.6 < t < 7.8 else None)
    dust(c, x, y, t, 1.42, n=20, seed=2, R=210, col=(.45, .42, .68, 1)); burst(c, x, y - 30, t, 1.42, (1, 1, 1, 1), 380, seed=8)
    for i in range(7): dust(c, X(6.7 + i*.15) + 120, y, t, 6.7 + i*.15, n=5, seed=i, R=70, col=(.45, .42, .68, 1))
    burst(c, X(9.1) - 200, -560, t, 9.1, (1, .8, .85, 1), 620, n=22, seed=3)
    for tq, yy in ((14.9, -430), (15.4, -470), (15.9, -330)): burst(c, 5380 + 40*(tq - 14.9), yy, t, tq, (1, .8, .85, 1), 420, n=18, seed=int(tq*10)); debris(c, 5420, yy, t, tq, n=10, seed=int(tq*10), col=(.25, .12, .4, 1), v=700, size=34, dirx=.8)
    for k in range(38): tt = 9.95 + k*.26; tt < min(t, 19.8) and t - tt < .5 and not 14.4 < tt < 16.4 and dust(c, X(tt) - 40, y, t, tt, n=5, seed=k, R=55, life=.45, col=(.6, .6, .85, 1))
    if o > 0: c.set_source_rgba(1, .95, .8, .10*o); c.rectangle(cx - 1200, cy - 1600, 2400, 3200); c.fill()
    c.restore()
    if 9.8 < t < 20 and not 14.4 < t < 16.3: speedlines(c, t, .22, seed=3, col=(.8, .8, 1, 1))
    d = DM(t); counter(c, f"{d:.0f} M", "TO THE DOOR", col=mixc(rgb('#ff6b78'), rgb('#ffcf5c'), clamp(1 - d/22)), pct=1 - d/22)
    flash(c, t, DROP); w = seg(t, 26.6, 28)
    if w > 0: c.set_source_rgba(1, .96, .85, .55*ease(w)); c.paint()
EV = [(0, 'riser', .7), (1.3, 'whoosh', .8), (1.42, 'impact', 1), (1.43, 'thud', 1), (3.08, 'impact', .9), (3.8, 'thud', .8), (5.03, 'impact', .9), (5.8, 'thud', .8), (6.6, 'whoosh', .9), (6.8, 'bus', .4), (7.7, 'riser', .8), (9.1, 'impact', 1), (11.05, 'impact', 1), (11.06, 'clank', .9), (12.6, 'impact', 1), (12.61, 'clank', .9), (14.1, 'thud', 1), (14.9, 'impact', .9), (15.4, 'impact', .9), (15.9, 'impact', 1), (21.2, 'swoosh_up', .8), (22.95, 'ding', .9), (24.4, 'door', 1), (24.6, 'swoosh_up', .7)] + [(9.95 + k*.26, 'step', .4) for k in range(38)]
TT = [8.6, 8.9, 9.05, 9.15, 9.3, 9.6, 26.6, 0, .5, 1.1, 1.45, 2.2, 2.9, 3.15, 4.4, 5.1, 6.0, 6.7, 7.4, 8.6, 9.05, 9.3, 10.4, 10.9, 11.2, 12.65, 13.8, 14.6, 15.0, 15.45, 16.1, 18.6, 20.9, 21.8, 23.0, 24.8, 27.4]
ED.HITS = [1.42, 9.1, 11.05, 12.6, 14.9, 15.9]; ED.BEAT = 60/99.3; ED.DROP = 9.0; ED.END = 20.0; ED.FG = None; ED.SPEED = speedof(CAM)
if __name__ == "__main__":
    if sys.argv[1] == 'sheet': sheet(draw, TT, '/tmp/a.jpg')
    else: render(draw, DUR, 'out/a4_v.mp4'); mux('out/a4_v.mp4', EV, "72203225-EMPIRE_SLOWED_X_REVERB.mp3", 45.4 - DROP, DUR, 'out/4 - Your Mind Fights Dirty.mp4'); print('ok')
