"""SHE ONLY CAME AT 2 AM. 16:9, 60 s, phonk from the first second (ELECTROSOULS, drop at 30.0). Every cut sits on a beat."""
from kit import *
_f = open('/home/claude/neon2/lust/film.py').read()
exec(_f[_f.index("DUR = 121."):_f.index("# ================= ACT 1")], globals())
def grab(a, b): exec(_f[_f.index(a):_f.index(b, _f.index(a) + 5)], globals())
grab("def star(", "def post_("); grab("def bag(", "def umbrella(")
DUR = 60.; BT = .46893; b = lambda k: 30. + k*BT
PK = rgb('#ff2f86'); PKD = rgb('#5c0f45'); PKL = rgb('#ff9ac6'); VOID = rgb('#12030e'); WARM = rgb('#ffc94a')
def bl(t, s=0.): return .06 if (t + s) % 2.9 < .10 else 1.
def cap(c, t, parts, t0, t1, y=965, size=72):
    return
    a = min(seg(t, t0, t0 + .08), 1 - seg(t, t1 - .12, t1))
    if a <= 0: return
    c.select_font_face("Montserrat", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size); ws = [sum(c.text_extents(ch)[4] + 1.5 for ch in s_) for s_, _ in parts]; x = W/2 - sum(ws)/2; k = lerp(.88, 1, back(seg(t, t0, t0 + .18)))
    for (s_, col), w in zip(parts, ws): text(c, s_, W/2 + (x + w/2 - W/2)*k, y, size, col, sp=1.5, out=.085, a=a, scale=k); x += w
w_ = (1, 1, 1, 1)
# ---------- she ----------
def glove(c, x, y, an, s, curl=0., col=PK, t=0., spread=1., point=False):
    """a long gloved hand; an = direction of the fingers"""
    c.save(); c.translate(x, y); c.rotate(an); c.scale(s, s); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    F_ = [(-16, .92, -.10), (-5, 1.08, -.03), (7, 1.0, .05), (17, .80, .14)]
    for ps, (ww, cc) in enumerate(((15.5, INK), (9.5, col))):
        for i, (oy, L, sp) in enumerate(F_):
            cu = curl[i] if isinstance(curl, (list, tuple)) else curl; a1 = sp*spread + .25*cu; a2 = a1 + 1.25*cu; a3 = a2 + 1.15*cu; p = [(18, oy)]
            for a_, l_ in ((a1, 25*L), (a2, 19*L), (a3, 14*L)): p.append((p[-1][0] + math.cos(a_)*l_, p[-1][1] + math.sin(a_)*l_))
            c.set_line_width(ww); c.set_source_rgba(*cc); c.move_to(*p[0]); [c.line_to(*q) for q in p[1:]]; c.stroke()
        c.set_line_width(ww + 1); c.set_source_rgba(*cc); c.move_to(2, -14); c.curve_to(8, -34, 18, -38, 30, -36 + 10*(curl[0] if isinstance(curl, (list, tuple)) else curl)); c.stroke()
        c.set_line_width(ww + 22); c.set_source_rgba(*cc); c.move_to(4, -4); c.line_to(16, 2); c.stroke()
    c.set_source_rgba(1, 1, 1, .28); c.set_line_width(5); c.move_to(2, -12); c.line_to(16, -10); c.stroke(); c.restore()
def armto(c, x0, y0, x1, y1, w, t=0., bend=0., col=PK, s=1., curl=.3, an=None):
    """one arm of light, from the phone to where it wants to be"""
    mx, my = (x0 + x1)/2 - (y1 - y0)*bend, (y0 + y1)/2 + (x1 - x0)*bend; d = math.atan2(y1 - my, x1 - mx) if an is None else an; c.set_line_cap(cairo.LINE_CAP_ROUND)
    for ww, cc in ((w + 11, INK), (w, mixc(col, PKD, .25)), (w*.42, mixc(col, (1, 1, 1, 1), .22))): c.set_line_width(ww); c.set_source_rgba(*cc); c.move_to(x0, y0); c.curve_to(lerp(x0, mx, .7), lerp(y0, my, .7), lerp(x1, mx, .7), lerp(y1, my, .7), x1, y1); c.stroke()
    glove(c, x1, y1, d, s*w/34., curl, col)
def maskd(c, x, y, r_, rot=0., crack=0., a=1.):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(r_, r_); c.move_to(0, -1.05); c.curve_to(.78, -1.05, .95, -.1, .62, .55); c.curve_to(.42, .95, .15, 1.14, 0, 1.14); c.curve_to(-.15, 1.14, -.42, .95, -.62, .55); c.curve_to(-.95, -.1, -.78, -1.05, 0, -1.05); c.close_path()
    g = cairo.LinearGradient(-.8, -1, .8, 1); g.add_color_stop_rgba(0, 1, 1, 1, a); g.add_color_stop_rgba(.55, 1, .93, .96, a); g.add_color_stop_rgba(1, .93, .70, .82, a); c.set_source(g); c.fill_preserve(); c.set_source_rgba(*INK[:3], a); c.set_line_width(.075); c.stroke(); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for s_ in (-1, 1):
        c.set_line_width(.085); c.new_sub_path(); c.arc(s_*.34, -.20, .21, .15*PI, .85*PI); c.stroke(); c.set_line_width(.05)
        for q in (.18, .38, .62, .82): a_ = PI*q; c.move_to(s_*.34 + .21*math.cos(a_), -.20 + .21*math.sin(a_)); c.line_to(s_*.34 + .31*math.cos(a_), -.20 + .31*math.sin(a_)); c.stroke()
        c.set_line_width(.045); c.new_sub_path(); c.arc(s_*.36, -.42, .24, 1.2*PI, 1.8*PI); c.stroke()
    c.set_source_rgba(.88, .10, .32, a); c.move_to(-.21, .52); c.curve_to(-.08, .42, -.04, .47, 0, .49); c.curve_to(.04, .47, .08, .42, .21, .52); c.curve_to(.10, .68, -.10, .68, -.21, .52); c.fill()
    if crack > 0: c.set_source_rgba(*INK[:3], a); c.set_line_width(.05); P_ = [(.05, -1.0), (.18, -.62), (-.02, -.35), (.20, .0), (.06, .30), (.24, .62)]; n = crack*(len(P_) - 1); c.move_to(*P_[0]); [c.line_to(lerp(P_[i][0], P_[i+1][0], clamp(n - i)), lerp(P_[i][1], P_[i+1][1], clamp(n - i))) for i in range(len(P_) - 1) if n > i]; c.stroke()
    c.restore()
