"""DAY 1. | An Animated Short Film. 2:00, 16:9. EMPIRE (full track, drops 21.2 / 45.4 / 79.55)"""
from sets import *
DUR = 121.; HM = 560; LAV = rgb('#7a5cd6'); KID = rgb('#ffd166')
D1, D2, D3 = 21.2, 45.4, 79.55
# ---------- day counter ----------
def day(t):
    if t < 21.2: return 1
    if t < 45.4: return K(t, [(21.2, 1.), (44.6, 46., lin)])
    if t < 62.0: return K(t, [(45.4, 47.), (60.0, 100., lin)])
    if t < 67.4: return 100
    if t < 69.4: return K(t, [(67.4, 100.), (69.2, 0., ein)])
    if t < 79.3: return 0
    if t < 106: return K(t, [(79.55, 1.), (105.2, 365., lin)])
    return 365 if t < 116.2 else 366
# ---------- comfort ----------
def comfort(c, x, y, h, pose, face=1, a=1., rot=0., name=True):
    if a > .9 and abs(rot) < .1: shadow(c, x, y, h)
    J = man(c, x, y, h, P(pose, rot=rot), face, col=LAV, far=rgb('#4b3796'), label="COMFORT" if name else None, lab_col=rgb('#d9ccff'), lsize=44, eyes=(1, 1, 1, 1), lw=.115, a=a); return J
# ---------- bedroom ----------
def bedroom(c, cam, light, t, box_=False):
    """light 0 night .. 1 morning"""
    z = cam.z; c.save(); cam.apply(c); x0 = cam.x - 1300/z; ww = 2600/z; m = lambda a, b: mixc(rgb(a), rgb(b), light)
    vgrad(c, x0, -1700, ww, 1700, [(0, m('#0e1330', '#4a4f8c')), (.6, m('#1a2250', '#8a6f9e')), (1, m('#29336a', '#c98f8c'))])
    box(c, 330, -760, 420, 380, m('#0b1026', '#f6b98a'), 6, m('#36427a', '#6a4d74'), 16); c.save(); c.rectangle(338, -752, 404, 364); c.clip(); vgrad(c, 338, -752, 404, 364, [(0, m('#0a1030', '#6f7fc4')), (1, m('#2a3c78', '#ffd09a'))])
    if light < .5: r = random.Random(3); [circ(c, r.uniform(340, 740), r.uniform(-750, -520), r.uniform(1, 3), (1, 1, 1, .8*(1 - light*2))) for _ in range(40)]
    c.set_source_surface(S('night' if light < .5 else 'dawn')['mid'], 0, -780); c.paint(); c.restore(); c.set_source_rgba(*m('#36427a', '#6a4d74')); c.set_line_width(9); c.move_to(540, -760); c.line_to(540, -380); c.stroke()
    if light > .3: poly(c, [(330, 0), (750, 0), (560, 330), (20, 330)], (1, .85, .6, .16*light))
    pass
    vgrad(c, x0, -30, ww, 40, [(0, m('#151b3d', '#6a4d74')), (1, m('#0e122b', '#4d3858'))]); vgrad(c, x0, 8, ww, 900, [(0, m('#4a3a52', '#a5786c')), (.4, m('#2c2338', '#6b4b50')), (1, m('#120e1c', '#38262e'))]); k = math.floor(x0/260)
    while k*260 < x0 + ww: c.set_source_rgba(0, 0, 0, .14); c.set_line_width(5); c.move_to(k*260, 8); c.line_to(k*260 - 120, 600); c.stroke(); k += 1
    # shelf, wardrobe
    box(c, 900, -640, 330, 650, rgb('#6b4438'), 8, INK, 9); c.set_source_rgba(*INK); c.set_line_width(7); c.move_to(1065, -636); c.line_to(1065, 4); c.stroke(); circ(c, 1044, -310, 10, GOLD); circ(c, 1086, -310, 10, GOLD)
    if box_: box(c, 960, -720, 190, 84, rgb('#b98a5a'), 6, INK, 7); text(c, "OLD ME", 1055, -662, 40, INK, font="Anton", out=0)
    c.restore()
BX = -480                                                    # bed centre
def bed(c, t, front=False, lump=0.):
    if not front: box(c, BX - 330, -330, 50, 350, rgb('#4a3148'), 8, INK, 8); box(c, BX - 310, -150, 640, 120, rgb('#dfe4f4'), 26, INK, 8); box(c, BX - 290, -200, 180, 72, rgb('#f4f6ff'), 28, INK, 7)
    else:
        c.move_to(BX - 120, -30); c.curve_to(BX - 130, -190 - lump, BX - 20, -200 - lump, BX + 90, -178 - lump*.5); c.curve_to(BX + 200, -170, BX + 300, -190, BX + 336, -140); c.line_to(BX + 340, -20); c.close_path(); c.set_source_rgba(*rgb('#3d57a0')); c.fill_preserve(); c.set_source_rgba(*INK); c.set_line_width(8); c.stroke(); box(c, BX - 312, -46, 652, 62, rgb('#4a3148'), 6, INK, 8)
