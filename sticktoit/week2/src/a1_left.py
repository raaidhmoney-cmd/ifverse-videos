"""1. They Left You. Keep Going. 28 s. Track: FUNK UNIVERSO, drop 28.0 -> 9.0"""
from world import *
DUR = 28.0; DROP = 9.0; B = .4644; HM = 560
PAL = dict(
 dusk=dict(sky=[(0, rgb('#1a1636')), (.35, rgb('#5a2c5e')), (.58, rgb('#d8604f')), (.70, rgb('#ffb067'))], m=('#6b3a62', '#8d4a63'), n=('#43264d', '#5a2f52'), d=('#2c1a38', '#33203c'), g=('#4a3345', '#1c1424'), sun=(760, 1090, 120, rgb('#ffc37a')), rim=rgb('#ffa676', .35)),
 storm=dict(sky=[(0, rgb('#1d1a22')), (.4, rgb('#57443f')), (.7, rgb('#a97f58'))], m=('#75594c', '#8a6a54'), n=('#4f3d3a', '#604a41'), d=('#352a2d', '#3d3031'), g=('#54433e', '#211a1d'), sun=None, rim=None),
 night=dict(sky=[(0, rgb('#050817')), (.45, rgb('#101f45')), (.7, rgb('#27477c'))], m=('#1a2f5a', '#22406e'), n=('#101f40', '#16294e'), d=('#0a142c', '#0d1934'), g=('#1b2a4a', '#070c1a'), sun=(250, 560, 62, rgb('#dfe9ff')), rim=rgb('#7fa9ff', .25)),
 dawn=dict(sky=[(0, rgb('#1d2a5c')), (.35, rgb('#6c5b9e')), (.56, rgb('#f29b7c')), (.70, rgb('#ffe0a0'))], m=('#8a6a9b', '#c98a93'), n=('#574a7c', '#7d5f86'), d=('#352f58', '#443a62'), g=('#5a4a66', '#221c38'), sun=(800, 1010, 150, rgb('#ffe2a0')), rim=rgb('#ffd9a0', .5)))
A = {}
for k, p in PAL.items():
    q = lambda s: rgb(s)
    A[k] = dict(sky=sky_img(p['sky'], stars=170 if k == 'night' else 25 if k == 'dusk' else 0, sun=p['sun'], clouds=7 if k != 'night' else 3, ccol=(1, .8, .75, .06) if k != 'night' else (.6, .75, 1, .03)),
        m=ridge(2400, 620, .25, .85, 200, q(p['m'][0]), q(p['m'][1]), 4, rim=p['rim']), n=ridge(2400, 420, .2, .8, 300, q(p['n'][0]), q(p['n'][1]), 7, mesa=True, rim=p['rim']), d=ridge(2400, 150, .25, .8, 150, q(p['d'][0]), q(p['d'][1]), 9))
    s, c = surf(2400, 260); r = random.Random(5); dc = q(p['d'][0])       # poles + cactus
    c.set_source_rgba(*dc)
    for x in (300, 1500): c.rectangle(x, 0, 12, 260); c.rectangle(x - 50, 26, 112, 9)
    c.fill(); c.set_line_width(26); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for x, hh in ((850, 150), (2050, 190)):
        c.move_to(x, 260); c.line_to(x, 260 - hh); c.stroke(); c.set_line_width(18); c.move_to(x, 260 - hh*.4); c.line_to(x + 46, 260 - hh*.45); c.line_to(x + 46, 260 - hh*.8); c.stroke(); c.move_to(x, 260 - hh*.3); c.line_to(x - 42, 260 - hh*.35); c.line_to(x - 42, 260 - hh*.6); c.stroke(); c.set_line_width(26)
    A[k]['p'] = s
MODE = [(0, 'dusk'), (5.2, 'dusk'), (6.6, 'storm'), (8.7, 'storm'), (9.3, 'night'), (15.8, 'night'), (18.2, 'dawn'), (99, 'dawn')]
def mode(t):
    for (a, m), (b, n) in zip(MODE, MODE[1:]):
        if a <= t < b: return m, n, (0 if m == n else ease((t-a)/(b-a)))
