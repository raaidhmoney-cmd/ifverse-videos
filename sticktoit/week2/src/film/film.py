"""DID WE WIN? 2:01, 2.39:1 bars, no counter, no labels. The only strong colour is the boy."""
from kit import *
DUR = 121.; AH, BH = 540, 316
MAN = SKIN; HAIR = rgb('#5a4636'); KS = rgb('#f3efe6'); OFF = rgb('#3a4054'); RUN = rgb('#d9dee8')
STANDK = P(hip=.46, lean=.02, n=(.05, .30), f=(-.02, .31), nf=(.05, 0), ff=(-.06, 0))
def sitk(t, sw=1.): return P(hip=.415, lean=.05, n=(.14, .20), f=(.10, .22), nf=(.225, .16 + .035*sw*math.sin(t*5)), ff=(.20, .16 - .035*sw*math.sin(t*5)), head=0)
def boy(c, x, y, p, fc, s=1., face_=1, h=BH, a=1., col=None): shadow(c, x, y if p['hip'] > .42 or y < -20 else 0, h, .35); return guy(c, x, y, h, p, face_, col=col or kc(s), lw=.080, hk=.140, fc=fc, hair=HAIR, shoes=KS, a=a)
def adult(c, x, y, p, fc, face_=1, h=AH, a=1., sh_=OFF, prop=None, hair=HAIR, col=None): shadow(c, x, y, h, .4); return guy(c, x, y, h, p, face_, col=col or MAN, lw=.068, hk=.112, fc=fc, hair=hair, shoes=sh_, a=a, prop=prop)
# ================= ACT 1 : he was 8 =================
def s_draw(c, t):                                            # 0 - 3.0
    vgrad(c, 0, 0, W, H, [(0, rgb('#d9a66b')), (1, rgb('#b87f4c'))]); r = random.Random(1)
    for i in range(9): c.set_source_rgba(.45, .26, .14, .16); c.set_line_width(5); y = 90 + i*120; c.move_to(0, y); c.curve_to(600, y + r.uniform(-40, 40), 1300, y + r.uniform(-40, 40), W, y); c.stroke()
    z = lerp(1.0, 1.10, ease(t/3)); hx, hy = hh(t, 4); c.save(); c.translate(W/2 + hx, H/2 + hy); c.scale(z, z); u = clamp((t + .35)/2.45); paper(c, 0, -6, 4.3, -.035, prog=u)
    n = u*len(STROKES); i = min(int(n), len(STROKES) - 1); q = STROKES[i][0]; k = min(int((n - i)*len(q)), len(q) - 1) if n < len(STROKES) else len(q) - 1
    px, py = q[k][0]*4.3, q[k][1]*4.3 - 6; w = 6*math.sin(t*34)*(u < 1); lift = 160*ease(seg(t, 2.15, 2.6)); px += w + lift; py += lift*.7
    for x_, cc, col in ((40, 'c', (YEL, BLU, RED_)[i % 3]),):    # crayon and the small hand
        cc_ = STROKES[i][1]; c.save(); c.translate(px, py); c.rotate(-.75); box(c, 0, -17, 190, 34, cc_, 8, INK, 7); poly(c, [(4, -14), (-26, 0), (4, 14)], mixc(cc_, (0, 0, 0, 1), .15)); c.restore()
    ax, ay = px + 128, py - 92 + 190
    for ww, cc in ((150, INK), (132, YEL)): c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(ww); c.set_source_rgba(*cc); c.move_to(ax - 8, ay - 90); c.curve_to(ax + 80, ay + 30, ax + 330, ay + 320, ax + 620, ay + 760); c.stroke()
    for k_ in range(3): 
        for ww, cc in ((66, INK), (50, YEL)): c.set_line_width(ww); c.set_source_rgba(*cc); c.move_to(ax + 10 - 4*k_, ay - 118 + 44*k_); c.line_to(ax - 62 + 6*k_, ay - 112 + 44*k_); c.stroke()
    c.restore(); poly(c, [(0, 0), (900, 0), (200, H), (0, H)], (1, .95, .75, .10))
def pic_at(x, y, rot, s=.95, tape=(1, 1), dusty=0.):
    def f(c): paper(c, x, y, s, rot, dusty=dusty); [c.save() or c.translate(x, y) or c.rotate(rot) or box(c, k*88 - 24, -86, 48, 18, (1, .82, .3, .9), 2) or c.restore() for k, on in zip((-1, 1), tape) if on]
    return f
def s_tape(c, t):                                            # 3.0 - 6.0
    x, y = hh(t, 3); c.save(); ca(c, 210 + x + 40*ease(seg(t, 3, 6)), -285 + y, lerp(1.62, 1.78, ease(seg(t, 3, 6)))); up = ease(seg(t, 3.0, 3.5)); on = t > 3.75
    hall(c, t, 1., 0, 'day', pic_at(PX, PY, -.03) if on else None, lamp=0)
    tip = P(STANDK, hip=.49, n=(.17, -.35), f=(.02, -.36), head=-.25, nf=(.05, .03), ff=(-.06, .03)); p = seq(t, [(3.0, P(STANDK, n=(.16, -.05), f=(.10, -.05))), (3.45, tip), (4.15, tip), (4.5, P(STANDK, n=(.10, .24), f=(-.12, .24), head=-.18)), (6, P(STANDK, n=(.10, .24), f=(-.12, .24), head=-.18))])
    hop = 26*abs(math.sin((t - 4.6)*8))*(4.6 < t < 5.4); J = boy(c, 236, -hop, p, F(o=1.1, ly=-1, bh=.8, m=1, mo=.5 if 4.55 < t < 5.7 else .0, happy=0), 1.)
    if not on: pic_at(J['nh'][0] + 40, J['nh'][1] - 50, -.03 + .05*math.sin(t*9), tape=(0, 0))(c)
    dust(c, PX, PY + 70, t, 3.76, n=6, seed=1, R=60, col=(1, .95, .8, 1)); say(c, "When I'm big, I'll win.", -82, -262, t, 4.4, 5.95, 46); c.restore()
def s_years(c, t):                                           # 6.0 - 8.4   one wall, twenty years
    u = seg(t, 6.0, 8.4); x, y = hh(t, 2); c.save(); ca(c, lerp(256, 330, ease(u)) + x, lerp(-300, -285, u) + y, 1.80); cyc = (t - 6.0)*2.6; L = lerp(1., 0., ease(u))*.75 + .25*(.5 + .5*math.cos(cyc*2*PI))*(1 - u)
    sag = ease(seg(t, 6.7, 7.0)); fall = seg(t, 7.35, 7.95)
    if fall <= 0: pc = pic_at(PX + 8*sag, PY + 26*sag, -.03 + .42*sag + .05*math.sin(t*11)*sag, tape=(1, sag < .1), dusty=.8*u); pp = None
    else: pc = None; pp = lambda c_: paper(c_, lerp(PX + 8, 482, ease(fall)), PY + 26 + 330*fall*fall, .95, .39 + .55*fall, dusty=.8)
    hall(c, t, L, 0, 'day' if L > .5 else 'night', pc, mark=t > 7.2, lamp=0, pap=pp)
    c.restore(); dark(c, .75*ease(seg(t, 8.0, 8.4)))
    a = min(seg(t, 6.9, 7.2), 1 - seg(t, 8.15, 8.4)); text(c, "20 YEARS LATER", W/2, 908, 54, (1, 1, 1, 1), sp=16, out=.05, a=a)
