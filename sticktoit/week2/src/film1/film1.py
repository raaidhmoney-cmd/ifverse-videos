"""HE WAITED 20 YEARS FOR ONE WORD. 60 s, 9:16. No counter. Loops: the last 'Now?' leads back to the first frame."""
from kit import *
exec(open('/home/claude/neon2/film/film.py').read().split("# ================= ACT 1")[0].split("from kit import *")[1], globals())
_f = open('/home/claude/neon2/film/film.py').read()
def grab(a, b): exec(_f[_f.index(a):_f.index(b, _f.index(a) + 5)], globals())
grab("def pic_at(", "def s_tape("); grab("def bag(", "def evening("); grab("def facade(", "def street("); grab("def bigshoe(", "def laces("); grab("def star(", "def s_e1("); grab("RC = [", "def s_f1("); grab("def chair(", "def finishline("); grab("LIMP = ", "def s_f4("); grab("KN = P(", "def s_g1("); 
DUR = 60.
def bl(t, s=0.): u = (t*1.0 + s) % 2.9; return .06 if u < .10 else 1.
def br(p, t, s=0.): return P(p, hip=p['hip'] + .0035*math.sin(t*2.6 + s), head=p['head'] + .012*math.sin(t*1.9 + s))
def street(c, t, cx, cy, z, m='night', n=None, u=0., sh=(0, 0), road=True): cam = Cam(cx, cy, z, *sh); city(c, cam, m, n or m, u, road=road); return cam
def hl(c, s, t, t0, t1, y, size=78, col=(1, 1, 1, 1), hand=False, rot=0., x=None):
    a = min(seg(t, t0, t0 + .10), 1 - seg(t, t1 - .15, t1)); a > 0 and text(c, s, x or W/2, y, size, col, font=HAND_ if hand else "Montserrat", sp=1.5, out=.075, a=a, scale=lerp(.80, 1, back(seg(t, t0, t0 + .20))), rot=rot)
def bub(c, s, x, y, t, t0, t1, size, kid=True): say(c, s, x, y, t, t0, t1, size, kid=kid)
def cuk(c, t, f, face_=1, s=1., head=0., z=1.42, x0=30, h=1900, dy=0., bob=0.):           # close on the boy
    x, y = hh(t, 6); c.save(); ca(c, x0*face_ + x, -1560 + y + dy - bob - 250, z); f = dict(f); f['o'] *= bl(t, .7); guy(c, 0, 0, h, P(STANDK, head=head + .012*math.sin(t*2)), face_, col=kc(s), lw=.08, hk=.14, fc=f, hair=HAIR); c.restore()
def cum(c, t, f, face_=1, head=0., lean=0., z=1.42, hair=HAIR, dy=0., bk=1):                     # close on the man
    x, y = hh(t, 6); c.save(); ca(c, 45*face_ + x, -1840 + y + dy - 150, z); f = dict(f); f['o'] *= bl(t, 1.6) if bk else 1; guy(c, 0, 0, 2250, P(STAND, head=head, lean=lean), face_, col=MAN, lw=.068, hk=.112, fc=f, hair=hair); c.restore()
def hbg(c, key='h', dx=0., L=0.): blurbg(c, key, lambda q: (q.save(), ca(q, 120, -420, 1.9), hall(q, 0., L, 0., 'night' if L < .5 else 'dawn', mark=True), q.restore()), 30, dx)
def ca_h(c, t, x, y, z): dx, dy = hh(t, 2.6); ca(c, x + dx, y + dy, z)
X0 = -255
# ---- 0.0 hook ----
def s0(c, t):
    hbg(c, 'h', -12*t); sw = seg(t, .35, 1.5); lit = math.sin(PI*clamp(sw)); c.save(); f = F(o=1.15, lx=lerp(-1, 1, ease(seg(t, .4, 1.45))), ly=-.8, bh=.9, b=.25, m=.45) if t < 1.6 else fmix(F(o=1.1, lx=1, ly=-.6, bh=.6, b=.4, m=.3), F(o=.95, lx=.0, ly=.0, b=1.1, m=-.5), seg(t, 1.6, 2.2)); cuk(c, t, f, 1, 1., head=lerp(-.10, .05, ease(seg(t, 1.5, 2.3))), z=lerp(1.24, 1.36, t/2.8), dy=-10); c.restore()
    if 0 < sw < 1:                                           # somebody walks past the lamp
        x = lerp(-700, W + 700, sw); g = cairo.LinearGradient(x - 420, 0, x + 420, 0); [g.add_color_stop_rgba(p_, 0, 0, .03, a_) for p_, a_ in ((0, 0), (.3, .62), (.7, .62), (1, 0))]; c.set_source(g); c.rectangle(0, 0, W, H); c.fill()
    hl(c, "He waited 20 years", t, .0 - .2, 2.8, 300, 84); hl(c, "for one word.", t, .95, 2.8, 412, 88, YEL)