def alarm(c, x, y, t, ring, s="5:00"):
    sh = 7*math.sin(t*70)*ring; c.save(); c.translate(x + sh, y); c.rotate(.03*math.sin(t*61)*ring); box(c, -95, -86, 190, 88, rgb('#20253c'), 14, INK, 8); text(c, s, 0, -18, 66, rgb('#ff5a4a') if ring or True else GOLD, font="Anton", out=0, sp=4)
    if ring:
        c.set_line_width(7); c.set_line_cap(cairo.LINE_CAP_ROUND)
        for k in range(3): r = 118 + 30*k + 20*((t*3) % 1); c.set_source_rgba(1, .55, .45, .85 - .25*k); c.new_sub_path(); c.arc(0, -44, r, -.5, .5); c.stroke(); c.new_sub_path(); c.arc(0, -44, r, PI - .5, PI + .5); c.stroke()
    c.restore()
def table(c): box(c, -120, -150, 200, 26, rgb('#8a5a3c'), 6, INK, 7); box(c, -100, -126, 18, 160, rgb('#6b4430'), 0, INK, 5); box(c, 42, -126, 18, 160, rgb('#6b4430'), 0, INK, 5)
LIE = P(hip=.10, lean=-1.45, n=(.02, .22), f=(.05, .2), nf=(.42, .06), ff=(.40, .08), head=.2)
SITB = P(hip=.12, lean=.05, n=(.20, .10), f=(.15, .16), nf=(.40, .06), ff=(.38, .08), head=.05)
REACH = P(hip=.12, lean=.55, n=(.35, .03), f=(.32, .08), nf=(-.30, .10), ff=(-.36, .05), head=-.2)
# ---- scene A: the first alarm (0 - 7.6) ----
CA = smooth([(0, (-280, -270, 1.22)), (1.6, (-300, -270, 1.24)), (3.4, (-330, -270, 1.30)), (5.2, (-240, -250, 1.22)), (6.4, (-90, -250, 1.24)), (7.8, (200, -260, 1.12))])
SA = shaker([(5.05, 22)])
XA = Path([(0, -470), (.6, -360), (1.5, -350), (2.0, -520), (2.6, -520), (3.1, -330), (4.0, -300), (4.5, -330), (5.05, -60), (6.4, -40), (6.9, 40), (8.2, 760)], 9)
def A(c, t):
    cam = Cam(*CA(t), *SA(t)); bedroom(c, cam, .18, t); c.save(); cam.apply(c); bed(c, t); table(c); ring = 1 if t < 5.2 else 0; alarm(c, -20, -152, t, ring)
    x = XA(t); on = 1 - ease(seg(t, 4.6, 5.0)); y = lerp(34, -150, on)
    p = seq(t, [(0, SITB), (.5, REACH), (1.4, REACH), (1.95, LIE), (2.55, LIE), (3.0, REACH), (3.9, P(REACH, lean=.75)), (4.5, P(REACH, lean=.6)), (4.8, P(THROWN, hip=.5, rot=.5)), (5.05, FLAT, ein), (5.6, FLAT), (6.1, KNEE), (6.6, UP), (6.85, lambda q: gait(XA.d(q), HM)), (9, lambda q: gait(XA.d(q), HM))])
    cx = K(t, [(0, -660.), (.6, -640.), (4.5, -650.), (5.0, -690.), (8, -690.)]); cp = seq(t, [(0, P(GRAB, hip=.30, lean=.5)), (4.5, P(GRAB, hip=.30, lean=.35 )), (4.75, P(GRAB, hip=.32, lean=-.3, n=(.1, -.3), f=(.0, -.25))), (5.4, P(UP, hip=.32, n=(.30, -.05), f=(.26, .0)))])
    comfort(c, cx, -60, 760, cp, 1)
    J = man(c, x, y, HM, p, 1, label="YOU" if t > 6.0 else None)
    if t < 4.6:                                              # its arm around him
        for ww, cc in ((72, INK), (58, LAV)): c.set_source_rgba(*cc); c.set_line_width(ww); c.set_line_cap(cairo.LINE_CAP_ROUND); c.move_to(cx + 60, -430); c.curve_to(cx + 160, -470, J['sh'][0] - 40, J['sh'][1] - 60, J['sh'][0] + 26, J['sh'][1] + 40); c.stroke()
    bed(c, t, True, lump=10); dust(c, x, 34, t, 5.05, n=14, seed=2, R=150); c.restore()
