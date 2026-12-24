"""5. THE CLOSER HE GOT, THE SMALLER IT GOT. FEAR fills the valley; every step takes a bite out of it. Yara Yara ultra slowed: one huge hit every 6.58 s."""
from classic import *
ca = ca_plain; TOPCAP[0] = False
H0 = 1.0; HP = 6.575; DUR = 29.4; HB = lambda k: H0 + HP*k   # hits at 1.0, 7.57, 14.15, 20.7, 27.3
GRADE.update(sh=(-.02, .02, .06), hi=(.07, .01, -.05), sat=1.10)
FE = rgb('#2a1f4d'); FEL = rgb('#5b43a0'); EYE = rgb('#fff2b0'); SKY0, SKY1 = rgb('#0b0a24'), rgb('#4a2f78')
SHC = rgb('#1b1030'); EYR = rgb('#ff3b52')
def fear(c, x, y, s, t, scare=1., mouth=1., look=(0, .5), arms=1., col=None, bob=1., name=True, pose=None, face_=-1):
    """a shadow with red eyes, as tall as you let it be"""
    h = s*.94; red = col is not None; cc = rgb('#3a0d1c') if red else SHC; roar = max(0., mouth - .4)*scare
    for i in range(12): r = random.Random(i); q = (t*.6 + i/12.) % 1; shade(c, x + r.uniform(-.2, .2)*h, y - h*(.05 + .95*q), h*(.10 + .10*q), (*cc[:3],), .45*(1 - q)*(.3 + .7*scare))
    big = P(hip=.445, lean=.10 + .03*math.sin(t*3), n=(.17 + .02*math.sin(t*21)*roar, lerp(-.16, -.35, roar)), f=(.02 - .10*roar, lerp(.02, -.36, roar)), nf=(.13, 0), ff=(-.15, 0), head=.10 - .30*roar + .03*math.sin(t*30)*roar)
    small = P(UP, lean=.10, n=(.06, .30), f=(.0, .31), head=.35 if look[1] > -.5 else -.35)
    J = man(c, x, y, h, pose or blend(small, big, clamp(scare*1.15 - .12)), face_, col=cc, far=mixc(cc, (0, 0, 0, 1), .5), label="FEAR" if name else None, lab_col=rgb('#ff8f9c'), lsize=clamp(h*.055, 24, 60), eyes=EYR, lw=.075); return J
