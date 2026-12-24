"""HIS FRIEND WAS WINNING. THEN HE STOPPED. 16:9, 44 s, no subtitles. ELECTROSOULS: loud from frame 1, silence b-8, the big drop b0 = 26.26 s."""
from classic import *
from world import ridge
ca = ca_plain; BT = .4538; D = 0.; b = lambda k: D + k*BT; DUR = b(106); LS[0] = 42.; Hm = 430; STEEL = rgb('#aebad2'); SKY0 = {}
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