# ---- scene B: the street, day 1 to 100 ----
OB = [(29.2, 'jump', "SOFA"), (33.6, 'smash', "TOO TIRED"), (38.3, 'jump', "TOO COLD"), (42.4, 'smash', "ONE DAY OFF"), (47.9, 'punch', ""), (52.3, 'smash', "THEY LAUGH"), (56.4, 'jump', "NO TIME")]
XB = Path([(7.3, 0), (8.2, 300), (8.8, 340), (13.2, 340), (13.8, 420), (15.2, 1300), (16.6, 1980), (17.4, 2160), (21.2, 2180), (21.9, 2500), (24, 3900), (30, 8300), (40, 15800), (45.4, 20000), (52, 25800), (59, 32000), (60.4, 32900), (61., 33050), (62.8, 33050)], 63)
MB_ = [(0, 'dawn'), (18.4, 'dawn'), (19.6, 'sunset'), (21.2, 'sunset'), (22.0, 'dawn'), (25.4, 'day'), (27.6, 'day'), (29.0, 'sunset'), (30.6, 'night'), (32.2, 'rain'), (35.8, 'rain'), (37.0, 'snow'), (40.8, 'snow'), (42.0, 'day'), (46.4, 'day'), (47.8, 'sunset'), (50.2, 'sunset'), (51.6, 'night'), (54.4, 'night'), (55.8, 'dawn'), (58.4, 'dawn'), (60.0, 'rain'), (99, 'rain')]
SBK = shaker([(12.6, 14), (21.2, 14), (33.6, 24), (42.4, 24), (45.4, 14), (47.9, 26), (52.3, 24), (60.9, 28)])
runB = lambda q: gait(XB.d(q), HM, True); JMP = P(hip=.82, lean=.35, n=(.28, -.08), f=(-.25, .02), nf=(.26, .74), ff=(-.34, .64), head=-.15); SM = P(hip=.44, lean=.62, n=(.20, .06), f=(.16, .10), nf=(.22, 0.), ff=(-.34, .04), head=.05)
PLK = P(hip=.30, lean=1.12, n=(.10, .33), f=(.13, .33), nf=(-.38, .0), ff=(-.42, .0), head=-.5); PLD = P(hip=.12, lean=1.42, n=(.05, .13), f=(.08, .13), nf=(-.42, .0), ff=(-.45, .0), head=-.35)
GAS = lambda q: P(UP, hip=.44, lean=.75, n=(.10, .28), f=(.06, .28), head=.15 + .06*math.sin(q*9))
def evs(base, obs):
    K_ = []
    for tt, kd, _ in obs:
        pp = JMP if kd == 'jump' else SM if kd == 'smash' else PUNCH; w = .30 if kd == 'jump' else .22; K_ += [(tt - w, base), (tt - .05, pp), (tt + .07, pp), (tt + w + .04, base)]
    return K_
HB = [(7.3, lambda q: gait(XB.d(q), HM)), (8.6, lambda q: gait(XB.d(q), HM)), (9.1, KNEE), (9.6, PLK), (10.1, PLK), (10.7, PLD), (11.7, P(PLK, hip=.24)), (12.0, P(PLK, hip=.22 )), (12.6, FLAT, ein), (13.0, FLAT), (13.4, PUSHUP), (13.7, UP), (14.0, runB), (16.2, runB), (17.2, GAS), (18.2, GAS), (18.7, P(SIT, hip=.12, lean=.5, head=.5, nf=(.34, 0), ff=(.30, 0))), (20.0, P(SIT, hip=.12, lean=.5, head=.5, nf=(.34, 0), ff=(.30, 0))), (20.5, KNEE), (20.9, FIST), (21.15, FIST), (21.45, runB, eout)] + evs(runB, OB) + [(60.3, runB), (60.7, P(THROWN, hip=.5, rot=.4)), (60.92, FLAT, ein), (63, FLAT)]
def CB(t):
    x = XB(t); k = smoothB(t); return (x + k[0], k[1], k[2])
smoothB = smooth([(7.3, (240, -230, 1.10)), (9.0, (160, -170, 1.30)), (12.4, (130, -160, 1.42)), (14.2, (200, -230, 1.06)), (17.0, (120, -230, 1.12)), (18.6, (150, -190, 1.24)), (20.9, (90, -190, 1.46)), (21.9, (300, -250, 1.06)), (30, (330, -260, 1.04)), (45, (330, -260, 1.02)), (47.4, (330, -270, 1.08)), (52, (320, -260, 1.04)), (59, (300, -250, 1.10)), (61.2, (130, -190, 1.36)), (62.8, (110, -180, 1.46))])
def obstacles(c, t, OBS, Xf, cx):
    for i, (tt, kd, s_) in enumerate(OBS):
        ox = Xf(tt) + (130 if kd != 'jump' else 0)
        if abs(ox - cx) > 2400: continue
        if kd == 'smash':
            col = (rgb('#a5495a'), rgb('#7d5bc4'), rgb('#4f77b8'))[i % 3]
            if t < tt:
                for r_ in range(8):
                    for k in range(3): box(c, ox + k*62 - (31 if r_ % 2 else 0), -78*(r_+1) + 34, 60, 76, mixc(col, mixc(col, (0, 0, 0, 1), .3), ((r_*5+k*3) % 7)/7), 5, INK, 5)
                text(c, s_, ox + 60, -640, 60, mixc(col, (1, 1, 1, 1), .6), font="Anton", sp=4)
            burst(c, ox + 60 + 700*(t - tt), -360, t, tt, mixc(col, (1, 1, 1, 1), .5), 420, seed=i); debris(c, ox + 180, -400, t, tt, n=34, seed=i, col=col, v=1250, size=62, ground=60, dirx=.9)
        elif kd == 'jump':
            if s_ == "SOFA": box(c, ox - 170, -200, 70, 220, rgb('#7a5cd6'), 24, INK, 8); box(c, ox - 160, -110, 320, 90, rgb('#8f74e6'), 20, INK, 8); box(c, ox + 110, -170, 66, 190, rgb('#7a5cd6'), 24, INK, 8)
            else: [box(c, ox + dx - 9, -160, 18, 190, rgb('#c9ccd6'), 4, INK, 5) for dx in (-90, 90)]; box(c, ox - 150, -200, 300, 92, rgb('#ff9d3b'), 10, INK, 8); text(c, s_, ox, -134, 54, INK, font="Anton", sp=3, out=0)
        elif kd == 'punch':
            dx = ox + 60
            if tt - 1.4 < t < tt: q = dx + 560*(tt - t); comfort(c, q, 20, 760, seq(t, [(tt - 1.4, lambda w: gait((tt - w)*560, 760, True)), (tt - .3, lambda w: gait((tt - w)*560, 760, True)), (tt - .05, P(GRAB, n=(.35, -.05), f=(.32, .08)))]), -1)
            elif tt <= t < tt + .9: d = t - tt; comfort(c, dx + 1500*d, 20, 760, P(THROWN, hip=.55 + 1.6*d - 2.2*d*d), -1, a=1 - seg(d, .45, .9), rot=-9*d, name=False)
            burst(c, dx + 700*(t - tt), -390, t, tt, rgb('#d9ccff'), 420, seed=i)
