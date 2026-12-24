"""LIFE KNOCKED HIM DOWN. HE GOT UP AT 9. 16:9, 60 s, no subtitles.
One boxing match against LIFE. Every glove carries a word; every punch cuts to what it was in real life.
A hand pulls somebody up three times: DAD -> the boy, the boy -> YOU, YOU -> LIFE.
Song: Funk Universo; b(k) = beat k after the first drop (7.5 s). Silence b40, big drop b54."""
from classic import *
ca = ca_plain
BT = .46893; D1 = 16*BT; b = lambda k: D1 + k*BT; LS[0] = 44.
RED_, LIFEC, LG = rgb('#ff3b3f'), rgb('#7d2338'), rgb('#22182c'); Hy = 430; WARM = (1, .86, .58)
GUARD = P(hip=.44, lean=.14, n=(.17, -.05), f=(.11, -.09), nf=(.14, 0), ff=(-.16, 0), head=.05)
DUCK = P(hip=.27, lean=.75, n=(.14, .06), f=(.10, .10), nf=(.18, 0), ff=(-.24, 0), head=.0)
COIL = P(hip=.30, lean=.35, n=(-.12, .20), f=(.15, .0), nf=(.18, 0), ff=(-.22, 0), head=-.3)
UPPER = P(hip=.60, lean=-.10, n=(.16, -.34), f=(-.10, .16), nf=(.06, .10), ff=(-.12, .02), head=-.35)
OUCH = P(hip=.42, lean=-.42, n=(.02, -.10), f=(-.10, .10), nf=(.20, 0), ff=(-.14, 0), head=-.55)
FOLD = P(hip=.38, lean=.62, n=(.06, .16), f=(.02, .18), nf=(.14, 0), ff=(-.20, 0), head=.3)
LYING = P(hip=.075, lean=1.53, n=(.33, .02), f=(.20, .06), nf=(-.44, .015), ff=(-.43, .0), head=.0)
KNEEL = P(hip=.27, lean=.42, n=(.20, .20), f=(-.02, .26), nf=(.20, 0), ff=(-.24, .02), head=.35)
LUP = P(hip=.46, lean=-.06, n=(.235, -.27), f=(-.235, -.27), nf=(.13, 0), ff=(-.13, 0), head=-.1)
def aim(p, h, tx, ty, k='n'):
    """put the hand at (tx, ty) px, counted from the feet, forward = +x"""
    ln_ = p['lean']; return P(p, **{k: ((tx - .27*h*math.sin(ln_))/h, (ty + p['hip']*h + .27*h*math.cos(ln_))/h)})
def mitt(c, x, y, r, col, word='', dir_=1, rot=0.):
    c.save(); c.translate(x, y); c.scale(dir_, 1); c.rotate(rot); box(c, -r*1.45, -r*.52, r*.72, r*1.04, mixc(col, W1, .72) if col != LG else rgb('#7d2338'), r*.16, INK, max(4, r*.14)); circ(c, r*.10, -r*.62, r*.46, INK); circ(c, r*.10, -r*.62, r*.36, col); circ(c, 0, 0, r + max(3, r*.08), INK); circ(c, 0, 0, r, col); shade(c, -r*.3, -r*.35, r*.7, (1, 1, 1), .28); c.scale(dir_, 1)
    if word: L = word.split(' '); fs = min(r*.92 if len(L) == 1 else r*.70, r*1.75/(max(len(q) for q in L)*.47)); [text(c, q, 0, fs*.36 + (i - (len(L) - 1)/2)*fs*.95, fs, W1, font="Anton", sp=1, out=0) for i, q in enumerate(L)]
    c.restore()
def boxer(c, x, p, t, face_=1, y=0, h=Hy, col=WHITE, label='YOU', gl=RED_, wn='', wf='', gr=.060, sh=True, a=1., big=1., ld=-10):
    sh and p['hip'] > .02 and shadow(c, x, 0, h, .42); q = alive(p, t); J = man(c, x, y, h, q, face_, col=col, label=label, lsize=min(h*.105, LS[0]) if h < 700 else 86, lab_col=rgb('#ffb3a8') if col == LIFEC else None, eyes=(1, .90, .55, 1) if col == LIFEC else None, a=a, lab_dy=ld)
    r = gr*h; [mitt(c, *J[k], r*(big if k == 'nh' else 1.), gl, w_, face_) for k, w_ in (('fh', wf), ('nh', wn))]; return J
def life_(c, x, p, t, face_=-1, y=0, h=1000, wn='', wf='', label='LIFE', **k): shade(c, x, y - h*.5, h*.75, (1, .16, .14), .20); return boxer(c, x, p, t, face_, y, h, LIFEC, label, LG, wn, wf, gr=.072, **k)
def kid(c, x, y, p, t, face_=1, h=290, label=None, gl=True, a=1., ld=0):
    J = man(c, x, y, h, alive(p, t, 1.), face_, col=BOYC, label=label, lab_col=rgb('#ffe6a0'), lw=.066, lsize=38, a=a, lab_dy=ld); gl and [(circ(c, *J[q], .066*h + 4, INK), circ(c, *J[q], .066*h, rgb('#f5efe2')), box(c, J[q][0] - .05*h, J[q][1] - 4, .10*h, 8, rgb('#ff8a5c'), 2)) for q in ('fh', 'nh')]; return J
# ================= THE RING
LAMPX = [-640, -320, 0, 320, 640]
SEAT = [(row, x0 + 104*i + 52*(row % 2)) for row in range(5, -1, -1) for x0 in (-2080,) for i in range(41)]
def arena(c, t, crowd=1., L=(1,)*5, board='', wild=0., leave=None, warm=0., gold=False):
    lv = sum(L)/5.; vgrad(c, -3200, -2400, 6400, 3400, [(0, rgb('#05060d')), (.55, mixc(rgb('#0b0d1a'), rgb('#232a4d'), lv)), (1, rgb('#07080f'))]); r = random.Random(4)
    for n, (row, x) in enumerate(SEAT):
        u, v, k = r.random(), r.random(), r.randrange(8); y = -130 - row*118; br = (.16 + .50*lv)*(1 - .09*row); box(c, x - 40, y - 26, 80, 120, mixc((0, 0, 0, 1), rgb('#8e2f3f'), br*.85), 14, (0, 0, 0, .8), 4)
        dx, al = 0., 1.
        if u > crowd: continue
        if leave is not None: t0 = leave + 1.5*v; q = max(0, t - t0); dx = (1 if x > 0 else -1)*q*420; al = clamp(1 - q*1.1)
        if al <= .02: continue
        bob = 22*wild*abs(math.sin(t*2*PI/(2*BT) + v*2.2)); cc = mixc((0, 0, 0, 1), mixc(CP[k], (.75, .78, .9, 1), .35), br); cc = (*cc[:3], al); X, Y = x + dx, y - 34 - bob - 14*(dx != 0); box(c, X - 27, Y - 6, 54, 84, cc, 22); circ(c, X, Y - 34, 27, (0, 0, 0, .7*al)); circ(c, X, Y - 34, 24, cc)
        if wild > .3 and v < .55 and dx == 0: ln(c, [(X - 22, Y + 12), (X - 34, Y - 52)], 13, cc); ln(c, [(X + 22, Y + 12), (X + 34, Y - 52)], 13, cc)
    for x in (-760, 760): box(c, x - 15, -430, 30, 370, rgb('#c9d0e0'), 8, INK, 7); box(c, x - 25, -440, 50, 50, rgb('#ff5a4d') if x < 0 else rgb('#3f7bff'), 10, INK, 7)
    for y in (-390, -285, -180): ln(c, [(-840, y + 60), (-760, y), (760, y), (840, y + 60)], 15, INK); ln(c, [(-840, y + 60), (-760, y), (760, y), (840, y + 60)], 8, W1 if y != -285 else rgb('#ff5a4d'))
    poly(c, [(-762, -72), (762, -72), (862, 34), (-862, 34)], INK); poly(c, [(-752, -64), (752, -64), (846, 26), (-846, 26)], mixc(rgb('#1d2440'), rgb('#cfd8ee'), .30 + .62*lv)); box(c, -870, 30, 1740, 190, mixc(rgb('#0c1020'), rgb('#27407f'), .3 + .6*lv), 8, INK, 9); text(c, "LIFE   VS   YOU", 0, 158, 96, (1, 1, 1, .25 + .6*lv), font="Anton", sp=10, out=0); vgrad(c, -3200, 216, 6400, 1200, [(0, rgb('#0a0c16')), (1, rgb('#04050a'))])
    box(c, -900, -1300, 1800, 26, rgb('#2a2f42'), 4, INK, 6)
    for x, l_ in zip(LAMPX, L):
        poly(c, [(x - 34, -1274), (x + 34, -1274), (x + 62, -1210), (x - 62, -1210)], rgb('#3a4058'), True); ln(c, [(x - 62, -1210), (x + 62, -1210)], 8, INK)
        if l_ > .02: box(c, x - 54, -1212, 108, 12, mixc((.4, .4, .45, 1), (1, .97, .84, 1), l_), 5); cone(c, x, -1206, -20, 56, 300, mixc((.80, .88, 1, 1), (*WARM, 1), warm), .19*l_); shade(c, x, -18, 330, WARM if warm > .5 else (.9, .95, 1), .20*l_, ry=44)
    if board: bd(c, BDX[0], -930, board, gold)
