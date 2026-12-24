"""THEY FILMED HIM UNDER THE BAR. 16:9, 36 s, no subtitles. One bench, one bar, one year; at the end he is the one who helps."""
from props import *
from body import *
import s2
SK = rgb('#ff9a4a'); PHN = (.80, .92, 1)
def body_(m): return lerp(415, 505, m), lerp(.036, .086, m)
MB = lambda m: clamp(m*.95)
def tag(c, x, y, s_, col=W1, size=42, bad=False, a=1., rot=0.):
    """the name over a head; an insult is a plate of orange tin"""
    if not s_ or a <= .02: return
    if bad: c.save(); c.translate(x, y - 14); c.rotate(rot); w = 26*len(s_) + 40; box(c, -w/2, -30, w, 60, (*SK[:3], a), 9, (*INK[:3], a), 7); text(c, s_, 0, 17, 46, INK, font="Anton", sp=5, out=0, a=a); c.restore()
    else: text(c, s_, x, y, size, col, sp=3, a=a)
def plates(c, x, y, k, back_=False):
    """the bar seen from its end: k 0 = bare, 1 = everything on it"""
    R = [(lerp(0, 74, clamp(k*4)), '#3f74b5'), (lerp(0, 108, clamp(k*4 - 1)), '#c08a3c'), (lerp(0, 134, clamp(k*4 - 2)), '#a14b57'), (lerp(0, 152, clamp(k*4 - 3)), '#39456b')]
    if back_: r_ = max(q for q, _ in R); r_ > 5 and (circ(c, x - 26, y - 16, r_ + 5, INK), circ(c, x - 26, y - 16, r_, rgb('#1c2540'))); ln(c, [(x - 26, y - 16), (x, y)], 24, INK); ln(c, [(x - 26, y - 16), (x, y)], 13, rgb('#9fb0cc')); return
    for r_, cc in R[::-1]:
        if r_ > 5: circ(c, x, y, r_ + 5, INK); circ(c, x, y, r_, rgb(cc)); circ(c, x, y, r_*.74, mixc(rgb(cc), (0, 0, 0, 1), .24)); [circ(c, x + r_*.56*math.cos(a), y + r_*.56*math.sin(a), max(3, r_*.09), INK) for a in (0.4, 2.5, 4.6)]
    circ(c, x, y, 24, INK); circ(c, x, y, 17, rgb('#cfd8ea')); circ(c, x, y, 7, rgb('#8d9bbb'))
def benchS(c, x, y=0.): box(c, x - 186, y - 330, 24, 330, rgb('#6d7ea6'), 4, INK, 8); shp(c, [(x - 196, y - 330), (x - 150, y - 330), (x - 150, y - 306), (x - 176, y - 306), (x - 176, y - 340), (x - 196, y - 340)], rgb('#8c9bc2'), 6); [box(c, x + q, y - 96, 22, 98, rgb('#53618a'), 3, INK, 7) for q in (-130, 96)]; box(c, x - 218, y - 122, 372, 36, rgb('#20283f'), 14, INK, 9); box(c, x - 206, y - 117, 348, 8, (1, 1, 1, .12), 4)
def lying(c, x, y, ext, m, t, k=0., shake=0., label=None, bad=False, col=WHITE, kick=0., bar=True, near=True, lcol=W1, hands=True):
    """on his back on the bench at x, head to the left. ext 0 = bar on the chest, 1 = arms straight"""
    h, lw = body_(m); w = lw*h; hy = 124 + w*.62; r_ = shake*math.sin(t*57); r2 = shake*math.cos(t*43); s0x = -.27*h; bx, by = lerp(.055*h, .010*h, ext), lerp(w*.62 + 15, .352*h, ext); kk = kick*math.sin(t*15); hx = x + 78
    p = P(hip=hy/h, lean=-PI/2 + .006*r_, head=-.62 + .05*kick*math.sin(t*9), n=(bx/h + .004*r_, -by/h), f=(bx/h - .03 + .004*r_, -by/h - .012), nf=(.155 + .05*kk, max(0, .10*kk)), ff=(.115 - .05*kk, max(0, -.10*kk)))
    X, Y = hx + s0x + bx + r_*1.6, y - hy - by + r2; bar and plates(c, X, Y, k, True); J = buff(c, hx, y, h, p, MB(m), False, 1, col, shadow_=False); bar and near and plates(c, X, Y, k)
    label and tag(c, J['head'][0] - 62, J['head'][1] - .083*h - 26, label, lcol, 40, bad); return J, (X, Y)
