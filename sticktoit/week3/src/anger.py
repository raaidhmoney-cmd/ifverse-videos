"""1. HE LET ANGER DRIVE. 36 s. One road, one car, one fight for the wheel. Funk Estranho 150 bpm, drop at 18.4."""
from classic import *
ca = ca_plain; CUZ[:] = [2.7, -455.]; LBL.update({rgb('#c9a27a'): 'BOSS', rgb('#9fd3b0'): None, rgb('#8a7f96'): None})
B = .3997; D = 18.4; DUR = 34.2; b = lambda k: D + k*B
GRADE.update(sh=(-.03, .0, .05), hi=(.09, .02, -.06), sat=1.10)
AMB = rgb('#ffb25a'); CARC = rgb('#27406e'); GROUND = 0
# ---- the road runs past; x of the car is fixed on screen, the world moves by dist(t)
V = [(0, 2500.), (1.58, 2600.), (1.6, 900.), (3.4, 950.), (6.3, 1000.), (6.6, 2100.), (7.2, 2500.), (16.8, 2700.), (D, 2900.), (b(9), 2500.), (b(12), 0.), (b(20), 0.), (b(24), 700.), (DUR, 900.)]
_T = np.arange(0, DUR + 1, 1/240.); _D = np.concatenate([[0], np.cumsum(np.interp(_T, [k for k, _ in V], [v for _, v in V]))/240.]); dist = lambda t: float(np.interp(t, _T, _D[:-1])); vel = lambda t: float(np.interp(t, [k for k, _ in V], [v for _, v in V]))
def world_(c, t, cx, cy, z, m='night', roll=0., sh=(0, 0)):
    cam = Cam(dist(t) + cx, cy, z, *sh); c.save()
    if roll: c.translate(W/2, H/2); c.rotate(roll); c.scale(1.08, 1.08); c.translate(-W/2, -H/2)
    city(c, cam, m, m, 0, road=False); cam.apply(c); x0 = cam.x - 900/z; k = math.floor(x0/620)
    vgrad(c, x0, -46, 1800/z, 90, [(0, rgb('#1d2946')), (1, rgb('#141d35'))]); vgrad(c, x0, 40, 1800/z, 900, [(0, rgb('#161b2c')), (.4, rgb('#0b0e1a')), (1, rgb('#06080f'))]); c.set_source_rgba(0, 0, 0, .5); c.rectangle(x0, 38, 1800/z, 8); c.fill()
    while k*620 < x0 + 1800/z: poly(c, [(k*620, 176), (k*620 + 260, 176), (k*620 + 240, 192), (k*620 - 22, 192)], (1, .92, .7, .55)); k += 1
    k = math.floor(x0/1100)
    while k*1100 < x0 + 2200/z: x = k*1100 + 200; c.set_source_rgba(*rgb('#10172b')); c.rectangle(x - 8, -760, 16, 720); c.fill(); ln(c, [(x, -752), (x + 30, -790), (x + 120, -790)], 13, rgb('#10172b')); cone(c, x + 120, -780, 60, 26, 250, AMB, .34); box(c, x + 86, -796, 72, 16, (1, .86, .55, 1), 6); k += 1
    c.restore(); return cam
def sweep(t, lo=.0, a=.42):
    """the street lamps slide over whoever sits in the car"""
    ph = ((dist(t) - 200) % 1100)/1100.; x = lerp(W + 500, -500, (ph + .52) % 1.); g = cairo.LinearGradient(x - 330, 0, x + 330, 0); g.add_color_stop_rgba(0, *AMB[:3], lo); g.add_color_stop_rgba(.5, *AMB[:3], a); g.add_color_stop_rgba(1, *AMB[:3], lo); return g
def wheel(c, x, y, r, an, blur=0.):
    circ(c, x, y, r + 6, INK); circ(c, x, y, r, rgb('#191b24')); circ(c, x, y, r*.62, rgb('#8d96ab'))
    if blur > .5: circ(c, x, y, r*.56, rgb('#6b748a')); c.new_sub_path(); c.arc(x, y, r*.40, 0, 2*PI); c.set_source_rgba(1, 1, 1, .22); c.set_line_width(6); c.stroke()
    else: [ln(c, [(x, y), (x + r*.55*math.cos(an + i*2*PI/5), y + r*.55*math.sin(an + i*2*PI/5))], r*.16, rgb('#3a4054')) for i in range(5)]
    circ(c, x, y, r*.16, INK)
