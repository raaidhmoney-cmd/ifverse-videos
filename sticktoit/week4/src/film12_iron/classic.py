"""our own look, as in week 1 (Your Mind Fights Dirty): plain round-headed men, names over the heads, sharp painted sets, no blur, no whips, small captions"""
from people import *
import w as _w, s2 as _s2
SKYM = S
DOF['on'] = False; CUTS.clear()
CP = [rgb('#ff7a59'), rgb('#4fb4ff'), rgb('#ffcf5c'), rgb('#c792ff'), rgb('#6fd39a'), rgb('#ff9ab0'), rgb('#d9a06a'), rgb('#7fe0da')]
FRC = rgb('#ffb347')
_cap0 = cap
TOPCAP = [True]                                              # words sit in the clean sky, where nothing is behind them
def cap(*a, **k): pass                                      # no subtitles: the picture tells it
_fin1 = _w._fin0
_s2.finish = _fin1                                           # the week 1 finish: vignette and contrast only
def act(c, fn, **k): return fn(c)
def soft(c, x, y, h, p): p['hip'] > .02 and shadow(c, x, y, h, .42)
LS = [46.]
LBL = {}; CUZ = [1.62, -335.]
def me(c, x, y, p, f=None, face_=1, h=560, t=0., w=0., sh=True, label="YOU", col=None, **k):
    if col in LBL: label = LBL[col]
    if sh: soft(c, x, y, h, p)
    return man(c, x, y, h, alive(p, t), face_, col=col or WHITE, label=label, lsize=min(h*.066, LS[0]))
def pal(c, i, x, y, p, f=None, face_=1, h=520, t=0., a=1., label=None, sh=True):
    if sh: soft(c, x, y, h, p)
    return man(c, x, y, h, alive(p, t, i*1.3), face_, col=CP[i % 8], label=label, lab_col=mixc(CP[i % 8], W1, .55), a=a)
def buddy(c, x, y, p, f=None, face_=1, h=520, t=0., a=1., label="FRIEND", sh=True, **k):
    if sh: soft(c, x, y, h, p)
    return man(c, x, y, h, alive(p, t, 2.), face_, col=FRC, label=label, lab_col=rgb('#ffd9a0'), a=a)
ca_plain = ca
MODE = [(0, 'night'), (999, 'night')]; NOW = [0.]; ROAD = [False]
def ca(c, x, y, z, roll=0.):
    """the camera brings the painted city with it"""
    c.save(); c.identity_matrix(); m, n, u = modes(NOW[0], MODE); city(c, Cam(x, y + 370/z, z), m, n, u, road=ROAD[0]); c.restore(); c.translate(W/2, H/2); c.rotate(roll); c.scale(z, z); c.translate(-x, -y)
def timed(draw): 
    def f(c, t): NOW[0] = t; draw(c, t)
    return f
def cu(c, t, f, face_=1, head=0., z=1., x0=0, y0=0, col=None, hair=None, lean=0., prop=None, far=None, label="YOU"):
    """no faces here: the body says it. scared = shaking, hands up; angry = fists; eyes shut = head down"""
    dx, dy = hh(t, 4); c.save(); ca_plain(c, dx, CUZ[1] + dy, CUZ[0]*z); b_, o = f['b'], f['o']; sh_ = 5*math.sin(t*46) if b_ > .5 else 0
    p = P(UP, head=.55, lean=.10) if o < .2 else P(hip=.44, lean=-.10, n=(.16, -.02), f=(.10, .02), nf=(.09, 0), ff=(-.09, 0), head=-.12) if b_ > .5 else P(hip=.44, lean=.14, n=(.15, .12), f=(-.04, .22), nf=(.13, 0), ff=(-.14, 0), head=-.10) if b_ < -.5 else P(UP, head=head)
    J = me(c, sh_, 0, p, None, face_, 640, t, label=label, col=col); prop and prop(c, J); c.restore(); return J
BOYC = rgb('#ffcb3d')
def kid_(c, x, y, s=1., face_=1, t=0., f=None, p=None, label=None): return man(c, x, y, 300*s, p or STANDK, face_, col=BOYC, label=label, lab_col=rgb('#ffe6a0'), lw=.066)