# ---- 2.8 the promise ----
def s1(c, t):
    q = t - 2.8; vgrad(c, 0, 0, W, H, [(0, rgb('#d9a66b')), (1, rgb('#b87f4c'))]); r = random.Random(1)
    for i in range(15): c.set_source_rgba(.45, .26, .14, .16); c.set_line_width(5); y = 90 + i*130; c.move_to(0, y); c.curve_to(300, y + r.uniform(-40, 40), 700, y + r.uniform(-40, 40), W, y); c.stroke()
    x, y = hh(t, 5); c.save(); c.translate(W/2 + x, 1010 + y); z = lerp(1, 1.09, q/1.9); c.scale(z, z); u = clamp((q + .5)/1.9); S_ = 4.3; paper(c, 0, 0, S_, -.04, prog=u); n = u*len(STROKES); i = min(int(n), len(STROKES) - 1); p = STROKES[i][0]; k = min(int((n - i)*len(p)), len(p) - 1) if n < len(STROKES) else len(p) - 1
    px, py = p[k][0]*S_ + 6*math.sin(t*34)*(u < 1), p[k][1]*S_; cc_ = STROKES[i][1]; c.save(); c.translate(px, py); c.rotate(-.75); box(c, 0, -17, 190, 34, cc_, 8, INK, 7); poly(c, [(4, -14), (-26, 0), (4, 14)], mixc(cc_, (0, 0, 0, 1), .15)); c.restore(); ax, ay = px + 128, py + 98
    for ww, cc in ((150, INK), (132, YEL)): c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(ww); c.set_source_rgba(*cc); c.move_to(ax - 8, ay - 90); c.curve_to(ax + 80, ay + 30, ax + 230, ay + 320, ax + 420, ay + 1100); c.stroke()
    for k_ in range(3):
        for ww, cc in ((66, INK), (50, YEL)): c.set_line_width(ww); c.set_source_rgba(*cc); c.move_to(ax + 10 - 4*k_, ay - 118 + 44*k_); c.line_to(ax - 62 + 6*k_, ay - 112 + 44*k_); c.stroke()
    c.restore(); hl(c, "At 8, he made a promise.", t, 2.8, 4.7, 400, 66)
def s2_(c, t):                                               # 4.7 - 6.5 on the wall
    q = t - 4.7; c.save(); ca_h(c, t, 225, lerp(-330, -345, q/1.8), lerp(1.75, 1.92, ease(q/1.8))); on = q > .45; hall(c, t, 1., 0, 'day', pic_at(PX, PY, -.03) if on else None, lamp=0); cord(c, 1.)
    tip = P(STANDK, hip=.49, n=(.17, -.35), f=(.02, -.36), head=-.25, nf=(.05, .03), ff=(-.06, .03)); out_ = P(STANDK, n=(.10, .24), f=(-.12, .24), head=-.18); p = seq(t, [(4.7, tip), (5.3, tip), (5.55, P(CHEER, head=-.2)), (6.6, P(CHEER, head=-.2))]); hop = 34*abs(math.sin((q - .8)*8.5))*(q > .8)
    J = boy(c, 212, -hop, p, F(o=1.1, ly=-1, bh=.8, m=1, mo=.6 if q > .7 else .0), 1.); on or pic_at(J['nh'][0] + 40, J['nh'][1] - 50, -.03, tape=(0, 0))(c); dust(c, PX, PY + 70, t, 5.16, n=6, seed=1, R=60, col=(1, .95, .8, 1)); motes(c, t, .5); c.restore(); hl(c, "\"I'm going to win.\"", t, 5.35, 6.5, 400, 96, YEL, True)
def s3(c, t):                                                # 6.5 - 8.1 years
    q = t - 6.5; u = q/1.6; c.save(); ca_h(c, t, 310, -350, 1.85); L = lerp(1., 0., ease(u*1.2))*.75 + .25*(.5 + .5*math.cos(q*4*2*PI))*(1 - u); sag = ease(seg(q, .30, .55)); fall = seg(q, .75, 1.20)
    if fall <= 0: pc, pp = pic_at(PX + 8*sag, PY + 26*sag, -.03 + .42*sag + .05*math.sin(t*11)*sag, tape=(1, sag < .1), dusty=.8*u), None
    else: pc, pp = None, (lambda c_: paper(c_, lerp(PX + 8, 482, ease(fall)), PY + 26 + 245*fall*fall, .95, .39 + .55*fall, dusty=.8))
    hall(c, t, L, 0, 'day' if L > .5 else 'night', pc, mark=q > .7, lamp=1 - L, pap=pp); cord(c, L); c.restore(); hl(c, "20 YEARS LATER", t, 6.75, 8.1, 420, 84)