def car(c, t, y=0., tilt=0., cabin=None, col=CARC, v=0., an=0., dents=0, brake=0., door=False):
    """side view, 900 long, nose right, ground at 0. cabin(c) paints the people behind the glass"""
    c.save(); c.translate(0, y); c.rotate(tilt); shade(c, 0, 60 - y, 520, (0, 0, 0), .7, ry=40)
    body = lambda: (c.move_to(-440, -60), c.curve_to(-455, -150, -440, -205, -400, -215), c.curve_to(-352, -228, -338, -260, -318, -330), c.curve_to(-286, -470, -240, -532, -140, -536), c.line_to(60, -536), c.curve_to(160, -532, 214, -400, 256, -262), c.curve_to(330, -250, 420, -236, 446, -190), c.curve_to(462, -150, 462, -90, 452, -56), c.line_to(-440, -56), c.close_path())
    glass = lambda: (c.move_to(-288, -250), c.curve_to(-262, -410, -226, -500, -140, -504), c.line_to(52, -504), c.curve_to(126, -500, 172, -390, 212, -250), c.close_path())
    body(); g = cairo.LinearGradient(0, -536, 0, -56); g.add_color_stop_rgba(0, *mixc(col, W1, .30)); g.add_color_stop_rgba(.42, *mixc(col, W1, .10)); g.add_color_stop_rgba(.55, *col); g.add_color_stop_rgba(1, *mixc(col, INK, .55)); c.set_source(g); c.fill_preserve(); c.set_source_rgba(*INK); c.set_line_width(11); c.stroke()
    glass(); g = cairo.LinearGradient(0, -504, 0, -250); g.add_color_stop_rgba(0, *rgb('#0e1526')); g.add_color_stop_rgba(1, *rgb('#25304d')); c.set_source(g); c.fill_preserve(); c.save(); c.clip()
    if cabin: cabin(c)
    poly(c, [(-60, -520), (20, -520), (-110, -240), (-190, -240)], (1, 1, 1, .06)); c.restore(); glass(); c.set_source_rgba(*INK); c.set_line_width(10); c.stroke(); box(c, -34, -508, 14, 260, mixc(col, INK, .25), 0, INK, 5)
    ln(c, [(-30, -244), (-24, -90)], 5, (0, 0, 0, .45)); ln(c, [(205, -240), (190, -90)], 5, (0, 0, 0, .45)); box(c, -92, -216, 54, 14, (0, 0, 0, .5), 7); ln(c, [(-425, -176), (430, -176)], 5, (1, 1, 1, .16))
    box(c, 404, -196, 50, 40, (1, .95, .75, 1), 10, INK, 7); box(c, -452, -200, 30, 52, mixc(rgb('#7a1420'), rgb('#ff2a3c'), .35 + .65*brake), 8, INK, 7)
    r = random.Random(7)
    for i in range(dents): x_, y_ = r.uniform(140, 420), r.uniform(-190, -90); ln(c, [(x_ - 26, y_ - 10), (x_, y_ + 6), (x_ + 22, y_ - 14)], 6, (0, 0, 0, .55)); ln(c, [(x_ - 20, y_ + 6), (x_ + 14, y_ + 20)], 4, (1, 1, 1, .25))
    [circ(c, x_, -58, 92, INK) for x_ in (-280, 285)]; [wheel(c, x_, -44 - y*.4, 76, an, v/1200.) for x_ in (-280, 285)]; c.restore()
def beam(c, a=.30): g = cairo.LinearGradient(440, 0, 1300, 0); g.add_color_stop_rgba(0, 1, .95, .75, a); g.add_color_stop_rgba(1, 1, .95, .75, 0); c.set_source(g); c.move_to(450, -190); c.line_to(1300, -330); c.line_to(1300, 80); c.line_to(450, -160); c.close_path(); c.fill()
SITC = P(hip=.10, lean=-.06, n=(.26, .04), f=(.24, .07), nf=(.35, 0), ff=(.33, 0))
def cab(t, drv='me', ang=None, fm=None, fa=None, seatx=70, meb=-150, kid=False):
    """who sits where: drv = who has the wheel"""
    def f(c):
        box(c, seatx - 118, -372, 40, 210, rgb('#1d2438'), 16, INK, 5); box(c, meb - 118, -372, 40, 210, rgb('#1d2438'), 16, INK, 5); ln(c, [(180, -262), (160, -318)], 10, rgb('#0b0d16')); c.save(); c.translate(158, -318); c.rotate(-.5 + .05*math.sin(t*9)); c.scale(.42, 1); c.new_sub_path(); c.arc(0, 0, 44, 0, 2*PI); c.set_source_rgba(*rgb('#0b0d16')); c.set_line_width(13); c.stroke(); c.restore()
        jig = 3*math.sin(t*37)*min(1, vel(t)/2000)
        if drv == 'me':
            if ang is not None: anger(c, meb + ang[0], -176 + jig + ang[1], 424, P(SITC, n=ang[2], f=ang[3]), t, 1, fa or ANGF(), fl=.55, sh=False, label=None)
            me(c, seatx - 44, -176 + jig, SITC, fm or F(), 1, 440, t, sh=False, label=None)
        elif drv == 'swap':
            u = ang; hop = 70*math.sin(PI*u); me(c, lerp(seatx - 44, meb - 40, u), -176 + jig - hop*.4, P(SITC, lean=lerp(-.06, -.5, math.sin(PI*u)), n=(.16, -.10), f=(-.16, -.14)), fm, 1, 435, t, sh=False, label=None); anger(c, lerp(meb + 40, seatx - 56, u), -174 + jig - hop, 432, P(SITC, lean=lerp(.35, .10, u), n=(.32, .02)), t, 1, fa, fl=.5*(1 - u) + .3, sh=False, label=None)
        else: me(c, meb - 40, -176 + jig, P(SITC, n=(.18, .10), f=(.16, .12)), fm or F(), 1, 430, t, sh=False, label=None); anger(c, seatx - 56, -172 + jig, 440, P(SITC, lean=.10), t, 1, fa or ANGF(), fl=.3, sh=False, label=None)
    f.tags = [('YOU', seatx - 30, W1)] + ([('ANGER', meb - 10, rgb('#ff9a96'))] if ang is not None else []) if drv == 'me' else [('YOU', meb - 20, W1), ('ANGER', seatx - 20, rgb('#ff9a96'))]; return f
def ride(c, t, cx, cy, z, cabin, fire=False, roll=0., sh=(0, 0), dents=0, brake=0., pre=None, post_=None, tilt=0., m='night', bump=1.):
    cy = cy + 370/z; cam = world_(c, t, cx, cy, z, m, roll, sh); c.save()
    if roll: c.translate(W/2, H/2); c.rotate(roll); c.scale(1.08, 1.08); c.translate(-W/2, -H/2)
    c2 = Cam(cx, cy, z, *sh); c2.apply(c); gy = GY + sh[1] + (96 - cy)*z
    fire and act(c, lambda q: flame(q, 34 - 30*math.sin(t*3), -424, 120, t, 7, lean=min(1.1, vel(t)/2300.), wide=1.05, tall=1.9), rim=(1, .9, .5, .5), d=(-3, -4)); pre and pre(c); y = 90 - 5*abs(math.sin(dist(t)/90.))*min(1, vel(t)/900.)*bump; act(c, lambda q: car(q, t, y, tilt, cabin, v=vel(t), an=dist(t)/76., dents=dents, brake=brake), rim=(*AMB[:3], .85), d=(-3, -6), sweep=sweep(t, 0, .16)); [text(c, s_, x_, y - 122, 34, cc, sp=3) for s_, x_, cc in getattr(cabin, 'tags', [])]; vel(t) > 200 and beam(c); post_ and post_(c); c.restore(); mirror(c, gy + 30*z, .30, 420, 5, t); v = vel(t); v > 1300 and speedlines(c, t, min(.38, (v - 1200)/3400.), 3, 22, 200, 1750)
