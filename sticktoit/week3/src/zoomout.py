"""3. NOW ZOOM OUT. Every perfect post is a card; the camera pulls back and shows what stands around it. Kiravale phonk 130 bpm, drop at 14.79, 64 beats = a perfect loop."""
from classic import *
ca = ca_plain; TOPCAP[0] = False
B = .46155; b = lambda k: .02 + k*B; DUR = 29.54; D = b(32); GRADE.update(sh=(.0, .0, .04), hi=(.06, .02, -.04), sat=1.12)
FW, FH, FY = 620., 760., -350.                               # the photo, in world px
ZIN = 1080/FW
def heart_(c, x, y, s, col=RED): c.move_to(x, y + s*.9); c.curve_to(x - s*1.5, y - s*.1, x - s*.9, y - s*1.1, x, y - s*.35); c.curve_to(x + s*.9, y - s*1.1, x + s*1.5, y - s*.1, x, y + s*.9); c.close_path(); c.set_source_rgba(*col); c.fill()
def card(c, name, likes, t, pop=0., liked=True, av=BLU2):
    """white post around the photo; the photo itself stays open"""
    x0, y0 = -FW/2, FY - FH/2; top, bot = y0 - 168, y0 + FH + 174; c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.rectangle(x0 - 9, top, FW + 18, bot - top); c.rectangle(x0, y0, FW, FH); c.set_source_rgba(.985, .985, .99, 1); c.fill(); c.set_fill_rule(cairo.FILL_RULE_WINDING); c.set_source_rgba(*INK); c.set_line_width(7); c.rectangle(x0 - 9, top, FW + 18, bot - top); c.stroke()
    circ(c, x0 + 62, y0 - 62, 36, av); circ(c, x0 + 62, y0 - 62, 28, W1); circ(c, x0 + 56, y0 - 66, 4.5, INK); circ(c, x0 + 72, y0 - 66, 4.5, INK); text(c, name, x0 + 116, y0 - 50, 34, INK, sp=.5, out=0, align=0); [circ(c, x0 + FW - 60 + 14*k, y0 - 62, 4, INK) for k in range(3)]
    k = 1 + .5*math.exp(-6*pop)*math.sin(min(PI, pop*12)) if pop > 0 else 1; heart_(c, x0 + 58, y0 + FH + 56, 27*k, RED if liked else (.75, .75, .8, 1)); rr(c, x0 + 112, y0 + FH + 34, 48, 38, 16); c.set_source_rgba(*INK); c.set_line_width(5); c.stroke(); poly(c, [(x0 + 190, y0 + FH + 34), (x0 + 240, y0 + FH + 52), (x0 + 190, y0 + FH + 72), (x0 + 202, y0 + FH + 54)], INK); text(c, likes, x0 + 36, y0 + FH + 130, 34, INK, sp=.5, out=0, align=0)
def post_(c, t, t0, tz, scene, zout, cxy, name, likes, big=True, roll=0., dz=.85, av=BLU2, shake=0.):
    """scene(c, t, u): u 0 inside the photo .. 1 the truth is out"""
    q = t - t0; u = ease(seg(t, tz, tz + dz)); z = math.exp(lerp(math.log(ZIN*(1.0 + .03*q)), math.log(zout), u))*(1 - .02*max(0, t - tz - dz)); c.save(); dx, dy = hh(t, 3); ca(c, lerp(0, cxy[0], u) + dx*.6, lerp(FY + 2, cxy[1], u) + dy*.6, z, roll*math.sin(PI*u)); scene(c, t, u); c.save(); c.rectangle(-FW/2, FY - FH/2, FW, FH); c.clip(); c.set_operator(cairo.OPERATOR_SOFT_LIGHT); c.set_source_rgba(1, .82, .55, .42*(1 - seg(t, tz + dz + .12, tz + dz + .5))); c.paint(); c.set_operator(cairo.OPERATOR_OVER); c.restore(); dr = seg(t, tz + dz + .12, tz + dz + .55); c.save(); c.translate(-60*dr, 1700*dr*dr); c.rotate(-.25*dr); dr < 1 and card(c, name, likes, t, max(0, q - .35), av=av); c.restore()
    if .30 < q < 1.0: k = back(seg(q, .30, .48))*(1 - ease(seg(q, .8, 1.0))); k > 0 and (heart_(c, 0, FY, 95*k, (0, 0, 0, .25)), heart_(c, 0, FY - 8, 90*k, W1))
    c.restore()
