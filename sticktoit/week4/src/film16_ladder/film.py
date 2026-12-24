"""THEY USED HIM AS A LADDER. 9:16, 34 s, no subtitles. x = 0 is the face of the first wall, the yard lies left of it, y = 0 is the ground."""
from body import *
import s2
BT = .5664; b = lambda k: k*BT; DUR = b(60); D0 = b(20); D1 = b(40); H1 = -760.; X1 = 620.; X2 = 1900.; H2 = -1560.; HY = 430.; MUD = rgb('#4a3324'); CO = [CP[1], CP[0], CP[4], CP[3], CP[5], CP[7]]
SKC = {'dusk': ('#1b1c46', '#7b3f78', '#ff8a5c', '#3a2c50'), 'night': ('#050817', '#0f1a3c', '#26376b', '#0c1430'), 'day': ('#2f78c4', '#86bfe8', '#ffe6bd', '#4d6a86'), 'rise': ('#33306e', '#d0687a', '#ffd08a', '#6a4468'), 'grey': ('#1a2238', '#3a4766', '#66779a', '#232c44')}
RG_ = [ridge(2400, 520, .25, .85, 200, (1, 1, 1, .16), (1, 1, 1, .10), 4), ridge(2400, 330, .25, .85, 240, (0, 0, 0, .20), (0, 0, 0, .26), 7)]
def sky(c, t, m, n=None, u=0., cy=-300., z=1., sun=None, moon=None):
    A_ = [rgb(q) for q in SKC[m]]; B_ = [rgb(q) for q in SKC[n or m]]; q = [mixc(p, r, u) for p, r in zip(A_, B_)]; c.save(); c.identity_matrix(); hy = H/2 + (0 - cy)*z*.35 + 330; vgrad(c, 0, 0, W, H, [(0, q[0]), (.42, q[1]), (.78, q[2]), (1, q[3])]); st = max(0., 1 - (q[0][0] + q[0][1] + q[0][2])*1.6); r = random.Random(3)
    st > .02 and [circ(c, r.uniform(0, W), r.uniform(0, 1200), r.uniform(1., 3.), (1, 1, 1, st*r.uniform(.3, 1))) for _ in range(90)]
    if moon: circ(c, *moon, 62, (.93, .96, 1, 1)); circ(c, moon[0] - 18, moon[1] - 14, 12, (.80, .85, .95, 1)); circ(c, moon[0] + 20, moon[1] + 16, 8, (.80, .85, .95, 1))
    if sun: circ(c, sun[0], sun[1], 105, (1, .95, .78, 1))
    for i in range(6): x = (r.uniform(-300, W + 300) + t*14*(1 + i % 3) + 300) % (W + 600) - 300; y = r.uniform(180, 1000); w = r.uniform(200, 420); [box(c, x + w*o, y + d_, w*k_, 20, (*mixc(q[2], W1, .35)[:3], .20), 10) for o, d_, k_ in ((0, 0, 1.), (.18, -17, .5), (.3, 17, .6))]
    for im, yb, p in zip(RG_, (0, 70), (.06, .12)): im_h = im.get_height(); c.set_source_surface(im, -300 - p*400, hy - im_h + yb); c.paint(); 
    c.set_source_rgba(0, 0, 0, .10); c.rectangle(0, hy, W, H); c.fill(); c.restore()
def stone_(w, h, seed):
    s, c = surf(w, h); vgrad(c, 0, 0, w, h, [(0, rgb('#6c7698')), (.5, rgb('#515b80')), (1, rgb('#363e60'))]); r = random.Random(seed); y = 0; k = 0
    while y < h:
        bh = r.choice((96, 112, 128)); x = -r.uniform(0, 160)
        while x < w: bw = r.uniform(150, 280); v = r.uniform(-.10, .10); box(c, x + 4, y + 4, bw - 8, bh - 8, (1, 1, 1, v) if v > 0 else (0, 0, 0, -v*1.6), 12); ln(c, [(x + 16, y + 13), (x + bw - 16, y + 13)], 5, (1, 1, 1, .10)); ln(c, [(x + 14, y + bh - 11), (x + bw - 14, y + bh - 11)], 6, (0, 0, 0, .14)); r.random() < .16 and ln(c, [(x + bw*.3, y + 14), (x + bw*.42, y + bh*.45), (x + bw*.34, y + bh*.8)], 4, (0, 0, .04, .35)); ln(c, [(x, y), (x, y + bh)], 7, (.07, .08, .16, .75)); x += bw
        ln(c, [(0, y), (w, y)], 7, (.07, .08, .16, .75)); y += bh
    return s
ST1, ST2 = stone_(1000, 1700, 3), stone_(1000, 2500, 8)
def wall(c, x, y, w, im, tint=None, mark=None):
    c.save(); c.rectangle(x, y, w, -y + 4); c.clip(); c.set_source_surface(im, x, y); c.paint()
    if tint: c.set_source_rgba(*tint); c.paint()
    g = cairo.LinearGradient(x, 0, x + 190, 0); g.add_color_stop_rgba(0, 0, 0, .05, .30); g.add_color_stop_rgba(1, 0, 0, .05, 0); c.set_source(g); c.paint(); c.restore(); ln(c, [(x, 4), (x, y), (x + w, y), (x + w, 4)], 10, INK); box(c, x - 20, y - 8, w + 40, 44, mixc(rgb('#8d97b8'), (*(tint or (0, 0, 0, 0))[:3], 1), (tint or (0, 0, 0, 0))[3]), 8, INK, 9)