# ---- close shots inside the car
def inside(c, t, dx=0., red=0., z=1., seats=()):
    vgrad(c, 0, 0, W, H, [(0, rgb('#0a0e1c')), (.5, rgb('#18223c')), (1, rgb('#0a0d18'))]); c.save(); c.rectangle(0, 330, W, 760); c.clip(); vgrad(c, 0, 330, W, 760, [(0, rgb('#0e1a38')), (1, rgb('#2d4576'))]); r = random.Random(4); d_ = dist(t)*1.25
    for i in range(26): sp = r.uniform(.5, 1.6); x = (r.uniform(0, 2400) - d_*sp) % 2400 - 600; R = r.uniform(12, 46)*sp; circ(c, x, r.uniform(420, 1000), R, (*mixc(AMB, r.choice([AMB, BLU2, RED]), .6)[:3], .30*r.uniform(.5, 1)))
    x = W + 300 - (d_*1.7 % 1870); box(c, x, 330, 34, 760, rgb('#0b1020')); cone(c, x + 17, 330, 1090, 60, 380, AMB, .30); c.restore()
    box(c, -40, 300, W + 80, 38, rgb('#0c101c')); box(c, -40, 1080, W + 80, 900, rgb('#0d1220'), 0, INK, 10); vgrad(c, 0, 1086, W, 90, [(0, rgb('#2a3350')), (1, rgb('#0d1220'))]); red > 0 and side(c, RED, .5*red, False, 900)
    [(rr(c, x_, 760, 210, 1300, 80), c.set_source_rgba(*rgb('#1b2236')), c.fill_preserve(), c.set_source_rgba(*INK), c.set_line_width(14), c.stroke(), rr(c, x_ + 22, 620, 160, 190, 60), c.set_source_rgba(*rgb('#232b44')), c.fill_preserve(), c.set_source_rgba(*INK), c.set_line_width(12), c.stroke()) for x_ in seats]
def dash(c, t):
    vgrad(c, 0, 1610, W, 310, [(0, rgb('#1d2438')), (.2, rgb('#0f1424')), (1, rgb('#080a14'))]); box(c, -20, 1600, W + 40, 16, rgb('#2c3654'), 0, INK, 8)
def cuin(c, t, f, face_=1, **k): act(c, lambda q: cu(q, t, f, face_, **k), rim=(*AMB[:3], .9), d=(9, -7), sweep=sweep(t, 0, .34))
def fist(c, x, y, s, col, an=0., sh=0.):
    c.save(); c.translate(x, y); c.rotate(an); c.scale(s, s); ln(c, [(-60, 10), (-900, 150)], 104, INK); ln(c, [(-60, 10), (-900, 150)], 84, mixc(col, INK, .12)); rr(c, -70, -62, 140, 124, 44); c.set_source_rgba(*INK); c.set_line_width(22); c.stroke_preserve(); c.set_source_rgba(*col); c.fill()
    for i in range(4): rr(c, 14, -62 + 31*i, 70, 30, 14); c.set_source_rgba(*mixc(col, W1, .08)); c.fill_preserve(); c.set_source_rgba(*INK); c.set_line_width(7); c.stroke()
    rr(c, -26, -20, 78, 34, 16); c.set_source_rgba(*mixc(col, W1, .16)); c.fill_preserve(); c.set_source_rgba(*INK); c.set_line_width(7); c.stroke(); c.restore()
# ================= SHOTS
T1, T2, T2B = 1.6, 3.4, 5.35; IGN = 6.35; HIT = [b(-25), b(-17), b(-10)]
def other(c, t, x, col=rgb('#b9822f')): act(c, lambda q: (q.save(), q.translate(x, 0), car(q, t, 90, 0, lambda k: me(k, 26, -176, SITC, F(m=.8), 1, 440, 0, sh=False, col=rgb('#8a7f96')), col=col, v=vel(t), an=dist(t)/70.), q.restore()), rim=(*AMB[:3], .7), d=(-3, -6))
def horn_(c, x, y, t, t0, s=1.):
    if t0 <= t < t0 + .62: k = back(seg(t, t0, t0 + .14)); text(c, "BEEEEP!", x, y, 116*s*k, rgb('#ffe08a'), font="Anton", sp=4, out=.08, rot=-.08 + .02*math.sin(t*60))
def s1(c, t):                                                # the cut-off: he is already coming out of the back seat
    q = t - T1; x2 = lerp(-900, 760, eout(seg(q, -.25, .75))) + 900*ein(seg(q, 1.0, 2.6)); up = ease(seg(q, .05, .9)); f = fmix(F(o=1.25, b=.8, m=-.4, mo=.8, lx=1), F(o=1., b=-.8, m=-.7, lx=1), seg(q, .8, 1.3))
    ride(c, t, lerp(60, 0, ease(q/2.4)), -300, lerp(1.0, 1.42, ease(q/2.4)), cab(t, 'me', (18 + 40*up, lerp(150, 0, up), (.34, -.10), (.30, -.05)), f, ANGF(mo=.5)), sh=shks(t, [(T1 + .42, 26, 5)]), brake=1 - seg(q, .7, 1.1), tilt=.02*math.exp(-3*max(0, q - .3))*math.sin(q*20), post_=lambda k: other(k, t, x2)); horn_(c, 540, 520, t, T1 + .12)
    cap(c, t, [("It began with ", W1), ("one car.", GOLD)], T1, T2 - .04, 1560, 84)
