"""THE WIND BLEW HIM AWAY. ONE YEAR LATER, HE DIDN'T MOVE. 16:9, 20 s, no subtitles. A thin man, and a mirror that shows who he can be."""
from props import *
import s2
SH1 = rgb('#c9d2e8')
def wd(m, a, z): return lerp(a, z, m)
def limb_(c, P_, W_, col, h, over=True):
    """P_ joints, W_ [(w at start, bulge, w at end)] per part, in units of h; smooth edges"""
    o = max(3.2, h*.0085); S_ = []
    for (a, b_), (w0, bg, w1) in zip(zip(P_, P_[1:]), W_): d_ = math.hypot(b_[0] - a[0], b_[1] - a[1]) or 1.; nx, ny = -(b_[1] - a[1])/d_, (b_[0] - a[0])/d_; S_.append([(lerp(a[0], b_[0], u), lerp(a[1], b_[1], u), nx, ny, h*(lerp(w0, w1, u) + bg*math.sin(PI*min(1, u*1.12)**.85))/2) for u in [q/14. for q in range(15)]])
    def pas(k, e, cc, dx=0., dy=0.):
        c.set_source_rgba(*cc)
        for Q in S_:
            c.new_path(); [c.line_to(x + nx*(r*k + e) + dx*r, y + ny*(r*k + e) + dy*r) for x, y, nx, ny, r in Q]; [c.line_to(x - nx*(r*k + e) + dx*r, y - ny*(r*k + e) + dy*r) for x, y, nx, ny, r in Q[::-1]]; c.close_path(); c.fill()
            for x, y, nx, ny, r in (Q[0], Q[-1]): c.new_sub_path(); c.arc(x + dx*r, y + dy*r, r*k + e, 0, 2*PI); c.fill()
    pas(1, o, INK); pas(1, 0, col); pas(.50, 0, mixc(col, (.30, .36, .58, 1), .15), .34, .18); pas(.62, 0, col, -.10, -.08)