# ---- 8.1 every evening, a new angle each time, faster and faster ----
def pas(c, t, t0, wea, ans, prop, s, pose, fk, arms, fa, cam, v=440, x0=X0, ta=.3, tb=.95, lean=.10, ask="Now?", ks=96, as_=66, ay=None, crowd=None, kw=0., kp=(None, 420)):
    q = t - t0; x = x0 + v*q; cx, cy, z = cam(q, x); c.save(); ca_h(c, t, cx, cy, z); hall(c, t, 0, 1 - ease(seg(q, .05, .5)), wea, mark=True); cord(c, 0); bx = 245; f_ = -1 if x < bx + 10 else 1; k = dict(fk); k['lx'] = 1.; k['ly'] = -1. if abs(x - bx) < 320 else -.5; k = fmix(k, F(**{**k, 'b': 1., 'm': -.7, 'bh': 0, 'mo': 0}), seg(q, tb + .1, tb + .5)); k['o'] *= bl(t, .4)
    if ask and ta < q < ta + .35: k['mo'] = .55
    boy(c, bx, 0, br(pose(t), t), k, s, f_)
    if crowd: crowd(c, x, t)
    p = gait(x - x0, AH, lean=lean); p = P(p, **arms) if arms else p; a = dict(fa); a['mo'] = .5 if tb < q < tb + .3 else 0.; J = adult(c, x, 30, p, a, 1, prop=prop); motes(c, t, .55); c.restore()
    if ask: hl(c, ask, t, t0 + ta, t0 + tb + .02, kp[1], ks, YEL, True, x=kp[0])
    hl(c, ans, t, t0 + tb, 999, 420, as_)
st = lambda t: STANDK; si = lambda t: sitk(t, .6); sd = lambda t: P(sitk(t, 0), lean=.18, head=.35)
def s4(c, t): pas(c, t, 8.1, 'night', "\"Tomorrow.\"", bag, 1., st, F(o=1.15, bh=1, m=1.), None, F(o=.55, b=.5, m=-.4, ly=.4), lambda q, x: (0 + 14*q, -395, 1.27 + .02*q), ks=150, ta=.35, tb=1.05)
def s4c(c, t): q = t - 10.3; hbg(c, 'h', -14*q); u = seg(q, .15, .8); cuk(c, t, fmix(F(o=1.15, lx=1, ly=-.7, bh=1, m=.9), F(o=.85, lx=.2, ly=.9, b=1.1, m=-.6), u), 1, lerp(1., .85, u), head=lerp(-.10, .20, ease(u)), z=1.36 + .05*q)
def s5(c, t): pas(c, t, 11.5, 'rain', "\"It's raining.\"", umbrella, .78, st, F(o=1.05, bh=.6, m=.5), dict(n=(.16, .02)), F(o=.8, b=.2, m=-.3), lambda q, x: (205, -235, 2.25 - .06*q), x0=-90, v=430, ks=128, ta=.12, tb=.72, kp=(850, 690))
def s6(c, t): pas(c, t, 13.0, 'night', "\"Monday.\"", pizza, .58, si, F(o=1., bh=.3, m=.2), dict(n=(.17, .00), f=(.17, .02)), F(o=.9, m=.1, ly=.6), lambda q, x: (lerp(40, x + 60, ease(q/1.2)), -390, 1.42), x0=-60, v=500, ks=108, ta=.08, tb=.6)
def pals(c, x, t): [guy(c, x - 170*i - 30, 24, AH*(1. - .03*i), gait(x*1. + 90*i, AH, lean=.02), 1, col=col, lw=.068, hk=.112, fc=F(o=1, m=1, mo=.4), prop=party) for i, col in ((1, rgb('#7d6a94')), (2, rgb('#5f7f90')))]
def s7(c, t): pas(c, t, 14.3, 'fire', "\"After New Year.\"", party, .38, si, F(o=.9, b=.4, m=-.1), None, F(o=.9, m=.6, bh=.4), lambda q, x: (30, -390, 1.30), x0=-60, v=520, ks=88, ta=.05, tb=.5, crowd=pals)
def s8(c, t): pas(c, t, 15.5, 'snow', "\"I'm too old.\"", None, .18, sd, F(o=.8, b=.9, m=-.4), dict(f=(-.16, .10)), F(o=.45, b=.6, m=-.5), lambda q, x: (225, -250, 2.0 + .1*q), x0=60, v=420, lean=.24, ks=80, ta=.05, tb=.5, ask="now?", kp=(880, 800))
# ---- 16.7 nobody asks ----
def s9(c, t):
    q = t - 16.7; X_ = K(t, [(16.7, X0), (17.9, 240., lin), (18.45, 330., eout), (20, 330.)]); c.save(); ca_h(c, t, lerp(0, 60, ease(q/2)), -395, 1.28 + .03*q); hall(c, t, 0, 1 - ease(seg(q, .05, .5)), 'night', mark=True, peek=True); cord(c, 0); [shoe(c, (x_, -10), BH*1.02, KS) for x_ in (212, 256)]
    p = seq(t, [(16.7, lambda w: gait(X_ - X0, AH, lean=.14)), (18.2, lambda w: gait(X_ - X0, AH, lean=.14)), (18.45, P(UP, lean=.08, head=.05)), (20, P(UP, head=.10))]); adult(c, X_, 30, p, F(o=(.55 if q < 1.7 else 1.)*bl(t, .2), ly=.6 if q < 1.7 else 0, b=.4, m=-.3), 1, prop=bag); motes(c, t, .5); c.restore()
def s10(c, t):                                               # 18.6 - 19.6 his face
    q = t - 18.6; hbg(c, 'h', 10*q); cum(c, t, fmix(F(o=.75, lx=.4, ly=.1, b=.1, m=-.2), F(o=1.2, lx=-1, ly=.3, b=.9, m=-.35), seg(q, .3, .5)), head=lerp(.06, -.02, ease(seg(q, .3, .5))), z=1.36 + .07*q)