def phone(c, x, y, on=1., s=1.): box(c, x - 17*s, y - 32*s, 34*s, 64*s, rgb('#141824'), 7*s, INK, 5*s); box(c, x - 12*s, y - 26*s, 24*s, 52*s, (*PHN, 1) if on > .5 else rgb('#2a3146'), 3*s); on > .1 and shade(c, x, y, 150*s, PHN, .5*on)
MEN = [(330, CHC, 'CHAMP', 0), (510, RICHC, None, -26), (-420, rgb('#8fd06a'), None, -22), (690, COC, None, -8)]
def crew(c, t, x, up=1., laugh=1., vis=(1, 1, 1, 1), front=False):
    """the ones who film"""
    for i, (dx, col, nm, dy) in enumerate(MEN):
        a = vis[i]
        if a <= .02: continue
        f_ = -1 if dx > 0 else 1; la = laugh*(.8 + .2*math.sin(i)); J = big(c, x + dx, P(STAND, lean=.04 - .14*la, n=(lerp(.10, .27, up), lerp(.30, -.17 + .012*math.sin(t*5 + i), up)), f=(.10, .18) if la > .2 else (.0, .3), head=-.05 - .16*la + .09*math.sin(t*23 + i*2)*la), t, col, None, f_, dy - 6, 500, a); nm and tag(c, J['head'][0], J['head'][1] - lerp(76, 118, up), nm, mixc(col, W1, .6), 44, a=a); up > .05 and a > .5 and phone(c, J['nh'][0], J['nh'][1] - 22, up)
def winsky(c, ph, wet=0., t=0.):
    """the window over the year: ph turns once a day"""
    wx, wy, ww, wh = -1010, -900, 560, 480; d = .5 - .5*math.cos(ph*2*PI); dusk = max(0, 1 - abs(d - .42)*4); top = mixc(rgb('#0b1330'), rgb('#6db6ee'), d); bot = mixc(mixc(rgb('#2a3c74'), rgb('#cfeaff'), d), rgb('#ffb070'), dusk*.8); c.save(); c.rectangle(wx, wy, ww, wh); c.clip(); vgrad(c, wx, wy, ww, wh, [(0, top), (1, bot)]); q = (ph + .25) % 1.; sx_, sy_ = wx - 60 + (ww + 120)*((ph*2 + .5) % 1.), wy + 360 - 290*math.sin(PI*((ph*2 + .5) % 1.)); sun = d > .5; circ(c, sx_, sy_, 54, (1, .95, .74, 1) if sun else (.93, .96, 1, 1)); sun or circ(c, sx_ - 20, sy_ - 10, 48, top)
    [box(c, wx + 95*i - 20, wy + wh - 120 - (i*53) % 130, 84, 300, mixc(rgb('#141d3c'), rgb('#5e6d9a'), d)) for i in range(7)]; d < .5 and [box(c, wx + 95*(i % 7) + 6*(i % 3), wy + wh - 90 - (i*37) % 90, 12, 16, (1, .85, .5, .9)) for i in range(15)]; wet > 0 and [ln(c, [(wx + (i*47 + t*300) % ww, wy + (i*89 + t*1500) % wh), (wx + (i*47 + t*300) % ww - 10, wy + (i*89 + t*1500) % wh + 54)], 4, (.8, .9, 1, .6*wet)) for i in range(26)]
    c.restore(); ln(c, [(wx + ww/2, wy), (wx + ww/2, wy + wh)], 14, INK); ln(c, [(wx, wy + wh/2), (wx + ww, wy + wh/2)], 14, INK); return d
def hall(c, t, cx, z, lamp=.8, ph=0., wet=0., clock=None):
    gym(c, 'night', t, cx, z, lamp, clock=clock); d = winsky(c, ph, wet, t); d > .02 and poly(c, [(-1000, -880), (-460, -880), (760, 300), (-360, 300)], (1, .90, .66, .20*d)); [(ln(c, [(X, -1700), (X, -1010)], 9, INK), shp(c, [(X - 70, -960), (X + 70, -960), (X + 30, -1022), (X - 30, -1022)], rgb('#2d3a5e'), 9), lamp > .05 and (box(c, X - 50, -962, 100, 12, (1, .95, .78, lamp), 4), cone(c, X, -956, 130, 56, 420, (1, .93, .74), .30*lamp))) for X in (-20,)]