def ground(c, x0, x1, dkn=0., wet=0.):
    G = rgb('#6a5648'); vgrad(c, x0, 0, x1 - x0, 1600, [(0, dk(mixc(G, W1, .10), dkn)), (.10, dk(G, dkn)), (.5, dk(mixc(G, (0, 0, 0, 1), .55), dkn)), (1, (.03, .03, .06, 1))]); ln(c, [(x0, 0), (x1, 0)], 10, INK); r = random.Random(6)
    for _ in range(70): x, y, q = r.uniform(-1500, 3000), r.uniform(26, 700), r.uniform(10, 34); x0 < x < x1 and box(c, x, y, q*2.2, q, (0, 0, 0, .12), q*.4)
    [ln(c, [(x, -2), (x + 9*o, -20 - 5*abs(o))], 6, dk(rgb('#5f8456'), dkn)) for x in [r.uniform(-1500, 3000) for _ in range(70)] for o in (-1, 0, 1) if x0 < x < x1 and not -30 < x < X1 + 30 and x < X2 - 40]
def world(c, t, dkn=0., tint=None, two=False, marks=None):
    x0, x1 = c.device_to_user(0, 0)[0] - 400, c.device_to_user(W, 0)[0] + 400; ground(c, x0, x1, dkn); wall(c, 0, H1, X1, ST1, tint); marks and chalk(c, marks); two and wall(c, X2, H2, 900, ST2, tint)
def chalk(c, L):
    """every try leaves a hand of chalk on the wall, a little higher"""
    for i, (y, a) in enumerate(L):
        if a <= 0: continue
        x = 66 + 34*(i % 2); col = (1, .82, .40, .95*a) if i == len(L) - 1 else (1, 1, 1, .60*a); circ(c, x, y, 17, col); [ln(c, [(x, y), (x + 34*math.cos(q), y + 34*math.sin(q))], 9, col) for q in (-2.75, -2.1, -1.6, -1.1, -.4)]
def rainy(c, t, a, n=150): r = random.Random(8); c.save(); c.identity_matrix(); [ln(c, [(x, y), (x - 22, y + 92)], 3.4, (.78, .87, 1, a)) for x, y in [((r.uniform(0, 1240) - t*420) % 1240 - 50, (r.uniform(0, 2100) + t*2500) % 2120 - 110) for _ in range(n)]]; c.restore()
def sole(c, x, y, rot, k, col, a=1.):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k); c.new_path(); c.move_to(0, -26); c.curve_to(16, -26, 13, -4, 6, 4); c.curve_to(13, 8, 11, 25, 0, 25); c.curve_to(-11, 25, -13, 8, -6, 4); c.curve_to(-13, -4, -16, -26, 0, -26); c.close_path(); c.set_source_rgba(*col[:3], a); c.fill(); c.restore()
def prints(c, J, h, n, face_=1, col=MUD):
    """the soles they left on his back"""
    if n <= 0: return
    (sx, sy), (hx, hy) = J['sh'], J['hip']; an = math.atan2(sx - hx, hy - sy); k = h/430.; [sole(c, lerp(hx, sx, u), lerp(hy, sy, u), an + q, .60*k, col, clamp(n - i)) for i, (u, q) in enumerate(((.78, .30), (.47, -.25)))]
def you(c, x, y, p, t, m=.30, face_=1, n=0, h=HY, name='YOU', col=MUD, sh=None, lab=(0, -62)): J = buff(c, x, y, h, alive(p, t), m, False, face_, shadow_=y > -5 if sh is None else sh); prints(c, J, h, n, face_, col); name and text(c, name, J['head'][0] + lab[0], J['head'][1] + lab[1], 46, W1, sp=3); return J
def they(c, x, y, p, t, i, face_=1, h=405, name=None, a=1.): return man(c, x, y, h, alive(p, t, i*1.7), face_, col=FRC if i < 0 else CO[i % 6], label=name, lab_col=rgb('#ffd9a0') if i < 0 else None, lsize=44, a=a)
LAD = lambda d=0.: P(hip=.425 - .05*d, lean=.30 + .10*d, n=(.29, -.02 + .05*d), f=(.27, .06 + .05*d), nf=(.02, 0), ff=(-.26, 0), head=.22 + .15*d)
STEPU = P(hip=.36, lean=.30, n=(.24, .02), f=(.15, .10), nf=(.12, .10), ff=(-.10, 0), head=-.2); REACH = P(hip=.46, lean=.10, n=(.20, -.31), f=(.12, -.30), nf=(.05, 0), ff=(-.05, 0), head=-.35); HOPK = P(hip=.38, lean=.45, n=(.26, .06), f=(.24, .10), nf=(.20, .12), ff=(-.12, .02), head=-.2); CROU = P(hip=.24, lean=.70, n=(.24, .18), f=(.20, .20), nf=(.12, 0), ff=(-.12, .02), head=-.35)
LX = -172.                                                   # where he stands and holds
def over(c, t, t0, i, name=None, stay=False):
    """one of them: run, a foot on his back, a foot on his head, over the wall and gone"""
    e = (t - t0)/BT
    if e < -2.2 or e > (3.2 if not stay else 99): return
    if e < 0: X = LX - 120 + e*620*BT*1.35; return they(c, X, 0, gait(X, 405, True), t, i, name=name)
    if stay and e > 1.02: return
    x, y = K(e, [(0, (LX - 120, 0.)), (.30, (LX + 6, -268.), eout), (.46, (LX + 12, -262.)), (.66, (LX + 66, -366.), eout), (.80, (LX + 70, -362.)), (1.06, (34., H1 - 6.), eout), (1.22, (70., H1 - 6.)), (3.2, (70 + 1500.*BT*1., H1 - 6.), lin)])
    p = seq(e, [(0, HOPK), (.30, STEPU), (.46, STEPU), (.66, REACH), (.82, REACH), (1.06, CROU), (1.22, CROU), (1.40, lambda t_: gait(x, 405, True))]); return they(c, x, y, p, t, i, name=name)