# ---- hero path: world x over time ----
X = smooth([(0.0, 300), (.42, 470), (.8, 560), (2.7, 575), (3.2, 640), (4.0, 1010), (5.4, 1300), (5.9, 1430), (6.6, 1700), (7.4, 1830), (8.0, 1885), (8.6, 1900), (9.0, 1930), (9.6, 2500), (11., 4200), (13., 6900), (15., 9600), (17., 12100), (19., 14300), (20.4, 15500), (21.3, 15840), (21.9, 15860), (22.6, 15700), (23.1, 15645), (24.6, 15645), (25.2, 15960), (28., 19000)])
XT = np.arange(0, DUR + 1, 1/240.); XV = np.array([X(t) for t in XT]); DD = np.concatenate([[0], np.cumsum(np.abs(np.diff(XV)))])
dist = lambda t: float(np.interp(t, XT, DD))
KM = lambda t: K(t, [(0, 100.), (3.0, 100.), (5.4, 97., lin), (8.6, 92., lin), (9.0, 92.), (17.6, 11., lin), (20.4, 5., lin), (24.7, 5.), (27.4, 0., lin)])
CAR0 = 420; WRECK = 15150
# ---- poses ----
THROWN = P(hip=.95, lean=.5, n=(.26, -.16), f=(-.2, -.2), nf=(-.32, .78), ff=(-.05, .6), rot=.6, head=-.2)
FLAT = P(hip=.10, lean=1.5, n=(.18, .10), f=(.22, .06), nf=(-.42, .02), ff=(-.40, .0), head=-.3)
PUSH = P(hip=.26, lean=1.05, n=(.12, .25), f=(.16, .25), nf=(-.26, .02), ff=(-.36, .02), head=-.7)
KNEE = P(hip=.27, lean=.16, n=(.14, .27), f=(-.05, .30), nf=(.20, .0), ff=(-.22, .02), head=.25)
UP = P(hip=.46, lean=.05, n=(.05, .32), f=(-.03, .32), nf=(.06, 0.), ff=(-.08, 0.), head=.1)
FIST = P(KNEE, n=(.12, .10), head=-.25)
JUMP = P(hip=.80, lean=.35, n=(.28, -.08), f=(-.25, .02), nf=(.26, .72), ff=(-.34, .62), head=-.15)
SMASH = P(hip=.44, lean=.62, n=(.20, .06), f=(.16, .10), nf=(.22, 0.), ff=(-.34, .04), head=.05)
PUNCH = P(hip=.42, lean=.34, n=(.36, .0), f=(-.12, .10), nf=(.22, 0.), ff=(-.30, .02), head=0.)
WIND = P(hip=.40, lean=.25, n=(-.25, .02), f=(.12, .1), nf=(.16, 0.), ff=(-.22, .02))
HAND = P(hip=.45, lean=.22, n=(.34, .10), f=(-.05, .32), nf=(.12, 0.), ff=(-.10, 0.), head=.1)
walk = lambda t: gait(dist(t), HM, False)
heavy = lambda t: gait(dist(t)*1.25, HM, False, lean=.60 + .05*math.sin(t*9))
drag = lambda t: P(gait(dist(t)*1.1, HM, False, lean=.34), n=(-.08, .16), f=(-.12, .14))
runp = lambda t: gait(dist(t), HM, True)
def arrive(t0, pose, base=runp, a=.14, b=.10, c_=.22): return [(t0-a-b, base), (t0-b*.4, pose), (t0+.06, pose), (t0+.06+c_, base)]
HERO = [(0, THROWN), (.36, P(THROWN, hip=.35, rot=1.0)), (.46, FLAT, ein), (1.25, FLAT), (1.65, PUSH), (2.15, KNEE), (2.7, UP), (3.0, walk), (3.75, walk), (3.95, drag), (5.12, drag), (5.28, WIND), (5.42, PUNCH, eout), (5.62, PUNCH), (5.95, walk), (6.5, heavy), (7.9, heavy), (8.2, P(KNEE, lean=.5)), (8.45, FIST), (8.85, FIST), (9.05, runp, eout)] + \
    arrive(11.15, JUMP, a=.18, b=.22, c_=.30) + arrive(13.0, SMASH) + [(14.5, runp), (14.68, WIND), (14.80, PUNCH, eout), (14.95, PUNCH), (15.2, runp)] + \
    [(20.3, runp), (20.9, walk), (21.4, UP), (21.9, UP), (22.05, walk), (22.85, walk), (23.1, HAND), (24.45, HAND), (24.7, UP), (24.95, runp)]