def zo(c, t, a, bb, w="ZOOM OUT"): return
def zo_(c, t, a, bb, w="ZOOM OUT"): text(c, w, W/2, 300, 150*lerp(1.25, 1, eout(seg(t, a, a + .2))), W1, font="Anton", sp=8, out=.07, a=min(seg(t, a, a + .05), 1 - seg(t, bb - .12, bb)))
# ---- 1 the beach
def beach(c, t, u):
    # his room
    vgrad(c, -1600, -2200, 3200, 2200, [(0, rgb('#5a5560')), (1, rgb('#8d8478'))]); [box(c, -1600 + 170*k, -2200, 85, 2200, (0, 0, 0, .035)) for k in range(20)]; vgrad(c, -1600, 0, 3200, 1400, [(0, rgb('#6b5a4c')), (1, rgb('#2c241f'))]); [ln(c, [(k*170 - 1700, 0), (k*170 - 1950, 1200)], 5, (0, 0, 0, .2)) for k in range(24)]; box(c, -1600, -14, 3200, 22, rgb('#4d4238'), 0, INK, 6)
    c.save(); c.rotate(.012); box(c, -400, -860, 800, 800, W1, 4, INK, 10); c.save(); c.rectangle(-392, -852, 784, 784); c.clip(); vgrad(c, -400, -860, 800, 480, [(0, rgb('#2f9fe8')), (1, rgb('#bfeaff'))]); vgrad(c, -400, -390, 800, 190, [(0, rgb('#1787b8')), (1, rgb('#5fd3cf'))]); vgrad(c, -400, -205, 800, 160, [(0, rgb('#ffe3a0')), (1, rgb('#f0c070'))]); [ln(c, [(x_, -340 + 30*k), (x_ + 90, -340 + 30*k)], 5, (1, 1, 1, .6)) for k, x_ in enumerate((-330, 120, -160, 230))]
    ln(c, [(-330, -120), (-300, -420), (-250, -640)], 34, INK); ln(c, [(-330, -120), (-300, -420), (-250, -640)], 22, rgb('#a5713f')); [(c.move_to(-250, -640), c.curve_to(-250 + 90*math.cos(a), -640 + 90*math.sin(a) - 60, -250 + 190*math.cos(a), -640 + 170*math.sin(a) - 30, -250 + 230*math.cos(a), -640 + 230*math.sin(a) + 50), c.set_source_rgba(*INK), c.set_line_width(44), c.stroke_preserve(), c.set_source_rgba(*rgb('#2f9a58')), c.set_line_width(32), c.stroke()) for a in (-2.6, -1.9, -1.1, -.4, .2, 2.9)]; c.restore(); [box(c, x_ - 22, y_ - 12, 58, 24, rgb('#e8dca0'), 2, INK, 4) for x_, y_ in ((-396, -856), (380, -856), (-396, -66), (380, -66))]; c.restore()
    # the "sun": a lamp on a chair ; a bucket ; laundry
    ln(c, [(520, 0), (520, -700), (330, -800)], 18, INK); ln(c, [(520, 0), (520, -700), (330, -800)], 9, rgb('#8d93a5')); shp(c, [(250, -770), (300, -850), (370, -830), (350, -740)], rgb('#d9762c'), 8); circ(c, 290, -760, 30, (1, .95, .7, 1)); g = cairo.LinearGradient(290, -760, 0, -200); g.add_color_stop_rgba(0, 1, .9, .6, .5); g.add_color_stop_rgba(1, 1, .9, .6, 0); c.set_source(g); c.move_to(268, -780); c.line_to(316, -736); c.line_to(170, 0); c.line_to(-330, -100); c.close_path(); c.fill()
    ln(c, [(-1100, -900), (-560, -820), (-430, -870)], 6, INK); [box(c, x_, y_, 90, 130, rgb(q), 8, INK, 7) for x_, y_, q in ((-960, -880, '#c2563f'), (-820, -858, '#e8e8f0'), (-680, -838, '#3f7fae'))]
    box(c, 600, -300, 330, 300, rgb('#4a4350'), 10, INK, 9); box(c, 630, -270, 270, 150, rgb('#20222e'), 6, INK, 7); [box(c, 640 + 60*i, -340 - 22*(i % 2), 48, 60, rgb(q), 4, INK, 5) for i, q in enumerate(('#e0533c', '#f0e4d2', '#ffcf5c'))]
    f = fmix(F(o=1., m=1., happy=0, bh=.4), F(o=.7, b=.9, m=-.6, ly=.5), seg(u, .85, 1.)); hold = u < .8
    def him(k):
        box(k, -150, -210, 34, 210, rgb('#cfd6de'), 8, INK, 7); box(k, -160, -190, 260, 26, rgb('#e8edf2'), 10, INK, 7); box(k, 60, -170, 24, 170, rgb('#cfd6de'), 6, INK, 6); box(k, -168, -420, 36, 240, rgb('#e8edf2'), 14, INK, 7)
        J = me(k, -40, 0, P(hip=.37, lean=-.22, n=(.20, -.08) if hold else (.14, .12), f=(-.16, .10), nf=(.34, .02), ff=(.28, .0), head=.12), f, 1, 560, t if u > .9 else 0, sh=False); shades_(k, J, 0 if hold else 40*ease(seg(u, .8, 1))); nx, ny = J['nh']; shp(k, [(nx - 26, ny - 76), (nx + 34, ny - 76), (nx + 24, ny + 4), (nx - 16, ny + 4)], rgb('#ff9a3c'), 6); ln(k, [(nx + 10, ny - 60), (nx + 40, ny - 130)], 7, rgb('#e0533c')); circ(k, nx - 20, ny - 78, 15, INK); circ(k, nx - 20, ny - 78, 10, YEL)
    act(c, him, rim=(1, .9, .6, .8), d=(5, -5)); box(c, 80, -130, 150, 130, rgb('#3f8fd0'), 10, INK, 8); c.set_source_rgba(.6, .85, 1, .9); c.rectangle(88, -122, 134, 26); c.fill()
