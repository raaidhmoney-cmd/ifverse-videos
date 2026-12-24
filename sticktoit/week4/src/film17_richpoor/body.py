"""the thin man whose lines grow"""
from props import *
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
        if d_ > .02: K_ = (.42, .50, .72, .50*d_); yy = lambda u: cx_(u)[1]; [ln(c, [(sg*S2*.06 + cx_(.3)[0], yy(.36)), (sg*S2*.45 + cx_(.3)[0], yy(.40)), (sg*S2*.84 + cx_(.3)[0], yy(.28))], .011*h, K_) for sg in (-1, 1)]; ln(c, [(cx_(.1)[0], yy(.10)), (cx_(.9)[0], yy(.88))], .009*h, K_); None
        ln(c, [sh, head], nk*h*1.5 + 9, INK); ln(c, [(sh[0], sh[1] + .055*h), head], nk*h*1.5, col); J = {}
        for sg, hk in ((-1, 'f'), (1, 'n')):
            s0 = (sh[0] + sg*S2*.92, sh[1] + .030*h); q = p[hk]; q = (q[0] + sg*.055*m*clamp(q[1]*5 - 1), q[1]); el, hn = ik(s0, (s0[0] + q[0]*h, s0[1] + q[1]*h), AL, AL, (-1 if q[1] > .25 else 1)*sg); limb_(c, [s0, el, hn], [ua, fa], col, h); r = wd(m, .013, .050)*h; m > .1 and (circ(c, *s0, r + 3, (*INK[:3], .0)), circ(c, *s0, r, col)); J[hk + 'h'] = hn
    else:
        far = mixc(col, (.30, .32, .42, 1), .50); s0 = (lerp(hip[0], sh[0], .92), lerp(hip[1], sh[1], .92)); leg = lambda q: ik(hip, (hip[0] + q[0]*h, -q[1]*h), LL, LL, -1); arm = lambda q: ik(s0, (s0[0] + q[0]*h, s0[1] + q[1]*h), AL, AL, 1); (kf, ff), (kn, nf), (ef, fh), (en, nh) = leg(p['ff']), leg(p['nf']), arm(p['f']), arm(p['n']); tw = lambda q, f_: (f_[0] + toe*math.cos(min(.9, q[1]*4)), f_[1] + toe*math.sin(min(.9, q[1]*4)))
        limb_(c, [hip, kf, ff, tw(p['ff'], ff)], [th, ca_, (.034, 0, .030)], far, h); limb_(c, [s0, ef, fh], [ua, fa], far, h)
        nx, ny = math.cos(ln_), math.sin(ln_); u_ = [0, .12, .30, .52, .75, 1.]; fr_ = [wd(m, .010, .030), wd(m, .013, .070), wd(m, .014, .084), wd(m, .013, .050), wd(m, .013, .042), wd(m, .014, .046)]; bk = [wd(m, .010, .046), wd(m, .013, .066), wd(m, .013, .062), wd(m, .013, .040), wd(m, .013, .036), wd(m, .014, .056)]; at = lambda u, w_: (lerp(sh[0], hip[0], u) + nx*w_*h, lerp(sh[1], hip[1], u) + ny*w_*h); pts = [at(u, w_) for u, w_ in zip(u_, fr_)] + [at(u, -w_) for u, w_ in list(zip(u_, bk))[::-1]]; c.set_line_join(cairo.LINE_JOIN_ROUND); c.move_to(*pts[0]); [c.line_to(*q) for q in pts[1:]]; c.close_path(); c.set_source_rgba(*INK); c.set_line_width(max(6.4, h*.017) + .012*h); c.stroke_preserve(); c.set_source_rgba(*col); c.fill_preserve(); c.set_line_width(.012*h); c.stroke(); d_ = clamp((m - .22)*1.6); d_ > .02 and ln(c, [at(.40, .078*m), at(.44, .030*m), at(.36, .0)], .011*h, (.42, .50, .72, .50*d_))
        ln(c, [sh, head], nk*h*1.5 + 9, INK); ln(c, [(lerp(sh[0], hip[0], .06), lerp(sh[1], hip[1], .06)), head], nk*h*1.5, col); limb_(c, [hip, kn, nf, tw(p['nf'], nf)], [th, ca_, (.034, 0, .030)], col, h); limb_(c, [s0, en, nh], [ua, fa], col, h); r = wd(m, .013, .054)*h; m > .1 and (circ(c, *s0, r, col)); J = dict(nh=nh, fh=fh)
    circ(c, *head, hr + max(3.2, h*.0085), INK); circ(c, *head, hr, col); shade(c, head[0] - hr*.3, head[1] - hr*.35, hr*.9, (1, 1, 1), .35); c.restore()
    label and text(c, label, x + face*head[0], y + head[1] - hr*1.8 + lab_dy, lsize, lab_col, sp=3)
    if a < 1: c.pop_group_to_source(); c.paint_with_alpha(a)
    f = lambda q: (x + face*q[0], y + q[1]); return dict(head=f(head), sh=f(sh), hip=f(hip), nh=f(J['nh']), fh=f(J['fh']))
def FP(**k): d = P(hip=.46, lean=0, n=(.05, .34), f=(-.05, .34), nf=(.09, 0), ff=(-.09, 0), head=0); d.update(k); return d
def FLEX(u=1., e=0.):
    x, y = (lerp(.05, .33, u*2), lerp(.34, .10, u*2)) if u < .5 else (lerp(.33, .15, u*2 - 1), lerp(.10, -.17 + e, u*2 - 1)); w = .09 + .03*u; return FP(n=(x, y), f=(-x, y), nf=(w, 0), ff=(-w, 0))
def dumb(c, x, y, s=1., an=0.): c.save(); c.translate(x, y); c.rotate(an); c.scale(s, s); ln(c, [(-52, 0), (52, 0)], 22, INK); ln(c, [(-52, 0), (52, 0)], 12, rgb('#cfd8ea')); [box(c, sg*62 - 20, -36, 40, 72, rgb('#38507e'), 9, INK, 7) for sg in (-1, 1)]; c.restore()