hero_face = lambda t: -1 if 21.95 < t < 24.6 or 5.26 < t < 5.78 else 1
CAMK = smooth([(0, (430, -300, 1.30)), (.9, (640, -250, 1.34)), (1.9, (690, -230, 1.30)), (3.0, (760, -260, 1.20)), (4.2, (1060, -290, 1.26)), (5.4, (1390, -280, 1.34)), (6.6, (1760, -270, 1.16)), (8.1, (1960, -230, 1.36)), (8.8, (1950, -230, 1.62)), (9.0, (1975, -230, 1.62)), (9.7, (2720, -280, 1.28)), (11., (4420, -290, 1.26)), (13., (7060, -280, 1.30)), (15., (9760, -280, 1.28)), (17., (12330, -290, 1.18)), (19., (14480, -290, 1.14)), (20.4, (15560, -280, 1.18)), (21.6, (15640, -280, 1.20)), (22.8, (15460, -280, 1.34)), (24.6, (15430, -290, 1.42)), (25.4, (15900, -300, 1.22)), (28, (18900, -350, 1.12))])
SH = shaker([(.44, 26), (5.38, 22), (9.0, 26), (13.0, 30), (14.8, 26)])
RED, PUR, SAND = rgb('#ff5063'), rgb('#9b6bff'), (.86, .68, .47, 1)
FR = [rgb('#ff7a59'), rgb('#4fc3f7'), rgb('#ffd54f')]
def car(c, x, t, heads=True, speed=0., wreck=False):
    y = -4*abs(math.sin(t*22))*(speed > 0); col, dk = rgb('#d3394a'), rgb('#8e1f33')
    shade(c, x + 330, 6, 430, (0, 0, 0), .5, ry=30)
    if heads:                                            # friends in an open car
        for i, fx in enumerate((150, 305, 450)):
            lau = math.sin(t*17 + i*2)*.05
            pose = P(hip=.10, lean=-.12 + lau, n=(.25, .02 if i else -.05), f=(.2, .1), nf=(.2, .0), ff=(.2, .0), head=-.25 + lau*3)
            if i == 0 and t < 1.2: pose = P(pose, n=(-.36, .06), lean=-.3)
            if i == 1: pose = P(pose, n=(-.30, -.16 + lau))
            man(c, x + fx, y - 150, 400, pose, col=FR[i], lw=.062)
    c.save(); c.translate(x, y)
    c.move_to(0, -80); c.curve_to(0, -190, 30, -205, 70, -208); c.line_to(520, -205); c.curve_to(620, -200, 700, -175, 705, -110); c.line_to(705, -62); c.line_to(0, -62); c.close_path()
    g = cairo.LinearGradient(0, -210, 0, -60); g.add_color_stop_rgba(0, *mixc(col, (1, 1, 1, 1), .18)); g.add_color_stop_rgba(.35, *col); g.add_color_stop_rgba(1, *dk); c.set_source(g); c.fill_preserve(); c.set_source_rgba(*INK); c.set_line_width(8); c.stroke()
    c.move_to(505, -205); c.line_to(560, -305); c.set_source_rgba(.75, .88, 1, .75); c.set_line_width(9); c.stroke()
    c.set_source_rgba(*INK[:3], .7); c.set_line_width(4); c.move_to(215, -200); c.line_to(215, -70); c.move_to(395, -200); c.line_to(395, -70); c.stroke(); box(c, 235, -165, 34, 9, (.95, .9, .9, 1), 4)
    box(c, 676, -150, 30, 34, rgb('#fff0b0') if not wreck else rgb('#6b6455'), 8, INK, 5); box(c, -4, -160, 20, 40, rgb('#ff3040'), 6, INK, 5)
    if wreck:
        c.save(); c.translate(530, -204); c.rotate(-.75); box(c, 0, -10, 170, 16, dk, 6, INK, 6); c.restore()
    for i, wx in enumerate((140, 560)):
        circ(c, wx, -52, 58, INK); circ(c, wx, -52, 30, rgb('#8d93a5')); c.set_source_rgba(*INK); c.set_line_width(7)
        for k in range(3): an = (x/58. if speed else 0) + k*PI/3; c.move_to(wx + 28*math.cos(an), -52 + 28*math.sin(an)); c.line_to(wx - 28*math.cos(an), -52 - 28*math.sin(an)); c.stroke()
    c.restore()