def shades_(k, J, up=0.):
    hx, hy = J['head']; r_ = .112*560; hy -= up; box(k, hx - r_*.18, hy - r_*.24, r_*.52, r_*.40, INK, r_*.12); box(k, hx + r_*.44, hy - r_*.24, r_*.48, r_*.40, INK, r_*.12); ln(k, [(hx - r_*.85, hy - r_*.12), (hx + r_*.8, hy - r_*.14)], r_*.10, INK); ln(k, [(hx - r_*.06, hy - r_*.14), (hx + r_*.08, hy - r_*.02)], 4, (1, 1, 1, .6))
# ---- 2 the car
def car2(c, t, u):
    vgrad(c, -1800, -2200, 3600, 2200, [(0, rgb('#7f8fa3')), (1, rgb('#cfcabf'))]); [box(c, -1800 + 420*k, -900 - 90*(k % 3), 380, 910 + 90*(k % 3), rgb(('#8a7f78', '#756b70', '#97897a')[k % 3]), 0, INK, 7) for k in range(9)]; [box(c, -1760 + 105*i, -820 + 170*j, 56, 90, rgb('#55606e'), 3, INK, 4) for i in range(34) for j in range(4)]; vgrad(c, -1800, 0, 3600, 1300, [(0, rgb('#6f6d74')), (1, rgb('#2c2b32'))]); [box(c, x_, 40, 14, 260, W1) for x_ in (-900, -420, 560, 1040)]; box(c, -1800, -10, 3600, 22, rgb('#8d8b90'), 0, INK, 6)
    w = seg(u, .93, 1.); fall = ein(seg(t, b(11.2), b(12.4))); c.save(); c.translate(560, 0); c.scale(1, max(.05, 1 - .95*fall)); c.translate(-560, 0); q = 1 + .0*w
    for x_ in (-330, 120, 520): fall < .9 and ln(c, [(x_, -120), (x_ + 70, 0)], 12, rgb('#a5713f'))
    c.move_to(-470, -40); c.curve_to(-480, -160, -380, -190, -260, -210); c.curve_to(-160, -330, 40, -350, 170, -330); c.curve_to(300, -300, 380, -230, 480, -210); c.curve_to(600, -190, 640, -120, 620, -40); c.close_path(); g = cairo.LinearGradient(0, -350, 0, -40); g.add_color_stop_rgba(0, *rgb('#ff5a4a')); g.add_color_stop_rgba(.5, *rgb('#d8202c')); g.add_color_stop_rgba(1, *rgb('#8f1020')); c.set_source(g); c.fill_preserve(); c.set_source_rgba(*INK); c.set_line_width(11); c.stroke(); c.move_to(-160, -216); c.curve_to(-90, -300, 40, -318, 120, -306); c.curve_to(200, -290, 250, -250, 290, -214); c.close_path(); c.set_source_rgba(*rgb('#1a2233')); c.fill_preserve(); c.set_source_rgba(*INK); c.set_line_width(8); c.stroke(); poly(c, [(-60, -296), (0, -304), (-70, -218), (-130, -218)], (1, 1, 1, .25)); [(circ(c, x_, -52, 82, INK), circ(c, x_, -52, 70, rgb('#22242e')), circ(c, x_, -52, 46, rgb('#c9d0dc')), [ln(c, [(x_, -52), (x_ + 40*math.cos(a), -52 + 40*math.sin(a))], 9, INK) for a in (0, 1.26, 2.5, 3.77, 5.03)]) for x_ in (-300, 440)]; box(c, 560, -176, 54, 30, (1, .97, .8, 1), 8, INK, 6)
    c.move_to(-470, -40); c.line_to(620, -40); c.set_source_rgba(*rgb('#c9a06a')); c.set_line_width(8*seg(u, .3, .6) + .01); c.stroke(); c.restore()
    if fall > .02: dust(c, 100, 0, t, b(12.35), 26, 2, (.9, .88, .82, 1), 420, .9, 0, .5)
    f = F(o=1., m=.7, b=-.2, bh=.3) if u < .9 else fmix(F(o=1., m=.7, b=-.2), F(o=1.3, b=.9, m=-.5, mo=.7), seg(t, b(11.4), b(12.)))
    def him(k): J = me(k, -200, 20, P(UP, lean=-.16, n=(.17, .06), f=(-.20, .12), nf=(.16, 0), ff=(-.02, 0)) if fall < .3 else P(UP, n=(.16, -.26), f=(-.16, -.26)), f, 1, 560, t if u > .9 else 0, sh=False); shades_(k, J, 44*seg(fall, .3, .6))
    act(c, him, rim=(1, .95, .8, .8), d=(-6, -5))
    if u > .5: c.save(); c.translate(-640, 30); box(c, -120, -150, 300, 26, rgb('#3f8f5a'), 8, INK, 7); [(circ(c, x_, -52, 62, INK), circ(c, x_, -52, 48, rgb('#8a8d94')), circ(c, x_, -52, 40, rgb('#6f6d74'))) for x_ in (-110, 160)]; ln(c, [(-110, -52), (-30, -190), (120, -190), (160, -52)], 13, rgb('#3f8f5a')); ln(c, [(120, -190), (130, -250), (170, -256)], 11, INK); box(c, -66, -214, 74, 20, INK, 8); text(c, "HIS", 24, -300, 60, W1, font="Anton", sp=3, out=.08); c.restore()
