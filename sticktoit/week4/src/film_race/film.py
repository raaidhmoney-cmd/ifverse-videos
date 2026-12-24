"""HIS FRIEND WAS WINNING. THEN HE STOPPED. 16:9, 44 s, no subtitles. ELECTROSOULS: loud from frame 1, silence b-8, the big drop b0 = 26.26 s."""
from classic import *
from world import ridge
ca = ca_plain; BT = .46893; D = 56*BT; b = lambda k: D + k*BT; DUR = b(38); LS[0] = 42.; Hm = 430; STEEL = rgb('#aebad2'); SKY0 = {}
KNEEL = P(hip=.27, lean=.10, n=(.32, -.02), f=(.28, .06), nf=(.20, 0), ff=(-.24, .02), head=0)
LYING = P(hip=.075, lean=1.53, n=(.33, .02), f=(.20, .06), nf=(-.44, .015), ff=(-.43, .0), head=.0)
SKID = P(hip=.38, lean=-.42, n=(.20, -.10), f=(-.24, -.06), nf=(.36, 0), ff=(.04, .02), head=.15)
STANDL = P(hip=.46, lean=.02, n=(.13, -.33), f=(-.04, .30), nf=(.07, 0), ff=(-.08, 0), head=-.05)
BARS = P(hip=.44, lean=.18, n=(.20, .20), f=(.16, .22), nf=(.10, 0), ff=(-.12, 0), head=.25)
def burst(c, x, y, t, t0, col=W1, R=260, n=16, seed=0, life=.34):
    u = (t - t0)/life
    if not 0 <= u < 1: return
    r = random.Random(seed*7 + 1); a = 1 - u; e = 1 - (1 - u)**3
    for i in range(n): th = 2*PI*(i + r.uniform(-.3, .3))/n; L = R*r.uniform(.55, 1.1); r0, r1 = L*(.22 + .55*e), L*(.62 + .55*e); poly(c, [(x + r0*math.cos(th - .02), y + r0*math.sin(th - .02)), (x + r1*math.cos(th), y + r1*math.sin(th)), (x + r0*math.cos(th + .02), y + r0*math.sin(th + .02))], (*col[:3], a))
def steel(c, J, h, face_=1, k='nf', spark=0., t=0.):
    """his new leg"""
    hx, hy = J['hip']; kn, ft = ik((hx, hy), J[k], .238*h, .238*h, -face_); w_ = .058*h; m = (lerp(kn[0], hx, .25), lerp(kn[1], hy, .25)); toe = (ft[0] + face_*.055*h, ft[1]); L_ = [m, kn, ft, toe]; ln(c, L_, w_ + max(5, h*.016), INK); ln(c, L_, w_, STEEL); ln(c, [(q[0] - 3, q[1] - 2) for q in L_], w_*.32, W1); circ(c, *kn, w_*.62, INK); circ(c, *kn, w_*.42, rgb('#ff5a4d')); ln(c, [m, (lerp(m[0], hx, .18), lerp(m[1], hy, .18))], w_*1.25, rgb('#39455f'))
def bib(c, J, num, h, col=W1):
    (sx, sy), (hx, hy) = J['sh'], J['hip']; an = math.atan2(sx - hx, hy - sy); c.save(); c.translate(lerp(hx, sx, .56), lerp(hy, sy, .56)); c.rotate(an); q = h*.062; box(c, -q*1.12, -q, q*2.24, q*2, col, q*.2, INK, max(3, h*.010)); text(c, num, 0, q*.64, q*1.75, INK, font="Anton", sp=0, out=0); c.restore()
def you(c, x, p, t, face_=1, y=0, h=Hm, metal=True, num='2', label='YOU', sh=True, a=1.):
    sh and p['hip'] > .02 and shadow(c, x, y, h, .4); q = alive(p, t); J = man(c, x, y, h, q, face_, label=label, lsize=min(h*.095, 46)); metal and steel(c, J, h, face_); num and p['lean'] < 1.2 and bib(c, J, num, h); return J
def fr(c, x, p, t, face_=1, y=0, h=Hm, num='1', label='FRIEND', sh=True):
    sh and p['hip'] > .02 and shadow(c, x, y, h, .4); J = man(c, x, y, h, alive(p, t, 2.), face_, col=FRC, label=label, lab_col=rgb('#ffd9a0'), lsize=min(h*.095, 46)); num and bib(c, J, num, h); return J