CR = [rgb('#ff7a59'), rgb('#4fb4ff'), rgb('#6fd39a'), rgb('#ff8fb8')]
def bus(c, x, t, laugh=True, empty=False):
    y = -5*abs(math.sin(t*11)); shade(c, x + 460, 60, 560, (0, 0, 0), .45, ry=30)
    for i in range(4):
        if not empty: l = .04*math.sin(t*16 + i*2)*laugh; man(c, x + 190 + i*190, y - 150, 430, P(SIT, hip=.12, lean=-.05 + l, n=(.26, -.10 + l) if laugh else (.2, .1), f=(.18, .12), head=-.15 + 3*l), -1 if laugh else 1, col=CR[i], lw=.062)
    c.save(); c.translate(x, y); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); rr(c, 0, -560, 960, 560, 44)
    for i in range(4): rr(c, 84 + i*200, -470, 176, 190, 18)
    c.set_source_rgba(*rgb('#f2b632')); c.fill_preserve(); c.set_fill_rule(cairo.FILL_RULE_WINDING); c.set_source_rgba(*INK); c.set_line_width(9); c.stroke()
    for i in range(4): rr(c, 84 + i*200, -470, 176, 190, 18); c.set_source_rgba(.8, .93, 1, .16); c.fill()
    box(c, 0, -230, 960, 26, rgb('#d8942a'), 0); box(c, 924, -150, 34, 50, rgb('#fff3c4'), 8, INK, 5)
    for wx in (190, 770): circ(c, wx, 0, 74, INK); circ(c, wx, 0, 38, rgb('#8d93a5')); c.set_source_rgba(*INK); c.set_line_width(8); [(c.move_to(wx + 36*math.cos(x/74. + k*PI/3), 36*math.sin(x/74. + k*PI/3)), c.line_to(wx - 36*math.cos(x/74. + k*PI/3), -36*math.sin(x/74. + k*PI/3)), c.stroke()) for k in range(3)]
    c.restore()
def weather(c, t, M):
    m, n, u = modes(t, M); f = lambda q: 1 if m == n == q else u if n == q else 1 - u if m == q else 0
    f('rain') > 0 and rain(c, t, .55*f('rain'), n=230); f('snow') > 0 and snow(c, t, .95*f('snow'), n=190)
def B(c, t):
    m, n, u = modes(t, MB_); cx, cy, z = CB(t); cam = Cam(cx, cy, z, *SBK(t)); city(c, cam, m, n, u); c.save(); cam.apply(c); lamps(c, Cam(cx, cy, z), n if u > .5 else m)
    x = XB(t); p = seq(t, HB); obstacles(c, t, OB, XB, cx)
    if 14.6 < t < 18.6: bx = XB(15.4) - 1700 + 1050*(t - 14.6); bus(c, bx, t); text(c, "HA HA HA", bx + 480, -640, 76, rgb('#fff2b8'), font="Anton", sp=8, scale=1 + .06*math.sin(t*17))
    shadow(c, x, 36, HM, .5 if p['hip'] < .6 else .25)
    if t > 21.5 and t < 60:
        for k, a_ in ((.09, .10), (.045, .18)): man(c, XB(t-k), 36, HM, seq(t-k, HB), 1, a=a_, outline=False)
    man(c, x, 36, HM, p, 1, label="YOU" if not (12.4 < t < 13.3 or t > 60.6 or 9.4 < t < 12.4) else None)
    if 9.6 < t < 12.7: text(c, "0" if t < 11.9 else "1/2", x + 150, -360, 96, (1, 1, 1, .95), font="Anton", sp=3)
    if 26. < t < 27.9: a = back(seg(t, 26., 26.2))*(1 - seg(t, 27.6, 27.9)); text(c, "5 KM", x + 40, -720, 90, GOLD, font="Anton", scale=max(a, .01), a=min(1, a))
    if 43.6 < t < 45.3: a = back(seg(t, 43.6, 43.8))*(1 - seg(t, 45., 45.3)); text(c, "10 KM", x + 40, -720, 90, GOLD, font="Anton", scale=max(a, .01), a=min(1, a))
    dust(c, x, 36, t, 12.6, n=14, seed=2, R=150); dust(c, XB(60.92) + 60, 36, t, 60.92, n=20, seed=3, R=200, col=(.6, .68, .8, 1))
    for k in range(160): tt = 21.4 + k*.25; tt < min(t, 60) and t - tt < .5 and dust(c, XB(tt) - 40, 36, t, tt, n=5, seed=k, R=55, life=.45, col=(.8, .78, .85, 1))
    c.restore(); weather(c, t, MB_)
    21.4 < t < 60 and speedlines(c, t, .16, seed=3)