def s2_(c, t):                                               # 2.4 - 4.8 "Move."
    q = (t - T2)*1.2; inside(c, t, red=seg(q, .1, .8), seats=(480,)); u = eout(seg(q, .1, .55)); cuin(c, t, fmix(F(o=1., b=-.6, m=-.6, lx=.6), F(o=1.25, b=.9, m=-.4, lx=-1.6, mo=.25), seg(q, .5, .8)), 1, z=.86, x0=-190, y0=-1840, head=-.03*u)
    def an(k): k.save(); ca(k, 330 + 520*(1 - u), -620, 1.0); anger(k, 0, 900 - 260, 1500, P(STAND, lean=.10, head=.06 + .02*math.sin(t*9)), t, 1, ANGF(mo=.65*(.5 + .5*math.sin(t*26))*(.9 < q < 1.9), m=-.6), fl=1., sh=False, label=None); k.restore()
    act(c, an, rim=(1, .8, .4, .9), d=(-9, -7)); fist(c, lerp(-300, 640, eout(seg(q, .55, .85))), 1330, 1.5, ANG, -.10)
    cap(c, t, [("\"Move. ", RED), ("I'll drive.\"", W1)], T2 + .5, T2B - .03, 1560, 92)
def s2b(c, t):                                               # he climbs over; the roof catches fire
    q = t - T2B; u = ease(seg(q, .10, .62)); on = t >= IGN; e = max(0, t - IGN); ride(c, t, lerp(-30, 40, ease(q/1.8)), lerp(-300, -350, ease(e/.5)), lerp(1.55, 1.22, eout(e/.5)) + .10*ease(q/1.)*(not on), cab(t, 'swap' if not on else 'ang', u, F(o=1.3, b=1., m=-.5, mo=.8, lx=.6), ANGF(m=.8 if u > .6 else -.5, mo=.7)), fire=on, roll=-.035*ease(e/.4), tilt=.02*math.sin(q*9)*(not on) - .07*math.exp(-3*e)*on, sh=shk(t, IGN, 40, 5)); flash(c, t, IGN, .6, .12)
    if on and e < .5: burst(c, 560, 640, t, IGN, (1, .7, .3, 1), 620, 20, 4, .45)
def s3(c, t):                                                # 0 - 1.7 cold open: ANGER at the wheel, roof on fire
    q = t; ride(c, t, lerp(10, 60, ease(q/1.7)), lerp(-330, -350, q/1.7), lerp(1.50, 1.22, eout(q/1.5)), cab(t, 'ang', None, F(o=1.3, b=1.1, m=-.7, lx=.7, mo=.8), ANGF(m=.8, mo=.9)), sh=(6*math.sin(t*41), 5*math.cos(t*37)), roll=-.035, tilt=-.03, fire=True); cap(c, t, [("He let ", W1), ("ANGER", RED), (" drive.", W1)], -.2, 1.66, 1560, 104)
# ---- three things on the road
def desk_(c, x, t, t0):
    if t < t0:
        box(c, x - 150, -190, 300, 22, rgb('#a8744c'), 5, INK, 8); [box(c, x + q, -168, 18, 210, rgb('#7d5236'), 0, INK, 6) for q in (-130, 112)]; box(c, x - 40, -300, 130, 96, rgb('#1a2030'), 8, INK, 7); box(c, x - 28, -289, 106, 72, rgb('#bcd3f2'), 4); box(c, x - 12, -204, 74, 14, rgb('#1a2030'), 4)
        box(c, x - 210, -560, 420, 130, rgb('#23407a'), 14, INK, 9); text(c, "YOUR JOB", x, -466, 84, W1, font="Anton", sp=4, out=0); [box(c, x + q, -432, 14, 470, rgb('#3a4054'), 0, INK, 5) for q in (-186, 172)]
    else: e = t - t0; debris(c, x, -240, t, t0, 40, 3, rgb('#a8744c'), 1500, 70, 60, 1.6, .9); debris(c, x, -420, t, t0, 26, 4, rgb('#23407a'), 1300, 80, 60, 1.6, .8); debris(c, x, -260, t, t0, 50, 5, (1, 1, 1, 1), 1200, 46, None, 1.8, .5, 900)
def boss(c, x, t, t0): act(c, lambda k: me(k, x, 60 - 420*math.sin(PI*seg(t, t0 - .1, t0 + .8)), P(UP, n=(.2, -.2), f=(-.2, -.2)) if t > t0 - .45 else UP, F(o=1.25, b=.8, mo=.7 if t > t0 - .45 else 0, m=-.4), -1, 500, t, col=rgb('#c9a27a'), hair=rgb('#8d8d99'), shoes=OFF), rim=(1, .95, .75, .9), d=(-7, -3))
def friend(c, x, t, t0):
    e = t - t0; j = seg(t, t0 - .28, t0 + .5)
    act(c, lambda k: me(k, x + 260*j, 60 - 260*math.sin(PI*j), seq(t, [(t0 - 1.4, P(UP, n=(.30, -.12))), (t0 - .5, P(UP, n=(.32, -.06))), (t0 - .28, P(UP, lean=-.3, n=(-.2, -.2), f=(.2, -.2))), (t0 + .3, P(FLAT, rot=0))]), F(o=1.2, b=.9 if t > t0 - .6 else 0, m=.8 if t < t0 - .6 else -.6, mo=.0 if t < t0 - .6 else .8), -1, 520, t, col=rgb('#9fd3b0'), hair=rgb('#5a3a2a')), rim=(1, .95, .75, .9), d=(-7, -3))
