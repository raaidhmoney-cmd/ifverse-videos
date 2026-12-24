"""4. THE SOFA WAS EATING HIM. Funk Universo 128 bpm, drop at 15.0. The sofa is a character: buttons for eyes, a mouth under the seat."""
from classic import *
ca = ca_plain; TOPCAP[0] = False
B = .46893; D = 15.0; b = lambda k: D + k*B; DUR = 30.0; GRADE.update(sh=(.02, -.01, .05), hi=(.07, .03, -.05), sat=1.10)
VEL = rgb('#7a3fb5'); TNG = rgb('#ff5a7a'); GUM = rgb('#5a1030'); TVB = rgb('#7fb2ff')
def sofa(c, x, y, s=1., t=0., mouth=0., eye=1., mood=0., who=None, face_=1, walk=0., lean=0., col=VEL, look=(0, 0), tongue=0., sq=0., clip_=True):
    """mouth 0..1 open; eye 0 shut..1; mood -1 angry .. 1 pleased; who(c) sits between the back and the seat"""
    c.save(); c.translate(x, y); c.scale(face_*s, s); c.rotate(lean); c.scale(1 + .05*sq, 1 - .07*sq); M = 150*mouth; up = M*.55; dk, lt = mixc(col, INK, .35), mixc(col, W1, .16)
    for i, q in enumerate((-250, -150, 150, 250)): lf = 34*max(0, math.sin(walk + i*PI*.5)) if walk else 0; box(c, q - 17, -44 - lf, 34, 46, rgb('#6b4030'), 6, INK, 7)
    rr(c, -290, -470 - up, 580, 330, 90); g = cairo.LinearGradient(0, -470 - up, 0, -140); g.add_color_stop_rgba(0, *lt); g.add_color_stop_rgba(1, *mixc(col, INK, .22)); c.set_source(g); c.fill_preserve(); c.set_source_rgba(*INK); c.set_line_width(11); c.stroke(); ln(c, [(0, -452 - up), (0, -200)], 6, (0, 0, 0, .25))
    for s_ in (-1, 1):                                       # button eyes
        ex, ey = s_*135, -345 - up; [ln(c, [(ex + 40*math.cos(a), ey + 40*math.sin(a)), (ex + 66*math.cos(a), ey + 66*math.sin(a))], 5, (0, 0, 0, .22)) for a in (0, .8, 1.6, 2.4, 3.2, 4., 4.8, 5.6)]; circ(c, ex, ey, 46, INK)
        if eye > .12: c.save(); c.translate(ex, ey); c.scale(1, eye); circ(c, 0, 0, 38, rgb('#ffe9a8')); c.restore(); circ(c, ex + 13*look[0], ey + 12*look[1]*eye, 15, INK); circ(c, ex + 13*look[0] + 5, ey + 12*look[1]*eye - 6, 5, W1)
        else: circ(c, ex, ey, 38, dk); ln(c, [(ex - 26, ey + 4), (ex, ey + 14), (ex + 26, ey + 4)], 8, INK)
        if mood: ln(c, [(ex - 48, ey - 52 + (-s_)*22*mood*-1*(1 if mood < 0 else -.6)), (ex + 48, ey - 52 + s_*22*mood*-1*(1 if mood < 0 else -.6))], 15, INK)
    box(c, -270, -186 - up, 540, 120 + up, mixc(col, INK, .20), 0) if mouth <= .02 else None
    if who:
        c.save()
        if clip_: c.rectangle(-900, -2000, 1800, 2000 - 176 - up); c.clip()
        who(c); c.restore()
    box(c, -270, -176, 540, 116, mixc(col, INK, .20), 0) if mouth <= .02 else None
    # the mouth: seat cushion is the upper lip, the base is the lower one
    if mouth > .02:
        yt, yb = -168 - up, -58 + M*.25; rr(c, -262, yt, 524, yb - yt, 40); c.set_source_rgba(*GUM); c.fill_preserve(); c.save(); c.clip(); shade(c, 0, (yt + yb)/2 + 20, 240, (0, 0, 0), .7, ry=70)
        if tongue: c.move_to(-120, yb + 10); c.curve_to(-120, yb - 60*tongue - 20, 120, yb - 60*tongue - 20, 120, yb + 10); c.close_path(); c.set_source_rgba(*TNG); c.fill_preserve(); c.set_source_rgba(*INK); c.set_line_width(6); c.stroke(); ln(c, [(0, yb - 30*tongue - 16), (0, yb)], 5, (0, 0, 0, .3))
        [shp(c, [(-256 + 64*k, yt - 4), (-196 + 64*k, yt - 4), (-226 + 64*k, yt + 26 + 40*min(1, mouth))], rgb('#fff6df'), 6) for k in range(8)]; [shp(c, [(-256 + 64*k + 30, yb + 4), (-196 + 64*k + 30, yb + 4), (-226 + 64*k + 30, yb - 18 - 30*min(1, mouth))], rgb('#fff6df'), 6) for k in range(-1, 8)]; c.restore(); rr(c, -262, yt, 524, yb - yt, 40); c.set_source_rgba(*INK); c.set_line_width(9); c.stroke()
    box(c, -272, -84 + M*.25, 544, 56, dk, 20, INK, 10)
    for q in (-262, 4): box(c, q, -222 - up, 258, 66, lt, 28, INK, 10); ln(c, [(q + 30, -204 - up), (q + 170, -204 - up)], 7, (1, 1, 1, .22))
    if mouth <= .02: ln(c, [(-226, -120), (-90, -112 + 14*max(0, mood)), (90, -112 + 14*max(0, mood)), (226, -120)], 9, INK) if mood > 0 else ln(c, [(-226, -116), (226, -116)], 8, INK)
    for s_ in (-1, 1): rr(c, s_*318 - 52, -300 - up*.6, 104, 278 + up*.6, 48); g = cairo.LinearGradient(s_*318 - 52, 0, s_*318 + 52, 0); g.add_color_stop_rgba(0, *lt); g.add_color_stop_rgba(1, *mixc(col, INK, .18)); c.set_source(g); c.fill_preserve(); c.set_source_rgba(*INK); c.set_line_width(10); c.stroke()
    c.restore()