def s11(c, t):                                               # 19.6 - 21.0 the empty bench
    q = t - 19.6; c.save(); ca_h(c, t, 262, lerp(-215, -120, ease(q/1.4)), lerp(1.7, 2.5, ease(q/1.4))); hall(c, t, 0, 0, 'night', mark=True, peek=True); [shoe(c, (x_, -10), BH*1.02, KS) for x_ in (212, 256)]; motes(c, t, .8, 60, 460, -500, 20); c.restore()
def s12(c, t):                                               # 21.0 - 22.6 the paper
    q = t - 21.; c.save(); ca_h(c, t, 330, lerp(-265, -285, q/1.6), lerp(1.75, 1.95, ease(q/1.6))); pull = ease(seg(q, .55, 1.1)); hall(c, t, 0, 0, 'night', mark=True, peek=q < .55, cab=26*ease(seg(q, .2, .55)) + 3*math.sin(t*50)*(.2 < q < .6)); [shoe(c, (x_, -10), BH*1.02, KS) for x_ in (212, 256)]
    A_ = P(KNEE, hip=.22, lean=.46, n=(.34, .24), f=(.30, .16), head=.2); p = seq(t, [(21., A_), (21.5, A_), (22.1, P(KNEE, hip=.22, lean=.22, n=(.26, .06), f=(.22, .10), head=.25)), (23, P(KNEE, hip=.22, lean=.20, n=(.24, .05), f=(.20, .09), head=.28))]); J = adult(c, 226, 30, p, F(o=1.1, lx=.6, ly=.9, b=.7, m=-.2), 1)
    if q > .5: paper(c, lerp(430, J['nh'][0] + 50, pull), lerp(-40, J['nh'][1] - 20, pull), .8, lerp(-1.2, -.08, pull), dusty=.9); dust(c, 420, -40, t, 21.6, n=14, seed=3, R=130, col=(.7, .68, .66, 1), life=1.1)
    motes(c, t, .6); c.restore()
def s13(c, t):                                               # 22.6 - 27.0 the back of it
    q = t - 22.6; hbg(c, 'h'); dark(c, .35); x, y = hh(t, 5); fl = seg(q, .75, 1.15); back_ = fl > .5; sx = max(.02, abs(math.cos(PI*ease(fl)))); S_ = 3.75; z = 1.0 + .03*q; c.save(); c.translate(W/2 + x, 900 + y); c.scale(z, z); c.save(); c.scale(sx, 1)
    if not back_: paper(c, 0, 0, S_, .02, dusty=.9*(1 - ease(seg(q, .1, .5))))
    else:
        c.save(); c.scale(S_, S_); box(c, -110, -80, 220, 160, rgb('#efe4c6'), 3, rgb('#2a2433'), 2.2); a1 = "To me when I'm big:"; n1 = int(len(a1)*seg(q, 1.15, 1.9)); text(c, a1[:n1], -88, -32, 20, rgb('#3b4a78'), font=HAND_, sp=.4, out=0, align=0); a2 = "DID WE WIN?"; n2 = int(len(a2)*seg(q, 2.35, 3.0) + .01); text(c, a2[:n2], -88, 21, 29, BLU, font=HAND_, sp=1, out=0, align=0); q > 3.05 and crayon(c, [(-84, 34), (-30, 38), (30, 33), (lerp(30, 82, ease(seg(q, 3.05, 3.3))), 37)], YEL, 5, 3); c.restore()
    c.restore()
    for s_ in (-1, 1):
        bx = s_*(420*max(.35, sx) + 6)
        for ww, cc in ((172, INK), (150, mixc(MAN, (.2, .25, .4, 1), .10))): c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(ww); c.set_source_rgba(*cc); c.move_to(bx, 245); c.curve_to(bx + s_*20, 430, bx + s_*60, 760, bx + s_*110, 1300); c.stroke()
        for ww, cc in ((74, INK), (56, MAN)): c.set_line_width(ww); c.set_source_rgba(*cc); c.move_to(bx - s_*6, 220); c.line_to(bx - s_*66, 180); c.stroke()
    c.restore()
def s14(c, t):                                               # 27.0 - 28.8
    q = t - 27.; hbg(c, 'h', -10*q); f = fmix(F(o=1.15, lx=.3, ly=1, b=.6, m=-.2), F(o=.95, lx=.1, ly=.6, b=1.5, m=-.95), seg(q, .1, .7)); f['tear'] = clamp((q - .35)/1.1); f['m'] += .12*math.sin(t*23)*(q > .6)
    if q > 1.35: f = fmix(f, F(o=1.25, lx=-1, ly=0, b=.9, m=-.3, tear=1), seg(q, 1.35, 1.5))
    cum(c, t, f, head=.10 - .14*ease(seg(q, 1.35, 1.6)), lean=.03, z=1.34 + .08*q)