def arch(c, x, t, t0):
    if t < t0: [box(c, x + q, -560, 34, 610, rgb('#b05a3c'), 6, INK, 8) for q in (-190, 156)]; box(c, x - 260, -660, 520, 126, rgb('#2f7f5a'), 14, INK, 9); text(c, "YOUR BEST FRIEND", x, -575, 62, W1, font="Anton", sp=3, out=0)
    else: debris(c, x, -420, t, t0, 40, 8, rgb('#2f7f5a'), 1500, 90, 60, 1.6, .9); debris(c, x, -250, t, t0, 34, 9, rgb('#b05a3c'), 1400, 70, 60, 1.6, .8)
def pov(c, t, t0, i):                                        # what the headlights see, a second before
    e = (t - (t0 - 3*B))/(3*B - CUTIN); c.save(); z = 1.10 + .34*ein(e) + .06*e; ca(c, 5*math.sin(t*47)*e, -330 + 4*math.cos(t*41)*e, z)
    if i == 0:                                               # the office
        vgrad(c, -1200, -1600, 2400, 1600, [(0, rgb('#3a4a66')), (1, rgb('#8d9ab0'))]); [box(c, -1100 + 330*k, -900, 260, 340, rgb('#ffe2a0') if k % 3 else rgb('#5f7396'), 4, INK, 8) for k in range(7)]; vgrad(c, -1200, 0, 2400, 1000, [(0, rgb('#4a5570')), (1, rgb('#171c2b'))]); box(c, -1200, -10, 2400, 20, rgb('#2b3450'), 0, INK, 6); act(c, lambda k: (me(k, 60, 0, P(UP, n=(.16, -.02), f=(.10, .1), head=.1), F(o=1. if e < .6 else 1.3, m=.7 if e < .6 else -.3, b=0 if e < .6 else .9, lx=-.5 if e < .6 else -1.), -1, 520, t, col=rgb('#c9a27a'), hair=rgb('#8d8d99'), shoes=OFF), box(k, -44, -330, 40, 46, W1, 6, INK, 6)), rim=(1, .92, .7, .95), d=(-8, -4)); box(c, -270, -200, 440, 26, rgb('#a8744c'), 5, INK, 9); [box(c, q, -174, 20, 180, rgb('#7d5236'), 0, INK, 7) for q in (-250, 130)]; box(c, -210, -320, 150, 112, rgb('#1a2030'), 8, INK, 8); box(c, -196, -306, 122, 84, rgb('#bcd3f2'), 4); [box(c, 60 + 4*j, -224 - 16*j, 90, 16, W1, 2, INK, 4) for j in range(4)]; box(c, -250, -800, 500, 140, rgb('#23407a'), 14, INK, 10); text(c, "YOUR JOB", 0, -698, 96, W1, font="Anton", sp=5, out=0)
    else:                                                    # the corner where a friend waits with two coffees
        vgrad(c, -1200, -1600, 2400, 1600, [(0, rgb('#1d2f4a')), (.7, rgb('#3f7a6a')), (1, rgb('#5a9a78'))]); [(box(c, x_ - 14, -420, 28, 430, rgb('#5a3d2c'), 0, INK, 7), circ(c, x_, -560, 178, INK), circ(c, x_, -560, 168, rgb('#2f7a55')), circ(c, x_ - 50, -610, 70, rgb('#3f9468'))) for x_ in (-420, 450)]; vgrad(c, -1200, 0, 2400, 1000, [(0, rgb('#3a5a52')), (1, rgb('#101c1c'))]); box(c, -1200, -8, 2400, 18, rgb('#274238'), 0, INK, 6); box(c, -230, -140, 460, 26, rgb('#a5713f'), 6, INK, 9); box(c, -230, -250, 460, 26, rgb('#a5713f'), 6, INK, 8); [box(c, q, -250, 18, 256, rgb('#3a4054'), 0, INK, 6) for q in (-200, 180)]; act(c, lambda k: [k.save(), (lambda J: [(box(k, h_[0] - 20, h_[1] - 48, 40, 54, W1, 6, INK, 6), box(k, h_[0] - 20, h_[1] - 34, 40, 18, rgb('#b5603c'))) for h_ in (J['nh'], J['fh'])])(me(k, 0, 10, P(UP, n=(.26, -.06 + .02*math.sin(t*16)), f=(-.20, .08)), F(o=1.1 if e < .6 else 1.3, m=1. if e < .6 else -.4, mo=.6, b=0 if e < .6 else 1., lx=-1), -1, 540, t, col=rgb('#9fd3b0'), hair=rgb('#5a3a2a'))), k.restore()], rim=(1, .92, .7, .95), d=(-8, -4)); box(c, -330, -960, 660, 130, rgb('#2f7f5a'), 14, INK, 10); text(c, "YOUR BEST FRIEND", 0, -868, 78, W1, font="Anton", sp=3, out=0)
    c.restore(); g = cairo.LinearGradient(0, 0, W, 0); a = .15 + .75*ein(e); g.add_color_stop_rgba(0, 1, .95, .75, a); g.add_color_stop_rgba(.9, 1, .95, .75, 0); c.set_source(g); c.move_to(0, 700 - 500*e); c.line_to(W, 300 - 300*e); c.line_to(W, 1700 + 200*e); c.line_to(0, 1300 + 400*e); c.close_path(); c.fill()
CUTIN = .34
def smash(c, t, t0, i, who, capt):
    if t < t0 - CUTIN: pov(c, t, t0, i); return
    q = t - (t0 - 3*B); x = 470 + (1050*(t0 - t) if t < t0 else -(dist(t) - dist(t0))); zz = lerp(.92, 1.10, ease(q/2.4)); lead = dist(t)*0
    ride(c, t, lerp(330, 170, ease((t - t0 + CUTIN)/1.3)), -330, zz*1.10, cab(t, 'ang', None, F(o=1.25, b=1.1, m=-.7, mo=.7 if abs(t - t0) < .5 else .1, lx=.7), ANGF(m=.8, mo=.8)), sh=shk(t, t0, 34, 5), fire=True, roll=(.03 if i % 2 else -.03), dents=5*(i + (t > t0)), pre=lambda k: who(k, x, t, t0), tilt=-.05*math.exp(-5*(t - t0)) if t > t0 else 0); t >= t0 and burst(c, 900, 1050, t, t0, (1, .9, .6, 1), 460, 22, i, .45); flash(c, t, t0, .5, .10); cap(c, t, capt, t0 + .02, t0 + 3.4*B, 1560, 88)