def V(c, t, cx, cy, z, roll=0.): view(c, t, cx, cy, z, roll)
# ---- 1. under an empty bar
def s_hook(c, t):
    q = t/BT; OUT = 6.6; sx, sy = shk(t, b(OUT + .5), 20, 7); cx, cy, z = K(q, [(0, -20.), (3, 40.), (6, 60.), (9, -20.)]) + sx, K(q, [(0, -262.), (3, -275.), (9, -285.)]) + sy, K(q, [(0, 1.80), (1.2, 1.74), (3.4, 1.32), (9, 1.45)]); V(c, t, cx, cy, z); hall(c, t, cx, z, .9, .0); crew(c, t, 0, 1., 1., front=False); benchS(c, 0)
    if q < OUT: e = .05 + .07*max(0, math.sin(t*6.5)); lying(c, 0, 30, e, 0., t, .0, 3.4, 'SKINNY', True, kick=1.)
    else: v = clamp((q - OUT)/.5); lying(c, 0, 30, .3, 0., t, 0., 0., 'SKINNY', True, kick=.3*(1 - v), bar=False); X, Y = lerp(-20, 200, v), lerp(-190, 12, ein(v)); plates(c, X, Y, 0, True); plates(c, X, Y, 0); dust(c, 200, 20, t, b(OUT + .5), 12, 3, (.8, .8, .9, 1), 90)
    [(shade(c, x, y, 900, PHN, .30*math.exp(-((t - f0) % 1.1)*16))) for x, y, f0 in ((230, -330, .1), (-330, -320, .55))]; c.restore()
# ---- 2. the whole town has seen it
def scr(c, t, w, h):
    """what is on the phone"""
    c.save(); c.rectangle(-w/2, -h/2, w, h); c.clip(); c.save(); c.translate(-10, h*.10); c.scale(w/760., w/760.); c.translate(20, 170); hall(c, t, 0, .9, .9, 0.); crew(c, t, 0, 1., 1.); benchS(c, 0); tt = t % 1.2; lying(c, 0, 30, .05 + .07*max(0, math.sin(tt*6.5)), 0., tt, 0., 3.4, 'SKINNY', True, kick=1.); c.restore(); c.set_source_rgba(0, 0, 0, .18); c.rectangle(-w/2, -h/2, w, h); c.fill(); c.restore()