def lust(c, x, y, h, t, n=(.20, .02), f=(-.16, .10), lean=0., face_=1, mask=1., cn=.25, cf=.35, a=1., crack=0., rise=1., head=0.):
    """she is a dress of light, hair and a mask. x, y = ground under her"""
    c.save(); c.translate(x, y); c.scale(face_*h, h); c.push_group(); c.rotate(lean); sw = lambda k, q=1.: .012*q*math.sin(t*1.7 + k); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    SX, SY, HX, HY, R = 0., -.755, .012 + head*.05, -.885, .076
    for i in range(11):                                      # hair, behind
        u = i/10.; x0 = HX - .055 + .085*u; L = .44 + .10*math.sin(i*2.1); ex = -.20 + .20*u + sw(i, 4); ey = HY + L
        for ww, cc in ((.052, INK), (.040, mixc(rgb('#3a0b33'), PK, .10 + .30*(i % 3 == 0)))): c.set_line_width(ww); c.set_source_rgba(*cc); c.move_to(x0, HY - .03); c.curve_to(x0 - .10, HY + .05, ex + .08 + sw(i + 2, 3), HY + L*.6, ex, ey); c.stroke()
    def arm_(q, cu, far):
        s0 = (SX + (.012 if not far else -.03), SY + .03); e, hnd = ik(s0, (s0[0] + q[0], s0[1] + q[1]), .165, .165, 1); cc = PK if not far else mixc(PK, PKD, .45)
        for ww, k_ in ((.048, INK), (.034, cc)): c.set_line_width(ww); c.set_source_rgba(*k_); c.move_to(*s0); c.line_to(*e); c.line_to(*hnd); c.stroke()
        glove(c, hnd[0], hnd[1], math.atan2(hnd[1] - e[1], hnd[0] - e[0]), .00098, cu, cc)
        return hnd
    arm_(f, cf, True)
    m_ = c.get_matrix(); hw = .20*rise                         # dress, floor length
    c.move_to(SX - .058, SY - .005); c.curve_to(SX - .02, SY - .03, SX + .02, SY - .03, SX + .055, SY - .005); c.curve_to(.050, -.62, .036, -.56, .044, -.50); c.curve_to(.085, -.32, hw*.72, -.14, hw + sw(1, 2), 0)
    for i in range(8): xa = lerp(hw, -hw, (i + .5)/8.); xb = lerp(hw, -hw, (i + 1)/8.); c.curve_to(xa + .02, .022 + sw(i, 1.2), xa - .02, .022 + sw(i + 3, 1.2), xb + sw(i + 1, 1.), -.004)
    c.curve_to(-hw*.72, -.14, -.085, -.32, -.050, -.50); c.curve_to(-.042, -.56, -.056, -.62, SX - .058, SY - .005); c.close_path(); g = cairo.LinearGradient(0, -.76, 0, .02); g.add_color_stop_rgba(0, *PK); g.add_color_stop_rgba(.45, *mixc(PK, PKD, .35)); g.add_color_stop_rgba(1, *mixc(PKD, VOID, .3)); c.set_source(g); c.fill_preserve(); c.set_source_rgba(*INK); c.set_line_width(.011); c.stroke()
    for i in range(5): u = (i + 1)/6.; c.set_source_rgba(1, .7, .85, .13); c.set_line_width(.008); c.move_to(lerp(-.03, .03, u), -.50); c.curve_to(lerp(-.07, .07, u), -.3, lerp(-hw*.6, hw*.6, u), -.15, lerp(-hw*.8, hw*.8, u) + sw(i, 1.5), -.01); c.stroke()
    c.set_line_width(.030); c.set_source_rgba(*INK); c.move_to(SX, SY); c.line_to(HX, HY + .05); c.stroke(); c.set_line_width(.018); c.set_source_rgba(*mixc(PK, PKD, .3)); c.move_to(SX, SY); c.line_to(HX, HY + .05); c.stroke()
    circ(c, HX, HY, R + .008, INK); circ(c, HX, HY, R, VOID)
    if mask > 0: maskd(c, HX + .016, HY + .004, R*.92, .05*math.sin(t*1.1) + head, crack, mask)
    for i, (dx, l_) in enumerate(((-.055, .22), (-.03, .10), (.045, .17))):                 # hair, in front
        for ww, cc in ((.032, INK), (.021, rgb('#4a0f3e'))): c.set_line_width(ww); c.set_source_rgba(*cc); c.move_to(HX - .005, HY - R*1.02); c.curve_to(HX + dx*1.5, HY - R*.9, HX + dx*1.9 + sw(i, 1), HY - .01, HX + dx*1.7 + sw(i + 4, 2), HY + l_); c.stroke()
    hn = arm_(n, cn, False); c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()
    r = random.Random(3)                                     # she is made of pixels
    for i in range(26): u = (t*r.uniform(.25, .6) + r.random()) % 1.; s_ = h*r.uniform(.006, .016)*(1 - u*.6); px = x + face_*h*(r.uniform(-.24, .20)*rise - .10*u); py = y - h*(r.uniform(-.0, .62) + .22*u); c.rectangle(px, py, s_, s_); c.set_source_rgba(*mixc(PK, PKL, r.random())[:3], a*.9*math.sin(PI*u)); c.fill()
    co, si = math.cos(lean), math.sin(lean); return (x + face_*h*(hn[0]*co - hn[1]*si), y + h*(hn[0]*si + hn[1]*co))
# ---------- his four things ----------
def item(c, k, x, y, s=1., rot=0., a=1., dim=0.):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); a < 1 and c.push_group(); Y = mixc(WARM, rgb('#6a6572'), dim); c.set_line_join(cairo.LINE_JOIN_ROUND)
    if k == 'sleep': box(c, -26, -14, 52, 14, rgb('#6b4a3a'), 4, INK, 5); c.new_sub_path(); c.arc(0, -52, 40, .35*PI, 1.65*PI); c.curve_to(-14, -72, -14, -32, 18, -16); c.close_path(); c.set_source_rgba(*Y); c.fill_preserve(); c.set_source_rgba(*INK); c.set_line_width(6); c.stroke()
    if k == 'focus': [box(c, -46 + 5*(i == 1), -24*(i + 1), 88 - 8*i, 24, cc, 3, INK, 5) for i, cc in enumerate((mixc(rgb('#3f7fae'), rgb('#6a6572'), dim), Y, mixc(rgb('#c2563f'), rgb('#6a6572'), dim)))]; [box(c, 28 - 4*i, -24*(i + 1) + 6, 12, 12, (1, 1, 1, .85)) for i in range(3)]
    if k == 'power': box(c, -40, -36, 80, 12, rgb('#8d93a5'), 4, INK, 5); [box(c, q, -58, 16, 58, Y, 5, INK, 5) for q in (-52, 36)]; [box(c, q, -48, 12, 38, mixc(Y, (0, 0, 0, 1), .15), 4, INK, 5) for q in (-66, 54)]
    if k == 'her':
        box(c, -44, -96, 88, 96, mixc(rgb('#a5713f'), rgb('#6a6572'), dim), 5, INK, 6); box(c, -33, -85, 66, 74, mixc(rgb('#ffe9c4'), rgb('#8a8794'), dim), 2, INK, 3)
        for hx, cc, bun in ((-13, SKIN, 0), (14, rgb('#ffdcc4'), 1)):
            if bun: circ(c, hx + 4, -66, 8.5, INK); circ(c, hx + 4, -66, 6.5, rgb('#3b2a4a')); circ(c, hx, -50, 14.5, rgb('#3b2a4a'))
            circ(c, hx, -47, 12.5, INK); circ(c, hx, -47, 10.5, cc); [circ(c, hx + q, -48, 1.8, INK) for q in (-3.5, 3.5)]; c.set_source_rgba(*INK); c.set_line_width(1.8); c.new_sub_path(); c.arc(hx, -45, 4, .15*PI, .85*PI); c.stroke(); box(c, hx - 9, -34, 18, 23, mixc(cc, rgb('#3f8f8a'), .8) if bun else rgb('#dfe3ee'), 5, INK, 2.5)
        bunx = 0
    if a < 1: c.pop_group_to_source(); c.paint_with_alpha(a)
    c.restore()
IT = ['sleep', 'focus', 'power', 'her']; IX = [-270, -120, 40, 190]; SHY = -455
# ---------- her: the real one ----------
def girl(c, x, y, h, p, fc, face_=1, a=1., coat=rgb('#2f8f88')):
    SK = rgb('#ffdcc4'); HR = rgb('#3b2a4a'); far = mixc(SK, (.3, .32, .42, 1), .5); a < 1 and c.push_group(); J = guy(c, x, y, h, p, face_, col=SK, far=far, lw=.056, hk=.106, shoes=rgb('#8a4a3a')); hx, hy = J['head']; R = .106*h
    c.save(); c.translate(hx, hy); c.scale(face_, 1); c.move_to(R*.55, -R*.9); c.curve_to(-R*.9, -R*1.5, -R*1.55, -R*.3, -R*1.35, R*.9); c.curve_to(-R*1.30, R*1.7, -R*1.45, R*2.2, -R*1.62, R*2.55); c.curve_to(-R*1.0, R*2.75, -R*.35, R*2.5, -R*.10, R*2.05); c.line_to(R*.2, R*.6); c.close_path(); c.set_source_rgba(*HR); c.fill_preserve(); c.set_source_rgba(*INK); c.set_line_width(max(4, h*.010)); c.stroke(); c.restore()
    c.new_sub_path(); c.save(); c.translate(hx, hy); c.scale(face_, 1); c.arc(-R*.06, 0, R*1.12, PI*.62, PI*1.92); c.close_path(); c.set_source_rgba(*HR); c.fill_preserve(); c.set_source_rgba(*INK); c.set_line_width(max(4, h*.010)); c.stroke(); c.restore()
    guy(c, x, y, h, p, face_, col=SK, far=far, lw=.056, hk=.106, fc=fc, shoes=rgb('#8a4a3a')); c.save(); c.translate(hx, hy); c.scale(face_, 1); c.set_source_rgba(*HR); c.set_line_width(R*.16); c.new_sub_path(); c.arc(0, 0, R*1.03, PI*1.08, PI*1.80); c.stroke(); c.move_to(-R*1.02, R*.10); c.curve_to(-R*1.12, -R*1.0, R*.2, -R*1.35, R*.92, -R*.42); c.curve_to(R*.4, -R*.55, -R*.2, -R*.60, -R*.50, R*.12); c.close_path(); c.set_source_rgba(*HR); c.fill_preserve(); c.set_source_rgba(*INK); c.set_line_width(max(4, h*.010)); c.stroke(); c.restore()
    sx, sy = J['sh']; qx, qy = J['hip']; wd = h*.078; c.move_to(sx - wd*.7, sy + h*.02); c.line_to(sx + wd*.7, sy + h*.02); c.curve_to(qx + wd*.8, lerp(sy, qy, .6), qx + wd*1.3, qy, qx + wd*1.7, qy + h*.15); c.line_to(qx - wd*1.7, qy + h*.15); c.curve_to(qx - wd*1.3, qy, qx - wd*.8, lerp(sy, qy, .6), sx - wd*.7, sy + h*.02); c.close_path(); c.set_source_rgba(*coat); c.fill_preserve(); c.set_source_rgba(*INK); c.set_line_width(max(4, h*.012)); c.stroke()
    box(c, sx - wd*.85, sy - h*.012, wd*1.7, h*.042, rgb('#f08a3c'), h*.02, INK, max(3, h*.009)); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for ww, cc in ((h*.056 + max(5, h*.014), INK), (h*.056, mixc(coat, (1, 1, 1, 1), .10))): e, hd_ = ik((sx, sy + h*.03), J['nh'], .185*h, .185*h, face_); c.set_line_width(ww); c.set_source_rgba(*cc); c.move_to(sx, sy + h*.035); c.line_to(*e); c.line_to(lerp(e[0], hd_[0], .75), lerp(e[1], hd_[1], .75)); c.stroke()
    if a < 1: c.pop_group_to_source(); c.paint_with_alpha(a)
    return J
