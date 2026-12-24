from world import *
RED, PUR, GOLD, GREEN, BLUE, ORG = rgb('#ff4d62'), rgb('#6d45c9'), rgb('#ffcf5c'), rgb('#4fd08a'), rgb('#4fb4ff'), rgb('#ff8a4c')
LPUR = rgb('#c9b2ff')
SKY = dict(
 day=dict(sky=[(0, rgb('#2f6fc4')), (.45, rgb('#7db8ea')), (.72, rgb('#dff0f7'))], far='#8fb2d6', mid='#6488b4', near='#46648f', g=('#8a93a8', '#3d4356'), walk='#b8bfce', sun=(800, 480, 80, rgb('#fff3c4')), win=.0, rim=None, clouds=(9, (1, 1, 1, .10))),
 sunset=dict(sky=[(0, rgb('#2b2250')), (.4, rgb('#8b3f72')), (.6, rgb('#ef7a5a')), (.72, rgb('#ffc27a'))], far='#8f4f74', mid='#643860', near='#402748', g=('#5a4358', '#221a2e'), walk='#8c6a7a', sun=(760, 1060, 110, rgb('#ffd08a')), win=.12, rim=rgb('#ffb080', .3), clouds=(8, (1, .8, .75, .06))),
 night=dict(sky=[(0, rgb('#050817')), (.45, rgb('#0f1c40')), (.72, rgb('#263f74'))], far='#1a2c54', mid='#122143', near='#0b1630', g=('#22304f', '#080d1b'), walk='#33436a', sun=(270, 560, 56, rgb('#e4ecff')), win=.38, rim=None, clouds=(3, (.6, .75, 1, .03))),
 rain=dict(sky=[(0, rgb('#1a212e')), (.5, rgb('#38465a')), (.72, rgb('#5b6b7e'))], far='#48586c', mid='#344256', near='#232e40', g=('#3a4658', '#10151f'), walk='#55637a', sun=None, win=.2, rim=None, clouds=(12, (.1, .13, .2, .18))),
 snow=dict(sky=[(0, rgb('#5d7394')), (.5, rgb('#9db2ca')), (.72, rgb('#dbe6ef'))], far='#a9bccf', mid='#8399b2', near='#617791', g=('#eef4fa', '#a9bbce'), walk='#ffffff', sun=None, win=.16, rim=rgb('#ffffff', .6), clouds=(10, (1, 1, 1, .10))),
 dawn=dict(sky=[(0, rgb('#22306a')), (.35, rgb('#7a64a8')), (.56, rgb('#f5a07e')), (.72, rgb('#ffe3a6'))], far='#a07ba3', mid='#75608f', near='#4c4274', g=('#6b5876', '#2a2340'), walk='#a78a9c', sun=(790, 1010, 140, rgb('#ffe6a8')), win=.05, rim=rgb('#ffe0b0', .5), clouds=(8, (1, .85, .8, .07))))
def _bld(w, h, lo, hi, bw, col, win, seed, rim=None, detail=False):
    s, c = surf(w, h); r = random.Random(seed); x = 0; base = rgb(col)
    while x < w:
        ww = min(r.randint(*bw), w - x); hh = int(r.uniform(lo, hi)*h)
        if w - x - ww < bw[0]*.5: ww = w - x
        k = r.uniform(.9, 1.1); cc = tuple(min(1, v*k) for v in base[:3]) + (1,)
        vgrad(c, x, h-hh, ww, hh, [(0, cc), (1, mixc(cc, (0, 0, 0, 1), .18))])
        if rim: c.set_source_rgba(*rim); c.rectangle(x, h-hh, ww, 5); c.fill()
        if detail and r.random() < .5: c.set_source_rgba(*mixc(cc, (0, 0, 0, 1), .15)); c.rectangle(x + ww*.3, h-hh-46, 46, 46); c.rectangle(x + ww*.65, h-hh-80, 8, 80); c.fill()
        sx, sy = (30, 40) if detail else (22, 30)
        for wy in range(h-hh+22, h-14, sy):
            for wx in range(x+14, x+ww-18, sx):
                on = r.random() < win; c.set_source_rgba(*((1, .86, .55, .85) if on else (*mixc(cc, (0, 0, 0, 1), .22)[:3], .8))); c.rectangle(wx, wy, sx*.45, sy*.45); c.fill()
        x += ww
    return s