def valley(c, t, dx=0., gate=True, dawn=0.):
    m = lambda a, b_: mixc(a, rgb(b_), dawn); vgrad(c, 0, 0, W, H, [(0, m(SKY0, '#2f4f94')), (.5, m(SKY1, '#ff9f7a')), (.66, m(rgb('#8a4a78'), '#ffe0a0')), (1, m(rgb('#1a1030'), '#5a3a4a'))]); r = random.Random(6); [circ(c, r.uniform(0, W), r.uniform(0, 900), r.uniform(1, 3), (1, 1, 1, r.uniform(.2, .8)*(1 - dawn))) for _ in range(60)]
    for lay, (cy, amp, cc, p) in enumerate(((980, 170, '#3a2560', .10), (1100, 130, '#2a1a4a', .22), (1200, 80, '#1d1236', .4))):
        c.move_to(-20, H); q = random.Random(lay + 2); x = -200 - (dx*p) % 260; k = int(dx*p//260); 
        while x < W + 300: c.line_to(x, cy - amp*random.Random(k*7 + lay).uniform(.2, 1.2)); c.line_to(x + 130, cy + 24); x += 260; k += 1
        c.line_to(W + 300, H); c.close_path(); c.set_source_rgba(*m(rgb(cc), ['#c0798a', '#8f5a7a', '#5f3f62'][lay])); c.fill()
def ground(c, y, dawn=0.): m = lambda a, b_: mixc(rgb(a), rgb(b_), dawn); vgrad(c, 0, y, W, H - y, [(0, m('#33204f', '#a87a6a')), (.35, m('#1a1030', '#5f4250')), (1, m('#0a0616', '#2a1c2c'))]); ln(c, [(0, y), (W, y)], 8, INK)
GYY = 1460
def road(c, dx, y=GYY):
    r = random.Random(9)
    for i in range(16): x = (r.uniform(0, 1500) - dx) % 1500 - 200; yy = y + r.uniform(30, 330); s = .5 + (yy - y)/260; ln(c, [(x, yy), (x + 90*s, yy)], 5*s, (0, 0, 0, .28)); circ(c, x + 200*s, yy + 20, 9*s, (0, 0, 0, .30))
def runaway(c, i, x, t, h=300): pal(c, i, x, GYY + 40 + 26*(i % 3), P(gait(-x*1.4 + 5000 + 90*i, h, True), lean=.36), F(o=1.3, b=1., m=-.6, mo=.9), -1, h, 0)
def s1(c, t):  # 0 - 3.5 it roars, everybody runs, he is a dot
    q = t; ro = ease(seg(q, .1, .5))*(1 - ease(seg(q, 2.2, 2.7))); sx, sy = shk(t, H0, 42, 2.6); sx += 5*ro*math.sin(t*50); c.save(); z = lerp(1.18, 1.0, eout(q/2.6)); c.translate(W/2 + sx, 1200 + sy); c.scale(z, z); c.translate(-W/2, -1200); valley(c, t); act(c, lambda k: fear(k, 640, 1500, 1330, t, 1., .35 + .65*ro, (-.3, 1.), 1.), rim=(1, .55, .75, .9), d=(-9, -7)); ground(c, GYY); act(c, lambda k: [runaway(k, i, 1150 + 210*i*.6 - 760*(t + .2) - (i % 2)*60, t, 270 + 30*(i % 3)) for i in range(7)] + [me(k, 300, GYY + 50, P(UP, lean=-.08, n=(.10, .12), f=(.06, .16)), F(o=1.3, b=1., m=-.5, mo=.35), 1, 300, t, sh=False)], rim=(1, .6, .8, .9), d=(5, -5)); c.restore(); cap(c, t, "Everyone ran.", -.2, 1.9, 1700, 112); cap(c, t, [("He ", W1), ("couldn't.", GOLD)], 2.0, 3.45, 1700, 112)
def voice(c, t, s_, t0, t1, y, size, rot=0.): a = min(seg(t, t0, t0 + .1), 1 - seg(t, t1 - .15, t1)); a > .5 and slab(c, W/2 + 4*math.sin(t*44)*size/200, y, s_.upper(), rot, size/115*lerp(.7, 1, back(seg(t, t0, t0 + .2))))
def s2_(c, t):                                               # 3.5 - 7.57 its words fill the sky; his knees shake
    q = t - 3.5
    if q < 2.1: c.save(); z = 1 + .05*q; c.translate(W/2, 900); c.scale(z, z); c.translate(-W/2, -900); valley(c, t); act(c, lambda k: fear(k, 640, 4560, 4500, t, 1., .1, (-.4, 1.), name=False), rim=(1, .55, .75, .9), d=(-10, -8)); c.restore(); voice(c, t, "YOU", 3.55, 5.55, 420, 330, -.03); voice(c, t, "WILL FAIL", 4.0, 5.55, 1560, 250, .02)
    else: e = q - 2.1; valley(c, t); act(c, lambda k: cu(k, t, fmix(F(o=1.3, b=1., m=-.6, mo=.2, lx=1, ly=-1, sw=1.), F(o=.06, b=.4, m=-.3, sw=1.), seg(e, .7, .85)) if e < 1.35 else F(o=1.05, b=-.9, m=-.35, lx=1, ly=-.7), 1, z=1.02 + .08*e + .0, x0=20 + 5*math.sin(t*46)*(e < .8), y0=-1850), rim=(1, .55, .75, .9), d=(9, -8)); cap(c, t, "His legs shook.", 5.65, 6.75, 1700, 92); cap(c, t, [("He took ", W1), ("one step.", GOLD)], 6.8, HB(1), 1700, 96)
# from here every step is a hit on the ground and a bite out of FEAR
ST = [HB(1) + x for x in (0., 1.15, 2.2, 3.15, 4.0, 4.75, 5.4, 5.98)]; SZ = [1330, 1130, 960, 800, 650, 520, 410, 320, 250]
def size_(t): k = sum(t >= x for x in ST); return SZ[0] if k == 0 else lerp(SZ[k - 1], SZ[k], back(seg(t, ST[k - 1], ST[k - 1] + .26)))
def foot(c, t):                                              # HB1: the first step, huge
    q = t - HB(1); valley(c, t); ground(c, 1240); c.save(); sx, sy = shk(t, HB(1), 40, 6); c.translate(sx, sy); u = ein(seg(q, -.0, .0)); c.translate(430, 1290); c.scale(5.2, 5.2); [ln(c, [(0, 0), (-40, -260)], w_, cc) for w_, cc in ((44, INK), (34, WHITE))]; [ln(c, [(-6, -30), (0, 0), (42, 2)], w_, cc) for w_, cc in ((44, INK), (34, WHITE))]; c.restore(); [ln(c, [(430 + 120*math.cos(a), 1330 + 30*math.sin(a)), (430 + (300 + 260*eout(q*3))*math.cos(a), 1330 + (70 + 60*eout(q*3))*math.sin(a))], 7, INK) for a in (.2, .9, 1.6, 2.3, 2.9)]; dust(c, 480, 1330, t, HB(1), 18, 2, (.9, .7, .9, 1), 420, .9, 0, .5); flash(c, t, HB(1), .7, .14)
def walk(c, t):                                              # one long move: he walks, it shrinks, the crowd stops running
    if t < HB(1) + .72: foot(c, t); return
    k = sum(t >= x for x in ST); s_ = size_(t); Z0, Z1 = HB(1), HB(2); u = seg(t, Z0, Z1); D_ = K(t, [(Z0, 0.), (Z1, 1500., lin)]); sx, sy = shks(t, [(x, 20 - 1.4*i, 7) for i, x in enumerate(ST)]); z = lerp(.98, 1.34, ease(u)); c.save(); c.translate(W/2 + sx, 1240 + sy); c.scale(z, z); c.translate(-W/2, -1240); valley(c, t, D_*.6, dawn=.35*u); ground(c, GYY, .3*u); road(c, D_); sc = clamp((s_ - 230)/1100.)**.55; X = lerp(170, 430, ease(u)); fx = lerp(700, 800, u)
    act(c, lambda k_: fear(k_, fx, GYY + 30, s_, t, lerp(.15, 1, sc), .35 + .3*abs(math.sin(t*7)), (-.8, lerp(.2, .8, sc)), 1.), rim=(1, .6, .7, .9), d=(-6, -6)); act(c, lambda k_: ([pal(k_, i, X - 330 - 120*j + 30*math.sin(t + i), GYY + 16, P(UP, lean=.06), F(o=1.2, m=-.1, mo=.25), 1, 300, t) for j, i in enumerate((0, 5, 3)) if u > .55], me(k_, X, GYY + 40, gait(D_*1.35, lerp(330, 380, u)), F(o=1.05, b=lerp(.3, -1., u), m=lerp(-.4, .1, u), lx=1, ly=lerp(-1., 0, u)), 1, lerp(330, 380, u), t, sh=False)), rim=(1, .75, .7, .9), d=(6, -5), cast=(1240 + (GYY + 44 - 1240)*z + sy, -.7, .25, .4)); [dust(c, X + 30, GYY + 46, t, x, 7, i, (.9, .75, .9, 1), 90, .5, 0, .35) for i, x in enumerate(ST)]; c.restore(); vs = clamp(s_/1330.); w_ = ["YOU WILL FAIL", "THEY'LL LAUGH", "TOO LATE", "NOT YOU", "maybe", "um...", "hey", "..."][max(0, k - 1)]; t0 = ST[max(0, k - 1)]; k > 1 and voice(c, t, w_, t0 + .04, 99, lerp(860, 170, vs), lerp(66, 215, vs)); cap(c, t, [("One step. It got ", W1), ("smaller.", GOLD)], HB(1) + .8, HB(1) + 2.9, 1700, 84); cap(c, t, [("Another. ", W1), ("Smaller.", GOLD)], HB(1) + 3.1, HB(1) + 4.9, 1700, 92)
def meet(c, t):                                              # HB2 14.15: face to face, it comes up to his knee
    q = t - HB(2)
    if q < 2.7:
        c.save(); dx, dy = hh(t, 4); c.translate(W/2 + dx, 1200 + dy); z = lerp(1.6, 1.46, ease(q/2.4)); c.scale(z, z); c.translate(-W/2 - 10, -1230); valley(c, t, 900, dawn=.45); ground(c, GYY - 40, .4); act(c, lambda k: kid_(k, 905, GYY - 44, .30, -1, t, F(o=1.1, m=1.), P(STANDK, n=(.20, -.30 + .06*math.sin(t*12))))); sk_ = seg(q, 1.45, 1.6)*(1 - seg(q, 2.2, 2.4)); act(c, lambda k: (me(k, 400, GYY, P(UP, head=.35, lean=.06), F(o=1.1, b=lerp(-.8, .3, seg(q, .3, .8)), m=lerp(-.2, .4, seg(q, .6, 1.)), lx=.7, ly=1.), 1, 520, t, sh=False), fear(k, 700, GYY + 6, 205 + 30*sk_, t, .10 + .5*sk_, 1.*sk_, (-1., -1.), 1.)), rim=(1, .8, .65, .9), d=(-6, -6), cast=(1200 + (GYY + 4 - 1230)*z, .6, .25, .4)); c.restore(); cap(c, t, "\"boo.\"", HB(2) + 1.5, HB(2) + 2.65, 1000, 70); cap(c, t, [("This ", W1), ("was it?", GOLD)], HB(2) + .2, HB(2) + 1.4, 1700, 110)
    else:
        e = q - 2.7; valley(c, t, 900, dawn=.55); c.save(); dx, dy = hh(t, 5); ca(c, dx, -470 + dy, 1.95 - .10*ease(e/3)); up = ease(seg(e, .5, 1.1)); act(c, lambda k: (me(k, -120, 0, P(KNEE, n=(.27, lerp(.18, .10, up)), f=(.22, .22), head=.28), F(o=1., m=.7, happy=1. if e > 1.6 else 0, lx=.7, ly=.7), 1, 760, t, sh=False), fear(k, 215, 6 - 20*up, 250, t, .0, .0 if e < 1.5 else .5, (-1., -.8), 1.)), rim=(1, .85, .65, .9), d=(-7, -6)); c.restore(); cap(c, t, [("\"You just wanted", W1)], HB(2) + 3.0, HB(3) - .8, 1620, 84); cap(c, t, [("me to be ", W1), ("careful.", GOLD), ("\"", W1)], HB(2) + 3.7, HB(3) - .8, 1730, 88)
T5 = HB(3) - .75                                             # 19.97 it rides on his shoulder; the others follow
def ride_(c, t):
    q = t - T5; X = q*330; valley(c, t, 1400 + X, dawn=lerp(.6, 1., ease(q/4))); ground(c, GYY, 1.); road(c, 1400 + X); c.save(); dx, dy = hh(t, 3); z = lerp(1.32, 1.05, ease(q/3.6)); c.translate(W/2 + dx, 1240 + dy); c.scale(z, z); c.translate(-W/2, -1240)
    def grp(k):
        [pal(k, i, 540 - 260 - 175*j, GYY + 20 + 10*(j % 2), gait(X*1.1 + 80*j, 430), F(o=1.05, m=.6, mo=.0), 1, 430, t) for j, i in enumerate((0, 5, 3, 1))]; J = me(k, 540, GYY + 40, gait(X*1.1, 520), F(o=1.05, m=.6, b=-.3), 1, 520, t, sh=False); sx, sy = J['sh']; fear(k, sx - 62, sy + 8, 150, t, .0, .0, (1., -.2), 1., name=False, pose=P(SIT, hip=.10, nf=(.24, -.18), ff=(.18, -.20), n=(.14, .16), f=(-.10, .18)), face_=1); text(k, 'FEAR', sx - 150, sy - 92, 30, rgb('#ff8f9c'), sp=3)
    act(c, grp, rim=(1, .9, .6, 1), d=(7, -6), cast=(1240 + (GYY + 44 - 1240)*z, -.9, .22, .4)); c.restore(); cap(c, t, [("It still comes ", W1), ("with him.", GOLD)], T5 + .3, T5 + 2.9, 1700, 92)
T6 = HB(3) + 3.1                                             # 23.8 the next door is bigger
def next_(c, t):
    q = t - T6; X = q*250; u = ease(seg(q, .9, 2.4)); ro = ease(seg(t, HB(4) - .25, HB(4) + .05)); valley(c, t, 2600 + X, dawn=1 - .9*u); big = lerp(1500, 0, u); sx, sy = shk(t, HB(4), 44, 2.6); c.save(); c.translate(sx, sy); act(c, lambda k: fear(k, 590, 1560 + big, 1500, t, 1., .25 + .75*ro, (-.4, 1.), 1., col=rgb('#4a1430')), rim=(1, .5, .5, .9), d=(-9, -7)); ground(c, GYY, 1 - .9*u); road(c, 2600 + X)
    def grp(k): J = me(k, 300, GYY + 50, gait(X*1.1, 340) if q < 1.6 else P(UP, head=-.25), F(o=1.1, m=lerp(.5, -.1, u), b=-.8*u, lx=1., ly=-u), 1, 340, t, sh=False); sx_, sy_ = J['sh']; fear(k, sx_ - 42, sy_ + 6, 104, t, .0, .0, (1., -.2), 1., name=False, pose=P(SIT, hip=.10, nf=(.24, -.18), ff=(.18, -.20), n=(.14, .16), f=(-.10, .18)) if t < HB(4) + .7 else P(UP, n=(.18, -.30), f=(-.14, -.30), head=-.2), face_=1)
    act(c, grp, rim=(1, .6, .6, 1), d=(6, -5)); c.restore(); cap(c, t, [("The next one was ", W1), ("bigger.", RED)], T6 + 1.0, HB(4) - .1, 1700, 84); cap(c, t, [("So was ", W1), ("he.", GOLD)], HB(4) + .25, DUR - .1, 1700, 120)
SH = [(0, s1), (3.5, s2_), (HB(1), walk), (HB(2), meet), (T5, ride_), (T6, next_)]
CUTS[:] = [(3.5, 'z'), (5.6, 'o'), (HB(1), 'z'), (HB(2), 'z'), (HB(2) + 2.7, 'z'), (T5, 'r'), (T6, 'r')]
CUTS.clear(); 
def tall(t):
    if t < HB(1): return 14.
    if t < T6 + 1.0: return max(.4, size_(t)/1330.*14.) if t < HB(2) else .4
    return lerp(.4, 40., ease(seg(t, T6 + .9, T6 + 2.2)))
_dr = shots(SH)
def withcount(c, t):
    _dr(c, t); h_ = tall(t)
    if t < 3.5 or HB(1) + .72 <= t < HB(2) + 2.7 or t > T6 + .95: k = lerp(1, 1.25, max([0.] + [math.exp(-7*(t - x)) for x in ST if 0 <= t - x < .6])); counter(c, f"{h_:.0f} M" if h_ >= 1 else f"{int(h_*100)} CM", "TALL", y=1725, col=mixc(rgb('#ffcf5c'), rgb('#ff6b78'), clamp(h_/14.)), scale=k)
draw = timed(withcount); ED.HITS = [HB(2) + 0.]; ED.BEAT = None; ED.DROP = None
def snd(out):
    s = Snd(DUR); roar = lambda t0, d, g: (s.noise(t0, t0 + d, g, 60, 420, .1, .4), s.tone(t0, d, 90, 58, g*.9, 'sq', .8)); roar(.1, 2.3, .55); s.ev('impact', H0, 1.); [s.ev('step', .1 + .13*i, .5) for i in range(16)]; roar(3.55, .5, .35); roar(4.0, 1.3, .45); [s.heart(5.6 + .62*i, 1.) for i in range(3)]; s.ev('riser', HB(1) - .9, .6); s.evs([('impact', HB(1), 1.), ('thud', HB(1), 1.)]); [s.evs([('thud', x, .9), ('pop', x + .06, .5), ('swoosh_up', x + .04, .3)]) for x in ST[1:]]
    s.evs([('impact', HB(2), .7), ('pop', HB(2) + 1.5, .8)]); s.tone(HB(2) + 1.5, .22, 620, 480, .30, dec=8); s.evs([('whoosh', HB(2) + 2.7, .4), ('ding', HB(2) + 4.2, .35), ('whoosh', T5, .4)]); [s.ev('step', T5 + .30*i, .4) for i in range(12)]; s.ev('riser', HB(4) - 1.6, .7); s.ev('impact', HB(4), 1.); roar(HB(4) - .1, 1.6, .55); s.tone(HB(4) + .72, .3, 700, 420, .35, dec=6)
    s.mix('c085c', 13.36 - H0, out, [(0, 1.5), (.95, 1.3), (1.0, 1.), (DUR, 1.)], rms=.185)
main(draw, DUR, '5 - The Closer He Got', snd)