# ---------- phone ----------
def phone(c, x, y, s=1., rot=0., on=1., play=True):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); box(c, -46, -92, 92, 184, rgb('#0c0d14'), 14, INK, 6); g = cairo.LinearGradient(0, -84, 0, 84); g.add_color_stop_rgba(0, *mixc(VOID, PKL, on)); g.add_color_stop_rgba(.5, *mixc(VOID, PK, on)); g.add_color_stop_rgba(1, *mixc(VOID, rgb('#8a1460'), on)); rr(c, -39, -84, 78, 168, 9); c.set_source(g); c.fill()
    if play and on > .3: poly(c, [(-12, -17), (18, 0), (-12, 17)], (1, 1, 1, .9))
    c.restore()
# ---------- his room ----------
def room(c, t, L=0., pk=0., have=(1, 1, 1, 1), clock="2:00", drawer=0., light_in=0., wea='night', bed_=True):
    m = lambda a, b_: mixc(rgb(a), rgb(b_), L); vgrad(c, -1700, -1300, 3400, 1300, [(0, m('#0a0e1b', '#a9bdd6')), (.6, m('#182038', '#e6d3bb')), (1, m('#1f2947', '#f0dcc0'))])
    c.set_source_rgba(1, 1, 1, .018 + .05*L); [c.rectangle(k*180 - 1700, -1300, 90, 1300) for k in range(20)]; c.fill(); outside(c, -800, -600, 260, 300, wea if L < .5 else 'dawn', t); [box(c, *q, m('#36425f', '#fbf1df'), 0, INK, 6) for q in ((-816, -616, 292, 16), (-822, -300, 304, 20), (-816, -616, 16, 330), (-540, -616, 16, 330), (-676, -600, 12, 300))]
    if L > .4: poly(c, [(-800, -300), (-540, -300), (-60, 260), (-520, 260)], (1, .92, .70, .22*L))
    else: poly(c, [(-800, -300), (-540, -300), (-300, 240), (-760, 240)], (.55, .70, 1, .07))
    vgrad(c, -1700, 0, 3400, 900, [(0, m('#2a2036', '#b98a66')), (.4, m('#171122', '#86603f')), (1, m('#08060d', '#4a3222'))]); c.set_source_rgba(0, 0, 0, .18); c.set_line_width(4); [c.move_to(k*160 - 1800, 0) or c.line_to(k*160 - 2030, 900) for k in range(26)]; c.stroke(); box(c, -1700, -16, 3400, 20, m('#111729', '#cbb294'), 0, INK, 4)
    box(c, -360, SHY, 640, 20, m('#5b3f35', '#a8744c'), 4, INK, 6); [box(c, q, SHY + 18, 14, 40, m('#452f29', '#8a5c3c'), 2, INK, 5) for q in (-320, 226)]
    for k, x_, o in zip(IT, IX, have): o > 0 and item(c, k, x_, SHY, 1., 0, min(1, o))
    for x_, o in zip(IX, have): o <= .02 and L < .5 and box(c, x_ - 40, SHY - 3, 80, 4, (1, 1, 1, .07))
    box(c, 560, -640, 330, 640, m('#33262d', '#8f6044'), 8, INK, 9); c.set_source_rgba(*INK); c.set_line_width(7); c.move_to(725, -632); c.line_to(725, -8); c.stroke(); [circ(c, q, -310, 9, m('#a08848', '#ffd873')) for q in (704, 746)]
    if bed_:
        box(c, -470, -300, 46, 312, m('#4a3040', '#8d5a50'), 8, INK, 8); box(c, -440, -128, 690, 92, m('#aab4d2', '#eef0f8'), 26, INK, 8); box(c, -420, -182, 170, 66, m('#c9d2ea', '#ffffff'), 28, INK, 7); box(c, -440, -50, 700, 62, m('#4a3040', '#8d5a50'), 6, INK, 8)
    box(c, 306, -190, 190, 190, m('#4c3830', '#9a6a48'), 8, INK, 8); box(c, 322 , -170 + 0, 158, 70, m('#5e463b', '#b27e58'), 5, INK, 5); circ(c, 401, -135, 8, m('#a08848', '#ffd873')); box(c, 322, -88, 158, 70, m('#5e463b', '#b27e58'), 5, INK, 5); circ(c, 401, -53, 8, m('#a08848', '#ffd873'))
    if light_in > 0: box(c, 326, -104, 150, 8, (*PK[:3], light_in)); box(c, 318, -174, 5, 74, (*PK[:3], light_in*.8)); poly(c, [(322, -100), (480, -100), (560, 120), (240, 120)], (*PK[:3], .16*light_in))
    if clock: box(c, 340, -262, 124, 70, rgb('#161a2a'), 10, INK, 7); text(c, clock, 402, -210, 50, rgb('#ff4a55'), font="Anton", sp=2, out=0)
    if pk > 0: g = cairo.LinearGradient(0, 0, 0, -1100); g.add_color_stop_rgba(0, *PK[:3], .30*pk); g.add_color_stop_rgba(.5, *PK[:3], .15*pk); g.add_color_stop_rgba(1, *PK[:3], .03*pk); c.set_source(g); c.rectangle(-1700, -1300, 3400, 2300); c.fill()
def quilt(c, x0=-250, x1=262, bump=0., L=0.): c.move_to(x0, -44); c.curve_to(x0 - 6, -190 - bump, x0 + 70, -205 - bump, x0 + 160, -178 - bump); c.curve_to(x0 + 280, -168 - bump*.5, x1 - 70, -176, x1 - 8, -140); c.line_to(x1, -30); c.close_path(); c.set_source_rgba(*mixc(rgb('#2b3c74'), rgb('#6f8fd0'), L)); c.fill_preserve(); c.set_source_rgba(*INK); c.set_line_width(8); c.stroke()
def he(c, x, y, p, f, face_=1, h=AH, w=0., t=0., hood=False, **k):
    """w = how much of him is gone"""
    f = dict(f); f['o'] *= bl(t, .5); shadow(c, x, y, h, .35) if p['hip'] > .3 else None; return guy(c, x, y, h, p, face_, col=mixc(MAN, rgb('#7d8294'), w), lw=lerp(.068, .050, w), hk=.112, fc=f, hair=mixc(HAIR, rgb('#4a4750'), w), shoes=k.pop('shoes', None), **k)
def cuh(c, t, f, face_=1, head=0., z=1.0, x0=60, w=0., dy=0., lean=0.):
    x, y = hh(t, 6); c.save(); ca(c, x0*face_ + x, -1930 + y + dy, z); f = dict(f); f['o'] *= bl(t, 1.1); guy(c, 0, 0, 2250, P(STAND, head=head, lean=lean), face_, col=mixc(MAN, rgb('#7d8294'), w), lw=lerp(.068, .052, w), hk=.112, fc=f, hair=HAIR); c.restore()
def cug(c, t, f, face_=-1, head=0., z=1.0, x0=60, dy=0.):
    x, y = hh(t, 6); c.save(); ca(c, x0*face_ + x, -1880 + y + dy, z); f = dict(f); f['o'] *= bl(t, 2.0); girl(c, 0, 0, 2200, P(STAND, head=head), f, face_); c.restore()
def bgroom(c, L=0., pk=0., dx=0., key=None): blurbg(c, key or f'rm{L:.1f}{pk:.1f}', lambda q: (q.save(), ca(q, -60, -430, 1.55), room(q, 0., L, pk), q.restore()), 30, dx)
def pinkedge(c, a, side=1): g = cairo.LinearGradient(W*(side > 0), 0, W*(side > 0) - side*900, 0); g.add_color_stop_rgba(0, *PK[:3], a); g.add_color_stop_rgba(1, *PK[:3], 0); c.set_source(g); c.paint()