def cobweb(c, x, y, s, a): [ln(c, [(x, y), (x + s*math.cos(q), y + s*math.sin(q))], 2.5, (1, 1, 1, .5*a)) for q in (0, .5, 1.05, PI/2)]; [ln(c, [(x + s*r_*math.cos(q), y + s*r_*math.sin(q)) for q in (0, .5, 1.05, PI/2)], 2, (1, 1, 1, .42*a)) for r_ in (.35, .6, .85)]
def guitar(c, x, y, s=1., rot=0., d=0.): m = lambda q: mixc(rgb(q), rgb('#6a6672'), d); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); box(c, -12, -330, 24, 200, m('#5d3b28'), 4, INK, 6); box(c, -20, -376, 40, 54, m('#3a251d'), 8, INK, 6); circ(c, 0, -130, 62, INK); circ(c, 0, -52, 80, INK); circ(c, 0, -130, 54, m('#d9883c')); circ(c, 0, -52, 72, m('#d9883c')); circ(c, 0, -100, 24, INK); [ln(c, [(q, -330), (q, -40)], 2, (1, 1, 1, .7)) for q in (-6, 0, 6)]; box(c, -26, -34, 52, 10, INK, 3); c.restore()
def shoes_(c, x, y, d=0.): [shoe(c, (x + q, y), 560, mixc(rgb('#ff6a3c'), rgb('#6a6672'), d)) for q in (0, 74)]
DAY = ['MON', 0]
def room_(c, t, L=0., tv=1., d=0., wea=None, door=0., things=True, sof=True):
    m = lambda a, b_: mixc(rgb(a), rgb(b_), L); vgrad(c, -1500, -1700, 3000, 1700, [(0, m('#120d24', '#7f9fc4')), (.6, m('#241a40', '#e0cdb8')), (1, m('#2e2350', '#efdcc0'))]); [box(c, -1500 + 160*k, -1700, 80, 1700, (1, 1, 1, .014 + .04*L)) for k in range(19)]
    outside(c, -470, -860, 260, 300, wea or ('day' if L > .5 else 'night'), t); [box(c, *q, m('#3b2f5e', '#fbf1df'), 0, INK, 7) for q in ((-488, -878, 296, 18), (-494, -562, 308, 22), (-488, -878, 18, 330), (-210, -878, 18, 330), (-346, -860, 12, 300))]
    if L > .3: poly(c, [(-470, -560), (-210, -560), (260, 300), (-160, 300)], (1, .92, .70, .20*L))
    vgrad(c, -1500, 0, 3000, 900, [(0, m('#2a1f38', '#b0805a')), (.4, m('#171024', '#7d5a40')), (1, m('#0a0714', '#45301f'))]); [ln(c, [(k*150 - 1600, 0), (k*150 - 1800, 900)], 4, (0, 0, 0, .18)) for k in range(24)]; box(c, -1500, -18, 3000, 22, m('#1a1330', '#cbb294'), 0, INK, 5)
    if door is not None: x0 = 560; (outside(c, x0, -620, 260, 620, 'day' if L > .5 else 'dusk', t) if door > 0 else None); w_ = 260*(1 - .8*door); box(c, x0, -620, w_, 620, m('#4a3450', '#9c674f'), 5, INK, 9); circ(c, x0 + w_*.86, -300, 12, GOLD); [box(c, *q, m('#3b2f5e', '#f2e3ca'), 0, INK, 7) for q in ((x0 - 26, -648, 26, 648), (x0 + 260, -648, 26, 648), (x0 - 26, -648, 312, 28))]
    if things and DAY[0]:                                    # the days go by on the wall
        dx_ = DAY[1]; box(c, 20 + dx_, -870, 170, 190, W1, 10, INK, 8); box(c, 24 + dx_, -866, 162, 50, rgb('#e0404c'), 8); [circ(c, x_ + dx_, -868, 8, INK) for x_ in (64, 146)]; text(c, DAY[0], 105 + dx_, -712, 86, INK, font="Anton", sp=2, out=0)
    if things: box(c, 330, -560, 190, 16, m('#4a3a5e', '#a8744c'), 4, INK, 6); guitar(c, 425, -566 + 0, .0001) ; guitar(c, 440, -20, .92, .10, d); shoes_(c, -480, -8, d); d > .3 and (cobweb(c, 410, -330, 90, d), cobweb(c, -500, -44, 70, d)); [box(c, 344 + 44*i, -560 - 92 - 14*(i % 2), 36, 92 + 14*(i % 2), mixc([rgb('#c2563f'), rgb('#3f7fae'), rgb('#ffcf5c'), rgb('#4fa06a')][i], rgb('#6a6672'), d), 3, INK, 5) for i in range(4)]
    if tv > 0: k = .75 + .25*math.sin(t*9)*math.sin(t*23); g = cairo.LinearGradient(0, 200, 0, -900); g.add_color_stop_rgba(0, *TVB[:3], .28*k*tv); g.add_color_stop_rgba(1, *TVB[:3], 0); c.set_source(g); c.rectangle(-1500, -1700, 3000, 2600); c.fill()