BDX = [-330]
def bd(c, x, y, s_, gold=False, k=1.):
    c.save(); c.translate(x, y); c.scale(k, k); w = 250 if len(s_) < 3 else 470; [ln(c, [(q, -150), (q, -280)], 9, INK) for q in (-w*.3, w*.3)]; box(c, -w/2, -140, w, 250, rgb('#12141f'), 18, INK, 12); box(c, -w/2 + 12, -128, w - 24, 226, rgb('#1d1014'), 10); shade(c, 0, -14, w*.62, (1, .25, .15), .35); text(c, s_, 0, 70 if len(s_) < 3 else 34, 230 if len(s_) < 3 else 130, rgb('#ff5038') if not gold else GOLD, font="Anton", sp=6, out=0); c.restore()
def ref(c, x, t, tb, face_=1):
    """the referee: his arm falls on the count"""
    e = t - tb; k = math.exp(-7*max(0, e)) if e >= 0 else 0; up = seg(t, tb + .45, tb + .8) if e >= 0 else 1.; q = blend(P(hip=.40, lean=.45, n=(.22, .22), f=(-.08, .20), nf=(.12, 0), ff=(-.16, 0), head=.2), P(hip=.44, lean=.18, n=(.10, -.34), f=(-.06, .24), nf=(.10, 0), ff=(-.14, 0), head=.2), ease(up)); shadow(c, x, 0, 400, .4); J = man(c, x, -14, 400, q, face_, col=rgb('#b9c2d6'), label='REF', lab_col=rgb('#b9c2d6'), lsize=36); return J
def view(c, t, cx, cy, z, roll=0.): dx, dy = hh(t, 5); c.save(); ca(c, cx + dx, cy + dy, z, roll)
def gloom(c, a): c.set_source_rgba(.01, .01, .04, a); c.paint()
def burst(c, x, y, t, t0, col=W1, R=260, n=14, seed=0, life=.38):
    """only rays, never a ring"""
    u = (t - t0)/life
    if not 0 <= u < 1: return
    r = random.Random(seed*7 + 1); a = 1 - u; e = 1 - (1 - u)**3; c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(n): th = 2*PI*(i + r.uniform(-.3, .3))/n; L = R*r.uniform(.55, 1.1); r0, r1 = L*(.22 + .55*e), L*(.62 + .55*e); poly(c, [(x + r0*math.cos(th - .020), y + r0*math.sin(th - .020)), (x + r1*math.cos(th), y + r1*math.sin(th)), (x + r0*math.cos(th + .020), y + r0*math.sin(th + .020))], (*col[:3], a))
