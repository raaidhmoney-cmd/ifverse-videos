"""5. Put It Down. 27 s. FUNK UNIVERSO slowed drop 41.35 -> 9.0"""
from sets import *
DUR = 27.; DROP = 9.; HM = 560
APP = (("REELS", rgb('#ff4f8b')), ("GAMES", rgb('#8d6bff')), ("CHAT", rgb('#35c98a')))
MIN = lambda t: K(t, [(0, 0.), (3.0, 50., lin), (5.0, 95., lin), (7.2, 236., lin), (9.0, 240.), (14.4, 250., lin), (18.0, 400., lin)])   # minutes after 7 PM
def clk(t):
    if t >= 18.6: return "9:00 AM"
    m = int(MIN(t)); h = 19 + m//60; return f"{(h - 1) % 12 + 1}:{m % 60:02d} {'PM' if h < 24 else 'AM'}"
X = Path([(0, 640), (.9, 470), (1.6, 470), (2.6, 640), (3.4, 600), (4.4, 420), (5.2, 285), (7.3, 270), (8.8, 290), (9.1, 300), (10.0, 420), (11.0, 560), (11.3, 620), (12.2, 1000), (12.6, 1080), (13.6, 1090), (14.2, 1130), (14.8, 1210), (19, 1210)], 19.)
PHX = lambda t: K(t, [(0, 0.), (11.6, 0.), (12.4, 640.), (13.0, 860.), (13.15, 880.)])
PULLED = P(hip=.12, lean=1.35, n=(.34, -.02), f=(.33, .10), nf=(-.44, .10), ff=(-.30, .03), head=-.5)
STRUG = lambda q: P(gait(X.d(q)*1.0 + q*420, HM, True, lean=.55), n=(.28, .05), f=(.30, -.05), head=-.1)
HYP = lambda q: P(hip=.27, lean=.35, n=(.20, .10), f=(.18, .14), nf=(.24, 0), ff=(-.18, .0), head=.25 + .02*math.sin(q*5))
CHOP = P(hip=.43, lean=.42, n=(.30, .22), f=(-.14, .06), nf=(.20, 0), ff=(-.28, .02), head=.15); UPH = P(hip=.46, lean=-.12, n=(.05, -.36), f=(-.10, .14), nf=(.12, 0), ff=(-.14, 0), head=-.05)
run = lambda q: gait(X.d(q), HM, True); walk = lambda q: gait(X.d(q), HM)
STUDY = lambda q: P(hip=.31, lean=.20, n=(.25 + .015*math.sin(q*22), .12 + .008*math.cos(q*31)), f=(.22, .13), nf=(.26, 0), ff=(.18, 0), head=.45)
HERO = [(0, PULLED), (.95, PULLED), (1.4, PUSHUP), (1.8, STRUG), (4.3, STRUG), (4.8, P(HYP(4.8), hip=.35)), (5.2, HYP), (7.7, HYP), (8.0, P(KNEE, head=-.2)), (8.4, FIST), (8.85, FIST), (8.98, UPH), (9.1, CHOP, ein), (9.4, CHOP), (9.9, UPH), (10.0, CHOP, ein), (10.25, CHOP), (10.8, UPH), (10.9, CHOP, ein), (11.1, CHOP), (11.35, run), (12.2, run), (12.55, UP), (12.9, WIND), (13.12, P(PUNCH, n=(.35, -.02), f=(.30, .06))), (13.3, P(PUNCH, n=(.33, .10), f=(.30, .12))), (13.75, P(CHOP, n=(.28, .28), f=(.24, .30))), (14.05, P(CHOP, n=(.28, .28), f=(.24, .30))), (14.3, walk), (14.75, walk), (15.0, STUDY), (19, STUDY)]
face = lambda t: 1 if (t < 4.55 or 7.75 < t < 8.9 or 11.2 < t < 12.45 or t > 13.55) else -1
CUT = 18.6
CAM = smooth([(0, (350, -270, 1.00)), (.9, (300, -270, 1.10)), (1.8, (310, -290, 1.08)), (3.2, (320, -290, 1.03)), (4.8, (200, -290, 1.18)), (5.6, (170, -290, 1.32)), (7.2, (160, -290, 1.42)), (8.2, (220, -270, 1.36)), (8.9, (240, -270, 1.38)), (9.5, (250, -300, 1.14)), (11., (420, -300, 1.10)), (12.2, (920, -290, 1.12)), (13.2, (980, -290, 1.20)), (14.2, (1140, -270, 1.16)), (15.4, (1300, -290, 1.24)), (18.5, (1330, -300, 1.40)), (19., (1330, -300, 1.4))])
SH = shaker([(.95, 18), (9.1, 26), (10.0, 26), (10.9, 28), (13.12, 24), (14.05, 30), (22.3, 24)])
def limb(c, a, b, col, w=46, sag=60, hand=True, wob=0., name=None, s=1.):
    """an arm that comes out of the screen; b = where the hand holds"""
    mx, my = (a[0]+b[0])/2, (a[1]+b[1])/2 - sag + 14*math.sin(wob); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for ww, cc in ((w + 14, INK), (w, col)): c.set_source_rgba(*cc); c.set_line_width(ww*s); c.move_to(*a); c.curve_to(mx, my, mx, my + sag*.6, *b); c.stroke()
    if hand:
        an = math.atan2(b[1] - my, b[0] - mx); c.save(); c.translate(*b); c.rotate(an); c.scale(s, s)
        for ww, cc in ((34, INK), (21, col)):
            c.set_source_rgba(*cc); c.set_line_width(ww)
            for k in (-1, 0, 1): c.move_to(0, k*17); c.curve_to(36, k*30, 62, k*24, 60, k*10 + 16); c.stroke()
        circ(c, 0, 0, 40, INK); circ(c, 0, 0, 33, col); c.restore()
    if name and math.hypot(b[0]-a[0], b[1]-a[1]) > 290: text(c, name, mx, my + 14, 44, font="Anton", sp=3)