SOF = P(hip=.0, lean=-.20, n=(.20, .04), f=(.18, .07), nf=(.34, .02), ff=(.30, .03), head=.22)
def sitter(t, sink, f, h=560, x=10, pose=None, hold=True, col=None):
    """he goes down into the seat"""
    def w(c): me(c, x, -196 + sink, pose or SOF, f, 1, h, t, sh=False); 
    return w
def tel(c, x, y, s=1., rot=.2): c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); box(c, -24, -44, 48, 88, rgb('#0c0d14'), 9, INK, 6); box(c, -17, -36, 34, 72, rgb('#cfe3ff'), 4); c.restore()
def legs(c, t, x, y, col=MAN, s=1., kick=1.):                # only the legs are still outside
    for i, sh_ in enumerate((RUN, RUN)):
        a = .35 + .55*math.sin(t*15 + i*2.4)*kick; hx, hy = x + 46*i, y; kx, ky = hx + 150*math.sin(a - .7)*s, hy - 150*math.cos(a - .7)*s; fx, fy = kx + 150*math.sin(a + .75)*s, ky - 150*math.cos(a + .75)*s; cc = col if i else mixc(col, (.3, .32, .42, 1), .5); [ln(c, [(hx, hy), (kx, ky), (fx, fy)], w_, q) for w_, q in ((50, INK), (38, cc))]; c.save(); c.translate(fx, fy); c.rotate(a + .75 - .2); c.translate(-fx, -fy); shoe(c, (fx, fy), 560, sh_); c.restore()
CAMX = 0
def s1(c, t):                                                # 0 it is chewing
    DAY[0] = None; q = t; ch = .55 + .45*math.sin(t*2*PI/(2*B)); c.save(); dx, dy = hh(t, 5); ca(c, lerp(10, 0, q/1.6) + dx, -330 + dy, lerp(1.50, 1.36, eout(q/1.4))); room_(c, t, 0, 1.); act(c, lambda k: sofa(k, 0, 0, 1.12, t, ch, 1., -1., None, 1, look=(.4*math.sin(t*5), .8), tongue=1.), rim=(*TVB[:3], .7), d=(-6, 6)); act(c, lambda k: (legs(k, t, 20, -150 - 40*ch), ln(k, [(-90, -170), (-150 - 20*math.sin(t*11), -330)], 46, INK), ln(k, [(-90, -170), (-150 - 20*math.sin(t*11), -330)], 34, MAN), tel(k, -160 - 20*math.sin(t*11), -380, 1.2, -.3 + .2*math.sin(t*11))), rim=(*TVB[:3], .7), d=(-6, 6))
    c.save(); c.scale(1.12, 1.12); up = 150*ch*.55; [box(c, q_, -222 - up, 258, 66, mixc(VEL, W1, .16), 28, INK, 10) for q_ in (-262, 4)]; c.restore(); [dust(c, 60*math.sin(i*3), -170, t, i*2*B + .1, 8, i, (.8, .7, 1, 1), 160, .6, 0, .35) for i in range(4)]; c.restore(); cap(c, t, [("The sofa was ", W1), ("eating", TNG), (" him.", W1)], -.2, 1.72, 1560, 100)