def hit(c, x, y, t, t0, col=W1, R=330, seed=1): burst(c, x, y, t, t0, col, R, 20, seed, .32)
def spd(c, t, a, left=True): r = random.Random(int(t*24)); [ln(c, [(x, y), (x + L_, y)], 4, (1, 1, 1, a)) for x, y, L_ in [(r.uniform(-200, W), r.uniform(0, H), r.uniform(250, 800)) for _ in range(20)]]
# ================= ROUND 1 : HOW HE WENT DOWN
ONE = (0, 0, .85, 0, 0)
def cnt(t, k0, n0, step=2): i = int((t - b(k0) + 1e-6)//(step*BT)); return n0 + max(0, i), b(k0 + step*max(0, i))
def s0(c, t):                                                # 0.0 seven. eight. nine.
    n, tb = cnt(t, -16, 7); q = t - tb; e = 1.25*math.exp(-9*q)
    if n == 7: cx, cy, z = 20, -455, .80 + .06*q
    elif n == 8: cx, cy, z = -300, -215, 1.55 + .12*q
    else: cx, cy, z = -470, -110, 2.7 + .35*q
    sx, sy = shk(t, tb, 14, 7); view(c, t, cx + sx, cy + sy, z); arena(c, t, 0, ONE, str(min(9, n))); shade(c, 0, -30, 620, (1, .95, .8), .16, ry=80)
    tw = seg(t, b(-11.3), b(-10.6)) if n >= 9 else 0; life_(c, 330, P(LUP, lean=-.06 + .02*math.sin(t*3)) if n < 9 else LUP, t, -1); n < 9 and ref(c, 40, t, tb, -1); boxer(c, -260, P(LYING, n=(.33 - .05*tw, .02 - .02*tw)), t, -1, y=-6)
    n == 8 and bd(c, -640, -520, '8', k=.62)
    n >= 9 and bd(c, -300, -238, '9', k=.34)
    c.restore(); shade(c, 960, 1000, 1200, (0, 0, 0), .5, ry=300)
def s1(c, t):                                                # 2.8 how it began: a full house, and a man who believed
    q = t - b(-10); rise = ease(seg(t, b(-7), b(-4.6))); w_ = ein(seg(t, b(-1.4), b(-.1))); X = K(t, [(b(-10), -640.), (b(-8), -260., eout), (b(0), -170.)]); hop = 18*abs(math.sin(t*PI/BT)); sx, sy = shks(t, [(b(-6.9), 14, 4), (b(-5.8), 18, 4), (b(-4.6), 26, 5), (b(-4), 14, 7), (b(-3), 14, 7)])
    view(c, t, lerp(-330, 40, ease(seg(t, b(-7.6), b(-5)))) + sx, lerp(-260, -470, ease(seg(t, b(-7.4), b(-4.6)))) + sy, K(t, [(b(-10), 1.5), (b(-7.6), 1.42), (b(-4.8), .86), (b(-3.), .98), (b(-1.5), 1.10), (b(0), 1.18)])); arena(c, t, 1., (1,)*5, 'ROUND 1', 1. - .7*rise)
    lp = blend(P(SIT, hip=.12, lean=.35, n=(.10, .2), f=(.05, .2), nf=(.2, 0), ff=(.1, 0)), GUARD, rise); bang = max(math.exp(-6*abs(t - b(x))) for x in (-4., -3.)); lp = blend(lp, P(GUARD, n=(.24, .06), f=(.24, .04), lean=.05), .0 if t > b(-2.4) else ease(clamp(seg(t, b(-4.6), b(-4.3)) - 0))*(1 - 0)) if False else P(lp, n=(lp['n'][0] + .07*bang, lp['n'][1] + .05*bang), f=(lp['f'][0] - .05*bang, lp['f'][1] + .06*bang), lean=lp['lean'] + .10*bang); lp = blend(lp, P(GUARD, lean=-.35, n=(-.26, -.04), head=.1), w_); life_(c, 330, lp, t, -1, h=lerp(700, 1000, rise), wn='FIRED' if t > b(-3) else '', big=1.25)
    p = blend(GUARD, P(PUNCH, n=(.33, -.02)), abs(math.sin(q*PI/BT)) if t < b(-7.4) else 0); boxer(c, X, blend(p, P(GUARD, lean=-.12, head=-.45), rise), t, 1, y=-hop*(t < b(-6.5)))
    c.restore(); c.set_source_rgba(0, 0, .02, .12*rise*(1 - w_)); c.paint(); flash(c, t, b(-10), .5, .14)
PUN = [(0, 'FIRED'), (6, 'DEBT'), (12, 'ALONE'), (18, 'LOSS')]; CR = [1., .78, .5, .34]
def ringhit(c, t, i, k, word):
    """the punch itself, k = its beat"""
    q = t - b(k); w_ = ein(seg(t, b(k) - .42, b(k) - .06)); X = -170; xl = 270; sx, sy = shk(t, b(k), 60, 6); land = q >= 0; fly = eout(clamp(q/.45)); view(c, t, -20 - 170*fly + sx, -390 + sy, lerp(1.05, 1.28, ease(clamp((q + .9)/.9))) + .16*math.exp(-8*max(0, q))*land, -.03*land*math.exp(-4*max(0, q))); L = [1, .9, .8, .6][i]; arena(c, t, CR[i], (L,)*5, 'ROUND 1', .5*(1 - i*.3))
    LP = P(hip=.38, lean=.72, n=(0, 0), f=(-.15, .05), nf=(.24, 0), ff=(-.30, 0), head=-.35); back_ = P(GUARD, lean=-.35, n=(-.26, -.04), head=.1); lp = blend(back_, aim(LP, 1000, 430 + 90*fly, -335), ein(seg(t, b(k) - .14, b(k))))
    p = blend(P(GUARD, head=-.3), OUCH, clamp(q/.05)) if land else P(GUARD, head=-.3); x_ = X - 330*fly; p = blend(p, P(THROWN, rot=-1.3, hip=.62), clamp((q - .06)/.22)) if land else p; life_(c, xl, lp, t, -1, wn=word, big=1.45); boxer(c, x_, p, t, 1, y=-110*math.sin(PI*clamp(q/.75)) if land else 0, sh=not land); hit(c, X + 20, -335, t, b(k), seed=i); land and debris(c, X, -340, t, b(k), 10, i, (.8, .92, 1, 1), 700, 12, 0, .8, -.7)
    c.restore(); land and spd(c, t, .22*(1 - fly)); flash(c, t, b(k), .5, .07)
def rising(c, t, i, k0, k1, word):
    """he gets up again, a little slower each time; the seats are a little emptier"""
    q = t - b(k0); T = (k1 - k0)*BT; u = ease(clamp(q/(T*(.45 + .09*i)))); w_ = ein(seg(t, b(k1) - .42, b(k1) - .06)); view(c, t, lerp(-200, -20, ease(q/T)), lerp(-250, -390, ease(q/T)), lerp(1.55, 1.05, ease(q/T))); L = [1, .9, .8, .6][i]; arena(c, t, CR[i], (L,)*5, 'ROUND 1', .4 - .1*i); life_(c, 270, blend(GUARD, P(GUARD, lean=-.35, n=(-.26, -.04), head=.1), w_), t, -1, wn=word, big=1.45)
    p = blend(LYING, P(KNEE, lean=.5, n=(.14, .30)), clamp(u*2)) if u < .5 else blend(P(KNEE, lean=.5, n=(.14, .30)), P(GUARD, lean=.14 + .06*i, head=-.1), clamp(u*2 - 1)); boxer(c, lerp(-330, -170, u), p, t, 1); c.restore()
# ----- what the punches were
def sheet_(c, x, y, s_, rot, k=1., col=None, stamp=0.): c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k); box(c, -62, -80, 124, 160, rgb('#f6f1e6'), 4, INK, 6); [box(c, -44, -14 + 22*i, 88 - 24*(i % 2), 8, (.55, .55, .62, .6), 3) for i in range(4)]; fs = min(50, 104/(len(s_)*.47)); text(c, s_, 0, -34, fs, col or rgb('#d8232f'), font="Anton", sp=1, out=0); stamp > 0 and (c.rotate(-.25), c.scale(1 + .8*(1 - stamp), 1 + .8*(1 - stamp)), box(c, -58, 4, 116, 54, (0, 0, 0, 0), 8, rgb('#1f9d57'), 8), text(c, "PAID", 0, 48, 50, rgb('#1f9d57'), font="Anton", sp=3, out=0)); c.restore()
def skyline(c, t, sky, bld, win, y=0, seed=3, off=0., lit=.5):
    vgrad(c, -3000, y - 1700, 6000, 1700, [(0, rgb(sky[0])), (1, rgb(sky[1]))]); 
    for lay, (cc, h0, h1, par) in enumerate(((bld[0], 500, 900, .25), (bld[1], 300, 620, .55))):
        r = random.Random(seed + lay); x = -2600 - off*par
        while x < 4200:
            w, h_ = r.uniform(170, 330), r.uniform(h0, h1); vis = -1900 < x < 1900; vis and box(c, x, y - h_, w + 3, h_, rgb(cc), 0, INK if lay else None, 7)
            for i in range(int(w//62)):
                for j in range(int(h_//84)): 
                    q = r.random()
                    if vis and q < lit: box(c, x + 24 + 62*i, y - h_ + 30 + 84*j, 30, 40, (*rgb(win)[:3], .85 if lay else .35), 3)
            x += w + r.uniform(0, 30)
def rain(c, t, a=.34, n=120): r = random.Random(8); [ln(c, [(x, y), (x - 30, y + 74)], 3, (.75, .85, 1, a)) for x, y in [((r.uniform(0, 2100) - t*620) % 2100 - 60, (r.uniform(0, 1200) + t*1900) % 1240 - 90) for _ in range(n)]]
def street(c, y=0, col='#2b3048'): vgrad(c, -3000, y, 6000, 1400, [(0, rgb(col)), (1, rgb('#0a0c16'))]); ln(c, [(-3000, y), (3000, y)], 9, INK)
def l_fired(c, t, t0):
    q = t - t0; u = eout(clamp(q/.62)); land = t0 + .42; sx, sy = shk(t, land, 26, 6); view(c, t, lerp(120, -60, ease(q/1.6)) + sx, -300 + sy, lerp(1.10, 1.22, q/1.6)); skyline(c, t, ('#5b6a86', '#a9b4c6'), ('#7f8ca6', '#5d6a86'), '#dfe8f5', 0, 3, 0, .5); street(c, 0, '#6c7288')
    box(c, 330, -1300, 1500, 1300, rgb('#39445f'), 0, INK, 10); [box(c, 760 + 260*i, -1200 + 240*j, 170, 150, rgb('#9db4d6'), 5, INK, 7) for i in range(3) for j in range(4)]; box(c, 400, -470, 250, 470, rgb('#141a2a'), 6, INK, 10); box(c, 360, -580, 330, 84, rgb('#f3ead2'), 8, INK, 8); text(c, "OFFICE", 525, -518, 62, INK, font="Anton", sp=5, out=0); poly(c, [(650, -470), (740, -500), (740, 30), (650, 0)], rgb('#6b7ba0'), True)
    J = man(c, 540, 0, 440, P(PUNCH, n=(.35, -.04), lean=.2), -1, col=rgb('#8fa3c9'), label='BOSS', lab_col=rgb('#cfdcf5'), lsize=42); x = lerp(400, -170, u); rot = lerp(0, -1.35, clamp(q/.42)); me(c, x, -230*math.sin(PI*clamp(q/.42)), P(THROWN, rot=rot, hip=lerp(.6, .13, clamp(q/.42))) if q < .42 else blend(LYING, P(SIT, hip=.13, lean=-.2, n=(-.15, .2), f=(-.18, .2), nf=(.4, 0), ff=(.36, 0), head=.4), ease(seg(q, .6, 1.0))), None, 1, 440, t, label='YOU')
    bx_ = lerp(430, -420, eout(clamp(q/.8))); by = -300*math.sin(PI*clamp(q/.6)); c.save(); c.translate(bx_, by - 40); c.rotate(-2.6*eout(clamp(q/.8))); box(c, -62, -40, 124, 80, rgb('#c08a55'), 5, INK, 7); c.restore(); [(c.save(), c.translate(lerp(430, -560 + 130*i, eout(clamp(q/.8))), -14 - (240 + 60*i)*math.sin(PI*clamp(q/.7))), c.rotate(q*(3 + i)*(1 - clamp(q/.8))), box(c, -18, -16, 36, 32, cc, 6, INK, 6), c.restore()) for i, cc in enumerate((rgb('#6fd39a'), rgb('#ffcf5c'), rgb('#4fb4ff')))]
    py = K(t, [(t0, -620.), (t0 + 1.35, -60.)]); sheet_(c, -470 + 60*math.sin(q*4), py, "FIRED", .5*math.sin(q*4 + 1), 1.35); dust(c, -170, 0, t, land, 12, 2); c.restore(); gloom(c, .10)
def table(c): box(c, -420, -200, 840, 34, rgb('#8a5a3c'), 8, INK, 9); [box(c, x, -168, 34, 168, rgb('#6e452d'), 4, INK, 8) for x in (-360, 326)]
def kitchen(c, on): W0 = mixc(rgb('#1b2036'), rgb('#7d6a58'), on); vgrad(c, -1600, -1400, 3200, 1400, [(0, mixc(W0, (0, 0, 0, 1), .25)), (1, W0)]); box(c, -900, -760, 330, 380, mixc(rgb('#0c1430'), rgb('#243a6e'), .6), 8, INK, 12); ln(c, [(-735, -760), (-735, -380)], 9, INK); box(c, 620, -700, 320, 700, mixc(rgb('#2c3450'), rgb('#c9d3e2'), on*.8), 14, INK, 10); ln(c, [(620, -430), (940, -430)], 8, INK); box(c, -1600, 0, 3200, 900, mixc(rgb('#10131f'), rgb('#4a3a34'), on), 0, INK, 9); ln(c, [(0, -1400), (0, -860)], 8, INK); poly(c, [(-90, -790), (90, -790), (46, -870), (-46, -870)], rgb('#d8483f'), True); on > .05 and (circ(c, 0, -782, 26, (1, .95, .75, on)), cone(c, 0, -780, 20, 80, 560, WARM, .34*on))
BL = ['RENT', 'LOAN', 'BILL', 'FINAL', 'DUE', 'RENT', 'TAX', 'BILL', 'LOAN', 'DUE', 'FINAL', 'BILL', 'RENT', 'LOAN']
def l_debt(c, t, t0):
    q = t - t0; off = t0 + 1.18; on = 1. if t < off - .22 else (.3 if int(t*30) % 2 else .9) if t < off else 0.; view(c, t, 0, -330, lerp(1.38, 1.62, ease(q/1.6))); kitchen(c, on); shadow(c, -30, 0, 440, .4); me(c, -10, 0, P(hip=.245, lean=.32 + .22*ease(q/1.2), n=(.10, -.10), f=(.02, -.12), nf=(.16, 0), ff=(.06, 0), head=.55), None, 1, 440, t, label='YOU', sh=False); table(c)
    for i, s_ in enumerate(BL):
        r = random.Random(i*3 + 2); d = t0 + .02 + .085*i; u = (t - d)/.26
        if u < 0: continue
        x = r.uniform(225, 365)*(1 if i % 2 else -1) - 10; y = lerp(-1050, -200 - 7*i - 26, ein(clamp(u))); c.save(); c.translate(0, 0); sheet_(c, x, y - 40, s_, r.uniform(-.5, .5) + (1 - clamp(u))*1.2, .98); c.restore()
    c.restore(); on < .1 and gloom(c, .34); on < .1 and shade(c, 420, 430, 600, (.4, .55, 1), .16)
def l_alone(c, t, t0):
    q = t - t0; view(c, t, lerp(140, -20, ease(q/1.6)), -330, lerp(1.10, 1.26, q/1.6)); skyline(c, t, ('#0d1430', '#33406e'), ('#1d2750', '#161d3e'), '#ffd98a', 0, 6, 0, .28); street(c)
    box(c, 260, -1300, 1500, 1300, rgb('#4b3148'), 0, INK, 10); box(c, 360, -500, 270, 500, (1, .82, .52, 1), 4, INK, 12); shade(c, 495, -250, 520, WARM, .45); poly(c, [(360, 0), (630, 0), (330, 230), (-150, 230)], (1, .82, .5, .16)); box(c, 760, -780, 260, 260, (1, .85, .55, .9), 6, INK, 10); shade(c, 420, 40, 300, (1, .8, .5), .2, ry=40)
    xg = lerp(-60, -620, q/1.65); J = girl(c, xg, 0, 420, P(gait(-xg, 420), n=(.06, .34)), None, -1, label='HER', coat=rgb('#b0454f')); hx, hy = J['nh']; box(c, hx - 60, hy - 4, 120, 88, rgb('#7a4a34'), 10, INK, 8); box(c, hx - 18, hy - 18, 36, 18, rgb('#7a4a34'), 6, INK, 6)
    down = ease(seg(q, .9, 1.35)); me(c, 440 - 60*ease(q/.6), 0, blend(P(HAND, n=(.33, .0)), P(UP, lean=.22, head=.6), down), None, -1, 440, t, label='YOU'); c.restore(); rain(c, t); gloom(c, .05)
def l_loss(c, t, t0, D=2.35):
    q = t - t0; view(c, t, lerp(-90, 30, ease(q/D)), lerp(-270, -230, q/D), lerp(1.05, 1.55, ease(q/D))); vgrad(c, -2600, -1700, 5200, 1700, [(0, rgb('#20283c')), (.7, rgb('#56647f')), (1, rgb('#8b97ab'))]); r = random.Random(2)
    for i in range(13): x = -1700 + 280*i + r.uniform(-50, 50); h_ = r.uniform(300, 520); poly(c, [(x - 100, 10), (x + 100, 10), (x, -h_)], rgb('#36435a')); 
    c.move_to(-2600, 60); c.curve_to(-900, -60, 900, -60, 2600, 60); c.line_to(2600, 1400); c.line_to(-2600, 1400); c.close_path(); c.set_source_rgba(*rgb('#2e4038')); c.fill_preserve(); c.set_source_rgba(*INK); c.set_line_width(9); c.stroke()
    for x, s_ in ((-760, .7), (720, .75), (1000, .6)): c.save(); c.translate(x, -8); c.scale(s_, s_); rr(c, -80, -230, 160, 250, 70); c.set_source_rgba(*rgb('#6e7a8e')); c.fill_preserve(); c.set_source_rgba(*INK); c.set_line_width(9); c.stroke(); c.restore()
    rr(c, 120, -330, 250, 350, 110); c.set_source_rgba(*rgb('#aeb9ca')); c.fill_preserve(); c.set_source_rgba(*INK); c.set_line_width(11); c.stroke(); text(c, "DAD", 245, -150, 104, rgb('#2a3142'), font="Anton", sp=6, out=0); [circ(c, 200 + 28*i, -6 - 10*(i % 2), 17, cc) for i, cc in enumerate((rgb('#ffcf5c'), W1, rgb('#ff9ab0'), W1))]
    k = ease(seg(q, .5, 1.3)); me(c, -70, -8, blend(P(UP, lean=.16, head=.6), P(KNEEL, lean=.50, n=(.33, .02), head=.55), k), None, 1, 450, t, label='YOU'); c.restore(); rain(c, t, .40, 150); gloom(c, .12)
JAB = [(23.6, 'FAILED'), (24.4, 'TOO LATE'), (25.2, 'NO ONE'), (26., 'BROKE')]
def s_combo(c, t):                                           # 18.6 one after another
    j = max([-1] + [i for i, (k, _) in enumerate(JAB) if t >= b(k)]); nx = min(j + 1, 3); last = t >= b(26.4); q = t - (b(JAB[j][0]) if j >= 0 else b(23)); sx, sy = shks(t, [(b(k), 34, 8) for k, _ in JAB]); view(c, t, -110 + sx, -390 + sy, lerp(1.22, 1.42, seg(t, b(23), b(27))), .02*math.sin(j*2.)); arena(c, t, .30, (.45,)*5, 'ROUND 1', 0.); X = -190 - 26*(j + 1); xl = 250 - 26*(j + 1)
    LP = P(hip=.38, lean=.72, n=(0, 0), f=(-.10, -.02), nf=(.24, 0), ff=(-.30, 0), head=-.35); re = math.exp(-9*max(0, q)) if j >= 0 else 0; pre = ein(seg(t, b(JAB[nx][0]) - .16, b(JAB[nx][0]))) if not last else 0; ext = max(re, pre); lp = blend(P(GUARD, lean=.35, n=(.02, .02)), aim(LP, 1000, 430, -335), ext)
    if last: lp = blend(P(GUARD, lean=.35), P(COIL, lean=.7, n=(-.05, .30), hip=.30), ein(seg(t, b(26.4), b(26.85)))); 
    word = 'GIVE UP' if last else JAB[j if re > pre else nx][1]; p = blend(P(FOLD, lean=.35, head=.4, n=(.12, .02), f=(.06, .02)), OUCH, re); life_(c, xl, lp, t, -1, wn=word, big=1.5); boxer(c, X, p, t, 1); j >= 0 and hit(c, X + 30, -335, t, b(JAB[j][0]), seed=j, R=260); c.restore(); j >= 0 and flash(c, t, b(JAB[j][0]), .35, .06)
UP_ = 27
def s_fly(c, t):                                             # 20.2 the one that ends it
    q = t - b(UP_); sx, sy = shk(t, b(UP_), 60, 4); u = q/(3*BT); x = lerp(-250, -300, u); y = -1150*math.sin(PI*min(1, .10 + .90*u)); y = min(y, 0); view(c, t, -160 + sx, lerp(-420, -820, math.sin(PI*clamp(u))) + sy, lerp(1.25, .98, ease(clamp(u*2))), .05*math.sin(u*3)); arena(c, t, .30, (.45,)*5, 'ROUND 1', 0.); LU = P(hip=.46, lean=.05, n=(.12, -.34), f=(-.12, .10), nf=(.16, 0), ff=(-.2, 0), head=-.35); life_(c, 130, blend(LU, LUP, seg(q, .7, 1.2)), t, -1, wn='GIVE UP', big=1.5); hit(c, -190, -360, t, b(UP_), R=460); boxer(c, x, P(THROWN, rot=-1.2 - 3.6*u, hip=.55), t, 1, y=y + 120, sh=False, label='YOU' if u > .9 else None); c.restore(); flash(c, t, b(UP_), .6, .10)
SL = b(30); OFF = [31, 32, 33, 34]; ORD = [4, 0, 3, 1]
def s_down(c, t):                                            # 21.6 the seats empty, the lamps go out
    L = [1.]*5; [L.__setitem__(i, 0.) for i, k in zip(ORD, OFF) if t >= b(k)]; L = [x*.8 for x in L]; q = t - SL; sx, sy = shks(t, [(SL, 60, 5)] + [(b(k), 8, 9) for k in OFF]); view(c, t, lerp(-160, -20, ease(q/2)) + sx, lerp(-250, -450, ease(q/2)) + sy, lerp(1.6, .90, ease(q/2))); arena(c, t, .30, L, 'ROUND 1', 0, leave=SL + .1); life_(c, 330, LUP, t, -1); boxer(c, -260, LYING, t, -1, y=-6 - 40*math.sin(PI*clamp(q/.2))*(q < .2)); [dust(c, -400 + 90*i, 0, t, SL, 9, i, (.8, .85, 1, 1), 120, .6) for i in range(4)]; c.restore(); flash(c, t, SL, .4, .08)
def s_count(c, t):                                           # 23.4 four, five, six
    n, tb = cnt(t, 34, 4); q = t - tb; sx, sy = shk(t, tb, 14, 7); cx, cy, z = [(20, -455, .80), (-150, -330, 1.10), (-280, -230, 1.5)][min(2, n - 4)]; view(c, t, cx + sx, cy + sy, z + .06*q); arena(c, t, 0, ONE, str(min(6, n))); shade(c, 0, -30, 620, (1, .95, .8), .16, ry=80); life_(c, 330, P(LUP, lean=-.06 + .03*math.sin(t*3)), t, -1); ref(c, 40, t, tb, -1); boxer(c, -260, LYING, t, -1, y=-6); n == 6 and bd(c, -640, -510, '6', k=.62); c.restore()
# ================= SILENCE : WHO IS STILL THERE
def seats(c, t):
    vgrad(c, -1800, -1500, 3600, 2400, [(0, rgb('#06070e')), (1, rgb('#141829'))])
    for row in (2, 1, 0):
        for i in range(-7, 8): x = 250*i + 125*(row % 2); y = 60 - 210*row; s_ = 1 - .13*row; box(c, x*s_ - 92*s_, y - 250*s_, 184*s_, 270*s_, mixc(rgb('#0b0c15'), rgb('#7c2b3b'), .62 - .2*row), 30, INK, 9); box(c, x*s_ - 100*s_, y - 40*s_, 200*s_, 70*s_, mixc(rgb('#0b0c15'), rgb('#96384a'), .62 - .2*row), 20, INK, 8)
def s_quiet(c, t):                                           # 26.3
    if t < b(42.6):                                          # seven
        q = t - b(40); view(c, t, lerp(-430, -470, ease(q/1.3)), -120, lerp(2.2, 2.65, ease(q/1.3))); arena(c, t, 0, (0, 0, .7, 0, 0)); boxer(c, -260, P(LYING, head=-.05 - .25*ease(seg(t, b(41.4), b(42.4)))), t, -1, y=-6); t >= b(41) and bd(c, -330, -238, '7', k=.34*back(clamp((t - b(41))/.12)) if t < b(41) + .12 else .34); c.restore(); gloom(c, .16)
    elif t < b(45.4):                                        # one seat is not empty
        q = t - b(42.6); view(c, t, 0, lerp(-190, -230, ease(q/1.3)), lerp(1.0, 1.75, ease(q/1.3))); seats(c, t); cone(c, 0, -1100, 60, 40, 330, WARM, .55); shade(c, 0, -160, 480, WARM, .30); st = ease(seg(t, b(43.5), b(44.2))); kid(c, 0, 20 - 40*st, blend(P(SIT, hip=.22, n=(.12, .10), f=(.08, .12)), P(GUARD, lean=.05, hip=.46, n=(.16, -.08), f=(.08, -.12)), st), t, 1, 330, label='YOU, AGE 8'); dot(c, t, -400, 400, -700, 0, 40, (1, .93, .7), .5); c.restore()
    elif t < b(50):                                          # the first time somebody pulled him up
        q = t - b(45.4); view(c, t, lerp(-30, 20, q/2.1), -290, lerp(1.22, 1.52, ease(q/2.1))); vgrad(c, -1700, -1500, 3400, 1500, [(0, rgb('#8a4f34')), (1, rgb('#e0a266'))]); [box(c, x, -1500, 8, 1500, (0, 0, 0, .05)) for x in range(-1600, 1700, 150)]; box(c, 380, -760, 330, 330, rgb('#ffe9b8'), 8, INK, 12); shade(c, 545, -590, 700, (1, .92, .65), .5); poly(c, [(380, -430), (710, -430), (200, 20), (-330, 20)], (1, .93, .65, .20)); box(c, -1700, 0, 3400, 900, rgb('#a5673f'), 0, INK, 10)
        box(c, -640, -640, 230, 270, rgb('#fbf5e6'), 4, INK, 7); dr = P(CHEER); man(c, -525, -400, 170, dr, 1, col=rgb('#ffcf5c'), lw=.05, outline=True); text(c, "CHAMP", -525, -580, 46, rgb('#d8483f'), font="Gochi Hand", sp=1, out=0); box(c, -1000, -190, 300, 190, rgb('#7d9ad0'), 12, INK, 9)
        p1, p2, fall, h2 = b(46.1), b(46.8), b(47.4), b(48.5); hitk = max(math.exp(-10*max(0, t - x))*(t >= x) for x in (p1, p2)); fl = ein(seg(t, fall, fall + .25)); g = ease(seg(t, h2 - .3, h2)); up = ease(seg(t, h2 + .1, h2 + .55))
        kp = blend(GUARD, P(PUNCH, n=(.35, -.12)), max(hitk, ein(seg(t, p1 - .1, p1))*(t < p1), ein(seg(t, p2 - .1, p2))*(t < p2))); kp = blend(kp, P(SIT, hip=.10, lean=-.25, n=(-.15, .16), f=(-.16, .16), nf=(.36, 0), ff=(.30, 0), head=.5), fl); kp = blend(kp, P(SIT, hip=.10, lean=-.1, n=(.30, -.12), f=(-.12, .18), nf=(.36, 0), ff=(.30, 0), head=-.3), g); kp = blend(kp, P(UP, n=(.30, -.10), head=-.3), up); kx = -110 - 60*fl + 60*up
        dp = blend(P(KNEE, lean=.05, n=(.30, -.02), f=(.27, .10), head=.1), P(KNEE, lean=.42, n=(.33, .12), f=(-.06, .26), head=.25), g); dp = blend(dp, P(KNEE, lean=.20, n=(.33, .02), f=(-.06, .26), head=.2), up); shadow(c, 170, 0, 470, .3); JD = man(c, 170, 0, 480, alive(dp, t, 2.), -1, col=rgb('#9fd0a8'), label='DAD', lab_col=rgb('#d6f5dc'), lsize=44)
        if t < fall + .1: [(c.save(), c.translate(*JD[k]), box(c, -20, -44, 40, 88, rgb('#d8483f'), 14, INK, 7), c.restore()) for k in ('fh', 'nh')]
        kid(c, kx, 0, kp, t, 1, 300); [burst(c, -10, -200, t, x, W1, 110, 10, 1, .25) for x in (p1, p2)]; dust(c, -170, 0, t, fall + .22, 8, 2); dot(c, t, -700, 700, -800, 0, 50, (1, .95, .75), .6); c.restore(); shade(c, 960, 540, 1300, (1, .75, .4), .10); q2 = 1 - clamp(q/.16); q2 > 0 and (c.set_source_rgba(1, .95, .82, .8*q2), c.paint())
    elif t < b(52):                                          # eight: the same hand
        q = t - b(50); g = ease(clamp(q/.55)); view(c, t, lerp(-560, -620, ease(q/1.)), -70, lerp(1.6, 2.1, ease(q/1.))); arena(c, t, 0, (.35, 0, .5, 0, 0)); shade(c, -760, 0, 420, WARM, .42); life_(c, 380, LUP, t, 1); kx = lerp(-1180, -985, g); boxer(c, -330, P(LYING, n=(.34, -.04), head=-.35), t, -1, y=-6); box(c, -870, 30, 60, 190, rgb('#16203f'), 0); kid(c, kx, 196, P(gait(kx, 300, True), n=(.10, -.1)) if g < .95 else P(UP, lean=.35, n=(.35, -.12), f=(.10, .06), head=-.1), t, 1, 330, label='YOU, AGE 8', gl=False); bd(c, -520, -262, '8', k=.42); c.restore()
    else:                                                    # nine: he takes it
        q = t - b(52); g = back(clamp((t - b(52.5))/.16)) if t > b(52.5) else 0; sx, sy = shk(t, b(52.5), 26, 6); vgrad(c, 0, 0, W, H, [(0, rgb('#05060d')), (1, rgb('#1a2140'))]); shade(c, 960, 480, 1000, WARM, .45); bd(c, 960, 210, '9', k=1.0); poly(c, [(0, 800), (W, 760), (W, H), (0, H)], rgb('#a9b4d2'), True); c.save(); c.translate(960 + sx, 640 + sy); c.scale(1 + .10*q, 1 + .10*q)
        dx = lerp(150, 0, ease(clamp(q/.22))); ln(c, [(1000 + dx, 330), (150 + dx, 40)], 176, INK); ln(c, [(1000 + dx, 330), (150 + dx, 40)], 146, WHITE); mitt(c, 110 + dx, 10, 150, RED_, '', -1, .1); ln(c, [(-1000 - dx, 260), (-150 - dx, -10)], 92, INK); ln(c, [(-1000 - dx, 260), (-150 - dx, -10)], 70, BOYC); glove(c, -110 - dx + 40*(g > 0), -20, .25, 2.7, [.05]*4 if g <= 0 else [.8]*4, BOYC); burst(c, -20, -20, t, b(52.5), (1, .95, .7, 1), 420, 20, 1, .4); c.restore()
D2 = b(54)
def s_rise(c, t):                                            # 32.8 up
    e = t - D2; on = [1. if t >= D2 + .10*i else (.7 if i == 2 else 0.) for i in (4, 3, 0, 1, 2)]; on = [on[2], on[3], on[4], on[1], on[0]]; G = b(57); go = ein(seg(t, G - .16, G)); q3 = t - G; sx, sy = shks(t, [(D2, 34, 6), (G, 44, 7)]); u = ease(clamp(e/.38)); slide = 210*eout(clamp(q3/.5)) if q3 > 0 else 0; view(c, t, lerp(-330, -60, ease(clamp(e/1.2))) - .5*slide + sx, K(t, [(D2, -200.), (b(55.6), -470.), (b(56.6), -450.), (b(57.6), -340.)]) + sy, K(t, [(D2, 2.0), (b(55.5), .88), (b(56.5), .93), (b(58), 1.32)]))
    arena(c, t, 0, on, '9', 0., warm=1.); tr = seg(t, b(55), b(55.4)); LP = P(hip=.38, lean=.72, n=(0, 0), f=(-.15, .05), nf=(.24, 0), ff=(-.30, 0), head=-.35); lp = blend(LUP, P(GUARD, lean=-.35, n=(-.26, -.04), head=.1), ease(seg(t, b(55.2), b(56.4)))); lp = blend(lp, aim(LP, 1000, 430 + slide*.35, -335), go); life_(c, 270, lp, t, 1 if tr < .5 else -1, wn='GIVE UP' if tr > .5 else '', big=1.5)
    p = blend(P(KNEE, lean=.45, n=(.16, .28), head=.3), P(GUARD, lean=.0, hip=.47, n=(.10, .24), f=(-.08, .26), head=-.2), u); p = blend(p, P(GUARD, lean=.20, head=-.1), ease(seg(t, b(55.6), b(56.4)))); 
    if q3 > 0: p = blend(P(GUARD, hip=.36, lean=-.18, n=(.12, -.09), f=(.09, -.12), nf=(.24, 0), ff=(-.22, 0), head=-.15), P(GUARD, lean=.24, head=-.2), ease(seg(q3, .15, .42)))
    boxer(c, -170 - slide, p, t, 1); burst(c, -170, -230, t, D2, (1, .92, .65, 1), 620, 26, 2, .45); hit(c, -150, -335, t, G, R=380); q3 > 0 and [dust(c, -190 - 60*i, 0, t, G + .05*i, 8, i, (.85, .9, 1, 1), 90, .6) for i in range(4)]; kid(c, -985, 196, P(CHEER, n=(.1, -.33 + .05*math.sin(t*14))), t, 1, 330, label=None, gl=False); c.restore(); flash(c, t, D2, .5, .10); side(c, WARM, .14, False, 900)
# ================= THE WORK
HL = lambda t: K(t, [(b(61), 1000.), (b(61.4), 930.), (b(65), 930.), (b(65.4), 860.), (b(69), 860.), (b(69.4), 800.), (b(73.2), 800.), (b(73.6), 740.), (b(77), 740.), (b(77.4), 690.), (b(78), 690.), (b(86), 600.)])
def g_run(c, t, t0):
    q = t - t0; X = 900*q; view(c, t, X + 60, -300, 1.18); c.save(); c.translate(X, 0); skyline(c, t, ('#070b1c', '#25305c'), ('#141c3c', '#0e1430'), '#ffd98a', 0, 9, X, .05); street(c, 0, '#262c44'); c.restore()
    for i in range(-2, 5): x = 620*i; ln(c, [(x, 0), (x, -640)], 20, INK); ln(c, [(x, 0), (x, -640)], 10, rgb('#4a536e')); box(c, x - 60, -668, 150, 30, rgb('#ffe6a8'), 8, INK, 7); cone(c, x + 20, -640, 10, 60, 280, WARM, .30); shade(c, x + 20, 30, 260, WARM, .3, ry=36)
    box(c, 640, -520, 300, 170, rgb('#12141f'), 14, INK, 11); text(c, "5:00", 790, -392, 120, rgb('#ff5038'), font="Anton", sp=6, out=0); me(c, X, 0, gait(X, 450, True), None, 1, 450, t, label='YOU'); [circ(c, X - 60 - 40*i, -20 - 30*abs(math.sin(t*11 + i)), 7, (.8, .9, 1, .7)) for i in range(5)]; c.restore(); rain(c, t, .42, 150)
def g_learn(c, t, t0):
    q = t - t0; dn = ease(seg(q, .2, 1.4)); view(c, t, 10, -330, lerp(1.25, 1.42, q/1.4)); vgrad(c, -1600, -1400, 3200, 1400, [(0, rgb('#161c34')), (1, mixc(rgb('#2a3358'), rgb('#6b5a63'), dn))]); box(c, -760, -790, 400, 430, mixc(rgb('#0a1230'), rgb('#ffb27a'), dn), 8, INK, 13); ln(c, [(-560, -790), (-560, -360)], 9, INK); circ(c, -640, lerp(-700, -420, dn), 34, (.95, .97, 1, 1 - dn)); shade(c, -560, -420, 330, (1, .75, .45), .5*dn); box(c, -1600, 0, 3200, 900, rgb('#1d1a2a'), 0, INK, 9)
    box(c, 420, -760, 330, 260, rgb('#f3ead2'), 6, INK, 9); [box(c, 446 + 58*(i % 5), -726 + 66*(i//5), 44, 50, rgb('#ffffff'), 3, (.3, .3, .4, 1), 3) for i in range(15)]; [ln(c, [(450 + 58*(i % 5), -722 + 66*(i//5)), (486 + 58*(i % 5), -682 + 66*(i//5))], 6, RED) for i in range(int(4 + 11*clamp(q/1.35)))]
    nod = math.sin(PI*clamp((q - .35)/.45))*(.35 < q < .80); shadow(c, -30, 0, 440, .3); me(c, -40, 0, P(hip=.245, lean=.30 + .40*nod, n=(.26, .06 + .02*math.sin(t*30)*(nod < .1)), f=(.20, .08), nf=(.16, 0), ff=(.06, 0), head=.40 + .5*nod), None, 1, 440, t, label='YOU', sh=False); table(c); [box(c, 190 + 6*((-1)**i), -200 - 34*(i + 1), 170, 34, cc, 5, INK, 7) for i, cc in enumerate((rgb('#4fb4ff'), rgb('#ff7a59'), rgb('#6fd39a'), rgb('#c792ff'), rgb('#ffcf5c'), rgb('#ff9ab0'))[:2 + int(q*3.2)])]; poly(c, [(60, -208), (170, -208), (164, -222), (115, -214), (66, -222)], W1, True)
    ln(c, [(-300, -200), (-330, -400), (-220, -470)], 14, INK); poly(c, [(-260, -500), (-180, -452), (-160, -400), (-290, -440)], GOLD, True); cone(c, -200, -430, -200, 40, 230, WARM, .5, 90); shade(c, -60, -230, 420, WARM, .30); c.restore()
def g_work(c, t, t0):
    q = t - t0; X = -420 + 420*q; sl = -.16; Y = lambda x: (x + 700)*sl if x > -700 else 0; view(c, t, X + 130, -300 + Y(X), 1.18); vgrad(c, -3000, -2200, 6000, 2200, [(0, rgb('#e0763f')), (.6, rgb('#ffb868')), (1, rgb('#ffe3ab'))]); shade(c, 500, -500, 900, (1, .95, .75), .7); circ(c, 500, -470, 120, (1, .98, .85, 1)); [box(c, 220*i - 1600, -320 - 160*((i*7) % 4), 200, 1000, rgb('#c97d5a'), 0, None) for i in range(16)]; [box(c, 220*i - 1600 + 34 + 56*m, -320 - 160*((i*7) % 4) + 40 + 80*n_, 26, 38, (1, .86, .60, .55), 2) for i in range(16) for m in range(3) for n_ in range(3 + 2*((i*7) % 4)) if (i*5 + m*3 + n_*7) % 4]; vgrad(c, -3000, 0, 6000, 1200, [(0, rgb('#a56a42')), (1, rgb('#4f3122'))])
    [(ln(c, [(x, Y(x) + 12), (x, 700)], 26, INK), ln(c, [(x, Y(x) + 12), (x, 700)], 15, rgb('#6b7690'))) for x in range(-500, 1500, 260)]; poly(c, [(-760, 6), (1500, Y(1500)), (1500, Y(1500) + 34), (-760, 40)], rgb('#c78f56'), True); J = me(c, X, Y(X), P(gait(X, 450), lean=.42, n=(.24, -.02), f=(.20, .04), hip=.42), None, 1, 450, t, label=None); hx, hy = J['nh']
    [box(c, hx - 20 + 78*i, hy + 14 - 42*j, 76, 40, rgb('#c8553d') if (i + j) % 2 else rgb('#b34632'), 4, INK, 6) for i in range(2) for j in range(6)]; text(c, 'YOU', J['head'][0] - 40, J['head'][1] - 70, 44, W1, sp=3); [circ(c, J['head'][0] - 40 - 60*u, J['head'][1] - 30 + 120*u*u - 40*u, 8, (.8, .92, 1, 1 - u)) for i in range(3) for u in ((t*1.7 + i/3.) % 1.,)]; c.restore()
def g_paid(c, t, t0):
    q = t - t0; ST = [t0 + .10 + .17*i for i in range(6)]; k = sum(t >= x for x in ST); sx, sy = shks(t, [(x, 10, 9) for x in ST]); on = 0. if t < t0 + .0 else 1.; view(c, t, sx, -330 + sy, lerp(1.35, 1.55, q/1.4)); kitchen(c, on); shadow(c, -30, 0, 440, .3); a = max([0] + [math.exp(-11*(t - x)) for x in ST if t >= x]); me(c, -40, 0, P(hip=.245, lean=.16, n=(.22, -.16 + .22*a), f=(.10, .10), nf=(.16, 0), ff=(.06, 0), head=.15), None, 1, 440, t, label='YOU', sh=False); table(c)
    for i in range(6): x = (-385, -270, -155, 150, 265, 380)[i]; sheet_(c, x, -262 - 6*(i % 2), BL[i], (-.12, .08, -.05, .1, -.08, .06)[i], .84, stamp=clamp((t - ST[i])/.08) if t >= ST[i] else 0.)
    c.restore()
def yourhit(c, t, k, word, i):
    """his punch: LIFE feels it, and is a little smaller"""
    q = t - b(k); h = HL(t); sx, sy = shk(t, b(k), 40, 7); X = K(t, [(b(k) - .5, -330.), (b(k), -70., ein), (b(k) + .5, -110.)]); view(c, t, 60 + sx, -.40*h - 20 + sy, 1.12 + (1000 - h)*.0007 + .14*math.exp(-7*max(0, q))*(q >= 0)); arena(c, t, .0 + .10*i, (1,)*5, 'ROUND 1', .5, warm=1.); re = clamp(q/.07) if q >= 0 else 0; lx = 230 + 80*eout(clamp(q/.4))*(q > 0); ty = -.50*h
    life_(c, lx, blend(P(GUARD, lean=.18), P(FOLD, lean=.75), re), t, -1, h=h); jump = clamp(-ty - 300, 0, 260); y = -jump*(math.sin(PI*clamp((q + .42)/.8)) if q > -.42 else 0); p = blend(P(COIL, n=(-.2, .02), hip=.36), P(PUNCH, lean=.5, n=(.36, -.03)), ein(seg(t, b(k) - .12, b(k)))); boxer(c, X, p, t, 1, y=y, wn=word, big=2.3); hit(c, X + 210, ty, t, b(k), (1, .92, .6, 1), 400, i); debris(c, X + 220, ty, t, b(k), 14, i, LIFEC, 800, 22, 0, 1., .8); c.restore(); q >= 0 and spd(c, t, .2*math.exp(-6*q)); flash(c, t, b(k), .35, .07)
def s_again(c, t):                                           # 40.3 life hits back. this time he needs one second
    k = 70.8; q = t - b(k); h = HL(t); up = b(72.2); X = K(t, [(b(70), -110.), (b(k), -130.), (b(71.4), -380., eout), (b(72.8), -300.), (b(73.2), -70., ein), (b(74), -100.)]); q2 = t - b(73.2); sx, sy = shks(t, [(b(k), 50, 6), (b(71.4), 26, 7), (b(73.2), 44, 7)]); view(c, t, K(t, [(b(70), 30.), (b(71.4), -200.), (b(72.4), -180.), (b(73.2), 40.)]) + sx, -340 + sy, K(t, [(b(70), 1.15), (b(71.4), 1.45), (b(72.4), 1.5), (b(73.2), 1.2)])); arena(c, t, .3, (1,)*5, 'ROUND 1', .3, warm=1.)
    LP = P(hip=.38, lean=.62, n=(0, 0), f=(-.15, .05), nf=(.24, 0), ff=(-.30, 0), head=-.3); lp = blend(P(GUARD, lean=-.35, n=(-.26, -.04)), aim(LP, h, 380 + 100*eout(clamp(q/.3)), -335), ein(seg(t, b(k) - .13, b(k)))) if t < b(71.6) else GUARD; lp = blend(lp, P(FOLD, lean=.75), clamp(q2/.07)) if q2 >= 0 else lp; life_(c, 230 + 80*eout(clamp(q2/.4))*(q2 > 0), lp, t, -1, h=h, wn='AGAIN?' if t < b(72) else '', big=1.6)
    if q < 0: p, y = GUARD, 0
    elif t < b(71.4): p, y = P(THROWN, rot=-1.3, hip=.5), -120*math.sin(PI*clamp(q/.28))
    elif t < up: p, y = blend(LYING, P(KNEE, lean=.4), ease(seg(t, b(71.7), up))), 0
    elif q2 < -.15: p, y = blend(P(KNEE, lean=.4), P(COIL, n=(-.2, .02), hip=.36), ease(seg(t, up, up + .3))), 0
    else: p, y = blend(P(COIL, n=(-.2, .02), hip=.36), P(PUNCH, lean=.5, n=(.36, -.03)), ein(seg(t, b(73.2) - .12, b(73.2)))), -60*math.sin(PI*clamp((q2 + .3)/.6))
    boxer(c, X, p, t, 1, y=y, wn='AGAIN' if t > b(72) else '', big=2.3 if t > b(72) else 1.); hit(c, -110, -335, t, b(k)); hit(c, 140, -360, t, b(73.2), (1, .92, .6, 1), 400, 3); debris(c, 150, -360, t, b(73.2), 14, 5, LIFEC, 800, 22, 0, 1., .8); b(71.4) <= t < b(72.4) and bd(c, -200, -570, '1', k=.55); c.restore(); flash(c, t, b(k), .4, .07); flash(c, t, b(73.2), .35, .07)
FW = ['FIRED', 'DEBT', 'ALONE', 'LOSS', 'FAILED', 'TOO LATE', 'NO ONE', 'BROKE']
def s_flurry(c, t):                                          # 44.1 every word, one punch
    i = min(7, int((t - b(78))/BT + 1e-6)); q = t - b(78 + i); h = HL(t); X = -90 + 24*(t - b(78)); sx, sy = shks(t, [(b(78 + n), 24, 9) for n in range(8)]); r_ = .025*(1 if i % 2 else -1)*math.exp(-5*q); view(c, t, X + 130 + sx, -.42*h - 60 + sy, lerp(1.25, 1.5, seg(t, b(78), b(86))), r_); arena(c, t, .3 + .5*seg(t, b(78), b(86)), (1,)*5, 'ROUND 1', .4 + .6*seg(t, b(80), b(86)), warm=1.); a = math.exp(-7*q); nx = ein(seg(q, BT - .11, BT)); e = max(a, nx); hi = i % 2; ty = -.62*h if hi else -.46*h; lx = X + 290
    life_(c, lx + 20*a, blend(P(GUARD, lean=.1, n=(.10, -.08)), P(OUCH, lean=-.35) if hi else P(FOLD, lean=.6), a), t, -1, h=h); p = blend(P(GUARD, lean=.25, n=(.05, .02)), aim(P(PUNCH, lean=.42), Hy, 190, max(ty, -400)), e); y = -90*a if hi else 0; boxer(c, X, p, t, 1, y=y, big=1.5); hit(c, X + 205, max(ty, -400) + y, t, b(78 + i), (1, .92, .6, 1), 300, i); u = q/.42
    for n in (i - 1, i):
        if n < 0: continue
        v = t - b(78 + n); s_ = 1. if n % 2 else -1.; px, py = X + 260 + 520*v, -.62*h - 700*v + 900*v*v; al = clamp(1 - (v - .5)/.3)
        if al > 0: c.save(); c.push_group(); slab(c, px, py, FW[n], 5*v*s_, 1.15); c.pop_group_to_source(); c.paint_with_alpha(al); c.restore()
    c.restore(); flash(c, t, b(78 + i), .16, .05); spd(c, t, .10)
UK = 90
def s_last(c, t):                                            # 47.8 the biggest one he has left - and it misses
    k = 88; q = t - b(k); Q = t - b(UK); h = 600 if t < b(86.4) else lerp(600, 900, ease(seg(t, b(86.2), b(87)))); X = -100; sx, sy = shks(t, [(b(UK), 70, 4)]); fl = clamp(Q/(4*BT)); view(c, t, 40 + sx + 160*ease(clamp(Q/1.2))*(Q > 0), -380 + sy - 160*math.sin(PI*fl)*(Q > 0), K(t, [(b(86), 1.2), (b(88), 1.05), (b(89.8), 1.4), (b(90.25), .86), (b(92), .80), (b(94), 1.0)])); arena(c, t, .85, (1,)*5, 'ROUND 1', .6 + .4*(Q > 0), warm=1.)
    LP = P(hip=.38, lean=.72, n=(0, 0), f=(-.15, .05), nf=(.24, 0), ff=(-.30, 0), head=-.35); w_ = ease(seg(t, b(86.6), b(87.7)))
    if Q < 0: lp = blend(blend(GUARD, P(GUARD, lean=-.38, n=(-.28, -.06)), w_), aim(LP, h, 440, -350), ein(seg(t, b(k) - .15, b(k)))); lp = blend(lp, aim(LP, h, 500, -260), ease(seg(q, 0, .6))) if q > 0 else lp; life_(c, 290, lp, t, -1, h=h, wn='GIVE UP', big=1.7)
    else:
        ly = -340*math.sin(PI*clamp(Q/1.5)); down = Q > 1.5; life_(c, 290 + 330*eout(clamp(Q/1.5)), P(THROWN, rot=-1.25*ease(clamp(Q/1.1)), hip=lerp(.55, .14, clamp(Q/1.5))) if not down else P(LYING, n=(.30, -.05)), t, -1 if not down else -1, y=ly, h=h, sh=down)
    p = GUARD if t < b(87.6) else blend(GUARD, DUCK, ease(seg(t, b(87.6), b(87.95)))) if t < b(88.8) else blend(DUCK, COIL, ease(seg(t, b(88.8), b(89.5)))) if t < b(89.75) else blend(COIL, UPPER, ein(seg(t, b(89.75), b(90)))); p = blend(p, P(UP, lean=.06, n=(.08, .30), f=(-.06, .30), hip=.46, head=.15), ease(seg(Q, .8, 1.4))) if Q > .8 else p
    boxer(c, X + 60*seg(t, b(88.8), b(90)), p, t, 1, y=-70*math.sin(PI*clamp((Q + .1)/.7)) if Q > -.1 else 0, wn='', big=1.8 if t > b(88.6) and Q < .8 else 1., ld=-120 if 0 <= Q < .95 else -10); hit(c, 130, -470, t, b(UK), (1, .92, .6, 1), 760, 4); [dust(c, 300 + 90*i, 0, t, b(UK) + 1.5, 12, i, (.9, .85, .8, 1), 160, .7) for i in range(4)]; c.restore(); flash(c, t, b(UK), .6, .12); 0 < q < .3 and spd(c, t, .16)
def s_hand(c, t):                                            # 51.6 he could walk away. he gives him the hand
    q = t - b(94); g = ease(seg(t, b(96), b(97))); up = ease(seg(t, b(97.4), b(99))); view(c, t, lerp(200, 160, up), lerp(-240, -330, up), lerp(1.35, 1.5, ease(q/2.)));  arena(c, t, .9, (1,)*5, '', .3 + .5*up, warm=1.); X = K(t, [(b(94), -160.), (b(96), 60., lin), (b(99), 50.)]); p = gait(X + 300, Hy) if t < b(96) else blend(P(UP), P(HAND, lean=.36, n=(.34, .12)), g); p = blend(p, P(HAND, lean=.0, n=(.33, .0)), up); h = lerp(620, 520, up); lp = blend(P(SIT, hip=.10, lean=-.15, n=(-.12, .2), f=(-.16, .2), nf=(.38, 0), ff=(.32, 0), head=.4), P(SIT, hip=.10, lean=.0, n=(.30, -.06), f=(-.14, .2), nf=(.36, 0), ff=(.30, 0), head=-.2), g); lp = blend(lp, P(UP, lean=.08, n=(.30, .04), head=.1), up); life_(c, lerp(455, 350, up), lp, t, -1, h=h); boxer(c, X, p, t, 1); burst(c, 225, -170, t, b(97), (1, .93, .7, 1), 200, 14, 2, .4); c.restore()
def conf(c, t, t0): r = random.Random(5); [(c.save(), c.translate(r.uniform(0, W) + 40*math.sin(t*3 + i), (r.uniform(-1100, 0) + (t - t0)*r.uniform(420, 700))), c.rotate(t*r.uniform(-6, 6)), box(c, -9, -5, 18, 10 + 6*math.sin(t*9 + i), CP[i % 8]), c.restore()) for i in range(130)]
def s_win(c, t):                                             # 53.9 the arm goes up; and the two seats that matter
    if t < b(102.6):
        q = t - b(99); u = back(clamp(q/.35)); view(c, t, 0, lerp(-400, -500, eout(q/1.5)), lerp(1.35, .90, eout(q/1.5))); arena(c, t, 1., (1,)*5, 'YOU', 1., warm=1., gold=True); life_(c, 150, P(UP, lean=-.03, n=(.16, -.30) if u > .5 else (.2, .1), f=(-.04, .30), head=-.05), t, -1, h=520, ld=-100); boxer(c, -60, P(UP, hip=.47, lean=-.05, n=(.08, -.36*u + .2*(1 - u)), f=(-.14, .24), head=-.3), t, 1, ld=-90); c.restore(); conf(c, t, b(99)); flash(c, t, b(99), .4, .12)
    else:
        q = t - b(102.6); view(c, t, 0, -270, lerp(1.28, 1.46, q/1.6)); seats(c, t); shade(c, 60, -200, 700, WARM, .50); cone(c, 60, -1100, 60, 60, 460, WARM, .45); man(c, 135, 25, 470, alive(P(CHEER, n=(.10, -.31 + .03*math.sin(t*13)), hip=.44), t, 2.), -1, col=rgb('#bfe8c6'), label='DAD', lab_col=rgb('#e6ffe9'), lsize=44, a=.72, lab_dy=-64); kid(c, -120, 0, P(CHEER, n=(.1, -.33 + .05*math.sin(t*15)), hip=.48), t, 1, 330, label='YOU, AGE 8', ld=-62); dot(c, t, -600, 600, -800, 0, 70, (1, .93, .7), .7); c.restore()
def s_next(c, t):
    if b(107.6) <= t < b(109.6):                             # his gloves: tap, tap
        q = t - b(107.6); gr = ease(clamp(q/.5)); tp = max(math.exp(-9*abs(t - b(x))) for x in (108, 108.5, 109)); sx, sy = shks(t, [(b(x), 10, 9) for x in (108, 108.5, 109)]); view(c, t, lerp(-190, -160, ease(q)) + sx, -300 + sy, lerp(1.75, 2.0, ease(q))); arena(c, t, 1., (1,)*5, '', .9, warm=.6); life_(c, 330, GUARD, t, -1, h=lerp(700, 1000, gr)); boxer(c, -230, P(UP, hip=.45, lean=.06, n=(.16 - .02*tp, -.02), f=(.16 - .07*(1 - tp), -.05 + .09*(1 - tp)), nf=(.13, 0), ff=(-.14, 0), head=-.30), t, 1, big=1.25); burst(c, -140, -330, t, b(108), W1, 120, 10, 1, .2); burst(c, -140, -330, t, b(109), W1, 120, 10, 2, .2); c.restore(); shade(c, 1500, 500, 1100, (0, 0, .03), .55*gr); return                                            # 57.2 the bell. life never stops. neither does he
    q = t - b(106); gr = ease(seg(t, b(106.4), b(108))); ch = seg(t, b(110), b(111.6)); sx, sy = shks(t, [(b(106.1), 12, 5), (b(108), 22, 5), (b(111.6), 30, 5)]); view(c, t, lerp(-40, 0, ch) + sx, K(t, [(b(106.4), -400.), (b(108), -470.), (b(110.4), -470.), (b(111.6), -400.)]) + sy, K(t, [(b(106), 1.12), (b(108), .82), (b(110), .86), (b(112), 1.18)])); arena(c, t, 1., (1,)*5, 'ROUND 2', .8, warm=.6); h = lerp(520, 1000, gr); tap = abs(math.sin(clamp((t - b(108))/(2*BT))*PI*2))*(b(108) < t < b(110)); LP = P(hip=.38, lean=.72, n=(0, 0), f=(-.15, .05), nf=(.24, 0), ff=(-.30, 0), head=-.35)
    go = ein(clamp((t - b(110.6))/BT)); life_(c, lerp(430, 330, go), blend(blend(P(UP), GUARD, gr), aim(LP, h, 380, -345), go), t, -1, h=h, wn='NEXT' if gr > .5 else '', big=1.45); p = blend(blend(P(UP, hip=.46, head=-.1), P(GUARD, head=-.25), ease(seg(t, b(107), b(108)))), P(GUARD, n=(.15, -.02), f=(.15, -.02)), tap); p = blend(p, P(PUNCH, lean=.42, n=(.35, -.13), hip=.42, head=-.2), go); boxer(c, lerp(-300, -225, go), p, t, 1, big=1.6 if go > 0 else 1.); kid(c, -985, 196, GUARD, t, 1, 330, gl=True); t >= b(111.6) and hit(c, -50, -345, t, b(111.6), (1, .95, .7, 1), 700, 7); c.restore(); flash(c, t, b(111.6), .5, .2)
SH = [(-1, s0), (b(-10), s1)]
def add(k, f, *a): SH.append((b(k), (lambda c, t, f=f, a=a: f(c, t, *a))))
SH[1] = (b(-10), lambda c, t: s1(c, t) if t < b(0) - .42 else ringhit(c, t, 0, 0, 'FIRED'))
add(0, ringhit, 0, 0, 'FIRED'); add(1.1, l_fired, b(1.1)); add(4.6, rising, 0, 4.6, 6, 'DEBT'); add(5.1, ringhit, 1, 6, 'DEBT'); SH.pop()
add(6, ringhit, 1, 6, 'DEBT'); add(7.1, l_debt, b(7.1)); add(10.6, rising, 1, 10.6, 12, 'ALONE'); add(12, ringhit, 2, 12, 'ALONE'); add(13.1, l_alone, b(13.1)); add(16.6, rising, 2, 16.6, 18, 'LOSS'); add(18, ringhit, 3, 18, 'LOSS'); add(19, l_loss, b(19)); add(23, s_combo); add(27, s_fly); add(30, s_down); add(34, s_count); add(40, s_quiet); add(54, s_rise)
add(58, g_run, b(58)); add(60.5, yourhit, 61, '5 AM', 0); add(62, g_learn, b(62)); add(64.5, yourhit, 65, 'LEARN', 1); add(66, g_work, b(66)); add(68.5, yourhit, 69, 'WORK', 2); add(70, s_again); add(74, g_paid, b(74)); add(76.5, yourhit, 77, 'PAID', 3); add(78, s_flurry); add(86, s_last); add(94, s_hand); add(99, s_win); add(106, s_next)
draw = timed(shots(SH)); ED.HITS = [b(27), D2, b(90)]; ED.BEAT = BT; ED.DROP = D1; ED.END = 999; ED.SPEED = lambda t: 0.
if __name__ == "__main__":
    m = sys.argv[1]
    if m == 'pv':
        T = [float(x) for x in sys.argv[2].split(',')]; n = int(sys.argv[3]) if len(sys.argv) > 3 else 4; w = 1920//n; ims = []
        for t in T: im = cv2.resize(__import__('s2').frame(draw, t), (w, w*9//16), interpolation=cv2.INTER_AREA); cv2.putText(im, f'{t:.1f}', (5, 18), 0, .55, (0, 255, 255), 2); ims.append(im)
        while len(ims) % n: ims.append(np.zeros_like(ims[0]))
        cv2.imwrite('/tmp/pv.jpg', np.vstack([np.hstack(ims[i:i + n]) for i in range(0, len(ims), n)]), [1, 88])
    if m == 'go': render(draw, 60., '/home/claude/neon2/out3/L_v.mp4'); print('video ok')