# ================= ACT 2 : every evening =================
def bag(c, nh, fh, hd): box(c, nh[0] - 44, nh[1] + 14, 88, 62, rgb('#5a4636'), 8, INK, 7); c.set_source_rgba(*INK); c.set_line_width(7); c.arc(nh[0], nh[1] + 14, 18, PI, 2*PI); c.stroke()
def umbrella(c, nh, fh, hd):
    c.set_source_rgba(*INK); c.set_line_width(8); c.move_to(nh[0], nh[1] + 30); c.line_to(nh[0] + 6, nh[1] - 250); c.stroke(); c.move_to(nh[0] - 170, nh[1] - 226); c.curve_to(nh[0] - 130, nh[1] - 350, nh[0] + 140, nh[1] - 350, nh[0] + 182, nh[1] - 226); c.close_path(); c.set_source_rgba(*rgb('#46536e')); c.fill_preserve(); c.set_source_rgba(*INK); c.set_line_width(8); c.stroke()
def pizza(c, nh, fh, hd): box(c, nh[0] - 40, nh[1] - 22, 150, 22, rgb('#b98a5a'), 3, INK, 6)
def party(c, nh, fh, hd): poly(c, [(hd[0] - 30, hd[1] - 52), (hd[0] + 6, hd[1] - 150), (hd[0] + 40, hd[1] - 50)], rgb('#a34a5e')); c.set_source_rgba(*INK); c.set_line_width(6); c.move_to(hd[0] - 30, hd[1] - 52); c.line_to(hd[0] + 6, hd[1] - 150); c.line_to(hd[0] + 40, hd[1] - 50); c.close_path(); c.stroke()
def evening(c, t, t0, wea, ask, ans, prop, s, kp, fk, arms, fa, ta=.40, tb=1.1, asz=60, x0=-470, v=440, lean=.10, z0=1.13, big=46):
    q = t - t0; x = x0 + v*q; cx, cy = hh(t, 2.5); c.save(); ca(c, 60 + cx + 10*q, -285 + cy, z0 + .02*q); d = 1 - ease(seg(q, .15, .75)); hall(c, t, 0, d, wea, mark=True)
    bx = 245; f_ = -1 if x < bx + 10 else 1; k = dict(fk); k['lx'] = 1.; k['ly'] = -1. if abs(x - bx) < 320 else -.5; after = seg(q, tb + .1, tb + .7); k = fmix(k, F(**{**k, 'b': 1., 'm': -.7, 'bh': 0, 'mo': 0}), after)
    if ta < q < ta + .4 and ask: k['mo'] = .55
    boy(c, bx, *kp(t), k, s, f_)
    p = gait(x - x0, AH, lean=lean); p = P(p, **arms) if arms else p; a = dict(fa); a['mo'] = .5 if tb < q < tb + .35 else 0.; J = adult(c, x, 26, p, a, 1, prop=prop)
    if ask: say(c, ask, bx + 6, -BH*1.02 - (60 if kp(t)[0] > -20 else 118), t, t0 + ta, t0 + tb + .10, asz)
    say(c, ans, J['head'][0] + 20, J['head'][1] - 118, t, t0 + tb, t0 + tb + 1.35, big, kid=False); c.restore()
kstand = lambda t: (0, STANDK); ksit = lambda t: (0, sitk(t, .6)); ksad = lambda t: (0, P(sitk(t, 0), lean=.18, head=.35))
def s_b1(c, t): evening(c, t, 8.4, 'night', "Now?", "Tomorrow.", bag, 1., lambda q: (-abs(math.sin((q - 8.9)*9))*18 if 8.9 < q < 9.7 else 0, P(STANDK, n=(.10, .22), f=(-.08, .24), head=-.1)), F(o=1.15, bh=1, m=1.), None, F(o=.55, b=.5, m=-.4, ly=.4), ta=.55, tb=1.3)
def cu_bg(c, t, L=0., dx=0.): blurbg(c, f'hall{L:.1f}', lambda q: (q.save(), ca(q, 60, -330, 2.1), hall(q, 0., L, 0., 'night' if L < .5 else 'dawn', mark=True), q.restore()), 34, dx)
def s_b1c(c, t):                                             # 11.6 - 14.0 close: his smile goes
    q = t - 11.6; cu_bg(c, t, 0, -14*q); x, y = hh(t, 5); u = seg(q, .5, 1.3); c.save(); ca(c, 70 + x, -1590 + y, lerp(.93, 1.0, q/2.4))
    f = fmix(F(o=1.15, lx=1, ly=-.7, bh=1, m=.9), F(o=.85, lx=.2, ly=.9, b=1.1, m=-.55), u); f['o'] *= 0.05 if 1.5 < q < 1.62 else 1
    guy(c, 0, 0, 1900, P(STANDK, head=lerp(-.10, .22, ease(u)), lean=lerp(0, .06, u)), 1, col=kc(lerp(1., .85, u)), lw=.080, hk=.140, fc=f, hair=HAIR); c.restore()
def s_b2(c, t): evening(c, t, 14.0, 'rain', "Now?", "It's raining.", umbrella, .80, kstand, F(o=1.05, bh=.6, m=.5), dict(n=(.16, .02)), F(o=.8, b=.2, m=-.3), big=46)
def s_b3(c, t): evening(c, t, 16.8, 'night', "Now?", "Monday.", pizza, .60, ksit, F(o=1., bh=.3, m=.2), dict(n=(.17, .00), f=(.17, .02)), F(o=.9, m=.1, ly=.6), asz=52, v=470)
def s_b3c(c, t):                                             # 19.4 - 20.8 his feet stop swinging
    q = t - 19.4; cu_bg(c, t, 0, 8*q); x, y = hh(t, 4); c.save(); c.translate(960 + x, 540 + y); z = lerp(1, 1.06, q/1.4); c.scale(z, z); vgrad(c, -1300, 250, 2600, 700, [(0, rgb('#241d2a')), (1, rgb('#0e0b13'))]); box(c, -1300, -420, 2600, 70, rgb('#6a4a3a'), 0, INK, 14); A = .36*(1 - ease(seg(q, .1, 1.0)))
    for k, dx in ((1, 90), (0, -150)):
        an = A*math.sin(q*7 + (PI if k else 0)); c.save(); c.translate(dx, -350); c.rotate(an)
        for ww, cc in ((112, INK), (88, mixc(kc(.5), (0, 0, 0, 1), .18*k))): c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(ww); c.set_source_rgba(*cc); c.move_to(0, 0); c.line_to(0, 330); c.stroke()
        c.translate(0, 340); c.scale(4.4, 4.4); shoe(c, (0, 0), 520, KS); c.set_source_rgba(*INK); c.set_line_width(2.4); [c.move_to(4 + 8*i, -30 + 5*i) or c.line_to(18 + 8*i, -20 + 3*i) for i in range(3)]; c.stroke(); c.restore()
    c.restore()