S2 = 1.76
def s2_(c, t):                                               # Monday
    DAY[:] = ['MON', -60]; q = t - S2; fall = ein(seg(q, .15, .55)); land = t - (S2 + .55); sq = math.exp(-5*land)*math.cos(land*16) if land > 0 else 0; c.save(); dx, dy = hh(t, 4); ca(c, dx, -360 + dy, lerp(1.10, 1.30, ease(q/1.9))); room_(c, t, .8, .3); f = F(o=.9, m=.9, happy=1.*(land > .1), bh=.4)
    def who(k): me(k, lerp(330, 10, fall), lerp(-60, -196 + 24, fall) - 210*math.sin(PI*fall), blend(P(UP, lean=.2), P(SOF, lean=-.25), fall), f, 1, 560, t, sh=False)
    act(c, lambda k: sofa(k, 0, 0, 1., t, .0, .35 if land < .2 else lerp(.35, .8, seg(land, .3, .8)), .8, who, 1, look=(.2, -.9 if land > .4 else 0), sq=sq, clip_=fall > .85), rim=(1, .95, .8, .8), d=(-6, -5), cast=(960 + 360*1.3, .5, .2, .25)); dust(c, 0, -200, t, S2 + .55, 12, 2, (1, .95, .9, 1), 240, .7, 0, .4); c.restore(); cap(c, t, [("Monday. ", GOLD), ("\"Just 5 minutes.\"", W1)], S2 + .1, T3 - .03, 1560, 84)
T3 = b(-24)                                                  # 3.75
STEP = [b(-24), b(-20.5), b(-17), b(-14)]                    # Tue, Thu, Sunday, a month
def s3(c, t):                                                # deeper and deeper; the light runs, the dust settles
    k = max(i for i in range(4) if t >= STEP[i]); q = t - STEP[k]; DAY[:] = [('TUE', 'THU', 'SUN', ('JAN', 'FEB', 'MAR', 'APR', 'MAY', 'JUN', 'JUL', 'AUG', 'SEP')[int(q*6.5) % 9])[k], (-60, 90, -60, -60)[k]]; sink = [60, 128, 205, 292][k] + [58, 66, 74, 60][k]*ease(q/1.4); cyc = .5 + .5*math.cos(t*[2.2, 3.2, 4.6, 7.][k]); L = [.5*cyc, .62*cyc, .72*cyc, .8*cyc][k]; d = [.15, .45, .75, 1.][k]; z = [1.22, 1.16, 2.35, 1.86][k] + [.05, .04, .16, .05][k]*q; c.save(); dx, dy = hh(t, 3); ca(c, [0, 330, 6, 0][k] + dx, [-370, -350, -330, -392][k] + dy, z); dr = seg(q, .15, .35)*(k == 1); room_(c, t, L, 1 - L, d, door=dr)
    if k == 1: act(c, lambda k_: buddy(k_, 690, 0, P(UP, n=(.24, -.20 + .06*math.sin(t*14))), F(o=1.1, m=.8, mo=.4), -1, 520, t), rim=(1, .9, .6, .8), d=(6, -5))
    f = [F(o=.75, m=.5, ly=.9, lx=.3), F(o=.65, m=.3, ly=.9, lx=.3 if q < .5 else 0), F(o=.5, m=.1, ly=.9), F(o=.40, m=-.1, ly=.5)][k]
    def who(k_): me(k_, 10, -196 + sink, P(SOF, n=(.20, .04 - .05*k), f=(.17, .06 - .05*k)), f, 1, 560, t, sh=False, label='YOU' if k < 2 else None); tel(k_, 128, -330 + sink*.55, 1.15, .25)
    act(c, lambda k_: sofa(k_, 0, 0, 1., t, .0, [.8, .9, 1., 1.][k], [.5, .7, .9, 1.][k], who, 1, look=(.3*math.sin(t*2), .9)), rim=(*mixc(TVB, (1, .95, .8, 1), L)[:3], .8), d=(-6, 5)); c.restore(); cap(c, t, [[("Tuesday. ", GOLD), ("\"5 more minutes.\"", W1)], [("\"You coming?\"  ", rgb('#a8eebb')), ("\"5 minutes.\"", W1)], [("Sunday. ", GOLD), ("\"5 more...\"", W1)], [("\"5... m...\"", W1)]][k], STEP[k] + .02, ([*STEP[1:], T4][k]) - .03, 1560, 84)
T4 = b(-11)                                                  # 9.84 gulp
def s4(c, t):
    DAY[0] = None; q = t - T4; g = seg(q, 0, .45); c.save(); sx, sy = shk(t, T4 + .45, 30, 6); ca(c, sx, -330 + sy, lerp(1.5, 1.25, ease(q/1.4))); room_(c, t, .0, 1 - g, 1.); op = math.sin(PI*g) if g < 1 else (.35*math.sin(PI*seg(q, .95, 1.25)) if q > .95 else 0)
    def who(k): g < .6 and me(k, 10, -196 + lerp(352, 640, g/.6), P(SOF, n=(.10, -.32), f=(-.05, -.34)), F(o=1.3, b=1., m=-.5, mo=.8), 1, 560, 0, sh=False)
    act(c, lambda k: sofa(k, 0, 0, 1.12, t, op, .1 if .5 < q < .95 else 1., 1., who, 1, sq=math.exp(-5*max(0, q - .45))*math.cos((q - .45)*16) if q > .45 else 0, tongue=1.), rim=(*TVB[:3], .7), d=(-6, 6)); q > 1. and tel(c, 60 + 900*(q - 1.), -190 - 900*(q - 1.) + 1900*(q - 1.)**2, 1.1, 7*(q - 1.)); c.restore(); cap(c, t, "GULP.", T4 + .45, T4 + .95, 1560, 140); cap(c, t, "*burp*", T4 + 1.0, T5 - .02, 1560, 110)
