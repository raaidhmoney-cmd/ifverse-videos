"""HE CLEANED THE FLOOR. THEN HE TOOK THE STAGE. 16:9, 48 s, no subtitles. Every insult is an iron plate: he carries them, then he lifts them. EMPIRE."""
from props import *
import s2
sideP = lambda **k: P(STAND, **k)
SITD = P(hip=.075, lean=.42, n=(.24, .16), f=(.20, .18), nf=(.27, .0), ff=(.33, .0), head=.55)
PUSH = lambda u: P(hip=lerp(.115, .20, u), lean=lerp(1.50, 1.22, u), n=(lerp(.10, .14, u), lerp(.10, .30, u)), f=(lerp(.06, .10, u), lerp(.10, .30, u)), nf=(-.45, .02), ff=(-.44, .02), head=-.55)
def lampx(t, t0, k): return tuple(k if t >= t0 + .5*BT*i else None for i in range(3))
def smack(c, x, y, t, t0, col=CREAM, R=330): burst(c, x, y, t, t0, col, R, 18, 3, .36)
# ----- 1. the bar nobody can move, and a man with a mop
F1 = b(2.6)
def walkin(c, t, q0, x0=-1180., x1=-330., v=330.):
    X = min(x1, x0 + v*max(0, t - q0)); mv = X < x1; p = P(gait(X, Hm, lean=.05), n=(.16, .10)) if mv else P(STAND, n=(.16, .10), head=.05); J = you(c, X, p, t, 1, 26, metal=False, num=None); mop(c, J['nh'][0] + 4, J['nh'][1] - 110, .10, 300); return X, J
def s_hook(c, t):
    sx, sy = shks(t, [(F1, 30, 6)]); q = t; cx = K(t, [(0, 0.), (F1, 10.), (b(5), -190.), (b(8), -120.)]); z = K(t, [(0, 1.30), (F1, 1.14), (b(4.4), .92), (b(8), 1.22)]); view(c, t, cx + sx, K(t, [(0, -290.), (F1, -310.), (b(4.2), -490.), (b(5.6), -470.), (b(8), -300.)]) + sy, z); L = seg(t, F1 + .5, F1 + 1.); stage(c, t, cx, z, lampx(t, F1 + .15, 'r'), laugh=L)
    if t < F1: u = .16*seg(t, 0, b(1.4)) + .10*math.sin(t*9)*seg(t, 0, .3); lifter(c, 0, max(0, u), WORDS, t, CHC, 'CHAMP', 500, 3.2, lcol=rgb('#ffd0b0'), foot=.17)
    else:
        barbell(c, 0, -PH/2 + 2, WORDS, 0, 0); f_ = eout(seg(t, F1, F1 + .30)); up = ease(seg(t, b(4.2), b(5.4))); X = lerp(0, 235, f_) + 330*ease(seg(t, b(4.8), b(7))); big(c, X, blend(blend(P(STAND, lean=-.3), P(SITD, lean=-.35, n=(-.12, .26), f=(-.16, .26), head=-.1), f_), P(gait(X, 520), head=.5), up), t, CHC, 'CHAMP', -1 if up < .5 else 1, 30)
    if t > b(3.4):
        X, J = walkin(c, t, b(3.4), -1080., -395., 520.); g = ease(seg(t, b(6.5), b(7.2)))
    dust(c, -450, 0, t, F1, 12, 3, (.8, .75, .7, 1), 130); dust(c, 450, 0, t, F1, 12, 4, (.8, .75, .7, 1), 130); c.restore(); flash(c, t, 0., .25, .12)