def view(c, t, cx, cy, z, roll=0., k=5): dx, dy = hh(t, k); c.save(); ca(c, cx + dx, cy + dy, z, roll)
def spd(c, t, a): r = random.Random(int(t*24)); [ln(c, [(x, y), (x + L_, y)], 4, (1, 1, 1, a)) for x, y, L_ in [(r.uniform(-200, W), r.uniform(0, H), r.uniform(250, 800)) for _ in range(20)]]
def gloom(c, a): c.set_source_rgba(.01, .01, .04, a); c.paint()
def rain(c, t, a=.36, n=130): r = random.Random(8); [ln(c, [(x, y), (x - 30, y + 74)], 3, (.75, .85, 1, a)) for x, y in [((r.uniform(0, 2100) - t*620) % 2100 - 60, (r.uniform(0, 1200) + t*1900) % 1240 - 90) for _ in range(n)]]
# ================= THE STADIUM. the finish line is x = 0
MD = {'day': ('#3f78c9', '#ffd6a0', 1.), 'night': ('#04060f', '#141b38', .10), 'lit': ('#0b1230', '#33427c', 1.)}
def stadium(c, t, m='day', crowd=1., wild=0., tape=True, board='', gold=False, on=None):
    s0_, s1_, lv = MD[m]; lv = lv if on is None else lerp(MD['night'][2], lv, on); vgrad(c, -4200, -2600, 8400, 2700, [(0, rgb(s0_)), (1, rgb(s1_))]); r = random.Random(4); x0 = c.device_to_user(0, 0)[0] - 120; x1 = c.device_to_user(W, 0)[0] + 120
    for row in range(5, -1, -1):
        for i in range(-34, 35):
            u, v, k = r.random(), r.random(), r.randrange(8); x = 104*i + 52*(row % 2); y = -150 - row*112
            if not x0 < x < x1: continue
            br = (.20 + .62*lv)*(1 - .07*row); box(c, x - 40, y - 26, 80, 118, mixc((0, 0, 0, 1), rgb('#3a5fa8'), br), 14, (0, 0, 0, .7), 4)
            if u > crowd: continue
            bob = 24*wild*abs(math.sin(t*2*PI/(2*BT) + v*2.2)); cc = mixc((0, 0, 0, 1), mixc(CP[k], W1, .15), br); Y = y - 34 - bob; box(c, x - 27, Y - 6, 54, 84, cc, 22); circ(c, x, Y - 34, 27, (0, 0, 0, .6)); circ(c, x, Y - 34, 24, cc)
            if wild > .3 and v < .55: ln(c, [(x - 22, Y + 12), (x - 34, Y - 52)], 13, cc); ln(c, [(x + 22, Y + 12), (x + 34, Y - 52)], 13, cc)
    for x in (-1500, 1500): box(c, x - 16, -1500, 32, 1420, mixc((0, 0, 0, 1), rgb('#8a94ae'), .3 + .5*lv), 0, INK, 8); box(c, x - 170, -1590, 340, 170, rgb('#2a3148'), 10, INK, 9); [circ(c, x - 120 + 80*i, -1545 + 78*j, 28, mixc((.25, .27, .34, 1), (1, .98, .86, 1), lv if m != 'day' else .3)) for i in range(4) for j in range(2)]
    if m == 'lit' and lv > .3: [cone(c, x, -1500, 0, 160, 1200, (.9, .95, 1), .16*lv, dx=-x*.4) for x in (-1500, 1500)]
    box(c, -4200, -96, 8400, 84, mixc((0, 0, 0, 1), rgb('#d8dfee'), .2 + .7*lv), 0, INK, 8); [box(c, 420*i + 40, -84, 330, 58, mixc((0, 0, 0, 1), CP[i % 8], .2 + .6*lv), 6) for i in range(-9, 10)]
    T_ = mixc((.03, .02, .05, 1), rgb('#c4573a'), .25 + .7*lv); vgrad(c, -4200, -12, 8400, 1300, [(0, T_), (.25, mixc(T_, (0, 0, 0, 1), .25)), (1, (.03, .02, .05, 1))]); ln(c, [(-4200, -12), (4200, -12)], 8, INK); [ln(c, [(-4200, y), (4200, y)], 7, (1, 1, 1, .20 + .5*lv)) for y in (74, 176)]
    for i in range(9):
        for j in range(2): poly(c, [(-26 + 26*j - i*7, -12 + 32*i), (0 + 26*j - i*7, -12 + 32*i), (-7 + 26*j - i*7, 20 + 32*i), (-33 + 26*j - i*7, 20 + 32*i)], mixc((0, 0, 0, 1), W1 if (i + j) % 2 else rgb('#15151c'), .35 + .65*lv))
    for x in (26,): box(c, x, -700, 26, 692, mixc((0, 0, 0, 1), rgb('#e8ecf6'), .3 + .7*lv), 6, INK, 8)
    box(c, -250, -800, 560, 130, mixc((0, 0, 0, 1), rgb('#d8322f'), .35 + .65*lv), 12, INK, 11); text(c, "FINISH", 30, -702, 104, mixc((.3, .3, .35, 1), W1, .3 + .7*lv), font="Anton", sp=12, out=0)
    if tape: ln(c, [(20, -290), (44, -262)], 26, INK); box(c, 8, -304, 34, 26, rgb('#ff4d4d'), 3, INK, 5)
    if board: box(c, 420, -830, 660, 300, rgb('#12141f'), 18, INK, 12); [text(c, q, 750, -720 + 118*i, 100, GOLD if gold else rgb('#ff5038'), font="Anton", sp=5, out=0) for i, q in enumerate(board.split('|'))]
def light(c, x, y, k=1.):
    if k < .03: return
    shade(c, x, y, 420*k, (1, .93, .7), .55); shade(c, x, y, 120*k, (1, .98, .9), .8); circ(c, x, y, 13*k, (1, 1, .95, 1))
# ================= THE ROAD
SK = {'rise': (('#39336f', '#d9788a', '#ffc98f'), ('#8d6394', '#7a5080', '#64426f', '#4a3054', '#3a2648', '#271a33'), '#ffc89c', '#4a4258'), 'day': (('#4d8fd0', '#a9cdea', '#ffe9c4'), ('#8fa9c4', '#7f98b4', '#6f8a78', '#5c7a55', '#5c7a45', '#3f5a34'), '#ffffff', '#5a5f72'), 'dusk': (('#2a2350', '#a04a6a', '#ff9a6a'), ('#6a3f66', '#583458', '#452a4a', '#34203c', '#2a1a32', '#1b1122'), '#ff9a7a', '#37304a'), 'night': (('#060a1a', '#101a3c', '#22305c'), ('#1a2850', '#141f42', '#101a38', '#0c142c', '#0a1024', '#070b1a'), '#4a68b0', '#1c2136')}
RD = {}
for m_, (sk_, rd_, rk_, _) in SK.items():
    s_, q_ = surf(W, 800); vgrad(q_, 0, 0, W, 800, [(0, rgb(sk_[0])), (.6, rgb(sk_[1])), (1, rgb(sk_[2]))]); r_ = random.Random(5)
    if m_ == 'night': [circ(q_, r_.uniform(0, W), r_.uniform(0, 500), r_.uniform(.9, 2.6), (1, 1, 1, r_.uniform(.3, .95))) for _ in range(130)]
    if m_ in ('rise', 'dusk'): shade(q_, 1330, 640, 640, (1, .8, .55), .6); circ(q_, 1330, 640, 104, (1, .93, .74, 1))
    if m_ == 'day': shade(q_, 1300, 260, 255, (1, .97, .8), .6); circ(q_, 1300, 260, 70, (1, .99, .9, 1))
    for _ in range(9): x_, y_, w_2 = r_.uniform(-100, W), r_.uniform(60, 430), r_.uniform(260, 620); [shade(q_, x_ + w_2*k/6., y_ + r_.uniform(-8, 8), w_2*.2, rgb(sk_[2])[:3], .15, ry=w_2*.035) for k in range(7)]
    L_ = []
    for i, (h_, lo, hi, st) in enumerate(((330, .25, .9, 200), (240, .2, .85, 150), (120, .3, .85, 80))):
        im = ridge(2400, h_, lo, hi, st, rgb(rd_[2*i]), rgb(rd_[2*i + 1]), 4 + 3*i, rim=rgb(rk_, .5) if i < 2 else None); im.flush(); a_ = np.frombuffer(im.get_data(), np.uint8).reshape(im.get_height(), im.get_width(), 4); a_[:, :8] = a_[:, 8:9]; a_[:, -8:] = a_[:, -9:-8]; a_[-8:] = a_[-9:-8]; im.mark_dirty(); L_.append(im)
    RD[m_] = (s_, L_)