T5 = b(-8)                                                   # 11.25 inside
def belly(c, t, dx=0., glow=.5):
    vgrad(c, 0, 0, W, H, [(0, rgb('#12040f')), (.5, rgb('#4a0f34')), (1, rgb('#1a0614'))]); c.save(); c.translate(dx, 0)
    for i in range(9): y = 160 + i*200 + 14*math.sin(t*2 + i); [ln(c, [(s_x, y - 90), (s_x + s_*(170 + 50*math.sin(i*1.7)), y), (s_x, y + 90)], 70, mixc(rgb('#6a1a48'), rgb('#2a0a20'), .3 + .3*math.sin(i))) for s_, s_x in ((1, -60), (-1, W + 60))]
    c.restore()
def other_(c, i, x, y, s, t, f, beard=False, col=None):
    s < 2 and (box(c, x - 210*s, y - 4, 420*s, 26*s, rgb('#8a2458'), 12*s, INK, 7))
    J = me(c, x, y, P(hip=.12, lean=.22, n=(.17, .12), f=(.15, .14), nf=(.26, .10), ff=(.22, .02), head=.35), f, 1 if x < W/2 else -1, 560*s, t, col=col or mixc(PC[i], rgb('#4a3a52'), .5), sh=False, label='SINCE 1987' if beard else None)
    fx = 1 if x < W/2 else -1; tel(c, x + fx*120*s, y - 190*s, .95*s, .2*fx)
    if beard:
        hx, hy = J['head']; r = .095*560*s; pts = [(-.10, .72, .34), (.30, .86, .40), (.70, .70, .34), (.05, 1.15, .40), (.52, 1.20, .42), (.18, 1.62, .38), (.45, 1.72, .32), (.32, 2.10, .24)]
        for g_, cc in ((9, INK), (0, rgb('#d8d8e0'))): [circ(c, hx + fx*px*r, hy + py*r, pr*r + g_, cc) for px, py, pr in pts]
        ln(c, [(hx + fx*.10*r, hy + .52*r), (hx + fx*.32*r, hy + .46*r), (hx + fx*.56*r, hy + .52*r)], .10*r, INK)
def s5(c, t):
    q = t - T5; belly(c, t); land = q - .3; r = random.Random(4)
    act(c, lambda k: [other_(k, i, x, y, s, t, F(o=.35, m=.1, ly=.9)) for i, (x, y, s) in enumerate(((190, 760, .52), (880, 800, .52), (120, 1080, .72), (960, 1120, .74)))], rim=(*TVB[:3], .8), d=(5, -4)); 1.2 < q < 2.4 and kid_(c, 540, 700, .42, 1, t, F(o=1.2, b=.6, m=-.2)); vgrad(c, 0, 1330, W, 590, [(0, rgb('#5a1640')), (1, rgb('#1a0614'))]); ln(c, [(-20, 1334), (300, 1318), (800, 1340), (1100, 1322)], 10, INK)
    if q < 1.7: y = lerp(-300, 1420, ein(q/.3)) if q < .3 else 1420; act(c, lambda k: me(k, 540, y, P(FLAT, rot=0) if q < .3 else blend(P(FLAT), P(KNEE, head=-.1), ease(seg(q, .5, .9))), F(o=1.3, b=.9, m=-.4, mo=.5, lx=math.sin(t*6), ly=-.4), 1, 760, 0, sh=False), rim=(*TVB[:3], .8), d=(6, -5)); dust(c, 540, 1420, t, T5 + .3, 14, 2, (.9, .6, .8, 1), 260, .8, 0, .4); cap(c, t, [("He wasn't the ", W1), ("first.", TNG)], T5 + .45, T5 + 1.68, 1660, 92)
    else:                                                    # the old man
        e = q - 1.7; belly(c, t); act(c, lambda k: other_(k, 0, 400, 1900, 2.7, t, F(o=.9, m=-.2, lx=lerp(0, 1, seg(e, .1, .3)), b=.8, mo=.4*(math.sin(t*15) > 0)*(.2 < e < 1.5)), True, rgb('#a59db0')), rim=(*TVB[:3], .8), d=(9, -7)); side(c, TVB, .20, False, 700); cap(c, t, "\"I was starting", T5 + 1.85, D - .04, 1580, 96); cap(c, t, [("Monday", GOLD), (" too.\"", W1)], T5 + 2.3, D - .04, 1700, 110)