def s_b4(c, t): evening(c, t, 20.8, 'fire', "Now?", "After New Year.", party, .40, ksit, F(o=.9, b=.4, m=-.1), None, F(o=.9, m=.6, bh=.4), asz=44, v=480, ta=.3, tb=.85)
def s_b5(c, t): evening(c, t, 23.2, 'snow', "now?", "I'm too old.", None, .22, ksad, F(o=.8, b=.9, m=-.4), dict(f=(-.16, .10)), F(o=.45, b=.6, m=-.5), asz=34, v=440, lean=.24, ta=.25, tb=.8)
def s_b6(c, t):                                              # 25.4 - 28.0 he doesn't ask any more
    q = t - 25.4; x = -430 + 440*q; cx, cy = hh(t, 2.5); c.save(); ca(c, 60 + cx + 8*q, -285 + cy, 1.13 + .03*q); hall(c, t, 0, 1 - ease(seg(q, .1, .6)), 'night', mark=True); f_ = -1 if x < 255 else 1
    boy(c, 245, 0, P(sitk(t, 0), lean=.16, head=.18 if q < 1.7 else .38), F(o=.75 if q < 1.8 else .35, lx=1, ly=-.7 if q < 1.7 else .8, b=1., m=-.4), .05, f_); adult(c, x, 26, P(gait(x, AH, lean=.16), n=(.16, .06)), F(o=.5, ly=1, m=-.2), 1, prop=lambda c_, nh, fh, hd: (box(c_, nh[0] - 4, nh[1] - 34, 26, 44, rgb('#10131c'), 4, INK, 5), box(c_, nh[0] - 1, nh[1] - 30, 7, 36, (.75, .88, 1, .9), 2))); c.restore()
def s_c1(c, t):                                              # 28.0 - 34.0 nobody asks
    q = t - 28.; X_ = K(t, [(28., -470.), (29.6, 40., lin), (31.2, 560., lambda u: 1 - (1 - u)**1.8), (34, 560.)]); u = ease(seg(q, 3.4, 5.8)); cx, cy = hh(t, 2.5); c.save(); ca(c, lerp(60, 300, u) + cx, lerp(-285, -262, u) + cy, lerp(1.13, 1.40, u)); hall(c, t, 0, 1 - ease(seg(q, .15, .75)), 'night', mark=True, peek=True)
    shadow(c, 246, 0, BH, .3); [shoe(c, (x_, -10), BH*1.02, KS) for x_ in (212, 256)]            # only his shoes
    turn = q > 3.7; p = seq(t, [(28., lambda w: gait(K(w, [(28., 0.), (29.6, 510.), (31.2, 1030., lambda u_: 1 - (1 - u_)**1.8)], lin), AH, lean=.14)), (31.0, lambda w: gait(1030, AH, lean=.14)), (31.4, P(UP, lean=.10, head=.1)), (31.9, P(UP, head=.0)), (33, P(UP, head=.12)), (34, P(UP, head=.18))])
    f = F(o=.5, ly=.6, b=.3, m=-.3) if q < 3.1 else fmix(F(o=.7, b=.2, m=-.2), F(o=1.15, b=.8, ly=.5, m=-.4), seg(q, 3.1, 4.4)); adult(c, X_, 26, p, f, -1 if turn else 1, prop=bag if q < 40 else None); c.restore(); dark(c, .10)
def s_c2(c, t):                                              # 34.0 - 38.0 a corner of paper
    q = t - 34.; cx, cy = hh(t, 3); u = ease(q/4); c.save(); ca(c, lerp(330, 380, u) + cx, lerp(-225, -205, u) + cy, lerp(1.45, 1.75, u)); pull = ease(seg(q, 1.7, 2.6)); shake_ = 3*math.sin(t*50)*(1.2 < q < 1.8)
    hall(c, t, 0, 0, 'night', mark=True, peek=q < 1.75, cab=26*ease(seg(q, 1.1, 1.7)) + shake_); [shoe(c, (x_, -10), BH*1.02, KS) for x_ in (212, 256)]
    p = seq(t, [(34., P(UP, lean=.3, head=.2)), (34.7, P(KNEE, hip=.22, lean=.42, n=(.30, .22), f=(.22, .24), head=.2)), (35.5, P(KNEE, hip=.22, lean=.46, n=(.34, .24), f=(.30, .16), head=.2)), (36.6, P(KNEE, hip=.22, lean=.22, n=(.26, .06), f=(.22, .10), head=.25)), (38, P(KNEE, hip=.22, lean=.20, n=(.24, .05), f=(.20, .09), head=.28))])
    J = adult(c, 226, 30, p, F(o=1.05, lx=.6, ly=.9, b=.6, m=-.2), 1)
    if q > 1.6: paper(c, lerp(430, J['nh'][0] + 50, pull), lerp(-40, J['nh'][1] - 20, pull), .8, lerp(-1.2, -.08, pull), dusty=.9); dust(c, 420, -40, t, 35.8, n=12, seed=3, R=120, col=(.7, .68, .66, 1), life=1.4)
    c.restore()
def s_c3(c, t):                                              # 38.0 - 46.0 the drawing, and the back of it
    q = t - 38.; cu_bg(c, t, 0, 0); dark(c, .35); x, y = hh(t, 5); fl = seg(q, 3.0, 3.6); back_ = fl > .5; sx = abs(math.cos(PI*ease(fl))); z = lerp(1, 1.07, ease(seg(q, 0, 3))) if not back_ else lerp(1.03, 1.16, ease(seg(q, 3.6, 8)))
    c.save(); c.translate(W/2 + x, H/2 + y - 6); c.scale(z, z); c.save(); c.scale(max(.02, sx), 1); paper(c, 0, 0, 3.7, .02, back_=back_, dusty=.9*(1 - ease(seg(q, .7, 1.4)))); c.restore()
    for s_ in (-1, 1):
        bx = s_*(430*max(.35, sx) + 10); 
        for ww, cc in ((172, INK), (150, mixc(MAN, (.2, .25, .4, 1), .10))): c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(ww); c.set_source_rgba(*cc); c.move_to(bx, 205); c.curve_to(bx + s_*60, 330, bx + s_*170, 520, bx + s_*330, 900); c.stroke()
        for ww, cc in ((74, INK), (56, MAN)): c.set_line_width(ww); c.set_source_rgba(*cc); c.move_to(bx - s_*6, 190); c.line_to(bx - s_*66, 150); c.stroke()
    if .7 < q < 2.4:
        r = random.Random(8); u = q - .7
        for i in range(60): v = r.uniform(300, 900); circ(c, r.uniform(-380, 380) + v*u*.8, r.uniform(-260, 260) - 60*u + 26*math.sin(u*3 + i), r.uniform(3, 11), (.85, .82, .78, .6*max(0, 1 - u/1.6)))
    c.restore()
def cu_man(c, t, f, h=2300, lean=.0, head=0., x0=95, z=1., col=None, hair=HAIR, bg=None, dy=0., face_=1):
    x, y = hh(t, 6); c.save(); ca(c, x0*face_ + x, -.83*h + y + dy, z); guy(c, 0, 0, h, P(STAND, lean=lean, head=head), face_, col=col or MAN, lw=.068, hk=.112, fc=f, hair=hair); c.restore()
def s_c4(c, t):                                              # 46.0 - 50.0 his face
    q = t - 46.; cu_bg(c, t, 0, -10*q); f = fmix(F(o=1.15, lx=.3, ly=1, b=.6, m=-.2), F(o=.95, lx=.1, ly=.6, b=1.5, m=-.9), seg(q, .5, 1.6)); f['tear'] = clamp((q - 1.2)/1.9); f['o'] *= .08 if 1.05 < q < 1.17 or 2.9 < q < 3.02 else 1; f['m'] += .12*math.sin(t*23)*(1.4 < q < 3.2)
    if q > 3.05: f = fmix(f, F(o=1.2, lx=-1, ly=0, b=.9, m=-.3, tear=1), seg(q, 3.05, 3.25))
    cu_man(c, t, f, head=.12 - .16*ease(seg(q, 3.0, 3.3)), lean=.03, z=lerp(1, 1.09, ease(q/4)))