def land(c, m, camx, z, hy, al=1.):
    """far country, in screen space; hy = horizon"""
    s_, L_ = RD[m]; c.save(); c.identity_matrix(); c.set_source_rgba(*rgb(SK[m][0][0])[:3], al); hy > 780 and (c.rectangle(0, 0, W, hy - 779), c.fill()); c.set_source_surface(s_, 0, hy - 780); c.paint_with_alpha(al)
    c.set_source_rgba(*mixc(rgb(SK[m][3]), (0, 0, 0, 1), .35)[:3], al); c.rectangle(0, hy + 18, W, max(1, H - hy)); c.fill()
    for im, p, yb in zip(L_, (.05, .14, .42), (12, 30, 50)):
        off = -(camx*z*p) % 2400; h_ = im.get_height(); x = off - 2400
        while x < W: c.set_source_surface(im, x, hy + yb - h_); c.paint_with_alpha(al); x += 2399
    c.restore()
def road(c, m, cx, cy, z, al=1., posts=True):
    hy = H/2 + (-30 - cy)*z; land(c, m, cx, z, hy, al); x0, x1 = cx - W/2/z - 700, cx + W/2/z + 700; G = rgb(SK[m][3]); vgrad(c, x0, -30, x1 - x0, 1300, [(0, (*mixc(G, W1, .10)[:3], al)), (.3, (*G[:3], al)), (1, (*mixc(G, (0, 0, 0, 1), .75)[:3], al))]); ln(c, [(x0, -30), (x1, -30)], 8, (*INK[:3], al)); [box(c, x, 104, 190, 14, (1, .95, .8, .55*al), 3) for x in np.arange(math.floor(x0/420)*420, x1, 420)]
    if posts:
        for x in np.arange(math.floor(x0/900)*900, x1, 900): box(c, x, -210, 14, 180, (*mixc(rgb('#d8dfee'), (0, 0, 0, 1), .75 if m == 'night' else .3)[:3], al), 2, (*INK[:3], al), 5); box(c, x - 26, -262, 66, 66, (*rgb('#ffcf5c' if m != 'night' else '#6a5a34')[:3], al), 8, (*INK[:3], al), 6)
def truck(c, x, t, v=0., open_=1., honk=0.):
    """the car that collects the ones who are too slow"""
    c.save(); c.translate(x, 0); box(c, -420, -560, 660, 500, rgb('#e9edf6'), 24, INK, 11); box(c, 236, -430, 250, 370, rgb('#d8322f'), 26, INK, 11); box(c, 300, -390, 160, 150, rgb('#bfe0f5'), 14, INK, 8); box(c, -420, -150, 906, 40, rgb('#d8322f'), 0, INK, 6)
    box(c, -380, -520, 380, 150, rgb('#12141f'), 12, INK, 8); text(c, "RACE OVER", -190, -416, 80, rgb('#ff5038'), font="Anton", sp=3, out=0); box(c, 40, -480, 160, 410, mixc(rgb('#20263c'), (1, .82, .5, 1), open_), 6, INK, 9)
    if open_ > .1: shade(c, 120, -240, 360, (1, .82, .5), .45*open_); box(c, 70, -190, 100, 44, rgb('#d8483f'), 10, INK, 6); box(c, 66, -330, 34, 160, rgb('#d8483f'), 10, INK, 6); poly(c, [(40, -70), (200, -70), (300, 60), (-30, 60)], (1, .85, .5, .22*open_))
    for wx in (-270, 330): a_ = v; circ(c, wx, -44, 74, INK); circ(c, wx, -44, 60, rgb('#2c3246')); circ(c, wx, -44, 32, STEEL); [ln(c, [(wx, -44), (wx + 30*math.cos(a_ + k*PI/2), -44 + 30*math.sin(a_ + k*PI/2))], 7, INK) for k in range(4)]
    circ(c, 478, -170, 24, (1, .97, .8, 1)); shade(c, 560, -160, 420, (1, .95, .75), .35); [circ(c, -60 + 90*i, -580, 20, (1, .6, .15, 1) if int(t*4 + i) % 2 else (.4, .22, .08, 1)) for i in range(2)]; c.restore()
# ----- 1. the question
def s_hook(c, t):
    q = t; ST = b(-52.6); v = 1150.; X = -250 - v*(ST - t) if t < ST else -250 + 100*eout(clamp((t - ST)/.40)); sx, sy = shks(t, [(ST, 22, 7), (b(-51.5), 14, 8), (b(-51), 14, 8), (b(-50.5), 14, 8)]); pas = [b(-51.5), b(-51), b(-50.5)]; view(c, t, K(t, [(0, -1760.), (ST, -90., lin), (b(-50), -60.), (b(-49), -165.)]) + sx, K(t, [(0, -330.), (ST, -330.), (b(-50.3), -330.), (b(-49), -350.)]) + sy, K(t, [(0, 1.05), (ST, 1.15), (ST + .12, 1.55), (b(-51.7), 1.30), (b(-50.4), 1.15), (b(-49), 1.9)]))
    stadium(c, t, 'day', 1., 1. if t < pas[0] else .9, tape=t < pas[0]); 
    for i, tp in enumerate(pas):
        xr = (t - tp)*1300; -2600 < xr < 2400 and i != 1 and pal(c, (4, 1, 3)[i], xr, 66 + 34*(i == 2) if i else -4, gait(xr, Hm, True) if xr < 40 or xr > 700 else P(gait(xr, Hm, True), n=(.12, -.32), f=(-.1, -.32)), None, 1, Hm, t)
    i = 1; xr = (t - pas[1])*1300; pal(c, 1, xr, -6, gait(xr, Hm, True), None, 1, Hm, t) if -2600 < xr < 2400 else None
    back = ease(seg(t, b(-50.3), b(-49.7))); p = gait(X, Hm, True) if t < ST else blend(SKID, P(UP, lean=.0, head=.0), ease(seg(t, ST + .25, ST + .8))); fr(c, X, p, t, 1 if back < .5 else -1, 24); t >= ST and [dust(c, X + 50 + 20*k, 24, t, ST + .04*k, 8, k, (.9, .6, .45, 1), 110, .7) for k in range(4)]
    if t >= pas[0]: u = t - pas[0]; [ln(c, [(30 + 420*u*(.5 + .5*k) + 40*math.sin(j + t*9), -290 + 500*u*u - 200*u + 14*math.cos(j*2 + t*8) + 18*j) for j in range(6)], 12, rgb('#ff4d4d')) for k in range(2) if u < 1.]
    c.restore(); t < ST and spd(c, t, .26); flash(c, t, ST, .35, .07)
