"""WHO CAN ESCAPE THE SNAKE'S STOMACH? 9:16, 33.8 s. Four men, four snakes seen through the skin; the same things happen to all four."""
from body import *
import s2
BT = .4688; b = lambda k: k*BT; DUR = b(75); OF = BT; GR = rgb('#3f9a4e'); GRD = rgb('#1f5a35'); GRL = rgb('#8fd66a'); FL = rgb('#7c2438'); FLD = rgb('#3a0d1e'); ACID = rgb('#a8e63a')
LN = ['MOTIVATION', 'DISCIPLINE', 'OBSESSION', 'LATER']; LC = [rgb('#ffcf3d'), rgb('#ffffff'), rgb('#ff5f4f'), rgb('#7fb2ff')]
PX = 46.; LW, LH, LX0, LY0, GAP = 1000, 350, 40, 150, 16; MH = 200.
KP = {0: [(4, 0.), (4.6, 1.), (7, 20.), (12.2, 46.), (13.4, 20.), (15.2, 26.), (17, 27.), (20.4, 27.), (22.6, 36.), (24.4, 7.), (31, 8.), (32.2, 9.), (35.6, 2.), (39.5, 5.), (43.9, 19.), (47.6, 19.), (54, 1.), (80, 1.)],
      1: [(4, 0.), (13.0, 14.), (14.2, 14.), (23.2, 28.5), (25.2, 28.5), (32.0, 40.), (36.2, 40.), (44.4, 60.), (45.3, 60.), (55.4, 98.4), (80, 98.4)],
      2: [(4, 0.), (8, 22.), (12.5, 37.), (13.6, 21.), (18, 46.), (22.2, 66.), (24.0, 41.), (28, 60.), (32, 77.), (35.6, 58.), (40, 82.), (43.3, 92.), (45.0, 71.), (50, 85.), (55, 98.), (57.4, 98.), (59, 89.), (63, 97.), (66.9, 98.), (67.3, 98.), (69.4, .4), (80, .4)],
      3: [(4, 0.), (22, 0.5), (24.2, 0.), (32, .5), (36, 0.), (80, 0.)]}
AX = {0: [(4, -3.5), (54, -1.4), (58, 3.2), (76, 4.)], 1: [(4, -3.5), (76, 0.)], 2: [(4, -3.5), (66, -1.2), (68.8, 3.4), (76, 4.)], 3: [(4, -3.5), (46.5, -2.3), (49.4, -1.2), (52.0, 3.2), (76, 4.4)]}
DEAD = {0: 46.25, 1: 999, 2: 69.45, 3: 51.7}
def P_(i, t): return K(t/BT, KP[i], lin if i == 1 else ease)
def camP(i, t):
    if i == 2 and t > b(66): return P_(2, t) + .30*(P_(2, t - .1) - P_(2, t))
    return sum(P_(i, t + d*BT) for d in (-.8, -.5, -.25, 0, .25, .5, .8))/7
# the same three things happen in all four
RING = lambda k: 104 - 40*(k - 10.9)                         # a squeeze runs from the mouth to the stomach
WAVE = lambda k: 104 - 42*(k - 21.4)
PIG = lambda k: 104 - 25*(k - 42.8)
def wall(X, k):
    """how far floor and roof come in at world px X"""
    a = 9*math.sin(X*.0105) + 5*math.sin(X*.023 + 1); r = RING(k)*PX
    if 10 < k < 15: a += 66*math.exp(-((X - r)/150.)**2)
    a += 6*math.sin(k*PI*.5) + 16*hic(k)
    return a
def bone(c, x, y, L, an, col=rgb('#e8dcc4')): dx, dy = math.cos(an)*L/2, math.sin(an)*L/2; ln(c, [(x - dx, y - dy), (x + dx, y + dy)], 17, INK); [circ(c, x + s_*dx + q*dy*.28, y + s_*dy - q*dx*.28, 11, INK) for s_ in (-1, 1) for q in (-1, 1)]; ln(c, [(x - dx, y - dy), (x + dx, y + dy)], 9, col); [circ(c, x + s_*dx + q*dy*.28, y + s_*dy - q*dx*.28, 7, col) for s_ in (-1, 1) for q in (-1, 1)]
def skull(c, x, y, s=1.): c.save(); c.translate(x, y); c.scale(s, s); circ(c, 0, -26, 30, INK); circ(c, 0, -26, 25, rgb('#e8dcc4')); box(c, -15, -8, 30, 18, rgb('#e8dcc4'), 4, INK, 5); circ(c, -9, -26, 7, INK); circ(c, 11, -26, 7, INK); c.restore()
def boot(c, x, y): shp(c, [(x - 18, y - 52), (x + 10, y - 52), (x + 12, y - 20), (x + 40, y - 12), (x + 40, y), (x - 18, y)], rgb('#8a5a3a'), 7)
def fishb(c, x, y): ln(c, [(x - 40, y - 14), (x + 30, y - 14)], 6, rgb('#e8dcc4')); [ln(c, [(x - 28 + 14*i, y - 28), (x - 24 + 14*i, y)], 5, rgb('#e8dcc4')) for i in range(4)]; shp(c, [(x + 28, y - 32), (x + 58, y - 14), (x + 28, y + 2)], rgb('#e8dcc4'), 5); shp(c, [(x - 40, y - 14), (x - 62, y - 30), (x - 62, y + 2)], rgb('#e8dcc4'), 5)
def pig(c, x, y, rot, s=1.):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); pk = rgb('#ff9fb8'); [box(c, q, 24, 15, 34, pk, 5, INK, 6) for q in (-34, -14, 12, 30)]; c.save(); c.scale(1.25, 1); c.new_sub_path(); c.arc(0, 0, 40, 0, 2*PI); c.restore(); c.set_source_rgba(*INK); c.set_line_width(12); c.stroke_preserve(); c.set_source_rgba(*pk); c.fill(); circ(c, 48, -14, 32, INK); circ(c, 48, -14, 27, pk); box(c, 62, -16, 24, 20, rgb('#ff7d9d'), 8, INK, 5); circ(c, 70, -6, 3, INK); circ(c, 78, -6, 3, INK); circ(c, 52, -24, 5, INK); shp(c, [(30, -40), (38, -58), (50, -42)], pk, 5); c.restore()
def scales(c, x0, y0, w, h, off, col=GR, s=26.):
    """a strip of snake skin"""
    c.save(); c.rectangle(x0, y0, w, h); c.clip(); c.set_source_rgba(*col); c.paint(); r = 0; y = y0 - 4
    while y < y0 + h + s:
        x = x0 - (off % s) - s + (s/2 if r % 2 else 0)
        while x < x0 + w + s: c.new_sub_path(); c.arc(x, y, s*.54, 0, PI); c.set_source_rgba(0, .10, .04, .45); c.set_line_width(4); c.stroke(); x += s
        y += s*.55; r += 1
    c.restore()