# ================= the street in front of the door =================
def facade(c, t, lit=1.):
    box(c, -2400, -1300, 2060, 1310, rgb('#161b2b'), 0, INK, 10); [box(c, -2400, -1300 + 74*k, 2060, 4, (0, 0, 0, .25)) for k in range(18)]; box(c, -1180, -640, 260, 300, rgb('#0c1020'), 6, INK, 9)
    box(c, -760, -606, 300, 640, rgb('#2c3348'), 0, INK, 9); g = cairo.LinearGradient(0, -580, 0, 30); g.add_color_stop_rgba(0, 1, .84, .55, lit); g.add_color_stop_rgba(1, .95, .66, .38, lit); c.set_source(g); c.rectangle(-734, -580, 248, 612); c.fill(); poly(c, [(-734, 32), (-486, 32), (-250, 230), (-900, 230)], (1, .80, .5, .30*lit)); box(c, -800, 26, 380, 26, rgb('#39425a'), 4, INK, 7)
def street(c, t, cx, cy, z, m='night', n=None, u=0., sh=(0, 0), road=True): cy = max(cy, 80 - 277/z); cam = Cam(cx, cy, z, *sh); city(c, cam, m, n or m, u, road=road); return cam
def s_d1(c, t):                                              # 50.0 - 54.6 he is leaving
    q = t - 50.; u = ease(seg(q, .2, 4.4)); cam = street(c, t, lerp(-60, 120, u), -215, lerp(.98, 1.18, u), 'night'); hx, hy = hh(t, 3); c.save(); cam.apply(c); c.translate(hx, hy); lamps(c, cam, 'night'); facade(c, t)
    stop = 2.0; kx = 80 + 150*min(q, stop) - 40*max(0, min(q, stop) - 1.7); kp = gait(kx, BH, lean=.12) if q < stop else P(STANDK, lean=.06, head=.1); turned = q > 2.9
    boy(c, kx, 44, P(kp, head=.34 if q < stop else .05), F(o=.7 if not turned else 1.1, b=1.1, ly=.7 if not turned else -.4, m=-.5 if not turned else -.1), .0, -1 if turned else 1)
    if q > .9:
        X_ = K(t, [(50.9, -640.), (51.5, -470., lin), (51.9, -400., eout), (56, -400.)]); p = seq(t, [(50.9, lambda w: gait(X_, AH, True)), (51.5, lambda w: gait(X_, AH, True)), (51.8, P(UP, lean=.38, n=(.36, .0), f=(-.10, .22), nf=(.20, 0), ff=(-.18, 0))), (53.4, P(UP, lean=.34, n=(.36, .02), f=(-.08, .22), nf=(.20, 0), ff=(-.18, 0))), (54.6, P(UP, lean=.12, n=(.24, .10), f=(-.06, .28), nf=(.16, 0), ff=(-.14, 0)))])
        adult(c, X_, 44, p, F(o=1.2, b=1.2, m=.1, mo=.9 if 1.5 < q < 2.2 else .15), 1); say(c, "WAIT!", X_ + 60, -AH + 10, t, 51.5, 53.0, 92, kid=False)
    c.restore(); rain(c, t, .8*seg(q, 1.5, 4.), n=130, slant=.12)
def bigshoe(c, tight, q):
    c.save(); c.scale(8.2, 8.2); c.translate(-14, 6); c.move_to(-34, -62); c.line_to(-36, -8); c.curve_to(-38, 6, -34, 12, -28, 13); c.line_to(64, 13); c.curve_to(74, 0, 58, -14, 34, -20); c.line_to(12, -44); c.line_to(8, -64); c.close_path(); c.set_source_rgba(*rgb('#c9cfdb')); c.fill_preserve(); c.set_source_rgba(*INK); c.set_line_width(3.2); c.stroke(); box(c, -35, 8, 104, 12, (1, 1, 1, 1), 5, INK, 3); poly(c, [(-20, -58), (-20, 6), (-8, 6), (-8, -56)], rgb('#aeb6c6'))
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(2.6); c.set_source_rgba(1, 1, 1, 1); [c.move_to(10 + 7*i, -46 + 7*i) or c.line_to(24 + 7*i, -36 + 4.6*i) for i in range(4)]; c.stroke()
    ox, oy = 17, -45; L = lerp(9, 24, tight)
    for s_ in (-1, 1): c.set_line_width(2.8); c.move_to(ox, oy); c.curve_to(ox + s_*L*.6, oy - 14, ox + s_*L*1.15, oy - 6, ox + s_*L*.95, oy + 3); c.curve_to(ox + s_*L*.7, oy + 6, ox + s_*5, oy + 3, ox, oy); c.stroke()
    circ(c, ox, oy, 3.4, (1, 1, 1, 1)); c.restore(); return (ox - 14)*8.2, (oy + 6)*8.2, L*8.2
def laces(c, t, t0, flip):
    q = t - t0; blurbg(c, 'street', lambda q_: (lambda cam: (city(q_, cam, 'night', 'night', 0), None))(Cam(300, -240, 1.6)), 34, -10*q if flip else 10*q); vgrad(c, 0, 700, W, 380, [(0, rgb('#2c3448')), (1, rgb('#0f1320'))]); tight = eout(seg(q, .55, .75)); x, y = hh(t, 5); k = 9*math.sin(t*60)*max(0, 1 - (q - .7)/.25)*(q > .6)
    c.save(); c.translate(960 + x + k, 720 + y); c.scale(-1 if flip else 1, 1); z = lerp(1, 1.07, q); c.scale(z, z); ox, oy, L = bigshoe(c, tight, q)
    for s_ in (-1, 1):
        hx, hy = ox + s_*(L*1.05 + 26), oy - 10
        for ww, cc in ((150, INK), (128, mixc(MAN, (.2, .25, .4, 1), .12 if s_ < 0 else 0))): c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(ww); c.set_source_rgba(*cc); c.move_to(hx, hy); c.curve_to(hx + s_*150, hy - 160, hx + s_*260, hy - 420, hx + s_*300, hy - 900); c.stroke()
        for ww, cc in ((64, INK), (46, MAN)): c.set_line_width(ww); c.set_source_rgba(*cc); c.move_to(hx - s_*8, hy + 34); c.line_to(hx - s_*52, hy + 20); c.stroke()
    c.restore(); rain(c, t, .6, n=60, slant=.12)
def s_d2(c, t): laces(c, t, 54.6, False)
def s_d2k(c, t):                                             # 55.8 - 56.9 the boy sees it
    q = t - 55.8; blurbg(c, 'street2', lambda q_: city(q_, Cam(900, -240, 1.7), 'night', 'night', 0), 34, 12*q); x, y = hh(t, 5); c.save(); ca(c, -70 + x, -1590 + y, .93 + .03*q); f = fmix(F(o=.9, lx=1, ly=.7, b=1.1, m=-.4), F(o=1.25, lx=1, ly=.7, bh=1.2, m=.3), seg(q, .25, .6)); guy(c, 0, 0, 1900, P(STANDK, head=.12), -1, col=kc(.12*ease(q)), lw=.08, hk=.14, fc=f, hair=HAIR); c.restore(); rain(c, t, .7, n=90, slant=.12)
def s_d2b(c, t): laces(c, t, 56.9, True)
def s_d3(c, t):                                              # 58.1 - 60 "Now."
    q = t - 58.1; blurbg(c, 'street', lambda q_: city(q_, Cam(300, -240, 1.6), 'night', 'night', 0), 34, -12*q); up = ease(seg(q, .0, .5)); f = F(o=1.05, lx=.8, ly=lerp(.8, 0, up), b=lerp(.8, -1.1, up), m=lerp(-.3, .15, up), mo=.45 if .85 < q < 1.15 else 0.); cu_man(c, t, f, head=lerp(.30, .0, up), lean=lerp(.12, .02, up), z=lerp(1., 1.08, q/1.9)); rain(c, t, .8, n=110, slant=.12); say(c, "Now.", 1430, 560, t, 58.95, 60.3, 120, kid=False)