def s15(c, t):                                               # 28.8 - 31.2 WAIT
    q = t - 28.8; u = ease(q/2.3); cam = street(c, t, lerp(-205, -120, u), -170, lerp(1.10, 1.22, u), 'night'); hx, hy = hh(t, 3); c.save(); cam.apply(c); c.translate(hx, hy); lamps(c, cam, 'night'); facade(c, t); kx = -60 + 170*min(q, 1.1); turned = q > 1.55
    boy(c, kx, 44, P(gait(kx, BH, lean=.12), head=.34) if q < 1.1 else P(STANDK, head=.1), F(o=.7 if not turned else 1.15, b=1.1, ly=.7 if not turned else -.4, m=-.5 if not turned else 0), .0, -1 if turned else 1); X_ = K(t, [(28.8, -640.), (29.35, -480., lin), (29.7, -400., eout), (33, -400.)])
    adult(c, X_, 44, seq(t, [(28.8, lambda w: gait(X_, AH, True)), (29.35, lambda w: gait(X_, AH, True)), (29.6, P(UP, lean=.38, n=(.36, .0), f=(-.10, .22), nf=(.20, 0), ff=(-.18, 0))), (32, P(UP, lean=.32, n=(.36, .02), f=(-.08, .22), nf=(.20, 0), ff=(-.18, 0)))]), F(o=1.2, b=1.2, m=.1, mo=.9 if .6 < q < 1.4 else .15), 1); c.restore(); rain(c, t, .8*seg(q, .6, 1.8), n=150, slant=.12); hl(c, "WAIT!", t, 29.45, 30.7, 400, 150)
def s16(c, t):                                               # 31.2 - 32.2 laces
    q = t - 31.2; blurbg(c, 'st', lambda q_: city(q_, Cam(300, -240, 1.6), 'night', 'night', 0), 34, 10*q); vgrad(c, 0, 1330, W, 700, [(0, rgb('#2c3448')), (1, rgb('#0f1320'))]); fl = q > .5; e = q - .5*fl; tight = eout(seg(e, .15, .28)); k = 12*math.sin(t*60)*max(0, 1 - (e - .25)/.2)*(e > .15); x, y = hh(t, 5); c.save(); c.translate(W/2 + x + k, 1300 + y); c.scale(-1.0 if fl else 1.0, 1.0); c.translate(-40, 0); ox, oy, L = bigshoe(c, tight, e)
    for s_ in (-1, 1):
        hx, hy = ox + s_*(L*1.05 + 26), oy - 10
        for ww, cc in ((150, INK), (128, mixc(MAN, (.2, .25, .4, 1), .12 if s_ < 0 else 0))): c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(ww); c.set_source_rgba(*cc); c.move_to(hx, hy); c.curve_to(hx + s_*110, hy - 200, hx + s_*170, hy - 520, hx + s_*190, hy - 1300); c.stroke()
        for ww, cc in ((64, INK), (46, MAN)): c.set_line_width(ww); c.set_source_rgba(*cc); c.move_to(hx - s_*8, hy + 34); c.line_to(hx - s_*52, hy + 20); c.stroke()
    c.restore(); rain(c, t, .6, n=70, slant=.12)
def s17(c, t):                                               # 32.2 - 33.6 the word
    q = t - 32.2; blurbg(c, 'st', lambda q_: city(q_, Cam(300, -240, 1.6), 'night', 'night', 0), 34, -12*q); up = ease(seg(q, 0, .35)); cum(c, t, F(o=1.05, lx=.8, ly=lerp(.8, 0, up), b=lerp(.8, -1.1, up), m=lerp(-.3, .2, up), mo=.5 if .6 < q < .95 else 0.), head=lerp(.26, .0, up), lean=lerp(.10, .02, up), z=lerp(1.34, 1.50, q/1.4), bk=0); rain(c, t, .8, n=130, slant=.12); hl(c, "\"Now.\"", t, 32.8, 33.6, 340, 170)
# ---- 33.6 DROP ----
def dusts(c, t, t0, x0, v, n=14, col=(.75, .85, 1, 1)): [dust(c, x0 + v*(k*.15), 46, t, t0 + k*.15, n=5, seed=k, R=58, life=.42, col=col, a=.55) for k in range(n) if t0 + k*.15 < t < t0 + k*.15 + .5]
def s18(c, t):                                               # 33.6 - 35.7
    q = t - 33.6; x = -380 + 640*q; cam = street(c, t, x + 60*ease(q) + 40, -165, lerp(1.42, 1.18, ease(q/1.2)), 'rain', sh=(11*math.exp(-q*6)*math.sin(t*60), 9*math.exp(-q*6)*math.cos(t*47))); c.save(); cam.apply(c); lamps(c, cam, 'rain'); facade(c, t); kidrun(c, x + 215, t, eout(seg(q, 0, .3)), x0=-100); runner(c, x, t, lean=.20); dusts(c, t, 33.62, -400, 640); c.restore(); rain(c, t, .9, n=200, slant=.22); flash(c, t, 33.6, .9, .22)
