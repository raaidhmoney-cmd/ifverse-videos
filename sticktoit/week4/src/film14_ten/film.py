"""HE QUIT HIS DREAM. THEN HIS 10-YEAR-OLD SELF KNOCKED. 16:9, 60 s, spoken, no subtitles."""
from rbase import *
import s2
from scipy.io import wavfile as _wf
KC = rgb('#ffcb3d'); LAMP = (1, .84, .55); KH = 300; KN_ = 'YOU AT 10'
D1 = 38*BT; D2 = 48.3; b1 = lambda k: D1 + k*BT; b2 = lambda k: D2 + k*BT
VO = dict(k1=(.62, 0), y1=(1.55, 1), k2=(3.32, 0), k3=(5.48, 0), y2=(7.85, 1), k4=(11.85, 0), y3=(14.15, 1), k5=(16.15, 0), y4=(19.42, 1), k6=(20.05, 0), k7=(21.95, 0), k8=(b1(4) + .02, 0), y5=(b1(4) + .72, 1), k9=(b1(8.5) + .10, 0), y6=(b1(8.5) + .78, 1), y7=(33.55, 1), k10=(36.0, 0), y8=(37.25, 1), k11=(38.12, 0), t1=(43.05, 2), k12=(46.4, 0), y9=(47.35, 1), k13=(52.7, 0), y10=(54.35, 1), k14=(55.55, 0))
ENV = {}
for n_, (t_, w_) in VO.items(): r_, x_ = _wf.read(f'/home/claude/neon2/ten/vo/{n_}.wav'); x_ = x_.astype(float) if x_.ndim == 1 else x_.astype(float).mean(1); h_ = r_//60; e_ = np.sqrt((x_[:len(x_)//h_*h_].reshape(-1, h_)**2).mean(1)); ENV[n_] = np.convolve(e_/e_.max(), np.ones(5)/5, 'same')
def talk(who, t):
    """how loud this one is speaking now"""
    for n_, (t0, w_) in VO.items():
        if w_ == who and 0 <= t - t0 < len(ENV[n_])/60: return float(ENV[n_][int((t - t0)*60)])
    return 0.