# ================= THE FILM =================
def rshake(t, t0, a=14, d=6): q = t - t0; return (a*math.exp(-q*d)*math.sin(t*61), a*.8*math.exp(-q*d)*math.cos(t*49)) if q > 0 else (0, 0)
SITB = P(hip=.10, lean=-.08, n=(.20, .12), f=(.16, .14), nf=(.40, .0), ff=(.38, .0)); LIEB = P(hip=.09, lean=-1.40, n=(.22, -.02), f=(.20, .0), nf=(.42, .04), ff=(.40, .05), head=.25)
def bigphone(c, t, a_=0.):                                   # lying on the sheet, seen from the pillow: the screen is a door
    c.move_to(560, 1010); c.line_to(735, 640); c.line_to(1185, 640); c.line_to(1360, 1010); c.close_path(); c.set_source_rgba(*rgb('#0b0c13')); c.fill_preserve(); c.set_source_rgba(*INK); c.set_line_width(30); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    c.move_to(604, 988); c.line_to(760, 662); c.line_to(1160, 662); c.line_to(1316, 988); c.close_path(); g = cairo.LinearGradient(0, 662, 0, 988); k = .9 + .1*math.sin(t*13); g.add_color_stop_rgba(0, 1, .72, .87, k); g.add_color_stop_rgba(.4, *PK[:3], k); g.add_color_stop_rgba(1, .52, .06, .36, k); c.set_source(g); c.fill()
def sheet_(c, t):
    vgrad(c, 0, 760, W, 320, [(0, rgb('#2a1c44')), (1, rgb('#120a20'))]); r = random.Random(2)
    for i in range(9): y = 790 + 34*i; c.set_source_rgba(1, .5, .75, .07 + .02*(i % 3)); c.set_line_width(9); c.move_to(0, y + r.uniform(-16, 16)); c.curve_to(500, y + r.uniform(-50, 30), 1300, y + r.uniform(-30, 50), W, y + r.uniform(-16, 16)); c.stroke()
def beck(t, k=6.2): u = .5 + .5*math.sin(t*k - 1.2); return [.15 + 1.15*u, .95, 1.05, 1.1]
def handout(c, t, up, x=960, big=1.):                        # the arm that comes out of the screen
    y1 = lerp(980, 490, up); c.save(); c.rectangle(0, 0, W, 852); c.clip(); sw = 26*math.sin(t*1.9)
    for ww, cc in ((118*big + 26, INK), (118*big, mixc(PK, PKD, .30)), (54*big, mixc(PK, (1, 1, 1, 1), .22))): c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(ww); c.set_source_rgba(*cc); c.move_to(x, 1000); c.curve_to(x - 30, 860, x + 50 + sw, y1 + 240, x + sw, y1 + 60); c.stroke()
    glove(c, x + sw, y1 + 60, -PI/2 + .10*math.sin(t*1.9), 3.7*big, beck(t)); c.restore()
def pix(c, t, x0, x1, y0, y1, n=60, a=.8):
    r = random.Random(9)
    for i in range(n): u = (t*r.uniform(.15, .5) + r.random()) % 1; s_ = r.uniform(4, 13)*(1 - .5*u); c.rectangle(r.uniform(x0, x1) + 24*math.sin(t + i), lerp(y1, y0, u), s_, s_); c.set_source_rgba(*mixc(PK, PKL, r.random())[:3], a*math.sin(PI*u)*r.uniform(.3, 1)); c.fill()
# A  0 - 2.80
def fA(c, t, up=None, dx=0.):
    blurbg(c, 'A', lambda q: (q.save(), ca(q, 120, -300, 2.0), room(q, 0., 0, .9), q.restore()), 40, -8*(t if t < 40 else t - 56.72)); x, y = hh(t, 4); c.save(); z = 1.03 + .035*(t % 3); c.translate(W/2 + x, H/2 + y); c.scale(z, z); c.translate(-W/2, -H/2); sheet_(c, t); bigphone(c, t); u = eout(seg(t, -.35, .75)) if up is None else up; handout(c, t, u); pix(c, t, 600, 1320, 180, 900); c.restore()
def sA(c, t): fA(c, t); cap(c, t, [("She only came at ", w_), ("2 AM.", PK)], .12 - .2, 2.72, 170, 104)
# B  she steps out
def sB(c, t):
    q = t - b(-58); up = eout(seg(q, .0, 1.3)); c.save(); x, y = hh(t, 3); (ca(c, lerp(30, 60, q/1.9) + x, -405 + y, lerp(1.02, 1.12, ease(q/1.9))) if t < b(-54) else ca(c, 10 + x, -475 + y, lerp(1.62, 1.80, ease((q - 1.88)/1.9)))); room(c, t, 0, .45 + .5*up, clock="2:00")
    s_ = seq(t, [(b(-58), SITB), (b(-53), SITB), (b(-51.6), P(SITB, lean=.16, n=(.34, -.02))), (b(-49), P(SITB, lean=.18, n=(.36, -.03)))]); he(c, -205, -122, s_, fmix(F(o=1.2, lx=1, bh=1., m=-.1, mo=.3), F(o=1.05, lx=1, bh=.5, m=.8, pk=1.), seg(q, .7, 1.4)), 1, t=t); quilt(c)
    c.save(); box(c, 20, 20, 390, 26, rgb('#0b0c13'), 8, INK, 7); box(c, 34, 23, 362, 9, PKL, 3); c.restore()
    lust(c, 215, lerp(560, 26, up), 770, t, face_=-1, n=(lerp(.12, .30, ease(seg(q, 1.2, 2.2))), lerp(.10, -.01, ease(seg(q, 1.2, 2.2)))), f=(-.15, .16), a=min(1, up*1.6), cn=.12) if q > .05 else None
    motes_(c, t); pix(c, t, 60, 380, -800, 0, 50); c.restore(); cap(c, t, [("And she never left ", w_), ("empty-handed.", WARM)], b(-54), b(-50) - .02)
def motes_(c, t, a=.45):
    r = random.Random(12)
    for i in range(40): x = r.uniform(-800, 900) + 26*math.sin(t*r.uniform(.2, .6) + i); y = -950 + (r.uniform(0, 1000) - t*r.uniform(6, 26)) % 1000; circ(c, x, y, r.uniform(1.4, 4.), (1, .85, .92, a*r.uniform(.25, 1)))
# C  his face
def sC(c, t):
    q = t - b(-50); bgroom(c, 0, .9, -12*q); cuh(c, t, fmix(F(o=1.1, lx=.8, ly=-.3, m=.3, pk=.2, bh=.4), F(o=.8, lx=.6, ly=-.2, m=.8, pk=1., bh=.3), seg(q, .1, .7)), 1, head=-.10 + .03*math.sin(t*2), z=lerp(1.0, 1.10, q/1.9), x0=150); pinkedge(c, .42); up = eout(seg(q, .1, .7)); armto(c, 2100, 1040, lerp(1700, 1062, up), lerp(1150, 838, up), 92, t, .10, curl=[.12, .95, 1.05, 1.1], an=PI*1.17)
# D E F  three things, three prices
def pluck(c, t, k, t0, have):
    q = t - t0; ix = IX[k]; x, y = hh(t, 3); u = ease(seg(q, .0, .26)); w = ease(seg(q, .34, .72)); c.save(); ca(c, ix + 40 + x, SHY - 40 + y, 2.25); room(c, t, 0, .8, have=have); px, py = lerp(ix + 330, ix + 26, u) + 420*w, lerp(SHY - 330, SHY - 44, u) - 200*w
    w > 0 and item(c, IT[k], ix + 420*w, SHY - 200*w, 1., .3*w); armto(c, ix + 900, SHY - 420, px, py, 30, t, -.10, curl=.75 if q > .28 else .2, an=PI*.86); c.restore()
PRICE = .66
def sD(c, t):
    t0 = b(-46); q = t - t0
    if q < PRICE: pluck(c, t, 0, t0, (q < .34, 1, 1, 1))
    else:
        e = q - PRICE; c.save(); x, y = hh(t, 4); ca(c, -240 + x, -220 + y, 2.0 + .30*ease(e/1.2)); room(c, t, 0, .25, have=(0, 1, 1, 1), clock="4:47"); he(c, -120, -150, P(LIEB, head=.05 + .16*math.sin(e*7)), F(o=1.25, ly=-.6, lx=.9*math.sin(e*7), b=.6, m=-.5), 1, w=.15, t=0); quilt(c, x0=-190, bump=0); c.restore(); text(c, "4:47 AM", 1500, 250, 120, rgb('#ff4a55'), font="Anton", sp=6, out=.06)
    cap(c, t, [("First, she took his ", w_), ("sleep.", WARM)], t0 + .02, t0 + 4*BT - .02)
def desk(c, t):
    vgrad(c, -1600, -1300, 3200, 1300, [(0, rgb('#1c2436')), (1, rgb('#3a4760'))]); [box(c, -900 + 330*i, -760, 260, 330, rgb('#55688c'), 0, INK, 8) for i in range(6)]; [box(c, -900 + 330*i + 14 + 40*k, -760 + 14, 26, 300, rgb('#6d83aa')) for i in range(6) for k in range(6)]; vgrad(c, -1600, 0, 3200, 700, [(0, rgb('#2a3246')), (1, rgb('#141926'))])
    for x_, cc in ((-620, RC_[0]), (620, RC_[1])): box(c, x_ - 170, -250, 340, 24, rgb('#76808f'), 4, INK, 7); guy(c, x_ - 90, 0, 520, P(hip=.24, lean=.12, n=(.24, .16), f=(.22, .18), nf=(.24, 0), ff=(.18, 0)), 1, col=mixc(cc, rgb('#3a4760'), .45), lw=.068, hk=.112); box(c, x_ + 40, -350, 120, 92, rgb('#1a2030'), 6, INK, 7)