CARX = lambda t: 400 + 760*t + 1500*max(0, t - .15)**2
def sign(c, x, s1, s2, col=rgb('#1f7a4d')):
    box(c, x - 8, -330, 16, 330, rgb('#8a8f9e'), 0, INK, 5); box(c, x - 170, -520, 340, 200, col, 18, INK, 9); rr(c, x - 158, -508, 316, 176, 12); c.set_source_rgba(1, 1, 1, .9); c.set_line_width(5); c.stroke()
    text(c, s1, x, -435, 52, sp=2, out=0); text(c, s2, x, -355, 74, font="Anton", sp=4, out=0)
def gate(c, x):
    for dx in (-10, 420): box(c, x + dx, -760, 26, 770, rgb('#e9ecf5'), 0, INK, 6)
    box(c, x - 40, -800, 510, 130, rgb('#ffcf5c'), 14, INK, 9); text(c, "SUCCESS", x + 215, -706, 84, INK, font="Anton", sp=8, out=0)
def ground(c, cam, m, a):
    p = PAL[m]; x0 = cam.x - 700/cam.z*1.2; ww = 1700/cam.z
    c.push_group(); vgrad(c, x0, -40, ww, 1100, [(0, rgb(p['g'][0])), (.55, rgb(p['g'][1])), (1, rgb(p['g'][1]))])
    vgrad(c, x0, 26, ww, 210, [(0, mixc(rgb(p['g'][1]), (.32, .32, .38, 1), .42)), (1, mixc(rgb(p['g'][1]), (.2, .2, .26, 1), .5))])
    c.set_source_rgba(1, .93, .8, .55); k = math.floor(x0/260)
    while k*260 < x0 + ww: poly(c, [(k*260, 120), (k*260 + 140, 120), (k*260 + 132, 134), (k*260 - 10, 134)], (1, .93, .8, .55)); k += 1
    c.set_source_rgba(1, 1, 1, .22); c.rectangle(x0, 26, ww, 5); c.fill()
    c.pop_group_to_source(); c.paint_with_alpha(a)
def plain(c, cam, m, a):
    z = 1 + (cam.z - 1)*.38; y0 = GY + cam.sy*.38 - cam.y*.38*z - 3; y1 = GY + cam.sy - (cam.y + 40)*cam.z + 6; p = PAL[m]
    if y1 > y0: vgrad(c, 0, y0, W, y1 - y0, [(0, (*rgb(p['d'][1])[:3], a)), (1, (*rgb(p['g'][0])[:3], a))])
_cs, _cc = surf(1600, 760); _r = random.Random(12); _x = 0
while _x < 1600:
    _w = _r.randint(70, 150); _h = int(_r.uniform(.25, .95)*700*math.sin(PI*clamp((_x+60)/1650))**.7)
    vgrad(_cc, _x, 760-_h, _w, _h, [(0, rgb('#6f5f96')), (1, rgb('#b98598'))])
    for wy in range(760-_h+16, 750, 26):
        for wx in range(_x+12, _x+_w-14, 22):
            if _r.random() < .5: _cc.set_source_rgba(1, .93, .7, .85); _cc.rectangle(wx, wy, 9, 13); _cc.fill()
    _x += _w + 6