# ================= ACT 3 : one lamp post, then the next =================
BIB = lambda c, J: None
def star(c, x, y, s=1., u=1., rot=0.):                        # his crayon mark
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); pts = [(0, -30), (10, -8), (32, -6), (14, 8), (20, 30), (0, 16), (-20, 30), (-14, 8), (-32, -6), (-10, -8), (0, -30)]; n = u*(len(pts) - 1); k = int(n)
    q = pts[:k + 1] + ([(lerp(pts[k][0], pts[k+1][0], n - k), lerp(pts[k][1], pts[k+1][1], n - k))] if k < len(pts) - 1 else [])
    len(q) > 1 and (crayon(c, q, INK, 15, 1), crayon(c, q, YEL, 9, 2)); c.restore()
def post_(c, k, mark=1., glow=False):                         # the lamp posts of the city sit at k*900 + 200; this one is close
    x = k*900 + 200; box(c, x - 13, -640, 26, 686, rgb('#1c2233'), 0, INK, 5); mark > 0 and star(c, x, -205, 1.05, mark, .1)
def runner(c, x, t, h=AH, y=44, lean=.24, f=None, face_=1, ghost=True, hair=HAIR, sh_=RUN, x0=0.):
    p = gait(x - x0, h, True, lean=lean); return adult(c, x, y, p, f or F(o=.95, b=-.7, m=-.1, lx=.4), face_, h, sh_=sh_, hair=hair)
def kidrun(c, x, t, s=1., y=36, f=None, face_=1, x0=0.): return boy(c, x, y, gait(x - x0, BH, True, lean=.18), f or F(o=1.1, bh=.8, m=1, mo=.5), s, face_)
def s_e1(c, t):                                              # 60 - 63.4 out into the rain
    q = t - 60.; x = -330 + 600*q + 40*q*q; cam = street(c, t, x + 170 - 120*(1 - ease(q)), -205, lerp(1.32, 1.10, ease(q/1.6)), 'rain', sh=(9*math.exp(-q*6)*math.sin(t*60), 7*math.exp(-q*6)*math.cos(t*47))); c.save(); cam.apply(c); lamps(c, cam, 'rain'); facade(c, t)
    s = eout(seg(q, 0, .35)); kidrun(c, x + 250, t, s, x0=-100); runner(c, x, t, lean=.20)
    for k in range(22): tt = 60.02 + k*.16; tt < t < tt + .5 and dust(c, (-330 + 600*(tt - 60) + 40*(tt - 60)**2) + (250 if k % 2 else -20), 46, t, tt, n=6, seed=k, R=60, life=.42, col=(.75, .85, 1, 1), a=.6)
    c.restore(); rain(c, t, .9, n=170, slant=.22); flash(c, t, 60., .9, .22)
def s_e2(c, t):                                              # 63.4 - 66.8 one post, and he is finished
    q = t - 63.4; PX_ = 200; X_ = K(t, [(63.4, -520.), (64.6, 70., eout), (66.8, 70.)]); cam = street(c, t, lerp(20, 170, ease(q/2.2)), -205, lerp(1.10, 1.32, ease(q/3)), 'rain'); hx, hy = hh(t, 3); c.save(); cam.apply(c); c.translate(hx, hy); lamps(c, cam, 'rain'); mk = seg(q, 1.35, 2.1); post_(c, 0, mk)
    GAS = lambda w: P(UP, hip=.42, lean=.75, n=(.18, .20), f=(.06, .27), nf=(.12, 0), ff=(-.14, 0), head=-.25 + .07*math.sin(w*11)); adult(c, X_, 44, seq(t, [(63.4, lambda w: gait(K(w, [(63.4, 0.), (64.6, 590., eout)]), AH, True, lean=.14)), (64.3, lambda w: gait(K(w, [(63.4, 0.), (64.6, 590., eout)]), AH, True, lean=.14)), (64.8, GAS), (67, GAS)]), F(o=.55 if q > 1 else .9, b=.9, m=-.3, mo=.6 + .3*math.sin(t*11), sw=.6), 1, sh_=RUN)
    kx = K(t, [(63.4, -200.), (64.5, 300., eout), (70, 300.)]); up = P(STANDK, n=(.24, -.12 + .03*math.sin(t*30)*(mk < 1)), f=(-.04, .24), head=-.1); jog = lambda w: P(STANDK, hip=.46 + .03*abs(math.sin(w*9)), n=(.16, .06 + .05*math.sin(w*9)), f=(.12, .08 - .05*math.sin(w*9)), nf=(.05, .10*max(0, math.sin(w*9))), ff=(-.05, .10*max(0, -math.sin(w*9))))
    boy(c, kx, 36, seq(t, [(63.4, lambda w: gait(K(w, [(63.4, 0.), (64.5, 500., eout)]), BH, True)), (64.4, lambda w: gait(K(w, [(63.4, 0.), (64.5, 500., eout)]), BH, True)), (64.7, up), (65.5, up), (65.8, jog), (67, jog)]), F(o=1.15, bh=1, m=1, mo=.5 if q > 2.2 else 0), 1., -1)
    c.restore(); rain(c, t, .7, n=130, slant=.15)
def track(c, t, t0, m, n, u, x0, v, z=1.08, wea=None, marks=lambda k: 1., off=250, f=None, kf=None, lean=.24, lead=160, acc=0.):
    q = t - t0; x = x0 + v*q + acc*q*q; cam = street(c, t, x + lead, -205, z + .03*q, m, n, u); c.save(); cam.apply(c); lamps(c, cam, n if u > .5 else m); k0 = math.floor((x - 1200)/900)
    for k in range(k0, k0 + 4): post_(c, k, marks(k))
    for kk, a_ in ((.05, .12),): guy(c, x - v*kk, 44, AH, gait(x - v*kk, AH, True, lean=lean), 1, col=MAN, lw=.068, hk=.112, outline=False, a=a_)
    kidrun(c, x + off, t, 1., f=kf); runner(c, x, t, lean=lean, f=f)
    for i in range(30): tt = t0 + i*.17; tt < t < tt + .5 and dust(c, x0 + v*(tt - t0) + acc*(tt - t0)**2 - 30, 46, t, tt, n=4, seed=i, R=50, life=.42, col=(1, 1, 1, 1) if wea == 'snow' else (.8, .78, .85, 1), a=.5)
    c.restore(); wea == 'snow' and snow(c, t, 1.); wea == 'rain' and rain(c, t, .8); return x