def phone_big(c, x, y, t, s=1., rot=0., face_=True, mad=0.):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); box(c, -150, -590, 300, 590, rgb('#12141f'), 44, INK, 12); rr(c, -128, -562, 256, 534, 30); c.save(); c.clip()
    vgrad(c, -128, -562, 256, 534, [(0, rgb('#ff5f95')), (.5, rgb('#8d6bff')), (1, rgb('#2f86ff'))]); o = (t*620) % 300
    for i in range(4): yy = -562 + i*300 - o; box(c, -110, yy + 16, 220, 262, (1, 1, 1, .16), 18); circ(c, 0, yy + 140, 44, (1, 1, 1, .30)); poly(c, [(-14, yy + 118), (26, yy + 140), (-14, yy + 162)], (1, 1, 1, .8))
    c.restore()
    if face_:
        for ex in (-52, 52): c.save(); c.translate(ex, -350); c.rotate((.34 if ex < 0 else -.34)); box(c, -38, -15, 76, 30, (1, 1, 1, 1), 12, INK, 7); circ(c, 10, 0, 10, rgb('#e0244a')); c.restore()
        c.set_source_rgba(*INK); c.set_line_width(12); c.move_to(-56, -250); c.curve_to(-20, -215 - 40*mad, 20, -215 - 40*mad, 56, -250); c.stroke()
    c.restore()