def skyline(c, t, cam):
    u = eout(seg(t, 24.9, 27.6))
    if u <= 0: return
    c.save(); c.translate(540 + 420*(1-u), GY - cam.y*.2 - 10 + 330*(1-u)); c.scale(.82, .82); c.set_source_surface(_cs, -800, -760); c.paint(); c.restore()
def hud(c, t):
    k = KM(t); a = 1; y = 330
    big = 1 + .10*max(0, 1 - (t % B)/.16)*(9 <= t < 17.6)
    text(c, f"{k:.0f} KM", 540, y, 150, mixc(rgb('#ffffff'), rgb('#ffcf5c'), seg(100 - k, 0, 100)), font="Anton", sp=6, out=.07, scale=big)
    text(c, "TO GO", 540, y + 62, 40, (1, 1, 1, .85), sp=10, out=.1)
    box(c, 240, y + 92, 600, 14, (0, 0, 0, .45), 7); box(c, 240, y + 92, max(14, 600*(100-k)/100), 14, rgb('#ffcf5c'), 7)
def draw(c, t):
    m, n, u = mode(t); cx, cy, z = CAMK(t); s = SH(t); cam = Cam(cx, cy, z, *s)
    for md, a in ((m, 1.), (n, u)):
        if a <= .003: continue
        L = A[md]; c.set_source_surface(L['sky'], 0, 0); c.paint_with_alpha(a)
        strip(c, L['m'], cam, .06, -20, a); strip(c, L['n'], cam, .16, -10, a); (md == 'dawn' and a > .9 and skyline(c, t, cam)); strip(c, L['d'], cam, .38, 0, a); plain(c, cam, md, a); strip(c, L['p'], cam, .55, 8, a)
    c.save(); cam.apply(c); ground(c, cam, m, 1); u > .003 and ground(c, cam, n, u)
    sign(c, 1000, "SUCCESS", "100 KM"); gate(c, 18500)
    hx = X(t); hp = seq(t, HERO)
    # the car leaves
    if t < 2.6:
        cxr = CARX(t); car(c, cxr, t, speed=1)
        for i in range(12): dust(c, CARX(i*.12) - 20, -10, t, i*.12, seed=i, R=120, n=7, col=(.85, .6, .55, 1))
        text(c, "FRIENDS", cxr + 320, -470, 50, rgb('#ffb3a8'), sp=6)
    dust(c, 500, -5, t, .43, n=16, seed=3, R=170, col=(.9, .65, .55, 1))
    # DOUBT: pulls from behind, thrown off, comes again
    def doubt(x, pose, face, a=1., rot=0, big=760): 
        man(c, x, 0, big, P(pose, rot=rot), face, col=rgb('#6d45c9'), far=rgb('#432a86'), label="DOUBT", lab_col=rgb('#c9b2ff'), eyes=rgb('#ffffff'), a=a, lw=.07)
    if 3.25 < t < 6.2:
        off = K(t, [(3.25, -560), (3.8, -215), (5.36, -190), (6.1, -900, eout)]); hug = P(hip=.42, lean=.42, n=(.30, .10), f=(.28, .16), nf=(.16, 0), ff=(-.22, .0), head=.1)
        grab = seq(t, [(3.25, lambda q: gait((q-3)*900, 760, True)), (3.75, hug), (5.36, hug), (5.5, P(hip=.6, lean=-.7, n=(.1, -.3), f=(.2, -.2), nf=(.3, .4), ff=(.1, .5)))])
        if t < 5.36: shadow(c, hx + off, 0, 760); doubt(hx + off, grab, 1)
        else: doubt(1300 - 190 - 1500*(t - 5.36), P(grab, hip=.6 + 1.2*(t-5.36) - 2.4*(t-5.36)**2), 1, a=1 - seg(t, 5.8, 6.2), rot=-6*(t-5.36))
    # barricade / wall / DOUBT again
    BX = X(11.15)
    for dx in (-90, 90): box(c, BX + dx - 9, -190, 18, 190, rgb('#c9ccd6'), 4, INK, 5)
    box(c, BX - 150, -215, 300, 92, rgb('#ff9d3b'), 10, INK, 8); text(c, "TOO LATE", BX, -150, 50, INK, font="Anton", sp=4, out=0)
    WX = X(13.0) + 120
    if t < 13.0:
        for r_ in range(9):
            for k in range(3): box(c, WX + (k*62) - (31 if r_ % 2 else 0), -78*(r_+1), 60, 76, mixc(rgb('#a5495a'), rgb('#7d3246'), ((r_*5+k*3) % 7)/7), 5, INK, 5)
        text(c, "GIVE UP", WX + 60, -735, 58, rgb('#ff8f9e'), font="Anton", sp=5)
    DX = X(14.8) + 185
    if 13.6 < t < 15.7:
        if t < 14.8: x_ = DX + 620*(14.8 - t); shadow(c, x_, 0, 760); doubt(x_, seq(t, [(13.6, lambda q: gait((14.8-q)*620, 760, True)), (14.55, lambda q: gait((14.8-q)*620, 760, True)), (14.78, P(hip=.42, lean=.3, n=(.35, -.05), f=(.32, .08), nf=(.2, 0), ff=(-.25, 0)))]), -1)
        else: d = t - 14.8; doubt(DX + 1500*d, P(THROWN, hip=.55 + 1.6*d - 2.2*d*d), -1, a=1 - seg(t, 15.2, 15.7), rot=-9*d)
    # the wreck
    if 17.5 < t:
        car(c, WRECK, t, heads=False, wreck=True)
        for i in range(26):
            u_ = ((t*.55 + i/26.) % 1); r = random.Random(i); shade(c, WRECK + 610 + 90*math.sin(i*2.1 + u_*3) + 60*u_, -230 - 520*u_, 70 + 150*u_, (.23, .22, .27), .55*(1-u_)*min(1, u_*8))
        look = seg(t, 19.6, 20.2); sad = P(hip=.45, lean=.12, n=(.03, .32), f=(-.02, .32), nf=(.05, 0), ff=(-.06, 0), head=.3)
        fc = 1 if t > 19.75 else -1
        shadow(c, WRECK - 90, 14, 540); man(c, WRECK - 90, 14, 540, P(sad, lean=.10, n=(.12, .02 + .04*math.sin(t*4))), fc, col=FR[1])
        sit = P(hip=.20, lean=.22, n=(.22, .16), f=(.20, .18), nf=(.26, 0), ff=(.20, 0), head=.45 - .55*look); shadow(c, WRECK - 340, 40, 520); man(c, WRECK - 340, 40, 520, sit, fc, col=FR[2])
        FX = 15285       # friend who takes the hand
        if t < 24.6:
            fp = seq(t, [(17.5, P(sad, head=.35)), (22.6, P(sad, head=.1)), (23.3, P(sad, head=.1)), (23.75, HAND)]); shadow(c, FX, 26, 545); man(c, FX, 26, 545, fp, 1 if t > 19.6 else -1, col=FR[0], label="FRIEND" if t < 26 else None, lab_col=rgb('#ffc7b8'))
        else:
            fxp = lambda q: X(q) - K(q, [(24.6, 360.), (26.2, 235.)]); shadow(c, fxp(t), 26, 545); man(c, fxp(t), 26, 545, seq(t, [(24.6, HAND), (24.9, lambda q: gait(fxp(q)-15285, 545, True))]), 1, col=FR[0])
    # hero
    hy = 34; shadow(c, hx, hy, HM, .5 if hp['hip'] < .6 else .25)
    if 9 <= t < 20.2:                                      # light trails when he runs
        for k, a_ in ((.09, .10), (.045, .18)): man(c, X(t-k), hy, HM, seq(t-k, HERO), 1, a=a_, outline=False)
    J = man(c, hx, hy, HM, hp, hero_face(t), label="YOU" if not (.38 < t < 1.7) else None)
    for k in range(30):                                    # footstep dust in the run
        tt = 9.05 + k*.24
        if tt < 20.2: dust(c, X(tt) - 40, hy, t, tt, n=5, seed=k, R=60, life=.45, col=(.6, .65, .8, 1) if tt < 17 else (.95, .75, .65, 1))
    burst(c, J['nh'][0], J['nh'][1], t, 5.38, rgb('#c9b2ff'), 300, seed=1); burst(c, DX + 60 + 700*(t-14.8), -400, t, 14.8, rgb('#c9b2ff'), 340, seed=2)
    burst(c, WX + 250 + 700*(t-13), -330, t, 13.0, rgb('#ffd0b0'), 420, seed=3); [debris(c, WX + 190 + dx_, yy_, t, 13.0, n=9, seed=40 + k_, col=rgb('#a5495a'), v=1050, size=66, ground=60, dirx=.9) for k_, (dx_, yy_) in enumerate(((-60, -110), (60, -230), (-50, -350), (60, -470), (-50, -590), (50, -710)))]
    c.restore()
    st = seg(t, 5.7, 6.7)*(1 - seg(t, 8.75, 9.02))         # sandstorm in front
    if st > 0:
        r = random.Random(8); c.set_source_rgba(*SAND[:3], .16*st); c.paint()
        for i in range(90):
            y = r.uniform(150, 1800); L = r.uniform(60, 330); x = W + 400 - ((t*r.uniform(1900, 3300) + r.uniform(0, 2500)) % (W + 900)); c.set_source_rgba(*SAND[:3], st*r.uniform(.12, .5)); c.set_line_width(r.uniform(2, 6)); c.move_to(x, y); c.line_to(x + L, y - L*.08); c.stroke()
        for i in range(9): x = W + 700 - ((t*1300 + i*260) % (W + 1400)); shade(c, x, 500 + 130*i, 420, SAND, .30*st, ry=150)
    if 9 <= t < 18: speedlines(c, t, .30*(1 - seg(t, 16.6, 18)), seed=3, col=(.75, .85, 1, 1))
    hud(c, t)
    fl = max(0, .75*(1 - (t-9.0)/.16) if 9 <= t < 9.16 else 0)
    if fl: c.set_source_rgba(1, 1, 1, fl); c.paint()