FLYB = P(hip=.42, lean=-.75, n=(.30, -.16), f=(.24, -.24), nf=(.30, .20), ff=(.16, .10), head=.1); BRACE = P(hip=.40, lean=.0, n=(.21, -.30), f=(-.21, -.30), nf=(.24, 0), ff=(-.24, 0), head=0); BRACE['ab'] = 1; BRACE['kb'] = -1
SITT = P(hip=.085, lean=.30, n=(.20, .10), f=(.16, .14), nf=(.26, 0), ff=(.20, 0), head=.55); LAZ = P(hip=.085, lean=-.55, n=(.20, -.08), f=(.17, -.04), nf=(.42, .0), ff=(.36, .0), head=.62); DUCK = P(hip=.12, lean=1.25, n=(.26, .06), f=(.22, .08), nf=(-.10, 0), ff=(-.30, .0), head=-.1); BEAT = P(hip=.42, lean=.30, n=(.32, -.10), f=(.10, .0), nf=(.14, 0), ff=(-.16, 0), head=0)
def hic(k): return sum(4*u*(1 - u) for a in (37.5, 39., 40.5) for u in (clamp((k - a)/.62),))
def fish(c, x, y, r_): c.save(); c.translate(x, y); c.rotate(r_); c.save(); c.scale(1.8, 1); c.new_sub_path(); c.arc(0, 0, 14, 0, 2*PI); c.restore(); c.set_source_rgba(*INK); c.set_line_width(9); c.stroke_preserve(); c.set_source_rgba(*rgb('#9fe0ff')); c.fill(); shp(c, [(20, 0), (42, -14), (42, 14)], rgb('#6cbcf0'), 5); circ(c, -14, -3, 3.4, INK); c.restore()
def runner(c, i, t, x, yf, Hh):
    """what he is doing now"""
    k = t/BT; yf -= 62*hic(k); X = P_(i, t)*PX; v = (P_(i, t + .03) - P_(i, t - .03))/.06*PX; col = LC[i]; p = None; rot = 0.; y = yf; f = 1; sx = 0.; e_ = lambda a, z: a <= k < z; spin = 0.
    if 32.2 < k < 36.0:                                      # the snake rolls over: a washing machine
        a = (k - 32.2)/3.8*2*PI*2; hold = i == 1
        if hold: cyy = yf - Hh/2; c.save(); c.translate(x, cyy); c.rotate(a); man(c, 0, Hh/2 - 16, MH, alive(BRACE, t), 1, col=col, lw=.074); c.restore(); return (x, cyy)
        cyy = yf - Hh/2; r = Hh/2 - 58; c.save(); c.translate(x + 30*math.sin(a*.7), cyy); c.rotate(a + i); c.translate(0, r*.5); c.rotate(a*.6); man(c, 0, .42*MH, MH, FLYB if i != 3 else LAZ, 1, col=col, lw=.074); c.restore(); return (x, cyy)
    if i == 0:
        if e_(4, 12.1) or e_(20.4, 22.5) or e_(39.5, 43.9): p = gait(X, MH, True)
        elif e_(12.1, 13.6) or e_(22.5, 24.6): p = FLYB; y -= 26*abs(math.sin(k*5)); rot = -(k*3 % 6.28)*.35
        elif e_(15.2, 17.2): p = P(hip=.42, lean=.65, n=(.16, .28), f=(.12, .30), nf=(.10, 0), ff=(-.10, 0), head=.4)   # out of breath
        elif e_(17.2, 20.4) or e_(24.6, 31) or e_(44.2, 46.2): p = SITT
        elif k >= 46.2: c.save(); c.translate(x, y + 4); u = eout(seg(k, 46.2, 46.36)); c.scale(lerp(1, 1.7, u), lerp(1, .20 + .05*math.sin(t*22)*math.exp(-3*max(0, t - b(46.3))), u)); man(c, 0, 0, MH, P(UP, n=(.27, .02), f=(-.27, .02), nf=(.20, 0), ff=(-.20, 0)), 1, col=col, lw=.13); c.restore(); return (x, y)
        elif e_(43.9, 44.2): p = P(hip=.42, lean=.65, n=(.16, .28), f=(.12, .30), nf=(.10, 0), ff=(-.10, 0), head=.4)
        elif e_(13.6, 15.2): p = gait(X, MH, True, power=1.)
        else: p = P(gait(X, MH), lean=.30, head=.35)
    elif i == 1:
        if e_(12.9, 14.3) or e_(23.0, 25.3): p = BRACE; sx = 2.2*math.sin(t*60)
        elif e_(44.3, 45.4): p = DUCK
        elif k >= 55.4: p = P(hip=.42, lean=.34, n=(.30, -.10 + .02*math.sin(t*20)), f=(.28, -.02), nf=(.10, 0), ff=(-.24, 0), head=.1)
        elif 36.0 <= k < 36.4: p = BRACE
        else: q = (k % 1.); p = P(gait(X*1.0, MH), lean=.16)
    elif i == 2:
        if k > 70.4: return (x, y)
        if k > 69.4: p = P(UP, n=(.12, -.33), f=(-.12, -.33), head=-.3); y += 150*ein(seg(k, 69.4, 70.4))
        elif e_(12.4, 13.7) or e_(22.1, 24.1) or e_(43.2, 45.1) or e_(67.35, 69.4): p = FLYB; y -= 30*abs(math.sin(k*5)); rot = -(k*3 % 6.28)*.4
        elif e_(55, 57.4) or e_(64.5, 66.5): p = P(BEAT, n=(.34 - .14*(math.sin(t*26) > 0), -.10), f=(.20 + .14*(math.sin(t*26) > 0), -.06)); sx = 3*math.sin(t*50)
        elif e_(57.4, 61) or e_(66.5, 67.35): p = P(hip=.20, lean=1.0, n=(.22, .14), f=(.18, .16), nf=(.10, 0), ff=(-.22, .02), head=.5)
        else: p = P(gait(X, MH, True), lean=.52, n=(.30 + .06*math.sin(t*30), -.10), f=(.26 - .06*math.sin(t*30), .0))
    else:
        if k > 52.4: return (x, y)
        if e_(22.8, 24.6): p = LAZ; y -= 40 + 10*math.sin(t*9)
        elif k > 51.0: p = P(UP, n=(.16, -.32 + .04*math.sin(t*40)), f=(-.14, -.32 - .04*math.sin(t*40)), head=-.2); y += 165*ein(seg(k, 51.3, 52.3)); sx = 4*math.sin(t*55)      # now he looks up. too late
        else: p = P(STAND, n=(.20, -.05), f=(.0, .32), head=.62, lean=.06)                                  # standing, still on the phone
    c.save(); c.translate(x + sx, y)
    if rot: c.translate(0, -.4*MH); c.rotate(rot); c.translate(0, .4*MH)
    J = man(c, 0, 0, MH, alive(p, t, i), f, col=col, lw=.074)
    if i == 3 and k < 51.0: hx, hy = J['nh']; box(c, hx - 7, hy - 24, 17, 32, INK, 4); box(c, hx - 4, hy - 20, 11, 23, (.75, .92, 1, 1), 2)
    c.restore(); return (x, y - .5*MH)