def buff(c, x, y, h, p, m, front=True, face=1, col=WHITE, label=None, lab_col=W1, lsize=42, a=1., lab_dy=0, shadow_=True):
    """a stickman whose lines can grow into muscles: m = 0 a thread, 1 a champion. p as in man(); in front view hands are counted from each shoulder"""
    shadow_ and p['hip'] > .3 and shadow(c, x, y, h*(1 + .35*m), .42)
    if a < 1: c.push_group()
    c.save(); c.translate(x, y); c.scale(face, 1); hip = (p['hx']*h, -p['hip']*h); T = .30*h; ln_ = p['lean']; sh = (hip[0] + math.sin(ln_)*T, hip[1] - math.cos(ln_)*T); hd = ln_*.6 + p['head']; hr = .080*h; nk = wd(m, .016, .050); head = (sh[0] + math.sin(hd)*(hr*1.30 + nk*h*.5), sh[1] - math.cos(hd)*(hr*1.30 + nk*h*.5)); AL, LL = .185*h, .238*h
    ua, fa, th, ca_ = (wd(m, .026, .062), wd(m, 0, .052), wd(m, .022, .046)), (wd(m, .022, .050), wd(m, 0, .030), wd(m, .020, .030)), (wd(m, .030, .090), wd(m, 0, .030), wd(m, .026, .056)), (wd(m, .026, .052), wd(m, 0, .032), wd(m, .022, .034)); toe = .050*h
    if front:
        S2, Wa, Hp = wd(m, .020, .128)*h, wd(m, .013, .062)*h, wd(m, .016, .070)*h; ab, kb = p.get('ab', 1), p.get('kb', -1); L = []
        for sg, hk, fk in ((-1, 'f', 'ff'), (1, 'n', 'nf')):
            hp = (hip[0] + sg*Hp*.55, hip[1]); q = p[fk]; kn, ft = ik(hp, (hip[0] + q[0]*h + sg*Hp*.30, -q[1]*h), LL, LL, kb*sg); limb_(c, [hp, kn, ft, (ft[0] + sg*toe, ft[1])], [th, ca_, (.034, 0, .030)], col, h)
        u_ = [0, .10, .28, .50, .70, .86, 1.]; pr = [S2*.62, S2*1.0, S2*1.02, lerp(S2, Wa, .55), Wa, lerp(Wa, Hp, .8), Hp*.72]; cx_ = lambda u: (lerp(sh[0], hip[0], u), lerp(sh[1] - .012*h, hip[1] + .02*h, u)); c.move_to(cx_(0)[0] - pr[0], cx_(0)[1]); [c.line_to(cx_(u)[0] + w_, cx_(u)[1]) for u, w_ in zip(u_, pr)]; [c.line_to(cx_(u)[0] - w_, cx_(u)[1]) for u, w_ in list(zip(u_, pr))[::-1]]; c.close_path(); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgba(*INK); c.set_line_width(max(6.4, h*.017) + .012*h); c.stroke_preserve(); c.set_source_rgba(*col); c.fill_preserve(); c.set_line_width(.012*h); c.stroke()
        d_ = clamp((m - .22)*1.6)
        if d_ > .02: K_ = (.42, .50, .72, .75*d_); yy = lambda u: cx_(u)[1]; [ln(c, [(sg*S2*.06 + cx_(.3)[0], yy(.36)), (sg*S2*.45 + cx_(.3)[0], yy(.40)), (sg*S2*.84 + cx_(.3)[0], yy(.28))], .011*h, K_) for sg in (-1, 1)]; ln(c, [(cx_(.1)[0], yy(.10)), (cx_(.9)[0], yy(.88))], .009*h, K_); [ln(c, [(cx_(u)[0] - Wa*.62, yy(u)), (cx_(u)[0] + Wa*.62, yy(u))], .008*h, K_) for u in (.54, .67, .80)]
        ln(c, [sh, head], nk*h*1.5 + 9, INK); ln(c, [(sh[0], sh[1] + .055*h), head], nk*h*1.5, col); J = {}
        for sg, hk in ((-1, 'f'), (1, 'n')):
            s0 = (sh[0] + sg*S2*.92, sh[1] + .030*h); q = p[hk]; q = (q[0] + sg*.055*m*clamp(q[1]*5 - 1), q[1]); el, hn = ik(s0, (s0[0] + q[0]*h, s0[1] + q[1]*h), AL, AL, (-1 if q[1] > .25 else 1)*sg); limb_(c, [s0, el, hn], [ua, fa], col, h); r = wd(m, .013, .050)*h; m > .1 and (circ(c, *s0, r + 3, (*INK[:3], .0)), circ(c, *s0, r, col)); J[hk + 'h'] = hn
    else:
        far = mixc(col, (.30, .32, .42, 1), .50); s0 = (lerp(hip[0], sh[0], .92), lerp(hip[1], sh[1], .92)); leg = lambda q: ik(hip, (hip[0] + q[0]*h, -q[1]*h), LL, LL, -1); arm = lambda q: ik(s0, (s0[0] + q[0]*h, s0[1] + q[1]*h), AL, AL, 1); (kf, ff), (kn, nf), (ef, fh), (en, nh) = leg(p['ff']), leg(p['nf']), arm(p['f']), arm(p['n']); tw = lambda q, f_: (f_[0] + toe*math.cos(min(.9, q[1]*4)), f_[1] + toe*math.sin(min(.9, q[1]*4)))
        limb_(c, [hip, kf, ff, tw(p['ff'], ff)], [th, ca_, (.034, 0, .030)], far, h); limb_(c, [s0, ef, fh], [ua, fa], far, h)
        nx, ny = math.cos(ln_), math.sin(ln_); u_ = [0, .12, .30, .52, .75, 1.]; fr_ = [wd(m, .010, .030), wd(m, .013, .070), wd(m, .014, .084), wd(m, .013, .050), wd(m, .013, .042), wd(m, .014, .046)]; bk = [wd(m, .010, .046), wd(m, .013, .066), wd(m, .013, .062), wd(m, .013, .040), wd(m, .013, .036), wd(m, .014, .056)]; at = lambda u, w_: (lerp(sh[0], hip[0], u) + nx*w_*h, lerp(sh[1], hip[1], u) + ny*w_*h); pts = [at(u, w_) for u, w_ in zip(u_, fr_)] + [at(u, -w_) for u, w_ in list(zip(u_, bk))[::-1]]; c.set_line_join(cairo.LINE_JOIN_ROUND); c.move_to(*pts[0]); [c.line_to(*q) for q in pts[1:]]; c.close_path(); c.set_source_rgba(*INK); c.set_line_width(max(6.4, h*.017) + .012*h); c.stroke_preserve(); c.set_source_rgba(*col); c.fill_preserve(); c.set_line_width(.012*h); c.stroke(); d_ = clamp((m - .22)*1.6); d_ > .02 and ln(c, [at(.40, .078*m), at(.44, .030*m), at(.36, .0)], .011*h, (.42, .50, .72, .75*d_))
        ln(c, [sh, head], nk*h*1.5 + 9, INK); ln(c, [(lerp(sh[0], hip[0], .06), lerp(sh[1], hip[1], .06)), head], nk*h*1.5, col); limb_(c, [hip, kn, nf, tw(p['nf'], nf)], [th, ca_, (.034, 0, .030)], col, h); limb_(c, [s0, en, nh], [ua, fa], col, h); r = wd(m, .013, .054)*h; m > .1 and (circ(c, *s0, r, col)); J = dict(nh=nh, fh=fh)
    circ(c, *head, hr + max(3.2, h*.0085), INK); circ(c, *head, hr, col); shade(c, head[0] - hr*.3, head[1] - hr*.35, hr*.9, (1, 1, 1), .35); c.restore()
    label and text(c, label, x + face*head[0], y + head[1] - hr*1.8 + lab_dy, lsize, lab_col, sp=3)
    if a < 1: c.pop_group_to_source(); c.paint_with_alpha(a)
    f = lambda q: (x + face*q[0], y + q[1]); return dict(head=f(head), sh=f(sh), hip=f(hip), nh=f(J['nh']), fh=f(J['fh']))