EV = [(.0, 'whoosh', 1), (.44, 'thud', 1.1), (.46, 'impact', .5), (.5, 'bus', .5), (1.65, 'step', .6), (2.2, 'step', .6), (3.75, 'thud', .7), (5.28, 'whoosh', .8), (5.38, 'impact', .9), (6.0, 'bus', .5), (7.4, 'bus', .5), (8.2, 'thud', .6), (7.6, 'riser', .8), (9.0, 'impact', 1), (10.9, 'whoosh', .8), (13.0, 'impact', 1), (13.02, 'clank', .7), (14.6, 'whoosh', .7), (14.8, 'impact', 1), (23.75, 'pop', .8), (24.7, 'whoosh', .6)] + [(9.1 + i*.24, 'step', .4) for i in range(46)] + [(3 + i*.42, 'step', .45) for i in range(12)]
ED.HITS = [5.38, 13.0, 14.8]; ED.BEAT = .4644; ED.DROP = 9.0; ED.END = 20.2; ED.FG = foreground('grass', CAMK); ED.SPEED = speedof(CAMK)
if __name__ == "__main__":
    if sys.argv[1] == 'sheet': sheet(draw, [0, .2, .4, 1.0, 1.9, 2.9, 3.5, 4.4, 5.2, 5.45, 5.8, 7.0, 8.3, 8.8, 9.3, 10.4, 11.15, 12.4, 13.1, 14.3, 14.85, 16.5, 18.6, 19.9, 20.8, 21.7, 23.0, 24.2, 25.4, 27.6], '/tmp/a1.jpg')
    else:
        render(draw, DUR, 'out/a1_v.mp4'); mux('out/a1_v.mp4', EV, "a7f71fd9-Irokz_-_FUNK_UNIVERSO.mp3", 28.0 - DROP, DUR, 'out/1 - They Left You.mp4'); print('ok')