def remains(c, i, t, x, ys):
    """what is left of the ones who stopped"""
    k = t/BT; bob = 5*math.sin(t*5)
    if i == 3 and k > 52.1:                                  # bones, and the phone is still on
        u = back(seg(k, 52.1, 52.6)); y = ys + lerp(90, 0, u) + bob; ln(c, [(x + 22, y + 34), (x + 34, y - 30)], 17, INK); ln(c, [(x + 22, y + 34), (x + 34, y - 30)], 8, rgb('#e8dcc4')); box(c, x + 22, y - 78, 34, 54, INK, 6); box(c, x + 27, y - 72, 24, 42, (.75, .92, 1, 1), 3); skull(c, x - 14, y + 12, 1.25)
    if i == 2 and 70.3 < k < 73:                             # his fist goes under last
        u = seg(k, 70.3, 72.6); y = ys + lerp(0, 90, ease(u)) + bob; ln(c, [(x + 6, y + 60), (x + 10, y - 44)], 28, INK); ln(c, [(x + 6, y + 60), (x + 10, y - 44)], 16, LC[2]); circ(c, x + 10, y - 50, 18, INK); circ(c, x + 10, y - 50, 13, LC[2])
    t0 = {2: 69.45, 3: 51.8}.get(i)
    if t0 and 0 < k - t0 < 1.6: e = (k - t0)*BT; r = random.Random(i); [circ(c, x + r.uniform(-1, 1)*420*e, ys - r.uniform(300, 760)*e + 1300*e*e, r.uniform(5, 13)*(1 - .5*e), (*ACID[:3], 1)) for _ in range(20)]