def s_phone(c, t):
    q = (t - b(9))/BT
    if q < 2.6:                                              # alone on the bed, the light of it on him
        z = lerp(1.7, 1.95, q/2.6); V(c, t, -40, -230, z); vgrad(c, -1500, -1500, 3000, 1500, [(0, rgb('#0c1226')), (1, rgb('#1a2342'))]); vgrad(c, -1500, 0, 3000, 1300, [(0, rgb('#1d1a26')), (1, rgb('#08080f'))]); ln(c, [(-1500, 0), (1500, 0)], 8, INK); box(c, -300, -100, 700, 60, rgb('#8892b4'), 18, INK, 10); box(c, -300, -62, 700, 50, rgb('#2c3d68'), 8, INK, 9); J = man(c, -236, 0, 420, alive(P(hip=.24, lean=.34, n=(.22, .02), f=(.20, .04), nf=(.20, 0), ff=(.14, 0), head=.50), t), -1, col=mixc(WHITE, rgb('#7f9bd6'), .30), lw=.038); shade(c, J['nh'][0] - 10, J['nh'][1] - 10, 460, PHN, .55); phone(c, J['nh'][0], J['nh'][1] - 10, 1., 1.05); tag(c, J['head'][0], J['head'][1] - 66, 'SKINNY', bad=True); c.restore()
    elif q < 7.2:                                            # the screen
        k = q - 2.6; z = lerp(1.02, 1.30, ease(k/4.6)); dn = ein(seg(q, 6.6, 7.2)); view(c, t, 0, 0, z); vgrad(c, -1300, -800, 2600, 1600, [(0, rgb('#0a0f20')), (1, rgb('#141b34'))]); shade(c, 0, 0, 1000, PHN, .22*(1 - dn)); c.save(); c.translate(0, 20); c.scale(max(.03, 1 - dn), 1); box(c, -262, -500, 524, 1000, rgb('#10131d'), 52, INK, 14); c.save(); rr(c, -240, -478, 480, 956, 36); c.clip(); scr(c, t, 480, 956); box(c, -240, 250, 480, 240, (0, 0, 0, .45)); n = int(120*math.exp(min(5.4, k*1.45))); s_ = f'{n/1000:.0f}K' if n < 1e6 else '1M'; s_ = s_ if n >= 1000 else str(n); [circ(c, 180, -60 + 150*i, 44, (0, 0, 0, .45)) for i in range(2)]; shp(c, [(160, -76), (204, -60), (160, -38)], W1, 4); text(c, s_, 180, 22, 40, W1, sp=1); ln(c, [(162, 90), (180, 108), (202, 74)], 12, W1)
        for i, w_ in enumerate(('HAHAHA', 'SKINNY', 'GO HOME', 'SKINNY', 'LOL', 'SO WEAK', 'SKINNY', 'HAHAHA')):
            u = k*1.9 - i*.95
            if u > 0: y = 420 - 86*u; y > -40 and (box(c, -220, y - 40, 30*len(w_) + 50, 64, (1, 1, 1, .20 if w_ != 'SKINNY' else .0) if w_ != 'SKINNY' else (*SK[:3], .95), 30), text(c, w_, -220 + (30*len(w_) + 50)/2, y + 8, 40, W1 if w_ != 'SKINNY' else INK, font="Anton", sp=3, out=0))
        c.restore(); c.restore(); c.restore()
    else:                                                    # five in the morning
        k = q - 7.2; view(c, t, 0, 0, lerp(1.0, 1.12, k/1.8)); vgrad(c, -1300, -800, 2600, 1600, [(0, rgb('#0a0f20')), (1, rgb('#18203c'))]); box(c, -900, 170, 1800, 60, rgb('#5b3f2c'), 0, INK, 12); box(c, -430, -150, 860, 320, rgb('#141a2c'), 40, INK, 16); on = 1 if k > .25 else 0; text(c, '5:00' if on else '4:59', 0, 96, 250, rgb('#7fe8ff'), font="Anton", sp=14, out=0); shade(c, 0, 10, 620, (.4, .85, 1), .22); on and k < 1.5 and [ln(c, [(sg*480, -60 + 60*i), (sg*(540 + 16*math.sin(t*40)), -80 + 74*i)], 14, W1) for sg in (-1, 1) for i in range(3)]; c.restore()
# ---- 3. he comes back
def s_back(c, t):
    q = (t - b(18))/BT
    if q < 2.6:                                              # nobody there. he turns on the light
        X = lerp(-1000, -560, clamp(q/1.9)); on = 1. if q > 2.0 else 0.; cx, z = lerp(-560, -330, ease(q/2.6)), lerp(1.12, 1.22, q/2.6); V(c, t, cx, -360, z); hall(c, t, cx, z, on*.9, .04, clock=5.); benchS(c, 0); plates(c, -160, -352, 0, True); plates(c, -160, -352, 0); p = P(gait(X, 415), lean=.10) if q < 1.9 else P(STAND, n=(.05, -.33), head=-.1); shadow(c, X, 30, 415, .4); J = buff(c, X, 30, 415, alive(p, t), 0., False); tag(c, J['head'][0], J['head'][1] - 64, 'SKINNY', bad=True); c.restore(); flash(c, t, b(20), .18, .1); return
    k = q - 2.6; dn = ease(clamp(k/1.0)); up = K(k, [(1.0, 0.), (1.5, .06), (2.2, .10), (3.4, 1.)]); e = 1 - dn if k < 1. else up; cx, z = lerp(-60, -40, k/3.4), K(k, [(0, 1.6), (2.2, 2.25), (3.4, 1.5)]); V(c, t, cx, -230, z); hall(c, t, cx, z, .9, .05, clock=5.2); benchS(c, 0); lying(c, 0, 30, e, .02, t, 0., 4.6*seg(k, .9, 1.5)*(1 - seg(k, 2.9, 3.4)), 'SKINNY', True); c.restore()