def spk(p, who, t): e = talk(who, t); return P(p, head=p['head'] - .20*e, lean=p['lean'] + .05*e)
def dk(col, k): return (*mixc(col, (.03, .04, .10, 1), k)[:3], col[3])
SITB = P(hip=.235, lean=.24, n=(.20, .20), f=(.17, .22), nf=(.22, 0), ff=(.15, 0), head=.30)
KSIT = P(hip=.02, lean=.02, n=(.16, .16), f=(.13, .18), nf=(.24, -.10), ff=(.20, -.12), head=0)
def you_(c, x, y, p, t, face_=1, h=Hm, label='YOU', **k): p['hip'] > .3 and shadow(c, x, y, h, .4); return man(c, x, y, h, alive(spk(p, 1, t), t), face_, label=label, lsize=42, **k)
def kid(c, x, y, p, t, face_=1, h=KH, label=KN_, a=1.): p['hip'] > .3 and shadow(c, x, y, h, .4); return man(c, x, y, h, alive(spk(p, 0, t), t, 2.), face_, col=KC, label=label, lab_col=rgb('#ffe6a0'), lsize=34, lw=.066, a=a)
def pplane(c, x, y, s=1., rot=0., a=1.):
    """a paper plane"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); shp(c, [(70, -8), (-62, -46), (-34, -2)], (1, 1, 1, a), 6); shp(c, [(70, -8), (-34, -2), (-40, 34)], (.78, .84, .94, a), 6); shp(c, [(70, -8), (-62, -46), (-70, -14), (-34, -2)], (.92, .95, 1, a), 6); c.restore()
def book(c, x, y, rot=0., s=1.): c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); box(c, -70, -92, 140, 184, rgb('#2f7fd0'), 8, INK, 9); box(c, -70, -92, 20, 184, rgb('#1f5c9c'), 4, INK, 5); text(c, 'PILOT', 10, 0, 42, W1, font="Anton", sp=3, out=0); c.save(); c.translate(8, 44); pplane(c, 0, 0, .42, -.3); c.restore(); c.restore()
def letter(c, x, y, s_, rot=0., s=1., col=None): c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); box(c, -92, -120, 184, 240, rgb('#f3efe2'), 5, INK, 8); [box(c, -66, -92 + 24*i, 132 - 30*(i % 2), 9, (0, 0, 0, .22), 3) for i in range(3)]; c.rotate(-.12); box(c, -84, -4, 168, 66, (0, 0, 0, 0), 8, col or rgb('#e0503a'), 8); text(c, s_, 0, 48, 50 if len(s_) < 8 else 44, col or rgb('#e0503a'), font="Anton", sp=3, out=0); c.restore()
def bin_(c, x, y, s=1.): c.save(); c.translate(x, y); c.scale(s, s); shp(c, [(-74, -150), (74, -150), (56, 0), (-56, 0)], rgb('#6a7a98'), 10); [ln(c, [(q, -140), (q*.78, -8)], 6, rgb('#55637f')) for q in (-44, -14, 16, 46)]; box(c, -84, -164, 168, 24, rgb('#8496b8'), 8, INK, 8); c.restore()
def chair(c, x, y, k=0.): [box(c, x + q, y - 128, 16, 130, dk(rgb('#a8713c'), k), 3, INK, 7) for q in (-62, 48)]; box(c, x - 74, y - 140, 148, 24, dk(rgb('#c98a4c'), k), 6, INK, 8); box(c, x - 78, y - 330, 20, 200, dk(rgb('#a8713c'), k), 5, INK, 7)
def room(c, t, x0, x1, m='night', lamp=0., door=0., fails=2, planes=0, rainy=True, inbin=True, poster=True, bn=True):
    k = .50*(1 - .55*lamp) if m == 'night' else .05; q = lambda s: dk(rgb(s), k); vgrad(c, x0, -1500, x1 - x0, 1500, [(0, q('#3a4670')), (1, q('#5a6896'))]); [ln(c, [(X, -1500), (X, 0)], 4, (0, 0, 0, .10)) for X in np.arange(math.floor(x0/150)*150, x1, 150)]; box(c, x0, -40, x1 - x0, 40, q('#7a86ae'), 0, INK, 6)
    wx, wy, ww, wh = 180, -760, 470, 400; S_ = {'night': ('#0b1330', '#2a3c74'), 'rise': ('#ff9a6a', '#ffd9a0'), 'day': ('#6db6ee', '#cfeaff')}[m]; box(c, wx - 20, wy - 20, ww + 40, wh + 40, q('#9aa6cc'), 8, INK, 11); c.save(); c.rectangle(wx, wy, ww, wh); c.clip(); vgrad(c, wx, wy, ww, wh, [(0, rgb(S_[0])), (1, rgb(S_[1]))]); m == 'rise' and circ(c, wx + 240, wy + 290, 80, (1, .94, .72, 1)); [box(c, wx + 82*i - 20, wy + wh - 100 - (i*53) % 110, 74, 300, rgb('#141d3c' if m == 'night' else '#7a6a92')) for i in range(7)]; m == 'night' and [box(c, wx + 82*(i % 6) + 10*(i % 3), wy + wh - 80 - (i*37) % 80, 11, 14, (1, .85, .5, .9)) for i in range(13)]
    if rainy and m == 'night': [ln(c, [(wx + (i*47 + t*300) % ww, wy + (i*89 + t*1500) % wh), (wx + (i*47 + t*300) % ww - 10, wy + (i*89 + t*1500) % wh + 54)], 4, (.8, .9, 1, .55)) for i in range(26)]
    c.restore(); ln(c, [(wx + ww/2, wy), (wx + ww/2, wy + wh)], 13, INK); ln(c, [(wx, wy + wh/2), (wx + ww, wy + wh/2)], 13, INK)
    box(c, -1230, -700, 300, 704, (.06, .08, .15, 1), 4, INK, 13); o = door
    if o > .02: box(c, -1218, -688, 276, 690, (1, .87, .60, 1)); 
    dw = 276*(1 - .86*o); box(c, -1218, -688, dw, 690, q('#8a5a38'), 4, INK, 9); circ(c, -1218 + dw - 26, -330, 13, GOLD); o > .02 and poly(c, [(-1218 + dw, 4), (-942, 4), (-520, 330), (-1250, 330)], (1, .86, .55, .30*o))
    poster and (box(c, -640, -800, 330, 250, q('#4f8fd0'), 5, INK, 9), pplane(c, -475, -670, 1.5, -.35)); [letter(c, 780 + 210*i, -560 + 16*i, 'FAILED', (-.06, .05, -.03)[i], .95) for i in range(fails)]
    vgrad(c, x0, 0, x1 - x0, 1300, [(0, q('#8a6a52')), (.3, q('#6a4f40')), (1, q('#20181a'))]); ln(c, [(x0, 0), (x1, 0)], 9, INK)
    box(c, -300, -96, 560, 62, q('#e9eefb'), 18, INK, 10); box(c, -300, -60, 560, 48, q('#4f6fae'), 8, INK, 9); [box(c, X, -20, 26, 36, q('#7a5232'), 3, INK, 6) for X in (-280, 214)]; box(c, 116, -132, 130, 54, q('#ffffff'), 18, INK, 8)
    box(c, 640, -230, 560, 26, q('#c98a4c'), 5, INK, 9); [box(c, X, -206, 24, 212, q('#a8713c'), 3, INK, 7) for X in (664, 1152)]; ln(c, [(1100, -232), (1100, -340), (1040, -410)], 17, INK); ln(c, [(1100, -232), (1100, -340), (1040, -410)], 9, rgb('#8fa0c4')); shp(c, [(1066, -440), (1010, -396), (960, -366), (1046, -350)], rgb('#ffcf5c'), 8); lamp > .02 and (cone(c, 1000, -372, 200, 26, 330, LAMP, .55*lamp, dx=-90), shade(c, 960, -300, 760, LAMP, .34*lamp))
    r = random.Random(6); [pplane(c, r.uniform(-560, 1240), r.uniform(20, 250), r.uniform(.5, .8), r.uniform(-.7, .7)) for _ in range(planes)]
    bn and bin_(c, 430, 60); inbin and book(c, 438, -120, .28, .9)
def V(c, t, cx, cy, z): view(c, t, cx, cy, z); return cx - W/2/z - 260, cx + W/2/z + 260
def bike(c, x, y, an, s=1., col=None, face_=1):
    c.save(); c.translate(x, y); c.scale(face_*s, s); R = 74; col = col or rgb('#ff7a59')
    for X in (-105, 105): [(c.new_sub_path(), c.arc(X, -R, R - 4, 0, 2*PI), c.set_source_rgba(*cc_), c.set_line_width(w_), c.stroke()) for w_, cc_ in ((21, INK), (9, rgb('#cfd8ea')))]; [ln(c, [(X, -R), (X + (R - 8)*math.cos(an + j*PI/3), -R + (R - 8)*math.sin(an + j*PI/3))], 3.5, (.8, .85, .95, .8)) for j in range(6)]
    for w_, cc in ((22, INK), (12, col)): ln(c, [(-105, -R), (-10, -R - 4), (74, -168), (-38, -164), (-10, -R - 4)], w_, cc); ln(c, [(-105, -R), (-38, -164)], w_, cc); ln(c, [(105, -R), (70, -196), (100, -214)], w_, cc)
    box(c, -72, -196, 66, 18, INK, 8); c.restore()
RIDE = lambda t, h, w=9.: P(hip=.46, lean=.42, n=(.30, .12), f=(.30, .10), nf=(.09 + .07*math.cos(t*w), .15 + .07*math.sin(t*w)), ff=(.09 - .07*math.cos(t*w), .15 - .07*math.sin(t*w)), head=-.25)
# ----- the room, two of them
def s_talk1(c, t):
    dr = eout(seg(t, .42, .70)); YB = lambda h=.30: P(SITB, head=h)
    if t < 1.5:                                              # the knock
        q = t/1.5; x0, x1 = V(c, t, lerp(-700, -800, ease(q)), -300, lerp(1.12, 1.42, ease(q))); room(c, t, x0, x1, door=dr); up = ease(seg(t, .10, .40)); you_(c, -236, 0, P(SITB, head=lerp(.75, .0, up), lean=lerp(.45, .12, up)), t, -1); dr > .3 and kid(c, -1070, 6, P(STAND, n=(.12, .12), head=-.05), t, 1); c.restore()
    elif t < 3.3: q = (t - 1.5)/1.8; x0, x1 = V(c, t, lerp(-360, -390, q), lerp(-265, -300, q), lerp(1.7, 2.35, ease(q))); room(c, t, x0, x1, door=1.); j = eout(seg(t, 1.55, 1.8)); you_(c, -236, 0, P(SITB, lean=lerp(.12, -.12, j), head=lerp(0, -.05, j), n=(lerp(.20, -.16, j), .20), f=(lerp(.17, -.20, j), .20)), t, -1); c.restore()
    elif t < 5.42: X = K(t, [(3.3, -1060.), (4.6, -800.), (5.4, -790.)]); q = (t - 3.3)/2.1; x0, x1 = V(c, t, lerp(-900, -720, ease(q)), -230, lerp(1.6, 1.75, q)); room(c, t, x0, x1, door=1.); you_(c, -236, 0, P(SITB, lean=.05, head=0), t, -1); g = gait(X, KH) if t < 4.55 else P(STAND, head=-.10); kid(c, X, 40, P(g, n=(.17, .10)), t, 1); J = (X + 58, 40 - 175); pplane(c, X + 74, -150, .62, -.2); c.restore()
    elif t < 7.0: q = (t - 5.42)/1.6; x0, x1 = V(c, t, -760, lerp(-190, -215, q), lerp(2.5, 2.75, q)); room(c, t, x0, x1, door=1.); up = ease(seg(t, 5.45, 5.95)); kid(c, -790, 40, P(STAND, n=(lerp(.17, .24, up), lerp(.10, -.22, up)), head=-.14), t, 1); pplane(c, -790 + lerp(74, 104, up), lerp(-150, -246, up), .72, lerp(-.2, -.5, up)); c.restore()
    else:                                                    # what is left of it
        q = ease((t - 7.0)/1.1); x0, x1 = V(c, t, K(t, [(7., 440.), (7.5, 460.), (8.1, 850.)]), K(t, [(7., -130.), (7.5, -150.), (8.1, -520.)]), K(t, [(7., 2.3), (8.1, 1.9)])); room(c, t, x0, x1, door=1.); c.restore()
def s_talk2(c, t):
    if 9.16 <= t < 10.55 or 11.02 <= t < 11.8:               # the two letters
        j = t > 11; q = t - (11.02 if j else 9.16); sx, sy = shk(t, 11.06 if j else 9.55, 14, 7); z = lerp(3.0, 3.6, q/1.4); x0, x1 = V(c, t, 780 + 210*j + sx, -548 + 16*j + sy, z); room(c, t, x0, x1, door=1.); c.restore(); return
    if t < 11.8: q = (t - 8.1)/3.7; x0, x1 = V(c, t, -350, lerp(-245, -225, q), lerp(1.7, 2.4, ease(q))); room(c, t, x0, x1, door=1.); d = ease(seg(t, 8.9, 10.2)); you_(c, -236, 0, P(SITB, head=lerp(.10, .75, d), lean=lerp(.10, .42, d)), t, -1); c.restore()
    elif t < 13.7: q = (t - 11.8)/1.9; Xk = lerp(-790, -650, ease(seg(t, 11.8, 12.9))); x0, x1 = V(c, t, Xk + 40, -205, lerp(2.0, 2.65, ease(q))); room(c, t, x0, x1, door=1.); kid(c, Xk, 40, P(gait(Xk, KH) if t < 12.85 else STAND, n=(.17, .10), head=.22*ease(seg(t, 11.9, 12.3)), lean=.08), t, 1); pplane(c, Xk + 74, -150, .62, -.2); c.restore()
    else: q = (t - 13.7)/2.4; x0, x1 = V(c, t, lerp(-500, -330, ease(q)), lerp(-270, -240, q), lerp(1.25, 2.05, ease(q))); room(c, t, x0, x1, door=1.); you_(c, -236, 0, P(SITB, head=.72 - .35*seg(t, 13.8, 14.2)*(1 - seg(t, 15.4, 15.9)), lean=.38), t, -1); kid(c, -650, 40, P(STAND, n=(.17, .10), head=-.05), t, 1); pplane(c, -576, -150, .62, -.2); c.restore(); flash(c, t, 14.95, .20, .16); flash(c, t, 15.12, .12, .2)
def field(c, t, cx, cy, z): land(c, 'day', cx, z, H/2 + (-300 - cy)*z); x0, x1 = cx - W/2/z - 260, cx + W/2/z + 260; vgrad(c, x0, -300, x1 - x0, 1500, [(0, rgb('#a9c46a')), (.3, rgb('#7fab4c')), (1, rgb('#3d6a34'))]); poly(c, [(x0, -30), (x1, -30), (x1, 90), (x0, 90)], rgb('#d9b98a')); ln(c, [(x0, -30), (x1, -30)], 5, (0, 0, 0, .25)); ln(c, [(x0, 90), (x1, 90)], 5, (0, 0, 0, .25)); [(ln(c, [(X, -60), (X, -230)], 24, INK), ln(c, [(X, -60), (X, -230)], 14, rgb('#8a5a38')), circ(c, X, -330, 128, INK), circ(c, X, -330, 118, rgb('#5f9a48')), circ(c, X - 30, -360, 70, rgb('#7bb45a'))) for X in np.arange(math.floor(x0/820)*820 + 200, x1, 820)]; return x0, x1
BF = [16.85, 17.75, 18.55, 19.15]
def s_bike(c, t):                                            # eleven times
    if t < 19.42:
        k = sum(t >= x - .45 for x in BF[1:]); h_ = BF[k]; e = t - h_; s0 = 620.; X = (0., 900., 1900., 2700.)[k] + (s0*min(e, 0)) ; f_ = ein(seg(e, -.02, .22)); sx, sy = shks(t, [(x + .15, 18, 7) for x in BF]); view(c, t, X + 60 + sx, -200 + sy, 1.5 + .12*k); field(c, t, X + 60, -200, 1.5 + .12*k); wob = .08*math.sin(t*17)
        c.save(); c.translate(X, 40); c.rotate(wob*(1 - f_) + 1.15*f_); bike(c, 0, 0, X/74., .82); f_ < .5 and kid(c, -14, 0, RIDE(t, KH, 11), t, 1, label=None); c.restore()
        if f_ >= .5: kid(c, X + 40 + 130*eout(seg(e, .1, .5)), 52, blend(P(LYING, lean=1.45), P(KNEE, lean=.4, head=-.1), ease(seg(e, .38, .7))), t, 1, label=None)
        dust(c, X + 110, 50, t, h_ + .15, 14, k, (.85, .72, .52, 1), 110); c.restore()
    else: q = t - 20.0; X = 3600 + 760*q; view(c, t, X + 130, -250, 1.25); x0, x1 = field(c, t, X + 130, -250, 1.25); up = ease(seg(t, 20.6, 20.9)); bike(c, X, 40, X/74., .82); kid(c, X - 14, 40, P(RIDE(t, KH, 12), n=(lerp(.30, .10, up), lerp(.12, -.36, up)), f=(lerp(.30, -.12, up), lerp(.10, -.36, up)), lean=lerp(.42, .02, up)), t, 1); spd(c, t, .2); c.restore()
def s_and(c, t): x0, x1 = V(c, t, -360, -290, 2.4); room(c, t, x0, x1, door=1.); you_(c, -236, 0, P(SITB, head=lerp(.55, -.02, eout(seg(t, 19.42, 19.65))), lean=.22), t, -1); c.restore()
CHX = 905
def s_wait(c, t):                                            # it's okay. i'll wait
    q = (t - 21.6)/3.; x0, x1 = V(c, t, lerp(880, 860, q), lerp(-250, -215, ease(q)), lerp(1.55, 2.2, ease(q))); room(c, t, x0, x1, door=1.); chair(c, CHX - 90, 60, .2); s_ = back(seg(t, 21.65, 22.0)); sw = .05*math.sin(t*4.2); kid(c, CHX - 84, lerp(50, -80, clamp(s_)), blend(P(STAND), P(KSIT, nf=(.24, -.10 + sw), ff=(.20, -.12 - sw)), clamp(s_)), t, 1); pplane(c, CHX - 10, -146, .62, -.15); c.restore()
# ----- work
def desk(c, t, m, lamp, cx, cy, z, kidp=None, planes=0, fails=2, wr=True, ky=-80, lab=True):
    x0, x1 = V(c, t, cx, cy, z); room(c, t, x0, x1, m, lamp, 0., fails, planes, inbin=False, poster=True, bn=False); chair(c, 360, 60, .25*(m == 'night')); kidp and kid(c, 366, ky, kidp, t, 1, label=KN_ if lab else None); J = you_(c, 700, 26, P(hip=.44, lean=.42, n=(.30, .02 + (.012*math.sin(t*22) if wr else 0)), f=(.24, .06), nf=(.08, 0), ff=(-.16, 0), head=.30), t, 1); book(c, 830, -262, PI/2 - .06, .62); [box(c, 900 + 3*i, -246 - 9*i, 130, 12, W1, 2, INK, 4) for i in range(4)]; return J
def s_work(c, t):
    k = (t - D1)/BT; sx, sy = shks(t, [(D1, 22, 7)] + [(b1(q), 10, 8) for q in (2, 4, 6.5, 8.5, 11)])
    if k < 2:                                                # the book comes out of the bin
        g = ease(seg(k, .0, .45)); up = back(seg(k, .55, 1.0)); x0, x1 = V(c, t, lerp(470, 560, g) + sx, -270 + sy, lerp(1.7, 1.35, ease(k/2))); lm = 1. if k > 1.2 else 0.; room(c, t, x0, x1, 'night', lm, .0, 2, 0, inbin=False); by_ = lerp(-120, -330, up); J = you_(c, 320, 40, blend(P(STAND, lean=.62, n=(.25, .12), f=(.16, .2), head=.2), P(STAND, lean=-.05, n=(.20, -.24), f=(.1, .2), head=-.12), clamp(up)), t, 1); book(c, lerp(430, J['nh'][0] + 26, clamp(up)), lerp(by_, J['nh'][1] - 50, clamp(up)), .28*(1 - clamp(up)), .9); burst(c, J['nh'][0] + 20, J['nh'][1] - 50, t, b1(1.), LAMP + (1,), 420, 18, 2, .35); c.restore(); flash(c, t, b1(1.2), .22, .12)
    elif k < 4: q = t - b1(2); X = 1050*q; view(c, t, X + 60 + sx, -300 + sy, 1.2); road(c, 'night', X + 60, -300, 1.2); bike(c, X, 46, X/74., 1.18, rgb('#4fb4ff')); J = you_(c, X - 20, 46, RIDE(t, Hm, 13), t, 1); box(c, X - 205, -330, 150, 140, GOLD, 12, INK, 10); book(c, X + 150, -300, .1, .52); c.restore(); rain(c, t, .5, 170); spd(c, t, .18)
    elif k < 6.5: q = (k - 4)/2.5; desk(c, t, 'night', 1., lerp(560, 530, q) + sx, -230 + sy, lerp(1.55, 1.7, q), P(KSIT, lean=.16 + .1*seg(k, 4, 4.4), nf=(.24, -.10 + .05*math.sin(t*6)), ff=(.20, -.12 - .05*math.sin(t*6)), head=-.12), 2); c.restore()
    elif k < 8.5:                                            # a cockpit made of a box
        q = (k - 6.5)/2; x0, x1 = V(c, t, 60 + sx, -230 + sy, lerp(1.5, 1.62, q)); room(c, t, x0, x1, 'night', .5, 0., 2, 4, inbin=False); tl = .16*math.sin(t*5); c.save(); c.translate(-20, 0); c.rotate(tl*.5); you_(c, -90, 20, P(SITB, lean=-.02 + tl*.3, n=(.30, -.02), f=(.28, .02), head=-.08), t, 1); shp(c, [(60, -210), (250, -230), (250, 30), (60, 30)], rgb('#c99a5b'), 10); text(c, 'COCKPIT', 156, -88, 44, INK, font="Anton", sp=3, out=0); [circ(c, 100 + 52*i, -168, 18, INK) or circ(c, 100 + 52*i, -168, 12, (rgb('#6fd39a'), GOLD, rgb('#4fb4ff'))[i]) for i in range(3)]; c.restore(); kid(c, -250, 30, P(STAND, n=(.20, -.30), f=(-.18, -.28), lean=tl, head=-.1), t, 1, label=None); pplane(c, 330 + 260*q, -470 - 70*math.sin(q*4), .8, -.2 + .4*math.cos(q*4)); c.restore()
    elif k < 11:                                             # he waits, asleep
        q = (k - 8.5)/2.5; slp = seg(t, b1(8.5) + .62, b1(8.5) + 1.3); J = desk(c, t, 'rise', .2, lerp(520, 480, q) + sx, -220 + sy, lerp(1.6, 1.8, q), P(KSIT, lean=.05 - .16*slp, head=-.10 + .65*slp, n=(.12, .20)), 9, wr=True); c.restore()
    else: paper(c, t, b1(11), None)
def paper(c, t, t0, mark, st=None):
    """the exam sheet and his hand"""
    q = t - t0; z = 1. + .05*q; view(c, t, 0, 0, z); vgrad(c, -1400, -900, 2800, 1800, [(0, rgb('#8a5f3c')), (1, rgb('#5f3f2a'))]); [ln(c, [(-1400, Y), (1400, Y + 30)], 5, (0, 0, 0, .16)) for Y in range(-800, 900, 170)]; c.save(); c.rotate(-.04); box(c, -520, -700, 1040, 1500, rgb('#f6f2e6'), 8, INK, 13); text(c, 'PILOT EXAM', -20, -420, 116, rgb('#22314f'), font="Anton", sp=8, out=0); n = int(clamp(q*4.2, 0, 5)) if mark is None else 5
    for i in range(5): Y = -290 + 120*i; box(c, -420, Y, 62, 62, (0, 0, 0, 0), 6, INK, 7); L = 620*(1 if i < n else seg(q*4.2, n, n + 1)); box(c, -310, Y + 20, max(2, L), 16, (.13, .19, .31, .55), 5); i < n and ln(c, [(-408, Y + 28), (-390, Y + 52), (-350, Y - 4)], 12, rgb('#2f7fd0'))
    if mark: s_ = seg(t, st, st + .09); a = lerp(2.4, 1., s_); col = rgb('#d8432f') if mark == 'FAILED' else rgb('#2f9a5a'); s_ > 0 and (c.save(), c.translate(30, 40), c.rotate(-.16), c.scale(a, a), box(c, -430, -150, 860, 270, (1, 1, 1, .20), 24, col, 24), text(c, mark, 0, 78, 250, col, font="Anton", sp=14, out=0), c.restore())
    c.restore()
    if mark is None: hx, hy = -300 + 620*seg(q*4.2, n, n + 1), -262 + 120*min(4, n); ln(c, [(hx + 300, 900), (hx + 110, hy + 120)], 150, INK); ln(c, [(hx + 300, 900), (hx + 110, hy + 120)], 124, WHITE); circ(c, hx + 100, hy + 100, 92, INK); circ(c, hx + 100, hy + 100, 80, WHITE); ln(c, [(hx, hy), (hx + 130, hy + 20 + 20)], 30, INK); ln(c, [(hx + 20, hy + 6), (hx + 130, hy + 40)], 18, GOLD)
    c.restore()
# ----- the third time
def s_fail(c, t):
    F0 = b1(13)
    if t < 33.78: sx, sy = shk(t, F0 + .09, 16, 7); c.save(); c.translate(sx, sy); paper(c, t, F0 - .3, 'FAILED', F0); c.restore(); return
    def rm(cx, cy, z): x0, x1 = V(c, t, cx, cy, z); room(c, t, x0, x1, 'night', 0., 0., 3, 9, inbin=False, bn=False)
    q = t - 33.45
    if t < 35.95: rm(-60, lerp(-210, -190, q/2.5), lerp(1.35, 1.6, q/2.5)); you_(c, -60, 60, P(hip=.075, lean=.52, n=(.24, .14), f=(.20, .16), nf=(.27, 0), ff=(.33, 0), head=.70), t, 1); kid(c, 330, 50, P(STAND, head=.10), t, -1); c.restore()
    elif t < 37.2: rm(300, -190, 2.4); kid(c, 330, 50, P(STAND, lean=.10, head=.12, n=(.14, .2)), t, -1); c.restore()
    elif t < 38.05: rm(-40, -160, 2.3); you_(c, -60, 60, P(hip=.075, lean=.48, n=(.24, .14), f=(.20, .16), nf=(.27, 0), ff=(.33, 0), head=.55), t, 1); c.restore()
    else: g = ease(seg(t, 38.1, 38.45)); u = eout(seg(t, 39.05, 39.5)); rm(lerp(130, 60, u), lerp(-190, -250, u), lerp(1.75, 1.45, u)); X = lerp(330, 190, g); J = you_(c, -60, 60, blend(P(hip=.075, lean=.40, n=(.30, .02), f=(.20, .16), nf=(.27, 0), ff=(.33, 0), head=.10), P(STAND, n=(.32, .16), lean=.08), u), t, 1); kid(c, X, 50, P(STAND, lean=lerp(0, -.16, u), n=(.36, lerp(.10, -.06, u)), head=-.05), t, -1); c.restore()
def s_again(c, t):
    k = (t - 39.55)/BT
    if k < 1.6: desk(c, t, 'night', 1., 560, -240, lerp(1.4, 1.5, k/1.6), P(KSIT, head=-.1), 14, 3, lab=False); c.restore()
    elif k < 3.2: paper(c, t, 39.55 + 1.6*BT, None)
    else: paper(c, t, 39.55 + 3.0*BT, 'PASSED', 39.55 + 3.6*BT); flash(c, t, 39.55 + 3.6*BT, .3, .12); burst(c, W/2, H/2, t, 39.55 + 3.6*BT, (1, .9, .5, 1), 900, 26, 3, .4)
# ----- the cockpit
def sky_(c, t, mode, u, hy, bank=0.):
    if mode == 'run':
        vgrad(c, -1400, -1200, 2800, 1200 + hy, [(0, rgb('#27356e')), (.6, rgb('#c96a86')), (1, rgb('#ffc98a'))]); circ(c, 0, hy - 40, 90, (1, .95, .78, 1)); shade(c, 0, hy - 40, 700, (1, .85, .55), .6); vgrad(c, -1400, hy, 2800, 1200, [(0, rgb('#5a5f4a')), (1, rgb('#2c3428'))]); poly(c, [(-34, hy), (34, hy), (1500, hy + 900), (-1500, hy + 900)], rgb('#3a3f4e')); [poly(c, [(-3 - 60*v*v, hy + 900*v*v), (3 + 60*v*v, hy + 900*v*v), (4 + 60*w_*w_, hy + 900*w_*w_), (-4 - 60*w_*w_, hy + 900*w_*w_)], W1) for v, w_ in [(((i/9. + u) % 1.), ((i/9. + u) % 1.) + .045) for i in range(9)]]; [circ(c, sg*(36 + 1470*v*v), hy + 900*v*v, 3 + 15*v, GOLD if sg > 0 else (.7, .9, 1, 1)) for sg in (-1, 1) for v in [((i/12. + u) % 1.) for i in range(12)]]
    else:
        vgrad(c, -1400, -1200, 2800, 1200 + hy, [(0, rgb('#3f74c8')), (.55, rgb('#8fb6ea')), (1, rgb('#ffe2ac'))]); shade(c, 160, hy - 60, 1000, (1, .92, .65), .75); circ(c, 160, hy - 60, 104, (1, .98, .86, 1)); vgrad(c, -1400, hy, 2800, 1300, [(0, rgb('#ffe6c0')), (.3, rgb('#dfe6f8')), (1, rgb('#8fa6d6'))]); r = random.Random(4)
        for i in range(34): v = ((i*.0294 + u*.26) % 1.); s_ = .15 + 1.6*v; X = r.uniform(-1500, 1500)*(.5 + v); Y = hy + 24 + 560*v*v; [circ(c, X + 90*s_*j, Y + 12*s_*abs(j), (74 - 14*abs(j))*s_, mixc(rgb('#ffe9cc'), W1, v)) for j in (-2, -1, 0, 1, 2)]
def cockpit(c, t, mode, u, hy, yp=None, kp=None, kid_=True, z=1., cx=0, cy=0, a=1., paper_=False, thr=0.):
    """from behind the two seats"""
    view(c, t, cx, cy, z, .022*math.sin(t*1.3) if mode == 'sky' else 0., 8); c.save(); shp_ = [(-900, -420), (900, -420), (1010, 110), (-1010, 110)]; c.move_to(*shp_[0]); [c.line_to(*p) for p in shp_[1:]]; c.close_path(); c.clip(); sky_(c, t, mode, u, hy); c.restore(); F_ = rgb('#26314c'); poly(c, [(-1700, -1100), (1700, -1100), (1700, -420), (-1700, -420)], F_); poly(c, [(-1700, -430), (-900, -430), (-1010, 120), (-1700, 120)], F_); poly(c, [(1700, -430), (900, -430), (1010, 120), (1700, 120)], F_); shp(c, [(-22, -424), (22, -424), (30, 112), (-30, 112)], F_, 10); ln(c, shp_, 14, INK, True)
    [box(c, -560 + 112*i, -560, 74, 34, (.10, .13, .22, 1), 6, INK, 6) for i in range(11)]; [circ(c, -523 + 112*i, -543, 9, (GOLD, rgb('#6fd39a'), rgb('#4fb4ff'))[i % 3]) for i in range(11)]
    poly(c, [(-1700, 90), (1700, 90), (1700, 1200), (-1700, 1200)], mixc(F_, (0, 0, 0, 1), .3)); shp(c, [(-1060, 100), (1060, 100), (1180, 640), (-1180, 640)], rgb('#1b2338'), 13); [(circ(c, X, 230, 76, INK), circ(c, X, 230, 64, rgb('#0e1628')), ln(c, [(X, 230), (X + 48*math.cos(-2.4 + 2.6*thr + .3*i + .04*math.sin(t*20)), 230 + 48*math.sin(-2.4 + 2.6*thr + .3*i))], 9, (GOLD, rgb('#6fd39a'), W1)[i % 3])) for i, X in enumerate((-820, -640, -460, 460, 640, 820))]; box(c, -300, 150, 600, 170, rgb('#0e1628'), 14, INK, 9); ln(c, [(-270, 235 + 10*math.sin(t*2)), (270, 235 - 10*math.sin(t*2))], 9, rgb('#6fd39a')); [box(c, X, 380 - 90*thr, 50, 130, rgb('#c3cde0'), 10, INK, 8) for X in (-70, 20)]
    for X, on in ((-520, True), (520, kid_ or paper_)): ln(c, [(X - 105, 250), (X - 80, 330), (X + 80, 330), (X + 105, 250)], 40, INK); ln(c, [(X - 105, 250), (X - 80, 330), (X + 80, 330), (X + 105, 250)], 26, rgb('#8d9bbb'))
    def back_(X, h_, col, lab, hd, who, a_=1.):
        if a_ < 1: c.push_group()
        e = talk(who, t); hx, hy_ = X + 70*hd, h_ - 14*e + 5*math.sin(t*2 + X); ln(c, [(X, h_ + 130), (X, 640)], 84, INK); ln(c, [(X, h_ + 130), (X, 640)], 66, col)
        for sg in (-1, 1): A_ = [(X, h_ + 142), (X + sg*84, h_ + 164), (X + sg*122, h_ + 262)]; ln(c, A_, 66, INK); ln(c, A_, 50, col)
        ln(c, [(X, h_ + 134), (X, 640)], 64, col)
        who == 1 and [ln(c, [(X + sg*(46 + 16*i), h_ + 176 + 5*i), (X + sg*(56 + 16*i), h_ + 142 + 5*i)], 9, GOLD) for sg in (-1, 1) for i in range(3)]; R = 92 if who == 1 else 84; circ(c, hx, hy_ + 26, R + 8, INK); circ(c, hx, hy_ + 26, R, col); shade(c, hx - 24, hy_ - 4, R*.8, (1, 1, 1), .22); lab and text(c, lab, hx, hy_ - 96, 46, W1 if who == 1 else rgb('#ffe6a0'), sp=3)
        if a_ < 1: c.pop_group_to_source(); c.paint_with_alpha(a_)
    back_(-520, 6, WHITE, 'YOU', yp or 0, 1); [box(c, X - 190, 330, 380, 420, rgb('#39476b'), 60, INK, 14) for X in (-520, 520)]; [box(c, X - 170, 344, 340, 30, (1, 1, 1, .10), 14) for X in (-520, 520)]
    if kid_ and a > .02: back_(520, 96, KC, KN_, kp or 0, 0, a); box(c, 330, 420, 380, 420, rgb('#39476b'), 60, INK, 14)
    if paper_ > .02: pplane(c, 530, 296, 1.5*paper_, -.28)
def plane(c, x, y, s, rot, t, gear=1., prop=0.):
    """the airliner, nose to the right"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    if gear > .02: [(ln(c, [(X, 90), (X - 10, 90 + 100*gear)], 26, INK), ln(c, [(X, 90), (X - 10, 90 + 100*gear)], 14, rgb('#9fb0cc')), circ(c, X - 10, 90 + 118*gear, 40, INK), circ(c, X - 10, 90 + 118*gear, 18, rgb('#7f8dab'))) for X in (520, -110, -10)]
    shp(c, [(-760, -60), (-900, -390), (-760, -390), (-560, -90)], rgb('#ffb92e'), 14); c.move_to(-860, -30); c.curve_to(-700, -110, -500, -118, 0, -118); c.line_to(520, -118); c.curve_to(700, -112, 800, -30, 830, 20); c.curve_to(800, 80, 640, 112, 460, 112); c.line_to(-360, 112); c.curve_to(-560, 100, -760, 30, -860, -30); c.close_path(); c.set_source_rgba(*rgb('#f4f7fd')); c.fill_preserve(); c.set_source_rgba(*INK); c.set_line_width(15); c.stroke(); poly(c, [(-820, -22), (815, 20), (820, 44), (-640, 60)], rgb('#ffb92e')); [box(c, -480 + 82*i, -66, 40, 48, rgb('#6fb0e6'), 14, INK, 6) for i in range(12)]; shp(c, [(622, -84), (712, -58), (742, -20), (622, -20)], rgb('#6fb0e6'), 9); shp(c, [(120, 40), (-60, 46), (-420, 300), (-300, 300)], rgb('#cfd9ec'), 13); shp(c, [(-700, -50), (-800, -40), (-960, 60), (-880, 60)], rgb('#cfd9ec'), 11); box(c, -170, 130, 230, 100, rgb('#8d9bbb'), 44, INK, 11); circ(c, 60, 180, 48, INK); circ(c, 60, 180, 34, rgb('#39476b')); c.restore()