# ---- D : out
def sD(c, t):
    if t < b(3):                                             # he lets the phone go and ties his shoes
        q = t - D; belly(c, t); side(c, (1, .8, .3), .16, True); act(c, lambda k: (k.save(), ca(k, 40, -1850, 1.02 + .10*q), me(k, 0, 0, STAND, F(o=1.1, b=-1.3, m=-.5, lx=.6), 1, 2150, 0, sh=False), k.restore()), rim=(1, .85, .5, .9), d=(9, -8)); e = q; tel(c, 860, 900 + 1500*e*e*2 - 300*e, 3., .3 + 3*e); flash(c, t, D, .8, .16); cap(c, t, "\"No.\"", D + .1, b(3) - .02, 1400, 170)
    elif t < b(10):                                          # up the throat, the walls close in
        q = t - b(3); vgrad(c, 0, 0, W, H, [(0, rgb('#ffcf8a')), (.18, rgb('#a03a5a')), (.6, rgb('#3a0c2a')), (1, rgb('#12040f'))]); off = q*1500; sq = 60 + 60*math.sin(t*2*PI/(2*B))
        for i in range(-1, 9): y = (i*260 + off) % 2340 - 210; [ln(c, [(s_x, y - 120), (s_x + s_*(150 + sq + 40*math.sin(i*2.1)), y), (s_x, y + 120)], 90, mixc(rgb('#8a2458'), rgb('#4a1236'), .5 + .5*math.sin(i*1.3))) for s_, s_x in ((1, -60), (-1, W + 60))]
        up = (t - b(3))/(B); lr = 1 if int(up) % 2 == 0 else -1; u = up % 1; x = 540 + lr*lerp(-215, 215, ease(u)); y = 1330 - 300*math.sin(PI*u) - 45*q; act(c, lambda k: me(k, x, y, P(hip=.55, lean=.35, n=(.28, -.22), f=(.05, -.30), nf=(.16, .42), ff=(-.22, .20 + .1*math.sin(u*6))), F(o=1.1, b=-1.2, m=-.4, mo=.4), lr, 640, 0, sh=False), rim=(1, .85, .5, .95), d=(0, -10)); [burst(c, 540 - (1 if j % 2 == 0 else -1)*250, 1100, t, b(3 + j), (1, .7, .8, 1), 260, 12, j, .3) for j in range(1, 7)]; speed_up(c, t); cap(c, t, [("The way out ", W1), ("is up.", GOLD)], b(3.2), b(9.6), 1700, 92)
    else:                                                    # b10: he bursts through the teeth
        q = t - b(10); c.save(); sx, sy = shk(t, b(10), 44, 5); ca(c, 60*q + sx, -360 + sy, 1.18); room_(c, t, .15, .6, .8); act(c, lambda k: sofa(k, 0, 0, 1.12, t, 1.1*math.exp(-1.6*q), 1.2, -.6, None, 1, look=(1, -1), tongue=1.), rim=(*TVB[:3], .7), d=(-6, 6)); u = seg(q, 0, .75); act(c, lambda k: me(k, lerp(0, 430, u), 40 - 60*(1 - u) - 560*math.sin(PI*lerp(.18, 1, u)), blend(P(CHEER, hip=.6, nf=(.12, .30), ff=(-.2, .22)), P(KNEE, lean=.4), seg(u, .7, 1)), F(o=1.2, b=-1., m=.2, mo=.7), 1, 560, 0, sh=u > .9), rim=(1, .85, .5, .95), d=(-6, -8)); debris(c, 20, -160, t, b(10), 26, 2, rgb('#fff6df'), 900, 40, 40, 1.4, .1); debris(c, 0, -200, t, b(10), 40, 3, rgb('#e8dcff'), 700, 30, None, 1.6, 0, 700); c.restore(); burst(c, 540, 1130, t, b(10), (1, 1, 1, 1), 800, 24, 3, .4); flash(c, t, b(10), .7, .12)
def speed_up(c, t):
    r = random.Random(5)
    for i in range(26): x = r.uniform(60, W - 60); y = (t*r.uniform(2400, 4200) + r.uniform(0, 2400)) % 2500 - 300; ln(c, [(x, y), (x, y + r.uniform(120, 330))], r.uniform(2, 5), (1, .9, .8, .22))