def room(c, cam, t):
    z = cam.z; c.save(); cam.apply(c); x0 = cam.x - 800/z; ww = 1600/z
    vgrad(c, x0, -2600, ww, 2600, [(0, rgb('#0f1430')), (.75, rgb('#1d2550')), (1, rgb('#2b3568'))]); 
    box(c, 420, -960, 380, 420, rgb('#0b1026'), 6, rgb('#3b4780'), 16); c.save(); c.rectangle(428, -952, 364, 404); c.clip(); vgrad(c, 428, -952, 364, 404, [(0, rgb('#0a1030')), (1, rgb('#2a3c78'))]); r = random.Random(3); [circ(c, r.uniform(430, 790), r.uniform(-950, -640), r.uniform(1, 3), (1, 1, 1, .8)) for _ in range(40)]; circ(c, 700, -870, 34, rgb('#e8eeff')); c.set_source_surface(S('night')['mid'], 0, -1000 + 0); c.paint(); c.restore(); c.set_source_rgba(*rgb('#3b4780')); c.set_line_width(9); c.move_to(610, -960); c.line_to(610, -540); c.stroke()
    box(c, -420, -900, 250, 330, rgb('#a83e5e'), 6, INK, 8); text(c, "NO", -295, -760, 96, font="Anton", out=0); text(c, "LIMITS", -295, -660, 62, font="Anton", out=0)
    vgrad(c, x0, -30, ww, 40, [(0, rgb('#151b3d')), (1, rgb('#0e122b'))]); vgrad(c, x0, 8, ww, 1400, [(0, rgb('#4a3a52')), (.3, rgb('#2c2338')), (1, rgb('#120e1c'))]); k = math.floor(x0/260)
    while k*260 < x0 + ww: c.set_source_rgba(0, 0, 0, .16); c.set_line_width(5); c.move_to(k*260, 8); c.line_to(k*260 - 120, 900); c.stroke(); k += 1
    c.save(); c.translate(380, 120); c.scale(1, .16); circ(c, 0, 0, 420, rgb('#6d3f66')); circ(c, 0, 0, 340, rgb('#83507a')); c.restore()
    # bed
    box(c, -560, -330, 46, 350, rgb('#4a3148'), 8, INK, 7); box(c, -540, -150, 560, 110, rgb('#3d57a0'), 24, INK, 8); box(c, -500, -196, 170, 66, rgb('#e8ecfa'), 28, INK, 7); box(c, -530, -52, 540, 60, rgb('#4a3148'), 6, INK, 7)
    c.restore()
def desk(c, x, t, lamp=1., pages=0, w=440):
    if lamp:
        g = cairo.LinearGradient(0, -640, 0, -210); g.add_color_stop_rgba(0, 1, .88, .55, .42*lamp); g.add_color_stop_rgba(1, 1, .88, .55, .06*lamp); c.set_source(g); c.move_to(x + 300, -560); c.line_to(x + 372, -540); c.line_to(x + 330, -222); c.line_to(x + 20, -222); c.close_path(); c.fill()
    box(c, x, -222, w, 30, rgb('#a06a43'), 6, INK, 8); [box(c, x + q, -192, 24, 232, rgb('#7a4d30'), 0, INK, 6) for q in (16, w - 40)]
    if lamp: c.set_source_rgba(*INK); c.set_line_width(20); c.move_to(x + 400, -224); c.line_to(x + 410, -480); c.line_to(x + 330, -560); c.stroke(); c.set_source_rgba(*rgb('#d64f5f')); c.set_line_width(10); c.move_to(x + 400, -224); c.line_to(x + 410, -480); c.line_to(x + 330, -560); c.stroke(); poly(c, [(x + 296, -548), (x + 342, -610), (x + 392, -560), (x + 372, -520)], rgb('#d64f5f'))