def s4(c, t): smash(c, t, HIT[0], 0, lambda k, x, t_, t0: (desk_(k, x, t_, t0), boss(k, x + 300, t_, t0)), [("There goes the ", W1), ("job.", RED)])
def s5(c, t): smash(c, t, HIT[1], 1, lambda k, x, t_, t0: (arch(k, x, t_, t0), friend(k, x + 60, t_, t0)), [("There goes a ", W1), ("friend.", RED)])
def house(c, x, lit=1.):
    shp(c, [(x - 330, -470), (x, -720), (x + 330, -470)], rgb('#8d3f45'), 11); box(c, x - 280, -474, 560, 520, rgb('#c9b08e'), 0, INK, 10); box(c, x - 70, -270, 140, 316, rgb('#6b4030'), 6, INK, 8); circ(c, x + 48, -110, 8, GOLD); [(box(c, x + q, -390, 120, 130, mixc(rgb('#3a4054'), rgb('#ffd98a'), lit), 6, INK, 8), ln(c, [(x + q + 60, -390), (x + q + 60, -260)], 7, INK), ln(c, [(x + q, -325), (x + q + 120, -325)], 7, INK)) for q in (-220, 100)]; box(c, x - 26, -590, 52, 62, mixc(rgb('#3a4054'), rgb('#ffd98a'), lit), 26, INK, 7)
STOP = b(12); XH = dist(STOP) + 545
def fam(c, x, t, calm=0.): act(c, lambda k: (girl(k, x + 150, 60, 480, P(UP, n=(.24, .14), f=(.20, .17), lean=.16) if calm < .5 else UP, F(o=1.25, b=1., m=-.6, mo=.5) if calm < .5 else F(b=.6, m=-.1), -1), boy(k, x, 60, STANDK if calm < .5 else P(STANDK, n=(.12, .14)), F(o=1.2, b=.9, m=-.3, mo=.25) if calm < .5 else F(o=1.1, b=.4, m=.2), 1., -1, h=300)), rim=(1, .95, .75, 1), d=(-7, -3))
def s6(c, t):                                                # 13.6 - D : the last house on this road is his
    q = t - b(-12)
    if t < b(-7): ride(c, t, lerp(170, 60, ease(q/2)), -330, lerp(1.20, 1.34, q/2), cab(t, 'ang', None, F(o=1.3, b=1.2, m=-.8, mo=.5, lx=1), ANGF(m=.8, mo=.9)), sh=(7*math.sin(t*45), 6*math.cos(t*39)), roll=-.04, dents=10, fire=True); cap(c, t, [("And the last house", W1)], b(-11.6), b(-7), 1560, 84)
    elif t < b(-3.5): e = t - b(-7); c.save(); vgrad(c, 0, 0, W, H, [(0, rgb('#0a1024')), (.7, rgb('#1d2f5c')), (.7, rgb('#1a2138')), (1, rgb('#0a0d18'))]); ca(c, 0, -330, 1.18 + .10*e); house(c, 60); g = cairo.LinearGradient(-520, 0, 300, 0); g.add_color_stop_rgba(0, 1, .95, .75, .30 + .5*e); g.add_color_stop_rgba(1, 1, .95, .75, .05); poly(c, [(-900, 45), (900, 45), (900, 900), (-900, 900)], rgb('#141b30')); fam(c, -90, t); c.set_source(g); c.move_to(-900, -40); c.line_to(420, -420); c.line_to(420, 330); c.line_to(-900, 120); c.close_path(); c.fill(); c.restore(); cap(c, t, [("on the road... was ", W1), ("his.", GOLD)], b(-6.8), b(-3.5), 1560, 88)
    else: e = t - b(-3.5); inside(c, t, red=.5, seats=(230,)); cuin(c, t, F(o=lerp(1., 1.35, ease(e/.4)), b=.9, m=-.7, mo=lerp(.2, 1., seg(e, .2, .7))), 1, z=lerp(.98, 1.24, ease(e/1.4)), x0=30, y0=-1850); fr = seg(t, b(-3.5), D); side(c, (1, .85, .55), .5*fr, True, 900)