LO = b2(4)
def s_ready(c, t):
    if t < 46.35: q = (t - 42.9)/3.4; cockpit(c, t, 'run', 0., -50, 0, 0, z=lerp(.74, 1.12, ease(q)), cx=lerp(-120, 60, ease(q)), cy=lerp(-90, 10, ease(q)), thr=-.4 + .4*ease(seg(t, 43, 44.6))); c.restore()
    elif t < 47.3: q = (t - 46.35)/.95; cockpit(c, t, 'run', 0., -50, .5*ease(seg(t, 46.8, 47.2)), -.55*ease(seg(t, 46.35, 46.6)), z=lerp(1.35, 1.42, q), cx=430, cy=70); c.restore()
    else: q = (t - 47.3)/1.; cockpit(c, t, 'run', 0., -50, .55*(1 - ease(seg(t, 47.85, 48.1))), -.55, z=lerp(1.35, 1.42, q), cx=-420, cy=90, thr=.3*ease(seg(t, 47.9, D2))); c.restore()
def s_off(c, t):
    k = (t - D2)/BT; q = t - D2
    if k < 2: sh = 5 + 7*k; cockpit(c, t, 'run', .5*q*q*1.5 + .35*q, -50 + 14*k, 0, 0, z=1.0 + .04*k, cx=sh*math.sin(t*61), cy=sh*.7*math.cos(t*53), thr=eout(seg(k, 0, .5))); c.restore(); spd(c, t, .12*k)
    elif k < 6:                                              # outside: the wheels leave the ground
        X = 1500*(q - 2*BT); u = max(0, t - LO); alt = 210*u*u + 60*u; rot = -.20*ease(seg(t, LO - .25, LO + .6)); z = lerp(.62, .50, seg(k, 2, 6)); sx, sy = shk(t, LO, 16, 5); cx, cy = X + 160 + sx, -260 - alt*.62 + sy; view(c, t, cx, cy, z); land(c, 'rise', cx, z, H/2 + (-60 - cy)*z); x0, x1 = cx - W/2/z - 300, cx + W/2/z + 300; vgrad(c, x0, -60, x1 - x0, 1600, [(0, rgb('#b08a56')), (.14, rgb('#5f6148')), (1, rgb('#20261f'))]); box(c, x0, 20, x1 - x0, 230, rgb('#3a3f4e'), 0, INK, 8); [box(c, x_, 128, 210, 18, W1) for x_ in np.arange(math.floor(x0/460)*460, x1, 460)]; [circ(c, x_, 14, 13, GOLD) for x_ in np.arange(math.floor(x0/300)*300, x1, 300)]; shade(c, X, 160, 700, (0, 0, 0), .4*math.exp(-u*2), ry=36); plane(c, X, -40 - alt, 1., rot, t, 1 - .9*ease(seg(t, LO + .5, LO + 1.3))); [dust(c, X - 60*j, 120, t, LO - .05*j, 14, j, (.9, .85, .8, 1), 150) for j in range(3)]; c.restore(); spd(c, t, .28)
    else: s_sky(c, t)