def FP(**k): d = P(hip=.46, lean=0, n=(.05, .34), f=(-.05, .34), nf=(.09, 0), ff=(-.09, 0), head=0); d.update(k); return d
def FLEX(u=1., e=0.):
    x, y = (lerp(.05, .33, u*2), lerp(.34, .10, u*2)) if u < .5 else (lerp(.33, .15, u*2 - 1), lerp(.10, -.17 + e, u*2 - 1)); w = .09 + .03*u; return FP(n=(x, y), f=(-x, y), nf=(w, 0), ff=(-w, 0))
CH2 = rgb('#8fd06a')
def bigs(c, t, x0, laugh=1., y=20, a=1.):
    """the loud ones"""
    for i, (dx, col, nm) in enumerate(((0, CHC, 'CHAMP'), (190, RICHC, None), (350, CH2, None))): la = laugh*(1 + .2*math.sin(i)); buff(c, x0 + dx, y - 22*(i == 1), 480 - 20*i, P(STAND, lean=-.14*la, n=(.24, .06 + .05*math.sin(t*19 + i)), f=(.08, .18), head=-.20*la + .10*math.sin(t*23 + i)*la), .80 - .15*(i == 1), False, -1, col, nm, mixc(col, W1, .6), a=a)
MX, MW, MH = 0., 330., 790.
def mirror_(c, t, who=None, tint=1.):
    """the big mirror; who(c) paints inside the glass"""
    box(c, MX - MW - 34, -MH - 44, 2*MW + 68, MH + 34, rgb('#c8963e'), 14, INK, 13); box(c, MX - MW - 14, -MH - 24, 2*MW + 28, MH - 6, rgb('#8a6424'), 6, INK, 7); c.save(); c.rectangle(MX - MW, -MH - 10, 2*MW, MH - 34); c.clip(); vgrad(c, MX - MW, -MH - 10, 2*MW, MH, [(0, rgb('#22335f')), (.8, rgb('#4b6499')), (.801, rgb('#76859f')), (1, rgb('#8d97ab'))]); shade(c, MX, -420, 520, (.75, .88, 1), .28); who and who(c)
    [poly(c, [(MX + q, -MH - 10), (MX + q + 60, -MH - 10), (MX + q - 330, 0), (MX + q - 430, 0)], (1, 1, 1, .10)) for q in (-60, 70, 330)]; c.restore(); ln(c, [(MX - MW, -44), (MX + MW, -44)], 6, INK)