def dip(t, T0): return sum(math.exp(-7*(t - q)/BT)*(1 - math.exp(-40*(t - q))) for x in T0 for q in (x + .28*BT, x + .62*BT) if t > q)
# ---- 1. the ladder
GO = [b(-.55 + 1.22*i) for i in range(6)]
def s_hook(c, t):
    q = t/BT; sx, sy = shks(t, [(g + .3*BT, 13, 9) for g in GO] + [(g + .64*BT, 11, 9) for g in GO]); cy = K(q, [(0, -430.), (3, -455.), (6.6, -430.)]); z = K(q, [(0, 1.42), (3.2, 1.22), (6.6, 1.34)]); cx = K(q, [(0, -110.), (3.2, -190.), (6.6, -120.)]); sky(c, t, 'dusk', cy=cy, z=z); view(c, t, cx + sx, cy + sy, z); world(c, t, .12, (.45, .20, .35, .14)); n = sum(t > g + .3*BT for g in GO)
    [over(c, t, g, i) for i, g in enumerate(GO) if (t - g)/BT > 1.0]; you(c, LX, 0, LAD(dip(t, GO)), t, .30, 1, n, lab=(-112, 4)); [over(c, t, g, i) for i, g in enumerate(GO) if (t - g)/BT <= 1.0]
    [dust(c, LX - 10, -300, t, g + .3*BT, 7, i, (.62, .48, .38, 1), 60, .5) for i, g in enumerate(GO)]; [dust(c, LX, 0, t, g + .64*BT, 8, i + 9, (.8, .7, .62, 1), 100, .6) for i, g in enumerate(GO)]; c.restore()
# ---- 2. the last one was his friend
F0 = b(7.0)
def s_friend(c, t):
    k = (t - b(6.7))/BT; cy = K(k, [(0, -430.), (1.3, -590.), (3.6, -655.)]); z = K(k, [(0, 1.34), (1.5, 1.50), (3.6, 1.60)]); sky(c, t, 'dusk', cy=cy, z=z); view(c, t, K(k, [(0, -120.), (1.5, -60.), (3.6, -70.)]) + shk(t, F0 + .3*BT, 12, 9)[0], cy, z); world(c, t, .12, (.45, .20, .35, .14)); e = (t - F0)/BT
    g = seg(k, 1.9, 2.25); off = seg(k, 2.75, 3.0); up = seg(k, 1.5, 2.0); jump = 78*math.sin(PI*clamp((k - 2.42)/.46)); lp = blend(LAD(dip(t, [F0])), P(hip=.46, lean=.02, n=(.12, -.35), f=(.02, .28), nf=(.06, 0), ff=(-.07, 0), head=-.55), ease(up)); you(c, lerp(LX, -96, ease(up)), -jump, lp, t, .30, 1, 7, sh=jump < 4, lab=(lerp(-112, -30, ease(up)), lerp(4, -62, ease(up)))); jump > 3 and shadow(c, -96, 0, HY, .3)
    if e < 1.02: over(c, t, F0, -1, 'FRIEND', True)
    else:                                                    # he kneels at the edge, gives a hand, and takes it back
        w = seg(k, 3.05, 3.5); pk = P(hip=.22, lean=.95, n=(.06, .28), f=(.0, .28), nf=(.12, 0), ff=(-.16, .0), head=-.05); pd = P(hip=.20, lean=1.15, n=(.15, .33), f=(.02, .30), nf=(.10, 0), ff=(-.20, 0), head=.25); pu = P(hip=.45, lean=-.12, n=(.16, -.05), f=(.12, -.02), nf=(.06, 0), ff=(-.08, 0), head=.05)
        p = blend(blend(pk, pd, ease(g)), pu, eout(off)); X = lerp(150, 62, ease(seg(k, 1.35, 1.8))); face_ = -1
        if w > 0: X += 900*w*BT*1.2; p = gait(X, 405); face_ = 1
        they(c, X, H1 - 6, p, t, -1, face_, name='FRIEND')
    c.restore()