# ---- scene C: he stops (62.8 - 79.55) ----
CC = smooth([(62.4, (-330, -240, 1.16)), (66, (-340, -240, 1.26)), (69.6, (-300, -250, 1.30)), (71.4, (60, -270, 1.10)), (73.4, (560, -270, 1.14)), (75.6, (470, -230, 1.34)), (78.6, (460, -240, 1.54)), (80, (460, -240, 1.6))])
XC = Path([(62.4, -520), (69.6, -520), (70.2, -180), (71.6, 200), (73.0, 700), (80, 720)], 81)
def lightC(t): return .02 if t > 69.6 else .5 + .5*math.sin((t - 62.6)*4.2) if t > 64.4 else .15
def drawing(c, x, y, s, rot=0.):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); box(c, -110, -80, 220, 160, (1, .98, .9, 1), 4, INK, 5); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(7); c.set_source_rgba(*rgb('#2f6fd6')); c.arc(-20, -22, 15, 0, 2*PI); c.stroke(); c.move_to(-20, -6); c.line_to(-20, 34); c.line_to(-38, 62); c.move_to(-20, 34); c.line_to(-2, 62); c.move_to(-20, 8); c.line_to(-48, -18); c.move_to(-20, 8); c.line_to(8, -18); c.stroke(); circ(c, 62, -34, 24, rgb('#ffcf3a')); c.set_source_rgba(*rgb('#e0475b')); c.set_line_width(6); c.move_to(48, -14); c.line_to(40, 16); c.move_to(74, -14); c.line_to(84, 16); c.stroke(); text(c, "1", 62, -22, 32, rgb('#a86a00'), font="Anton", out=0); c.restore()
def C(c, t):
    cam = Cam(*CC(t)); bedroom(c, cam, lightC(t), t, box_=t < 73.7); c.save(); cam.apply(c); bed(c, t); table(c); rg = t < 69.4 and ((t - 62.8) % 1.5) < .8; alarm(c, -20, -152, t, 1 if rg else 0, "5:00" if t < 69.5 else "2:14")
    x = XC(t); w = lambda q: P(gait(XC.d(q), HM), head=.35)
    if t < 69.8:
        off = lambda q: P(LIE, n=(.02, .22) if ((q - 62.8) % 1.5) < .3 or ((q - 62.8) % 1.5) > .8 else (.05, .2)); comfort(c, -690, -50, 760, P(GRAB, hip=.27, lean=.45, n=(.26, .16 + .01*math.sin(t*3)), f=(.25, .2)), 1); man(c, x + 40, -150, HM, P(LIE, head=.2), 1); bed(c, t, True, lump=14)
        q = seg(((t - 62.8) % 1.5), .5, .8)*(1 - seg(((t - 62.8) % 1.5), .9, 1.3))          # a hand kills the alarm every morning
        if q > 0 and t < 69.2:
            for ww, cc in ((66, INK), (52, LAV)): c.set_source_rgba(*cc); c.set_line_width(ww); c.set_line_cap(cairo.LINE_CAP_ROUND); c.move_to(-620, -330); c.curve_to(-450, -560, -200, -470, lerp(-420, -20, q), lerp(-380, -250, q)); c.stroke()
    else:
        bed(c, t, True, lump=0); a = 1 - seg(t, 70.4, 71.4); a > 0 and comfort(c, -690, -50, 760, P(UP, hip=.30, n=(.32, -.06), f=(.28, .0)), 1, a=a)
        p = seq(t, [(69.6, P(SITB, hip=.3, nf=(.2, 0), ff=(.12, 0))), (70.2, w), (72.6, w), (73.1, P(UP, n=(.24, -.33), head=-.35)), (73.6, P(UP, n=(.24, -.33), head=-.35)), (74.3, P(KNEE, hip=.13, nf=(.32, 0), ff=(-.1, .0), n=(.22, .12), f=(.20, .16), lean=.25, head=.35)), (77.6, P(KNEE, hip=.13, nf=(.32, 0), ff=(-.1, .0), n=(.22, .12), f=(.20, .16), lean=.25, head=.35)), (77.9, P(KNEE, hip=.13, nf=(.32, 0), ff=(-.1, .0), n=(.30, .04), f=(.14, .2), lean=.2, head=-.1)), (79., P(KNEE, hip=.2, nf=(.24, 0), ff=(-.2, .0), n=(.33, .02), f=(.14, .2), lean=.15, head=-.1))])
        shadow(c, x, 34, HM); J = man(c, x, 34, HM, p, 1 if t < 73.9 or t > 0 else -1, label="YOU")
        if t > 74.0: box(c, 610, -56, 190, 84, rgb('#b98a5a'), 6, INK, 7); t < 78.0 and drawing(c, J['nh'][0] + 40, J['nh'][1] - 54, .95, .06)
        if t > 75.4:                                         # the boy he used to be
            ka = ease(seg(t, 75.4, 76.4)); kp = seq(t, [(75.4, P(UP, head=.2)), (77.0, P(UP, head=.2)), (77.5, P(HAND, n=(.36, .06))), (80, P(HAND, n=(.36, .06)))]); shade(c, 1010, -150, 330, (1, .85, .45), .32*ka); shadow(c, 1010, 34, 330, .4*ka); man(c, 1010, 34, 330, kp, -1, col=KID, label="YOU AT 8", lab_col=rgb('#ffe8a8'), lsize=34, a=ka, lw=.062)
    c.restore()