# ----- 2. who they were
def s_us(c, t):
    q = t - b(-49); X = 760*q; bump = ease(seg(t, b(-46.9), b(-46.3)))*(1 - ease(seg(t, b(-45.6), b(-45.2)))); view(c, t, X + 40, -300, lerp(1.25, 1.55, q/1.9)); road(c, 'rise', X + 40, -300, 1.4); 
    p1, p2 = gait(X, Hm, True), gait(X + 200, Hm, True); fr(c, X + 175, P(p1, n=lerp2(p1['n'], (-.24, .02), bump)), t, 1, -6); you(c, X - 90, P(p2, n=lerp2(p2['n'], (.33, -.04), bump)), t, 1, 20, metal=False); burst(c, X + 66, -330, t, b(-46.3), (1, .93, .7, 1), 240, 14, 2, .35); c.restore(); shade(c, 1330, 520, 900, (1, .8, .5), .20)
lerp2 = lambda a, b_, u: (lerp(a[0], b_[0], u), lerp(a[1], b_[1], u))
CR = b(-42)
def s_crash(c, t):                                           # he pushes his friend out of the light
    q = t - b(-45); X = 640*min(q, .82); push = ease(seg(t, b(-43.4), b(-42.9))); fly = eout(seg(t, b(-43.1), CR)); g = ein(seg(t, b(-44.6), CR)); view(c, t, X + 120, -290, lerp(1.35, 1.6, q/1.4)); road(c, 'night', X + 120, -290, 1.45); rx = lerp(2600, 330, g); [(shade(c, X + rx, y_, lerp(300, 1500, g), (1, .96, .8), .85), circ(c, X + rx, y_, lerp(16, 90, g), (1, 1, .94, 1))) for y_ in (-130, -300)]
    fr(c, X + 150 + 60*0 + 30, gait(X, Hm, True) if fly <= 0 else P(THROWN, rot=.9*fly, hip=lerp(.5, .2, fly)), t, 1, lerp(-6, 190, fly) - 120*math.sin(PI*fly)); p = gait(X + 200, Hm, True); you(c, X - 60 + 130*push, blend(p, P(PUNCH, n=(.36, .02), f=(.34, .10)), push), t, 1, 10, metal=False); c.restore(); rain(c, t, .3); k = ein(seg(t, b(-42.6), CR)); k > 0 and (c.set_source_rgba(1, 1, .96, k), c.paint())
def s_bed(c, t):                                             # the wall says never. his friend covers it
    q = t - CR; PIN = b(-39.2); X = K(t, [(b(-41.2), 820.), (b(-39.8), 330., lin)]); view(c, t, lerp(-60, 50, ease(q/1.8)), lerp(-400, -440, ease(q/1.8)), lerp(1.12, 1.28, ease(q/1.8))); vgrad(c, -1600, -1400, 3200, 1400, [(0, rgb('#24304e')), (1, rgb('#48597f'))]); box(c, -1600, 0, 3200, 900, rgb('#1d2438'), 0, INK, 9); box(c, -760, -820, 330, 420, rgb('#0e1736'), 8, INK, 13); ln(c, [(-595, -820), (-595, -400)], 9, INK); cone(c, 60, -1300, 0, 60, 520, (.85, .92, 1), .22)
    box(c, 40, -760, 330, 250, rgb('#0d1830'), 10, INK, 10); shade(c, 205, -640, 230, (.5, .8, 1), .35); ln(c, [(120, -740), (128, -640)], 24, (.8, .92, 1, .9)); ln(c, [(128, -622), (118, -606)], 18, (.8, .92, 1, .6)); text(c, "NEVER", 262, -650, 62, rgb('#ff5a5a'), font="Anton", sp=3, out=0); text(c, "RUN", 262, -580, 62, rgb('#ff5a5a'), font="Anton", sp=3, out=0)
    box(c, -470, -190, 620, 60, rgb('#d8dfee'), 12, INK, 9); [box(c, x, -132, 22, 132, rgb('#7a86a6'), 0, INK, 7) for x in (-440, 100)]; box(c, -500, -420, 32, 420, rgb('#8a94ae'), 6, INK, 8); box(c, -460, -236, 130, 56, W1, 22, INK, 8)
    J = man(c, -265, -196, Hm, alive(P(SIT, hip=.06, lean=-.52, n=(.10, .18), f=(.04, .2), nf=(.40, .02), ff=(.38, .02), head=.55), t), 1, label='YOU', lsize=42); c.move_to(-250, -196); c.curve_to(-200, -276, -60, -262, -40, -236); c.curve_to(-20, -200, 60, -206, 140, -200); c.line_to(150, -140); c.line_to(-250, -140); c.close_path(); c.set_source_rgba(*rgb('#5f7fc0')); c.fill_preserve(); c.set_source_rgba(*INK); c.set_line_width(9); c.stroke()
    ln(c, [(520, -200), (545, -100), (528, -4), (556, -2)], 34, INK); ln(c, [(520, -200), (545, -100), (528, -4), (556, -2)], 24, STEEL); circ(c, 545, -100, 17, rgb('#ff5a4d'))
    r_ = ease(seg(t, b(-39.9), PIN)); fr(c, X, blend(gait(X, Hm), P(UP, lean=.05, n=(.12, -.36), hip=.47), r_) if t > b(-41.2) else gait(X, Hm), t, -1, 30, num=None)
    k = back(clamp((t - PIN)/.15)) if t > PIN else 0
    if k: c.save(); c.translate(205, -636); c.rotate(-.06); c.scale(k, k); box(c, -120, -108, 240, 216, W1, 12, INK, 10); text(c, "2", 0, 72, 190, INK, font="Anton", sp=0, out=0); circ(c, 0, -92, 14, rgb('#ff4d4d')); c.restore(); burst(c, 205, -636, t, PIN, (1, .93, .7, 1), 330, 18, 3, .35)
    c.restore(); k = 1 - eout(clamp(q/.45)); k > 0 and (c.set_source_rgba(1, 1, .96, k), c.paint())