# ---- 3 the party
def party(c, t, u):
    vgrad(c, -1800, -2200, 3600, 2200, [(0, rgb('#2c2838')), (1, rgb('#4a4252'))]); vgrad(c, -1800, 0, 3600, 1300, [(0, rgb('#3a3340')), (1, rgb('#15121a'))]); box(c, -1800, -14, 3600, 22, rgb('#241f2c'), 0, INK, 6)
    c.save(); c.rectangle(-420, -900, 840, 900); c.clip(); vgrad(c, -420, -900, 840, 900, [(0, rgb('#3a1f7a')), (1, rgb('#e0508a'))]); [poly(c, [(x_, -900), (x_ - 170 + 120*math.sin(t*3 + i), 0), (x_ + 10 + 120*math.sin(t*3 + i), 0)], (*cc[:3], .28)) for i, (x_, cc) in enumerate(((-300, YEL), (0, BLU2), (300, GRN)))]; c.restore(); [ln(c, [(-430 + 860*k/8, -900 + 46*math.sin(PI*(k % 2))), (-430 + 860*(k + 1)/8, -900)], 5, INK) for k in range(8)]; [poly(c, [(-420 + 105*k, -900), (-330 + 105*k, -900), (-375 + 105*k, -820)], (YEL, RED, BLU2, GRN)[k % 4]) for k in range(8)]; u > .3 and [ln(c, [(s_*430, -910), (s_*430, 0)], 16, rgb('#6b5a4c')) for s_ in (-1, 1)]
    kn = seg(t, b(18), b(18.8))
    for i, (x_, s_) in enumerate(((-330, 1), (-215, 1), (-105, 1), (120, -1), (225, -1), (335, -1))):
        tip = ein(kn) if i == 5 else (ein(seg(t, b(18.5), b(19.2))) if i == 4 else 0); c.save(); c.translate(x_ + 20, 0); c.rotate(1.45*tip); c.translate(-x_ - 20, 0); u > .3 and ln(c, [(x_ - s_*20, -190), (x_ - s_*96, 0)], 13, rgb('#a5713f')); pal(c, (i + [0, 1, 2, 3, 4, 5][i]) % 8, x_, 0, P(CHEER, n=(.16, -.28), f=(-.14, -.26)) if i % 2 == 0 else P(UP, n=(.22, -.18)), F(o=1., m=1., mo=.6, happy=float(i % 2)), s_, 500)
        c.restore()
    dust(c, 700, 0, t, b(18.8), 12, 1, (.8, .75, .8, 1), 160, .7, 0, .4); f = F(o=1., m=1., mo=.6) if u < .85 else fmix(F(o=1., m=.4), F(o=.8, b=1., m=-.6, lx=.8), seg(t, b(18), b(18.6))); act(c, lambda k: me(k, 5, 20, P(CHEER, n=(.17, -.30), f=(-.16, -.30)) if u < .85 else blend(P(CHEER), P(UP, head=.1), seg(u, .85, 1)), f, 1, 560, t if u > .9 else 0, sh=False), rim=(1, .7, .9, .8), d=(-6, -5))