def s_sky(c, t):
    q = t - b2(6)
    if t < 54.15: up = eout(seg(t, b2(6), b2(6) + .5)); cockpit(c, t, 'sky', q, lerp(140, 10, up), .3*seg(t, 53.4, 53.8), -.10 + .10*math.sin(t*9)*talk(0, t), z=lerp(.92, 1.0, q/2)); shade(c, W/2 + 160, H*.45, 1200, (1, .95, .75), .30*(1 - .6*up)); c.restore(); c.set_source_rgba(1, .97, .9, 1 - eout(seg(t, b2(6), b2(6) + .55))); c.paint()
    elif t < 55.45: cockpit(c, t, 'sky', q, 10, .55, -.3, z=1.42, cx=-400, cy=80); c.restore()
    elif t < 57.0: cockpit(c, t, 'sky', q, 10, .55, -.55, z=lerp(1.42, 1.5, (t - 55.45)/1.5), cx=420, cy=100); c.restore()
    elif t < 58.7: a = 1 - ease(seg(t, 57.05, 57.75)); cockpit(c, t, 'sky', q, 10, .55 - .2*seg(t, 58, 58.6), -.5, z=lerp(1.18, 1.3, ease((t - 57)/1.7)), cx=lerp(100, 240, ease((t - 57)/1.7)), cy=90, a=a, paper_=1 - a); shade(c, 520, 300, 420, (1, .92, .62), .35*(1 - a)); c.restore()
    else: q2 = t - 58.7; view(c, t, 0, 0, 1.); c.translate(0, 0); sky_(c, t, 'sky', q, 120); plane(c, -500 + 420*q2, -120 - 60*q2, .52, -.10, t, 0.); pplane(c, 330 + 430*q2, -300 - 74*q2, 1.0, -.22 + .05*math.sin(t*6)); c.restore()