def paper(c, x, y, rot, s=1., lines=(), a=1.):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); box(c, -100, -130, 200, 260, (.98, .97, .93, a), 6, INK, 7); text(c, "EXAM", 0, -40, 74, rgb('#d0304a'), font="Anton", out=0, sp=3, a=a); text(c, "9 AM", 0, 40, 74, INK, font="Anton", out=0, sp=3, a=a); c.restore()
# ---- exam hall ----
SX2 = 0
CAM2 = smooth([(18.6, (150, -290, 1.30)), (20.2, (60, -290, 1.10)), (21.6, (-60, -290, 1.10)), (22.3, (-120, -290, 1.22)), (23.6, (-90, -290, 1.12)), (27, (-60, -300, 1.02))])
FRD = rgb('#ffb347')
def halls(c, t):
    cx, cy, z = CAM2(t); cam = Cam(cx, cy, z, *SH(t)); c.save(); cam.apply(c); x0 = cx - 800/z; ww = 1600/z
    vgrad(c, x0, -2600, ww, 2600, [(0, rgb('#8ea6cf')), (.7, rgb('#c9d6ea')), (1, rgb('#e9e2d2'))]); 
    for k in range(-3, 4): 
        wx = k*470; box(c, wx, -980, 300, 440, rgb('#cfeaff'), 4, rgb('#7488b4'), 16); vgrad(c, wx + 8, -972, 284, 424, [(0, rgb('#7fc0f2')), (1, rgb('#fff1cf'))]); c.set_source_rgba(*rgb('#7488b4')); c.set_line_width(9); c.move_to(wx + 150, -980); c.line_to(wx + 150, -540); c.stroke(); poly(c, [(wx, 0), (wx + 300, 0), (wx + 120, 300), (wx - 220, 300)], (1, .95, .75, 0))
    vgrad(c, x0, -34, ww, 40, [(0, rgb('#7488b4')), (1, rgb('#5a6c96'))]); vgrad(c, x0, 6, ww, 1400, [(0, rgb('#c2a98c')), (.3, rgb('#927a66')), (1, rgb('#4b3d38'))])
    for k in range(-3, 4): poly(c, [(k*470 - 60, 6), (k*470 + 240, 6), (k*470 + 60, 300), (k*470 - 280, 300)], (1, .95, .8, .18))
    turn = 21.6 < t < 23.6; wr = lambda q, k=0: P(hip=.31, lean=.20, n=(.25 + .015*math.sin(q*22 + k), .12 + .008*math.cos(q*31 + k)), f=(.22, .13), nf=(.26, 0), ff=(.18, 0), head=.45)
    # friend behind, still held
    fx, hx = -370, 200; fp = seq(t, [(18.6, HYPF), (22.3, HYPF), (22.6, P(SIT, hip=.31, lean=-.10, head=-.3)), (23.3, P(SIT, hip=.31, lean=0, head=-.1)), (24.4, P(SIT, hip=.31, lean=.02, n=(.12, -.30), head=-.1)), (24.9, P(SIT, hip=.31, lean=.02, n=(.12, -.30), head=-.1)), (25.3, lambda q: wr(q, 2)), (28, lambda q: wr(q, 2))])
    for bx in (fx, hx): box(c, bx - 76, -190, 150, 20, rgb('#5a6c96'), 6, INK, 6); box(c, bx - 84, -370, 20, 200, rgb('#5a6c96'), 6, INK, 6); [box(c, q, -172, 13, 212, rgb('#46567e'), 0, INK, 4) for q in (bx - 70, bx + 54)]
    J = man(c, fx, 40, HM, fp, 1, col=FRD, label="FRIEND", lab_col=rgb('#ffe0b0')); desk(c, fx + 90, t, 0, w=260); desk(c, hx + 90, t, 0, w=300)
    q = eout(seg(t, 22.3, 22.6)); ps = (fx + 250, -222)
    if t < 22.7:
        phone_big(c, ps[0] + 420*q, ps[1] - 260*math.sin(PI*min(1, q)) + 500*q*q, t, .36, rot=5*q)
        for i, (n_, col) in enumerate(APP):
            e = (J['head'], J['sh'], J['hip'])[i]; tip = (lerp(e[0] + 20, ps[0], q), lerp(e[1], ps[1] - 120, q)); q < .95 and limb(c, (ps[0], ps[1] - 110 + 20*i), tip, col, w=26, sag=70 - 40*i, wob=t*6 + i, s=.8)
    burst(c, ps[0] - 40, ps[1] - 150, t, 22.3, (1, .9, .6, 1), 420, n=20, seed=4)
    c.save(); 
    for i, bx in enumerate((fx, hx)): box(c, bx + 150, -232, 120, 14, (1, 1, 1, 1), 2, INK, 4)
    c.restore()
    hp = seq(t, [(18.6, wr), (21.5, wr), (21.9, P(SIT, hip=.33, lean=.05, n=(.1, -.34), head=-.1)), (22.18, P(SIT, hip=.33, lean=.0, n=(.05, -.36), head=-.1)), (22.3, P(SIT, hip=.34, lean=.35, n=(.35, .06), nf=(.16, 0), ff=(-.1, 0), head=.1), ein), (22.7, P(SIT, hip=.34, lean=.35, n=(.35, .06), nf=(.16, 0), ff=(-.1, 0), head=.1)), (23.3, P(SIT, hip=.31, lean=.1)), (24.4, P(SIT, hip=.31, lean=.02, n=(.12, -.30), head=-.1)), (24.9, P(SIT, hip=.31, lean=.02, n=(.12, -.30), head=-.1)), (25.3, wr), (28, wr)])
    man(c, hx, 40, HM, hp, -1 if 21.7 < t < 25.1 else 1, label="YOU"); c.restore()