def wall(c, m, t, cx, z, lamp=1.):
    """the gym without its window: a plain bright wall, floor"""
    gym(c, m, t, cx + 9000, z, lamp) if False else None; x0, x1 = cx - W/2/z - 200, cx + W/2/z + 200; k = 0. if m != 'night' else .42*(1 - .6*lamp); q = lambda s: dk(rgb(s), k); vgrad(c, x0, -1700, x1 - x0, 1700, [(0, q('#26345c')), (.6, q('#40548a')), (1, q('#4e649c'))]); [box(c, 210*i + 105*(r_ % 2), -100*r_ - 96, 196, 84, (1, 1, 1, .035), 6) for r_ in range(17) for i in range(int(x0//210) - 1, int(x1//210) + 2) if (r_*7 + i*13) % 5 == 0]; box(c, x0, -26, x1 - x0, 26, q('#1b2440'), 0, INK, 6)
    vgrad(c, x0, 0, x1 - x0, 1300, [(0, q('#7a5f48')), (.25, q('#5c4636')), (1, q('#1c1613'))]); ln(c, [(x0, 0), (x1, 0)], 9, INK); [ln(c, [(X, 4), (X*1.0 + (X - cx)*.5, 420)], 4, (0, 0, 0, .18)) for X in np.arange(math.floor(x0/170)*170, x1, 170)]
def dumb(c, x, y, s=1., an=0.): c.save(); c.translate(x, y); c.rotate(an); c.scale(s, s); ln(c, [(-52, 0), (52, 0)], 22, INK); ln(c, [(-52, 0), (52, 0)], 12, rgb('#cfd8ea')); [box(c, sg*62 - 20, -36, 40, 72, rgb('#38507e'), 9, INK, 7) for sg in (-1, 1)]; c.restore()
def door_(c, x, o):
    """a double door at the right; o 0..1 open"""
    box(c, x - 20, -720, 380, 726, rgb('#1a2342'), 6, INK, 13); o > .02 and (box(c, x, -700, 340, 702, (.80, .93, 1, 1)), shade(c, x + 170, -360, 560, (.8, .93, 1), .45*o)); w_ = 340*(1 - .90*o); box(c, x + 340 - w_, -700, w_, 702, rgb('#c08a3c'), 4, INK, 10); w_ > 120 and box(c, x + 340 - w_ + 60, -600, w_ - 120, 180, rgb('#9fd0f0'), 6, INK, 7)
def gust(c, t, t0, T, x0=-1500, x1=900):
    u = (t - t0)/T
    if not 0 < u < 1: return
    r = random.Random(3); a = math.sin(PI*min(1, u*1.3)) if u < .77 else (1 - u)/.23*.7
    for i in range(26): v = r.uniform(1500, 2900); X = x1 + 300 - v*(t - t0) - r.uniform(0, 900) + 900*r.random(); Y = r.uniform(-880, 60); L = r.uniform(160, 520); w_ = 26*math.sin(X*.006 + i); ln(c, [(X + L*q/6., Y + w_*math.sin(q*1.1 + t*9)) for q in range(7)], r.uniform(4, 10), (.90, .97, 1, .75*a))
    for i in range(14): X = x1 - (900 + 130*i)*(t - t0)*1.5 + 80*i; Y = -300 - 40*i + 130*math.sin(t*8 + i); c.save(); c.translate(X, Y); c.rotate(t*(7 + i)); box(c, -24, -16, 48, 32, (1, 1, .96, a), 2, (*INK[:3], a), 4); c.restore()
# ---- 1. the wind
KI = b(.8)
def s_hook(c, t):
    o = eout(seg(t, KI, KI + .10)); sx, sy = shks(t, [(KI, 24, 7), (b(3.4), 26, 6)]); cx, z = K(t, [(0, 430.), (KI + .1, 400.), (b(3.4), -420.), (b(5), -400.)]), K(t, [(0, 1.18), (KI, 1.14), (b(2.2), .98), (b(5), 1.10)]); view(c, t, cx + sx, -340 + sy, z); wall(c, 'day', t, cx, z); door_(c, 760, o); mx = -1180.; box(c, mx - 60, -800, 120, 800, rgb('#8a9cc4'), 6, INK, 12) if False else None
    if o > .3: bigs(c, t, 900, .0 if t < b(2.6) else 1., 30)
    fl = clamp((t - KI - .08)/(b(3.4) - KI - .08)); X = lerp(250, -900, ein(min(1, fl*1.0))**.62 if fl > 0 else 0); 
    if fl <= 0: buff(c, 250, 40, Hm, FP(n=(.04, .34), f=(-.04, .34), head=.04*math.sin(t*3)), 0., True, 1, WHITE, 'YOU')
    elif fl < 1: Y = -330*math.sin(PI*min(1, fl*.92))**.8 - 40; c.save(); c.translate(X, Y - 160); c.rotate(-fl*9.4); w_ = .10*math.sin(t*34); buff(c, 0, 200, Hm, P(hip=.46, lean=w_, n=(.30, -.10 + w_), f=(-.26, -.12 - w_), nf=(.12, .10 + w_), ff=(-.20, .06), head=.2), 0., False, 1, shadow_=False); c.restore(); text(c, 'YOU', X, Y - 420, 42, W1, sp=3)
    else: v = seg(t, b(3.4), b(4.4)); box(c, -1010, -900, 30, 900, (0, 0, 0, 0)); c.save(); c.translate(-905, lerp(-330, -20, ein(v))); c.rotate(lerp(0, -.5, v)); c.scale(lerp(.62, 1, v), lerp(1.12, 1, v)); buff(c, 0, 200*(1 - v) + 30*v, Hm, FP(n=(.16, -.14), f=(-.16, -.14), nf=(.18, .0), ff=(-.18, .0)), 0., True, 1, shadow_=False); c.restore(); text(c, 'YOU', -905, lerp(-600, -420, v), 42, W1, sp=3); burst(c, -905, -330, t, b(3.4), W1, 420, 18, 2, .4)
    gust(c, t, KI, 1.25); c.restore()
# ---- 2. only he can see it
def s_mirror(c, t):
    q = (t - b(5))/BT; up = ease(seg(q, .1, 1.)); fx = ease(seg(q, 3.2, 3.8)); lk = ease(seg(q, 1.5, 1.9))*(1 - ease(seg(q, 2.5, 2.9))); cx, z = lerp(-60, 0, ease(q/6)), K(q, [(0, 1.05), (2, 1.12), (6, 1.42)]); view(c, t, cx, lerp(-380, -400, ease(q/6)), z); wall(c, 'day', t, cx, z); pb = lambda big: P(FLEX(fx, .02*math.sin(t*9)), hip=lerp(.25, .46, up), nf=(lerp(.17, .11, up), 0), ff=(-lerp(.17, .11, up), 0), head=.30*lk)
    mirror_(c, t, lambda c: buff(c, 60, -46, 600*lerp(.96, 1, up), P(pb(1), head=0), 1., True, 1, shadow_=False)); shade(c, 60, -420, 420, (1, .9, .6), .18*seg(q, 1, 2)); buff(c, -215, 120, 440, pb(0), 0., True, 1, WHITE, 'YOU'); burst(c, 60, -420, t, b(8.7), (1, .92, .6, 1), 700, 26, 4, .45); c.restore()
def s_laugh(c, t):
    q = (t - b(11))/BT; z = lerp(1.0, 1.10, q/3); view(c, t, 170, -380, z); wall(c, 'day', t, 170, z); e = .02*math.sin(t*9); mirror_(c, t, lambda c: buff(c, 40, -46, 560, FLEX(1, e), 0., True, 1, shadow_=False)); buff(c, -190, 110, 440, FLEX(1, e), 0., True, 1, WHITE, 'YOU'); bigs(c, t, 520, 1., 60); c.restore()
def bar_(c, x, y, L=230, r=0., s=70): c.save(); c.translate(x, y); c.rotate(r); ln(c, [(-L, 0), (L, 0)], 21, INK); ln(c, [(-L, 0), (L, 0)], 12, rgb('#cfd8ea')); [box(c, sg*(L - 26) - 17, -s, 34, 2*s, rgb('#38507e'), 9, INK, 8) for sg in (-1, 1)]; c.restore()
def s_try(c, t):                                             # the smallest plates in the room
    q = (t - b(14))/BT; dn = ein(seg(q, .9, 1.35)); sx, sy = shk(t, b(15.35), 18, 8); view(c, t, 0 + sx, -330 + sy, lerp(1.12, 1.2, q/4)); wall(c, 'day', t, 0, 1.12); up = lerp(0, 1, back(seg(q, .2, .8))); pt = ease(seg(q, 2.2, 2.6)); R = FP(hip=.46, n=(.13, -.31), f=(-.13, -.31)) if pt < .5 else FP(n=(.05, .34), f=(-.27, .02), head=0)
    def ref(c): buff(c, 60, -46, 590, R, 1., True, 1, shadow_=False); bar_(c, 60, -760 if pt < .5 else -90, 250)
    mirror_(c, t, ref)
    if dn < .02: r_ = 5*math.sin(t*61); buff(c, -200, 110, 440, FP(hip=.44, n=(.09 + .01*r_/5, lerp(.1, -.14, up)), f=(-.09, lerp(.1, -.14, up))), 0., True, 1, WHITE, 'YOU'); bar_(c, -200 + r_, lerp(-120, -250, up), 190, .03*r_, 44)
    else: buff(c, -200, 100, 440, P(LYING, hip=.03, lean=-1.5, n=(-.3, -.05), f=(-.2, .05), nf=(.44, .02), ff=(.42, .05)), 0., False, 1, WHITE, 'YOU', lab_dy=-10); bar_(c, -290, lerp(-230, 40, dn), 190, .05*(1 - dn), 44); dust(c, -290, 90, t, b(15.35), 14, 4, (.85, .8, .75, 1), 130)
    c.restore()
# ---- 3. work
MT = lambda t: .04 + .34*seg(t, b(18), b(28))
def s_work(c, t):
    k = int((t - b(18))/(2*BT) + 1e-6); q0 = b(18 + 2*k); q = (t - q0)/BT; e = t - q0; m = MT(t); sx, sy = shk(t, q0, 12, 9); osc = .5 - .5*math.cos(q*PI*2)
    if k == 0: z = lerp(1.35, 1.45, q/2); view(c, t, 40 + sx, -190 + sy, z); wall(c, 'night', t, 40, z, .6); buff(c, 100, 40, Hm, P(hip=lerp(.115, .20, osc), lean=lerp(1.50, 1.22, osc), n=(lerp(.10, .14, osc), lerp(.10, .30, osc)), f=(lerp(.06, .10, osc), lerp(.10, .30, osc)), nf=(-.45, .02), ff=(-.44, .02), head=-.55), m, False, 1, WHITE, 'YOU')
    elif k == 1:                                             # he eats like he means it
        view(c, t, 0 + sx, -230 + sy, lerp(1.5, 1.6, q/2)); wall(c, 'day', t, 0, 1.5); buff(c, -40, 60, 470, P(hip=.30, lean=.16, n=(lerp(.26, .16, osc), lerp(.12, -.16, osc)), f=(.24, .14), nf=(.2, 0), ff=(.1, 0), head=.10 - .15*osc), m, False, 1, WHITE, 'YOU'); box(c, -260, -120, 700, 26, rgb('#c98a4c'), 6, INK, 10); box(c, -250, -96, 680, 300, rgb('#7c5232'), 0, INK, 9); g = 1 - seg(q, .2, 1.8); shp(c, [(80, -196), (330, -196), (290, -124), (120, -124)], W1, 9); [circ(c, 118 + 30*(i % 7), -198 - 18*(i//7) - 6*(i % 2), 19*(g if i > 3 else 1) + 1, INK) or circ(c, 118 + 30*(i % 7), -198 - 18*(i//7) - 6*(i % 2), 15*(g if i > 3 else 1), W1) for i in range(14)]; [(circ(c, -190 + 62*i, -146, 26, INK), circ(c, -190 + 62*i, -146, 20, rgb('#fff1d8'))) for i in range(3)]; box(c, 372, -214, 50, 92, rgb('#eaf4ff'), 8, INK, 7)
    elif k == 2: X = 980*e; view(c, t, X + 60 + sx, -300 + sy, 1.15); road(c, 'rise', X + 60, -300, 1.15); buff(c, X, 40, Hm, P(gait(X, Hm, True), lean=.30), m, False, 1, WHITE, 'YOU'); spd(c, t, .2)
    elif k == 3:                                             # curls, with the mirror
        view(c, t, 0 + sx, -390 + sy, lerp(1.1, 1.2, q/2)); wall(c, 'night', t, 0, 1.1, 1.); cu = lambda s: FP(n=(.06 + .08*s, .30 - .36*s), f=(-.06 - .08*(1 - s), .30 - .36*(1 - s)), nf=(.11, 0), ff=(-.11, 0))
        def ref(c): J = buff(c, 60, -46, 590, cu(osc), 1., True, 1, shadow_=False); dumb(c, *J['nh'], 1.3); dumb(c, *J['fh'], 1.3)
        mirror_(c, t, ref); J = buff(c, -215, 120, 450, cu(osc), m, True, 1, WHITE, 'YOU'); dumb(c, *J['nh'], .8); dumb(c, *J['fh'], .8)
    else:                                                    # sleep
        z = lerp(1.3, 1.4, q/2); view(c, t, -40 + sx, -230 + sy, z); wall(c, 'night', t, -40, z, 0.); c.save(); c.translate(0, -30); box(c, -420, -80, 760, 74, rgb('#e9eefb'), 20, INK, 10); box(c, -420, -30, 760, 60, rgb('#4f6fae'), 8, INK, 10); buff(c, -80, -76, Hm, P(hip=.05, lean=-1.52, n=(-.1, .10), f=(-.05, .1), nf=(.44, .03), ff=(.42, .04), head=0), m, False, 1, WHITE, None, shadow_=False); br = 8*math.sin(t*4); shp(c, [(-150, -112 - br), (330, -96), (346, -30), (-160, -30)], rgb('#ffb347'), 10); c.restore(); [text(c, 'Z', -170 + 60*i + 20*q, -230 - 70*i - 40*q, 60 + 26*i, W1, font="Anton", a=clamp(q*2 - i*.5)) for i in range(3)]
    c.restore(); flash(c, t, q0, .14, .07)
# ---- 4. the mirror is empty
def s_empty(c, t):
    q = (t - b(28))/BT; go = ease(seg(q, .5, 1.9)); st_ = seg(q, 3.0, 3.5); bk = ease(seg(q, 3.3, 4.2)); gl = ease(seg(q, 4.4, 5.6)); X = lerp(-150, -560, go) + 330*bk; cx, z = K(q, [(0, -40.), (2, -230.), (4.2, -90.), (6, 0.)]), K(q, [(0, 1.12), (2, 1.08), (6, 1.34)]); view(c, t, cx, -380, z); wall(c, 'night', t, cx, z, .35); fade = 1 - ease(seg(q, .1, 1.1))
    def ref(c):
        fade > .02 and buff(c, 60, -46, 590, FP(head=.1), 1., True, 1, a=fade*.9, shadow_=False)
        if gl > .02: c.push_group(); J = buff(c, 60, -46, 590, FP(n=(.12, .02), f=(-.05, .34)), 1., True, 1, shadow_=False); dumb(c, *J['nh'], 1.3); c.pop_group_to_source(); c.paint_with_alpha(gl*(.55 + .25*math.sin(t*30)*(1 - gl)))
    mirror_(c, t, ref); dumb(c, -330, 96, .9)
    if q < 3.2 or bk < .02: buff(c, X, 100, 440, P(gait(-X, 440), lean=.24, head=.5) if go < 1 else P(STAND, lean=.12, head=lerp(.5, 0, ease(seg(q, 2.2, 2.7)))), .38, False, -1, WHITE, 'YOU')
    elif bk < 1: buff(c, X, 100, 440, gait(X, 440), .38, False, 1, WHITE, 'YOU')
    else: J = buff(c, -230, 110, 440, FP(n=(lerp(.05, .12, ease(seg(q, 4.2, 4.9))), lerp(.34, .02, ease(seg(q, 4.2, 4.9)))), f=(-.05, .34)), .38, True, 1, WHITE, 'YOU'); dumb(c, *J['nh'], .9)
    c.restore(); gloom(c, .10)
# ---- 5. a year in six beats
def s_grow(c, t):
    k = (t - b(34))/BT; i = int(k); u = k - i; m = lerp(.38, 1., clamp((i + eout(clamp(u*2.2)))/6.)); md = ('night', 'day', 'night', 'day', 'night', 'day')[min(5, i)]; sx, sy = shk(t, b(34 + i), 20, 9); z = lerp(1.18, 1.32, k/6); view(c, t, sx, -300 + sy, z); wall(c, md, t, 0, z, 1.); h = lerp(440, 500, m); s_ = back(clamp(u*2.6)); W_ = i//1 + 1
    def B(y, r=0.): barbell(c, 0, y, [''] * min(4, 1 + i//2), 10 + 6*i, r)
    if i % 2 == 0: by = lerp(.62, 1.16, s_)*h; B(-by + 40); J = buff(c, 0, 40, h, FP(hip=lerp(.36, .46, clamp(s_)), n=(lerp(.12, .10, s_), lerp(.0, -.33, s_)), f=(-lerp(.12, .10, s_), lerp(.0, -.33, s_)), nf=(.14, 0), ff=(-.14, 0)), m, True, 1, WHITE, 'YOU', lab_dy=-0)
    else: buff(c, 0, 40, h, FLEX(1, .05*(1 - s_)), m, True, 1, WHITE, 'YOU')
    burst(c, 0, -330, t, b(34 + i), (1, .92, .6, 1), 640, 22, i, .34); c.restore(); flash(c, t, b(34 + i), .22, .08)
def plates_ok(): pass
# ---- 6. now they are the same
def s_same(c, t):
    q = (t - b(40))/BT; z = lerp(1.16, 1.36, ease(q/3)); view(c, t, 0, -390, z); wall(c, 'day', t, 0, z); f1 = eout(seg(q, .5, .9))*(1 - ease(seg(q, 2.1, 2.6))); fx = ease(seg(q, 2.1, 2.6)); mirror_(c, t, lambda c: buff(c, 110, -40, 560, FP(n=(.05 + .09*fx, .34 - .5*fx), f=(-lerp(.05, .20, f1) - .09*fx, lerp(.34, .10, f1) - .26*fx*1.9)) if fx < .02 else FLEX(fx), 1., True, 1, shadow_=False)); buff(c, -215, 120, 530, FP(n=(lerp(.05, .22, f1), lerp(.34, .02, f1)), f=(-.05, .34)) if fx < .02 else FLEX(fx), 1., True, 1, WHITE, 'YOU'); burst(c, -38, -370, t, b(40.8), (1, .92, .6, 1), 460, 24, 4, .4); c.restore()
# ---- 7. the same door, the same wind
K2 = b(43.7)
def s_wind(c, t):
    o = eout(seg(t, K2, K2 + .10)); q = t - K2; sx, sy = shk(t, K2, 24, 6); cat = b(46.6); cx, z = K(t, [(b(43), 330.), (K2 + .2, 300.), (b(46), 120.), (b(48), -20.), (b(50), -40.)]), K(t, [(b(43), 1.02), (b(46), .98), (b(50), 1.24)]); view(c, t, cx + sx, -360 + sy, z); wall(c, 'day', t, cx, z); door_(c, 760, o); X = -40.
    for i, (dx, col, nm) in enumerate(((520, CHC, 'CHAMP'), (330, RICHC, None), (690, CH2, None))):   # the loud ones fly now
        if q < .1: buff(c, dx, 24 - 18*i, 480, P(STAND, n=(.1, .2), f=(.05, .25)), .72, False, -1, col, nm, mixc(col, W1, .6))
        else: e = q - .1 - .05*i; e = max(0, e); Xb = dx - 1500*e**1.25; Yb = -420*math.sin(min(PI, e*2.7)); c.save(); c.translate(Xb, Yb - 190); c.rotate(-e*7.5); buff(c, 0, 220, 480, P(hip=.46, lean=.05, n=(.3, -.15), f=(-.28, -.1), nf=(.18, .1), ff=(-.2, .05)), .72, False, 1, col, shadow_=False); c.restore()
    g = ease(seg(t, b(45.7), cat)); dn = ease(seg(t, b(47.1), b(47.6))); gv = ease(seg(t, b(47.8), b(48.3))); tk = ease(seg(t, b(48.8), b(49.1))); hx_, hy_ = (lerp(.06, .33, g), lerp(.34, -.12, g)); hx_, hy_ = (lerp(hx_, .30, dn), lerp(hy_, .16, dn)); w_ = .010*math.sin(t*31)*(q > 0)*(t < b(46.4))
    J = buff(c, X, 60, 540, FP(n=(hx_, hy_), f=(-.19, .17), nf=(.13, 0), ff=(-.13, 0), head=.10*g + w_), 1., True, 1, WHITE, 'YOU'); kx, ky = lerp(1250, J['nh'][0] + 26, clamp((t - b(45.1))/(cat - b(45.1)))), lerp(-520, J['nh'][1], clamp((t - b(45.1))/(cat - b(45.1))))
    if b(45.1) < t < b(47.6): fl_ = t < cat; c.save(); c.translate(kx, ky); c.rotate(-(t - cat)*8 if fl_ else .5*math.sin((t - cat)*9)*math.exp(-(t - cat)*3)*(1 - dn)); buff(c, 0, 265, 350, P(hip=.46, lean=.05, n=(.2, -.2), f=(-.2, -.2), nf=(.1, .1*(1 - dn)), ff=(-.12, .05*(1 - dn))), 0., False, -1, rgb('#ffcb3d'), shadow_=False); c.restore()
    elif t >= b(47.6): Jk = buff(c, X + 330, 74, 350, P(STAND, hip=.46 - .10*tk, lean=.04 + .34*tk, head=-.30 + .1*tk, n=(lerp(.10, .22, gv), lerp(.28, .02, gv) + .30*tk)), 0., False, -1, rgb('#ffcb3d'), 'NEW BOY', rgb('#ffe6a0'), 34); gv > .1 and dumb(c, lerp(J['nh'][0] + 10, Jk['nh'][0] - 6, clamp(tk*1.2)), lerp(J['nh'][1], Jk['nh'][1], clamp(tk*1.2)), .62*back(clamp(gv)))
    burst(c, *J['nh'], t, cat, (1, .92, .6, 1), 300, 18, 3, .35); gust(c, t, K2, 1.7); c.restore()
SH = [(-1, s_hook), (b(5), s_mirror), (b(11), s_laugh), (b(14), s_try), (b(18), s_work), (b(28), s_empty), (b(34), s_grow), (b(40), s_same), (b(43), s_wind)]
draw = timed(shots(SH)); ED.HITS = []; ED.BEAT = BT; ED.DROP = b(18); ED.END = b(28); ED.SPEED = lambda t: 0.
if __name__ == "__main__":
    m = sys.argv[1]
    if m == 'pv':
        T = [b(float(x)) for x in sys.argv[2].split(',')]; n = int(sys.argv[3]) if len(sys.argv) > 3 else 4; w = 1920//n; ims = []
        for t in T: im = cv2.resize(s2.frame(draw, t), (w, w*9//16), interpolation=cv2.INTER_AREA); cv2.putText(im, f'{t/BT:.1f}', (5, 18), 0, .55, (0, 255, 255), 2); ims.append(im)
        while len(ims) % n: ims.append(np.zeros_like(ims[0]))
        cv2.imwrite('/tmp/pv.jpg', np.vstack([np.hstack(ims[i:i + n]) for i in range(0, len(ims), n)]), [1, 88])
    if m == 'go': render(draw, DUR, '/home/claude/neon2/out3/S_v.mp4'); print('video ok')