# ---- D : the fight for the wheel
FG_ = [b(0), b(2), b(4), b(6)]
def s7(c, t):
    q = t - D; k = max(i for i in range(4) if t >= FG_[i]); e = t - FG_[k]; inside(c, t, red=1 - .22*k, seats=(20, 860) if k in (1, 3) else ()); sx, sy = shks(t, [(h_, 30, 7) for h_ in FG_]); c.save(); c.translate(sx, sy); hitu = math.exp(-6*e); f = F(o=1.05, b=-1.3, m=-.5, mo=.45, lx=.9)
    if k == 0:                                               # his hand lands on the red hand on the wheel
        wx, wy = 540, 1000; c.save(); c.translate(wx, wy); c.rotate(.25*math.sin(t*16)); c.new_sub_path(); c.arc(0, 0, 430, 0, 2*PI); c.set_source_rgba(*INK); c.set_line_width(108); c.stroke_preserve(); c.set_source_rgba(*rgb('#2b3044')); c.set_line_width(80); c.stroke(); [ln(c, [(0, 0), (430*math.cos(a_), 430*math.sin(a_))], 74, rgb('#23283a')) for a_ in (.2, PI - .2, PI/2)]; circ(c, 0, 0, 108, INK); circ(c, 0, 0, 94, rgb('#3a4054')); c.restore(); act(c, lambda k_: (fist(k_, 860, 780, 1.9, ANG, PI - .3), fist(k_, 215, 780, 1.9, ANG, .25)), rim=(1, .75, .4, .8), d=(0, -9)); act(c, lambda k_: fist(k_, lerp(-300, 330, eout(seg(e, -.05, .12))), 860, 2.0, MAN, -.12), rim=(*AMB[:3], .9), d=(0, -9)); burst(c, 330, 800, t, FG_[0], (1, 1, .9, 1), 620, 20, 2)
    elif k in (1, 3):                                        # face to face
        cuin(c, t, f, 1, z=.80, x0=380 - 70*eout(seg(e, 0, .1)), y0=-1840, lean=.06 + .10*eout(seg(e, 0, .1)))
        def an(k_): k_.save(); ca(k_, -300 - (90 + 230*(k == 3))*eout(seg(e, 0, .15)), -620, 1.0); anger(k_, 0, 640, 1500, P(STAND, lean=-.05 - .25*eout(seg(e, 0, .14)), head=-.3*eout(seg(e, 0, .14))), t, -1, ANGF(o=.1 if e < .3 else 1.1, mo=.8, b=-1.4 if k == 1 else .6), fl=lerp(1., .55, k/3.), sh=False); k_.restore()
        act(c, an, rim=(1, .8, .4, .9), d=(9, -7)); fist(c, lerp(200, 690, eout(seg(e, -.06, .08))) - 420*ease(seg(e, .13, .36)), 800 + 420*ease(seg(e, .13, .36)), 1.7, MAN, -.06); burst(c, 800, 730, t, FG_[k], (1, .9, .6, 1), 560, 18, k)
    else: ride(c, t, 60, -300, 1.45, cab(t, 'me', (0, 0, (.32, -.10), (.28, -.04)), F(o=1., b=-1.4, m=-.5, mo=.4), ANGF(mo=.9, b=.5)), roll=.06*math.sin(t*9), dents=10, sh=(12*math.sin(t*50), 0))
    c.restore(); cap(c, t, [("\"This is ", W1), ("MY", GOLD), (" car.\"", W1)], b(2), b(7.8), 1560, 96)
def belt(c, t, q):                                           # 21.6 click: the belt is for him
    inside(c, t, red=.25, seats=(250,)); f_ = ANGF(b=1.1, o=1.2, m=-.6, bh=.4)
    act(c, lambda k: (k.save(), ca(k, 0, -620, .95), anger(k, 0, 900 - 260, 1500, P(STAND, head=.04*math.sin(t*20)), t, 1, f_, fl=.5, sh=False), k.restore()), rim=(1, .8, .4, .8), d=(9, -7)); u = eout(seg(q, .05, .26)); ln(c, [(180, 1010), (lerp(180, 860, u), lerp(1010, 1760, u))], 96, INK); ln(c, [(180, 1010), (lerp(180, 860, u), lerp(1010, 1760, u))], 74, rgb('#4a5470')); u > .95 and (box(c, 780, 1640, 170, 130, rgb('#c23a3a'), 18, INK, 12), text(c, "CLICK", 540, 520, 170*back(seg(q, .26, .4)), W1, font="Anton", sp=6, out=.06, rot=-.05))
def s8(c, t):                                                # b8 - b12 brakes
    if t < b(9.6): belt(c, t, t - b(8)); return
    x = XH - dist(t); q = t - b(9.6); ride(c, t, lerp(120, 300, ease(q/1.)), lerp(-300, -300, q), lerp(1.2, 1.0, ease(q/.9)), cab(t, 'me', (-20, 10, (.1, .1), (.1, .12)), F(o=1.3, b=-.6, m=-.7, mo=.9), ANGF(b=1.1, mo=.6)), dents=10, brake=1., tilt=.055*ease(seg(q, 0, .15)), sh=(10*math.sin(t*70), 0), pre=lambda k: (house(k, x + 330), fam(k, x, t)), post_=lambda k: [dust(k, x_, 90, t, b(9.6) + .09*i, 9, i, (.8, .82, .9, 1), 150, .9, -500, .5) for i in range(9) for x_ in (-280, 285)])
def s9(c, t):                                                # stop. silence.
    q = t - b(12); x = XH - dist(t)
    if t < b(16): ride(c, t, lerp(300, 330, ease(q/1.6)), lerp(-300, -240, ease(q/1.6)), lerp(1.0, 1.32, ease(q/1.6)), cab(t, 'me', (-20, 10, (.1, .1), (.1, .12)), F(o=1.2, b=1., m=-.5, mo=.35), ANGF(b=1.1)), dents=10, brake=1., tilt=-.05*math.exp(-6*q)*math.cos(q*15), pre=lambda k: (house(k, x + 330), fam(k, x, t)), post_=lambda k: [dust(k, 285 - 40*i, 90, t, b(12) - .1 + .08*i, 9, i, (.8, .82, .9, 1), 150, 1.6, 60, .4) for i in range(5)]); cap(c, t, [("One hand", GOLD), (" away.", W1)], b(12.6), b(16), 1560, 96)
    elif t < b(20): e = t - b(16); inside(c, t, seats=(230,)); f_ = F(o=lerp(1.2, .9, ease(e/1.2)), b=1.1, m=-.6, lx=.9, ly=.2, tear=clamp((e - .4)/1.1)); cuin(c, t, f_, 1, z=1.0 + .06*e, x0=20, y0=-1850); side(c, (1, .62, .28), .30, True, 760)