RC_ = [rgb('#c9695a'), rgb('#5a86c4'), rgb('#6aa67a')]
def sE(c, t):
    t0 = b(-42); q = t - t0
    if q < PRICE: pluck(c, t, 1, t0, (0, q < .34, 1, 1))
    else:
        e = q - PRICE; dr = ein(seg(e, .15, .45)); c.save(); x, y = hh(t, 3); sx, sy = rshake(t, t0 + PRICE + .45, 12, 9); ca(c, 0 + x + sx, -270 + y + sy, 1.75 + .1*e); desk(c, t); box(c, -150, -250, 420, 24, rgb('#8a93a5'), 4, INK, 8); box(c, 120, -372, 136, 104, rgb('#1a2030'), 6, INK, 8); box(c, 132, -360, 112, 80, rgb('#bcd3f2'), 3)
        box(c, -150, -138, 120, 18, rgb('#4a5266'), 5, INK, 6); box(c, -158, -330, 16, 330, rgb('#4a5266'), 4, INK, 6); box(c, -46, -122, 13, 122, rgb('#4a5266'), 0, INK, 5); he(c, -80, 0, P(hip=.29, lean=lerp(.10, .86, dr), n=(.26, .13 - .10*dr), f=(.22, .15 - .10*dr), nf=(.24, 0), ff=(.18, 0), head=lerp(.1, .55, dr)), F(o=lerp(.5, .05, seg(e, 0, .2)), m=-.2, b=.4), 1, w=.35, t=0); box(c, -180, -250, 470, 24, rgb('#8a93a5'), 4, INK, 8); box(c, -160, -226, 16, 226, rgb('#5d6677'), 0, INK, 6); box(c, 250, -226, 16, 226, rgb('#5d6677'), 0, INK, 6); burst(c, 90, -262, t, t0 + PRICE + .45, (1, 1, 1, 1), 150, n=10)
        for i in range(4): e > .45 and (c.save(), c.translate(150 + 60*i + 160*(e - .45), -270 - 420*(e - .45) + 900*(e - .45)**2 - 30*i), c.rotate(2*(e - .45)*(i - 1.5)), box(c, -26, -34, 52, 68, (1, 1, 1, 1), 2, INK, 4), c.restore())
        c.restore()
    cap(c, t, [("Then his ", w_), ("focus.", WARM)], t0 + .02, t0 + 4*BT - .02)
def sF(c, t):
    t0 = b(-38); q = t - t0
    if q < PRICE: pluck(c, t, 2, t0, (0, 0, q < .34, 1))
    else:
        e = q - PRICE; fl = ein(seg(e, .5, .72)); c.save(); x, y = hh(t, 3); sx, sy = rshake(t, t0 + PRICE + .72, 20, 7); ca(c, x + sx, -300 + y + sy, 1.55 + .06*e); vgrad(c, -1600, -1300, 3200, 1300, [(0, rgb('#15161f')), (1, rgb('#2c2a3a'))]); [box(c, -900 + 260*i, -560, 200, 470, rgb('#3a3950'), 4, INK, 8) for i in range(8)]; [poly(c, [(-900 + 260*i + 20, -540), (-900 + 260*i + 70, -540), (-900 + 260*i + 40, -110), (-900 + 260*i + 10, -110)], (1, 1, 1, .06)) for i in range(8)]; vgrad(c, -1600, 0, 3200, 700, [(0, rgb('#3a3240')), (1, rgb('#14121a'))])
        sh_ = 5*math.sin(t*55)*(1 - fl); by = lerp(-300, -52, fl); he(c, 0, 0, blend(P(hip=.40, lean=.10, n=(.16, -.02), f=(.12, -.02), nf=(.12, 0), ff=(-.14, 0), head=-.1), P(hip=.12, lean=-1.2, n=(.10, .05), f=(.06, .08), nf=(.38, .02), ff=(.34, .0), head=.3), fl), F(o=.15 if fl < .5 else 1.2, b=-.6 if fl < .5 else 1., m=-.7, sw=1), 1, w=.55, t=0)
        c.save(); c.translate(70 + sh_, by + sh_); c.rotate(.10*(1 - fl)*math.sin(t*20)); box(c, -330, -8, 660, 16, rgb('#aab2c4'), 6, INK, 6); [box(c, q_, -hh_/2, 26, hh_, rgb('#2c3142'), 6, INK, 7) for q_, hh_ in ((-300, 150), (-268, 120), (270, 150), (238, 120))]; c.restore(); dust(c, 70, 0, t, t0 + PRICE + .72, n=16, seed=4, R=230, col=(.6, .58, .7, 1)); c.restore()
    cap(c, t, [("Then his ", w_), ("strength.", WARM)], t0 + .02, t0 + 4*BT - .02)
# G  the table
def cafe(c, t, n=1.):
    vgrad(c, -1600, -1300, 3200, 1300, [(0, rgb('#2a1c1c')), (.6, rgb('#5a3a2c')), (1, rgb('#6d4632'))]); outside(c, -560, -640, 1120, 400, 'rain', t); [box(c, *q, rgb('#3a251d'), 0, INK, 7) for q in ((-580, -660, 1160, 20), (-580, -246, 1160, 24), (-580, -660, 20, 420), (560, -660, 20, 420), (-190, -640, 14, 400), (180, -640, 14, 400))]; vgrad(c, -1600, 0, 3200, 800, [(0, rgb('#4a3026')), (1, rgb('#1a100d'))])
    for x_ in (-330, 0, 330): c.set_source_rgba(*INK); c.set_line_width(5); c.move_to(x_, -1200); c.line_to(x_, -760); c.stroke(); poly(c, [(x_ - 46, -716), (x_ - 18, -764), (x_ + 18, -764), (x_ + 46, -716)], rgb('#d98a3c')); box(c, x_ - 22, -718, 44, 9, (1, .93, .7, 1), 4); g = cairo.LinearGradient(0, -710, 0, 60); g.add_color_stop_rgba(0, 1, .8, .45, .22); g.add_color_stop_rgba(1, 1, .8, .45, .02); c.set_source(g); c.move_to(x_ - 40, -710); c.line_to(x_ + 40, -710); c.line_to(x_ + 190, 60); c.line_to(x_ - 190, 60); c.close_path(); c.fill()
def table_(c, cups=1): box(c, -120, -226, 240, 20, rgb('#8a5a3c'), 6, INK, 7); box(c, -9, -206, 18, 206, rgb('#5d3b28'), 0, INK, 6); box(c, -60, -10, 120, 14, rgb('#5d3b28'), 5, INK, 6); cups and [(box(c, x_ - 17, -256, 34, 30, (1, 1, 1, 1), 5, INK, 5)) for x_ in (-66, 66)]
def chairs(c): [(box(c, s_*250 - 50, -134, 100, 16, rgb('#6d4530'), 4, INK, 6), box(c, s_*250 + (s_*44) - 7, -330, 14, 330, rgb('#6d4530'), 3, INK, 6), box(c, s_*250 - s_*42 - 6, -120, 12, 120, rgb('#6d4530'), 0, INK, 5)) for s_ in (-1, 1)]
SEAT = P(hip=.25, lean=.06, n=(.24, .10), f=(.20, .13), nf=(.24, 0), ff=(.17, 0))
def sG(c, t):
    q = t - b(-34); lv = b(-26)
    if t >= b(-24):                                          # he never looked up
        e = t - b(-24); blurbg(c, 'cafe2', lambda k_: (k_.save(), ca(k_, -180, -420, 1.9), cafe(k_, 0.), k_.restore()), 32, -14*e); cuh(c, t, F(o=.85, lx=.5, ly=.7, m=.6, pk=1., bh=.2), 1, head=.12, z=1.0 + .16*ease(e/.94), x0=130, w=.7); armto(c, 1560, 1200, 1135, 735, 78, t, -.22, curl=.35 + .3*math.sin(t*6), an=PI*1.08); pinkedge(c, .35); cap(c, t, [("Then... ", w_), ("her.", WARM)], b(-26), b(-22) - .02); return
    if t < b(-29.5) or t >= b(-27):                          # the two of them; he is somewhere else
        c.save(); x, y = hh(t, 3); ca(c, x + (0 if t < b(-29.5) else 20), -330 + y, 1.30 + .02*q); cafe(c, t); chairs(c); he(c, -235, 0, P(SEAT, n=(.20, .20), f=(.17, .21), head=.36), F(o=.75, lx=.8, ly=1., m=.35, pk=1.), 1, w=.7, t=t); phone(c, -106, -214 + 10, .40, -1.2)
        if t < lv: girl(c, 235, 0, 515, P(SEAT, n=(.24, .06 + .03*math.sin(t*4)), f=(.18, .14), lean=.12 if q < 2 else 0), F(o=1., lx=.8, b=.8, m=-.2, mo=.5*(math.sin(t*17) > 0)*(q < 1.9)), -1)
        else: gx = 235 + 330*(t - lv)*1.35; girl(c, gx, 0, 515, gait(gx, 515, lean=.10), F(o=.8, b=1., ly=.7, m=-.6), 1)
        table_(c, 1); armto(c, -110, -222, -176, -392, 15, t, .30, curl=.6, an=-2.2); c.restore(); pinkedge(c, .20, -1)
    else:
        e = t - b(-29.5); blurbg(c, 'cafe', lambda k_: (k_.save(), ca(k_, 180, -420, 1.9), cafe(k_, 0.), k_.restore()), 32, 10*e); f = fmix(F(o=1.1, lx=.7, b=.9, m=-.3), F(o=.8, lx=.2, ly=.8, b=1.3, m=-.8), seg(e, .35, .8)); f['tear'] = clamp((e - .45)/.8); cug(c, t, f, -1, head=.02 + .10*ease(seg(e, .4, .8)), z=1.0 + .05*e, x0=60)
    cap(c, t, [("\"Can you even ", rgb('#ffd9a8')), ("see", w_), (" me?\"", rgb('#ffd9a8'))], b(-33), b(-27.2)); cap(c, t, [("Then... ", w_), ("her.", WARM)], b(-26), b(-22) - .02)