def s_e3(c, t): track(c, t, 66.8, 'dawn', 'dawn', 0, 700, 640, 1.16, marks=lambda k: 1. if k <= 2 else 0., f=F(o=.8, b=.3, m=-.3, mo=.4, sw=.5), lean=.18)
def s_e4(c, t): track(c, t, 69.2, 'snow', 'snow', 0, 5000, 900, 1.05, 'snow', off=230, f=F(o=.9, b=-.8, m=-.1), acc=40)
def s_e5(c, t):                                              # 71.8 - 75.2 the hill
    q = t - 71.8; vgrad(c, 0, 0, W, H, [(0, rgb('#2a2154')), (.42, rgb('#9a4470')), (.68, rgb('#f58a5c')), (.9, rgb('#ffd38a'))]); sx, sy = 1240 - 20*q, 640 + 14*q; circ(c, sx, sy, 236, rgb('#ffe6ad')); r = random.Random(3)
    for i in range(7): shade(c, (r.uniform(0, W) + 14*t) % W, r.uniform(200, 470), 300, (1, .75, .66), .16, ry=22)
    hy = lambda x: 830 - 250*math.exp(-((x - 1250)/620.)**2) + 12*math.sin(x*.01)
    for dx, dy, cc in ((0, -60, rgb('#7c3f6c')), (380, 0, rgb('#55305c'))): c.move_to(0, H); [c.line_to(i*40, 760 + dy - 70*math.sin(i*.17 + dx) - 40*math.sin(i*.31 + dx)) for i in range(49)]; c.line_to(W, H); c.close_path(); c.set_source_rgba(*cc); c.fill()
    c.move_to(0, H); [c.line_to(i*20, hy(i*20)) for i in range(97)]; c.line_to(W, H); c.close_path(); c.set_source_rgba(*rgb('#1c1330')); c.fill(); SIL = rgb('#1c1330')
    X_ = 560 + 205*q
    for x_, h, col, hk, lw in ((X_, 210, SIL, .112, .072), (X_ + 104, 124, mixc(YEL, SIL, .12), .14, .084)): sl = (hy(x_ + 6) - hy(x_ - 6))/12; guy(c, x_, hy(x_) + 3, h, gait(x_*1.0, h, True, lean=.28 - sl*.3), 1, col=col, far=mixc(col, (0, 0, 0, 1), .2), lw=lw, hk=hk, hair=SIL, outline=False)
def s_e6(c, t):                                              # 75.2 - 78.0 he falls; a small hand
    q = t - 75.2; X_ = K(t, [(75.2, -260.), (75.9, 150., lin), (76.2, 230., eout), (78, 230.)]); cam = street(c, t, lerp(60, 330, ease(q/1.2)), -190, lerp(1.12, 1.42, ease(seg(q, .6, 2.4))), 'night', sh=(12*math.exp(-max(0, q - .92)*7)*math.sin(t*60)*(q > .92), 9*math.exp(-max(0, q - .92)*7)*math.cos(t*50)*(q > .92))); c.save(); cam.apply(c); lamps(c, cam, 'night'); post_(c, 1, 0.)
    HELP = P(KNEE, hip=.26, lean=.05, n=(.30, -.04), f=(-.02, .28), head=-.25); p = seq(t, [(75.2, lambda w: gait(X_, AH, True)), (75.8, lambda w: gait(X_, AH, True)), (76.12, FLAT, ein), (76.7, FLAT), (77.2, HELP), (77.6, HELP), (78., P(UP, n=(.26, .08), head=.1))]); adult(c, X_, 44, p, F(o=.3 if .95 < q < 1.5 else 1., b=.8 if q < 1.9 else -.1, m=-.5 if q < 1.9 else .4, ly=-.4 if q > 1.6 else 0), 1, sh_=RUN); dust(c, 300, 40, t, 76.12, n=16, seed=2, R=150)
    kx = K(t, [(75.2, 40.), (76.0, 480., lin), (76.6, 520., eout), (77.0, 480.), (79, 480.)]); boy(c, kx, 36, seq(t, [(75.2, lambda w: gait(kx, BH, True)), (76.2, lambda w: gait(kx, BH, True)), (76.6, STANDK), (77.0, P(STANDK, lean=.12, n=(.36, .08))), (77.6, P(STANDK, lean=.0, n=(.36, .02))), (78, P(STANDK, lean=-.12, n=(.34, -.02)))]), F(o=1.1, b=.4 if q < 1.7 else 0, m=.7 if q > 1.7 else -.1, bh=.5), 1., -1 if q > 1.1 else 1); c.restore()
def s_e7(c, t): track(c, t, 78., 'dawn', 'day', ease(seg(t, 78.4, 79.8)), 20000, 1050, 1.10, off=215, f=F(o=1., b=-.6, m=.6, bh=.2), acc=120, lean=.28)
# ================= ACT 4 : the race =================
RC = [rgb('#c9695a'), rgb('#5a86c4'), rgb('#6aa67a'), rgb('#9a78c0'), rgb('#c79a4e')]
def bib(c, J, h, s_): x = (J['sh'][0] + J['hip'][0])/2; y = (J['sh'][1]*.62 + J['hip'][1]*.38); box(c, x - h*.052, y - h*.045, h*.104, h*.085, (1, 1, 1, 1), 3, INK, 4); text(c, s_, x, y + h*.026, h*.062, INK, font="Anton", sp=0, out=0)
def gate(c, x, s_, w=620, col=rgb('#e9edf5')):
    for k in (0, 1): box(c, x + k*w - 11, -600, 22, 620, col, 0, INK, 7)
    box(c, x - 30, -672, w + 60, 112, rgb('#31405f'), 10, INK, 9); text(c, s_, x + w/2, -586, 84, (1, 1, 1, 1), font="Anton", sp=12, out=0)
def s_f1(c, t):                                              # 80 - 84 start
    q = t - 80.; g = 81.2; go = max(0, t - g); cam = street(c, t, lerp(60, 420, ease(q/3.4)), -215, lerp(1.0, 1.07, q/4), 'day', road=False, sh=(8*math.exp(-go*7)*math.sin(t*60)*(go > 0), 0)); c.save(); cam.apply(c); gate(c, 120, "START")
    for i in range(5):
        x = 60 + 178*i + (0 if go <= 0 else (560 + 34*i)*go + 190*go*go); h = 520 + 14*((i*7) % 3 - 1); pose = seq(t, [(80, P(KNEE, hip=.40, lean=.40, n=(.14, .10), f=(-.10, .14), nf=(.18, 0), ff=(-.22, 0), head=-.2)), (g, P(KNEE, hip=.40, lean=.40, n=(.14, .10), f=(-.10, .14), nf=(.18, 0), ff=(-.22, 0), head=-.2)), (g + .15, lambda w, x=x, h=h: gait(x, h, True)), (99, lambda w, x=x, h=h: gait(x, h, True))]); shadow(c, x, 20, h); J = guy(c, x, 20, h, pose, 1, col=RC[i], lw=.068, hk=.112, fc=F(o=.9, b=-1, m=-.2), shoes=RUN); bib(c, J, h, str(11 + 7*i))
    X_ = -190 + (0 if go < .12 else 300*(go - .12)); J = adult(c, X_, 52, seq(t, [(80, P(UP, lean=.1)), (g + .05, P(UP, lean=.2, head=.0)), (g + .3, lambda w: gait(X_, AH, True, lean=.18)), (99, lambda w: gait(X_, AH, True, lean=.18))]), F(o=1.05, b=.4 if go < 1 else -.3, lx=.6, m=-.1), 1, sh_=RUN); bib(c, J, AH, "28")
    kx = X_ - 190; boy(c, kx, 44, P(STANDK, n=(.12, .10), f=(.08, .12), hip=.46 + .02*abs(math.sin(t*8))) if go < .12 else gait(kx, BH, True), F(o=1.15, bh=1, m=1, mo=.4), 1.); go > 0 and [dust(c, 60 + 178*i, 30, t, g, n=8, seed=i, R=90) for i in range(5)]; c.restore()