# ---- 3. nobody comes back
def s_alone(c, t):
    k = (t - b(10.2))/BT; u = ease(clamp(k/2.3)); z = lerp(1.35, .86, u); cy = lerp(-470, -560, u); sky(c, t, 'dusk', 'night', u, cy=cy, z=z, moon=(250, 420) if u > .5 else None); view(c, t, lerp(-80, -60, u), cy, z); world(c, t, lerp(.12, .5, u), (*mixc((.45, .20, .35, 1), (.04, .07, .22, 1), u)[:3], lerp(.14, .42, u))); dn = ease(seg(k, .9, 1.9)); you(c, -96, 0, blend(P(hip=.46, lean=.0, n=(.10, -.35), f=(.0, .33), nf=(.05, 0), ff=(-.06, 0), head=-.55), P(hip=.445, lean=.10, n=(.05, .33), f=(.02, .33), nf=(.05, 0), ff=(-.06, 0), head=.50), dn), t, .30, 1, 7); c.restore(); rainy(c, t, .40*clamp(k - .6))
# ---- 4. alone he is not tall enough
FALLP = P(hip=.40, lean=-.55, n=(.24, -.18), f=(-.10, -.26), nf=(.26, .16), ff=(.10, .02), head=.1); SITB = P(hip=.075, lean=-.30, n=(-.12, .30), f=(.16, .22), nf=(.36, .0), ff=(.26, .0), head=.25); WALLJ = P(hip=.47, lean=.05, n=(.16, -.36), f=(.10, -.20), nf=(.12, .16), ff=(-.10, .02), head=-.45); WIND_ = P(hip=.34, lean=.40, n=(-.16, .22), f=(-.20, .18), nf=(.10, 0), ff=(-.10, 0), head=-.1)
def leap(c, t, t0, top, m, n, run=1.15, fall=True, who=None):
    """run up, jump, one hand on the wall at `top`, and down again. e in beats"""
    who = who or you; e = (t - t0)/BT; hh_ = -(top + 1.09*HY)                  # feet height at the top of the jump
    if e < run: X = lerp(-820, -190, e/run); return who(c, X, 0, gait(X, HY, True), t, m, 1, n)
    q = e - run
    if q < .16: return who(c, lerp(-190, -140, q/.16), 0, blend(gait(-190, HY, True), WIND_, q/.16), t, m, 1, n)
    q -= .16
    if q < .42: u = eout(q/.42); return who(c, lerp(-140, -82, u), -hh_*u, blend(WIND_, WALLJ, clamp(u*1.6)), t, m, 1, n, sh=False)
    q -= .42
    if q < .22: return who(c, -82, -hh_ + 14*q/.22, WALLJ, t, m, 1, n, sh=False)
    q -= .22
    if not fall: return None
    u = clamp(q/.40); y = -hh_*(1 - u*u) + 14; X = lerp(-82, -200, u)
    if u < 1: return who(c, X, min(0, y), blend(WALLJ, FALLP, clamp(u*2.2)), t, m, 1, n, sh=False)
    v = q - .40; return who(c, X - 40*eout(v/.3), 0, blend(P(FALLP, hip=.12), SITB, clamp(v/.14)), t, m, 1, n)
TR = [(b(12.2), -505.), (b(13.95), -548.)]
def s_try(c, t):
    k = (t - b(12.5))/BT; i = int(k > 2.15); T0, top = TR[i]; ld = T0 + (1.15 + .16 + .42 + .22 + .40)*BT; hit = T0 + (1.15 + .16 + .42)*BT; sx, sy = shks(t, [(ld, 24, 7), (hit, 9, 9)]); cx, cy, z = (-210, -370, 1.12) if i == 0 else (-150, -360, lerp(1.45, 1.6, (k - 2.15)/1.9)); sky(c, t, 'night', cy=cy, z=z, moon=(250, 420)); view(c, t, cx + sx, cy + sy, z); world(c, t, .5, (.04, .07, .22, .42)); leap(c, t, T0, top, .30, 7, run=1.15); dust(c, -200, 0, t, ld, 12, i, (.6, .6, .72, 1), 150, .7); dust(c, -10, top, t, hit, 6, i + 3, (.8, .85, .95, 1), 60, .5); c.restore(); rainy(c, t, .42)
# ---- 5. he sits under it. on the other side there is light
def s_low(c, t):
    k = (t - b(16))/BT; z = K(k, [(0, 1.5), (2.2, 1.72), (4, 2.05)]); up = ease(seg(k, 2.3, 3.0)); cy = lerp(-190, -330, up); sky(c, t, 'night', cy=cy, z=z, moon=(250, 420)); view(c, t, lerp(-150, -120, up), cy, z); world(c, t, .5, (.04, .07, .22, .42)); look = ease(seg(k, .7, 1.2))*(1 - ease(seg(k, 2.0, 2.3))); sit = P(hip=.075, lean=-.10, n=(.20, .10), f=(.22, .12), nf=(.24, 0), ff=(.18, 0), head=lerp(.65, -.35, look)); sit = blend(sit, P(sit, n=(-.05, .06), head=.45), ease(seg(k, 1.55, 1.95))*(1 - up)); p = blend(sit, P(hip=.455, lean=.05, n=(.06, .32), f=(-.02, .32), nf=(.07, 0), ff=(-.08, 0), head=-.30), up); you(c, -110, 0, p, t, .30, 1 if up > .3 else -1, 7); c.restore(); rainy(c, t, .42*(1 - .7*up))