# ---- scene D: day 1 again (79.55 - 106.2) ----
OD = [(83.9, 'punch', ""), (88.6, 'smash', "TOO LATE"), (92.9, 'jump', "TOO COLD"), (97.2, 'smash', "QUIT AGAIN"), (101.4, 'punch', "")]
XD = Path([(79.3, 0), (80.2, 500), (84, 3300), (95, 13200), (106.4, 23600)], 107)
MD_ = [(0, 'dawn'), (81.6, 'dawn'), (83.2, 'day'), (86.0, 'day'), (87.4, 'rain'), (90.4, 'rain'), (91.6, 'snow'), (94.8, 'snow'), (96.0, 'night'), (98.6, 'night'), (100.0, 'sunset'), (102.4, 'sunset'), (103.8, 'dawn'), (999, 'dawn')]
runD = lambda q: gait(XD.d(q), HM, True); HD = [(79.3, runD)] + evs(runD, OD) + [(107, runD)]
SDK = shaker([(79.55, 14), (83.9, 26), (88.6, 24), (97.2, 24), (101.4, 28)])
CD = smooth([(79.3, (250, -240, 1.20)), (81, (330, -260, 1.04)), (90, (330, -260, 1.06)), (100, (320, -260, 1.04)), (106.4, (330, -270, 1.0))])
def D(c, t):
    m, n, u = modes(t, MD_); k = CD(t); cx, cy, z = XD(t) + k[0], k[1], k[2]; cam = Cam(cx, cy, z, *SDK(t)); city(c, cam, m, n, u); c.save(); cam.apply(c); lamps(c, Cam(cx, cy, z), n if u > .5 else m)
    x = XD(t); obstacles(c, t, OD, XD, cx); p = seq(t, HD)
    if 102.2 < t < 106.4: bus(c, XD(102.2) + 2100 + 330*(t - 102.2), t, laugh=False)
    ka = 1 - ease(seg(t, 86.4, 87.8)); kx = lerp(x + 330, x, ease(seg(t, 85.4, 87.6)))
    if ka > 0: shadow(c, kx, 20, 330, .4*ka); man(c, kx, 20, 330, gait(XD.d(t), 330, True), 1, col=KID, label="YOU AT 8" if t < 85.6 else None, lab_col=rgb('#ffe8a8'), lsize=34, a=ka, lw=.062)
    if 86.2 < t < 88.6: shade(c, x, -300, 420, (1, .85, .45), .5*math.sin(PI*seg(t, 86.2, 88.6)))
    shadow(c, x, 36, HM, .5 if p['hip'] < .6 else .25)
    for kk, a_ in ((.09, .10), (.045, .18)): man(c, XD(t-kk), 36, HM, seq(t-kk, HD), 1, col=mixc(WHITE, KID, seg(t, 87, 88)), a=a_, outline=False)
    J = man(c, x, 36, HM, p, 1, label="YOU")
    for kk in range(108): tt = 79.5 + kk*.25; tt < t and t - tt < .5 and dust(c, XD(tt) - 40, 36, t, tt, n=5, seed=kk, R=55, life=.45, col=(.85, .8, .8, 1))
    c.restore(); weather(c, t, MD_); speedlines(c, t, .20, seed=3)