def s19(c, t):                                               # 35.7 - 37.7 one lamp post, and he is finished
    q = t - 35.7; X_ = K(t, [(35.7, -330.), (36.4, -20., eout), (38, -20.)]); cam = street(c, t, lerp(110, 165, ease(q)), -175, lerp(1.25, 1.45, ease(q/2)), 'rain'); hx, hy = hh(t, 3); c.save(); cam.apply(c); c.translate(hx, hy); lamps(c, cam, 'rain'); mk = seg(q, .8, 1.3); post_(c, 0, mk); GAS = lambda w: P(UP, hip=.42, lean=.75, n=(.16, .20), f=(.06, .27), nf=(.12, 0), ff=(-.14, 0), head=-.25 + .07*math.sin(w*11))
    adult(c, X_, 44, seq(t, [(35.7, lambda w: gait(X_, AH, True, lean=.14)), (36.2, lambda w: gait(X_, AH, True, lean=.14)), (36.5, GAS), (38, GAS)]), F(o=.55 if q > .7 else .9, b=.9, m=-.3, mo=.6 + .3*math.sin(t*11), sw=.6), 1, sh_=RUN); kx = K(t, [(35.7, -60.), (36.35, 330., eout), (40, 330.)]); up = P(STANDK, n=(.30, -.10 + .03*math.sin(t*30)*(mk < 1)), f=(-.04, .24), head=-.1); jog = lambda w: P(CHEER, hip=.47 + .03*abs(math.sin(w*9)))
    boy(c, kx, 36, seq(t, [(35.7, lambda w: gait(kx, BH, True)), (36.2, lambda w: gait(kx, BH, True)), (36.45, up), (37.05, up), (37.25, jog), (38, jog)]), F(o=1.15, bh=1, m=1, mo=.6 if q > 1.4 else 0), 1., -1); c.restore(); rain(c, t, .7, n=150, slant=.15); hl(c, "One.", t, 36.95, 37.7, 420, 150, YEL, True)
def trk(c, t, t0, m, n, u, x0, v, z, wea=None, off=205, f=None, lean=.24):
    q = t - t0; x = x0 + v*q; cam = street(c, t, x + 110, -165, z + .03*q, m, n, u); c.save(); cam.apply(c); lamps(c, cam, n if u > .5 else m); k0 = math.floor((x - 900)/900); [post_(c, k, 1.) for k in range(k0, k0 + 4)]; kidrun(c, x + off, t); runner(c, x, t, lean=lean, f=f); dusts(c, t, t0, x0, v, 12, (1, 1, 1, 1)); c.restore(); wea == 'snow' and snow(c, t, 1.)
def s20(c, t): trk(c, t, 37.7, 'snow', 'snow', 0, 5000, 1000, 1.20, 'snow', f=F(o=.9, b=-.8, m=-.1)); hl(c, "Ten.", t, 37.8, 38.9, 420, 150, YEL, True)
def s21(c, t):                                               # 38.9 - 40.7 the hill
    q = t - 38.9; vgrad(c, 0, 0, W, H, [(0, rgb('#2a2154')), (.40, rgb('#9a4470')), (.62, rgb('#f58a5c')), (.8, rgb('#ffd38a'))]); circ(c, 640 - 14*q, 1010 + 16*q, 300, rgb('#ffe6ad')); r = random.Random(3); [shade(c, (r.uniform(0, W) + 14*t) % W, r.uniform(260, 900), 300, (1, .75, .66), .16, ry=22) for i in range(8)]; hy = lambda x: 1400 - 230*math.exp(-((x - 700)/420.)**2) + 12*math.sin(x*.012)
    for dx, dy, cc in ((0, -60, rgb('#7c3f6c')), (380, 30, rgb('#55305c'))): c.move_to(0, H); [c.line_to(i*40, 1290 + dy - 70*math.sin(i*.17 + dx) - 40*math.sin(i*.31 + dx)) for i in range(29)]; c.line_to(W, H); c.close_path(); c.set_source_rgba(*cc); c.fill()
    c.move_to(0, H); [c.line_to(i*20, hy(i*20)) for i in range(56)]; c.line_to(W, H); c.close_path(); SIL = rgb('#1c1330'); c.set_source_rgba(*SIL); c.fill(); X_ = 210 + 230*q
    for x_, h, col, hk, lw in ((X_, 300, SIL, .112, .072), (X_ + 140, 176, mixc(YEL, SIL, .10), .14, .084)): sl = (hy(x_ + 6) - hy(x_ - 6))/12; guy(c, x_, hy(x_) + 3, h, gait(x_, h, True, lean=.28 - sl*.3), 1, col=col, far=mixc(col, (0, 0, 0, 1), .2), lw=lw, hk=hk, hair=SIL, outline=False)
    hl(c, "A hundred.", t, 39.0, 40.7, 420, 140, YEL, True)