# ---- 6. the drop: every day one hand higher
HT = [-560., -590., -612., -640., -668., -690., -712., -728.]
LV = [('grey', 'day', .15), ('night', 'dusk', .45), ('day', 'day', .0), ('rise', 'rise', .05), ('grey', 'grey', .30), ('night', 'night', .50), ('dusk', 'dusk', .12), ('rise', 'day', .05)]
def s_days(c, t):
    k = (t - D0)/BT; PL = [('j', 0), ('j', 1), ('pull', 0), ('j', 2), ('j', 3), ('stone', 0), ('j', 4), ('j', 5), ('pull', 1), ('j', 6), ('j', 7)]; LN = [1.5, 1.5, 2., 1.5, 1.5, 2., 1., 1., 2., 1., 1.]; a = 0.
    for (kd, i), L in zip(PL, LN):
        if k < a + L or (kd, i) == PL[-1]: break
        a += L
    u = k - a; m = lerp(.32, .92, clamp(k/15.))
    if kd == 'pull': return pullup(c, t, u, i, m)
    if kd == 'stone': return stone(c, t, u, m)
    sk, _, dkn = LV[i]; of = L - .5; T0 = t - (u + 1.73 - of)*BT; hit = t - (u - of)*BT; dn = hit + .62*BT; sx, sy = shks(t, [(hit, 12, 9), (dn, 18, 8)]); z = (1.10, 1.32, 1.16, 1.40, 1.12, 1.30, 1.20, 1.46)[i] + .05*u; cy = lerp(-420, -520, i/7.); cx = (-190, -130)[i % 2]; sky(c, t, sk, cy=cy, z=z, moon=(250, 420) if sk == 'night' else None, sun=(270, 700) if sk in ('day', 'rise') else None); view(c, t, cx + sx, cy + sy, z); world(c, t, dkn, {'night': (.04, .07, .22, .42), 'grey': (.10, .14, .26, .25), 'dusk': (.45, .20, .35, .14)}.get(sk, (1, .8, .5, .10)), marks=[(y, 1.) for y in HT[:i]] + ([(HT[i], clamp((t - hit)/.05))])); leap(c, t, T0, HT[i], m, 7); burst(c, 10, HT[i], t, hit, W1, 150, 12, i, .26); dust(c, 30, HT[i], t, hit, 7, i, (1, 1, 1, 1), 70, .5); dust(c, -200, 0, t, dn, 10, i, (.75, .68, .62, 1), 140, .6); c.restore(); sk in ('grey', 'night') and rainy(c, t, .42)
def tree(c, x, dkn): col = dk(rgb('#5a4032'), dkn); ln(c, [(x, 10), (x + 10, -420), (x - 14, -900)], 76, INK); ln(c, [(x, 10), (x + 10, -420), (x - 14, -900)], 60, col); L = [(x, -700), (x + 260, -716), (x + 640, -700)]; ln(c, L, 46, INK); ln(c, L, 32, col); [(circ(c, x + dx, -930 + dy, r_ + 7, INK), ) for dx, dy, r_ in ((-120, 0, 150), (60, -90, 170), (200, 10, 120))]; [circ(c, x + dx, -930 + dy, r_, dk(rgb('#4f7a56'), dkn)) for dx, dy, r_ in ((-120, 0, 150), (60, -90, 170), (200, 10, 120))]
def pullup(c, t, u, i, m):
    sk = ('dusk', 'night')[i]; o = .5 - .5*math.cos(u*2*PI*1.); z = 1.55 + .10*u; sky(c, t, sk, cy=-430, z=z, moon=(820, 420) if i else None, sun=None if i else (820, 760)); view(c, t, 0, -470 + shk(t, t - u*BT, 10, 9)[1], z); ground(c, -900, 900, .12 + .35*i); tree(c, -360, .15 + .35*i); h = lerp(430, 455, m); by = -716.; hy_ = lerp(.33, .06, o)     # the bar is .33 h above the shoulders, then level with them
    y = by + (.46 + .27 + hy_)*h + 6; J = buff(c, 0, y, h, FP(n=(lerp(.10, .13, o), -hy_), f=(-lerp(.10, .13, o), -hy_), nf=(.05, .05), ff=(-.05, .02), head=0), m, True, shadow_=False); shadow(c, 0, 0, h, .35); [(circ(c, *J[q], 21, INK), circ(c, *J[q], 15, WHITE)) for q in ('nh', 'fh')]; text(c, 'YOU', J['head'][0], J['head'][1] - 76, 46, W1, sp=3); c.restore(); i and rainy(c, t, .42)