# ---- 4. one bench, one year
D0 = b(24); NR = 24
def prog(k): return K(k, [(0, .02), (8, .30), (16, .52), (24, .62)], lin)
def s_year(c, t):
    k = (t - D0)/BT
    for a, fn in ((4, 2), (9, 0), (14, 1), (19, 2)):
        if a <= k < a + 2: return cut_(c, t, fn, (k - a)/2, prog(k))
    u = k % 1.; ext = 1 - .5*(1 - math.cos(u*2*PI)); m = prog(k); w_ = clamp(k/24); vis = [1 - ease(seg(k, a, a + .8)) for a in (17, 9, 3.4, 12)]; ph = k*.25 + .05; wet = 1. if 8 <= k < 13 or k > 19 else 0.; cx, z = lerp(-190, -110, k/24), lerp(1.13, 1.42, ease(k/24)); sx, sy = shk(t, D0 + math.floor(k)*BT, 5, 9); V(c, t, cx + sx, lerp(-370, -300, k/24) + sy, z); hall(c, t, cx, z, .75, ph, wet, clock=(k*3) % 12); crew(c, t, 60, 1. - ease(seg(k, 1.5, 3.)), 1. - ease(seg(k, 2, 4)), vis); benchS(c, 0); lying(c, 0, 30, ext, m, t, lerp(.0, .56, w_), 1.2, 'SKINNY', True); c.restore()
def cut_(c, t, fn, u, m):
    h, lw = body_(m)
    if fn == 2:                                              # the same place, the same light: look at him
        z = lerp(1.42, 1.56, u); V(c, t, 0, -330, z); hall(c, t, 0, z, 1., .1 + .5*(m > .3), clock=None); o = .5 - .5*math.cos(u*4*PI); q_ = lambda s: (lerp(.07, .14, s) + .10*math.sin(PI*s), lerp(.32, -.10, s)); a_, b_ = q_(o), q_(1 - o); hh_ = lerp(470, 545, m); J = buff(c, 0, 60, hh_, FP(n=a_, f=(-b_[0], b_[1]), nf=(.11, 0), ff=(-.11, 0)), MB(m), True); [dumb(c, *J[k_], lerp(.55, 1.15, m)) for k_ in ('nh', 'fh')]; tag(c, J['head'][0], J['head'][1] - 78, 'SKINNY', bad=True); c.restore(); return
    if fn == 0:                                              # he eats
        z = lerp(1.6, 1.75, u); V(c, t, 40, -250, z); hall(c, t, 40, z, .5, .5); o = .5 - .5*math.cos(u*4*PI); J = buff(c, -40, 60, h, alive(P(hip=.31, lean=.16, n=(lerp(.27, .15, o), lerp(.10, -.16, o)), f=(.24, .12), nf=(.2, 0), ff=(.1, 0), head=.10 - .12*o), t), MB(m), False); tag(c, J['head'][0], J['head'][1] - 68, 'SKINNY', bad=True); box(c, -240, -132, 640, 28, rgb('#c98a4c'), 6, INK, 10); box(c, -228, -104, 616, 320, rgb('#6a4630'), 0, INK, 9); shp(c, [(70, -206), (300, -206), (262, -136), (108, -136)], rgb('#e8eefb'), 9); g = 1 - .8*u; shp(c, [(80, -206), (185, -206 - 78*g), (290, -206)], W1, 8); [(circ(c, x, -154, 24, INK), circ(c, x, -154, 18, rgb('#fff1d8')), circ(c, x, -154, 8, GOLD)) for x in (-180, -124)]; box(c, 330, -226, 48, 94, rgb('#eaf4ff'), 8, INK, 7); c.restore()
    else:                                                    # torn hands, tape
        view(c, t, 0, 0, lerp(1., 1.08, u)); vgrad(c, -1200, -800, 2400, 1600, [(0, rgb('#131b33')), (1, rgb('#2a3860'))]); cone(c, 0, -800, 700, 140, 900, (1, .93, .74), .16); g = ease(seg(u, .5, .66)); g > .05 and (ln(c, [(-1200, 30), (1200, 30)], 92, INK), ln(c, [(-1200, 30), (1200, 30)], 72, rgb('#cfd8ea')), ln(c, [(-1200, 14), (1200, 14)], 13, W1))
        for sg in (-1, 1): xs, y_ = lerp(330, 260, g), lerp(-60, 30, g); ln(c, [(sg*(xs + 60), 760), (sg*xs, y_ + 80)], 200, INK); ln(c, [(sg*(xs + 60), 760), (sg*xs, y_ + 80)], 170, WHITE); circ(c, sg*xs, y_, 160, INK); circ(c, sg*xs, y_, 145, WHITE); [ln(c, [(sg*xs - 130, y_ - 40 + 46*i), (sg*xs + 130, y_ - 62 + 46*i)], 34, rgb('#ffcf8a')) or ln(c, [(sg*xs - 130, y_ - 22 + 46*i), (sg*xs + 130, y_ - 44 + 46*i)], 5, rgb('#b98a4a')) for i in range(int(clamp(u*9, 0, 4)))]
        dust(c, 0, 20, t, D0 + 14*BT + 1.3*BT, 26, 8, (1, 1, 1, 1), 420, .7); c.restore()