def s_f2(c, t):                                              # 84 - 87.4 they are gone; he goes on
    q = t - 84.; blurbg(c, 'race', lambda q_: city(q_, Cam(900, -250, 1.5), 'day', 'day', 0, road=False), 30, -46*q); b_ = abs(math.sin(q*7.2)); x, y = hh(t, 7)
    for i in range(3): X2 = 1180 + 190*i + 150*q; h = 250 - 32*q; guy(c, X2, 850, h, gait(X2*3 + 40*i, h, True), 1, col=mixc(RC[i], rgb('#a9c4dc'), .35), lw=.068, hk=.112, outline=False)
    c.save(); ca(c, 330 + x, -1810 + y - 46*b_, .92); f = F(o=.8 + .1*math.sin(q*3), lx=.7, b=.5 if q < 1.7 else -.9, m=-.3, mo=.55 + .25*math.sin(q*14.4), sw=1. + .3*math.sin(q*9)); guy(c, 0, 0, 2150, P(gait(q*620*2150/540, 2150, True, lean=.20), hip=.46), 1, col=MAN, lw=.068, hk=.112, fc=f, hair=HAIR); c.restore(); speedlines(c, t, .10, seed=3)
def chair(c, x, y, fold=0.): 
    c.save(); c.translate(x, y); c.rotate(-.5*fold); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for ww, cc in ((16, INK), (8, rgb('#a7b0c4'))): c.set_line_width(ww); c.set_source_rgba(*cc); c.move_to(-34, 0); c.line_to(30, -92 + 40*fold); c.move_to(34, 0); c.line_to(-34, -92 + 20*fold); c.line_to(-40, -190); c.move_to(-34, -92); c.line_to(38, -92 + 60*fold); c.stroke()
    c.restore()
def finishline(c, t, z, cx, cy, tape=False, sh=(0, 0)):
    cam = street(c, t, cx, cy, z, 'sunset', road=False, sh=sh); c.save(); cam.apply(c); gate(c, 0, "FINISH"); r = random.Random(6)
    for i in range(26): px = -900 + i*88 + r.uniform(-20, 20); c.save(); c.translate(px, 60 + r.uniform(0, 110)); c.rotate(r.uniform(0, 3)); box(c, -9, -5, 18, 10, (*(RC[i % 5])[:3], .7)); c.restore()
    return cam
def s_f3(c, t):                                              # 87.4 - 91.2 everybody goes home
    q = t - 87.4; x, y = hh(t, 2); finishline(c, t, 1.0 + .02*q, 330 + 16*q + x, -225 + y); [chair(c, cx_, 26) for cx_ in (840, 960)]; chair(c, 1090, 26, ease(seg(q, .6, 1.3)))
    for i, (x0, v, h, col) in enumerate(((760, 190, 520, RC[1]), (640, 200, 330, RC[4]), (1330, 170, 540, RC[2]))): X_ = x0 + v*q; shadow(c, X_, 30, h); guy(c, X_, 30, h, P(gait(X_, h), n=(.16, .24)) if i == 0 else gait(X_, h), 1, col=mixc(col, rgb('#5b3a55'), .35), lw=.068, hk=.112 if h > 400 else .135)
    X_ = 1170 - 30*q; guy(c, X_, 30, 510, seq(t, [(87.4, P(UP, lean=.4, n=(.20, .26), f=(.14, .26))), (88.5, P(UP, lean=.25, n=(.18, .14), f=(.14, .14))), (92, P(UP, lean=.1, n=(.14, .10), f=(.10, .12)))]), -1, col=mixc(RC[3], rgb('#5b3a55'), .35), lw=.068, hk=.112)
    c.restore(); dark(c, .10 + .05*seg(q, 1, 3.8))
LIMP = lambda x, h: P(gait(x*1.15, h, lean=.24), hip=.44 + .015*math.sin(x*.03), head=.15)
def s_f4(c, t):                                              # 91.2 - 99.2 two shapes on an empty road
    q = t - 91.2; X_ = K(t, [(91.2, -1150.), (95.9, 180., lin), (96.9, 400., eout), (99.2, 400.)]); u = ease(q/5.6); x, y = hh(t, 2.5); finishline(c, t, lerp(1.0, 1.36, u), lerp(-420, 430, u) + x, lerp(-220, -200, u) + y, sh=(7*math.exp(-max(0, t - 97.25)*7)*math.sin(t*55)*(t > 97.25), 0)); [chair(c, cx_, 26) for cx_ in (1160,)]
    kx = X_ + 200 if t < 96.6 else lerp(X_ + 200, 690, ease(seg(t, 96.6, 98.4))); p = seq(t, [(91.2, lambda w: LIMP(X_, AH)), (96.6, lambda w: LIMP(X_, AH)), (97.25, P(KNEE, hip=.25, nf=(.16, -.0), ff=(-.24, 0), lean=.35, n=(.10, .26), f=(.02, .28), head=.45), ein), (99.2, P(KNEE, hip=.25, nf=(.16, 0), ff=(-.24, 0), lean=.40, n=(.11, .27), f=(.02, .28), head=.45))])
    J = adult(c, X_, 52, p, F(o=.5, ly=.8, b=.9, m=-.3, mo=.5 + .3*math.sin(t*9), sw=1), 1, sh_=RUN); bib(c, J, AH, "28"); dust(c, 400, 50, t, 97.25, n=14, seed=4, R=130, col=(.95, .75, .65, 1))
    boy(c, kx, 44, gait(kx, BH) if t < 98.4 else STANDK, F(o=1.1, lx=-.6 if t < 97 else 0, b=.5, m=.1), 1., 1 if t < 98.2 else -1); c.restore()
# ================= ACT 5 : did we win? =================
def warmbg(c, dx=0.): blurbg(c, 'end', lambda q_: city(q_, Cam(700, -250, 1.6), 'sunset', 'sunset', 0, road=False), 32, dx)
KN = P(KNEE, hip=.25, nf=(.16, 0), ff=(-.24, 0), lean=.22, n=(.10, .27), f=(.0, .29), head=.0)
def s_g1(c, t):                                              # 99.2 - 101.6 the question
    q = t - 99.2; warmbg(c, -8*q); x, y = hh(t, 5); c.save(); ca(c, -60 + x, -1585 + y, .92 + .03*q); f = F(o=1.2, lx=.6, ly=.1, bh=1, b=.5, m=.25, mo=.45 if .6 < q < 1.3 else 0); f['o'] *= .08 if 1.75 < q < 1.86 else 1; guy(c, 0, 0, 1900, P(STANDK, head=.02), -1, col=YEL, lw=.08, hk=.14, fc=f, hair=HAIR); c.restore(); say(c, "Did we win?", 405, 500, t, 99.75, 101.6, 104)
def s_g2(c, t):                                              # 101.6 - 104.0
    q = t - 101.6; warmbg(c, 8*q); f = fmix(F(o=.9, lx=.8, ly=0, b=.9, m=-.2, mo=.4), F(o=.6, lx=.2, ly=1, b=1.3, m=-.6), seg(q, .4, .9)); f['mo'] = .45 if 1.0 < q < 1.6 else f['mo']*(q < .9); f['sw'] = .8; cu_man(c, t, f, head=.03 + .14*ease(seg(q, .4, .9)), z=.95 + .03*q); say(c, "We came last.", 1420, 640, t, 102.55, 104.0, 62, kid=False)