# H  bigger, smaller
def sH(c, t):
    q = t - b(-22); u = ease(q/2.8); c.save(); x, y = hh(t, 3); zz = lerp(1.05, .80, u); ca(c, lerp(-20, 30, u) + x, 40 - 345/zz + y, zz); room(c, t, 0, 1., have=(0, 0, 0, 0), clock="2:00"); hL = lerp(800, 1080, u); hx = 330; lust(c, hx, 40, hL, t, face_=-1, n=(.16, .10), f=(-.17, .12), rise=1.25, cn=.3, cf=.3)
    for i, k in enumerate(IT): an = t*1.0 + i*PI/2; dz = math.sin(an); item(c, k, hx + 250*math.cos(an), 40 - hL*.50 + 42*dz, .80 + .12*dz)
    he(c, -300, 30, P(hip=.12, lean=.35, n=(.16, .22), f=(.10, .24), nf=(.24, .10), ff=(.20, .02), head=.45), F(o=.6, ly=.4, lx=.6, b=1.1, m=-.6), 1, h=lerp(500, 455, u), w=1., t=t); motes_(c, t); pix(c, t, 60, 620, -1000, 0, 60); c.restore(); cap(c, t, [("She got ", w_), ("bigger.", PK)], b(-22) + .04, b(-19)); cap(c, t, [("He got ", w_), ("smaller.", rgb('#aab2c6'))], b(-19), b(-16) - .02)
# I  the mask
def sI(c, t):
    q = t - b(-16); off = seg(t, b(-9.6), b(-8.4)); c.save(); x, y = hh(t, 3); ca(c, lerp(70, 150, ease(q/3.5)) + x, lerp(-430, -560, ease(q/3)) + y, lerp(1.25, 1.75, ease(q/3.2))); room(c, t, 0, 1., have=(0, 0, 0, 0)); lust(c, 330, 40, 800, t, face_=-1, n=(.14, .16), f=(-.16, .14), mask=0 if off > 0 else 1., rise=1.1, crack=0.)
    X_ = K(t, [(b(-16), -170.), (b(-13), 128., ease), (b(-9.6), 132.), (b(-8.6), 40., ease), (b(-8), 34.)]); p = seq(t, [(b(-16), P(KNEE, lean=.4, head=.1)), (b(-14), lambda w: P(gait(X_ + 300, 540, lean=.2), n=(.2, .1))), (b(-12.6), P(UP, hip=.47, lean=.10, n=(.24, -.14), head=-.25)), (b(-11), P(UP, hip=.485, lean=.16, n=(.31, -.27), head=-.30)), (b(-9.6), P(UP, hip=.485, lean=.16, n=(.31, -.27), head=-.30)), (b(-8.6), P(UP, hip=.45, lean=-.16, n=(.17, .10), f=(-.16, .1), nf=(.14, 0), ff=(-.16, 0), head=-.1))])
    J = he(c, X_, 30, p, F(o=1.1, lx=1, ly=-.9, b=.7 if off <= 0 else 1.2, m=-.2, mo=0 if off <= 0 else .8, pk=1 - seg(t, b(-14), b(-10))), 1, h=560, w=.9, t=t)
    if off > 0: maskd(c, J['nh'][0] + 12, J['nh'][1] - 18, 62, -.3 + .5*off)
    motes_(c, t); pix(c, t, 120, 560, -900, 0, 40); c.restore(); cap(c, t, [("\"Who ", w_), ("are", PK), (" you?\"", w_)], b(-14.5), b(-10.2))
# J  nobody
def sJ(c, t):
    q = t - b(-8); u = q/3.75; bgroom(c, 0, 1., 8*q); x, y = hh(t, 5); z = lerp(1.0, 1.22, ease(u)) + 1.6*ein(seg(t, b(-1.6), b(0))); c.save(); c.translate(W/2 + x, 470 + y); c.scale(z, z); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(15): a_ = lerp(-1.0, 1.0, i/14.); x0 = 250*math.sin(a_*1.35); ex = 420*a_ + 26*math.sin(t*1.6 + i); [(c.set_line_width(ww), c.set_source_rgba(*cc), c.move_to(x0*.6, -290 + 60*abs(a_)), c.curve_to(x0*1.5, -250, ex*1.05, 120, ex + 20*math.sin(t*1.3 + i*2), 760), c.stroke()) for ww, cc in ((88, INK), (68, mixc(rgb('#3a0b33'), PK, .10 + .22*(i % 3 == 0))))]
    circ(c, 0, 0, 262, INK); circ(c, 0, 0, 246, rgb('#050106')); c.save(); c.arc(0, 0, 246, 0, 2*PI); c.clip(); r = random.Random(int(t*24))
    for i in range(130): s_ = r.uniform(5, 26); c.rectangle(r.uniform(-250, 250), r.uniform(-250, 250), s_*2.4, s_*.5); c.set_source_rgba(*mixc(PK, (1, 1, 1, 1), r.random()*.6)[:3], r.uniform(.03, .20)); c.fill()
    k = .75 + .25*math.sin(t*7); rr(c, -118, -46, 236, 92, 18); c.set_source_rgba(*PK[:3], k); c.fill(); c.restore(); text(c, "NEXT", -22, 22, 62, w_, font="Anton", sp=3, out=0); poly(c, [(52, -22), (90, 0), (52, 22)], w_); c.restore(); cap(c, t, [("There was never ", w_), ("anybody", PK), (" there.", w_)], b(-6), b(-.7), 930, 78)
    t > b(-.7) and dark(c, .65)
# K  30.0 : the hands
def sK(c, t):
    if t >= b(3.5):
        e = t - b(3.5); u = ease(e/1.17); bgroom(c, 0, 1., 40*e); z = lerp(1.0, 1.35, u); sx, sy = 10*math.sin(t*53), 8*math.cos(t*47); c.save(); c.translate(sx, sy); r = random.Random(4); cuh(c, t, F(o=1.4, lx=-.5, b=1.2, m=-.4, mo=1.), 1, head=.10*math.sin(t*12), z=z, x0=60, w=.9)
        for i, (tx, ty) in enumerate(((1130, 330), (1180, 560), (1090, 800), (760, 190), (640, 850))): g = eout(seg(e, .05*i, .05*i + .30)); armto(c, 2150, 200 + 190*i, lerp(2050, tx, g) + 10*math.sin(t*14 + i), lerp(500, ty, g) + 10*math.cos(t*13 + i), 86, t, .08*(i - 2), curl=.45 + .4*g, an=PI*(1. + .05*(2 - i)))
        c.restore(); pinkedge(c, lerp(.3, .9, u)); t > 32.5 and (c.set_source_rgba(1, .72, .87, ease(seg(t, 32.5, b(6)))), c.paint()); return
    q = t - 30.; sx, sy = rshake(t, 30., 22, 3.2); c.save(); X_ = lerp(-330, 330, seg(q, .30, 1.9)**1.4); ca(c, lerp(-60, 200, ease(q/2.6)) + sx, -300 + sy, lerp(1.20, 1.55, ease(q/2.8)), .02*math.sin(t*9)); room(c, t, 0, 1., have=(0, 0, 0, 0)); GX, GY_ = 590, -210
    c.save(); c.translate(GX + 60, -230); c.scale(1.9, 1.9); phone(c, 0, 0, 1.15, .06*math.sin(t*22), play=False); c.restore(); r = random.Random(5); up = eout(seg(q, 0, .28)); py = 30; p = blend(P(UP, lean=-.3, n=(-.2, -.1), f=(.2, -.1), head=-.2), P(hip=.16, lean=-1.05, n=(-.30, -.02), f=(-.26, .05), nf=(.40, .06), ff=(.36, .16), head=.2), ease(seg(q, .15, .55)))
    for i in range(7): a_ = r.uniform(-1, 1); armto(c, GX + 60, -230 + 110*a_, lerp(GX, X_ + r.uniform(-300, 260), up) + 24*math.sin(t*9 + i), lerp(-230, r.uniform(-760, -120), up) + 24*math.cos(t*8 + i), 26, t, r.uniform(-.3, .3), curl=.4 + .4*math.sin(t*10 + i))
    J = he(c, X_, py, p, F(o=1.3, lx=-.6, b=1.2, m=-.4, mo=.9), 1, w=.9, t=0); [armto(c, GX + 40, -230 + 80*i, tx, ty, 32, t, .12*(i - 1), curl=1.1) for i, (tx, ty) in enumerate(((J['nf'][0] - 10, J['nf'][1] - 6), (J['hip'][0] + 20, J['hip'][1]), (J['sh'][0] + 26, J['sh'][1] + 10)))]
    for i in range(6): dust(c, X_ - 120, 40, t, 30.4 + .35*i, n=7, seed=i, R=80, col=(.8, .5, .7, 1))
    c.restore(); flash(c, t, 30., .9, .20); t > 32.45 and (c.set_source_rgba(1, .72, .87, ease(seg(t, 32.45, b(6)))), c.paint())