# ---- 5. the same place, the same fear
ONE = b(56)
def s_stuck(c, t):
    k = (t - b(48))/BT; dn = ease(clamp(k/1.6)); up = K(k, [(8, 0.), (8.3, .05), (9.6, .16), (10.8, .55), (11.7, 1.)]); e = 1 - dn if k < 1.6 else up; a = K(k, [(2.4, 0.), (2.6, .10), (3.1, .0), (4.2, 0.), (4.5, .08), (5.0, 0.)]) if k < 8 else 0; hold = seg(k, 1.4, 2.)*(1 - seg(k, 11, 11.8)); lampf = .55 + (.35 if (k*7.3) % 1 > .2 or k > 6 else -.3)*(k > 2); cx, cy, z = K(k, [(0, -110.), (4, -20.), (8, -60.), (12, -60.)]), K(k, [(0, -300.), (4, -210.), (12, -230.)]), K(k, [(0, 1.42), (2, 1.6), (6.5, 2.2), (8.2, 2.45), (11, 1.75), (12, 1.5)]); sx, sy = shk(t, ONE, 9, 8); V(c, t, cx + sx, cy + sy, z); hall(c, t, cx, z, lampf, .98, 1., clock=11.7); benchS(c, 0)
    gh = seg(k, 3.0, 3.4)*(1 - seg(k, 5.4, 6.2)); gh > .02 and (c.push_group(), crew(c, t, 0, 1., 1.), c.pop_group_to_source(), c.paint_with_alpha(.42*gh))
    J, B = lying(c, 0, 30, e + a, .64, t, .60, 5.5*hold*(1 if k < 5.2 or k > 7.9 else .15), 'SKINNY', True, kick=.35*(1.8 < k < 5.2)); burst(c, B[0], B[1], t, ONE, (1, .92, .6, 1), 360, 18, 3, .4); c.restore(); gloom(c, .20*seg(k, 2, 5)*(1 - seg(k, 8, 9)))