def stone(c, t, u, m):
    o = .5 - .5*math.cos(u*2*PI); z = 1.62 + .10*u; sky(c, t, 'rise', cy=-300, z=z, sun=(240, 760)); view(c, t, 0, -330 + shk(t, t - u*BT, 14, 9)[1], z); ground(c, -900, 900, .05); h = lerp(430, 455, m); hp = lerp(.455, .27, o); p = FP(hip=hp, n=(.155, -.07), f=(-.155, -.07), nf=(.15, 0), ff=(-.15, 0)); sh_ = -(hp + .30)*h
    by = sh_ - .10*h; J = buff(c, 0, 0, h, p, m, True); X = [(-240, 20), (-215, -62), (-120, -104), (10, -112), (140, -100), (226, -48), (236, 26), (120, 46), (-130, 48)]; c.save(); c.translate(0, by - 118); shp(c, X, rgb('#7d86a4'), 11); ln(c, [(-150, -70), (-40, -84)], 9, (1, 1, 1, .3)); ln(c, [(60, -60), (20, -10), (70, 24)], 7, (0, 0, 0, .4)); c.restore(); [ln(c, [J[q], (J[q][0]*1.05, by - 74)], 30, INK) or ln(c, [J[q], (J[q][0]*1.05, by - 74)], 20, WHITE) for q in ('nh', 'fh')]; circ(c, *J['head'], .080*h + 4, INK); circ(c, *J['head'], .080*h, WHITE); dust(c, 0, 0, t, t - u*BT, 10, 1, (.9, .75, .6, 1), 200, .7); c.restore()
# ---- 7. three fingers
def s_edge(c, t):
    k = (t - b(36))/BT; T0 = b(36) - .25*BT; hit = T0 + 1.73*BT; e = (t - hit)/BT
    if e < 0: z = K(k, [(0, 1.0), (1.4, 1.35)]); cx, cy = K(k, [(0, (-330., -400.)), (1.4, (-120., -560.))])
    else: z = lerp(1.9, 2.25, clamp(e/2.5)); cx, cy = -30., -640.
    sx, sy = shk(t, hit, 22, 6); sky(c, t, 'night', 'rise', .30 + .12*k, cy=cy, z=z); view(c, t, cx + sx, cy + sy, z); world(c, t, .30, (.12, .08, .25, .26), marks=[(y, 1.) for y in HT])
    if e < 0: leap(c, t, T0, H1 + 6, .92, 7, fall=False)
    else:                                                    # hanging: one hand slips, the other one stays
        sl = seg(k, 2.35, 2.5); r_ = 2.2*math.sin(t*50)*(1 - seg(k, 3.6, 4)); h = HY; sw = .10*math.sin((t - hit)*5.5)*math.exp(-.6*(t - hit)); y = H1 + (.46 + .27 + .335)*h + 8*sl; g = ease(seg(k, 3.35, 3.7)); p = P(hip=.46, lean=.02 + sw*.4, n=(.170, -.335), f=(lerp(lerp(.15, -.10, ease(sl)), .16, g), lerp(lerp(-.33, .24, ease(sl)), -.33, g)), nf=(.03 + sw, .02), ff=(-.08 + sw, .05), head=lerp(-.2, -.45, g)); J = you(c, -78 + r_*.5, y, p, t, .92, 1, 7, sh=False, lab=(-70, -56))
        (hx_, hy_) = J['nh']; [ln(c, [(hx_, hy_ - 2), (hx_ + 26, hy_ + 2 + 7*i)], 15, INK) for i in range(2)]; circ(c, hx_, hy_, 19, INK); circ(c, hx_, hy_, 14, WHITE); [ln(c, [(hx_, hy_ - 2), (hx_ + 26, hy_ + 2 + 7*i)], 8, WHITE) for i in range(2)]; debris(c, 0, H1 + 30, t, b(38.35), 9, 5, rgb('#7a84a6'), 200, 15, None, .9, -.3)
    c.restore(); e < 1 and rainy(c, t, .30*(1 - clamp(e)))
# ---- 8. up. and what is behind it
def pyramid(c, t, k, fall, see):
    """they stand on each other and none of them wants to be the one below"""
    f = ease(fall); XS = X2 - 210
    for i, (dx, lvl) in enumerate(((0, 0), (-118, 0), (-60, 1), (-250, 0), (-370, 0), (-500, 0))):
        x = XS + dx; j = .02*math.sin(t*9 + i*2)
        if lvl: y = lerp(-300, 0, ein(fall)); x = lerp(x, x - 60, f); p = blend(P(REACH, lean=.05 + j*2), P(hip=.10, lean=.3, n=(.28, .05), f=(.2, .1), nf=(.3, 0), ff=(-.2, 0), head=.3), f); face_ = 1
        else: y = 0; p = blend(P(hip=.42, lean=.22 + j, n=(.27, -.04), f=(.25, .03), nf=(.05, 0), ff=(-.2, 0), head=.3) if i < 2 else P(UP, n=(.12, -.30 + j), f=(.04, .3), head=-.5), P(UP, n=(.16, -.26 + j*3), f=(-.05, -.24 - j*3), head=-.35), ease(see) if i != 2 else 0); face_ = -1 if see > .3 else 1
        i != 2 or fall < .5 or True; they(c, x, y, p, t, -1 if i == 0 else i, face_, name='FRIEND' if i == 0 else None); y > -5 and shadow(c, x, 0, 400, .3)