SH = [(-1, s_talk1), (8.1, s_talk2), (16.1, s_bike), (19.40, s_and), (20.0, s_bike), (21.6, s_wait), (D1, s_work), (b1(13), s_fail), (39.55, s_again), (42.9, s_ready), (D2, s_off)]
draw = timed(shots(SH)); ED.HITS = [D1, LO]; ED.BEAT = BT; ED.DROP = D1; ED.END = b1(12.5); ED.SPEED = lambda t: 0.
if __name__ == "__main__":
    m = sys.argv[1]
    if m == 'pv':
        T = [float(x) for x in sys.argv[2].split(',')]; n = int(sys.argv[3]) if len(sys.argv) > 3 else 4; w = 1920//n; ims = []
        for t in T: im = cv2.resize(s2.frame(draw, t), (w, w*9//16), interpolation=cv2.INTER_AREA); cv2.putText(im, f'{t:.1f}', (5, 18), 0, .55, (0, 255, 255), 2); ims.append(im)
        while len(ims) % n: ims.append(np.zeros_like(ims[0]))
        cv2.imwrite('/tmp/pv.jpg', np.vstack([np.hstack(ims[i:i + n]) for i in range(0, len(ims), n)]), [1, 88])
    if m == 'go': render(draw, DUR, '/home/claude/neon2/out3/T_v.mp4'); print('video ok')