T7 = b(12)
def s7(c, t):                                                # 20.6 it runs after him - and gets stuck in the front door
    q = t - T7; hit, kk = b(16), b(17.3); X = K(t, [(T7, -120.), (b(15), 500., lin), (b(15.7), 300., eout), (b(18), 300.)]); sx_ = K(t, [(T7, -760.), (b(15), 60., lin), (hit, 690., ein), (kk, 690.), (b(18), 1300., ein)]); hop = 330*math.sin(PI*seg(t, b(14.6), b(15.7))); c.save(); shx, shy = shks(t, [(hit, 40, 5), (kk, 30, 7)]); ca(c, lerp(-60, 480, ease(q/1.7)) + shx, -370 + shy, 1.14); room_(c, t, .15, .3, .8, door=1.); gal = abs(math.sin(t*2*PI/(2*B))); stuck = hit <= t; wob = math.sin(t*38)*(stuck and t < kk)
    def sf(k): k.save(); k.translate(sx_, 20 - 90*gal*(t < b(15))); k.scale(.50 if stuck else 1.05, 1.22 if stuck else 1.05); sofa(k, 6*wob, 0, 1., t, (.55 + .45*math.sin(t*14)) if not stuck else .25, 1.25, -1. if not stuck else .8, None, 1, walk=t*16 if t < hit else t*30, lean=-.10*gal*(not stuck), look=(1, 0) if not stuck else (-1, 0), tongue=1.); k.restore()
    def hm(k): pz = gait(X + 2000, 550, True) if t < b(14.6) else (THROWN if t < b(15.7) else (P(UP) if t < kk - .15 else P(UP, hip=.45, lean=-.5, n=(-.2, .1), f=(-.22, .06), nf=(.42, .42), ff=(-.04, 0)))); me(k, X, 40 - hop, P(pz, rot=0) if hop else pz, F(o=1.25, b=.5, m=-.3, mo=.6) if t < b(15.7) else F(o=1., b=-1.2, m=.5), 1, 560, 0, sh=hop < 10)
    act(c, lambda k: ((hm(k), sf(k)) if t < b(14.6) else (sf(k), hm(k))), rim=(1, .8, .5, .85), d=(7, -6)); [dust(c, sx_ - 200, 20, t, T7 + .47*j, 10, j, (.8, .7, .9, 1), 170, .7, -200, .4) for j in range(3)]; stuck and [box(c, *q_, rgb('#3b2f5e'), 0, INK, 7) for q_ in ((534, -648, 26, 688), (820, -648, 26, 688))]; burst(c, 560, -300, t, hit, W1, 420, 18, 1); burst(c, 520, -200, t, kk, W1, 360, 16, 2); c.restore(); cap(c, t, [("\"Come ", W1), ("back!", TNG), ("\"", W1)], T7 + .1, b(15.6), 420, 110); cap(c, t, "STUCK.", hit + .05, kk, 420, 130)
T8 = b(18)
def street_(c, t, L):
    m = lambda a, b_: mixc(rgb(a), rgb(b_), L); vgrad(c, -1500, -1700, 3000, 1700, [(0, m('#0f1a3a', '#5f9fdc')), (1, m('#3a3560', '#ffe3b0'))]); box(c, -1500, -1000, 1180, 1010, m('#4a2f4a', '#c98a6a'), 0, INK, 9); [box(c, -1440 + 190*i, -900 + 260*j, 110, 160, m('#ffd98a', '#9fc4e6'), 5, INK, 7) for i in range(6) for j in range(3)]; box(c, -330, -560, 220, 570, m('#6b4030', '#8d5a44'), 6, INK, 9); circ(c, -140, -270, 10, GOLD); box(c, -1500, -4, 3000, 60, m('#4a4660', '#cfc4b8'), 0, INK, 7); vgrad(c, -1500, 56, 3000, 900, [(0, m('#262338', '#6f6a78')), (1, m('#0d0b18', '#3a3644'))]); ln(c, [(380, 0), (380, -820)], 16, m('#1a1630', '#4a4a5a')); box(c, 330, -850, 100, 44, m('#ffe08a', '#8a8a96'), 10, INK, 7); L < .6 and cone(c, 380, -806, 40, 40, 260, (1, .85, .5), .30*(1 - L))
def free_(k): ln(k, [(-110, -60), (-110, 70)], 16, INK); ln(k, [(-110, -60), (-110, 70)], 8, rgb('#a5713f')); box(k, -206, -160, 192, 108, rgb('#f0e4d2'), 6, INK, 8); text(k, "FREE", -110, -80, 78, rgb('#d8232f'), font="Anton", sp=5, out=0)
def s8(c, t):                                                # out on the kerb; morning
    q = t - T8; L = ease(seg(q, .5, 1.6)); c.save(); dx, dy = hh(t, 4); ca(c, lerp(150, 90, q/3.) + dx, -330 + dy, 1.16); street_(c, t, L); X = K(t, [(T8, -210.), (b(20), -210.), (b(24.5), 760., lin)]); land = q; kick = q < .5
    act(c, lambda k: (me(k, -150, 10, P(PUNCH, n=(.34, .04), f=(.32, .08)) if q < .35 else P(UP, n=(.10, .10), f=(.02, .12)), F(o=1.1, b=-1., m=-.3), 1, 540, t) if t < b(20) else None, sofa(k, lerp(-40, 210, eout(q/.4)), 40, .92, t, 0, .55 if L < .5 else .9, -.2 if L < .5 else 0, None, 1, look=(-1, .3), sq=math.exp(-5*q)*math.cos(q*18)), free_(k) if q > .7 else None), rim=(*mixc((1, .85, .5, 1), (1, .95, .8, 1), L)[:3], .85), d=(6, -6), cast=(960 + (330 + 50)*1.16, -.6, .22, .35*L)); t >= b(20) and act(c, lambda k: me(k, X, 90, gait(X + 900, 560, True), F(o=1., m=.8, happy=1.), 1, 560, t, shoes=rgb('#ff6a3c')), rim=(1, .95, .8, .9), d=(-6, -5), cast=(960 + 420*1.16, -.6, .22, .4)); c.restore(); cap(c, t, [("Out.", GOLD)], T8 + .05, b(20) - .05, 1560, 140); cap(c, t, [("Now he ", W1), ("runs", GOLD), (" on Mondays.", W1)], b(20), T9 - .03, 1560, 84)