# ---- nobody has a face, hair or painted shoes; a name says who it is
import kit as _kit
_kit.facefx = lambda *a, **k: None; _kit.tuft = lambda *a, **k: None
_guy0, _shoe0 = _kit.guy, _kit.shoe; SHOES = [False]
_kit.shoe = lambda c, q, h, col: _shoe0(c, q, h, col) if SHOES[0] else None
def guy(c, x, y, h, p, face_=1, **k):
    k.pop('fc', None); k.pop('hair', None); k['hk'] = .090; k['lw'] = min(k.get('lw', .06), .064)
    if k.get('col') == MAN: k['col'] = WHITE
    return _guy0(c, x, y, h, p, face_, **k)
def tagn(c, J, h, s_, col=W1): text(c, s_, J['head'][0], J['head'][1] - .150*h, min(h*.066, LS[0]), col, sp=3)
def girl(c, x, y, h, p, fc=None, face_=1, a=1., coat=rgb('#2f8f88'), label=None):
    """the woman of the first weeks: plain head, long dark hair, a coat"""
    J = _girl0(c, x, y, h, p, F(o=0., m=0.), face_, a, coat) if False else man(c, x, y, h, p, face_, col=rgb('#f3b7a0'), label=label, lab_col=rgb('#ffd8cb'), a=a)
    sx, sy = J['sh']; hx, hy = J['hip']; w_ = .10*h; c.move_to(sx - w_*.6, sy); c.line_to(sx + w_*.6, sy); c.line_to(hx + w_*1.5, hy + .13*h); c.line_to(hx - w_*1.5, hy + .13*h); c.close_path(); c.set_source_rgba(*coat[:3], a); c.fill_preserve(); c.set_source_rgba(*INK[:3], a); c.set_line_width(max(4, h*.012)); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    e, n_ = ik((sx, sy + .02*h), J['nh'], .185*h, .185*h, face_); [ln(c, [(sx, sy + .02*h), e, n_], ww, (*cc[:3], a)) for ww, cc in ((.075*h, INK), (.058*h, mixc(coat, W1, .12)))]
    q, r = J['head'], .083*h; c.new_sub_path(); c.arc(q[0] - face_*r*.10, q[1] - r*.06, r*1.08, PI*(.95 if face_ > 0 else 1.25), PI*(1.75 if face_ > 0 else 2.05)); c.curve_to(q[0] - face_*r*.2, q[1] - r*.3, q[0] - face_*r*.5, q[1] + r*.6, q[0] - face_*r*.75, q[1] + r*2.1); c.curve_to(q[0] - face_*r*1.5, q[1] + r*1.7, q[0] - face_*r*1.3, q[1] + r*.4, q[0] - face_*r*1.12, q[1]); c.close_path(); c.set_source_rgba(*rgb('#2b2238')[:3], a); c.fill_preserve(); c.set_source_rgba(*INK[:3], a); c.set_line_width(max(3, h*.010)); c.stroke(); return J
def anger(c, x, y, h, p, t, face_=1, f=None, a=1., fl=1., sh=True, lean=0., label="ANGER"):
    if h > 1500:                                             # the close shots: whole upper body instead of a face
        pass
    J = dict(head=None); s_, q = surf(8, 8); J = man(q, x, y, h, p, face_, col=ANG); r = .083*h; hx, hy = J['head']; sh and shadow(c, x, y, h, .4); fl > 0 and flame(c, hx, hy - r*.35, r*1.0, t, lean=lean*face_, tall=1.35*fl)
    return man(c, x, y, h, p, face_, col=ANG, far=mixc(ANG, (.15, 0, .05, 1), .45), label=label, lab_col=rgb('#ffb3b0'), lsize=min(h*.066, LS[0]), lab_dy=-r*1.5*fl if label else 0, eyes=(1, .93, .55, 1), lw=.075, a=a)

def slab(c, x, y, s_, rot=0., sc=1.):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(sc, sc); c.select_font_face("Anton"); c.set_font_size(76); w = sum(c.text_extents(q)[4] + 4 for q in s_) + 60; box(c, -w/2, -62, w, 124, rgb('#2a1838'), 14, INK, 9); box(c, -w/2 + 9, -53, w - 18, 14, (1, 1, 1, .08), 6); text(c, s_, 0, 28, 76, rgb('#ff5a6c'), font="Anton", sp=4, out=0); c.restore()