# L  inside the feed
HITT = [b(8), b(11), b(14), b(17)]
def feed(c, t, sp=1500, seed=1):
    vgrad(c, 0, 0, W, H, [(0, rgb('#0d0210')), (.5, rgb('#3d0a35')), (1, rgb('#0d0210'))])
    for lay, (sc, a) in enumerate(((.42, .30), (.70, .55))):
        for row in range(-1, 6):
            wd, hg = 430*sc, 250*sc; off = (t*sp*sc*.8 + row*173*sc) % (wd + 40*sc)
            for i in range(-1, int(W/(wd + 40*sc)) + 2): x = i*(wd + 40*sc) - off + wd; y = row*(hg + 44*sc) + (30 if lay else -20); rr(c, x, y, wd, hg, 16*sc); c.set_source_rgba(*mixc(PKD, PK, .12 + .25*((i*7 + row*3 + int(t*sp*sc*.8/(wd + 40*sc))) % 3 == 0))[:3], a); c.fill(); poly(c, [(x + wd*.44, y + hg*.36), (x + wd*.60, y + hg*.5), (x + wd*.44, y + hg*.64)], (1, .8, .9, a*.6))
    g = cairo.LinearGradient(0, 760, 0, H); g.add_color_stop_rgba(0, *PK[:3], .0); g.add_color_stop_rgba(1, *PK[:3], .35); c.set_source(g); c.rectangle(0, 760, W, 320); c.fill(); box(c, -20, 890, W + 40, 220, rgb('#14040f'), 0, PK, 8)
def sL(c, t):
    sx, sy = 0, 0
    for h_ in HITT: a_, b__ = rshake(t, h_, 20, 7); sx += a_; sy += b__
    got = sum(t >= h_ for h_ in HITT); w = 1 - got/4.; feed(c, t); c.save(); c.translate(W/2 + sx, 890 + sy); z = 1.42; c.scale(z, z); X_ = -150; dist = 5000 + 900*(t - 32); near = min(HITT, key=lambda h_: abs(t - h_ + .05)); d = t - near
    pose = lambda w__: gait(5000 + 900*(w__ - 32), 540, True); hit = P(hip=.42, lean=.36, n=(.36, -.03), f=(-.12, .10), nf=(.24, .02), ff=(-.32, .04)) if HITT.index(near) != 1 else P(hip=.46, lean=-.10, n=(-.10, .12), f=(.16, .05), nf=(.42, .40), ff=(-.06, 0))
    p = blend(pose(t), hit, ease(clamp(1 - abs(d)/.16)) if d < 0 else ease(clamp(1 - (d - .05)/.20)))
    r = random.Random(3)
    for i in range(9): y0 = -640 if i % 2 else 160; x0 = ((i*230 - t*620) % 2000) - 1000; reach = .5 + .5*math.sin(t*5 + i*1.7); armto(c, x0 + 200, y0, x0 + 60*math.sin(t*3 + i), lerp(y0, -300, .52*reach), 24, t, .15*(-1)**i, curl=.4 + .5*reach)
    for i, h_ in enumerate(HITT):                            # each arm brings back what she took
        e = t - h_
        if -1.0 < e < 0: gx = X_ + 215 - 900*e*1.05; armto(c, gx + 420, -760 if i != 1 else -620, gx, -330 if i != 1 else -200, 40, t, .16, curl=1., an=PI*.80); item(c, IT[i], gx - 24, -300 if i != 1 else -170, 1.15, .1*math.sin(t*9))
        if 0 <= e < .55: burst(c, X_ + 230, -320 if i != 1 else -190, t, h_, PKL, 360, n=20, seed=i); debris(c, X_ + 240, -320 if i != 1 else -190, t, h_, n=30, seed=i, col=PK, v=1100, size=40, dirx=.7, ground=0); u = ease(e/.5); item(c, IT[i], lerp(X_ + 210, X_ + 6, u), lerp(-300, -330, u) - 190*math.sin(PI*u), 1.15*(1 - .55*u), 4*u)
    for kk, a_ in ((.09, .10), (.045, .18)): guy(c, X_ - 900*kk*.5, 0, 540, pose(t - kk), 1, col=mixc(MAN, PKL, .5), lw=.068, hk=.112, outline=False, a=a_)
    J = he(c, X_, 0, p, F(o=1., b=-1., m=-.1 + .6*(got == 4), pk=0), 1, w=max(0, w), t=0, shoes=RUN); c.restore()
    speedlines(c, t, .30, seed=3, n=26, col=(1, .7, .85, 1)); cap(c, t, [[("Sleep.", WARM)], [("Focus.", WARM)], [("Strength.", WARM)], [("Her.", WARM)]][max(0, got - 1)], HITT[max(0, got - 1)], HITT[max(0, got - 1)] + 2.6*BT, 1020, 104) if got else None
# M  just one more
def sM(c, t):
    q = t - b(20); feed(c, t, 1900); sx, sy = 9*math.sin(t*47), 9*math.cos(t*41); c.save(); c.translate(W/2 + sx, 890 + sy); c.scale(1.30, 1.30); hx = lerp(-1000, -400, eout(seg(q, 0, 1.1))); lust(c, hx, 90, 770, t*1.8, face_=1, n=(.36, .06 + .05*math.sin(t*8)), f=(.30, .22), lean=.16, rise=1.5, cn=.35 + .3*math.sin(t*9), cf=.4, crack=seg(q, .2, 1.4)); X_ = lerp(120, 420, ease(q/2.3)); jump = seg(q, 1.75, 2.35)
    c.save(); ex = lerp(1500, 560, ease(q/2.3)); box(c, ex, -560, 330, 560, rgb('#fff3d6'), 14, INK, 12); poly(c, [(ex, 0), (ex + 330, 0), (ex + 200, 150), (ex - 260, 150)], (1, .95, .8, .35)); c.restore()
    p = gait(9000 + 1050*q, 540, True) if jump <= 0 else P(hip=.60, lean=.7, n=(.30, -.16), f=(.24, -.10), nf=(-.26, .74), ff=(-.36, .62), head=-.2); he(c, X_ + 260*jump, -20*math.sin(PI*min(1, jump*.8)), p, F(o=1.1, b=-.9, m=-.2, lx=.6), 1, t=0, shoes=RUN); c.restore(); speedlines(c, t, .4, seed=5, n=34, col=(1, .7, .85, 1)); cap(c, t, [("\"Just one more...\"", PK)], b(20) + .1, b(24.6), 1020, 104); t > b(24.4) and (c.set_source_rgba(1, .97, .88, ease(seg(t, b(24.4), b(25)))), c.paint())
# N  the drawer
SLAM = b(28)
def sN(c, t):
    q = t - b(25); sl = seg(t, SLAM - .13, SLAM); sx, sy = rshake(t, SLAM, 26, 7); c.save(); x, y = hh(t, 3); ca(c, 330 + x + sx, -262 + y + sy, 1.80 + .10*q); lit = 1 - seg(t, SLAM, SLAM + .02); room(c, t, 0, .85*lit, have=(0, 0, 0, 0), clock="4:59", bed_=True); op = 1 - ein(sl); c.save()
    if op > 0:
        box(c, 322 - 70*op, -176, 158, 76, rgb('#1a0d18'), 5, INK, 6); poly(c, [(322 - 70*op, -176), (480 - 70*op, -176), (440 - 70*op, -330), (360 - 70*op, -330)], (*PK[:3], .30*op)); r = random.Random(6)
        for i in range(5): armto(c, 400 - 70*op, -150, lerp(400, 400 + (-210, -120, -10, 90, 170)[i], op) - 70*op, lerp(-160, -330 - 40*(i % 3), op) + 9*math.sin(t*12 + i), 17, t, .15*(i - 2)*.6, curl=.5 + .5*math.sin(t*11 + i))
    c.restore(); op > 0 and box(c, 322 - 70*op - 6, -112, 170, 62, rgb('#6b4f42'), 5, INK, 6)
    he(c, 170, 30, seq(t, [(b(25), P(UP, lean=.34, n=(.26, .06), f=(.22, .10), nf=(.14, 0), ff=(-.20, 0))), (SLAM - .4, P(UP, lean=.0, n=(.23, -.05), f=(.19, -.02), nf=(.12, 0), ff=(-.20, 0))), (SLAM, P(UP, hip=.40, lean=.62, n=(.27, .19), f=(.23, .21), nf=(.16, 0), ff=(-.24, 0)), ein), (b(30), P(UP, hip=.40, lean=.58, n=(.27, .20), f=(.23, .22), nf=(.16, 0), ff=(-.24, 0)))]), F(o=1. if t < SLAM else .1, b=-1., m=-.3, mo=.6 if b(26) < t < b(26.8) else 0, lx=.6, ly=.4), 1, t=0, shoes=RUN); burst(c, 400, -140, t, SLAM, w_, 220, n=16); c.restore(); cap(c, t, [("\"No.\"", w_)], b(26), b(28), 1010, 150); flash(c, t, SLAM, .5, .10)