T9 = b(24.5)                                                 # 26.5 the next one
def s9(c, t):
    q = t - T9; c.save(); dx, dy = hh(t, 4); ca(c, lerp(150, 205, ease(q/2.4)) + dx, lerp(-330, -300, ease(q/3)) + dy, lerp(1.16, 1.62, ease(seg(q, .9, 3.2)))); street_(c, t, lerp(1, .55, ease(q/3))); sit = ein(seg(q, 1.0, 1.4)); X = K(t, [(T9, 760.), (T9 + 1., 420., lin), (T9 + 1.4, 215., ease)]); g = seg(q, 2.2, 3.)
    def who(k): pal(k, 0, (X - 210)/.92, (lerp(0, -196 + 30 + 120*g, sit) - 230*math.sin(PI*sit))*1., blend(gait(1000 - X, 540), SOF, sit), F(o=1.2 if q < .9 else .7, m=.9, mo=.4*(.2 < q < .8), ly=.8 if sit >= 1 else 0), -1 if sit < .9 else 1, 560, t)
    act(c, lambda k: (sofa(k, 210, 40, .92, t, 0 if q < 2.9 else .5*seg(q, 2.9, 3.3), 1.05 if q > 1.6 else (.1 if q < 1. else .5), 1. if q > 1.5 else 0, who, 1, look=(0, -.9 if q < 2.3 else .9), sq=math.exp(-5*max(0, q - 1.4))*math.cos((q - 1.4)*16) if q > 1.4 else 0), free_(k)), rim=(1, .9, .7, .85), d=(6, -6)); c.restore(); cap(c, t, "\"Ooh. Free sofa.\"", T9 + .1, T9 + 1.35, 1560, 96); cap(c, t, [("\"Just ", W1), ("5 minutes.", TNG), ("\"", W1)], T9 + 1.6, DUR - .05, 1560, 104)
SH = [(0, s1), (S2, s2_), (T3, s3), (T4, s4), (T5, s5), (D, sD), (T7, s7), (T8, s8), (T9, s9)]
CUTS[:] = [(S2, 'l'), (T3, 'z'), (STEP[1], 'r'), (STEP[2], 'l'), (STEP[3], 'z'), (T5, 'u'), (T5 + 1.7, 'l'), (b(3), 'u'), (T7, 'l'), (T8, 'l'), (T9, 'l')]
CUTS.clear(); draw = timed(shots(SH)); ED.HITS = [T4 + .45, b(10), b(17.3)]; ED.BEAT = B; ED.DROP = 0.; ED.END = 999
def snd(out):
    s = Snd(DUR); [s.evs([('thud', 2*B*i + .3, .6), ('click', 2*B*i + .32, .5)]) for i in range(2)]; s.evs([('whoosh', S2 + .1, .6), ('thud', S2 + .55, .8), ('pop', S2 + .57, .6)]); [s.evs([('whoosh', x, .5), ('pop', x + .1, .4)]) for x in STEP]; s.ev('door', STEP[1] + .2, .6)
    s.tone(T4 + .1, .5, 200, 60, .7, dec=3.); s.evs([('thud', T4 + .45, 1.), ('impact', T4 + .45, .6)]); s.tone(T4 + 1.0, .45, 95, 70, .55, 'sq', 2.5); s.evs([('whoosh', T5, .6), ('thud', T5 + .3, 1.), ('whoosh', T5 + 1.7, .4), ('riser', D - 1., .8), ('impact', D, 1.), ('thud', D + .7, .4), ('clank', D + .72, .4)]); s.noise(T5, D, .05, 60, 260)
    [s.evs([('thud', b(3 + j), .7), ('swoosh_up', b(3 + j) + .05, .35)]) for j in range(7)]; s.evs([('riser', b(8), .5), ('impact', b(10), 1.), ('clank', b(10), .8), ('whoosh', T7, .6)]); [s.ev('thud', T7 + .47*j, .8) for j in range(4)]; s.evs([('swoosh_up', b(14.6), .6), ('impact', b(16), .9), ('door', b(16), .9), ('thud', b(17.3), 1.), ('impact', b(17.3), .7), ('thud', T8, .8), ('whoosh', T8, .7), ('ding', b(20), .3), ('whoosh', T9, .4), ('thud', T9 + 1.4, .7), ('pop', T9 + 1.42, .6)]); [s.ev('step', b(20) + .24*j, .5) for j in range(9)]; [s.ev('step', T9 + .28*j, .5) for j in range(4)]
    s.mix('a7f71', 29.87 - D, out, [(0, 1.), (12.6, 1.), (13.2, 1.3), (14.8, 1.4), (15, 1.), (DUR, 1.)])
main(draw, DUR, '4 - The Sofa Was Eating Him', snd)