FALL = [b(-36.6), b(-34.8), b(-33.2)]; ONE = b(-31.2)
def s_bars(c, t):                                            # one step
    q = t - b(-38); sx, sy = shks(t, [(x + .22, 20, 7) for x in FALL] + [(ONE, 14, 6)]); near = seg(t, b(-32.6), ONE); view(c, t, lerp(40, 60, near) + sx, lerp(-290, -200, ease(near)) + sy, K(t, [(b(-38), 1.2), (b(-33), 1.38), (ONE, 2.05), (b(-30), 1.5)])); vgrad(c, -1700, -1500, 3400, 1500, [(0, rgb('#6b5a78')), (1, rgb('#c9a58c'))]); [box(c, x, -900, 260, 480, (1, .93, .72, .85), 8, INK, 12) for x in (-900, -520, 420, 800)]; [ln(c, [(x + 130, -900), (x + 130, -420)], 8, INK) for x in (-900, -520, 420, 800)]; poly(c, [(420, -420), (680, -420), (240, 30), (-160, 30)], (1, .93, .7, .16)); box(c, -1700, 0, 3400, 900, rgb('#7a5a48'), 0, INK, 10); box(c, -560, 6, 1000, 40, rgb('#3f6fb0'), 10, INK, 7)
    n = sum(t >= x for x in FALL); X = -190 + 46*n; last = [x for x in FALL if t >= x][-1:] or [-9]; e = t - last[0]; nx = ([x for x in FALL if t < x] + [ONE])[0]; dn = ein(clamp(e/.22)) if e > 0 else 0; up = ease(clamp((e - .34)/.32)) if e > 0 else 1; low_ = P(KNEE, lean=.75, n=(.22, .14), f=(.10, .20), head=.4)
    p = blend(BARS, low_, dn*(1 - up)); st = ease(seg(t, ONE - .42, ONE)); p = blend(p, P(BARS, lean=.12, nf=(.30, .0), ff=(-.10, 0), n=(.10, .05), f=(-.10, .05), head=.0), st) if t > ONE - .45 else p; X += 60*st
    for y_ in (-222,): ln(c, [(-540, y_ - 26), (300, y_ - 26)], 22, INK); ln(c, [(-540, y_ - 26), (300, y_ - 26)], 12, STEEL); [ln(c, [(x, y_ - 26), (x, 6)], 18, INK) for x in (-500, 260)]; [ln(c, [(x, y_ - 26), (x, 6)], 9, STEEL) for x in (-500, 260)]
    fr(c, 400 + 26*n*0, KNEEL, t, -1, 0, num=None); you(c, X, p, t, 1, 0, num=None)
    for y_ in (-196,): ln(c, [(-560, y_ + 6), (280, y_ + 6)], 24, INK); ln(c, [(-560, y_ + 6), (280, y_ + 6)], 13, W1); [ln(c, [(x, y_ + 6), (x, 40)], 20, INK) for x in (-520, 240)]; [ln(c, [(x, y_ + 6), (x, 40)], 10, STEEL) for x in (-520, 240)]
    [dust(c, X + 40, 0, t, x + .2, 9, 3, (.9, .85, .8, 1), 90) for x in FALL]; burst(c, X + 128, -6, t, ONE, (1, .92, .6, 1), 460, 22, 2, .45); c.restore(); flash(c, t, ONE, .3, .08)
def s_grind(c, t):                                           # rain, hill, night: every two beats, harder
    i = min(3, int((t - b(-30))/(2*BT) + 1e-6)); q = t - b(-30 + 2*i); sx, sy = shk(t, b(-30 + 2*i), 14, 9)
    if i == 0:                                               # stairs in the rain
        X = -300 + 520*q; Y = lambda x: -math.floor((x + 700)/110)*66 if x > -700 else 0; Yx = -((X + 700)/110)*66 + 20; view(c, t, X + 60 + sx, Yx - 200 + sy, 1.3); land(c, 'night', X, 1.3, 820); [box(c, -700 + 110*k, -66*k, 116, 2000, mixc(rgb('#46507a'), rgb('#2a3252'), (k % 2)*.4), 0, INK, 7) for k in range(-24, 22)]; J = you(c, X, P(gait(X, Hm, True), lean=.42), t, 1, Yx); c.restore(); rain(c, t, .5, 170)
    elif i == 1:                                             # he falls, the friend runs backwards in front of him
        X = 420*min(q, .5); f_ = ein(seg(q, .30, .48)); u_ = ease(seg(q, .58, .84)); view(c, t, X + 120 + sx, -260 + sy, 1.4); road(c, 'dusk', X + 120, -260, 1.4); p = blend(blend(P(gait(X, Hm, True), lean=.35), LYING, f_), P(KNEE, lean=.4), u_); you(c, X, p, t); fr(c, X + 330 + 60*q, P(gait(-X, Hm), n=(.33, .02), f=(.3, .1)), t, -1); dust(c, X + 60, 0, t, b(-28) + .46, 12, 3); c.restore()
    elif i == 2:                                             # sand
        X = 380*q; view(c, t, X + 100 + sx, -300 + .25*X*0 + sy, 1.35, -.10); road(c, 'day', X + 100, -300, 1.35, posts=False); you(c, X, P(gait(X*1.2, Hm, True), lean=.55), t); [dust(c, X - 60 - 30*k, 0, t, b(-26) + .12*k, 7, k, (.9, .8, .6, 1), 80, .5) for k in range(8)]; ln(c, [(X - 30, -210), (X - 330, -60)], 9, INK); ln(c, [(X - 30, -210), (X - 330, -60)], 5, rgb('#d9a55a')); circ(c, X - 390, -52, 84, INK); circ(c, X - 390, -52, 70, rgb('#343a4e')); circ(c, X - 390, -52, 34, rgb('#7a5f45')); c.restore()
    else:                                                    # side by side at night
        X = 900*q; view(c, t, X + 60 + sx, -300 + sy, 1.35); road(c, 'night', X + 60, -300, 1.35); [(ln(c, [(x, -30), (x, -640)], 18, INK), cone(c, x, -640, 0, 50, 260, (1, .86, .58), .32)) for x in np.arange(-600, 2600, 520)]; fr(c, X + 190, gait(X, Hm, True), t, 1, -6, num=None); you(c, X - 70, P(gait(X + 200, Hm, True), lean=.32), t, 1, 16, num=None); c.restore()