# ---- 4 the couple
def couple(c, t, u):
    vgrad(c, -1800, -2200, 3600, 2200, [(0, rgb('#3c4252')), (1, rgb('#6b6f7c'))]); vgrad(c, -1800, 0, 3600, 1300, [(0, rgb('#4a4650')), (1, rgb('#1a181f'))]); box(c, -1800, -14, 3600, 22, rgb('#2f2c36'), 0, INK, 6); outside(c, -150, -960, 300, 330, 'rain', t); [box(c, *q, rgb('#2b2f3c'), 0, INK, 7) for q in ((-168, -978, 336, 18), (-168, -634, 336, 22), (-168, -978, 18, 350), (150, -978, 18, 350))]; sw = seg(t, b(22.3), b(23.2)); c.save(); c.rectangle(-330, -760, 660, 780); c.clip(); c.set_source_rgba(1, .55, .60, .55*(1 - sw)); c.paint(); c.restore(); box(c, -560, -170, 1120, 110, rgb('#7a5a68'), 34, INK, 10); box(c, -560, -330, 1120, 190, rgb('#8a6678'), 40, INK, 10); box(c, -640, -260, 130, 230, rgb('#8a6678'), 40, INK, 10); box(c, 510, -260, 130, 230, rgb('#8a6678'), 40, INK, 10); sp = ease(sw); fc = lambda m_: fmix(F(o=1., m=1., happy=1.), F(o=.6, m=-.4, ly=.9, b=.3), sw)
    S_ = P(hip=.24, lean=lerp(.10, -.05, sp), n=(lerp(.18, .18, sp), lerp(-.02, .10, sp)), f=(.10, .18), nf=(.26, 0), ff=(.2, 0), head=lerp(.06, .3, sp)); fa = 1 if sw < .5 else -1
    act(c, lambda k: (me(k, lerp(-105, -330, sp), 20, S_, fc(0), fa, 560, t if u > .9 else 0, sh=False), girl(k, lerp(115, 330, sp), 20, 520, S_, fc(1), -fa), (tel(k, -330 - 130, -260, 1.2, -.2), tel(k, 330 + 125, -250, 1.2, .2)) if sw > .7 else None), rim=(1, .8, .85, .8), d=(-5, -6))
    if sw > .3: heart_(c, 0, -560, 60*(1 - .1*math.sin(t*3)), (.45, .42, .5, 1)); ln(c, [(4, -600), (-14, -570), (12, -550), (-4, -512)], 9, INK)
def tel(c, x, y, s=1., rot=.2): c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); box(c, -24, -44, 48, 88, rgb('#0c0d14'), 9, INK, 6); box(c, -17, -36, 34, 72, rgb('#cfe3ff'), 4); c.restore()
# ---- 5 the boy who believed it all
def bed(c, t):
    if t < D:
        q = t - b(26); vgrad(c, 0, 0, W, H, [(0, rgb('#080a16')), (1, rgb('#141c34'))]); act(c, lambda k: cu(k, t, F(o=.8, b=1.0, m=-.6, ly=.6, lx=.5, tear=clamp((q - .8)/2.)), 1, head=.10, z=1.0 + .05*q, x0=70, y0=-1850), rim=(.55, .75, 1, .95), d=(10, 6)); side(c, BLU2, .22 + .06*math.sin(t*8), True, 800); [box(c, 790 + 14*i, 1290 - ((t*420 + 260*i) % 1100), 170, 200, ([rgb('#5fd3cf'), rgb('#d8202c'), rgb('#e0508a'), rgb('#ff9aa6')][i])[:3] + (.16,), 14) for i in range(4)]; cap(c, t, "And he compared", b(26) + .15, D - .04, 1600, 88); cap(c, t, [("his ", W1), ("real life", GOLD), (" to that.", W1)], b(26) + .9, D - .04, 1710, 92)
    else:                                                    # drop: he gets up and goes
        q = t - D; c.save(); sx, sy = shk(t, D, 30, 6); X = 330*ein(seg(q, .5, 1.6)); ca(c, 40 + sx, -350 + sy, 1.42); vgrad(c, -1500, -1700, 3000, 1700, [(0, rgb('#1a2140')), (1, rgb('#3a3560'))]); vgrad(c, -1500, 0, 3000, 900, [(0, rgb('#2a2340')), (1, rgb('#0d0b18'))]); box(c, -1500, -14, 3000, 20, rgb('#1a1630'), 0, INK, 5); box(c, 180, -640, 230, 650, rgb('#ffcf8a'), 4, INK, 10); poly(c, [(180, 5), (410, 5), (330, 400), (-330, 400)], (1, .82, .5, .30)); box(c, -520, -150, 520, 90, rgb('#4a5a8a'), 24, INK, 9); box(c, -540, -70, 560, 70, rgb('#4a3040'), 6, INK, 9)
        act(c, lambda k: me(k, -40 + X, 20, P(KNEE, n=(.18, .28), f=(.16, .28), head=.3) if q < .9 else gait(X*1.4 + 300, 560, True), F(o=1., b=-1.1, m=-.3), 1, 560, t, sh=False, shoes=None), rim=(1, .82, .5, .95), d=(7, -6)); tel(c, -300, -170 - 60*math.sin(PI*seg(q, 0, .4)), 1.1, 1.5); flash(c, t, D, .7, .14); c.restore(); cap(c, t, [("So he made ", W1), ("one real thing.", GOLD)], D + .15, b(36) - .03, 1640, 88)