# ---- 6. everything on the bar
E0 = b(60)
def s_big(c, t):
    k = (t - E0)/BT
    if 3 <= k < 5: return cut_(c, t, 2, (k - 3)/2, .86)
    if k < 8:
        u = k % 1.; ext = 1 - .5*(1 - math.cos(u*2*PI)); m = lerp(.66, 1., k/8); cx, z = lerp(-60, 0, k/8), lerp(1.30, 1.12, ease(k/8)); sx, sy = shk(t, E0 + math.floor(k)*BT, 9, 9); V(c, t, cx + sx, -300 + sy, z); hall(c, t, cx, z, .9, k*.25 + .02, 0., clock=(k*3) % 12); vis = [ease(seg(k, a, a + .7)) for a in (5.2, 4.2, 3.4, 6.)]; crew(c, t, 60, 0., 0., vis); benchS(c, 0); lying(c, 0, 30, ext, m, t, lerp(.62, 1., clamp(k/5)), 2., 'SKINNY', True); burst(c, 0, -330, t, E0 + math.floor(k)*BT, (1, .92, .6, 1), 620, 18, int(k), .3); c.restore(); return
    k -= 8                                                   # he racks it and stands up
    if k >= 2.3:
        br = seg(k, 3.0, 3.35); q_ = k - 2.3; z = lerp(1.32, 1.62, ease(q_/3.7)); sx, sy = shk(t, E0 + 11*BT, 16, 7); V(c, t, sx, lerp(-300, -400, ease(q_/3.7)) + sy, z); hall(c, t, 0, z, 1., .5); crew(c, t, 0, 0., 0., (1, 1, 1, 1)); shade(c, 0, -400, 640, (1, .93, .74), .22); f_ = ease(seg(k, 3.5, 4.2)); J = buff(c, 0, 70, 575, FP(n=(lerp(.06, .10, f_), lerp(.34, .31, f_)), f=(-lerp(.06, .10, f_), lerp(.34, .31, f_)), nf=(.13, 0), ff=(-.13, 0), head=0, hip=.46 + .004*math.sin(t*3.4)), MB(1.), True); hx, hy = J['head'][0], J['head'][1] - 84; br < 1 and tag(c, hx, hy, 'SKINNY', bad=True, rot=.10*math.sin(t*50)*seg(k, 2.5, 3.)*(br == 0), a=1 - br)
        if br > 0: r = random.Random(4); e = t - (E0 + 11*BT); e < 1.4 and [((c.save(), c.translate(hx + r.uniform(-90, 90) + r.uniform(-420, 420)*e, hy + r.uniform(-500, -80)*e + 1100*e*e), c.rotate(r.uniform(-9, 9)*e), box(c, -20, -16, 40, 32, SK, 4, INK, 5), c.restore())) for _ in range(12)]; tag(c, hx, hy, 'YOU', size=52, a=seg(k, 3.2, 3.6)); burst(c, hx, hy, t, E0 + 11*BT, W1, 520, 22, 3, .4)
        c.restore(); return
    rk = seg(k, 0, .5); up = ease(seg(k, .8, 2.2)); br = seg(k, 3.0, 3.35); sx, sy = shks(t, [(E0 + 8.5*BT, 24, 7), (E0 + 11*BT, 12, 8)]); cx, z = K(k, [(0, 0.), (2.4, 30.), (6, 40.)]), K(k, [(0, 1.12), (2.4, 1.22), (6, 1.42)]); V(c, t, cx + sx, K(k, [(0, -300.), (6, -330.)]) + sy, z); hall(c, t, cx, z, 1., .5); crew(c, t, 130, 0., 0., (1, 1, 1, 1)); benchS(c, 0); h, lw = body_(1.)
    if k < .8: lying(c, 0, 30, 1., 1., t, 1., 0., None, bar=rk < 1); rk >= 1 and (plates(c, -170, -348, 1., True), plates(c, -170, -348, 1.))
    else: plates(c, -170, -348, 1., True); p = blend(P(hip=.31, lean=-.9, n=(.16, .24), f=(.1, .26), nf=(.24, 0), ff=(.18, 0), head=.4), P(STAND, head=-.04, n=(.07, .33), f=(-.03, .33)), up); shadow(c, 90, 40, h, .4*up); J = buff(c, lerp(78, 96, up), 40, h, alive(p, t), MB(1.), False); plates(c, -170, -348, 1.); hx, hy = J['head'][0], J['head'][1] - 74; br < 1 and tag(c, hx, hy, 'SKINNY', bad=True, rot=.10*math.sin(t*50)*seg(k, 2.5, 3.)*(br == 0), a=1 - br)
    if br > 0: r = random.Random(4); e = t - (E0 + 11*BT); [((c.save(), c.translate(hx + r.uniform(-90, 90) + r.uniform(-420, 420)*e, hy + r.uniform(-500, -80)*e + 1100*e*e), c.rotate(r.uniform(-9, 9)*e), box(c, -20, -16, 40, 32, SK, 4, INK, 5), c.restore())) for _ in range(12)] if e < 1.4 else None; tag(c, hx, hy, 'YOU', a=seg(k, 3.2, 3.6)); burst(c, hx, hy, t, E0 + 11*BT, W1, 420, 20, 3, .4)
    c.restore()