HYPF = lambda q: P(SIT, hip=.31, lean=.42, n=(.24, .10), f=(.22, .14), head=.5 + .02*math.sin(q*5))
def draw(c, t):
    if t >= CUT: halls(c, t)
    else:
        cx, cy, z = CAM(t); cam = Cam(cx, cy, z, *SH(t)); room(c, cam, t); c.save(); cam.apply(c)
        x = X(t); y = 40; p = seq(t, HERO); px = PHX(t); hop = 0
        if t > 11.6: hop = -260*math.sin(PI*seg(t, 11.6, 12.0)) - 240*math.sin(PI*seg(t, 12.0, 12.4)) - 330*math.sin(PI*seg(t, 12.4, 13.0))
        desk(c, 1270, t, lamp=.35 + .65*ease(seg(t, 14.8, 15.0)))
        paper(c, 1500, -760, .03, 1.15) if t < 7.15 or t > 8.7 else None
        for i in range(int(K(t, [(15.2, 0.), (18.2, 9., lin)]))): box(c, 1530 - (i % 2)*8, -236 - i*13, 130, 13, (1, 1, 1, 1), 2, INK, 4)      # finished pages
        t > 14.8 and box(c, 1370, -234, 140, 14, (1, 1, 1, 1), 2, INK, 4)
        # box that swallows the phone
        bx = 850
        if t > 11.8: g = back(seg(t, 11.8, 12.1)); lid = 1 - ease(seg(t, 13.85, 14.05))
        shadow(c, x, y, HM, .5 if p['hip'] < .6 else .2)
        if t < 13.0: phone_big(c, px, 30 + hop, t, rot=.05*math.sin(t*7) + (.18 if t > 11.6 else 0), mad=1 if t > 9 else 0); text(c, "JUST 5 MINUTES", keep_in(c, "JUST 5 MINUTES", px + 62, -600 + hop, 48, m=44), -600 + hop, 48, rgb('#ffd0e2'), sp=3) if t < 11.4 else None
        f = face(t)
        def body(): return man(c, x, y, HM, p, f, label="YOU" if not t < 1.2 else None)
        # arms: 1 foot, 2 waist, 3 head
        J = body(); org = [(px + 60, -300), (px + 40, -420), (px + 50, -180)]
        cut = (9.1, 10.0, 10.9); start = (0, 2.7, 4.2)
        for i, (n_, col) in enumerate(APP):
            tgt = (J['nf'] if t < 1.3 else J['hip'], J['sh'], J['head'])[i]
            if t < start[i] or t > cut[i] + .45: continue
            if t < cut[i]:
                r_ = eout(seg(t, start[i], start[i] + .45)) if i else 1; lx = (0, -40, -20)[i]; b = (lerp(org[i][0], tgt[0] + lx*f, r_), lerp(org[i][1], tgt[1], r_)); limb(c, org[i], b, col, wob=t*7 + i*2, sag=40 + 40*i - 50*(i == 2), name=n_ if t > start[i] + .3 or i == 0 else None)
            else: q = eout(seg(t, cut[i], cut[i] + .4)); b = (lerp(X(cut[i]) - 60, org[i][0], q), lerp(-330, org[i][1], q) - 200*math.sin(PI*q)); limb(c, org[i], b, col, wob=t*20, sag=120)
        for i, tc in enumerate(cut): burst(c, X(tc) - 120, -300, t, tc, APP[i][1], 480, n=20, seed=i); debris(c, X(tc) - 140, -300, t, tc, n=16, seed=i, col=APP[i][1], v=900, size=36, ground=70, dirx=-.5)
        if 4.8 < t < 8.0:                                    # hypnotised: hearts and likes flood out
            for i in range(26):
                tt = 4.8 + i*.11; q = (t - tt)/1.1
                if 0 <= q < 1: r = random.Random(i); hx_, hy_ = px + r.uniform(-60, 90) + 160*q*r.uniform(-1, 1), -330 - 620*q; circ(c, hx_, hy_, 26*(1 - q*.4), (*APP[i % 3][1][:3], 1-q)); c.set_source_rgba(1, 1, 1, 1-q); text(c, ("LIKE", "NEW", "+1")[i % 3], hx_, hy_ + 9, 24, font="Anton", out=0, a=1-q)
        if 7.15 <= t <= 8.7:                                 # the exam paper slips off the wall and lands in front of him
            q = ease(seg(t, 7.15, 7.8)); paper(c, lerp(1500, 480, q), lerp(-760, -330, q) - 120*math.sin(PI*q), .03 + 5.9*(1-q)*0 - .12*q, 1.15 + .25*q, a=1)
        if t > 11.8:
            c.save(); c.translate(bx, 60); c.scale(g, g); box(c, -190, -220, 380, 220, rgb('#5b6b8f'), 10, INK, 10); box(c, -190, -220, 380, 44, rgb('#7386b0'), 8, INK, 8); text(c, "LATER", 0, -64, 84, font="Anton", sp=5, out=.1)
            c.save(); c.translate(-190, -220); c.rotate(-1.9*lid); box(c, 0, -36, 380, 40, rgb('#7386b0'), 8, INK, 9); c.restore(); c.restore()
            if 13.0 <= t < 14.0: q = ease(seg(t, 13.12, 13.7)); phone_big(c, lerp(880, bx, q), lerp(30, 60, q), t, lerp(1., .34, q), rot=lerp(.18, 0, q) + .3*math.sin(PI*q), mad=1) if q < .93 else None
            t < 14.2 and t > 12.4 and man(c, x, y, HM, p, f, label="YOU")
        burst(c, 960, -330, t, 13.12, (1, .85, 1, 1), 380, seed=6); burst(c, bx, -190, t, 14.05, GOLD, 480, n=20, seed=7); dust(c, bx, 60, t, 14.05, n=16, seed=8, R=210, col=(.6, .55, .75, 1))
        dust(c, 470, y, t, .95, n=14, seed=1, R=140, col=(.6, .5, .7, 1))
        for i in range(5): dust(c, X(i*.2) + 160, y, t, i*.2, n=5, seed=i, R=60, col=(.6, .5, .7, 1))
        c.restore()
        if 9.1 < t < 14.8: speedlines(c, t, .12*(11.2 < t < 12.3)*2, seed=3)
    late = clamp((MIN(t))/240) if t < 9 else 0
    text(c, clk(t), 540, 345, 150, mixc((1, 1, 1, 1), rgb('#ff5566'), late) if t < 9 else (GOLD if t < CUT else rgb('#ffffff')), font="Anton", sp=6, out=.07, scale=1 + .05*max(0, 1 - ((t*2) % 1)/.3)*(t < 9)); text(c, "EXAM AT 9 AM" if t < CUT else "EXAM TIME", 540, 412, 42, (1, 1, 1, .92), sp=6, out=.12)
    flash(c, t, DROP); flash(c, t, CUT, .9, .35)