# ----- 2. what they threw at him
I1, I2, I3, I4 = b(9.7), b(12.2), b(14.7), b(17.7); HT = .36
def lurch(t): return sum(.42*math.exp(-(t - x)*5.5)*math.cos((t - x)*7) for x in (I1, I2, I3, I4) if x <= t < x + 1.2)
def s_insult(c, t):
    n = sum(t >= x for x in (I1, I2, I3)); k = 0 if t < b(11) else 1 if t < b(13.5) else 2; q0 = (b(8), b(11), b(13.5))[k]; hit = (I1, I2, I3)[k]; sx, sy = shks(t, [(I1, 26, 7), (I2, 26, 7), (I3, 28, 7)]); X = (-250., -120., 60.)[k] + 26*(t - q0); cx = X + (190., 170., 150.)[k] + sx; z = lerp((1.22, 1.32, 1.42)[k], (1.32, 1.44, 1.56)[k], ease((t - q0)/1.2)); cy = -270 + sy
    view(c, t, cx, cy, z); gym(c, 'day', t, cx, z, 1.); who = (('CHAMP', CHC), ('RICH', RICHC), ('COACH', COC))[k]; Y = X + 520; th = ease(seg(t, hit - HT - .22, hit - HT)) - .6*ease(seg(t, hit - HT + .05, hit + .1)); la = seg(t, hit + .1, hit + .4)
    big(c, Y, P(STAND, lean=.05 + .20*th - .22*la, n=(lerp(.06, .33, th), lerp(.32, -.05, th)), f=(-.02, .30) if la < .1 else (.10, .16), head=-.10 - .35*la + .10*la*math.sin(t*24)), t, who[1], who[0], -1)
    k == 1 and [(box(c, Y - 250 + 40*i + (t - hit)*0, -14 - abs(math.sin((t*5 + i)*2))*26*(1 - la), 34, 14, GOLD, 5, INK, 4)) for i in range(4)]
    k == 0 and big(c, Y + 210, P(STAND, lean=-.18*la, f=(.10, .16), head=-.3*la + .1*math.sin(t*22 + 2)*la), t, rgb('#7bc48a'), None, -1); k == 2 and box(c, Y - 12, -372, 34, 22, GOLD, 6, INK, 5)
    p = P(gait(X*1.8 + 14*math.sin(t*9), Hm), lean=.16 + .11*n + lurch(t), n=(.18 + .06*math.sin(t*9), .16), f=(.14 + .06*math.sin(t*9), .24), head=.12 + .08*n); J = you(c, X, p, t, 1, 26, metal=False, num=None); mop(c, J['nh'][0] + 2, J['nh'][1] - 100, -.22 + .1*math.sin(t*9), 300); load(c, J, WORDS[:n]); fly(c, t, hit - HT, HT, WORDS[k], Y - 70, -430, X - 40 - 40*k, -250); smack(c, X - 60, -250, t, hit); c.restore()