# ---- 6 one honest photo; and what stands behind it
RT = b(36); ZT = b(39); ZE = b(52)
def _word(s_="REAL"):
    im = np.zeros((420, 900), np.uint8); sf = cairo.ImageSurface(cairo.FORMAT_A8, 900, 420); k = cairo.Context(sf); k.select_font_face("Anton"); k.set_font_size(360); e = k.text_extents(s_); k.move_to(450 - e[2]/2 - e[0], 380); k.show_text(s_); a = np.frombuffer(sf.get_data(), np.uint8).reshape(420, sf.get_stride())[:, :900]; r = random.Random(4); P_ = []
    for y in range(6, 414, 13):
        for x in range(5, 894, 9):
            x_ = x + (4 if (y//13) % 2 else 0) + r.uniform(-1, 1)
            if 0 <= int(x_) < 900 and a[y, int(x_)] > 128: P_.append((x_, y))
    return P_
PTS = _word(); SC = 46.; C0 = min(PTS, key=lambda p: abs(p[0] - 598) + abs(p[1] - 330)*1.5)          # he stands inside the letter A
SPR = {}; KID = min([p for p in PTS if p != C0], key=lambda p: abs(p[0] - C0[0] + 16) + abs(p[1] - C0[1] - 26)*1.5)
def sprite(kind, ph):
    key = (kind, ph)
    if key not in SPR:
        s, q = surf(150, 170); q.translate(68, 158); f = F(o=1., b=-.8, m=-.1)
        if kind == 'run': guy(q, 0, 0, 140, gait(ph/12.*1.75*140, 140, True), 1, col=MAN, lw=.078, hk=.112, fc=f, hair=HAIR, shoes=None)
        if kind == 'fall': guy(q, -10, 0, 140, P(KNEE, head=.3), 1, col=mixc(MAN, rgb('#7d8294'), .5), lw=.078, hk=.112, fc=F(o=.6, b=1., m=-.5), hair=HAIR, shoes=None)
        if kind == 'push': guy(q, -6, 0, 140, PUSHUP, 1, col=MAN, lw=.078, hk=.112, fc=f, hair=HAIR, shoes=None)
        if kind == 'kid': guy(q, 0, 0, 104, gait(ph/12.*1.75*104, 104, True), 1, col=YEL, lw=.08, hk=.14, fc=F(o=1.1, m=1.), hair=HAIR, shoes=KS)
        SPR[key] = s
    return SPR[key]
def real(c, t):
    q = t - RT; u = ease(seg(t, ZT, ZE))*.35 + .65*seg(t, ZT, ZE); z0, z1 = ZIN*1.0, 1080/(930*SC); z = math.exp(lerp(math.log(z0), math.log(z1), u)); wx, wy = (450 - C0[0])*SC, (205 - C0[1])*SC; m_ = ease(seg(u, .35, .95)); cx, cy = wx*m_, lerp(FY + 2, wy, m_); c.save(); dx, dy = hh(t, 3); vgrad(c, 0, 0, W, H, [(0, rgb('#ffb070')), (.5, rgb('#e8795a')), (1, rgb('#7a3a5a'))]) if False else vgrad(c, 0, 0, W, H, [(0, rgb('#1f1a3c')), (1, rgb('#3a2450'))]); ca(c, cx + dx/z*.3, cy + dy/z*.3, z); vw, vh = W/z/2 + 200, H/z/2 + 260
    # lanes of ground, one weather each
    y0 = int((cy - vh)/(13*SC)) - 1; y1 = int((cy + vh)/(13*SC)) + 1; base = C0[1]
    LG = ['#2f2a52', '#2b2f56', '#322a50', '#292d50']
    for j in range(y0, y1 + 1): yy = j*13*SC; c.set_source_rgba(*rgb(LG[j % 4])); c.rectangle(cx - vw, yy - 13*SC + 26, 2*vw, 13*SC + 2); c.fill(); c.set_source_rgba(1, 1, 1, .05); c.rectangle(cx - vw, yy + 26, 2*vw, 12); c.fill()
    gl = seg(u, .55, .95); gl > 0 and text(c, 'REAL', (450 - C0[0])*SC, (380 - C0[1])*SC, 360*SC, (1, .74, .26, .86*gl), font='Anton', sp=0, out=0)
    for i, (px, py) in enumerate(PTS):
        X, Y = (px - C0[0])*SC, (py - C0[1])*SC
        if (px, py) == C0 or abs(X - cx) > vw + 200 or abs(Y - cy) > vh + 300: continue
        r = random.Random(i); kd = r.random(); kind = 'fall' if kd < .10 else 'push' if kd < .18 else 'run'; ph = int((t*1.9*12 + r.uniform(0, 12)) % 12) if kind == 'run' else 0; kind = 'kid' if (px, py) == KID else kind; ph = int((t*1.9*12) % 12) if kind == 'kid' else ph; sp = sprite(kind, ph); k = 560/140.*lerp(1., 1.22, gl)
        c.save(); c.translate(X, Y); c.scale(k, k); c.set_source_surface(sp, -68, -158); c.get_source().set_filter(cairo.FILTER_GOOD if z*k > .12 else cairo.FILTER_BILINEAR); c.paint(); c.restore()
    # him, now, with a paper medal and three likes
    hot = 1 - seg(u, .5, .7)
    if hot > 0:
        c.save(); c.rectangle(-FW/2, FY - FH/2, FW, FH); c.clip(); c.push_group(); vgrad(c, -FW/2, FY - FH/2, FW, FH, [(0, rgb('#5a4a8c')), (.55, rgb('#f0896a')), (.82, rgb('#ffd59a'))]); circ(c, 170, -150, 74, rgb('#fff0c4')); vgrad(c, -FW/2, -96, FW, 200, [(0, rgb('#5f4a63')), (1, rgb('#30263c'))]); [ln(c, [(-40 + 60*k, -60 + 40*k), (-20 + 90*k, -40 + 40*k)], 9, (1, 1, 1, .5)) for k in range(4)]; c.pop_group_to_source(); c.paint_with_alpha(1 - seg(u, .10, .34)); c.restore(); J = me(c, -10, 0, P(UP, n=(.17, -.10), head=-.04), F(o=.85, m=1., b=.3, sw=1., mo=.45), 1, 560, t, shoes=None); mx, my = J['sh'][0] + 6, J['sh'][1] + 96; ln(c, [(J['sh'][0] - 16, J['sh'][1]), (mx, my - 20)], 12, rgb('#3f7fe0')); ln(c, [(J['sh'][0] + 26, J['sh'][1]), (mx, my - 20)], 12, rgb('#3f7fe0')); circ(c, mx, my, 32, INK); circ(c, mx, my, 26, GOLD); text(c, "10K", mx, my + 9, 23, INK, font="Anton", sp=0, out=0)
    u < .75 and card(c, "just_him", "3 likes", t, max(0, q - .4), av=GOLD); c.restore(); flash(c, t, RT, .9, .22)
    cap(c, t, [("3 likes.", W1)], RT + .25, ZT - .02, 1560, 1) if False else None; t >= ZT and zo(c, t, ZT, ZT + 1.5); cap(c, t, [("Every ", W1), ("single", GOLD), (" morning.", W1)], b(42.6), b(49), 1680, 92)
# ---- 7 it was in your hand all the time; the next post is the beach again
LT = b(53); SCR = b(58.6)
_RL = {}
def last(c, t):
    q = t - LT; u = ease(seg(q, 0, 1.3)); pw, ph_ = 560, 1010; z = lerp(1080/pw*1.06, 1., u); back_ = ease(seg(t, b(61), DUR)); z = lerp(z, 1080/pw*1.06, back_); vgrad(c, 0, 0, W, H, [(0, rgb('#0b0d1c')), (1, rgb('#1c1a30'))]); outside(c, 640, 180, 300, 340, 'night', t); [box(c, *k, rgb('#1a1c30'), 0, INK, 8) for k in ((622, 162, 336, 20), (622, 520, 336, 24), (622, 162, 20, 370), (940, 162, 20, 370))]; side(c, BLU2, .10, True, 900); c.save(); c.translate(W/2, 930); c.scale(z, z); c.rotate(-.03*u*(1 - back_)); an = (170, 1000)
    [ln(c, [(120, 470), (330, 1200)], w_, cc) for w_, cc in ((330, INK), (300, rgb('#d9a88a')))]; rr(c, -pw/2 - 26, -ph_/2 - 40, pw + 52, ph_ + 80, 70); c.set_source_rgba(*rgb('#0c0d14')); c.fill_preserve(); c.set_source_rgba(*INK); c.set_line_width(14); c.stroke(); c.save(); rr(c, -pw/2, -ph_/2, pw, ph_, 40); c.clip()
    if 'im' not in _RL: s_, k = surf(W, H); real(k, ZE + .4); _RL['im'] = s_; s2_, k2 = surf(W, H); post_(k2, .0, 0., 9., beach, 1., (0, 0), "best_life_ever", "48,201 likes"); _RL['b'] = s2_
    sc = ease(seg(t, SCR, SCR + .55)); g_ = pw/1080.; hh_ = 1920*g_
    for n_, im in ((0, _RL['im']), (1, _RL['b'])): c.save(); c.translate(-pw/2, -ph_/2 + (ph_ - hh_)/2 + (n_ - sc)*hh_); c.scale(g_, g_); c.set_source_surface(im, 0, 0); c.get_source().set_filter(cairo.FILTER_GOOD); c.rectangle(0, 0, W, H); c.clip(); c.paint(); c.restore()
    c.restore(); c.save(); poly(c, [(-pw/2 + 40, -ph_/2), (60, -ph_/2), (-200, ph_/2), (-pw/2, ph_/2)], (1, 1, 1, .035)); ou = 330*ease(seg(back_, .1, .8)); c.translate(ou, ou*.7); tx, ty = lerp(230, 150, ease(seg(t, SCR - .35, SCR))), lerp(330, 380, 0) - 330*sc*(1 - ease(seg(t, SCR + .5, SCR + .9))); [ln(c, [(390, 640), (330, ty + 120), (tx, ty)], w_, cc) for w_, cc in ((122, INK), (98, rgb('#e9b99a')))]; rr(c, tx - 34, ty - 40, 48, 44, 18); c.set_source_rgba(*rgb('#f7d5c0')); c.fill(); c.restore(); [ln(c, [(-pw/2 - 60 - 120*back_, 60 + 120*i), (-pw/2 + 6 - 120*back_, 70 + 120*i)], w_, cc) for i in range(4) for w_, cc in ((96, INK), (74, rgb('#e9b99a')))]; c.restore()
    cap(c, t, [("Next time you scroll,", W1)], LT + .7, SCR + 1.0, 250, 84); cap(c, t, [("zoom out.", GOLD)], LT + 1.1, SCR + 1.0, 360, 110)
def seg_(t0, tz, scene, zout, cxy, name, likes, c1, **k):
    def f(c, t): post_(c, t, t0, tz, scene, zout, cxy, name, likes, **k); zo(c, t, tz, tz + 1.35); cap(c, t, c1, tz + 1.15, k_end[t0] - .03, 1700, 92)
    return f
k_end = {b(0): b(7), b(7): b(14), b(14): b(20), b(20): b(26)}
SH = [(-1, seg_(b(0), b(2), beach, .98, (110, -440), "best_life_ever", "48,201 likes", [("The beach was a ", W1), ("poster.", GOLD)])), (b(7), seg_(b(7), b(9), car2, .80, (-60, -390), "boss_mindset", "92,556 likes", [("The car was ", W1), ("cardboard.", GOLD)], roll=.04)), (b(14), seg_(b(14), b(16), party, .92, (90, -440), "my_whole_squad", "120K likes", [("So were the ", W1), ("friends.", GOLD)], roll=-.04)), (b(20), seg_(b(20), b(21.5), couple, .88, (0, -430), "couple_goals", "310K likes", [("They hadn't ", W1), ("talked", GOLD), (" in days.", W1)])), (b(26), bed), (RT, real), (LT, last)]
CUTS[:] = [(b(7), 'l'), (b(14), 'l'), (b(20), 'l'), (b(26), 'z'), (RT, 'z')]
CUTS.clear(); draw = timed(shots(SH)); ED.HITS = [b(12.4)]; ED.BEAT = B; ED.DROP = .02; ED.END = 999
def snd(out):
    s = Snd(DUR)
    for t0, tz in ((b(0), b(2)), (b(7), b(9)), (b(14), b(16)), (b(20), b(21.5))): s.evs([('pop', t0 + .33, .8), ('whoosh', tz, .9), ('swoosh_up', tz + .1, .5), ('whoosh', t0, .4)])
    s.evs([('clank', b(2) + 1.0, .3), ('whoosh', b(11.3), .6), ('impact', b(12.4), .8), ('thud', b(12.4), .9), ('thud', b(18.8), .9), ('thud', b(19.2), .8), ('click', b(22.6), .6), ('whoosh', b(26), .4)]); [s.heart(b(26.5) + .9*i, .8) for i in range(3)]; s.evs([('riser', D - .9, .7), ('impact', D, 1.), ('clank', D + .4, .4)]); [s.ev('step', D + .95 + .16*i, .7) for i in range(5)]; s.evs([('click', RT, 1.), ('pop', RT + .4, .6), ('whoosh', ZT, 1.), ('riser', ZT + .3, .6), ('impact', b(50), .8), ('whoosh', LT, .7), ('swoosh_up', SCR, .7), ('riser', DUR - 1.1, .5)]); [s.ev('step', ZT + .3 + .12*i, .35 + .010*i) for i in range(38)]
    s.mix('81938', .0, out, [(0, 1.), (27.2, 1.), (28.2, 1.25), (DUR, 1.3)])
main(draw, DUR, '3 - Now Zoom Out', snd)