def s_top(c, t):
    k = (t - D1)/BT; cx, cy, z = K(k, [(0, (-10., -820., 1.75)), (1.1, (120., -960., 1.30)), (2.2, (160., -950., 1.24)), (4.0, (1235., -900., .665)), (9, (1250., -880., .68))]); sx, sy = shk(t, D1, 26, 6); sky(c, t, 'rise', cy=cy, z=z, sun=(int(lerp(780, 260, ease((k - 2.2)/2))), 640)); view(c, t, cx + sx, cy + sy, z); world(c, t, .05, (1, .75, .5, .10), True, [(y, 1.) for y in HT]); pyramid(c, t, k, seg(k, 4.5, 4.95), 0.)
    X = K(k, [(0, 30.), (.9, 60.), (1.9, 60.), (3.9, 575.)]); p = seq(k, [(0, CROU), (.35, CROU), (.95, P(hip=.462, lean=-.04, n=(.10, .30), f=(-.10, .30), nf=(.09, 0), ff=(-.09, 0), head=-.18)), (2.0, P(hip=.462, lean=-.04, n=(.10, .30), f=(-.10, .30), nf=(.09, 0), ff=(-.09, 0), head=-.18)), (2.25, lambda q: gait(X, HY)), (3.8, lambda q: gait(X, HY)), (4.1, P(UP, head=.35))]); you(c, X, H1 - 6 + 40*(1 - eout(k/.35)), p, t, .95, 1, 7, h=lerp(HY, 450, clamp(k)), col=mixc(MUD, GOLD, clamp(k - .3)), sh=True); burst(c, 30, H1 - 200, t, D1, rgb('#ffe3a0'), 620, 24, 3, .4); dust(c, 20, H1, t, D1, 10, 2, (1, .9, .75, 1), 130, .7); c.restore()
# ---- 9. they point at his shoulders
def s_meet(c, t):
    k = (t - b(45.4))/BT; X = K(k, [(0, X1 + 150.), (.35, X1 + 190.), (.7, X1 + 190.), (3.3, X2 - 470.), (4.3, X2 - 470.)]); z = K(k, [(0, 1.15), (1, 1.2), (3.4, 1.42), (4.6, 1.5)]); cx = K(k, [(0, X1 + 420.), (1, X1 + 480.), (3.4, X2 - 420.), (4.6, X2 - 400.)]); sky(c, t, 'rise', cy=-380, z=z, sun=(260, 640)); view(c, t, cx + shk(t, b(45.4) + .3*BT, 22, 7)[0], -400, z); world(c, t, .05, (1, .75, .5, .10), True); y = lerp(H1, 0, ein(k/.32)) if k < .32 else 0
    pt = ease(seg(k, 2.4, 3.0)); XX = [X2 - 330, X2 - 215, X2 - 120, X1 + 330, X1 + 470, X1 + 620]
    for i, x in enumerate(XX):
        f_ = 1 if X > x else -1; near = clamp(1 - abs(X - x)/260.); p = P(UP, lean=-.05*near, n=(.22, .02 + .02*math.sin(t*9 + i)) if i < 3 else (.05, .32), f=(-.02, .32), head=.0); i < 3 and (p := blend(p, P(hip=.44, lean=.12, n=(.33, .02 + .03*math.sin(t*11 + i)), f=(.20, .18), nf=(.06, 0), ff=(-.07, 0), head=.05), pt)); they(c, x - 40*near*f_, 0, p, t, -1 if i == 0 else i, f_, name='FRIEND' if i == 0 else None); shadow(c, x, 0, 400, .35)
    p = P(hip=.30, lean=.45, n=(.1, .25), f=(-.1, .25), nf=(.14, 0), ff=(-.14, 0), head=.0) if k < .6 else gait(X, 450) if k < 3.3 else P(hip=.46, lean=-.02, n=(.05, .33), f=(-.04, .33), nf=(.05, 0), ff=(-.06, 0), head=lerp(0, -.42, ease(seg(k, 3.5, 4.1)))); J = you(c, X, y, p, t, .95, 1, 7, h=450, col=GOLD); dust(c, X1 + 190, 0, t, b(45.4) + .32*BT, 14, 3, (.9, .78, .66, 1), 200, .8)
    c.restore()
# ---- 10. he needs nobody's shoulders
def climbp(d, h):
    ph = d/(.80*h)
    def hold(p, up, S): p %= 1.; return up + S*(p/.5) if p < .5 else up + S*(1 - ease((p - .5)/.5))
    r = lambda p: .23 - .08*math.sin(PI*clamp(((p % 1) - .5)/.5)) if (p % 1) > .5 else .23
    return P(hip=.46, lean=.04 + .07*math.sin(2*PI*ph), n=(r(ph), hold(ph, -.32, .40)), f=(r(ph + .5), hold(ph + .5, -.32, .40)), nf=(r(ph + .5) - .02, -hold(ph + .5, -.36, .40)), ff=(r(ph) - .02, -hold(ph, -.36, .40)), head=-.35)