def s10(c, t):                                               # the same driver again
    q = t - b(20); x2 = lerp(-1000, 760, eout(seg(q, 1.0, 2.0))) + 1300*ein(seg(q, 2.3, 4.2)); hot = seg(q, 1.5, 1.8)*(1 - seg(q, 3.0, 3.6)); rc = ease(seg(q, 3.5, 4.15))*(1 - eout(seg(q, 4.2, 4.34))); sl = 4.2 < q < 4.9; f_ = F(o=1., m=.1) if q < 1.5 else fmix(F(o=1.2, b=-.9, m=-.6), F(o=.05 if 2.5 < q < 3.2 else 1., b=.0, m=.55), seg(q, 2.3, 2.9))
    ride(c, t, lerp(-60, -20, ease(q/4)), -300, lerp(1.06, 1.40, ease(q/3.4)), cab(t, 'me', (-24 + 60*rc, 22 - 34*hot - 20*rc, (lerp(.12, .36, rc), lerp(.08, -.02, rc)), (.12, .10)), f_, ANGF(b=lerp(.9, -1.5, max(hot, rc)) if not sl else 1.3, mo=.6*hot, m=.4 if rc > .2 else -.6, o=1.25 if sl else .8 + .3*hot, lx=1. if rc > .1 else .3)), dents=10, m='night', post_=lambda k: other(k, t, x2), sh=shks(t, [(D + 20*B + 1.45, 12, 6), (D + 20*B + 4.2, 14, 8)])); horn_(c, 560, 520, t, b(20) + 1.35); (4.2 < q < 4.75) and text(c, "SMACK", 470, 560, 120*back(seg(q, 4.2, 4.32)), W1, font="Anton", sp=4, out=.08, rot=-.07)
    cap(c, t, [("Anger", RED), (" still rides with him.", W1)], b(20) + .1, b(20) + 2.7, 1560, 80); cap(c, t, [("It just doesn't ", W1), ("drive.", GOLD)], b(20) + 2.8, 32.2, 1560, 92)
def s11(c, t):                                               # close on the back seat: belted, sulking ... and the loop
    q = t - 32.2; inside(c, t, red=.2, seats=(230,)); act(c, lambda k: (k.save(), ca(k, 60, -560, .95), anger(k, 0, 900 - 260, 1500, P(STAND, head=.10), t, 1, ANGF(o=.55 if q < 1. else 1.1, b=-.9, m=-.7, lx=-1. if q < 1. else 1., ly=.2), fl=.45, sh=False), k.restore()), rim=(1, .8, .4, .8), d=(9, -7), sweep=sweep(t, 0, .3)); ln(c, [(230, 1080), (860, 1800)], 90, INK); ln(c, [(230, 1080), (860, 1800)], 70, rgb('#4a5470')); cap(c, t, [("Who drives ", W1), ("yours?", GOLD)], 32.35, 34.12, 1560, 96)
SH = [(0, s3), (T1, s1), (T2, s2_), (T2B, s2b), (HIT[0] - 3*B, s4), (HIT[1] - 3*B, s5), (b(-12), s6), (D, s7), (b(8), s8), (b(12), s9), (b(20), s10), (32.2, s11)]
CUTS[:] = [(T1, 'l'), (T2, 'z'), (T2B, 'o'), (HIT[0] - 3*B, 'r'), (HIT[0] - CUTIN, 'z'), (HIT[1] - 3*B, 'r'), (HIT[1] - CUTIN, 'z'), (b(-7), 'r'), (b(-3.5), 'z'), (b(9.6), 'o'), (b(16), 'z'), (b(20), 'r'), (32.2, 'z')]
CUTS.clear(); draw = timed(shots(SH)); ED.HITS = [IGN, HIT[0], HIT[1], b(2), b(6)]; ED.BEAT = B; ED.DROP = 0.; ED.END = b(12)
def snd(out):
    s = Snd(DUR); s.horn(T1 + .12, .5, .30); s.horn(b(20) + 1.35, .5, .26); s.horn(HIT[0] - .8, .4, .14); s.horn(HIT[1] - .8, .4, .14); s.noise(0, T1, .10, 70, 800, .01, .05); s.noise(T1, T2, .05, 80, 600); s.noise(IGN, b(9.6), .09, 70, 700, .5, .2); s.noise(b(9.6), b(12), .34, 1400, 5200, .03, .05); s.noise(b(20), DUR, .04, 80, 500)
    s.evs([('impact', 0., .8), ('whoosh', T1, .8), ('swoosh_up', T1 + .1, .6), ('whoosh', T2, .6), ('thud', T2 + .55, .9), ('whoosh', T2B, .6), ('thud', T2B + .5, .8), ('riser', T2B, .5), ('whoosh', HIT[0] - 3*B, .5), ('whoosh', HIT[1] - 3*B, .5), ('riser', HIT[1] - 1., .4), ('impact', IGN, 1.), ('whoosh', IGN, 1.), ('pop', b(20) + 4.2, 1.), ('thud', b(20) + 4.2, .6), ('impact', HIT[0], 1.), ('clank', HIT[0] + .05, .8), ('impact', HIT[1], 1.), ('thud', HIT[1] + .1, .9), ('whoosh', b(-7), .6), ('riser', b(-6), .8), ('impact', D, 1.), ('thud', b(2), 1.), ('impact', b(2), .6), ('whoosh', b(4), .8), ('thud', b(6), 1.), ('impact', b(6), .7), ('click', b(8) + .26, 1.), ('clank', b(8) + .27, .7), ('thud', b(12), .9), ('whoosh', b(20) + 1.1, .5), ('click', 32.22, .6), ('ding', b(20) + 2.8, .3)]); [s.heart(b(12.6) + .8*k, .9) for k in range(4)]
    s.mix('f0498', 38.42 - D, out, [(0, 1.), (4.6, 1.), (5.2, 1.1), (6.4, 1.9), (7.4, 1.6), (17.6, 1.35), (18.2, 1.), (b(12), 1.), (b(12) + .1, .28), (b(19), .32), (b(20), .9), (DUR, 1.)])
main(draw, DUR, '1 - He Let Anger Drive', snd)