_S = {}
def S(m):
    if m not in _S:
        p = SKY[m]; _S[m] = dict(sky=sky_img(p['sky'], stars=160 if m == 'night' else 20 if m in ('sunset', 'dawn') else 0, sun=p['sun'], clouds=p['clouds'][0], ccol=p['clouds'][1], seed=3),
            far=_bld(2400, 560, .35, .95, (80, 160), p['far'], p['win']*.8, 1, p['rim']), mid=_bld(2400, 440, .35, .92, (130, 240), p['mid'], p['win'], 2, p['rim'], True), near=_bld(2400, 260, .3, .9, (200, 380), p['near'], p['win']*.8, 6, p['rim'], True))
    return _S[m]
def modes(t, M):
    for (a, m), (b, n) in zip(M, M[1:]):
        if a <= t < b: return m, n, (0 if m == n else ease((t-a)/(b-a)))
    return M[-1][1], M[-1][1], 0
def city(c, cam, m, n, u, road=True, slope=None):
    for md, a in ((m, 1.), (n, u)):
        if a <= .003: continue
        L = S(md); c.set_source_surface(L['sky'], 0, 0); c.paint_with_alpha(a); strip(c, L['far'], cam, .10, 10, a); strip(c, L['mid'], cam, .24, 12, a); strip(c, L['near'], cam, .45, 14, a)
    c.save(); cam.apply(c); x0 = cam.x - 1300/cam.z; ww = 2600/cam.z
    for md, a in ((m, 1.), (n, u)):
        if a <= .003: continue
        p = SKY[md]; c.push_group(); g0, g1, wk = rgb(p['g'][0]), rgb(p['g'][1]), rgb(p['walk'])
        vgrad(c, x0, -50, ww, 160, [(0, wk), (1, mixc(wk, (0, 0, 0, 1), .22))]); vgrad(c, x0, 110, ww, 1300, [(0, g0), (.5, g1), (1, g1)])
        c.set_source_rgba(0, 0, 0, .28); c.rectangle(x0, 106, ww, 9); c.fill(); c.set_source_rgba(0, 0, 0, .10); k = math.floor(x0/230)
        while k*230 < x0 + ww: c.move_to(k*230, -50); c.line_to(k*230 - 34, 106); c.set_line_width(4); c.stroke(); k += 1
        k = math.floor(x0/300)
        while road and k*300 < x0 + ww: poly(c, [(k*300, 250), (k*300+160, 250), (k*300+150, 268), (k*300-12, 268)], (1, 1, 1, .45)); k += 1
        c.pop_group_to_source(); c.paint_with_alpha(a)
    c.restore()
def lamps(c, cam, m, u=1.):
    x0 = cam.x - 1300/cam.z; k = math.floor(x0/900)
    while k*900 < x0 + 2600/cam.z:
        x = k*900 + 200; c.set_source_rgba(*rgb('#1c2233')); c.rectangle(x - 7, -640, 14, 610); c.fill(); c.set_line_width(12); c.move_to(x, -632); c.curve_to(x + 10, -690, x + 60, -690, x + 100, -672); c.stroke()
        if m in ('night', 'rain'):
            g = cairo.LinearGradient(0, -665, 0, -20); g.add_color_stop_rgba(0, 1, .85, .5, .30*u); g.add_color_stop_rgba(1, 1, .85, .5, .02); c.set_source(g); c.move_to(x + 78, -665); c.line_to(x + 122, -665); c.line_to(x + 270, -20); c.line_to(x - 70, -20); c.close_path(); c.fill()
        box(c, x + 70, -678, 60, 14, (1, .9, .6, 1) if m in ('night', 'rain') else rgb('#3a4258'), 6); k += 1
def rain(c, t, a, n=150, seed=2, slant=.25, col=(.75, .85, 1, 1)):
    r = random.Random(seed); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(n):
        v = r.uniform(2300, 3300); y = (t*v + r.uniform(0, 1600)) % 1400 - 160; x = (r.uniform(0, W + 700) - y*slant) ; L = r.uniform(40, 110); c.set_source_rgba(*col[:3], a*r.uniform(.15, .6)); c.set_line_width(r.uniform(1.5, 4)); c.move_to(x, y); c.line_to(x - L*slant, y + L); c.stroke()
