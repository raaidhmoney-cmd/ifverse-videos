"""HE GAVE EVERYTHING TO TOMORROW. TOMORROW WAS HIM. 16:9, 60 s, no subtitles.
Every day is a carriage of one night train. He pushes what he has to do into the next carriage, where TOMORROW stands.
Song: Funk Universo, 127.9 bpm; drop 7.5 s, silence 26.3 s, second drop 32.8 s. b(k) = beat k after the first drop."""
from classic import *
ca = ca_plain
from world import ridge
BT = .46893; D1 = 16*BT; b = lambda k: D1 + k*BT; DUR = b(112); LS[0] = 40.
PIT, LEN, CEIL = 1760, 1560, -640; Hm = 430
DAYS = ['MON', 'TUE', 'WED', 'FEB', 'MAY', 'AUG', 'DEC', 'SOMEDAY'] + ['TODAY']*12
WORDS = ['RUN', 'STUDY', 'CALL MOM', 'SAVE', 'SAY SORRY', 'GYM', 'DOCTOR', 'BILLS', 'BOOK', 'SLEEP', 'LEARN', 'APPLY', 'WRITE', 'QUIT SMOKING', 'CALL DAD', 'START']
SEP = 60                                                     # ================= THE WORLD OUTSIDE
def _cl(im): im.flush(); a = np.frombuffer(im.get_data(), np.uint8).reshape(im.get_height(), im.get_width(), 4); a[:, :8] = a[:, 8:9]; a[:, -8:] = a[:, -9:-8]; a[-8:] = a[-9:-8]; im.mark_dirty(); return im
MOOD = {'night': (('#0a1030', '#1d2f68', '#3d5596'), ('#22386e', '#1a2b58', '#16264d', '#101c3c', '#0c1530', '#080f24'), '#5f7fc8'),
        'storm': (('#0b0f1c', '#1c2435', '#34405a'), ('#28324a', '#1d2538', '#1a2133', '#121828', '#0d1220', '#080c16'), '#56657f'),
        'dawn': (('#39336f', '#d9788a', '#ffc98f'), ('#8d6394', '#7a5080', '#64426f', '#4a3054', '#3a2648', '#271a33'), '#ffc89c'),
        'gold': (('#4d8fd0', '#ffd08a', '#fff0c4'), ('#c79a86', '#b07f74', '#8f6a5c', '#6f5348', '#5c7a45', '#3f5a34'), '#fff0c0')}
SKY_, RDG = {}, {}
for m_, (sk, rd, rk) in MOOD.items():
    s_, q_ = surf(W, 700); vgrad(q_, 0, 0, W, 700, [(0, rgb(sk[0])), (.6, rgb(sk[1])), (1, rgb(sk[2]))]); r_ = random.Random(5); [circ(q_, r_.uniform(0, W), r_.uniform(0, 420), r_.uniform(.9, 2.6), (1, 1, 1, r_.uniform(.3, .95))) for _ in range(120 if m_ == 'night' else 0)]
    if m_ == 'night': shade(q_, 1500, 150, 260, (.7, .8, 1), .22); circ(q_, 1500, 150, 50, (.93, .96, 1, 1))
    if m_ == 'dawn': shade(q_, 1330, 520, 620, (1, .8, .55), .55); circ(q_, 1330, 520, 96, (1, .93, .74, 1))
    if m_ == 'gold': shade(q_, 1250, 330, 800, (1, .95, .7), .6); circ(q_, 1250, 330, 104, (1, .99, .88, 1))
    for _ in range(9): x_, y_, w_2 = r_.uniform(-100, W), r_.uniform(60, 430), r_.uniform(260, 620); [shade(q_, x_ + w_2*k/6., y_ + r_.uniform(-8, 8), w_2*.2, rgb(sk[2])[:3], .16 if m_ != 'storm' else .10, ry=w_2*.035) for k in range(7)]
    SKY_[m_] = s_; RDG[m_] = [_cl(ridge(2400, h_, lo, hi, st, rgb(rd[2*i]), rgb(rd[2*i + 1]), 4 + 3*i, rim=rgb(rk, .5) if i < 2 else None)) for i, (h_, lo, hi, st) in enumerate(((330, .25, .9, 200), (240, .2, .85, 150), (120, .3, .85, 80)))]
def blendmood(t, L):
    a = L[0]; 
    for i in range(len(L) - 1):
        if t >= L[i][0]: a = (L[i][1], L[i + 1][1], ease(seg(t, L[i][0], L[i + 1][0])) if L[i][1] != L[i + 1][1] else 0.)
    return a if t < L[-1][0] else (L[-1][1], L[-1][1], 0.)
MOODS = [(-1, 'night'), (b(8), 'night'), (b(14), 'storm'), (b(34), 'storm'), (b(57), 'storm'), (b(57) + .01, 'dawn'), (b(74), 'dawn'), (b(90), 'gold'), (999, 'gold')]
def tun(t): return 1. if b(33.2) <= t < b(57.6) or t < b(-8) and t >= 0 and t < b(-10) else 0.
SPD = lambda t: 900.*t + (1500.*max(0, t - b(57)))              # how far the train has come
def outside(c, t, cam_x, z, hy):
    """hy = screen height of the horizon"""
    if tun(t):                                               # the tunnel: bricks and lamps rushing by
        vgrad(c, 0, 0, W, H, [(0, rgb('#05060c')), (.5, rgb('#12151f')), (1, rgb('#05060c'))]); sp = 5200.
        for i in range(4): x = W + 300 - ((t*sp + i*1100) % 4400); c.set_source_rgba(1, .72, .35, .9); shade(c, x, hy - 330, 300, (1, .66, .3), .45, ry=170); box(c, x - 110, hy - 346, 220, 20, (1, .85, .55, 1), 8)
        r = random.Random(3); [ln(c, [(x, y), (x + r.uniform(200, 620), y)], r.uniform(2, 5), (1, 1, 1, .05)) for y, x in [(r.uniform(0, hy + 60), W - (t*sp*r.uniform(.7, 1) + r.uniform(0, 3000)) % 3000) for _ in range(40)]]; return
    a, bb, u = blendmood(t, MOODS)
    for m, al in ((a, 1.), (bb, u)):
        if al <= .003: continue
        c.set_source_rgba(*rgb(MOOD[m][0][2])[:3], al); c.rectangle(0, 0, W, H); c.fill(); c.save(); c.translate(0, hy - 690); c.set_source_surface(SKY_[m], 0, 0); c.paint_with_alpha(al); c.restore(); hy > 690 and (c.set_source_rgba(*rgb(MOOD[m][0][0])[:3], al), c.rectangle(0, 0, W, hy - 689), c.fill())
        for im, p, yb in zip(RDG[m], (.05, .16, .55), (12, 34, 60)):
            off = -(cam_x*z*p*.6 + SPD(t)*p) % 2400; h_ = im.get_height(); x = off - 2400
            while x < W: c.set_source_surface(im, x, hy + yb - h_); c.paint_with_alpha(al); x += 2399
        c.set_source_rgba(*rgb(MOOD[m][1][5])[:3], al); c.rectangle(0, hy + 58, W, H); c.fill()
    if a == 'storm' or bb == 'storm': k = 1. if a == 'storm' and u < .5 else u; r = random.Random(8); [ln(c, [(x, y), (x - 46, y + 60)], 2.4, (.75, .85, 1, .30*k)) for x, y in [((r.uniform(0, 2200) - t*1500) % 2200 - 100, (r.uniform(0, 1100) + t*1500) % 1150 - 60) for _ in range(90)]]
# ================= THE TRAIN
CARD, CARD2 = rgb('#c08a55'), rgb('#9c6a3c')
def bx(c, x, y, w, word, s=1., rot=0., g=0., wd=150, ht=112, dusty=0.):
    """a box; x, y = middle of its bottom"""
    c.save(); c.translate(x, y - ht*s/2); c.rotate(rot); c.scale(s, s); a = mixc(CARD, GOLD, g); a = mixc(a, rgb('#7f7a78'), dusty); box(c, -wd/2, -ht/2, wd, ht, a, 7, INK, 7); box(c, -wd/2 + 6, -ht/2 + 6, wd - 12, 20, mixc(a, W1, .22), 4); box(c, -wd/2 + 6, ht/2 - 18, wd - 12, 12, mixc(a, (0, 0, 0, 1), .20), 3); box(c, -13, -ht/2 + 4, 26, 26, mixc(rgb('#e8d3a4'), W1, .2), 2)
    if word: L = word.split(' ') if len(word) > 6 else [word]; fs = min(44 if len(L) == 1 else 32, (wd - 26)/(max(len(q) for q in L)*.50)); [text(c, q, 0, (24 if len(L) == 1 else 8 + 34*i), fs, rgb('#2a1a10'), font="Anton", sp=1, out=0) for i, q in enumerate(L)]
    c.restore()