GUN = b(-20.6)
def s_start(c, t):                                           # the race
    q = t - b(-22); go = max(0, t - GUN); sx, sy = shk(t, GUN, 18, 7); X = 210*go; view(c, t, lerp(260, 60, ease(seg(t, GUN, b(-17)))) + X*.8 + sx, -310 + sy, lerp(1.12, 1.32, ease(seg(t, GUN, b(-16))))); road(c, 'day', 200, -310, 1.2, posts=False); box(c, -520, -760, 26, 740, W1, 4, INK, 8); box(c, -760, -880, 560, 130, rgb('#2f7fd6'), 12, INK, 11); text(c, "START", -480, -782, 104, W1, font="Anton", sp=12, out=0)
    set_ = P(hip=.38, lean=.60, n=(.18, .10), f=(-.14, .10), nf=(.20, 0), ff=(-.24, 0), head=-.2)
    for j, k in enumerate((4, 1, 3, 5, 7)): xr = 130 + 120*j - 40*(j % 2) + (620 + 60*j)*go; pal(c, k, xr, (-6, 60, 0, 70, -4)[j], gait(xr, Hm, True) if go > 0 else set_, None, 1, Hm, t)
    xf = -20 + (600*go if t < b(-18.6) else 600*(b(-18.6) - GUN) + 90*(t - b(-18.6)) if t < b(-17) else 600*(b(-18.6) - GUN) + 90*1.6*BT + 900*(t - b(-17))); lk_ = b(-18.6) < t < b(-17); fr(c, xf, gait(xf, Hm, True) if go > 0 and not lk_ else (set_ if go <= 0 else P(UP, n=(.30, -.05))), t, -1 if lk_ else 1, 30); wave = ease(seg(t, b(-18.2), b(-17.8))); p = set_ if go <= 0 else P(gait(X, Hm), lean=.28); you(c, -190 + X, P(p, n=lerp2(p['n'], (.22, -.28 + .04*math.sin(t*20)), wave)), t, 1, 40)
    burst(c, -440, -700, t, GUN, W1, 300, 16, 1); c.restore(); flash(c, t, GUN, .35, .08)
def s_alone(c, t):                                           # everybody is gone. the car that collects the slow ones is not
    q = t - b(-16); T = 8*BT; X = K(t, [(b(-16), 0.), (b(-10.4), 560., lin), (b(-9.5), 640., lin), (b(-8), 660.)]); nt = ease(seg(t, b(-15), b(-10.5))); f_ = ein(seg(t, b(-9.6), b(-8.9))); st_ = b(-12.6) < t < b(-12.2); sx, sy = shk(t, b(-8.9), 26, 6); z = K(t, [(b(-16), .95), (b(-12), 1.05), (b(-9.4), 1.10), (b(-8), 1.4)]); cy = K(t, [(b(-16), -330.), (b(-11), -330.), (b(-8), -220.)]); cx = X + K(t, [(b(-16), 200.), (b(-12), -110.), (b(-9.4), -90.), (b(-8), 40.)]); view(c, t, cx + sx, cy + sy, z); road(c, 'dusk', cx, cy, z); nt > 0 and road(c, 'night', cx, cy, z, nt)
    xt = K(t, [(b(-16), -1900.), (b(-11.5), X*0 - 40.), (b(-9.5), 330.), (b(-8), 600.)]); c.save(); c.translate(0, -34); truck(c, xt, t, xt/74.); c.restore(); man(c, xt + 385, -200, 330, P(SIT, hip=.12, n=(.10, -.18 + .1*math.sin(t*13)), f=(.2, .1)), 1, col=rgb('#8fa3c9')) if False else None
    p = P(gait(X, Hm), lean=.40 + .06*math.sin(t*5), head=.4, n=(.10, .26), f=(-.06, .28)); p = blend(p, P(KNEE, lean=.7), .7) if st_ else p; you(c, X + 260, blend(p, LYING, f_), t, 1, 46); dust(c, X + 300, 46, t, b(-8.9), 14, 2, (.6, .65, .8, 1), 120); c.restore(); gloom(c, .16*nt)
def s_quiet(c, t):                                           # silence
    if t < b(-4.6):                                          # the warm seat
        q = t - b(-8); g = ease(seg(t, b(-7.2), b(-5.8)))*(1 - ease(seg(t, b(-5.6), b(-4.9)))); view(c, t, lerp(790, 860, ease(q/1.6)), lerp(-240, -200, ease(q/1.6)), lerp(1.45, 1.75, ease(q/1.6))); road(c, 'night', 820, -180, 1.6); c.save(); c.translate(0, -34); truck(c, 640, t, 0.); c.restore(); you(c, 980, P(LYING, n=(.30, .02 - .16*g), hip=.09, lean=1.5 - .16*g, head=-.10 - .3*seg(t, b(-5.4), b(-4.7))), t, -1 if t < b(-5.5) else 1, 60); c.restore(); gloom(c, .12)
    elif t < b(-2.7):                                        # far away: one light
        q = t - b(-4.6); hy = 560; s_, L_ = RD['night']; c.set_source_surface(s_, 0, hy - 780); c.paint(); c.set_source_surface(L_[0], -200, hy + 14 - L_[0].get_height()*.8); c.paint(); vgrad(c, 0, hy, W, H - hy, [(0, rgb('#0b1024')), (1, rgb('#161b2e'))]); poly(c, [(948, hy), (972, hy), (1900, H), (20, H)], rgb('#20263e')); [poly(c, [(960 - 1.2 - 16*u, hy + 520*u), (960 + 1.2 + 16*u, hy + 520*u), (960 + 1.2 + 16*(u + .06), hy + 520*(u + .07)), (960 - 1.2 - 16*(u + .06), hy + 520*(u + .07))], (1, .95, .8, .5)) for u in (.02, .08, .18, .34, .58, .9)]
        k = ease(seg(q, .12, .45)); box(c, 880, hy - 58, 160, 58, rgb('#070a16'), 10); light(c, 960, hy - 16, (.45 + .10*math.sin(t*9))*k); [ln(c, L, w_, col) for L in ([(700, 900), (650, 1130)],) for w_, col in ((190, INK), (168, WHITE))]; [ln(c, [(760, 960), (900, 1040), (985, 985)], w_, col) for w_, col in ((84, INK), (64, rgb('#e8ecf8')))]; circ(c, 716, 880, 98, INK); circ(c, 716, 880, 88, WHITE); shade(c, 760, 850, 90, (1, .95, .8), .35); text(c, 'YOU', 716, 752, 54, W1, sp=3); gloom(c, .05)
    else:                                                    # he never crossed
        q = t - b(-2.7); view(c, t, -40, -270, lerp(1.35, 1.6, ease(q/1.2))); stadium(c, t, 'night', 0., tape=False); J = fr(c, -130, STANDL, t, -1, 24); light(c, J['nh'][0], J['nh'][1] - 18, .9); c.restore()