def snow(c, t, a, n=130, seed=2):
    r = random.Random(seed)
    for i in range(n):
        v = r.uniform(150, 420); y = (t*v + r.uniform(0, 1200)) % 1200 - 60; x = (r.uniform(0, W + 300) + 60*math.sin(t*1.3 + i) - t*r.uniform(80, 260)) % (W + 100) - 50; circ(c, x, y, r.uniform(3, 9), (1, 1, 1, a*r.uniform(.4, .95)))
def foe(c, x, y, h, pose, face=1, name="DOUBT", col=PUR, lab=LPUR, a=1., rot=0., lw=.07):
    if abs(rot) < .1 and a > .9: shadow(c, x, y, h)
    return man(c, x, y, h, P(pose, rot=rot), face, col=col, far=mixc(col, (0, 0, 0, 1), .42), label=name, lab_col=lab, eyes=(1, 1, 1, 1), a=a, lw=lw)
def counter(c, big, small, y=330, col=(1, 1, 1, 1), pct=None, scale=1., barcol=GOLD):
    text(c, big, 540, y, 150, col, font="Anton", sp=6, out=.07, scale=scale); small and text(c, small, 540, y + 62, 40, (1, 1, 1, .88), sp=8, out=.1)
    if pct is not None: box(c, 240, y + 92, 600, 14, (0, 0, 0, .45), 7); box(c, 240, y + 92, max(14, 600*clamp(pct)), 14, barcol, 7)
def flash(c, t, t0, a=.75, d=.16):
    if t0 <= t < t0 + d: c.set_source_rgba(1, 1, 1, a*(1 - (t-t0)/d)); c.paint()
class Path:
    """x(t) through keys + distance travelled, for planted feet"""
    def __init__(s, keys, dur): s.f = smooth(keys); s.T = np.arange(0, dur + 1, 1/240.); v = np.array([s.f(t) for t in s.T]); s.D = np.concatenate([[0], np.cumsum(np.abs(np.diff(v)))])
    def __call__(s, t): return s.f(t)
    def d(s, t): return float(np.interp(t, s.T, s.D))
FLAT = P(hip=.10, lean=1.5, n=(.18, .10), f=(.22, .06), nf=(-.42, .02), ff=(-.40, .0), head=-.3)
PUSHUP = P(hip=.26, lean=1.05, n=(.12, .25), f=(.16, .25), nf=(-.26, .02), ff=(-.36, .02), head=-.7)
KNEE = P(hip=.27, lean=.16, n=(.14, .27), f=(-.05, .30), nf=(.20, .0), ff=(-.22, .02), head=.25)
UP = P(hip=.46, lean=.05, n=(.05, .32), f=(-.03, .32), nf=(.06, 0.), ff=(-.08, 0.), head=.1)
FIST = P(KNEE, n=(.12, .10), head=-.25)
THROWN = P(hip=.95, lean=.5, n=(.26, -.16), f=(-.2, -.2), nf=(-.32, .78), ff=(-.05, .6), rot=.6, head=-.2)
WIND = P(hip=.40, lean=.25, n=(-.25, .02), f=(.12, .1), nf=(.16, 0.), ff=(-.22, .02))
PUNCH = P(hip=.42, lean=.34, n=(.36, .0), f=(-.12, .10), nf=(.22, 0.), ff=(-.30, .02), head=0.)
HAND = P(hip=.45, lean=.22, n=(.34, .10), f=(-.05, .32), nf=(.12, 0.), ff=(-.10, 0.), head=.1)
GRAB = P(hip=.42, lean=.42, n=(.30, .10), f=(.28, .16), nf=(.16, 0), ff=(-.22, .0), head=.1)
SIT = P(hip=.24, lean=.08, n=(.22, .16), f=(.20, .18), nf=(.24, 0), ff=(.18, 0), head=.2)
CHEER = P(hip=.47, lean=-.04, n=(.10, -.33), f=(-.10, -.33), nf=(.07, 0), ff=(-.07, 0), head=-.2)