def slot(j): return (j//3)*156., -(j % 3)*114.
def block(c, x, n, y=0, seed=0, wob=0., drop=None, t=0.):
    """n boxes, three high, left edge at x. drop = [(index from, time)] : later boxes fall in"""
    for j in range(n):
        dx, dy = slot(j); off = 0.
        if drop:
            for j0, j1, td in drop:
                if j0 <= j < j1: u = (t - td - .05*(j - j0))/.22; off = None if u < 0 else (1 - u*u)*-560 if u < 1 else -10*math.exp(-(u - 1)*3)*abs(math.sin((u - 1)*6))
        if off is None: continue
        r = random.Random(seed*0 + j*7 + 1); bx(c, x + 75 + dx + r.uniform(-5, 5), y + dy + off, 1., WORDS[j % len(WORDS)], rot=r.uniform(-.03, .03) + wob*math.sin(t*21 + j)*.03)
PAL = [('#39508a', '#2a3c6c', '#c9d6f5'), ('#4a4580', '#363264', '#d6cff5'), ('#3f5870', '#2d4256', '#cfe3f0'), ('#4a4a5c', '#35354a', '#d5d5e6'), ('#46423f', '#33302f', '#d8d0c4'), ('#403a44', '#2c2832', '#cfc3d3'), ('#332f3a', '#221f29', '#b9b0c0'), ('#2c2a33', '#1d1b24', '#b3a9b8')]
PALT = ('#c98a52', '#a26a3e', '#fff0cf')
def door(c, x, op=0., bend=0., col=rgb('#d8483f')):
    """the door between two days: a red slab that falls like a guillotine. op 1 = up"""
    y0 = -430*(1 - 0) - 400*op; c.save(); c.rectangle(x - 80, -430, 160, 460); c.clip(); c.move_to(x - 17, y0); c.curve_to(x - 17 + bend, y0 + 140, x - 17 + bend, y0 + 290, x - 17, y0 + 430); c.line_to(x + 17, y0 + 430); c.curve_to(x + 17 + bend, y0 + 290, x + 17 + bend, y0 + 140, x + 17, y0); c.close_path(); c.set_source_rgba(*col); c.fill_preserve(); c.set_source_rgba(*INK); c.set_line_width(8); c.stroke(); box(c, x - 7 + bend*.8, y0 + 200, 14, 44, rgb('#ffd98a'), 5, INK, 4); c.restore()
PLATE = {}
def carriage(c, i, t, sag=0., op=0., bend=0., lamp=1., sparks=0., plate=None):
    """one day. drawn with its floor at y = 0 and its left wall at x = 0"""
    a, b_, w_c = PAL[i] if i < 8 else PALT; A, B2 = rgb(a), rgb(b_); c.save(); c.translate(0, sag)
    # wall with three windows cut out of it
    c.save(); c.rectangle(0, CEIL, LEN, -CEIL); 
    for x in (170, 630, 1090): rr(c, x, -470, 300, 216, 26)
    c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.clip(); vgrad(c, 0, CEIL, LEN, -CEIL, [(0, mixc(A, W1, .10)), (.55, A), (1, B2)]); [box(c, x, CEIL, 5, -CEIL, (0, 0, 0, .10)) for x in range(60, LEN, 120)]; box(c, 0, -226, LEN, 226, mixc(B2, (0, 0, 0, 1), .12)); box(c, 0, -236, LEN, 14, mixc(A, W1, .28)); c.restore()
    for x in (170, 630, 1090): rr(c, x, -470, 300, 216, 26); c.set_source_rgba(*INK); c.set_line_width(20); c.stroke_preserve(); c.set_source_rgba(*mixc(A, W1, .34)); c.set_line_width(9); c.stroke(); poly(c, [(x + 40, -470), (x + 96, -470), (x + 20, -254), (x + 6, -254), (x + 6, -330)], (1, 1, 1, .08))
    [(box(c, x - 60, CEIL + 14, 120, 16, mixc(rgb(w_c), (.3, .3, .35, 1), 1 - lamp), 6, INK, 5), lamp > 0 and cone(c, x, CEIL + 30, 0, 60, 330, rgb(w_c), .20*lamp)) for x in (400, 1160)]
    pl, fl = (plate if plate else (DAYS[i], 0.)); wd = 210 if len(pl) < 5 else 330; c.save(); c.translate(780, -548); c.scale(1, max(.04, abs(math.cos(fl)))); box(c, -wd/2, -46, wd, 92, rgb('#f3ead2') if pl != 'TODAY' else GOLD, 12, INK, 9); text(c, pl, 0, 25, 70, INK, font="Anton", sp=5, out=0); c.restore()
    for x in (90, 1290): box(c, x, -92, 180, 92, mixc(rgb('#7a4636'), B2, .35), 12, INK, 7); box(c, x - (14 if x < 500 else -164), -214, 30, 214, mixc(rgb('#8c5240'), B2, .35), 12, INK, 7); box(c, x + 6, -106, 168, 26, mixc(rgb('#a5644c'), B2, .30), 11, INK, 6)
    # shell: roof, floor, end walls above the doors, gangway
    box(c, -26, CEIL - 50, LEN + 52, 58, mixc(A, (0, 0, 0, 1), .45), 22, INK, 10); [box(c, x, CEIL - 78, 130, 34, mixc(A, (0, 0, 0, 1), .55), 9, INK, 7) for x in (300, 1080)]; [box(c, x - 17, CEIL + 4, 34, -CEIL - 434, mixc(A, (0, 0, 0, 1), .30), 0, INK, 8) for x in (0, LEN)]
    c.restore(); G0, G1 = LEN + 20, PIT - 20
    for j in range(6): x = lerp(G0, G1, j/5.); ln(c, [(x, -440 - 14*(j % 2)), (x, sag)], 30, INK); ln(c, [(x, -440 - 14*(j % 2)), (x, sag)], 21, rgb('#2a2c38') if j % 2 else rgb('#3a3d4c'))
    box(c, G0 - 30, -474, PIT - LEN + 20, 42, rgb('#23252f'), 10, INK, 8); c.save(); c.translate(0, sag); door(c, LEN, op, bend); box(c, -26, 0, LEN + 52, 56, rgb('#262a38'), 8, INK, 9); box(c, -20, 8, LEN + 40, 12, mixc(A, W1, .35), 5); c.restore(); box(c, LEN + 10, 4, PIT - LEN - 20, 24, rgb('#1b1e29'), 4, INK, 6)
    # wheels and rail
    for x in (190, 370, 1190, 1370):
        a_ = SPD(t)/66.; circ(c, x, 112, 66, INK); circ(c, x, 112, 57, rgb('#59627c')); circ(c, x, 112, 44, rgb('#353c52')); [ln(c, [(x, 112), (x + 42*math.cos(a_ + k*PI/3), 112 + 42*math.sin(a_ + k*PI/3))], 9, rgb('#7a86a6')) for k in range(6)]; circ(c, x, 112, 13, rgb('#aab6d2'))
        if sparks > 0: r = random.Random(int(t*30)*9 + int(x)); [ln(c, [(x - 20 - q*30, 172 - abs(v)*6), (x - 20 - q*70, 172 - abs(v)*16)], 5, (1, r.uniform(.6, .95), .3, sparks)) for q, v in [(r.uniform(.2, 3.4), r.uniform(-1, 5)) for _ in range(12)]]
    ln(c, [(250, 112), (430, 112)], 14, INK); ln(c, [(1250, 112), (1430, 112)], 14, INK)
def rails(c, x0, x1, t, dawn=0.):
    box(c, x0, 178, x1 - x0, 14, rgb('#9aa4bd'), 0, INK, 5); s = SPD(t) % 90; [box(c, x, 196, 54, 20, rgb('#3a2f35'), 3, INK, 4) for x in np.arange(math.floor(x0/90)*90 - s, x1, 90)]
def engine(c, t):
    c.save(); box(c, -26, CEIL - 50, 720, 58, rgb('#7a2620'), 22, INK, 10); box(c, 0, CEIL, 660, -CEIL, rgb('#b8392f'), 0, INK, 10); box(c, 640, -430, 900, 430, rgb('#d8483f'), 60, INK, 11); box(c, 640, -400, 880, 46, (1, 1, 1, .16), 20); [box(c, x, -430, 26, 430, rgb('#ffcf5c'), 0, INK, 6) for x in (860, 1200)]; box(c, 1290, -590, 110, 170, rgb('#33303c'), 10, INK, 9); box(c, 1270, -620, 150, 44, rgb('#ffcf5c'), 10, INK, 8); circ(c, 1545, -230, 62, INK); circ(c, 1545, -230, 50, (1, .97, .8, 1)); box(c, -26, 0, 1600, 60, rgb('#262a38'), 8, INK, 9); poly(c, [(1540, 0), (1700, 176), (1540, 176)], INK); poly(c, [(1550, 22), (1672, 164), (1550, 164)], rgb('#ffcf5c'))
    for x, r_ in ((160, 66), (340, 66), (720, 92), (960, 92), (1200, 92)): a_ = SPD(t)/r_; circ(c, x, 178 - r_, r_, INK); circ(c, x, 178 - r_, r_ - 9, rgb('#d8483f')); circ(c, x, 178 - r_, r_ - 22, rgb('#6b1f1b')); [ln(c, [(x, 178 - r_), (x + (r_ - 14)*math.cos(a_ + k*PI/3), 178 - r_ + (r_ - 14)*math.sin(a_ + k*PI/3))], 9, rgb('#ffcf5c')) for k in range(6)]
    c.save(); rr(c, 130, -500, 380, 260, 24); c.clip(); c.set_source_rgba(1, .9, .62, 1); c.paint(); c.restore(); rr(c, 130, -500, 380, 260, 24); c.set_source_rgba(*INK); c.set_line_width(14); c.stroke(); c.restore()
def smoke(c, x, y, t, n=16):
    for i in range(n): u = (t*1.5 + i/n) % 1.; circ(c, x - 1500*u, y - 260*u**.6 + 16*math.sin(i*3), 46 + 150*u, (1, .97, .92, .50*(1 - u)))
# ================= WHAT HAPPENS ON BOARD
N_ = [1, 2, 5, 9, 15, 18]; KS = [-8, 0, 8, 14, 19, 23, 27]     # boxes pushed out of carriage i ; its first beat
KP = [None, 3.0, 9.7, 15.2, 20.0, 23.8]                        # the beat he starts to push
KD = [0, 8, 14, 19, 23, 27]                                    # the door falls
OPEN = [-2.4, 5.4, 11.6, 16.7, 21., 25.]
def dop(i, t): return ease(seg(t, b(OPEN[i]), b(OPEN[i]) + .20))*(1 - ein(seg(t, b(KD[i]) - .16, b(KD[i])))) if i < 6 else 0.
def Lb(i, t):                                                # left edge of the load, in the coordinates of carriage i
    if i == 0: return 0
    p0 = b(KP[i]); e = b(KD[i]); w_ = ((N_[i] + 2)//3)*156.; reach = LEN - w_; u = seg(t, p0, e - .16); return lerp(230, PIT + 230, ein(u)*.45 + ease(u)*.55 if i < 4 else ease(u))
def who(c, x, t, p, lab, face_=1, g=0., y=0, h=Hm, a=1.):
    return me(c, x, y, p, None, face_, h, t, label=lab, col=mixc(WHITE, rgb('#8d95ad'), g), a=a)
def phone(c, J, k='nh', s=1.): x, y = J[k]; c.save(); c.translate(x, y); c.rotate(-.25); box(c, -13*s, -40*s, 26*s, 46*s, INK, 5); box(c, -10*s, -36*s, 20*s, 38*s, (.72, .9, 1, 1), 3); c.restore()
SHV = P(hip=.42, lean=.62, n=(.31, .02), f=(.30, .10), nf=(.12, 0), ff=(-.34, 0), head=-.15)
BACK = P(hip=.40, lean=-.55, n=(-.14, .20), f=(-.10, .24), nf=(.36, 0), ff=(.16, 0), head=.25)
OOPS = P(hip=.46, lean=-.12, n=(.27, -.14), f=(.22, -.22), nf=(.08, 0), ff=(-.12, 0), head=-.15)
SLUMP = P(hip=.42, lean=.30, n=(.04, .33), f=(-.02, .34), nf=(.08, 0), ff=(-.07, 0), head=.45)
def step_(x): return gait(x, Hm)
def life(c, i, t):
    """the people and boxes of carriage i, i <= 5, and the man waiting in the next one"""
    s0, e = b(KS[i]), b(KD[i])
    if i == 0:
        ty = b(-7.2); u = seg(t, ty, ty + .30); land = b(-7.2) + .30; got = b(-3.6); give = b(-1.6)
        if t < b(-5.6): J = who(c, 175, t, P(SIT, hip=.225, n=(.15, .06), f=(.13, .09), head=.34 if t < land else .1), 'YOU'); phone(c, J)
        elif t < got: X = K(t, [(b(-5.6), 300.), (b(-4.6), 520., lin), (got, 545.)]); J = who(c, X, t, step_(X) if t < b(-4.6) else P(UP, lean=.35, n=(.24, .14), f=(.2, .2)), 'YOU')
        else:
            X = K(t, [(got, 545.), (b(-2.2), 1330., lin), (give, 1452.), (b(-.7), 1452.), (b(0), 1380.)]); hold = t < b(-1.0); q = step_(X) if t < b(-2.2) else P(UP, lean=.20); J = who(c, X, t, P(q, n=(.27, .02) if hold else (.16, .05), f=(.25, .09) if hold else (.06, .24)), 'YOU')
        if t < got: y = lerp(-700, 0, ein(u)) - 40*abs(math.sin(seg(t, land, land + .3)*PI))*(t > land); t > ty and bx(c, 690, y, 0, 'RUN')
        else: k = ease(seg(t, b(-1.6), b(-.8))); hx, hy = J['nh']; bx(c, lerp(hx + 52, PIT + 305, k), lerp(hy + 60, -150*(1 - seg(t, b(-.4), b(.3))), k) if t < b(-.8) else lerp(-150, 0, ein(seg(t, b(-.5), b(-.1)))), 0, 'RUN')
        dust(c, 690, 0, t, land, 9, 1)
    else:
        n0, n = N_[i - 1], N_[i]; L = Lb(i, t); p0 = b(KP[i]); td = [(n0, n, s0 + (.35 if i < 3 else .10))]; w_ = ((n + 2)//3)*156.; pushing = seg(t, p0, p0 + .15)
        block(c, L, n, 0, i, (t > p0)*1., td, t); X = min(L - 92, LEN - 100)
        come = b(KP[i]) - (1.6*BT if i < 3 else .8*BT); X0 = xw(i)
        if t < p0: x = K(t, [(come, X0), (p0, X, lin)]) if t > come else X0; J = who(c, x, t, step_(x) if t > come + .02 else (OOPS if t < s0 + .8 else P(UP, lean=.15, head=.3)), 'YOU', -1 if t > come and X0 > X else -1)
        elif L - 92 < LEN - 100:
            if i == 2: J = who(c, X + 8, t, P(BACK, hip=.40 + .012*math.sin(t*20)), 'YOU', -1 if False else -1)
            elif i == 4: J = who(c, X - 10, t, P(gait(X*1.0, Hm, True), lean=.75, n=(.30, .06), f=(.28, .14)), 'YOU')
            else: g_ = gait(X, Hm); J = who(c, X, t, P(SHV, nf=g_['nf'], ff=(min(g_['ff'][0], .0) - .10, g_['ff'][1]), hip=.42), 'YOU')
        else: J = who(c, X, t, P(UP, lean=-.05, n=(.12, .10), f=(.10, .12), head=-.1) if i < 3 else P(PUNCH, n=(.33, .0)), 'YOU')
        [dust(c, L + 40 + 200*k, 0, t, p0 + .12*k, 6, k, (.8, .78, .85, 1), 80, .5) for k in range(8)]; [dust(c, L + 160, 0, t, td[0][2] + .22, 12, 5) for _ in (0,)]
    dust(c, LEN, 0, t, e, 12, i, (.85, .82, .9, 1), 130); burst(c, LEN, -200, t, e, W1, 230, 14, i, .3)
def xw(i): return 412. if i == 1 else 230 + ((N_[i - 1] + 2)//3)*156. + 90
def waiting(c, i, t):
    """TOMORROW, standing in carriage i while his yesterday is on the other side of the door"""
    e = b(KD[i - 1]); hit = seg(t, e - .35, e - .1); g = .12 + .09*i; who(c, xw(i), t, blend(P(UP, lean=.02 + .05*i, head=.05 + .05*i), OOPS, hit), 'TOMORROW', -1, g)
def crushed(c, t, push=0., amp=1., both=False):
    """SOMEDAY: every box he ever pushed on, and the man underneath"""
    r = random.Random(4); j_ = 0
    for col in range(9):
        for row in range(5):
            x = 150 + 158*col + 20*(row % 2); under = abs(x - 780) < 215
            if under and row < 3: continue
            u = push*(1. + .3*math.sin(col*2.)); sh_ = amp*3.2*math.sin(t*37 + col*1.7 + row); bx(c, x + sh_ + u*(x - 780)*1.2, -row*114 + (-900*u + 500*u*u if push > 0 else 0) + amp*2*math.sin(t*41 + col) + (10 if under else 0), 0, '' if under and row == 3 else WORDS[(col*3 + row*7) % len(WORDS)], rot=r.uniform(-.05, .05) + u*(col - 4)*.4)
    if push <= 0: c.save(); c.translate(780, -588); box(c, -165, -46, 330, 92, rgb('#f3ead2'), 12, INK, 9); text(c, 'SOMEDAY', 0, 25, 70, INK, font='Anton', sp=5, out=0); c.restore()
def cam(t, keys_x, keys_y, keys_z): dx, dy = hh(t, 4); return K(t, keys_x) + dx, K(t, keys_y) + dy, K(t, keys_z)
def stage(c, t, cx, cy, z, fn, rng=None, roll=0., carr=None, ext=False):
    """the picture: landscape, rails, the carriages in view, then fn"""
    hy = H/2 + (60 - cy)*z if not ext else H/2 + (150 - cy)*z; outside(c, t, cx, z, min(hy, 1200)); c.save(); ca(c, cx, cy, z, roll); x0, x1 = cx - W/2/z - 60, cx + W/2/z + 60; box(c, x0, 172, x1 - x0, 1400, rgb('#10131f') if not ext else (0, 0, 0, 0)); rails(c, x0, x1, t)
    for i in range(max(0, int(x0//PIT)), int(x1//PIT) + 1): c.save(); c.translate(i*PIT, 0); (carr or (lambda c_, i_: carriage(c_, i_, t)))(c, i); c.restore()
    fn(c); c.restore()
def at(c, i, fn): c.save(); c.translate(i*PIT, 0); fn(); c.restore()
def gloom(c, a): c.set_source_rgba(.01, .02, .06, a); c.paint()
def sweepl(c, t, a=.30):                                      # tunnel lamps running over everything
    for i in range(2): x = W + 500 - ((t*2600 + i*1500) % 3000); g = cairo.LinearGradient(x - 300, 0, x + 300, 0); g.add_color_stop_rgba(0, 1, .75, .4, 0); g.add_color_stop_rgba(.5, 1, .8, .45, a); g.add_color_stop_rgba(1, 1, .75, .4, 0); c.set_source(g); c.rectangle(0, 0, W, H); c.fill()
# ----- shots
def s0(c, t):                                                # 0 the man under it all
    q = t/b(-10); fall = ein(seg(t, b(-10) - .55, b(-10))); sx, sy = shks(t, [(.0, 10, 3), (b(-13), 26, 5), (b(-11.4), 34, 5)]); z = lerp(2.0, 1.36, ease(q*1.05)); X = 7*PIT + 780; ED_ = 12 + 10*fall
    def f(c_):
        def g():
            crushed(c_, t, 0., 1. + 2*q); kn = .36 - .03*math.sin(t*9) - .05*fall - .04*max(0, math.sin((t - b(-13))*8))*math.exp(-3*max(0, t - b(-13)))*(t > b(-13)); who(c_, 780, t, P(hip=kn, lean=.20, n=(.16, -.31), f=(-.12, -.33), nf=(.20, 0), ff=(-.20, 0), head=.42 + .1*math.sin(t*11)), 'TOMORROW', 1, .55); sweat(c_, 800, -330, t)
            [dust(c_, 640 + 90*i, -350, t, T_, 8, i, (.8, .72, .6, 1), 70, .8) for T_ in (b(-13), b(-11.4)) for i in range(4)]
            if fall > 0: [bx(c_, 560 + 130*k, lerp(-360, 0, fall) - 90*(k % 2), 0, WORDS[k + 3], rot=.5*fall*(k - 1.5)) for k in range(4)]
        at(c_, 7, g)
    stage(c, t, X + sx + 10*math.sin(t*30), -262 + sy, z, f, carr=lambda c_, i: carriage(c_, i, t, 14 if i == 7 else 0, lamp=.35 + .3*(math.sin(t*23) > -.4), sparks=1.)); gloom(c, .16); shade(c, 960, 520, 1200, (1, .25, .15), .10)
def sweat(c, x, y, t, s=.7): [circ(c, x + (60 + 90*u)*(1 if i % 2 else -1)*s, y - 60*s + (-90*u + 210*u*u)*s, 9*s*(1 - .4*u), (.75, .9, 1, .9*(1 - u))) for i in range(4) for u in (((t*1.5 + i*.27) % 1.),)]
def s1(c, t):                                                # 2.8 back through all the days
    u = ease(seg(t, b(-10), b(-8))); cx = lerp(7*PIT + 780, 700, u); stage(c, t, cx, -262, lerp(1.30, 1.18, u) - .25*math.sin(PI*u), lambda c_: None, carr=lambda c_, i: carriage(c_, i, t, op=1. if .02 < u < .98 else 0.)); [ln(c, [(x, y), (x + r_, y)], 4, (1, 1, 1, .20*math.sin(PI*u))) for x, y, r_ in [(random.Random(i).uniform(-300, W), random.Random(i + 50).uniform(30, H - 30), random.Random(i + 9).uniform(300, 900)) for i in range(26)]]; flash(c, t, b(-10), .7, .12)
CX = [(b(-8), 700.), (b(-5.6), 560.), (b(-3.6), 720.), (b(-2.0), 1420.), (b(0) - .05, 1668.), (b(1.3), PIT + 760.), (b(5), PIT + 860.), (b(6.4), PIT + 1300.), (b(7.9), PIT + 1640.), (b(9.2), 2*PIT + 780.), (b(11), 2*PIT + 860.), (b(12.4), 2*PIT + 1200.), (b(13.9), 2*PIT + 1690.), (b(15), 3*PIT + 740.), (b(16.6), 3*PIT + 900.), (b(18.9), 3*PIT + 1400.), (b(19.8), 4*PIT + 740.), (b(22.9), 4*PIT + 1420.), (b(23.7), 5*PIT + 760.), (b(26.9), 5*PIT + 1400.), (b(28), 5*PIT + 1500.)]
CZ = [(b(-8), 1.18), (b(-5.6), 1.55), (b(-3.6), 1.42), (b(-2.0), 1.40), (b(0) - .05, 1.46), (b(1.3), 1.22), (b(5), 1.34), (b(7.9), 1.26), (b(9.2), 1.16), (b(13.9), 1.22), (b(15), 1.14), (b(18.9), 1.18), (b(19.8), 1.10), (b(26.9), 1.16)]
def s2(c, t):                                                # 3.75 -> 20 one long ride through the week and the year
    i = max(k for k in range(6) if t >= b(KS[k]) - 1e-6); sx, sy = shks(t, [(b(k), 24 + 3*n, 6) for n, k in enumerate(KD)]); cx, cy, z = cam(t, CX, [(b(-8), -262.), (b(-5.6), -215.), (b(-1.8), -240.), (b(1.3), -262.), (99, -262.)], CZ)
    def f(c_):
        if i > 0: at(c_, i - 1, lambda: (dust(c_, LEN, 0, t, b(KD[i - 1]), 12, i, (.85, .82, .9, 1), 130), burst(c_, LEN, -200, t, b(KD[i - 1]), W1, 230, 14, i, .3), t < b(KD[i - 1] + 1.5) and who(c_, 1380. if i == 1 else 1460., t, P(UP, lean=.10, n=(.12, .10), f=(.10, .12)) if i < 4 else P(PUNCH, n=(.33, .0)), None)))
        at(c_, i + 1, lambda: waiting(c_, i + 1, t)); at(c_, i, lambda: life(c_, i, t))
        at(c_, i, lambda: (c_.save(), door(c_, LEN, dop(i, t)), c_.restore()))
    stage(c, t, cx + sx, cy + sy, z, f, carr=lambda c_, k: carriage(c_, k, t, 3*k, op=1. if k != i or dop(i, t) > .02 else 0., lamp=1. - .11*k, sparks=.0 if k < 3 else .3*(k - 2)) if k != i - 1 else carriage(c_, k, t, 3*k, op=0., lamp=1. - .11*k)); gloom(c, .035*i)
def ext_(c, t, cx, cy, z, sagf, roll=0., eng=None, last=20, dawn=0., inside=None, sp=1.):
    hy = H/2 + (330 - cy)*z; outside(c, t, cx, z, hy); c.save(); ca(c, cx, cy, z, roll); x0, x1 = cx - W/2/z - 200, cx + W/2/z + 200
    st = mixc(rgb('#20263c'), rgb('#7a4a48'), dawn); s = 2300; o = -(SPD(t)*1.0) % s       # a bridge of arches under the rails
    for x in np.arange(math.floor(x0/s)*s + o - s, x1, s): box(c, x - 170, 230, 340, 4200, st, 0, INK, 16); box(c, x - 130, 250, 60, 4200, (1, 1, 1, .06)); c.new_path(); c.move_to(x + 170, 900); c.curve_to(x + 500, 360, x + s - 500, 360, x + s - 170, 900); c.line_to(x + s - 170, 230); c.line_to(x + 170, 230); c.close_path(); c.set_source_rgba(*st); c.fill_preserve(); c.set_source_rgba(*INK); c.set_line_width(16); c.stroke()
    box(c, x0, 214, x1 - x0, 96, mixc(st, W1, .10), 0, INK, 16); rails(c, x0, x1, t)
    for i in range(max(0, int(x0//PIT)), min(last, int(x1//PIT) + 1)):
        c.save(); c.translate(i*PIT, 0)
        if eng is not None and i == eng: engine(c, t)
        elif eng is None or i < eng: carriage(c, i, t, sagf(i), op=0., lamp=1. if i < 3 or i > 7 else .5, sparks=clamp((i - 3)*.3)*sp if i < 8 else 0.); inside and inside(c, i)
        c.restore()
    c.restore()
def s3(c, t):                                                # 20.2 the whole train: it gets heavier to the right
    q = (t - b(27))/(b(33.2) - b(27)); 
    def ins(c_, i):
        if i < 7: n = [1, 2, 5, 9, 15, 18, 0][i]; who(c_, 420 if i < 6 else 560, t, P(SIT if i == 6 else SLUMP), 'YOU' if i == 6 else None, 1, .10*i)
        else: crushed(c_, t, 0., 1.6); who(c_, 780, t, P(hip=.34, lean=.2, n=(.16, -.31), f=(-.12, -.33), nf=(.2, 0), ff=(-.2, 0), head=.45), 'TOMORROW', 1, .55)
    cx = lerp(3.1*PIT, 7.1*PIT, ease(q)); LS[0] = 110; ext_(c, t, cx, lerp(-60, -180, ease(q)), lerp(.30, .56, ease(q)), lambda i: 5*i if i < 7 else 34 + 5*math.sin(t*30), lerp(.0, .035, ease(q)), inside=ins, last=8); LS[0] = 40.
def flash_t(t): return .5 + .5*math.sin(t*9)
REF = [b(36), b(37), b(38)]
def s4(c, t):                                                # 23 he brings the last box to the last door, and it does not open
    q = t - b(33.2); X = K(t, [(b(33.2), 640.), (b(35), 1262., lin), (b(35.6), 1200.), (b(36), 1284., ein), (b(36.5), 1200.), (b(37), 1284., ein), (b(37.5), 1160.), (b(38), 1286., ein), (b(39), 1262.)]); ram = b(35.4) < t < b(38.5); sx, sy = shks(t, [(x, 30, 7) for x in REF]); bend = sum(26*math.exp(-9*(t - x))*math.cos((t - x)*38) for x in REF if t >= x); rise = ease(seg(t, b(39.4), b(40.6)))
    def f(c_):
        def g():
            J = who(c_, X, t, P(step_(X), n=(.26, .03), f=(.24, .10)) if not ram else P(SHV, n=(.24, .04), f=(.22, .10), hip=.43, lean=.42 if (t % BT) < .2 else .3), 'YOU', 1, .30); hx, hy = J['nh']; bx(c_, hx + 46, hy + 56, 0, 'DREAM', .92, dusty=.35); [burst(c_, LEN - 10, -210, t, x, W1, 200, 14, i, .3) for i, x in enumerate(REF)]; [dust(c_, LEN, 0, t, x, 9, i) for i, x in enumerate(REF)]; r = random.Random(2); [bx(c_, 260 + 120*k, 0, 0, '', .5, r.uniform(-.2, .2), wd=120, ht=80, dusty=.6) for k in range(3)]
            door(c_, LEN, rise, bend)
        at(c_, 6, g)
    stage(c, t, 6*PIT + lerp(1000, 1300, ease(q/1.2)) + sx, -240 + sy, lerp(1.3, 1.56, ease(q/3.2)), f, carr=lambda c_, i: carriage(c_, i, t, 0, op=1., lamp=.35 + .2*(math.sin(t*19) > .2))); gloom(c, .06); sweepl(c, t, .30)
def pilewall(c, t, lean=0., amp=.4):
    c.save(); c.translate(560, 0); c.transform(cairo.Matrix(1, 0, lean, 1, 0, 0)); c.translate(-560, 0); r = random.Random(9)
    for col in range(8):
        for row in range(5): bx(c, 560 + 158*col + 18*(row % 2) + amp*2*math.sin(t*31 + col + row), -row*114, 0, WORDS[(col*3 + row*7) % len(WORDS)], rot=r.uniform(-.04, .04))
    c.restore()
T4 = b(40); LBLT = b(45)
def s5(c, t):                                                # 26.3 silence. the door goes up. it is him
    q = t - T4; ease_ = ease(q/4.); see = t > LBLT; tip = ein(seg(t, b(49), b(52.2))); no = math.sin((t - b(42))*7.5)*.22*seg(t, b(42), b(42.3))*(1 - seg(t, b(43.9), b(44.3))); XY = K(t, [(b(40), 1402. - PIT), (b(49.6), 1402. - PIT), (b(50.4), 1380. - PIT), (b(52), 300., lin)]); sx, sy = shks(t, [(LBLT, 20, 6), (b(49), 8, 1.2), (b(50.5), 12, 1.5)]); run_ = t > b(50.2)
    def f(c_):
        def g():
            pilewall(c_, t, -.62*tip, .3 + 3*seg(t, b(48.4), b(49.5))); T_x = 210
            p2 = P(SLUMP, hip=.43, head=.34 + no, lean=.24, n=(.18, .20) if t > b(41.6) else (.04, .33)) if t < b(49.6) else P(hip=.34, lean=-.2, n=(.12, -.25), f=(.02, -.28), nf=(.16, 0), ff=(-.14, 0), head=-.4)
            fl = seg(t, LBLT - .28, LBLT); lab = 'TOMORROW' if t < LBLT and (fl <= 0 or int(t*26) % 2) else 'YOU' if t >= LBLT else None; J2 = who(c_, T_x, t, p2, None, -1, .62 if t < b(49.6) else .5); lab and text(c_, lab, J2['head'][0], J2['head'][1] - 62, 40 if lab != 'YOU' else lerp(74, 40, eout(seg(t, LBLT, LBLT + .5))), W1 if lab == 'YOU' else rgb('#c9d0e6'), sp=3); None
            if t < b(50.2): p1 = P(UP, lean=.10, n=(.29, .02), f=(.26, .08), head=.0) if t < b(43.6) else blend(P(UP, lean=.10, n=(.29, .02), f=(.26, .08)), P(UP, lean=-.08, n=(.16, .12), f=(.10, .18), head=-.10), seg(t, b(43.6), b(44.4))) if t < b(46) else blend(P(UP, lean=-.08, n=(.16, .12), f=(.10, .18), head=-.10), P(UP, lean=.02, n=(.20, .05), f=(.17, .10), head=.45), seg(t, b(46), b(46.7)) - seg(t, b(48.4), b(48.8)))
            else: p1 = P(gait(XY + 800, Hm, True))
            J1 = who(c_, XY, t, p1, 'YOU', 1, .28); k = seg(t, b(50.1), b(50.6)); hx, hy = J1['nh']
            if t < b(50.1): bx(c_, hx + 46, hy + 56, 0, 'DREAM', .92, dusty=.35)
            else: bx(c_, lerp(1402 - PIT + 90, 1330 - PIT, k), lerp(-150, 0, ein(k)), 0, 'DREAM', .92, .4*k, dusty=.35)
            [bx(c_, 330 + 90*i, lerp(-560, -240, ein(seg(t, b(50.6) + .1*i, b(52.6)))), 0, WORDS[i + 2], rot=-1.1*tip*(i + 1)*.5) for i in range(3) if tip > .2]
        at(c_, 7, g)
    z = K(t, [(T4, 1.40), (b(41.6), 1.62), (b(43.9), 1.80), (b(44.9), 2.55), (b(46.3), 2.75), (b(47.2), 2.45), (b(48.5), 2.6), (b(49.5), 1.25), (b(52.4), 1.45)]); cx = 7*PIT + K(t, [(T4, -40.), (b(43.9), 0.), (b(44.9), 175.), (b(46.3), 185.), (b(47.2), -215.), (b(48.5), -235.), (b(49.5), 180.), (b(52.4), 330.)])
    stage(c, t, cx + sx, K(t, [(T4, -235.), (b(43.9), -255.), (b(44.9), -330.), (b(48.5), -335.), (b(49.5), -262.), (99, -270.)]) + sy, z, f, carr=lambda c_, i: carriage(c_, i, t, 0, op=1., lamp=.45 if i == 6 else .30 + .15*(math.sin(t*17) > .3))); gloom(c, .10); sweepl(c, t, .24)
def hold_(c, t, s=1.): return P(hip=.38, lean=.10, n=(.15, -.33), f=(-.11, -.34), nf=(.22, 0), ff=(-.24, 0), head=-.1)
T5 = b(52.4); D2 = b(54); UPT = b(57)
def s6(c, t):                                                # 32.1 he catches it. for him. for himself
    e = t - D2; up = seg(t, UPT, UPT + .5); sx, sy = shks(t, [(D2, 32, 6), (b(55), 12, 8), (b(56), 16, 8), (UPT, 32, 7)]); drop_ = ein(seg(t, T5, D2)); hv = .05*abs(math.sin((t - D2)*PI/BT))*(D2 < t < UPT); flip = seg(t, UPT + .02, UPT + .34)*PI
    def f(c_):
        def g():
            c_.save(); c_.translate(0, -230*(1 - drop_) - 60*hv/.05); crushed(c_, t, up*1.1, 1. if t < D2 else 2.2); c_.restore(); st = blend(P(hip=.44, lean=.0, n=(.10, -.34), f=(-.08, -.34), nf=(.14, 0), ff=(-.16, 0), head=-.3), P(hip=.33, lean=.14, n=(.15, -.33), f=(-.11, -.34), nf=(.24, 0), ff=(-.24, 0), head=.1), math.exp(-3*max(0, e))*(e > 0)) if t < UPT else P(CHEER, head=-.35)
            t < UPT and who(c_, 640, t, P(KNEE, lean=.35, head=.5, n=(.10, .10), f=(.06, .12)), None, 1, .62); who(c_, 800, t, st if t < b(56) or t >= UPT else P(st, hip=.38 + hv), 'YOU', 1, .28*(1 - up)); [dust(c_, 500 + 150*i, 0, t, D2, 10, i, (.85, .75, .62, 1), 150, .8) for i in range(5)]
        at(c_, 7, g)
    pl = ('SOMEDAY', 0.) if flip < PI/2 else ('TODAY', flip)
    stage(c, t, 7*PIT + 780 + sx, -262 + sy, K(t, [(T5, 1.5), (D2, 1.35), (D2 + .3, 1.55), (UPT, 1.38), (UPT + .4, 1.12)]), f, carr=lambda c_, i: carriage(c_, i, t, 0, op=1., lamp=.4 + .6*up, plate=pl if i == 7 else None)); gloom(c, .10*(1 - up)); up <= 0 and sweepl(c, t, .24); shade(c, 960, 560, 1200*up + 10, (1, .85, .5), .30*up); flash(c, t, D2, .55, .10)
T7 = b(58)
def bursts(c, t): r = random.Random(7); [bx(c, *q) for q in ()]
def s7(c, t):                                                # 34.7 out of the tunnel
    q = t - T7; X = 9.2*PIT; u = eout(q/1.7); hy = H/2 + (330 + 60)*.30; ext_(c, t, X - 900*q, -60, lerp(.34, .27, u), lambda i: 0, 0., eng=13, dawn=1., inside=lambda c_, i: who(c_, 800, t, P(CHEER) if i == 8 else P(UP), 'YOU' if i == 8 else None) if i >= 8 and i == 8 else None); r = random.Random(3)
    for i in range(16): a = r.uniform(-2.7, -.5); v = r.uniform(300, 900); bx(c, 900 + math.cos(a)*v*q*1.3 - 420*q, 470 + math.sin(a)*v*q + 520*q*q, 0, WORDS[i], .42, q*r.uniform(-5, 5))
    flash(c, t, T7, .55, .22)
# the run: six days, six things, one beat each
T8 = b(62); RUNB = [T8 + (1.6 + 4*k)*BT for k in range(6)]; RW = ['RUN', 'STUDY', 'SAVE', 'CALL MOM', 'SAY SORRY', 'GYM']; V8 = PIT/(4*BT)
def rx(t): return 8*PIT + 250 + V8*(t - T8)
def item(c, k, x, y, s=1., t=0.):
    c.save(); c.translate(x, y); c.scale(s, s)
    if k == 0: c.move_to(-60, 20); c.curve_to(-62, -30, -20, -40, -14, -14); c.curve_to(10, -4, 56, -4, 60, 20); c.close_path(); c.set_source_rgba(*rgb('#ff6a3c')); c.fill_preserve(); c.set_source_rgba(*INK); c.set_line_width(7); c.stroke(); box(c, -64, 16, 128, 18, W1, 8, INK, 6)
    if k == 1: [box(c, -56 + 6*j, 14 - 26*j, 112 - 8*j, 26, cc, 4, INK, 6) for j, cc in enumerate((rgb('#4fb4ff'), rgb('#ff7a59'), rgb('#6fd39a')))]
    if k == 2: rr(c, -44, -50, 88, 94, 18); c.set_source_rgba(.75, .92, 1, .55); c.fill_preserve(); c.set_source_rgba(*INK); c.set_line_width(7); c.stroke(); [circ(c, -22 + 22*(j % 3), 30 - 18*(j//3), 12, GOLD) for j in range(9)]; box(c, -50, -64, 100, 18, rgb('#7a86a6'), 6, INK, 6)
    if k == 3: box(c, -34, -58, 68, 112, INK, 12); box(c, -27, -48, 54, 88, W1, 7); poly(c, [(0, 22), (-20, -4), (-14, -18), (0, -8), (14, -18), (20, -4)], rgb('#ff5a6c'))
    if k == 4: circ(c, 0, 0, 46, INK); circ(c, 0, 0, 38, GOLD); text(c, "OK", 0, 16, 42, INK, font="Anton", sp=1, out=0)
    if k == 5: ln(c, [(-60, 0), (60, 0)], 22, INK); ln(c, [(-60, 0), (60, 0)], 12, rgb('#c9d0e0')); [box(c, x_ - 13, -38, 26, 76, rgb('#39455f'), 7, INK, 6) for x_ in (-52, 52)]
    c.restore()
def s8(c, t):                                                # 36.6 the same doors, all of them open
    X = rx(t); k = max([-1] + [i for i in range(6) if t >= RUNB[i]]); fly = [K(t, [(r_ - .26, 0.), (r_, 1.), (r_ + .30, 0.)]) if r_ - .26 < t < r_ + .30 else 0. for r_ in RUNB]; j = int(np.argmax(fly)); a = fly[j]; sx, sy = shks(t, [(r_, 22, 8) for r_ in RUNB])
    def f(c_):
        for i in range(6):
            bxx = rx(RUNB[i]) + 90
            if not cx0 - 1200 < bxx < cx0 + 1500: continue
            e = t - RUNB[i]
            if e < 0: bx(c_, bxx, 0, 0, RW[i], 1.12)
            else:
                g = clamp(e/.2); debris(c_, bxx, -70, t, RUNB[i], 14, i, CARD, 700, 34, 0, 1.2, .7); burst(c_, bxx, -80, t, RUNB[i], (1, .92, .6, 1), 300, 18, i, .4); u = eout(e/.45); item(c_, i, bxx + 60*u, -80 - 330*u + 8*math.sin(t*4), lerp(.4, 1.25, back(e/.3)), t)
            if i == 3: girl(c_, bxx + 430, 0, 400, P(CHEER, n=(.16, -.28 + .05*math.sin(t*16)), f=(-.05, .25)) if e > -.4 else P(UP, head=.3), None, -1, label='MOM' if abs(X - bxx - 430) > 170 else None)
            if i == 4: xb = bxx + 380 if e < .55 else X - 150; e < .55 and buddy(c_, xb, 0, P(UP, head=.35) if e < -.05 else P(CHEER), None, -1, 410, t)
            if i == 1: [pal(c_, m, bxx + 330 + 120*m, 0, P(CHEER) if e > 0 and int(t*5 + m) % 2 else P(UP), None, -1, 370, t) for m in range(2)]
            if i == 0: e < 0 and ln(c_, [(bxx + 300, -230), (bxx + 300, 0)], 5, W1)
        if t > RUNB[4] + .55: buddy(c_, X - 190, 0, gait(X + 200, 410, True), None, 1, 410, t)
        acts = [P(gait(X, Hm, True)), P(THROWN, hip=.62, lean=-.35, n=(.2, -.1), f=(-.2, -.1), nf=(.42, .44), ff=(.10, .30), rot=0, head=0), P(PUNCH, hip=.45), P(gait(X, Hm, True)), P(PUNCH, hip=.45), P(THROWN, hip=.66, lean=.2, n=(.1, -.33), f=(-.1, -.33), nf=(.2, .42), ff=(-.2, .36), rot=0)]; kinds = [1, 2, 1, 2, 2, 1]
        g_ = gait(X, Hm, True); p = blend(g_, acts[kinds[j]], clamp(a*1.6)); lift = -120*a if kinds[j] == 1 else 0; Jm = who(c_, X, t, p, 'YOU', 1, 0., lift)
        cc = [i for i in range(5) if t > RUNB[i] + .5]
    cx0 = X + 190; stage(c, t, cx0 + sx, -262 + sy, 1.24 + .06*math.sin(t*1.7), f, carr=lambda c_, i: carriage(c_, i, t, 0, op=1.)); side(c, (1, .8, .45), .16, True, 1000); speedl(c, t, .16)
def speedl(c, t, a): r = random.Random(int(t*24)); [ln(c, [(x, y), (x + L, y)], 3.5, (1, 1, 1, a)) for x, y, L in [(r.uniform(-200, W), r.choice((r.uniform(0, 200), r.uniform(900, H))), r.uniform(200, 700)) for _ in range(12)]]
T9 = b(86); OP = b(89)
def capd(c, x, y, s, rot=0.):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); c.move_to(-46, 6); c.curve_to(-54, -44, 54, -44, 46, 6); c.close_path(); c.set_source_rgba(*rgb('#26407c')); c.fill_preserve(); c.set_source_rgba(*INK); c.set_line_width(6); c.stroke(); box(c, -46, -4, 92, 16, GOLD, 5, INK, 5); c.move_to(8, 12); c.curve_to(40, 10, 66, 14, 72, 24); c.curve_to(50, 26, 26, 24, 8, 20); c.close_path(); c.set_source_rgba(*INK); c.fill(); circ(c, 4, -20, 8, GOLD); c.restore()
def s9(c, t):                                                # 47.8 the last box, the oldest one
    q = t - T9; X = K(t, [(T9, 100.), (b(87), 560., eout), (b(88), 590.)]); u = ease(seg(t, OP, OP + .35)); hat = ease(seg(t, b(90.2), b(91))); sx, sy = shks(t, [(OP, 30, 5)])
    def f(c_):
        def g():
            bxx = 740; k = seg(t, OP, OP + .2); cone(c_, bxx, -1200, 10, 20, 170, (1, .9, .6), .35); u > 0 and [poly(c_, [(bxx - 40, -100), (bxx + 40, -100), (bxx + 700*math.sin(a_) + 60, -100 - 900*math.cos(a_)), (bxx + 700*math.sin(a_) - 60, -100 - 900*math.cos(a_))], (1, .92, .6, .20*u)) for a_ in (-.7 + .08*math.sin(t*2), -.25, .2, .62 + .08*math.sin(t*2.4))]
            bx(c_, bxx, 0, 0, 'DREAM', 1.15, .02*math.sin(t*40)*(1 - u)*seg(t, b(87.6), OP), .6*u, dusty=.5*(1 - u)); u > 0 and (box(c_, bxx - 86, -136, 172, 18, (1, .96, .75, 1), 6), box(c_, bxx + 86 + 40*u, -128 + 60*u, 70, 16, CARD, 4, INK, 6), box(c_, bxx - 156 - 40*u, -128 + 60*u, 70, 16, CARD, 4, INK, 6)); burst(c_, bxx, -120, t, OP, (1, .92, .6, 1), 520, 26, 3, .5)
            p = gait(X, Hm, True) if t < b(86.9) else blend(P(UP, lean=.3), P(KNEE, lean=.42, n=(.30, .12), f=(.27, .17), head=.2), seg(t, b(86.9), b(87.7))) if t < OP else blend(P(KNEE, lean=-.05, n=(.24, .0), f=(.2, .05), head=-.1), P(UP, lean=-.02, n=(.06, -.33), f=(-.08, .30), head=-.05), hat); J = who(c_, X, t, p, 'YOU' if hat < .2 else None); hx, hy = J['head']; hat >= .2 and text(c_, 'YOU', hx, hy - 82, 40, W1, sp=3); dot(c_, t, bxx - 300, bxx + 300, -560, -60, 30, (1, .93, .6), .8*u, 90)
            if t > OP + .1: k2 = eout(seg(t, OP + .1, OP + .6)); capd(c_, lerp(lerp(bxx, bxx, k2), hx + 2, hat), lerp(lerp(-120, -330, k2) + 8*math.sin(t*4), hy - 22, hat), lerp(1.15, .88, hat), .1*math.sin(t*3)*(1 - hat))
        at(c_, 14, g)
    stage(c, t, 14*PIT + lerp(500, 690, eout(q/.9)) + sx, -235 + sy, lerp(1.25, 1.75, ease(q/2.6)), f, carr=lambda c_, i: carriage(c_, i, t, 0, op=1.)); side(c, (1, .8, .45), .14, True, 1000)
T10 = b(92); PULL = b(94)
def s10(c, t):                                               # 50.6 his own hands on it
    q = t - T10; L = ease(seg(t, PULL - .22, PULL)); sx, sy = shks(t, [(PULL, 40, 4)]); outside(c, t, 0, 1.3, 640)
    c.save(); ca(c, 60 + sx, -262 + sy, lerp(1.32, 1.62, ease(q/1.9)), .0); c.save(); c.rectangle(-1200, -900, 2600, 1500); rr(c, -640, -520, 330, 280, 24); rr(c, 330, -560, 420, 330, 30); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.clip(); vgrad(c, -1200, -700, 2600, 900, [(0, rgb('#a8433a')), (1, rgb('#6e2723'))]); [box(c, x, -900, 6, 1500, (0, 0, 0, .12)) for x in range(-1200, 1400, 130)]; c.restore()
    for a_ in ((-640, -520, 330, 280, 24), (330, -560, 420, 330, 30)): rr(c, *a_); c.set_source_rgba(*INK); c.set_line_width(20); c.stroke_preserve(); c.set_source_rgba(*GOLD); c.set_line_width(9); c.stroke()
    box(c, -1200, 0, 2600, 400, rgb('#2b2630'), 0, INK, 10); box(c, 300, -190, 420, 190, rgb('#3a3442'), 14, INK, 9); [(circ(c, x, -118, 38, INK), circ(c, x, -118, 30, W1), ln(c, [(x, -118), (x + 24*math.cos(-2.6 + 2.2*L + .2*math.sin(t*20)), -118 + 24*math.sin(-2.6 + 2.2*L + .2*math.sin(t*20)))], 5, RED)) for x in (430, 530, 630)]
    an = lerp(-.55, .55, L); lx, ly = 210 + 250*math.sin(an), -250*math.cos(an); ln(c, [(210, 0), (lx, ly)], 30, INK); ln(c, [(210, 0), (lx, ly)], 18, rgb('#c9d0e0')); circ(c, lx, ly, 25, INK); circ(c, lx, ly, 18, RED)
    X = K(t, [(T10, -460.), (b(92.9), -60., lin)]) + 230*L; p = gait(X + 500, 470, True) if t < b(92.9) else P(UP, lean=lerp(.02, .45, L), hip=.44, nf=(.14, 0), ff=(-.18, 0), f=(-.08, .28)); sh_ = (X + .3*470*math.sin(p['lean']), -.44*470 - .27*470); p = P(p, n=((lx - sh_[0])/470., (ly - sh_[1])/470.)) if t > b(92.9) else p; J = who(c, X, t, p, None, h=470); hx, hy = J['head']; capd(c, hx + 2, hy - 24, .96); text(c, 'YOU', hx, hy - 84, 42, W1, sp=3); burst(c, lx, ly, t, PULL, (1, .92, .6, 1), 380, 20, 2, .45); c.restore(); side(c, (1, .85, .5), .20, True, 1100); flash(c, t, PULL, .5, .12)
T11 = b(96)
def s11(c, t):                                               # 52.5 the line runs into the light
    q = t - T11; hy = 560; vx = 960; vgrad(c, 0, 0, W, hy, [(0, rgb('#4d8fd0')), (.6, rgb('#ffc98a')), (1, rgb('#fff0c0'))]); shade(c, vx, hy - 40, 900, (1, .95, .7), .7); r_s = 150 + 60*ease(q/1.9); circ(c, vx, hy - 190, r_s, (1, .99, .86, 1)); [poly(c, [(vx, hy - 190), (vx + 1600*math.cos(a_ - .05), hy - 190 + 1600*math.sin(a_ - .05)), (vx + 1600*math.cos(a_ + .05), hy - 190 + 1600*math.sin(a_ + .05))], (1, .98, .8, .16)) for a_ in [q*.12 + k*PI/8 for k in range(16)]]
    for im, dx_, d_ in ((RDG['gold'][0], 0, 10), (RDG['gold'][1], 900, 14)): c.save(); c.rectangle(0, 0, W, hy + 4); c.clip(); c.set_source_surface(im, -300 - dx_*.2, hy + d_ - im.get_height()*.9); c.paint_with_alpha(.85); c.restore()
    vgrad(c, 0, hy, W, H - hy, [(0, rgb('#c9b46a')), (.25, rgb('#7d9a4e')), (1, rgb('#3f5a34'))]); poly(c, [(vx - 14, hy), (vx + 14, hy), (vx + 760, H), (vx - 760, H)], rgb('#6b5a52')); z0 = (q*9.) % 1.
    for k in range(26, -1, -1):
        d = k + 1 - z0; y = hy + 520/(d*.55 + .12)*.45
        if y > H + 200: continue
        s = (y - hy)/(H - hy); ww = 14 + 620*s; box(c, vx - ww, y, 2*ww, max(2, 40*s*s + 6*s), rgb('#4a3630'), 2, INK if s > .15 else None, 6*s + 1)
        for sd in (-1, 1): d % 1 < 2 and k % 3 == 0 and (box(c, vx + sd*(60 + 1500*s) - 14*s, y - 620*s, 28*s, 620*s, rgb('#5a4038'), 2, INK, 6*s + .5), circ(c, vx + sd*(60 + 1500*s), y - 760*s, 250*s, rgb('#5f8a45')))
    for sd in (-1, 1): poly(c, [(vx + sd*8, hy), (vx + sd*11, hy), (vx + sd*470, H), (vx + sd*420, H)], rgb('#e4e9f5'), True); ln(c, [(vx + sd*8, hy), (vx + sd*420, H)], 5, INK)
    speedl(c, t, .3); g = eout(seg(q, .0, .5)); dx, dy = hh(t, 8); c.save(); c.translate(dx, dy + 6*math.sin(t*31))                  # the front window and his two hands
    c.rectangle(-60, -60, W + 120, H + 120); rr(c, 90, 60, W - 180, H - 250, 60); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.set_source_rgba(*rgb('#8a322b')); c.fill_preserve(); c.set_source_rgba(*INK); c.set_line_width(18); c.stroke(); c.set_fill_rule(cairo.FILL_RULE_WINDING); ln(c, [(1500, 1200), (1330, 800)], 46, INK); ln(c, [(1500, 1200), (1330, 800)], 30, rgb('#c9d0e0')); circ(c, 1330, 800, 52, INK); circ(c, 1330, 800, 42, RED); ln(c, [(1010, 1240), (1330, 838)], 96, INK); ln(c, [(1010, 1240), (1330, 838)], 76, WHITE); glove(c, 1322, 838, -.9, 2.5, [.95]*4, WHITE); c.restore()
T12 = b(100)
def s12(c, t):                                               # 54.4 the whole train again. nothing hangs down any more
    q = t - T12; LS[0] = 110
    def ins(c_, i): i >= 8 and [pal(c_, i + m, 380 + 420*m, 0, P(CHEER) if int(t*4 + m + i) % 2 else P(UP), None, 1, 400, t) for m in range(3)] if i < 14 else None
    ext_(c, t, 13.6*PIT + 700*q, -330, lerp(.34, .255, ease(q/2.8)), lambda i: 0, 0., eng=15, dawn=1., inside=ins); c.save(); ca(c, 13.6*PIT + 700*q, -330, lerp(.34, .255, ease(q/2.8))); c.translate(15*PIT, 0); smoke(c, 1345, -660, t, 22); J = who(c, 300, t, P(UP, lean=.1, n=(.24, -.22 + .05*math.sin(t*14)), f=(-.1, .2)), 'YOU', y=-40) if False else None; c.save(); rr(c, 130, -500, 380, 260, 24); c.clip(); J = who(c, 320, t, P(UP, lean=.05, n=(.24, -.24 + .06*math.sin(t*14)), f=(-.05, .2)), None, y=-10); capd(c, J['head'][0] + 2, J['head'][1] - 22, .9); c.restore(); text(c, 'YOU', 330, -720, 110, W1, sp=6); c.restore(); LS[0] = 40.
    for i in range(9): x = 300 + 90*i + 120*q + 30*math.sin(i*2); y = 190 + 40*math.sin(i*1.7) - 10*q; w_ = 20*math.sin(t*9 + i); ln(c, [(x - 22, y - w_*.5), (x, y), (x + 22, y - w_*.5)], 5, (.25, .15, .25, .8))
T13 = b(106); CAT = T13 + .62; OPN = b(110)
def s13(c, t):                                               # 57.2 the next box. TOMORROW holds out his hands
    q = t - T13; sx, sy = shks(t, [(CAT, 14, 8), (OPN, 30, 6)]); no = .28*math.sin((t - b(108.2))*13)*seg(t, b(108.2), b(108.4))*(1 - seg(t, b(109.3), b(109.5))); sh_ = seg(t, OPN, OPN + .15)
    def f(c_):
        def g():
            wait = P(UP, lean=.10, n=(.30, .0), f=(.27, .06)) if t < b(109) else blend(P(UP, lean=.10, n=(.30, .0), f=(.27, .06)), P(CHEER, head=-.25), seg(t, OPN, OPN + .25)); who(c_, PIT + 60, t, wait, 'TOMORROW', -1, 0.); xb, yb = 1010, 0
            p = OOPS if t < CAT else P(UP, lean=.04, n=(.25, .02), f=(.22, .08), head=no) if t < OPN else P(CHEER, n=(.24, -.24), f=(-.2, -.24), head=-.2); J = who(c_, 1130, t, p, None, 1, 0.); text(c_, 'YOU', J['head'][0], J['head'][1] - 78, 40, W1, sp=3); capd(c_, J['head'][0] + 2, J['head'][1] - 22, .88, no*.6); hx, hy = J['nh']
            if t < CAT: u = ein(q/.62); bx(c_, 1130 + 150, lerp(-760, -150, u), 0, 'RUN', .95)
            elif t < OPN: bx(c_, hx + 50, hy + 58, 0, 'RUN', .95)
            else: debris(c_, 1290, -250, t, OPN, 16, 2, CARD, 700, 32, 0, 1.2, .9); burst(c_, 1290, -260, t, OPN, (1, .92, .6, 1), 460, 24, 5, .5); item(c_, 0, 1290, -300 - 90*eout((t - OPN)/.5), 1.4*back((t - OPN)/.3))
        at(c_, 14, g)
    stage(c, t, 14*PIT + lerp(1345, 1425, ease(q/2.8)) + sx, -250 + sy, lerp(1.42, 1.62, ease(q/2.6)), f, carr=lambda c_, i: carriage(c_, i, t, 0, op=1.)); side(c, (1, .85, .5), .16, True, 1100)
SH = [(-1, s0), (b(-10), s1), (b(-8), s2), (b(27), s3), (b(33.2), s4), (T4, s5), (T5, s6), (T7, s7), (T8, s8), (T9, s9), (T10, s10), (T11, s11), (T12, s12), (T13, s13)]
draw = timed(shots(SH)); ED.HITS = [D2, UPT]; ED.BEAT = BT; ED.DROP = D1; ED.END = 999
ED.SPEED = lambda t: 2400. if b(-10) < t < b(-8) else 700. if any(b(k) - .02 < t < b(k + 1.1) for k in KD) else 0.
if __name__ == "__main__":
    m = sys.argv[1]
    if m == 'pv':
        T = [float(x) for x in sys.argv[2].split(',')]; n = int(sys.argv[3]) if len(sys.argv) > 3 else 4; w = 1920//n; ims = []
        for t in T: im = cv2.resize(__import__('s2').frame(draw, t), (w, w*9//16), interpolation=cv2.INTER_AREA); cv2.putText(im, f'{t:.1f}', (5, 18), 0, .55, (0, 255, 255), 2); ims.append(im)
        while len(ims) % n: ims.append(np.zeros_like(ims[0]))
        cv2.imwrite('/tmp/pv.jpg', np.vstack([np.hstack(ims[i:i + n]) for i in range(0, len(ims), n)]), [1, 88])
    if m == 'go': render(draw, 60., '/home/claude/neon2/out3/8_v.mp4'); print('video ok')