# O  the shelf again
PUT = [b(31), b(33), b(35)]
def sO(c, t):
    q = t - b(30); L = ease(seg(q, .1, 2.4)); c.save(); x, y = hh(t, 3); u = ease(q/3.7); ca(c, lerp(-170, 60, u) + x, SHY + 40 + y, 1.95); have = [1 if t >= p_ else 0 for p_ in PUT] + [0]; room(c, t, L, 0, have=have, clock="6:30"); k = min(range(3), key=lambda i: abs(t - PUT[i])); d = t - PUT[k]; X_ = K(t, [(b(30), IX[0] - 120.), (PUT[0], IX[0] - 118.), (PUT[1], IX[1] - 118.), (PUT[2], IX[2] - 118.), (b(36.6), 318., ease), (b(38), 322.)])
    hold = d < 0 and d > -.62; up = ease(seg(d, -.45, 0)) if d < 0 else 1 - ease(seg(d, .08, .4)); p = P(UP, hip=.47, lean=.05, n=(lerp(.14, .22, up), lerp(.10, -.16, up)), f=(-.04, .30), head=-.12); J = he(c, X_, 60, p, fmix(F(o=1.05, ly=-.5, m=.3 + .5*L, b=.0, lx=.6), F(o=.95, ly=-.3, m=-.5, b=.9, lx=.8), seg(t, b(35.4), b(36.6))), -1 if t > b(36.7) else 1, h=600, w=0, t=t)
    hold and item(c, IT[k], J['nh'][0] + 6, J['nh'][1] - 6, 1.); [burst(c, IX[i], SHY - 30, t, PUT[i], WARM, 120, n=12, seed=i) for i in range(3)]
    if t > b(36): e = seg(t, b(36), b(36.6)); c.set_source_rgba(.35, .22, .12, .75*e); c.set_line_width(5); c.set_dash([12, 10]); c.rectangle(IX[3] - 44, SHY - 96, 88, 96); c.stroke(); c.set_dash([])
    motes_(c, t, .7*L); c.restore(); cap(c, t, [("So he took it ", w_), ("back.", WARM)], b(31), b(35.6)); cap(c, t, [("One was still missing.", w_)], b(35.8), b(38) - .02)
# P  the table again
def sP(c, t):
    q = t - b(38)
    if t < b(42):
        c.save(); x, y = hh(t, 3); u = ease(q/1.9); ca(c, lerp(40, 0, u) + x, -330 + y, 1.28 + .05*q); cafe(c, t); chairs(c); X_ = K(t, [(b(38), -700.), (b(40.4), -330., lin), (b(41), -300., eout)]); girl(c, 235, 0, 515, P(SEAT, n=(.22, .12), head=.02), fmix(F(o=.7, ly=.8, b=.6, m=-.3), F(o=1.15, lx=.9, ly=-.5, b=.4, bh=.9, m=.1), seg(t, b(40), b(40.8))), -1); table_(c, 1); he(c, X_, 0, gait(X_ + 800, 540) if t < b(40.7) else P(UP, head=.1, n=(.10, .28)), F(o=1., lx=.8, ly=.2, b=.5, m=.25), 1, t=t, shoes=RUN); c.restore()
    elif t < b(45.5):
        e = t - b(42); blurbg(c, 'cafe', lambda k_: (k_.save(), ca(k_, 180, -420, 1.9), cafe(k_, 0.), k_.restore()), 32, 10*e); cug(c, t, F(o=1.1, lx=.7, ly=-.2, b=.6, m=-.05, mo=.45*(math.sin(t*17) > 0)*(e < 1.)), -1, z=1.0 + .05*e)
    else:
        e = t - b(45.5); blurbg(c, 'cafe2', lambda k_: (k_.save(), ca(k_, -180, -420, 1.9), cafe(k_, 0.), k_.restore()), 32, -10*e); wm = seg(t, b(48.2), b(48.8))
        if t < b(48.2): cuh(c, t, F(o=1.15, lx=.6, ly=0, bh=.5, b=.25, m=.35, mo=.4*(math.sin(t*15) > 0)*(.2 < e < .9)), 1, z=1.02 + .05*e)
        else: cug(c, t, fmix(F(o=1.1, lx=.7, b=.9, m=-.1), F(o=1.0, lx=.7, b=.5, bh=.6, m=1., happy=1. if t > b(49) else 0, tear=.0), wm), -1, z=1.06 + .05*(t - b(48.2)))
    cap(c, t, [("\"You look different.\"", rgb('#ffd9a8'))], b(42), b(45.4)); cap(c, t, [("\"I can ", w_), ("see", WARM), (" you now.\"", w_)], b(45.5), b(49.9))
# Q  2 AM again
def sQ(c, t):
    q = t - b(50); c.save(); x, y = hh(t, 3); kn = sum(math.exp(-(t - b(k_))*9)*math.sin(t*90)*5 for k_ in (52, 52.5, 53.5) if t >= b(k_)); ca(c, lerp(-40, 92, ease(q/3)) + x, lerp(-330, -230, ease(q/3)) + y, lerp(1.25, 1.85, ease(q/3))); room(c, t, 0, 0, have=(1, 1, 1, 1), light_in=.55 + .45*math.sin(t*6)); c.save(); c.translate(kn, 0); box(c, 322, -170, 158, 70, rgb('#5e463b'), 5, INK, 5); circ(c, 401, -135, 8, rgb('#a08848')); box(c, 328, -103, 146, 6, (*PKL[:3], .9)); c.restore()
    he(c, -120, -150, P(LIEB, hip=.09 + .004*math.sin(t*2)), F(o=0., m=.5, b=0), 1, t=0); quilt(c, x0=-190, bump=3 + 4*math.sin(t*2)); motes_(c, t, .3); c.restore(); cap(c, t, [("She still ", w_), ("knocks.", PK)], b(50.5), b(53.4)); cap(c, t, [("He just doesn't open.", w_)], b(53.6), b(57) - .02)
def sR(c, t):                                                # she turns to you, and it begins again
    q = t - b(57); fA(c, t, up=eout(seg(q, .15, .9))); cap(c, t, [("Is she calling ", w_), ("you", PK), (" right now?", w_)], b(58), 59.85, 170, 92)
SH_ = [(0, sA), (b(-58), sB), (b(-50), sC), (b(-46), sD), (b(-42), sE), (b(-38), sF), (b(-34), sG), (b(-22), sH), (b(-16), sI), (b(-8), sJ), (30., sK), (b(6), sL), (b(20), sM), (b(25), sN), (b(30), sO), (b(38), sP), (b(50), sQ), (b(57), sR)]
def draw(c, t): i = max(k for k in range(len(SH_)) if t >= SH_[k][0] - 1e-6); SH_[i][1](c, t); 0 <= t - b(30) < .35 and dark(c, 1 - ease((t - b(30))/.35))
ED.HITS = [30.] + HITT + [SLAM]; ED.BEAT = BT; ED.DROP = 30.; ED.END = b(28); FAST = ((b(6), b(25)),); ED.SPEED = lambda t: 700. if any(a < t < b_ for a, b_ in FAST) else 0.
if __name__ == "__main__":
    if sys.argv[1] == 'go': render(draw, DUR, '/home/claude/neon2/out/lust_v.mp4'); print('video ok')
    else:
        ims = []
        for t in [float(x) for x in sys.argv[2].split(',')]: s_, c_ = surf(W, H); draw(c_, t); im = cv2.resize(finish(s_), (960, 540), interpolation=cv2.INTER_AREA); cv2.putText(im, f'{t:.1f}', (5, 16), 0, .5, (0, 255, 255), 1); ims.append(im)
        while len(ims) % 2: ims.append(np.zeros_like(ims[0]))
        cv2.imwrite('/tmp/l2.jpg', np.vstack([np.hstack(ims[i:i+2]) for i in range(0, len(ims), 2)]), [1, 88])