def s_climb(c, t):
    k = (t - b(50))/BT; d = K(k, [(0, 60.), (.25, 260.), (4.0, 1380.)], lin); y = -d; h = 450; cy = y - 210 - 40*k; z = lerp(1.35, 1.12, clamp(k/3.5)); sky(c, t, 'rise', cy=cy*.6, z=z, sun=(260, 640 + 40*k)); sx, sy = shks(t, [(b(50 + .5*i), 7, 10) for i in range(8)]); view(c, t, X2 - 150 + sx, cy + sy, z); world(c, t, .05, (1, .75, .5, .10), True); [they(c, X2 - 300 - 110*i, 0, P(UP, n=(.10, -.28 + .03*math.sin(t*8 + i)), f=(.0, .3), head=-.6), t, -1 if i == 0 else i, 1) for i in range(5)]
    [dust(c, X2 - 6, -K((x - b(50))/BT, [(0, 60.), (.25, 260.), (4.0, 1380.)], lin) - 420, t, x, 5, i, (.85, .82, .9, 1), 60, .5) for i, x in enumerate(b(50 + .5*j) for j in range(8))]; you(c, X2 - .235*h, y, climbp(d, h), t, .95, 1, 7, h=h, col=GOLD, sh=False); c.restore()
# ---- 11. now they have to learn it too
def s_end(c, t):
    k = (t - b(54))/BT; h = 450; w = seg(k, 2.0, 2.0001); wide = k >= 2.4
    if not wide: cx, cy, z = K(k, [(0, (X2 + 60., H2 - 150., 1.22)), (1.0, (X2 + 40., H2 - 140., 1.30)), (2.4, (X2 + 20., H2 - 110., 1.50))])
    else: u = ease((k - 2.4)/3.6); cx, cy, z = X2 - 170., lerp(-880., -900., u), lerp(.66, .70, u)
    sky(c, t, 'rise', 'day', .25*clamp(k/5), cy=-900 if not wide else -500, z=z, sun=(250, 620 if not wide else 480)); T0 = b(56.4) - .55*BT; hit = T0 + 1.73*BT; ld = T0 + 2.35*BT; sx, sy = shks(t, [(b(54), 14, 8), (ld, 12, 8)]); view(c, t, cx + sx, cy + sy, z); world(c, t, .05, (1, .75, .5, .10), True)
    X = K(k, [(0, X2 + 30.), (.5, X2 + 60.), (3.4, X2 + 60.), (5.6, X2 + 620.)], ease); st = P(hip=.462, lean=-.04, n=(.10, .30), f=(-.10, .30), nf=(.09, 0), ff=(-.09, 0), head=-.1); dw = P(UP, lean=.12, head=.60)
    p = seq(k, [(0, CROU), (.5, st), (1.0, st), (1.3, dw), (3.3, dw), (3.6, lambda q: gait(X, h))]); you(c, X, H2 - 6, p, t, .95, -1 if 1.0 < k < 3.45 else 1, 7, h=h, col=GOLD)
    if wide:
        c.save(); c.translate(X2, 0); hd = P(UP, n=(.05, .33), f=(-.03, .33), head=lerp(-.55, -.35, .5 + .5*math.sin(t*2))); [they(c, -560 - 125*i, 0, hd, t, i, 1) for i in range(4)]; t >= hit and (c.translate(0, 0), chalk(c, [(-520., 1.)])); fr_ = lambda: they(c, -240, 0, blend(blend(P(FALLP, hip=.12), SITB, 1.), P(UP, n=(.05, .33), f=(-.03, .33), head=-.6), ease(seg(k, 4.5, 5.1))), t, -1, 1, h=430, name='FRIEND'); (shadow(c, -240, 0, 400, .3), fr_()) if k > 4.4 else leap(c, t, T0, -520., .3, 0, who=lambda c_, x, y, p_, t_, m_, f_, n_, sh=None: (y > -5 and shadow(c_, x, 0, 400, .3), they(c_, x, y, p_, t_, -1, f_, h=430, name='FRIEND'))); dust(c, 30, -520, t, hit, 7, 2, (1, 1, 1, 1), 70, .5); dust(c, -200, 0, t, ld, 12, 5, (.9, .78, .66, 1), 150, .7); c.restore()
    c.restore()
SH = [(-1, s_hook), (b(6.7), s_friend), (b(10.2), s_alone), (b(12.5), s_try), (b(16.55), s_low), (D0, s_days), (b(36), s_edge), (D1, s_top), (b(45.4), s_meet), (b(50), s_climb), (b(54), s_end)]
draw = timed(shots(SH)); ED.HITS = []; ED.BEAT = BT; ED.DROP = D0; ED.END = b(36); ED.SPEED = lambda t: 0.
if __name__ == "__main__":
    m = sys.argv[1]
    if m == 'pv':
        T = [b(float(x)) for x in sys.argv[2].split(',')]; n = int(sys.argv[3]) if len(sys.argv) > 3 else 6; w = 1920//n; ims = []
        for t in T: im = cv2.resize(s2.frame(draw, t), (w, w*16//9), interpolation=cv2.INTER_AREA); cv2.putText(im, f'{t/BT:.1f}', (5, 18), 0, .55, (0, 255, 255), 2); ims.append(im)
        while len(ims) % n: ims.append(np.zeros_like(ims[0]))
        cv2.imwrite('/tmp/pv.jpg', np.vstack([np.hstack(ims[i:i + n]) for i in range(0, len(ims), n)]), [1, 88])
    if m == 'go': render(draw, DUR, '/home/claude/neon2/out3/L_v.mp4'); print('video ok')