EV = [(0, 'whoosh', 1), (.2, 'thud', .6), (.95, 'thud', .9), (2.75, 'whoosh', .9), (3.1, 'no', .7), (4.25, 'whoosh', .9), (4.65, 'no', .8), (7.2, 'swoosh_up', .8), (7.6, 'riser', .8), (9.1, 'impact', 1), (10.0, 'impact', 1), (10.9, 'impact', 1), (11.6, 'whoosh', .7), (12.0, 'thud', .7), (12.4, 'thud', .8), (13.12, 'impact', .9), (14.05, 'impact', 1), (14.06, 'clank', 1), (14.9, 'click', 1), (18.55, 'ding', .9), (22.3, 'impact', 1), (22.31, 'clank', .7), (24.45, 'ding', .7)] + [(4.8 + i*.22, 'pop', .35) for i in range(13)] + [(15.2 + i*.36, 'swoosh_up', .3) for i in range(9)]
TT = [0, .3, .9, 1.5, 2.4, 3.2, 4.0, 4.7, 5.6, 6.8, 7.5, 8.0, 8.8, 9.15, 9.6, 10.05, 10.95, 11.6, 12.2, 12.7, 13.2, 13.6, 14.1, 15.3, 18.0, 19.2, 21.2, 22.35, 24.6, 26.8]
ED.HITS = [9.1, 10.9, 13.12, 22.3]; ED.BEAT = 60/92.5; ED.DROP = 9.0; ED.END = 18.5; ED.FG = None; ED.SPEED = speedof(CAM)
if __name__ == "__main__":
    if sys.argv[1] == 'sheet': sheet(draw, TT, '/tmp/a.jpg')
    else: render(draw, DUR, 'out/a5_v.mp4'); mux('out/a5_v.mp4', EV, "de28f122-Irokz_-_FUNK_UNIVERSO_Slowed.mp3", 41.35 - DROP, DUR, 'out/5 - Put It Down.mp4'); print('ok')