def s_g3(c, t):                                              # 104.0 - 107.4 he thinks about it
    q = t - 104.; warmbg(c, -8*q); x, y = hh(t, 5); u = seg(q, 1.35, 1.6); c.save(); ca(c, -60 + x, -1585 + y - 26*abs(math.sin((q - 1.6)*8))*(1.6 < q < 2.4), .95 + .02*q + .05*eout(u)); f = F(o=1.05, lx=lerp(.6, -.6, ease(seg(q, .25, .6))), ly=lerp(.2, -1, ease(seg(q, .25, .6))), b=.3, bh=.6, m=-.05) if q < 1.35 else F(o=1.25, lx=.4, bh=1.2, m=1., mo=.95, happy=1. if q > 2.0 else 0); guy(c, 0, 0, 1900, P(STANDK, head=lerp(-.05, -.14, u)), -1, col=YEL, lw=.08, hk=.14, fc=f, hair=HAIR); c.restore(); say(c, "But we CAME!", 385, 500, t, 105.4, 107.4, 100)
def s_g4(c, t):                                              # 107.4 - 109.2
    q = t - 107.4; warmbg(c, 8*q); u = seg(q, .15, .7); f = fmix(F(o=1.1, lx=.8, b=.6, m=-.1), F(o=1., lx=.7, b=.7, m=1., mo=.55, happy=0), u); f['tear'] = clamp((q - .5)/1.1); f['happy'] = 1. if q > .95 else 0; cu_man(c, t, f, head=-.02 + .05*math.sin(q*13)*(q > .7), z=.97 + .04*q)
def s_g5(c, t):                                              # 109.2 - 113.4 the medal
    q = t - 109.2; x, y = hh(t, 2.5); finishline(c, t, lerp(1.42, 1.60, ease(q/4)), 520 + x, -195 + y); hug = ease(seg(q, 1.5, 2.1)); gone = ease(seg(q, 2.6, 3.5)); MX = 420; kx = lerp(640, 545, ease(seg(q, .1, .7)) + .15*hug)
    p = blend(P(KN, head=.12), P(KN, n=(.24, .10), f=(.26, .15), lean=.30, head=.25), hug*(1 - gone)); p = blend(p, P(KN, head=-.05, n=(.06, .12), f=(.02, .28)), gone); J = adult(c, MX, 52, p, F(o=.2 if .15 < hug and gone < .8 else 1.05, m=.8, b=.4, happy=1. if hug > .3 and gone < .7 else 0, ly=.6 if gone > .7 else 0), 1, sh_=RUN, hair=mixc(HAIR, YEL, gone))
    if gone < 1: kp = blend(P(STANDK, n=(.30, -.10), f=(.26, -.08), head=-.05), P(STANDK, lean=.10, n=(.26, .02), f=(.28, .08), head=.12), hug); Q = boy(c, kx, 44, kp, F(o=1.1, m=1, happy=1. if hug > .3 else 0), 1., -1, a=1 - gone)
    w_ = ease(seg(q, .8, 1.3)); mx, my = lerp((Q['nh'][0] if gone < 1 else 0), J['sh'][0] + 8, w_), lerp((Q['nh'][1] if gone < 1 else 0) + 40, J['sh'][1] + 96, w_)
    medal(c, mx, my, .95, .06*math.sin(t*4)); 
    if gone > 0:
        r = random.Random(4)
        for i in range(34): a_ = r.uniform(0, 1); u = clamp((q - 2.6 - a_*.5)/1.0); 0 < u < 1 and circ(c, lerp(kx + r.uniform(-60, 60), J['sh'][0] + r.uniform(-20, 20), ease(u)), lerp(-r.uniform(20, 260), J['sh'][1] + r.uniform(0, 60), ease(u)) - 60*math.sin(PI*u), 7*(1 - u*.6), (*YEL[:3], .95*(1 - u*u)))
    c.restore()
def s_h1(c, t):                                              # 113.4 - 117.0 the next morning
    q = t - 113.4; X_ = K(t, [(113.4, 245.), (114.7, 245.), (116.3, -500., lambda u: u*u*.4 + u*.6), (117.2, -900., lin)]); d = ease(seg(t, 115.0, 115.6)); x, y = hh(t, 2.5); c.save(); ca(c, 40 - 6*q + x, -285 + y, 1.13 + .02*q); pc = pic_at(PX, PY, -.03); hall(c, t, .85, d, 'dawn', lambda c_: (pc(c_), medal(c_, 122, -412, .8)), lamp=0)
    [shoe(c, (x_, -10), BH*1.02, KS) for x_ in (212, 256)]; SITA = P(hip=.235, lean=.55, n=(.24, .34), f=(.20, .35), nf=(.25, 0), ff=(.16, 0), head=.1)
    p = seq(t, [(113.4, lambda w: P(SITA, n=(.24 + .012*math.sin(w*30), .34))), (114.3, SITA), (114.75, P(UP, lean=.1)), (114.95, lambda w: gait(-(X_ - 245), AH, lean=.08)), (120, lambda w: gait(-(X_ - 245), AH, lean=.08))]); adult(c, X_, 26 if t > 114.5 else 20, p, F(o=1., b=-.2, m=.6), 1 if t < 114.6 else -1, sh_=RUN, hair=YEL, a=1 - seg(-X_, 440, 600)) if X_ > -600 else None; c.restore()
def s_h2(c, t):                                              # 117 - 121
    c.set_source_rgba(0, 0, 0, 1); c.paint(); a = min(seg(t, 117.2, 117.7), 1 - seg(t, 120.6, 121)); text(c, "The kid you were is still at the door.", W/2, 500, 62, (1, 1, 1, 1), sp=2, out=0, a=a); b_ = min(seg(t, 118.7, 118.85), 1 - seg(t, 120.7, 121)); text(c, "Now?", W/2, 670, 150, YEL, font=HAND_, sp=2, out=0, a=b_, scale=lerp(.8, 1, back(seg(t, 118.7, 119.0))))
SHOTS = [(0, s_draw), (3.0, s_tape), (6.0, s_years), (8.4, s_b1), (11.6, s_b1c), (14.0, s_b2), (16.8, s_b3), (19.4, s_b3c), (20.8, s_b4), (23.2, s_b5), (25.4, s_b6), (28., s_c1), (34., s_c2), (38., s_c3), (46., s_c4), (50., s_d1), (54.6, s_d2), (55.8, s_d2k), (56.9, s_d2b), (58.1, s_d3), (60., s_e1), (63.4, s_e2), (66.8, s_e3), (69.2, s_e4), (71.8, s_e5), (75.2, s_e6), (78., s_e7), (80., s_f1), (84., s_f2), (87.4, s_f3), (91.2, s_f4), (99.2, s_g1), (101.6, s_g2), (104., s_g3), (107.4, s_g4), (109.2, s_g5), (113.4, s_h1), (117., s_h2)]
def draw(c, t):
    i = max(k for k in range(len(SHOTS)) if t >= SHOTS[k][0] - 1e-6); SHOTS[i][1](c, t); a = ease(seg(t, 8.4, 8.8)) if t > 8.3 else 1
    if 8.4 <= t < 8.8: dark(c, .75*(1 - a))
    if 112.9 < t < 113.4: dark(c, ease(seg(t, 112.9, 113.4)))
    if 113.4 <= t < 113.8: dark(c, 1 - ease(seg(t, 113.4, 113.8)))
    if 116.6 < t < 117.0: c.set_source_rgba(1, .95, .82, ease(seg(t, 116.4, 117.0))*.9); c.paint()
    bars(c)

ED.HITS = [60.0, 76.12, 81.2]; FAST = ((60.05, 63.3), (66.85, 71.75), (78.05, 79.95), (81.4, 83.95)); ED.SPEED = lambda t: 700. if any(a < t < b for a, b in FAST) else 0.
if __name__ == "__main__":
    if sys.argv[1] == 'go': render(draw, DUR, '/home/claude/neon2/out/film_v.mp4'); print('video ok')