def s22(c, t):                                               # 40.7 - 42.7 the race leaves him
    q = t - 40.7; go = max(0, q - .5); cam = street(c, t, lerp(130, 210, ease(q/2)), -175, 1.16 + .03*q, 'day', road=False, sh=(9*math.exp(-go*7)*math.sin(t*60)*(go > 0), 0)); c.save(); cam.apply(c); gate(c, -110, "RACE DAY", 640)
    for i in range(5): x = 130 + 105*i + (0 if go <= 0 else (600 + 34*i)*go + 260*go*go); h = 520 + 14*((i*7) % 3 - 1); R_ = P(KNEE, hip=.40, lean=.40, n=(.14, .10), f=(-.10, .14), nf=(.18, 0), ff=(-.22, 0), head=-.2); shadow(c, x, 20, h); J = guy(c, x, 20, h, R_ if go <= .02 else gait(x, h, True), 1, col=RC[i], lw=.068, hk=.112, fc=F(o=.9, b=-1, m=-.2), shoes=RUN); bib(c, J, h, str(11 + 7*i))
    X_ = -40 + 280*max(0, go - .1); J = adult(c, X_, 56, P(UP, lean=.2) if go < .1 else gait(X_, AH, True, lean=.18), F(o=1.05, b=.5, lx=.6, m=-.1), 1, sh_=RUN); bib(c, J, AH, "28"); kx = X_ - 165; boy(c, kx, 52, STANDK if go < .1 else gait(kx, BH, True), F(o=1.15, bh=1, m=1, mo=.4), 1.); c.restore()
def fin(c, t, z, cx, cy, sh=(0, 0)):
    cam = street(c, t, cx, cy, z, 'sunset', road=False, sh=sh); c.save(); cam.apply(c); gate(c, 60, "FINISH"); r = random.Random(6)
    for i in range(26): c.save(); c.translate(-700 + i*88 + r.uniform(-20, 20), 60 + r.uniform(0, 190)); c.rotate(r.uniform(0, 3)); box(c, -9, -5, 18, 10, (*(RC[i % 5])[:3], .7)); c.restore()
    return cam
def s23(c, t):                                               # 42.7 - 46.7 evening; nobody is left; he still comes
    q = t - 42.7; X_ = K(t, [(42.7, -560.), (45.4, 250., lin), (45.9, 330., eout), (48, 330.)]); u = ease(q/3.4); x, y = hh(t, 2.5); fin(c, t, lerp(1.05, 1.42, u), lerp(120, 350, u) + x, lerp(-200, -185, u) + y, sh=(8*math.exp(-max(0, t - 46.15)*7)*math.sin(t*55)*(t > 46.15), 0)); chair(c, 720, 26, ease(seg(q, .1, .6))); G_ = 560 + 260*q; guy(c, G_, 30, 510, gait(G_, 510), 1, col=mixc(RC[3], rgb('#5b3a55'), .45), lw=.068, hk=.112)
    kx = X_ + 175 if t < 45.7 else lerp(X_ + 175, 560, ease(seg(t, 45.7, 46.4))); DN = P(KNEE, hip=.25, nf=(.16, 0), ff=(-.24, 0), lean=.38, n=(.11, .27), f=(.02, .28), head=.45); J = adult(c, X_, 52, seq(t, [(42.7, lambda w: LIMP(X_, AH)), (45.7, lambda w: LIMP(X_, AH)), (46.15, DN, ein), (48, DN)]), F(o=.5, ly=.8, b=.9, m=-.3, mo=.5 + .3*math.sin(t*9), sw=1), 1, sh_=RUN); bib(c, J, AH, "28"); dust(c, 330, 50, t, 46.15, n=14, seed=4, R=130, col=(.95, .75, .65, 1)); boy(c, kx, 44, gait(kx, BH) if t < 46.4 else STANDK, F(o=1.1*bl(t), lx=-.6, b=.5, m=.1), 1., 1 if t < 46.3 else -1); c.restore(); hl(c, "Everybody went home.", t, 42.85, 45.0, 420, 76)
def wbg(c, dx=0.): blurbg(c, 'end', lambda q_: city(q_, Cam(700, -250, 1.5), 'sunset', 'sunset', 0, road=False), 32, dx)
def s24(c, t): q = t - 46.7; wbg(c, -8*q); cuk(c, t, F(o=1.2, lx=.6, bh=1, b=.5, m=.25, mo=.5 if .25 < q < .9 else 0), -1, 1., head=.02, z=1.34 + .04*q); hl(c, "\"Did we win?\"", t, 46.9, 48.6, 420, 130, YEL, True)
def s25(c, t): q = t - 48.6; wbg(c, 8*q); f = fmix(F(o=.9, lx=.8, b=.9, m=-.2, mo=.4), F(o=.6, lx=.2, ly=1, b=1.3, m=-.7), seg(q, .15, .5)); f['mo'] = .45 if .5 < q < 1.0 else 0; f['sw'] = .8; cum(c, t, f, head=.03 + .14*ease(seg(q, .15, .5)), z=1.34 + .05*q); hl(c, "\"We came last.\"", t, 49.05, 50.5, 370, 88)
def s26(c, t):                                               # 50.5 - 53.1
    q = t - 50.5; wbg(c, -8*q); u = seg(q, .95, 1.15); f = F(o=1.05, lx=lerp(.6, -.6, ease(seg(q, .1, .4))), ly=lerp(.2, -1, ease(seg(q, .1, .4))), b=.3, bh=.6, m=-.05) if q < .95 else F(o=1.25, lx=.4, bh=1.2, m=1., mo=.95, happy=1. if q > 1.35 else 0); cuk(c, t, f, -1, 1., head=lerp(-.05, -.14, u), z=1.36 + .10*eout(u), bob=28*abs(math.sin((q - 1.1)*8))*(1.1 < q < 2.2)); hl(c, "\"But we CAME!\"", t, 51.45, 53.1, 420, 134, YEL, True)