def street(c, t, cx, z, door=0.):
    x0, x1 = cx - W/2/z - 200, cx + W/2/z + 200; vgrad(c, x0, -1900, x1 - x0, 1900, [(0, rgb('#0a1024')), (1, rgb('#26325a'))]); [box(c, 230*i + 115*(j % 2), -110*j - 100, 216, 96, (1, 1, 1, .03), 5) for j in range(16) for i in range(int(x0//230) - 1, int(x1//230) + 2) if (i*7 + j*5) % 4 == 0]
    for X in (-760, 820): box(c, X, -900, 230, 260, rgb('#ffdf9a') if X > 0 else rgb('#1a2345'), 6, INK, 11); ln(c, [(X + 115, -900), (X + 115, -640)], 10, INK)
    box(c, 90, -620, 330, 622, rgb('#0d1226'), 6, INK, 12); o = 1 - door; o > .02 and (box(c, 102, -608, 306, 606, (1, .85, .55, 1)), shade(c, 250, -260, 620, (1, .8, .5), .5*o)); w_ = max(16, 306*(door*.93 + .07)); box(c, 408 - w_, -608, w_, 606, rgb('#7b4a2c'), 4, INK, 9); door > .6 and (box(c, 408 - w_ + 40, -470, w_ - 80, 120, rgb('#fff3d8'), 5, INK, 7), text(c, 'RENT', 408 - w_/2, -380, 92, INK, font="Anton", sp=5, out=0), circ(c, 408 - w_ + 34, -290, 13, GOLD))
    vgrad(c, x0, 0, x1 - x0, 1300, [(0, rgb('#39456e')), (.3, rgb('#232c4c')), (1, rgb('#0b0f20'))]); ln(c, [(x0, 0), (x1, 0)], 9, INK); o > .02 and poly(c, [(100, 4), (410, 4), (330, 300), (-60, 300)], (1, .85, .5, .25*o))
def s_out(c, t):
    q = t - b(16); sh = b(18.4); door = ease(seg(t, sh - .12, sh)); sx, sy = shks(t, [(I4, 30, 6), (sh, 14, 8)]); X = K(t, [(b(16), 20.), (I4, -120.), (b(18.4), -170.), (b(20), -330., lin)]); cx, z = K(t, [(b(16), 90.), (b(18.4), 40.), (b(20), -190.)]) + sx, K(t, [(b(16), 1.35), (b(18.4), 1.3), (b(20), 1.1)]); view(c, t, cx, -300 + sy, z); street(c, t, cx, z, door)
    if door < .9: th = ease(seg(t, I4 - HT - .2, I4 - HT)); big(c, 268, P(STAND, lean=.22*th, n=(lerp(.1, .34, th), lerp(.2, -.02, th)), head=-.1), t, LANC, 'LANDLORD', -1, 0, 500)
    n = 3 + (t >= I4); bg = seg(t, b(16.2), b(17)); box(c, lerp(200, -330, bg), -70 - 260*math.sin(PI*bg), 150, 96, rgb('#8a6a4a'), 16, INK, 9); walk = t > b(18.6); p = P(gait(-X*1.5, Hm), lean=.52 + (lurch(t) if t >= I4 else 0), head=.35, n=(.16, .28), f=(.10, .30)); J = you(c, X, p, t, -1, 26, metal=False, num=None); J['d'] = -1; load(c, J, WORDS[:n]); fly(c, t, I4 - HT, HT, 'NOBODY', 200, -420, X + 60, -250); smack(c, X + 60, -250, t, I4); c.restore(); rain(c, t, .42, 150)
# ----- 3. the first night
G1, G2 = b(25.3), b(30.3)
def s_first(c, t):
    if t < b(23):
        q = t - b(20); dr = b(22.1); X = K(t, [(b(20), -900.), (b(21.8), -330., lin), (b(23), -300.)]); sx, sy = shk(t, dr, 26, 6); cx, z = K(t, [(b(20), -420.), (b(23), -90.)]) + sx, K(t, [(b(20), .98), (b(23), 1.18)]); view(c, t, cx, -330 + sy, z); gym(c, 'night', t, cx, z, 0., clock=11.5); barbell(c, 90, -PH/2, [], 0); on = t < dr; p = P(gait(X, Hm), lean=.60, head=.4, n=(.12, .3), f=(.08, .3)); p = blend(p, P(STAND, head=-.05), ease(seg(t, dr, dr + .3))); J = you(c, X, p, t, 1, 26, metal=False, num=None); on and load(c, J, WORDS)
        if not on: [plate(c, X - 120 - 92*i, -PH/2*.8 + 6, w_, .05*(i % 2) - .02, .8) for i, w_ in enumerate(WORDS)]; dust(c, X - 200, 0, t, dr, 14, 2, (.7, .75, .9, 1), 150)
        c.restore(); return
    sx, sy = shks(t, [(G1, 26, 6), (G2, 10, 7)]); fall = seg(t, G1, G1 + .28); up = ease(seg(t, b(28.2), b(29.2))); cx, cy, z = K(t, [(b(23), 0.), (G1, 0.), (b(27), 20.), (b(28.6), 0.), (b(29.6), 200.), (b(32), 215.)]) + sx, K(t, [(b(23), -270.), (b(27), -230.), (b(28.6), -210.), (b(29.6), -110.), (b(32), -110.)]) + sy, K(t, [(b(23), 1.25), (G1, 1.6), (b(27), 1.35), (b(28.6), 1.55), (b(29.6), 2.7), (b(32), 3.1)]); view(c, t, cx, cy, z); gym(c, 'night', t, cx, z, 0., clock=11.8 if t < b(27) else 2.)
    if t < G1: lifter(c, 0, .10*max(0, math.sin((t - b(23.6))*5))*(t > b(23.6))*.35, ['WEAK'], t, shake=4.*seg(t, b(23.4), b(24.4)), flex=0.)
    elif t < b(29): barbell(c, 0, -PH/2, ['WEAK']); p = blend(P(STAND, lean=-.4, n=(.2, -.2), f=(.1, -.2)), P(hip=.075, lean=-1.5, n=(-.20, -.12), f=(-.1, .12), nf=(.42, .02), ff=(.36, .10), head=-.05), ein(fall)); p = blend(p, SITD, up); you(c, -20, p, t, 1, 60, metal=False, num=None); dust(c, -120, 60, t, G1 + .2, 12, 5, (.7, .75, .9, 1), 120)
    else: r = eout(seg(t, G2, G2 + .22)); lifter(c, 0, .17*r, ['WEAK'], t, shake=3.4*seg(t, b(29), b(29.8)), flex=0.); r > 0 and [(shade(c, sg*272, 4, 90, (1, .85, .4), .7*r)) for sg in (1,)]; dust(c, 272, 0, t, G2, 8, 6, (.9, .85, .7, 1), 50)
    c.restore()
# ----- 4. the year
def s_train(c, t):
    k = min(9, int((t - b(32))/(2*BT) + 1e-6)); q0 = b(32 + 2*k); q = (t - q0)/BT; e = t - q0; sx, sy = shk(t, q0 + BT, 14, 8)
    def G(m, cx, cy, z, z1=None, lamp=0., **kw): zz = lerp(z, z1 or z*1.07, q/2); view(c, t, cx + sx, cy + sy, zz); gym(c, m, t, cx, zz, lamp, **kw)
    if k == 0: G('night', 0, -330, 1.12); u = 3*back(seg(q, .1, .9)) if q < 1.5 else 3*(1 - ein(seg(q, 1.5, 1.95))); lifter(c, 0, clamp(u, 0, 3), ['WEAK'], t, shake=1.4)
    elif k == 1:
        X = 900*e; view(c, t, X + 60, -310, 1.15); street(c, t, X + 60, 1.15, 1.) if False else road(c, 'night', X + 60, -310, 1.15); p = P(gait(X, Hm, True), n=(.10, .30), f=(-.10, .30), lean=.30); J = you(c, X, p, t, 1, 30, metal=False, num=None); [bucket(c, J[h_][0], J[h_][1] + 104, .8) for h_ in ('fh', 'nh')]; hitg = p['nf'][1] < .02; hitg and dust(c, J['nf'][0], 40, t, t - .05, 7, int(t*8), (.6, .75, 1, 1), 60); c.restore(); rain(c, t, .5, 170); spd(c, t, .16); return
    elif k == 2: G('rise', -40, -170, 1.55); u = .5 - .5*math.cos(q*PI*2); J = you(c, 60, PUSH(u), t, 1, 40, metal=False, num=None); plate(c, 108, lerp(-62, -116, u), 'POOR', PI/2 - .07 - .26*u, .74)
    elif k == 3:
        fl = 1.1; G('night', 0, -300, 1.2)
        if q < fl: lifter(c, 0, 2*back(seg(q, 0, .5)), ['WEAK', 'POOR'], t, shake=5, dip=.20*ease(seg(q, .5, 1.1)))
        else: v = ein(seg(q, fl, fl + .4)); barbell(c, 0, -lerp(250, PH/2, v), ['WEAK', 'POOR'], 20*(1 - v), .10*(1 - v)); you(c, -30, blend(P(KNEE, lean=-.2), P(hip=.075, lean=-1.5, n=(-.20, -.12), f=(-.1, .12), nf=(.42, .02), ff=(.36, .10), head=-.05), v), t, 1, 70, metal=False, num=None); dust(c, 0, 20, t, q0 + 1.5*BT, 14, 7, (.8, .8, .9, 1), 170)
    elif k == 4:                                             # torn hands, tape, again
        view(c, t, 0, 0, 1.); vgrad(c, -1200, -800, 2400, 1600, [(0, rgb('#18223f')), (1, rgb('#2f3f6c'))]); cone(c, 0, -800, 700, 120, 900, (.7, .8, 1), .12); g = ease(seg(q, 1.05, 1.35)); xs = lerp(330, 250, g)
        L = [(-1100, 60 - 0), (1100, 60)]; g > .1 and (ln(c, [(-1100, 40), (1100, 40)], 96, INK), ln(c, [(-1100, 40), (1100, 40)], 74, rgb('#cfd8ea')), ln(c, [(-1100, 22), (1100, 22)], 14, W1))
        for sg in (-1, 1):
            y_ = lerp(-60, 40, g); ln(c, [(sg*(xs + 60), 760), (sg*xs, y_ + 80)], 190, INK); ln(c, [(sg*(xs + 60), 760), (sg*xs, y_ + 80)], 160, WHITE); circ(c, sg*xs, y_, 158, INK); circ(c, sg*xs, y_, 143, WHITE); nt = int(clamp(q*4.2, 0, 4)); [ln(c, [(sg*xs - 128, y_ - 40 + 46*i), (sg*xs + 128, y_ - 62 + 46*i)], 34, rgb('#ffcf8a')) or ln(c, [(sg*xs - 128, y_ - 22 + 46*i), (sg*xs + 128, y_ - 44 + 46*i)], 5, rgb('#b98a4a')) for i in range(nt)]
        dust(c, 0, 20, t, q0 + 1.3*BT, 26, 8, (1, 1, 1, 1), 420, .7)
    elif k == 5:
        G('day', 60, -290, 1.25, lamp=1.); X = -330 + 330*e; big(c, 520, P(STAND, n=(.10, .14), f=(.12, .16), head=-.1), t, CHC, 'CHAMP', -1); l_ = .5 - .5*math.cos(q*PI*2); p = P(gait(X, Hm), hip=.44 - .20*l_, nf=(.24, 0), ff=(-.24, .03), n=(.20 + .1*l_, .10), f=(.16 + .1*l_, .18), lean=.14); J = you(c, X, p, t, 1, 40, metal=False, num=None); mop(c, J['nh'][0], J['nh'][1] - 90, -.35 - .2*l_, 290); load(c, J, ['LOSER'], s=.6)
    elif k == 6:                                             # pull ups across moon and sun
        m = 'night' if q < 1 else 'rise'; G(m, -730, -720, 1.25); u = .5 - .5*math.cos(q*PI*2); Yb = -960; ln(c, [(-1010, Yb), (-450, Yb)], 26, INK); ln(c, [(-1010, Yb), (-450, Yb)], 14, rgb('#cfd8ea')); hy = lerp(-560, -650, u); p = P(hip=0, lean=0, n=(.17, 0), f=(-.17, 0), nf=(.05, -.42), ff=(-.05, -.38)); p['ab'] = 1; p['kb'] = -1; s0 = .27*Hm; p['n'] = (.17, (Yb - (hy - s0))/Hm); p['f'] = (-.17, (Yb - (hy - s0))/Hm); man(c, -730, hy, Hm, p, 1); [(circ(c, -730 + sg*.17*Hm, Yb, 19, INK), circ(c, -730 + sg*.17*Hm, Yb, 13, WHITE)) for sg in (-1, 1)]
    elif k == 7:                                             # asleep on the floor. 4:00
        cx, z = K(t, [(q0, -240.), (q0 + 1.9*BT, -130.)]), K(t, [(q0, 1.5), (q0 + 1.9*BT, 1.25)]); view(c, t, cx, lerp(-560, -400, ease(q/1.6)), z); gym(c, 'night', t, cx, z, 0., clock=4.); r_ = ease(seg(q, .95, 1.35)); box(c, -330, -4, 460, 26, rgb('#6fd39a'), 8, INK, 8); you(c, -120, blend(P(LYING, n=(.2, -.05)), P(SITD, lean=.1, head=-.1), r_), t, 1, 0, metal=False, num=None); q > .95 and [ln(c, [(-230 + 118*math.cos(a), -790 + 118*math.sin(a)), (-230 + 150*math.cos(a), -790 + 150*math.sin(a))], 10, GOLD) for a in np.arange(-2.4, -.6, .3)]
    elif k == 8: G('night', 0, -280, 1.15); lifter(c, 0, 1.02*ease(seg(q, .1, 1.5)), WORDS[:3], t, shake=4)
    else: G('rise', 0, -340, 1.05); u = K(q, [(0, 1.), (.5, 2.), (.9, 2.), (1.25, 3.)]); lifter(c, 0, u, WORDS[:3], t, shake=1.6*(q < 1.3)); burst(c, 0, -455, t, q0 + 1.2*BT, GOLD, 620, 22, 5, .4)
    c.restore(); flash(c, t, q0, .16, .07)
# ----- 5. in front of everybody
SL = b(55.4)
def s_slip(c, t):
    sx, sy = shk(t, SL + .1, 40, 5); f_ = seg(t, SL, SL + .30); cx, z = K(t, [(b(52), 0.), (SL, 0.), (b(60), -20.)]) + sx, K(t, [(b(52), .95), (SL, 1.25), (b(57), 1.0), (b(60), 1.5)]); view(c, t, cx, K(t, [(b(52), -390.), (SL, -330.), (b(57), -360.), (b(60), -190.)]) + sy, z); dn = ease(seg(t, b(57.6), b(59))); stage(c, t, cx, z, lampx(t, SL + .5, 'r'), laugh=seg(t, SL + .4, SL + .8), spot=1 - .5*dn)
    big(c, 560, P(STAND, lean=-.2*seg(t, SL + .3, SL + .7), f=(.10, .16), n=(.30, -.02) if t > SL + .4 else (.05, .3), head=-.3*seg(t, SL + .3, SL + .7) + .1*math.sin(t*24)*(t > SL + .5)), t, CHC, 'CHAMP', -1, 20)
    if t < SL: lifter(c, 0, K(t, [(b(52), .3), (b(52.8), 1.), (b(53.6), 2.), (b(54.4), 2.), (SL, 2.75)]), WORDS[:3], t, shake=2.5 + 5*seg(t, b(54.4), SL), rot=.10*ease(seg(t, b(54.6), SL)))
    else: v = ein(f_); barbell(c, 60*v, -lerp(430, PH/2, v), WORDS[:3], 20*(1 - v), .30*(1 - v)); p = blend(P(STAND, lean=-.3, n=(.2, -.3)), P(KNEE, lean=.75, head=.55, n=(.16, .30), f=(.08, .30)), ease(seg(t, SL, SL + .5))); you(c, -60, p, t, 1, 70, metal=False, num=None); dust(c, -330, 10, t, SL + .28, 14, 3, (.85, .8, .75, 1), 170); dust(c, 400, 10, t, SL + .28, 14, 4, (.85, .8, .75, 1), 170)
    c.restore(); gloom(c, .42*dn)
# ----- 6. he wants to stop. then he sees the floor
def marks(c, a, x=0): [(c.save(), c.translate(x + sg*70, 74), c.scale(1, .36), circ(c, 0, 0, 50, (.36, .22, .10, 1)), circ(c, sg*22, 0, 50, (.36, .22, .10, 1)), shade(c, 8*sg, 0, 74, (1, .84, .45), .95*a), c.restore()) for sg in (-1, 1)]
def s_low(c, t):
    if t < b(65):
        X = K(t, [(b(60), -560.), (b(63), -560.), (b(65), -170., lin)]); st_ = ease(seg(t, b(62), b(63))); cx, z = K(t, [(b(60), -500.), (b(62.6), -470.), (b(65), -90.)]), K(t, [(b(60), 1.5), (b(65), 1.25)]); view(c, t, cx, -270, z); gym(c, 'night', t, cx, z, 0., rainy=True, clock=12.); marks(c, .25); barbell(c, 0, -PH/2, WORDS[:3]); plate(c, -760, -PH/2*.9, 'NOBODY', -.12, .92); p = blend(P(SITD, lean=-.05, head=.75, n=(.22, .06), f=(.18, .10)), P(gait(X, Hm), lean=.22, head=.55), st_); you(c, X, p, t, 1, 24, metal=False, num=None); c.restore(); return
    # close: two marks worn into the wood
    q = t - b(65); s_ = eout(seg(t, b(67.4), b(67.8))); s2_ = eout(seg(t, b(68.2), b(68.6))); sx, sy = shks(t, [(b(67.8), 9, 8), (b(68.6), 14, 8)]); g = ease(seg(t, b(68.8), b(70))); view(c, t, lerp(20, 0, ease(q/1.5)) + sx, lerp(-10, -190, g) + sy, lerp(lerp(2.6, 3.0, ease(q/1.6)), 1.5, g)); gym(c, 'night', t, 0, 2., 0., rainy=True); marks(c, ease(seg(t, b(65.3), b(66.4))))
    if s2_ > .98: lifter(c, 0, 0, WORDS, t, shake=2.2*g, flex=0., y=66, foot=.16)
    else: barbell(c, 0, -PH/2, WORDS[:3]); [(ln(c, [(sg*70 - 30, lerp(-460, 60, v)), (sg*70 - 24, lerp(-460, 60, v) - 240)], 34, INK), ln(c, [(sg*70 - 30, lerp(-460, 60, v)), (sg*70 - 24, lerp(-460, 60, v) - 240)], 25, WHITE), ln(c, [(sg*70 - 30, lerp(-460, 62, v)), (sg*70 + 22, lerp(-460, 62, v))], 34, INK), ln(c, [(sg*70 - 30, lerp(-460, 62, v)), (sg*70 + 22, lerp(-460, 62, v))], 25, WHITE)) for sg, v in ((-1, s_), (1, s2_)) if v > 0]; [dust(c, sg*70, 74, t, x, 8, 3, (1, .85, .5, 1), 46) for sg, x in ((-1, b(67.75)), (1, b(68.55)))]
    c.restore()
# ----- 7. the same stage, the same bar
UPT = b(90); KN = b(84)
def s_final(c, t):
    if t < b(74):                                            # the mop goes down
        dr = b(72.2); sx, sy = shk(t, dr + .3, 12, 8); cx, z = K(t, [(b(70), -330.), (b(74), -60.)]) + sx, K(t, [(b(70), 1.0), (b(74), 1.34)]); view(c, t, cx, -330 + sy, z); stage(c, t, cx, z, laugh=1.); barbell(c, 0, -PH/2 + 2, WORDS); 
        X = K(t, [(b(70), -900.), (dr, -420., lin), (b(74), -300.)]); p = P(gait(X, Hm, lean=.06), n=(.16, .10)); J = you(c, X, p, t, 1, 70, metal=False, num=None); a = ein(seg(t, dr, dr + .32))
        if t < dr: mop(c, J['nh'][0] + 4, J['nh'][1] - 110, .10, 300)
        else: mop(c, -480 - 130*a, lerp(-330, 40, a), lerp(.1, 1.52, a), 300)
        c.restore(); return
    if t < b(78):                                            # along the words, then the hands
        q = (t - b(74))/BT; X = K(t, [(b(74), -660.), (b(77), -110.), (b(78), 0.)]); z = K(t, [(b(74), 2.7), (b(77), 2.5), (b(78), 1.5)]); view(c, t, X, K(t, [(b(74), -150.), (b(77), -170.), (b(78), -270.)]), z); stage(c, t, X, z, laugh=1 - seg(t, b(75), b(77)), spot=1.); lifter(c, 0, 0, WORDS, t, shake=.8 + 2*seg(t, b(77), b(78)), flex=0., y=0); burst(c, -86, -136, t, b(77.2), (1, 1, 1, .8), 150, 14, 2, .5); dust(c, -86, -136, t, b(77.2), 14, 3, W1, 90); c.restore(); gloom(c, .16); return
    up = K(t, [(b(78), 0.), (b(79), .10), (b(80.4), .55), (b(81.4), 1.), (b(82), 1.), (b(82.8), 2.), (b(88.6), 2.), (b(89.3), 1.92), (UPT, 3., back)]); dip = K(t, [(b(82.4), 0.), (b(82.8), .10), (b(83.2), .04), (KN, .04), (b(84.7), .235), (b(86), .235), (b(88), .0), (b(88.9), .0), (b(89.3), .07), (UPT, 0.)]); won = t >= UPT; dn = b(95.2)
    sx, sy = shks(t, [(b(82.8), 16, 7), (b(84.7), 20, 6), (UPT, 34, 5), (dn + .3, 40, 5)]); cx, z = K(t, [(b(78), 0.), (UPT, 0.)]) + sx, K(t, [(b(78), 1.18), (b(81.4), 1.32), (b(82.8), 1.22), (b(86), 1.55), (b(89), 1.62), (b(90.4), 1.02), (b(92.5), .84), (b(98), .98)]); sh_ = K(t, [(b(78), 3.), (b(81), 6.), (b(82), 2.), (KN, 3.), (b(85), 7.), (b(88), 5.), (b(89), 6.), (UPT, 3.), (b(91), 1.)]); view(c, t, cx, K(t, [(b(78), -280.), (b(82.8), -330.), (b(86), -240.), (b(89), -290.), (b(90.4), -420.), (b(98), -390.)]) + sy, z); st_ = .0 if t < b(86) else .28*seg(t, b(86), b(89.5)) + .72*eout(seg(t, UPT, UPT + .5)); stage(c, t, cx, z, lampx(t, UPT + .35, 'w'), laugh=.6*(1 - seg(t, b(78), b(80.5))), stand=st_, lit=eout(seg(t, UPT, UPT + .3)))
    big(c, 700, P(STAND, lean=-.05 if t < UPT + .8 else .04, n=(.05, .3) if t < b(92) else (.16 + .06*math.sin(t*15), .02), f=(.04, .3) if t < b(92) else (.18 - .06*math.sin(t*15), .02), head=-.12), t, CHC, None if b(79) < t < UPT + .1 else 'CHAMP', -1, 20); gd = eout(seg(t, UPT + .05, UPT + .45))
    if t < dn: lifter(c, 0, up, WORDS, t, shake=sh_, dip=dip, gold=gd, rot=.03*math.sin(t*5)*(KN < t < UPT))
    else: v = ein(seg(t, dn, dn + .32)); barbell(c, 0, -lerp(455, PH/2, v), WORDS, 0, gold=1.); you(c, 0, P(CHEER, head=-.3), t, 1, 60, metal=False, num=None); dust(c, -440, 4, t, dn + .3, 18, 3, (1, .9, .7, 1), 210); dust(c, 440, 4, t, dn + .3, 18, 4, (1, .9, .7, 1), 210)
    if won:                                                  # the words fall off the iron
        for i, w_ in enumerate(WORDS):
            for sg in (-1, 1):
                r = random.Random(i*7 + sg); e = t - UPT - .04*i
                if 0 < e < 1.5: [text(c, ch, sg*(272 + 86*i) + (j - 2)*8 + r.uniform(-160, 160)*e, -430 + 34*(j - 2) + (r.uniform(-420, -60)*e + 900*e*e), 62, CREAM, font="Anton", out=.08, rot=r.uniform(-7, 7)*e, a=clamp((1.5 - e)*2.5)) for j, ch in enumerate(w_)]
    burst(c, 0, -455, t, UPT, W1, 1100, 34, 5, .5); c.restore(); won and conf(c, t, UPT); flash(c, t, UPT, .6, .14)
def conf(c, t, t0): r = random.Random(5); [(c.save(), c.translate(r.uniform(0, W) + 40*math.sin(t*3 + i), (r.uniform(-1100, 0) + (t - t0)*r.uniform(420, 700))), c.rotate(t*r.uniform(-6, 6)), box(c, -9, -5, 18, 10 + 6*math.sin(t*9 + i), CP[i % 8]), c.restore()) for i in range(110)]
# ----- 8. he leaves the light on
def s_light(c, t):
    st_, go = b(100), b(101.6); X = K(t, [(b(98), 60.), (st_, -470., lin), (go, -470.), (b(104.5), -1300., lin)]); cx, z = K(t, [(b(98), -160.), (go, -250.), (b(103), 40.), (b(106), 60.)]), K(t, [(b(98), 1.08), (go, 1.25), (b(103), 1.15), (b(106), 1.5)]); view(c, t, cx, K(t, [(b(98), -340.), (b(103), -310.), (b(106), -250.)]), z); gym(c, 'night', t, cx, z, 1., clock=11.); box(c, -600, -345, 58, 84, rgb('#e9eefb'), 8, INK, 8); box(c, -582, -325, 22, 44, GOLD, 5, INK, 5)
    p = P(gait(-X, Hm), head=0) if (t < st_ or t > go) else STAND; r_ = ease(seg(t, st_, st_ + .3))*(1 - ease(seg(t, go - .4, go))); p = P(p, n=(lerp(p['n'][0], .26, r_), lerp(p['n'][1], .02, r_)), head=-.05 if t < go else 0); gr = ease(seg(t, b(103.4), b(104.2))); g2 = eout(seg(t, b(104.9), b(105.3)))
    if gr < .5: BX = 330 - 0*gr; barbell(c, 130, -PH/2, ['WEAK']); J = man(c, 480, 40, 350, alive(P(STAND, n=(.16, .10), head=-.05 if t < go else 0), t, 2.), -1, col=rgb('#ffcb3d'), label='NEW BOY', lab_col=rgb('#ffe6a0'), lsize=36, lw=.064); mop(c, J['nh'][0] - 4, J['nh'][1] - 80, -.1 - 1.2*ein(seg(t, b(103), b(103.7))), 250)
    else: lifter(c, 130, .16*g2, ['WEAK'], t, rgb('#ffcb3d'), 'NEW BOY', 370, 3.*seg(t, b(104), b(104.8)), flex=0., lcol=rgb('#ffe6a0')); mop(c, 560, 30, 1.5, 250)
    J = you(c, X, p, t, -1, 26, metal=False, num=None); c.save(); c.translate(J['sh'][0] + 46, J['sh'][1] + 96); box(c, -20, -46, 92, 70, rgb('#4fb4ff'), 18, INK, 8); c.restore(); burst(c, 130 + 272, 0, t, b(104.95), GOLD, 200, 14, 2, .4); c.restore()
SH = [(-1, s_hook), (b(8), s_insult), (b(16), s_out), (b(20), s_first), (b(32), s_train), (b(52), s_slip), (b(60), s_low), (b(70), s_final), (b(98), s_light)]
# the cut: 74 beats. (new beat -> old beat) inside each piece, so every hit sits on a beat
CUT = [[(0, 0), (2, 2.6), (7, 8)], [(7, 8), (8, 9.7), (9, 11), (10, 12.2), (11, 13.5), (12, 14.7), (13, 16), (14, 17.7), (15, 18.4), (16, 20)], [(16, 20), (17.5, 22.1), (18, 23), (20, 25.3), (21.5, 28.2), (23, 30.3), (24, 32)],
       [(24, 32), (32, 40), (34, 42)], [(34, 44), (36, 46)], [(36, 50), (38, 52)], [(38, 52), (40.5, 55.4), (42, 57.6), (43.5, 60)], [(43.5, 60), (46, 65), (47.5, 67.8), (48, 68.6), (49, 70)],
       [(49, 70), (50.5, 72.2), (51.5, 74), (53.5, 77), (54, 78), (56, 81.4), (57, 82.8), (58.5, 84.7), (60.5, 88), (62, 90), (65.5, 95.2), (67.5, 98)], [(67.5, 98), (68.5, 100), (69.5, 101.6), (72.5, 104.95), (74, 106)]]
def tm(t):
    k = t/BT; q = [p for p in CUT if p[0][0] <= k + 1e-9][-1]; return b(min(float(np.interp(k, [x for x, _ in q], [y for _, y in q])), q[-1][1] - 1e-4))
def nb(o, i=None):                                           # old beat -> new beat
    q = [p for p in CUT if p[0][1] <= o <= p[-1][1]][0]; return float(np.interp(o, [y for _, y in q], [x for x, _ in q]))
DUR = b(74); _d0 = timed(shots(SH)); draw = lambda c, t: _d0(c, tm(t)); ED.HITS = [b(62)]; ED.BEAT = BT; ED.DROP = b(24); ED.END = b(38); ED.SPEED = lambda t: 0.
if __name__ == "__main__":
    m = sys.argv[1]
    if m == 'pv':
        T = [b(float(x)) for x in sys.argv[2].split(',')]; n = int(sys.argv[3]) if len(sys.argv) > 3 else 4; w = 1920//n; ims = []
        for t in T: im = cv2.resize(s2.frame(draw, t), (w, w*9//16), interpolation=cv2.INTER_AREA); cv2.putText(im, f'{t/BT:.1f}', (5, 18), 0, .55, (0, 255, 255), 2); ims.append(im)
        while len(ims) % n: ims.append(np.zeros_like(ims[0]))
        cv2.imwrite('/tmp/pv.jpg', np.vstack([np.hstack(ims[i:i + n]) for i in range(0, len(ims), n)]), [1, 88])
    if m == 'go': render(draw, DUR, '/home/claude/neon2/out3/I_v.mp4'); print('video ok')