def lane(c, i, t, x0, y0, w, h, big_=False):
    """one snake, cut open"""
    k = t/BT; cp = camP(i, t); cam = cp*PX - w*.36; c.save(); c.rectangle(x0, y0, w, h); c.clip(); c.translate(x0, y0); m = 24; Hh = h - 2*m; mid = h/2
    vgrad(c, 0, 0, w, h, [(0, FLD), (.5, FL), (1, FLD)]); roll = ((k - 32.2)/3.8*2*Hh*1.6) if 32.2 < k < 36 else 0.
    for q in range(int(cam//118) - 1, int((cam + w)//118) + 2):  # ribs
        x = q*118 - cam; a = wall(q*118, k); c.save(); c.translate(x, mid); c.scale(.17, 1.); c.new_sub_path(); c.arc(0, 0, max(20, Hh/2 - a + 8), 0, 2*PI); c.restore(); c.set_source_rgba(0, 0, 0, .30); c.set_line_width(20); c.stroke_preserve(); c.set_source_rgba(1, .55, .58, .20); c.set_line_width(7); c.stroke()
    r = random.Random(40 + i)
    for q in range(60): X = 130 + q*88 + r.uniform(-20, 20); kd = r.randrange(9); x = X - cam; -90 < x < w + 90 and kd < 3 and (lambda yb: [lambda: bone(c, x, yb - 16, 62, .3), lambda: skull(c, x, yb - 8, .8), lambda: boot(c, x, yb - 2), lambda: fishb(c, x, yb - 6), lambda: bone(c, x, yb - 14, 48, -.5)][(kd + q) % 5]())(h - m - wall(X, k) + (0 if not roll else -abs(60*math.sin(roll*.02 + q))))
    # mouth
    mx = 100*PX - cam + 26
    if mx < w + 200:
        op = (0 if k < 55.4 or k >= 60 or i != 1 else sum(6*eout(seg(k, a, a + .35)) - 3.5*ease(seg(k, a + .5, a + .95)) for a in (56, 57, 58, 59))); c.save(); c.move_to(mx - 34, 0); c.curve_to(mx - 104, h*.3, mx - 104, h*.7, mx - 34, h); c.line_to(mx + 1400, h); c.line_to(mx + 1400, 0); c.close_path(); c.set_source_rgba(0, 0, 0, .35); c.set_line_width(16); c.stroke_preserve(); c.clip(); vgrad(c, mx - 120, 0, 1600, h, [(0, rgb('#c8485e')), (.5, rgb('#7c1f33')), (1, rgb('#c8485e'))]); box(c, mx + 34, mid - 5 - op, 1300, 10 + 2*op, (1, .93, .7, .95)); [poly(c, [(mx + 8 + 34*q, 14), (mx + 34 + 34*q, 14), (mx + 21 + 34*q, mid + 8 - op)], W1) or ln(c, [(mx + 8 + 34*q, 14), (mx + 21 + 34*q, mid + 8 - op), (mx + 34 + 34*q, 14)], 5, INK) for q in range(5)]; [poly(c, [(mx + 25 + 34*q, h - 14), (mx + 51 + 34*q, h - 14), (mx + 38 + 34*q, mid - 8 + op)], W1) or ln(c, [(mx + 25 + 34*q, h - 14), (mx + 38 + 34*q, mid - 8 + op), (mx + 51 + 34*q, h - 14)], 5, INK) for q in range(5)]; c.restore()
        poly(c, [(mx + 34, mid - 5), (mx + 34, mid + 5), (mx - 420, h), (mx - 420, 0)], (1, .92, .65, .10 + .012*op))
    X = P_(i, t)*PX; x = X - cam; yf = h - m - wall(X, k) + 2
    if 22 < k < 26 or 0: pass
    pos = runner(c, i, t, x, yf, h - 2*m)
    # acid
    ax = K(k, AX[i], lin)*PX - cam
    if ax > -30: lv = h*.52; pts = [(-20, h)] + [(x, h - m - lv + 7*math.sin(x*.035 + t*6)) for x in np.arange(-20, ax, 24)] + [(ax, h - m - lv*.6), (ax + 46, h - m - 6), (ax + 70, h)]; c.set_source_rgba(*ACID[:3], .86); c.move_to(*pts[0]); [c.line_to(*q) for q in pts[1:]]; c.close_path(); c.fill_preserve(); c.set_source_rgba(.92, 1, .6, 1); c.set_line_width(6); c.stroke(); [circ(c, ax - 30 - (q*53) % max(60, ax + 20), h - m - 14 - ((t*70 + q*37) % (lv*.8)), 4 + q % 5, (.95, 1, .7, .7)) for q in range(9)]
    remains(c, i, t, x, h - m - h*.52)
    # water
    wf = WAVE(k)*PX - cam
    if 21 < k < 26.4 and wf < w + 60:
        lvl = Hh*.80*(1 - ease(seg(k, 24.6, 26.2))); L_ = max(-60, wf); pts = [(L_, h)] + [(L_ + 14*math.sin(j*1.3 + t*14), h - lvl*j/6. - m*.2) for j in range(1, 7)] + [(q, h - lvl - m*.2 + 9*math.sin(q*.03 + t*9)) for q in np.arange(L_ + 30, w + 40, 30)] + [(w + 40, h)]; c.set_source_rgba(.25, .62, .95, .58); c.move_to(*pts[0]); [c.line_to(*q) for q in pts[1:]]; c.close_path(); c.fill_preserve(); c.set_source_rgba(.85, .96, 1, .95); c.set_line_width(7); c.stroke(); [circ(c, L_ + 20 + (q*61 + t*500) % 700, h - lvl*(.15 + .1*(q % 7)), 5 + q % 6, (1, 1, 1, .55)) for q in range(16) if wf > -500 or q < 9]
    if 16.2 < k < 21: [fish(c, (104 - 40*(k - 16.2 - .13*j))*PX - cam, h - m - 34 - 70*abs(math.sin(k*3.3 + j*1.7)), .5*math.sin(k*9 + j)) for j in range(8)]
    # pig
    pk_ = PIG(k)
    if 42.6 < k < 47.2 or (i == 3 and 47.2 <= k < 53.5):
        stop = i == 3 and k >= 46.9; go = max(0., k - 49.7); Xp = (pk_*PX if not stop else (P_(3, t)*PX + 104 + 330*go**1.5)) - cam; hop_ = 40*abs(math.sin(go*9)) if go > 0 else 0; pig(c, Xp, h - m - 46 - (hop_ if stop else 26*abs(math.sin(k*4))), (.12*math.sin(go*18) if go > 0 else 0) if stop else -k*7, .92 if not stop else .85)
    if 10.6 < k < 14.5: xr = RING(k)*PX - cam; shade(c, xr, mid, 260, (1, .5, .5), .30)
    # skin
    scales(c, 0, 0, w, m - 2, cam); scales(c, 0, h - m + 2, w, m, cam); ln(c, [(0, m - 1), (w, m - 1)], 6, INK); ln(c, [(0, h - m + 1), (w, h - m + 1)], 6, INK)
    c.restore(); return pos
def hud(c, i, t, x0, y0, lead):
    p = max(0, P_(i, t)); done = i == 1 and t >= b(62); dead = t/BT >= DEAD[i]; p = 100 if done else p; col = LC[i]; text(c, LN[i], x0 + 24, y0 + 70, 44, col, sp=2, align=0., out=.16); text(c, f'{int(p)}%', x0 + 24, y0 + 146, 80, rgb('#ff5548') if dead else W1 if not done else rgb('#6dff9a'), font='Anton', sp=2, align=0., out=.10)
def frame_(c, x0, y0, w, h, col, lw): box(c, x0, y0, w, h, (0, 0, 0, 0), 14, col, lw)
def title(c, t, big=1., a=1.):
    s_ = lerp(1., 1.14, big); y = lerp(168, 225, big); text(c, 'WHO CAN ESCAPE', W/2, y, 88*s_, W1, font='Anton', sp=4, out=.07, a=a); text(c, "THE SNAKE'S STOMACH?", W/2, y + 104*s_, 88*s_, rgb('#8dff5a'), font='Anton', sp=4, out=.07, a=a)
# ---- the outside
def bez(c, P): c.move_to(*P[0]); [c.curve_to(*P[i], *P[i + 1], *P[i + 2]) for i in range(1, len(P) - 2, 3)]
SCR = [0.]
def jungle(c, t, dawn=0.):
    n_, d_ = [rgb(q) for q in ('#07162a', '#12384a', '#1d5a52')], [rgb(q) for q in ('#3a5fa0', '#f0a070', '#ffe0a0')]; q = [mixc(a, b_, dawn) for a, b_ in zip(n_, d_)]; c.save(); c.identity_matrix(); vgrad(c, 0, 0, W, H, [(0, q[0]), (.5, q[1]), (.75, q[2]), (1, q[2])]); r = random.Random(4); dawn > .3 and circ(c, 540, 700, 210, (1, .95, .75, dawn))
    for lay, cc in enumerate((mixc(rgb('#0f3040'), rgb('#6a7a70'), dawn), mixc(rgb('#0a2230'), rgb('#3f5a48'), dawn))):
        for i in range(9): x = (-60 + i*150 + lay*70 - SCR[0]*(.30 + .30*lay) + 200) % 1350 - 200; w = 34 + 22*lay; box(c, x, 300 + 120*lay, w, 1500, cc); [(c.save(), c.translate(x + w/2, 330 + 120*lay), c.rotate(a_ + .03*math.sin(t*1.5 + i)), poly(c, [(0, 0), (90, -46), (230, 10), (90, 30)], cc), c.restore()) for a_ in (-.9, -.2, .5, 2.4, 3.2, 4.0)]
    G = mixc(rgb('#0c2a22'), rgb('#4f6a34'), dawn); c.set_source_rgba(*G); c.rectangle(0, 1560, W, 400); c.fill(); [poly(c, [(x, 1575), (x + r.uniform(-30, 30), 1575 - r.uniform(40, 130)), (x + 26, 1575)], mixc(G, W1, r.uniform(0, .12))) for x in [(r.uniform(-20, W) - SCR[0]) % (W + 60) - 30 for _ in range(90)]]; c.restore()
def serpent(c, t, op, man_=None, sway=0., tongue=1., eye=1., pos=None, chase=False, lumps=()):
    """the head from the side, looking right. op 0 shut .. 1 wide"""
    (hx, hy), sc = pos or (330, 1150 + 8*math.sin(t*2)), 1.12; c.save(); c.translate(hx, hy); c.scale(sc, sc); c.rotate(-.05 + sway)
    # body
    def body_(w, cc): c.set_source_rgba(*cc); c.set_line_width(w); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); chase or (c.move_to(60, 0), c.curve_to(-330, -60, -330, 330, 0, 400), c.curve_to(330, 460, 700, 420, 1000, 560)); chase and (c.move_to(60, 20), c.curve_to(-160, 10 + 40*math.sin(t*9), -300, -260 + 60*math.sin(t*9 + 1), -900, -420 + 90*math.sin(t*9 + 2))); c.stroke()
    body_(318, INK); body_(296, GRD); body_(230, GR); body_(120, mixc(GR, GRL, .45))
    for u_ in lumps: x_, y_ = lerp(-20, -620, u_), lerp(10, -330, u_**1.4) + 26*math.sin(t*9 + 1 + u_); circ(c, x_, y_, 206*(1 - .2*u_), INK); circ(c, x_, y_, 194*(1 - .2*u_), GR); shade(c, x_ - 40, y_ - 60, 150, GRL[:3], .6)
    c.save(); c.set_line_cap(cairo.LINE_CAP_BUTT); chase or [(c.save(), (lambda u: (c.translate(*u[0]), c.rotate(u[1])))(bzp(q/26.)), [ln(c, [(-13, y), (13, y + 24), (-13, y + 48)], 6, (0, .12, .05, .42)) for y in range(-130, 100, 50)], c.restore()) for q in range(1, 26)]; c.restore()
    ua, la = -op*.44, op*.36
    # inside of the mouth
    ur = lambda x, y: (x*math.cos(ua) - y*math.sin(ua), x*math.sin(ua) + y*math.cos(ua)); lr = lambda x, y: (x*math.cos(la) - y*math.sin(la), x*math.sin(la) + y*math.cos(la)); M = [(0, -90), ur(300, -80), ur(560, -70), lr(540, 40), lr(300, 60), (0, 90)]; shp(c, M, rgb('#5a1024'), 10); poly(c, [(20, -50), ur(260, -60), lr(260, 50), (20, 60)], rgb('#2a0610'))
    # lower jaw
    c.save(); c.rotate(la); bez(c, [(-60, 20), (120, 34), (380, 30), (560, 26), (636, 34), (640, 92), (560, 118), (380, 168), (120, 190), (-80, 150)]); c.close_path(); c.set_source_rgba(*mixc(GR, GRL, .35)); c.fill_preserve(); c.set_source_rgba(*INK); c.set_line_width(12); c.stroke(); bez(c, [(20, 60), (200, 22), (380, 20), (560, 30), (560, 58), (380, 66), (20, 84)]); c.close_path(); c.set_source_rgba(*rgb('#d8607a')); c.fill(); [shp(c, [(x, 34), (x + 14, -28), (x + 30, 34)], W1, 6) for x in (330, 410, 490, 556)]; c.restore()
    if tongue > 0 and op > .1: a, e = lr(200, 10), lr(690 + 26*math.sin(t*9), -10 + 34*math.sin(t*7)); m_ = ((a[0] + e[0])/2, (a[1] + e[1])/2 + 40*math.sin(t*8)); f1, f2 = (e[0] + 74, e[1] - 34), (e[0] + 78, e[1] + 30); [ln(c, [a, m_, e, f_], w_, cc) for w_, cc in ((26, INK), (14, rgb('#ff4a6a'))) for f_ in (f1, f2)]
    J = man_(c, lr, ur) if man_ else None
    # upper jaw and skull
    c.save(); c.rotate(ua); bez(c, [(-110, 40), (-190, -120), (-60, -300), (150, -290), (330, -285), (420, -190), (600, -160), (690, -140), (690, -60), (610, -48), (400, -24), (200, -20), (-20, 60)]); c.close_path(); g = cairo.LinearGradient(0, -300, 0, 20); g.add_color_stop_rgba(0, *mixc(GR, GRL, .55)); g.add_color_stop_rgba(.6, *GR); g.add_color_stop_rgba(1, *GRD); c.set_source(g); c.fill_preserve(); c.set_source_rgba(*INK); c.set_line_width(13); c.stroke()
    [ln(c, [(x, y), (x + 16, y + 20), (x + 32, y)], 6, (0, .12, .05, .35)) for x, y in ((-60, -200), (-20, -150), (-70, -110), (30, -210), (60, -110), (0, -60), (120, -70), (90, -260), (300, -130), (360, -150), (420, -110), (480, -120))]; circ(c, 622, -112, 11, INK)
    [shp(c, [(x, -36), (x + 24, L), (x + 46, -40)], W1, 8) for x, L in ((520, 150), (440, 40), (360, 34), (280, 26))]
    ey = (205, -178); c.save(); c.translate(*ey); c.rotate(.08); circ(c, 0, 0, 62, INK); circ(c, 0, 0, 52, rgb('#ffd93b')); c.save(); c.scale(.28*(1.6 - .6*eye), 1); circ(c, 0, 0, 42, INK); c.restore(); circ(c, -16, -18, 9, W1); ln(c, [(-78, -44), (20, -46), (80, -8)], 30, INK); ln(c, [(-74, -48), (20, -50), (76, -14)], 15, GRD); c.restore(); c.restore(); c.restore(); return J
def bzp(u):
    A = [(60, 0), (-330, -60), (-330, 330), (0, 400)]; B = [(0, 400), (330, 460), (700, 420), (1000, 560)]; Q, v = (A, u*2) if u < .5 else (B, u*2 - 1); f = lambda j, v: (1 - v)**3*Q[0][j] + 3*v*(1 - v)**2*Q[1][j] + 3*v*v*(1 - v)*Q[2][j] + v**3*Q[3][j]; d = (f(0, v + .01) - f(0, v - .01), f(1, v + .01) - f(1, v - .01)); return (f(0, v), f(1, v)), math.atan2(d[1], d[0])
def holder(t, u, col, h=330., tr=1.):
    """he stands in the jaws and keeps them open"""
    def f(c, lr, ur):
        fx, fy = lr(430, 34); ux, uy = ur(455, -34); d = fy - uy; hip = clamp((d/h - .27)*.62, .16, .47); r_ = 3.2*tr*math.sin(t*58); sh = hip + .27; p = P(hip=hip, lean=.02, n=((ux - fx)/h + .05, sh - d/h), f=((ux - fx)/h - .10, sh - d/h), nf=(.12, 0), ff=(-.13, 0), head=.15); p['ab'] = 1; p['kb'] = -1; return man(c, fx + r_, fy, h, p, 1, col=col, lw=.066)
    return f
act0 = lambda k: next((j for j in range(4) if k < BT_[j]), None)
GY_ = 1640.; BT_ = (.62, 1.62, 2.62, 4.62)                  # a bite on every beat
def s_hook(c, t):
    k = t/BT; SCR[0] = 1500*t if k < 3.2 else 1500*b(3.2); jungle(c, t); SCR_ = SCR[0]; SCR[0] = 0.
    op = K(k, [(0, 1.0), (.40, .96), (.62, 0.), (.80, 0.), (1.25, 1.), (1.44, .96), (1.62, 0.), (1.80, 0.), (2.25, 1.), (2.44, .96), (2.62, 0.), (2.80, 0.), (3.12, 1.05), (3.3, .92), (3.62, .72), (3.9, .82), (4.3, .60), (4.42, .64), (4.62, 0.)]); hx = K(k, [(0, 40.), (.62, 150.), (1.0, -120.), (1.35, -90.), (1.62, 150.), (2.0, -120.), (2.35, -90.), (2.62, 150.), (3.0, -60.), (3.3, 160.), (4.62, 190.), (5, 190.)])
    z = K(k, [(0, 1.12), (.62, 1.28), (1, 1.13), (1.62, 1.28), (2, 1.13), (2.62, 1.28), (3.2, 1.24), (4.6, 1.44), (5, 1.50)]); sx, sy = shks(t, [(b(x), 34, 8) for x in BT_]); rn = 5*math.sin(t*46)*(k < 3.2); c.save(); c.translate(W/2 + sx, 1330 + sy + rn); c.scale(z, z); c.translate(-560, -1330); bob = 16*math.sin(k*2*PI)*(k < 3.1); sc = 1.12
    XM = [K(k, [(0, 560.), (.62, 570.)]), K(k, [(0, 735.), (.62, 800.), (1.35, 580.), (1.62, 570.)]), K(k, [(0, 830.), (.62, 890.), (1.62, 860.), (2.3, 580.), (2.62, 570.)]), K(k, [(0, 915.), (.62, 960.), (1.62, 940.), (2.62, 870.), (3.25, 628.), (5, 650.)])]; gu = 0. if act0(k) is None or act0(k) == 3 else ein(seg(k, BT_[act0(k)] - .22, BT_[act0(k)])); cc = [LC[3], LC[0], LC[2], LC[1]]; h = 330.; D = SCR_
    def pose(j):
        e = k - BT_[j]
        if j == 0: return P(gait(D*.55, h), n=(.20, -.08), f=(.0, .3), head=.45, lean=-.02), 1, 0.   # still on his phone
        if j == 1: return (P(FLYB, lean=.9, rot=0) if e > -.30 else P(gait(D, h, True), head=-.2)), 1, -60*math.sin(PI*clamp((e + .3)/.3)) if e > -.3 else 0.
        if j == 2: return (P(BEAT, lean=.25, n=(.34 - .16*(math.sin(t*34) > 0), -.12), f=(.18 + .16*(math.sin(t*34) > 0), -.08)) if e > -.45 else gait(D, h, True)), (-1 if e > -.45 else 1), 0.
        return gait(D, h, True), 1, 0.
    def one(q, j, X, Y, H_): p, f_, dy = pose(j); J = man(q, X, Y + dy*H_/h, H_, alive(p, t, j), f_, col=cc[j], lw=.070); j == 0 and (box(q, J['nh'][0] - 9*H_/h, J['nh'][1] - 34*H_/h, 24*H_/h, 46*H_/h, INK, 5), box(q, J['nh'][0] - 5*H_/h, J['nh'][1] - 29*H_/h, 16*H_/h, 34*H_/h, (.75, .92, 1, 1), 2)); return J
    hy = 1400 + bob; act_ = act0(k); near = act_ is not None and (act_ == 0 or k > BT_[act_ - 1] + .42)
    for j in range(3, -1, -1):
        if k < BT_[j] and (j != act_ or not near): shadow(c, XM[j], GY_, h, .4); one(c, j, XM[j], GY_, h)
    def inside(q, lr, ur):
        if act_ is None or not near: return None
        if act_ == 3 and k > 3.25: return holder(t, op, cc[3], h=330/sc)(q, lr, ur)
        return one(q, act_, (XM[act_] - hx)/sc - 90*gu, (GY_ - hy)/sc - 190*gu, h/sc*(1 - .42*gu))
    act_ is not None and shadow(c, XM[act_], GY_, h, .4); lum = [clamp((k - x)/1.1) for x in BT_ if 0 < k - x < 1.1]; serpent(c, t, op, inside, sway=.10*(1 - op)*(k < 3.2) - .04, tongue=1. if op > .5 else 0., pos=(hx, hy), chase=True, lumps=lum)
    [dust(c, XM[j] - 10 if j else 640, GY_, t, b(x), 12, j, (.55, .62, .45, 1), 170, .5) for j, x in enumerate(BT_)]; [burst(c, 640, 1430, t, b(x), W1, 420, 16, j, .22) for j, x in enumerate(BT_)]; c.restore()
    k < 3.2 and spd_(c, t); k >= 4.62 and (c.set_source_rgba(0, 0, 0, .9*seg(k, 4.66, 4.95)), c.paint())
    title(c, t, 1., 1 - seg(k, 4.5, 4.7))
def spd_(c, t): r = random.Random(int(t*30)); [ln(c, [(x, y), (x + L_, y)], 5, (1, 1, 1, .16)) for x, y, L_ in [(r.uniform(-200, W), r.uniform(560, 1800), r.uniform(200, 620)) for _ in range(12)]]
def s_race(c, t):
    k = t/BT; c.set_source_rgba(*rgb('#07120d')); c.paint(); a_ = ease(seg(k, 4, 4.4)); sx, sy = shks(t, [(b(12.4), 12, 7), (b(22), 12, 6), (b(43.3), 10, 8), (b(46.2), 10, 8), (b(4), 16, 7)]); sh_ = 5*math.sin(t*37)*(32.2 < k < 36); fy = lambda i: LY0 + i*(LH + GAP) + LH/2; mid_ = fy(1.5); zf, yf_ = K(k, [(11.5, (1., mid_)), (12.2, (1.24, fy(.8))), (14.0, (1.24, fy(1.))), (15.0, (1., mid_)), (21.6, (1., mid_)), (22.3, (1.22, fy(2))), (23.5, (1.26, fy(1))), (25.0, (1.26, fy(1))), (26., (1., mid_)), (32.2, (1., mid_)), (33.2, (1.10, mid_)), (35.4, (1.10, mid_)), (36.2, (1., mid_)), (42.7, (1., mid_)), (43.2, (1.26, fy(2))), (44.2, (1.26, fy(1.1))), (45.6, (1.32, fy(.5))), (47.0, (1.34, fy(.5))), (48.0, (1.36, fy(2.35))), (52.9, (1.50, fy(2.4))), (53.8, (1., mid_)), (54.2, (1., mid_)), (55.4, (1.20, fy(1.4))), (60, (1., mid_)), (66.2, (1., mid_)), (67.0, (1.28, fy(1.8))), (70.4, (1.34, fy(1.9))), (71.6, (1., mid_)), (80, (1., mid_))]); c.save(); c.translate(sx + sh_, sy + sh_*.5); c.translate(230, 870); c.rotate(.02*math.sin(t*22)*(32.2 < k < 36)); c.scale(zf, zf); c.translate(-230, -870 - (yf_ - mid_)*clamp((zf - 1)*4)); PP = [P_(i, t) for i in range(4)]; lead = max((j for j in range(4) if k < DEAD[j]), key=lambda i: PP[i])
    for i in range(4):
        y = LY0 + i*(LH + GAP) + 700*(1 - eout(seg(k, 4 + .12*i, 4.7 + .12*i))); sun = i == 1 and k >= 66; dead = k >= DEAD[i]; sunny(c, t, y) if sun else lane(c, i, t, LX0, y, LW, LH); g = (i == lead and k < 66) or sun; dead and box(c, LX0, y, LW, LH, (0, 0, 0, .34*seg(k, DEAD[i] + .6, DEAD[i] + 1.4)), 14); frame_(c, LX0, y, LW, LH, INK, 14); frame_(c, LX0, y, LW, LH, (rgb('#6dff9a') if sun else rgb('#ffe066') if g else rgb('#c0392f') if dead else rgb('#2f6a40')), 6 if g else 5); hud(c, i, t, LX0, y, g)
    c.restore()
def s_close(c, t):                                           # one snake fills the picture
    k = t/BT; z = 3.6; h = LH*z; w = LW; c.set_source_rgba(*rgb('#07120d')); c.paint(); sx, sy = shk(t, b(55.4), 18, 5); y0 = 330; px, py = shks(t, [(b(j), 15, 7) for j in (56, 57, 58, 59)]); c.save(); c.translate(sx + px, y0 + sy + py); zz = z*(1 + .10*(k - 55.4)/4.6); c.translate(W/2, h/2); c.scale(zz, zz); c.translate(-LW*.36 - 62, -LH/2); lane(c, 1, t, 0, 0, LW, LH); c.restore(); c.save(); c.translate(60, y0 + 110); c.scale(1.7, 1.7); hud(c, 1, t, -22, -30, True); c.restore(); d = ease(seg(k, 56, 58))*.16; c.set_source_rgba(0, 0, 0, d); c.paint()
def s_out(c, t):
    k = t/BT; op = K(k, [(59.8, .10), (60.0, .10), (60.25, .32), (60.9, .32), (61.15, .54), (61.5, .54), (61.8, .80), (62.0, .95), (63.0, .95), (63.6, .2), (66, .0)]); jungle(c, t, .85 + .15*seg(k, 60, 66)); z = K(k, [(60, 1.24), (62, 1.06), (66, .98)]); sx, sy = shks(t, [(b(60), 26, 7), (b(61), 16, 8), (b(61.7), 20, 8)]); c.save(); c.translate(W/2 + sx, 1060 + sy); c.scale(z, z); c.translate(-W/2 - 20, -1060); serpent(c, t, op, holder(t, op, W1, tr=.8) if k < 62.05 else None, tongue=.0 if k < 62 else 1., eye=0.4 if k > 62 else 1.)
    if k >= 62.05:                                           # out
        u = clamp((k - 62.05)/.75); x, y = lerp(800, 800, u), lerp(1230, 1770, ein(u)) - 200*math.sin(PI*u)*(1 - u)
        if u >= 1: x = 800
        p = P(hip=.42, lean=.2, n=(.2, -.3), f=(-.2, -.3), nf=(.2, .15), ff=(-.2, .1)) if u < 1 else blend(P(hip=.24, lean=.5, n=(.2, .2), f=(.1, .2), nf=(.14, 0), ff=(-.14, 0), head=0), P(hip=.46, lean=-.05, n=(.17, -.33), f=(-.17, -.33), nf=(.08, 0), ff=(-.08, 0), head=-.1), ease(seg(k, 62.9, 63.5))); h_ = lerp(330, 430, u); u >= 1 and shadow(c, x, 1770, 430, .4); J = man(c, x, y, h_, alive(p, t), 1, col=W1, lw=.066); text(c, 'DISCIPLINE', J['head'][0] - 60, J['head'][1] - 168*(.4 if u < 1 else 1), 62, W1, sp=4)
    c.restore(); burst(c, 760, 1050, t, b(60), rgb('#fff0b0'), 900, 26, 3, .4)
def sunny(c, t, y):
    k = t/BT; X = (k - 66)*150; x = LX0 + 330 + X*.40; c.save(); rr(c, LX0, y, LW, LH, 14); c.clip(); vgrad(c, LX0, y, LW, LH, [(0, rgb('#6fb7ef')), (.6, rgb('#ffe3ae')), (1, rgb('#ffe3ae'))]); circ(c, LX0 + 800, y + 80, 38, (1, .95, .75, 1)); box(c, LX0, y + LH - 46, LW, 60, rgb('#6f9a52')); ln(c, [(LX0, y + LH - 46), (LX0 + LW, y + LH - 46)], 7, INK)
    [(box(c, LX0 + (q*230 - X) % 1150 - 60, y + 120, 20, 190, rgb('#7a5a44'), 0, INK, 5), circ(c, LX0 + (q*230 - X) % 1150 - 50, y + 100, 52, INK), circ(c, LX0 + (q*230 - X) % 1150 - 50, y + 100, 47, rgb('#5a9a62'))) for q in range(5)]; man(c, x, y + LH - 44, MH, gait(X*1.4, MH), 1, col=W1, lw=.074); c.restore()
s_last = s_race
L8 = lambda f: (lambda c, t: f(c, t - OF))
SH_ = [(-1, s_hook), (b(5), L8(s_race)), (b(56.4), L8(s_close)), (b(61), L8(s_out)), (b(67), L8(s_last))]
draw = timed(shots(SH_)); ED.HITS = []; ED.BEAT = BT; ED.DROP = b(5); ED.END = b(56); ED.SPEED = lambda t: 0.
if __name__ == "__main__":
    m = sys.argv[1]
    if m == 'pv':
        T = [b(float(x)) for x in sys.argv[2].split(',')]; n = int(sys.argv[3]) if len(sys.argv) > 3 else 6; w = 1920//n; ims = []
        for t in T: im = cv2.resize(s2.frame(draw, t), (w, w*16//9), interpolation=cv2.INTER_AREA); cv2.putText(im, f'{t/BT:.1f}', (5, 18), 0, .55, (0, 255, 255), 2); ims.append(im)
        while len(ims) % n: ims.append(np.zeros_like(ims[0]))
        cv2.imwrite('/tmp/pv.jpg', np.vstack([np.hstack(ims[i:i + n]) for i in range(0, len(ims), n)]), [1, 88])
    if m == 'go': render(draw, DUR, '/home/claude/neon2/out3/N_v.mp4'); print('video ok')