# ---- 7. somebody new under the bar
def s_help(c, t):
    k = (t - b(74))/BT; X = K(k, [(0, 1250.), (5.0, 1250.), (7.6, -230.)], lin) if False else K(k, [(2.2, 1150.), (6.2, -170., lin)]); gr = ease(seg(k, 6.2, 7.0)); lf = ease(seg(k, 7.2, 8.0)); dnp = seg(k, 6.0, 7.4); push = K(k, [(9.6, 0.), (10.6, 0.), (12.2, 1.)]); hand = ease(seg(k, 8.8, 9.4)); cx, z = K(k, [(0, 30.), (2.2, 60.), (6, 0.), (9, -90.), (12, -80.), (16, -60.)]), K(k, [(0, 1.9), (1.4, 1.62), (3.4, 1.16), (7, 1.32), (9.4, 1.62), (16, 1.34)]); sx, sy = shk(t, b(74 + 7.2), 12, 8); V(c, t, cx + sx, K(k, [(0, -220.), (3, -310.), (16, -300.)]) + sy, z); hall(c, t, cx, z, .95, .62)
    crew(c, t, 0, 1 - dnp, 1 - ease(seg(k, 4.6, 6.2)), (1, 1, 1, 1)); h, lw = 552., .09; walk = 2.2 < k < 6.2; behind = P(STAND, n=(lerp(.07, .20, gr), lerp(.33, .05, gr)), f=(-.03, .33), lean=.20*gr*(1 - lf) + .06*lf, head=.25*gr); e = .05 + .07*max(0, math.sin(t*6.5)) if k < 7.2 else lerp(.05, 1., lf) if k < 9.4 else lerp(1., .06, ease(seg(k, 9.4, 10.4))) if k < 10.4 else lerp(.06, 1., ease(seg(k, 10.6, 12.2))) if k < 12.8 else 1 - .47*(1 - math.cos((k - 12.8)*2*PI/1.6))
    benchS(c, 0); face_ = -1 if walk else 1; Xs = X if k < 6.4 else -262.
    def spotter():
        shadow(c, Xs, 10, h, .4); J = buff(c, Xs, 10, h, alive(P(gait(-X, h), head=.05) if walk else behind, t), MB(1.), False, face_); tag(c, J['head'][0], J['head'][1] - 74, 'YOU'); return J
    k > 2.2 and k < 6.2 and spotter()
    if k >= 6.2:
        hK, lwK = body_(0.); s_ = spotter_pose(c, t, Xs, h, lw, e, k)
    lying(c, 0, 30, e, 0., t, 0., 3.2 if k < 7.2 else 1.2*(k > 10.4), 'SKINNY' if k < 13.2 else 'YOU', k < 13.2, rgb('#ffcb3d'), kick=1. if k < 7.2 else 0., lcol=rgb('#ffe6a0')); burst(c, -20, -330, t, b(74 + 13.2), (1, .92, .6, 1), 420, 20, 4, .4); c.restore()
def spotter_pose(c, t, x, h, lw, e, k):
    """he stands at the head of the bench; one hand takes the whole bar"""
    hK, lwK = body_(0.); w = lwK*hK; by = lerp(w*.62 + 15, .352*hK, e); bx = 78 - .27*hK + lerp(.055*hK, .010*hK, e); Y = 30 - (124 + w*.62) - by; one_ = ease(seg(k, 6.2, 7.0))*(1 - ease(seg(k, 8.8, 9.6))); lean = lerp(.10, .34, clamp((-Y < 260)*1.*one_)) if False else .10 + .26*one_*(1 - e); s0 = (x + math.sin(lean)*.27*h, 10 - .46*h - math.cos(lean)*.27*h); n = ((bx - s0[0])/h, (Y - s0[1])/h); rest = (.20, .20); n = (lerp(rest[0], n[0], one_), lerp(rest[1], n[1], one_)); shadow(c, x, 10, h, .4); J = buff(c, x, 10, h, alive(P(STAND, lean=lean, n=n, f=(.18, .22) if one_ < .1 else (-.04, .32), head=.30), t), MB(1.), False); tag(c, J['head'][0], J['head'][1] - 74, 'YOU'); return J
SH = [(-1, s_hook), (b(9), s_phone), (b(18), s_back), (D0, s_year), (b(48), s_stuck), (E0, s_big), (b(74), s_help)]
draw = timed(shots(SH)); ED.HITS = []; ED.BEAT = BT; ED.DROP = D0; ED.END = b(48); ED.SPEED = lambda t: 0.
if __name__ == "__main__":
    m = sys.argv[1]
    if m == 'pv':
        T = [b(float(x)) for x in sys.argv[2].split(',')]; n = int(sys.argv[3]) if len(sys.argv) > 3 else 4; w = 1920//n; ims = []
        for t in T: im = cv2.resize(s2.frame(draw, t), (w, w*9//16), interpolation=cv2.INTER_AREA); cv2.putText(im, f'{t/BT:.1f}', (5, 18), 0, .55, (0, 255, 255), 2); ims.append(im)
        while len(ims) % n: ims.append(np.zeros_like(ims[0]))
        cv2.imwrite('/tmp/pv.jpg', np.vstack([np.hstack(ims[i:i + n]) for i in range(0, len(ims), n)]), [1, 88])
    if m == 'go': render(draw, DUR, '/home/claude/neon2/out3/G_v.mp4'); print('video ok')