def s_drop(c, t):                                            # up
    k = (t - b(0))/BT; X = 1050*max(0, t - b(1)); 
    if k < 6:
        up = ease(clamp(k/1.0)); sx, sy = shks(t, [(b(0), 34, 6)]); z = K(t, [(b(0), 1.9), (b(1.2), 1.25), (b(6), 1.40)]); cx = X + K(t, [(b(0), 40.), (b(1.5), 120.)]); cy = K(t, [(b(0), -160.), (b(1.2), -300.)]); view(c, t, cx + sx, cy + sy, z); road(c, 'night', cx, cy, z); c.save(); c.translate(0, -34); truck(c, -330, t, 0.); c.restore(); p = blend(blend(LYING, P(KNEE, lean=.45, head=0), clamp(up*2)), gait(X, Hm, True), clamp(up*2 - 1)); J = you(c, X, P(p, lean=p['lean'] if up < 1 else .30), t, 1, 40)
        if k > 1: g = gait(X, Hm, True); hitg = g['nf'][1] < .02; hitg and burst(c, J['nf'][0], J['nf'][1], t, t - .06, (1, .8, .4, 1), 90, 8, int(t*9), .3)
        burst(c, 30, -160, t, b(0), W1, 700, 26, 2, .42); c.restore(); k > 1 and spd(c, t, .16); flash(c, t, b(0), .5, .09); shade(c, 1920, 420, 900, (1, .93, .7), .18*seg(k, 1, 6))
    elif k < 9:                                              # the tunnel
        q = t - b(6); X = 1150*q; view(c, t, X + 80, -310, 1.3); vgrad(c, X - 1500, -1300, 4000, 1300, [(0, rgb('#05060e')), (1, rgb('#1a2038'))]); [(box(c, x, -1300, 40, 1290, rgb('#2a3150'), 0, INK, 8), box(c, x + 160, -860, 180, 20, (1, .9, .65, 1), 8), cone(c, x + 250, -840, 0, 90, 330, (1, .88, .6), .22)) for x in np.arange(-1600, 3400, 520)]; vgrad(c, X - 1500, 0, 4000, 1000, [(0, rgb('#7a3a2c')), (1, rgb('#120a10'))]); ln(c, [(X - 1500, 0), (X + 2500, 0)], 9, INK); you(c, X, P(gait(X, Hm, True), lean=.32), t, 1, 40); c.restore(); shade(c, 1920, 480, 700 + 700*q, (1, .95, .8), .5*seg(k, 6, 9)); spd(c, t, .22)
    else:                                                    # he sees him
        q = t - b(9); X = -1500 + 345*q; view(c, t, lerp(-850, -640, ease(q/1.9)), -330, lerp(.92, 1.10, ease(q/2.2))); stadium(c, t, 'night', 0., tape=False); jp = abs(math.sin((t - b(9.6))*7))*(t > b(9.6)); J = fr(c, -130, P(STANDL, n=(.13, -.33), f=(-.13, -.33)), t, -1, 24 - 50*jp); light(c, J['nh'][0], J['nh'][1] - 18, 1.); you(c, X, P(gait(X, Hm, True), lean=.34), t, 1, 40); c.restore()
FL = b(14); UPS = b(18.5); STEP1 = b(20); GRAB_ = b(22); LINE = b(30); ST_ = .42; WD = .92*Hm*ST_; GAP = 204.
WX = lambda t: K(t, [(GRAB_, -300.), (b(23.6), -296.), (LINE, -40., lin), (b(33), 290.)])      # his last steps: slow, short
FX = lambda t: K(t, [(GRAB_, -130.), (b(24.2), -296. - GAP)]) if t < b(24.2) else WX(t) - GAP     # the friend goes behind him: you first
breath = lambda t: math.sin(2*PI*(t - b(22.4))/(2.5*BT))
def pace(x): g = gait(x + 40., Hm*ST_); return P(g, nf=(g['nf'][0]*ST_, g['nf'][1]*ST_*1.3), ff=(g['ff'][0]*ST_, g['ff'][1]*ST_*1.3))
def s0_(x, y, p, f): return x + f*math.sin(p['lean'])*.27*Hm, y - p['hip']*Hm - math.cos(p['lean'])*.27*Hm
def hold(x1, p1, f1, x2, p2, f2, dy, k=1.):                  # one pair of hands
    a, d = s0_(x1, 24, p1, f1), s0_(x2, 40, p2, f2); mx, my = (a[0] + d[0])/2, (a[1] + d[1])/2 + dy*Hm; mk = lambda o, p, f: P(p, n=(lerp(p['n'][0], f*(mx - o[0])/Hm, k), lerp(p['n'][1], (my - o[1])/Hm, k))); return mk(a, p1, f1), mk(d, p2, f2)
def s_walk(c, t):                                            # hand in hand
    lit = eout(seg(t, LINE, LINE + .7)); cr = t >= LINE; sx, sy = shks(t, [(GRAB_, 14, 6), (LINE, 6, 5)]); view(c, t, K(t, [(GRAB_, -230.), (b(24.6), -375.), (LINE, -110.), (b(33), 230.)]) + sx, K(t, [(GRAB_, -280.), (b(24.6), -262.), (LINE, -275.), (b(33), -400.)]) + sy, K(t, [(GRAB_, 1.75), (b(24.6), 1.86), (LINE, 1.62), (b(33), 1.02)]))
    stadium(c, t, 'lit' if cr else 'night', .9*seg(t, LINE, b(32)) if cr else 0., .6*seg(t, LINE, b(32)) if cr else 0, tape=False, on=lit if cr else None)
    x, xf = WX(t), FX(t); br_ = breath(t); back = t < b(24.2); fc = -1 if back else 1; up = ease(seg(t, b(31.2), b(32.6))); go = ease(seg(t, b(23.4), b(24.)))*(1 - ease(seg(t, b(32.2), b(32.9))))
    py = blend(P(BARS, lean=.24, nf=(.16, 0), ff=(-.18, 0), n=(.34, -.02), f=(-.10, .10), head=-.1), pace(x), go); py = P(py, lean=lerp(.20, .03, up) + .035*br_, head=lerp(.10, -.22, up) + .05*br_, f=(lerp(.02, .06, up), .30 + .015*br_))
    pf = blend(P(HAND, lean=.18, n=(.33, 0)), pace(xf if not back else -xf), ease(seg(t, GRAB_, b(22.5)))); pf = blend(pf, STANDL, ease(seg(t, b(32.2), b(32.9)))); pf = P(pf, lean=lerp(pf['lean'], .06, ease(seg(t, b(22.3), b(24)))), head=-.05 - .15*up, f=(-.06, .32))
    pf, py = hold(xf, pf, fc, x, py, 1, lerp(K(t, [(GRAB_, .0), (b(23), .34), (b(24.2), .265)]), -.27, up), ease(seg(t, GRAB_, b(22.4)))); light(c, -60, 10, .9*(1 - lit)); fr(c, xf, pf, t, fc, 24); you(c, x, py, t, 1, 40)
    burst(c, (x + xf)/2, -300, t, GRAB_, (1, .93, .7, 1), 380, 18, 5, .4); c.restore(); cr and conf(c, t, LINE + .3); flash(c, t, LINE, .22, .16)