# ---- scene E: the race (106.2 - 116.2) ----
XE = Path([(106.0, 0), (107.5, 0), (108.2, 300), (109.4, 1000), (112.4, 4300), (114.0, 6100), (114.6, 6560), (116.6, 6760)], 118); FIN = 6200
SEK = shaker([(107.5, 10), (113.95, 14)])
CE = smooth([(106.0, (260, -240, 1.12)), (107.4, (300, -240, 1.16)), (108.4, (760, -250, 1.0)), (110.5, (2420, -260, 1.0)), (113.0, (5250, -260, 1.02)), (114.4, (6560, -240, 1.08)), (116.6, (6840, -205, 1.26))])
RX = lambda i, t: 230*(i + 1) - 40 + (0 if t < 107.5 else (980 - 26*i)*(t - 107.5) - (0 if t < 109.5 else (150 + 22*i)*(t - 109.5)**1.5))
def E(c, t):
    cx, cy, z = CE(t); cam = Cam(cx, cy, z, *SEK(t)); city(c, cam, 'day', 'day', 0, road=False); c.save(); cam.apply(c)
    k = math.floor((cx - 1300)/260)                          # cheering crowd behind a fence
    while k*130 < cx + 1300: 
        if abs(k*130 - cx) < 1250: r = random.Random(k); man(c, k*130, -44, 380 + r.uniform(-20, 30), P(CHEER, n=(.10, -.30 + .05*math.sin(t*11 + k)), f=(-.10, -.30 + .05*math.sin(t*12 + k*2)), hip=.46 + .02*abs(math.sin(t*9 + k))), 1, col=mixc(CR[k % 4], rgb('#5b77a8'), .45), lw=.06)
        k += 1
    x0 = cx - 1300; box(c, x0, -190, 2600, 16, (1, 1, 1, 1), 0, INK, 5); box(c, x0, -110, 2600, 90, rgb('#d3394a'), 0, INK, 6); vgrad(c, x0, -20, 2600, 900, [(0, rgb('#d9694a')), (1, rgb('#8a3527'))])
    for yy in (36, 120, 230): c.set_source_rgba(1, 1, 1, .7); c.rectangle(x0, yy + 22, 2600, 6); c.fill()
    for gx, s_ in ((420, "START"), (FIN, "FINISH")):
        if abs(gx - cx) < 1900: box(c, gx - 12, -700, 24, 760, rgb('#e9ecf5'), 0, INK, 6); box(c, gx + 380, -700, 24, 760, rgb('#e9ecf5'), 0, INK, 6); box(c, gx - 40, -770, 470, 124, GOLD, 12, INK, 9); text(c, s_, gx + 195, -680, 86, INK, font="Anton", sp=8, out=0); [box(c, gx + 90 + (i % 3)*22, 20 + (i//3)*22, 22, 22, (1, 1, 1, 1) if i % 2 else INK) for i in range(27)]
    crouch = P(hip=.34, lean=1.05, n=(.10, .34), f=(.12, .34), nf=(.12, 0), ff=(-.30, .02), head=-.55); lau = lambda q, i: P(UP, n=(.30, -.02), lean=-.08 + .04*math.sin(q*15 + i), head=-.2 + .1*math.sin(q*15 + i))
    for i in (3, 2, 1, 0):
        rx = RX(i, t); yy = -6; shadow(c, rx, yy, 540); man(c, rx, yy, 540, seq(t, [(106, lambda q: lau(q, i)), (106.9, lambda q: lau(q, i)), (107.2, crouch), (107.5, crouch), (107.7, lambda q: P(gait(RX(i, q), 540, True), head=0 if q < 110.5 else .25))]), -1 if t < 107.0 else 1, col=CR[i], label="THEY LAUGHED" if i == 1 and t < 107.3 else None, lab_col=rgb('#ffe1d6'))
    # finish: the boy waits with the medal
    kp = seq(t, [(112, lambda q: P(CHEER, hip=.46 + .03*abs(math.sin(q*9)))), (114.6, lambda q: P(CHEER, hip=.46 + .03*abs(math.sin(q*9)))), (115.0, P(HAND, n=(.34, -.10)))]); kx = 7060; shade(c, kx, -150, 340, (1, .85, .45), .35); shadow(c, kx, 44, 330); K1 = man(c, kx, 44, 330, kp, -1, col=KID, lw=.062, label="YOU AT 8", lab_col=rgb('#ffe8a8'), lsize=34)
    x = XE(t); rE = lambda q: gait(XE.d(q), HM, True); p = seq(t, [(106, P(UP, head=.1)), (106.9, UP), (107.2, crouch), (107.5, crouch), (107.72, rE), (113.8, rE), (114.0, P(CHEER, lean=.1, nf=(.2, .1), ff=(-.2, .15), hip=.5)), (114.4, P(CHEER, lean=.1)), (114.9, KNEE), (117, P(KNEE, head=.1))])
    shadow(c, x, 70, HM); man(c, x, 70, HM, p, 1, label="YOU", prop=None); mx = None
    if t > 114.6: q = ease(seg(t, 115.3, 115.8)); hx, hy = x + 62, -165; px, py = lerp(K1['nh'][0], hx, q), lerp(K1['nh'][1], hy, q); c.set_source_rgba(*RED); c.set_line_width(10); c.move_to(px - 30, py - 74); c.line_to(px, py); c.line_to(px + 26, py - 74); c.stroke(); circ(c, px, py + 14, 36, INK); circ(c, px, py + 14, 30, GOLD); text(c, "1", px, py + 30, 40, rgb('#a86a00'), font="Anton", out=0); burst(c, px, py, t, 115.8, GOLD, 330, n=18, seed=4)
    if t > 113.95:
        r = random.Random(6)
        for i in range(130): d = t - 113.95 - r.uniform(0, .5); xx, vx, vy = FIN + 190 + r.uniform(-300, 700), r.uniform(-260, 420), r.uniform(-900, -300); d > 0 and (c.save(), c.translate(xx + vx*d, -650 + vy*d + 420*d*d), c.rotate(d*r.uniform(-9, 9)), box(c, -11, -7, 22, 14, (*CR[i % 4][:3], 1) if i % 5 else GOLD), c.restore())
    c.restore(); 108 < t < 113.8 and speedlines(c, t, .22, seed=3)
# ---- scene F: day 366 ----
CF = smooth([(115.9, (-150, -260, 1.18)), (118.4, (60, -260, 1.12)), (121, (260, -270, 1.18))])
def F(c, t):
    XF = K(t, [(116, 130.), (118.4, 130.), (121, 640., ein)]); cam = Cam(*CF(t)); bedroom(c, cam, .35 + .2*seg(t, 116, 121), t); c.save(); cam.apply(c); bed(c, t); comfort(c, -640, -40, 760, P(UP, hip=.30, n=(.30, -.02 + .01*math.sin(t*4)), f=(.26, .04)), 1); bed(c, t, True); table(c); alarm(c, -20, -152, t, 1 if 116.5 < t < 117.5 else 0, "4:59" if t < 116.5 else "5:00")
    drawing(c, 220, -560, .8, -.03); p = seq(t, [(116, P(UP, hip=.40, lean=.7, n=(.14, .32), f=(.10, .32), head=.2, nf=(.12, 0), ff=(-.10, 0))), (116.9, P(UP, hip=.40, lean=.7, n=(.14, .32), f=(.10, .32), head=.2, nf=(.12, 0), ff=(-.10, 0))), (117.2, P(UP, n=(-.30, .10), head=-.05)), (117.6, P(UP, n=(-.30, .10))), (118.2, UP), (118.6, lambda q: gait(max(0, XF - 130), HM)), (121, lambda q: gait(max(0, XF - 130), HM))])
    shadow(c, XF, 34, HM); J = man(c, XF, 34, HM, p, 1, label="YOU"); hx, hy = J['sh'][0] + 6, J['sh'][1] + 120; c.set_source_rgba(*RED); c.set_line_width(8); c.move_to(hx - 14, hy - 104); c.line_to(hx, hy - 14); c.stroke(); circ(c, hx, hy, 23, INK); circ(c, hx, hy, 18, GOLD)
    c.restore()
SC = [(0, A), (7.6, B), (62.6, C), (79.55, D), (106.3, E), (116.2, F), (DUR + 1, None)]
def draw(c, t):
    i = max(k for k in range(len(SC) - 1) if t >= SC[k][0]); t1 = SC[i + 1][0]; TR = .30
    pre = SC[i + 1][1] if t > t1 - TR and SC[i + 1][1] and SC[i+1][0] != D3 else None
    if pre:                                                  # whip to the next place: both move together
        u = ease((t - t1 + TR)/TR)*W
        c.save(); c.rectangle(0, 0, max(0, W - u), H); c.clip(); c.translate(-u, 0); SC[i][1](c, t); c.restore(); c.save(); c.rectangle(W - u, 0, u, H); c.clip(); c.translate(W - u, 0); pre(c, t1); c.restore(); speedlines(c, t, .7*math.sin(PI*u/W), seed=5, n=30)
    else: SC[i][1](c, t)
    d = day(t); col = mixc((1, 1, 1, 1), GOLD, clamp(d/365)) if t > 79.55 else ((1, 1, 1, 1) if not 67.4 < t < 79.55 else rgb('#ff5566')); pop = .22*max(0, 1 - (t - 116.6)/.25)*(t >= 116.6) + .15*max(0, 1 - (t - 79.55)/.25)*(79.55 <= t < 80); dd = d if t < 116.2 or t >= 116.6 else 365
    text(c, f"DAY {dd:.0f}", 90, 170, 130, col, font="Anton", sp=8, out=.07, align=0, scale=1 + pop)
    for f_ in (D1, D2, D3): flash(c, t, f_, .7)
    e = 1 - seg(t, 0, .0) if False else seg(t, 120.2, 121); e > 0 and (c.set_source_rgba(0, 0, 0, e), c.paint())
EV = [(k*.55, 'alarm', .7) for k in range(9)] + [(1.6, 'whoosh', .7), (4.7, 'whoosh', .8), (5.05, 'thud', 1), (7.3, 'whoosh', .8), (12.6, 'thud', .9), (14.8, 'bus', .9), (15.6, 'bus', .9), (20.0, 'riser', .7), (21.2, 'impact', 1), (45.4, 'impact', 1), (60.9, 'impact', .9), (60.92, 'thud', 1), (62.4, 'whoosh', .8), (67.4, 'swoosh_up', .6), (69.2, 'no', 1), (73.4, 'click', .8), (75.6, 'ding', .7), (78.05, 'riser', .8), (79.55, 'impact', 1), (106.1, 'whoosh', .8), (107.5, 'clank', 1), (107.5, 'beep', 1), (113.95, 'impact', .9), (115.8, 'ding', 1), (116.0, 'whoosh', .8), (116.55, 'alarm', .7), (117.1, 'click', .9)]
for tt, kd, _ in OB + OD: EV += [(tt - .25, 'whoosh', .7)] if kd == 'jump' else [(tt, 'impact', .9), (tt + .02, 'clank', .6)]
EV += [(62.8 + 1.5*k, 'alarm', .5) for k in range(4)] + [(62.8 + 1.5*k + .8, 'thud', .6) for k in range(4)] + [(a + i*.25, 'step', .30) for a, b in ((21.4, 60), (79.6, 106), (107.7, 113.8)) for i in range(int((b - a)/.25))]
TT = [0.3, 2.0, 5.2, 9.6, 12.2, 15.8, 20.9, 29.2, 33.75, 47.8, 61.0, 66.0, 71.2, 73.3, 76.6, 79.2, 82, 84.05, 87.0, 101.35, 104.6, 107.45, 111.6, 112.4, 114.1, 115.9, 117.2]
if __name__ == "__main__":
    if sys.argv[1] == 'sheet': sheet(draw, TT, '/tmp/l.jpg', cols=3, w=640)
    else: render(draw, DUR, '../out/l_v.mp4'); mux('../out/l_v.mp4', EV, "72203225-EMPIRE_SLOWED_X_REVERB.mp3", 0, DUR, '../out/8 - DAY 1 (2 minute film).mp4', music_db=-6); print('ok')