def s27(c, t):                                               # 53.1 - 56.3 the medal
    q = t - 53.1; x, y = hh(t, 2.5); fin(c, t, lerp(1.55, 1.75, ease(q/3)), 440 + x, -215 + y); hug = ease(seg(q, .8, 1.25)); gone = ease(seg(q, 1.8, 2.5)); kx = lerp(560, 458, ease(seg(q, .0, .4)) + .15*hug); MX = 350; p = blend(P(KN, head=.12), P(KN, n=(.24, .10), f=(.26, .15), lean=.30, head=.25), hug*(1 - gone)); p = blend(p, P(KN, head=-.05, n=(.06, .12), f=(.02, .28)), gone); f = F(o=1.05, m=.8, b=.4, happy=1. if hug > .3 and gone < .7 else 0, ly=.6 if gone > .7 else 0, tear=.9 if q < 2.2 else 0); J = adult(c, MX, 52, p, f, 1, sh_=RUN, hair=mixc(HAIR, YEL, gone))
    if gone < 1: Q = boy(c, kx, 44, blend(P(STANDK, n=(.30, -.10), f=(.26, -.08), head=-.05), P(STANDK, lean=.10, n=(.26, .02), f=(.28, .08), head=.12), hug), F(o=1.1, m=1, happy=1. if hug > .3 else 0), 1., -1, a=1 - gone)
    w_ = ease(seg(q, .4, .75)); medal(c, lerp(Q['nh'][0] if gone < 1 else 0, J['sh'][0] + 8, w_), lerp((Q['nh'][1] if gone < 1 else 0) + 40, J['sh'][1] + 96, w_), .95, .06*math.sin(t*4))
    if gone > 0:
        r = random.Random(4)
        for i in range(40): a_ = r.uniform(0, 1); u = clamp((q - 1.8 - a_*.4)/.8); 0 < u < 1 and circ(c, lerp(kx + r.uniform(-60, 60), J['sh'][0] + r.uniform(-20, 20), ease(u)), lerp(-r.uniform(20, 260), J['sh'][1] + r.uniform(0, 60), ease(u)) - 60*math.sin(PI*u), 7*(1 - u*.6), (*YEL[:3], .95*(1 - u*u)))
    c.restore()
def s28(c, t):                                               # 56.3 - 60 card, and the question again
    q = t - 56.3; hbg(c, 'h', -6*q); dark(c, .6 - .6*seg(q, 1.95, 2.4)); hl(c, "The kid you were", t, 56.4, 58.35, 640 if q < 0 else 700, 88); hl(c, "is still at the door.", t, 56.9, 58.35, 820, 88)
    if q > 1.95: u = ease(seg(q, 1.95, 2.3)); cuk(c, t, F(o=1.2, lx=0, ly=-.2, bh=1, b=.3, m=.5, mo=.55 if 2.35 < q < 2.8 else 0), 1, 1., head=-.02, z=1.24, dy=-10 - 900*(1 - u)); hl(c, "Now?", t, 58.6, 60.3, 380, 200, YEL, True, rot=-.04)
SHOTS = [(0, s0), (2.8, s1), (4.7, s2_), (6.5, s3), (8.1, s4), (10.3, s4c), (11.5, s5), (13., s6), (14.3, s7), (15.5, s8), (16.7, s9), (18.6, s10), (19.6, s11), (21., s12), (22.6, s13), (27., s14), (28.8, s15), (31.2, s16), (32.2, s17), (33.6, s18), (35.7, s19), (37.7, s20), (38.9, s21), (40.7, s22), (42.7, s23), (46.7, s24), (48.6, s25), (50.5, s26), (53.1, s27), (56.3, s28)]
def draw(c, t): i = max(k for k in range(len(SHOTS)) if t >= SHOTS[k][0] - 1e-6); SHOTS[i][1](c, t)
ED.HITS = [33.6, 41.2]; FAST = ((33.65, 35.65), (37.75, 38.85), (41.3, 42.65)); ED.SPEED = lambda t: 700. if any(a < t < b for a, b in FAST) else 0.
if __name__ == "__main__":
    if sys.argv[1] == 'go': render(draw, DUR, '/home/claude/neon2/out/f1_v.mp4'); print('video ok')
    else:
        ims = []
        for t in [float(x) for x in sys.argv[2].split(',')]: s_, c_ = surf(W, H); draw(c_, t); im = cv2.resize(finish(s_), (216, 384), interpolation=cv2.INTER_AREA); cv2.putText(im, f'{t:.1f}', (5, 16), 0, .5, (0, 255, 255), 1); ims.append(im)
        n = 9
        while len(ims) % n: ims.append(np.zeros_like(ims[0]))
        cv2.imwrite('/tmp/f1.jpg', np.vstack([np.hstack(ims[i:i+n]) for i in range(0, len(ims), n)]), [1, 88])