def s_last(c, t):                                            # one step. again
    if t >= GRAB_: return s_walk(c, t)
    sx, sy = shks(t, [(FL, 34, 6), (STEP1, 18, 6), (GRAB_, 16, 6)]); X = K(t, [(b(13), -820.), (FL, -520., lin), (UPS, -480.), (b(19.4), -480.), (STEP1, -390.), (b(21), -390.), (GRAB_, -300.), (b(23), -300.), (LINE, 70., lin), (b(25.6), 190.)]); lit = eout(seg(t, LINE, LINE + .35)); cr = t >= LINE; view(c, t, K(t, [(b(13), -540.), (FL, -430.), (b(18), -330.), (GRAB_, -230.)]) + sx, K(t, [(b(13), -320.), (FL, -250.), (b(18.4), -190.), (GRAB_, -280.)]) + sy, K(t, [(b(13), 1.1), (FL, 1.3), (b(18.4), 1.75), (GRAB_, 1.75)])); stadium(c, t, 'lit' if cr else 'night', .9*seg(t, LINE, b(26)) if cr else 0., 1. if cr else 0, tape=False, on=lit if cr else None)
    d_ = ein(seg(t, FL - .20, FL + .06)); u1 = ease(seg(t, b(17), UPS)); u2 = ease(seg(t, UPS, b(19.4))); stp = seg(t, b(19.4), STEP1); p = P(gait(X, Hm, True), lean=.36); p = blend(p, LYING, d_); p = blend(p, P(KNEE, lean=.60, head=.2, n=(.18, .24)), u1); p = blend(p, P(BARS, lean=.30, n=(.16, .10), f=(-.12, .14), head=0), u2)
    if t > b(19.4): p = blend(p, P(BARS, lean=.14, nf=(.30, 0), ff=(-.12, 0), n=(.22, -.02), f=(-.12, .05), head=-.05), ease(stp))
    if t > b(21): p = P(BARS, lean=.24, nf=(.16, 0), ff=(-.22, 0), n=(.34, -.02), f=(-.10, .08), head=-.1)
    if t > b(23): p = P(gait(X, Hm), n=(.30, -.04))
    if cr: p = blend(p, P(CHEER, head=-.3), ease(seg(t, LINE + .1, LINE + .4)))
    xf = -130 if t < b(23) else K(t, [(b(23), -130.), (b(23.8), -128.), (b(25.6), -40.)]); kn = ease(seg(t, b(15.2), b(16.4)))*(1 - ease(seg(t, b(21.2), GRAB_))); fp = blend(P(STANDL, n=(.13, -.33)), KNEEL, kn); 
    if t > b(21.2): fp = blend(fp, P(HAND, lean=.18, n=(.33, .0)), ease(seg(t, b(21.2), GRAB_)))
    if t > b(23): fp = P(UP, n=(-.20, -.02), lean=.0) if False else P(gait(xf, Hm), lean=.2, n=(.34, -.02))
    if cr: fp = P(CHEER, n=(.12, -.33), head=-.25) if t > b(25) else P(gait(xf, Hm), lean=.2, n=(.34, -.02))
    if not cr: ph = (xf - 40, 8); 
    J = fr(c, xf, fp, t, -1 if t < b(23) else 1, 24); not cr and (light(c, J['nh'][0], J['nh'][1] - 16, .9) if kn < .5 and t < b(16) else light(c, -60, 10, .9)); you(c, X, p, t, 1, 40)
    dust(c, X + 60, 40, t, FL, 16, 3, (.9, .6, .5, 1), 150, .9); burst(c, X + 120, 30, t, STEP1, (1, .92, .6, 1), 520, 24, 2, .45); burst(c, -215, -300, t, GRAB_, (1, .93, .7, 1), 420, 20, 5, .4); burst(c, 30, -330, t, LINE, (1, .95, .75, 1), 1000, 30, 6, .5); c.restore(); cr and conf(c, t, LINE); flash(c, t, LINE, .55, .12)
def conf(c, t, t0): r = random.Random(5); [(c.save(), c.translate(r.uniform(0, W) + 40*math.sin(t*3 + i), (r.uniform(-1100, 0) + (t - t0)*r.uniform(420, 700))), c.rotate(t*r.uniform(-6, 6)), box(c, -9, -5, 18, 10 + 6*math.sin(t*9 + i), CP[i % 8]), c.restore()) for i in range(130)]
def s_board(c, t):                                           # who came last?
    q = ease((t - b(33))/(5*BT)); FL2 = b(34.4); view(c, t, lerp(560, 530, q), lerp(-430, -400, q), lerp(1.04, 1.19, q)); stadium(c, t, 'lit', .9, .6, tape=False, board='99   YOU|100   FRIEND' if t >= FL2 else '99|100', gold=True); br_ = breath(t); pf, py = hold(190., P(STANDL, f=(-.06, .32), lean=.06, head=-.2), 1, 190. + GAP, P(BARS, nf=(.08, 0), ff=(-.10, 0), f=(.06, .30), lean=.03 + .03*br_, head=-.22 + .04*br_), 1, -.27); fr(c, 190., pf, t, 1, 24); you(c, 190. + GAP, py, t, 1, 40); burst(c, 750, -680, t, FL2, (1, .93, .6, 1), 560, 20, 4, .4); c.restore(); conf(c, t, LINE + .3)
SH = [(-1, s_hook), (b(-49), s_us), (b(-45), s_crash), (CR, s_bed), (b(-38), s_bars), (b(-30), s_grind), (b(-22), s_start), (b(-16), s_alone), (b(-8), s_quiet), (b(0), s_drop), (b(13), s_last), (b(33), s_board)]
draw = timed(shots(SH)); ED.HITS = [b(0)]; ED.BEAT = BT; ED.DROP = 0.; ED.END = FL; ED.SPEED = lambda t: 0.
if __name__ == "__main__":
    m = sys.argv[1]
    if m == 'pv':
        T = [float(x) for x in sys.argv[2].split(',')]; n = int(sys.argv[3]) if len(sys.argv) > 3 else 4; w = 1920//n; ims = []
        for t in T: im = cv2.resize(__import__('s2').frame(draw, t), (w, w*9//16), interpolation=cv2.INTER_AREA); cv2.putText(im, f'{t:.1f}', (5, 18), 0, .55, (0, 255, 255), 2); ims.append(im)
        while len(ims) % n: ims.append(np.zeros_like(ims[0]))
        cv2.imwrite('/tmp/pv.jpg', np.vstack([np.hstack(ims[i:i + n]) for i in range(0, len(ims), n)]), [1, 88])
    if m == 'go': render(draw, DUR, '/home/claude/neon2/out3/R_v.mp4'); print('video ok')
