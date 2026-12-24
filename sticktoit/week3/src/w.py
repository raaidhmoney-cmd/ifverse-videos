"""week 3 shared kit: people with faces in 9:16, the enemies (ANGER, FEAR, SOFA, TIME), captions, sound, runner"""
from kit import *
from scipy.signal import butter, sosfilt
from scipy.io import wavfile
_l = open('/home/claude/neon2/lust/lust.py').read()
exec(_l[_l.index('_f = open('):_l.index('# ================= THE FILM')].replace("DUR = 60.; BT = .46893; b = lambda k: 30. + k*BT", ""), globals())
RED = rgb('#ff3b3f'); GOLD = rgb('#ffcf5c'); GRN = rgb('#4fd08a'); BLU2 = rgb('#4fb4ff'); W1 = (1, 1, 1, 1); LEFT = lambda t: P(UP)
def ln(c, pts, w, col, close=False):
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgba(*col); c.set_line_width(w); c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; close and c.close_path(); c.stroke()
def shp(c, pts, col, lw=7):
    c.set_line_join(cairo.LINE_JOIN_ROUND); c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.close_path(); c.set_source_rgba(*col); c.fill_preserve(); c.set_source_rgba(*INK); c.set_line_width(lw); c.stroke()
def cap(c, t, parts, t0, t1, y=1450, size=78, w=960):
    """caption; parts = [(text, colour)]; a row that is too wide shrinks"""
    a = min(seg(t, t0, t0 + .07), 1 - seg(t, t1 - .10, t1))
    if a <= 0: return
    if isinstance(parts, str): parts = [(parts, W1)]
    c.select_font_face("Montserrat", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size); wd = [sum(c.text_extents(ch)[4] + 1.5 for ch in s_) for s_, _ in parts]; k0 = min(1, w/sum(wd)); k = k0*lerp(.84, 1, back(seg(t, t0, t0 + .18))); x = -sum(wd)/2
    for (s_, col), q in zip(parts, wd): text(c, s_, W/2 + (x + q/2)*k, y, size, col, sp=1.5, out=.09, a=a, scale=k); x += q
def shk(t, t0, a=16, d=6): q = t - t0; return (a*math.exp(-q*d)*math.sin(t*61), a*.8*math.exp(-q*d)*math.cos(t*49)) if 0 < q < 1.2 else (0, 0)
def shks(t, L): v = [shk(t, *q) for q in L]; return sum(q[0] for q in v), sum(q[1] for q in v)
def dot(c, t, x0, x1, y0, y1, n=34, col=(1, .93, .8), a=.45, up=20, seed=12):
    r = random.Random(seed)
    for i in range(n): x = r.uniform(x0, x1) + 24*math.sin(t*r.uniform(.2, .6) + i); y = y0 + (r.uniform(0, y1 - y0) - t*r.uniform(.3, 1.3)*up) % (y1 - y0); circ(c, x, y, r.uniform(1.4, 4.2), (*col, a*r.uniform(.25, 1)))
def alive(p, t, s=0.): return P(p, hip=p['hip'] + .0045*math.sin(t*2.9 + s), head=p['head'] + .022*math.sin(t*1.7 + s*2), lean=p['lean'] + .008*math.sin(t*1.3 + s)) if t else p
def me(c, x, y, p, f, face_=1, h=AH, t=0., w=0., shoes=RUN, col=None, hair=None, sh=True, **k):
    f = dict(f); f['o'] *= bl(t, .5) if t else 1; p = alive(p, t)
    if sh: shadow(c, x, y, h, .35)
    return guy(c, x, y, h, p, face_, col=col or mixc(MAN, rgb('#7d8294'), w), lw=lerp(.068, .054, w), hk=.112, fc=f, hair=hair or HAIR, shoes=shoes, **k)
def cu(c, t, f, face_=1, head=0., z=1., x0=40, y0=-1880, col=None, hair=None, lean=0., prop=None, far=None):
    """close-up of a man; z 1 = head about 500 px wide"""
    x, y = hh(t, 6); c.save(); ca(c, x0*face_ + x, y0 + y, z); f = dict(f); f['o'] *= bl(t, 1.1); J = guy(c, 0, 0, 2150, P(STAND, head=head, lean=lean), face_, col=col or MAN, lw=.068, hk=.112, fc=f, hair=hair or HAIR); prop and prop(c, J); c.restore()
# ---------- ANGER ----------
def flame(c, x, y, r, t, n=7, col=RED, lean=0., wide=1.15, tall=1.5):
    for s, cc in ((1., col), (.66, rgb('#ff8a3c')), (.36, rgb('#ffe08a'))):
        c.move_to(x - r*wide*s, y + r*.2)
        for i in range(n):
            u = (i + .5)/n; px = x + lerp(-1, 1, u)*r*wide*s; hgt = r*tall*s*(.65 + .55*math.sin(PI*u))*(1 + .26*math.sin(t*17 + i*2.3)); a = x + lerp(-1, 1, i/n)*r*wide*s; b_ = x + lerp(-1, 1, (i + 1)/n)*r*wide*s
            c.curve_to(a + (px - a)*.2, y - hgt*.45, px - r*.10 - lean*hgt*.6, y - hgt*.7, px - lean*hgt + r*.06*math.sin(t*13 + i), y - hgt*1.25); c.curve_to(px + r*.10 - lean*hgt*.5, y - hgt*.6, b_, y - hgt*.4, b_, y - r*(.35*min(1, tall) if i < n - 1 else -.2))
        c.close_path(); c.set_line_join(cairo.LINE_JOIN_ROUND)
        if s == 1.: c.set_source_rgba(*INK); c.set_line_width(r*.17); c.stroke_preserve()
        c.set_source_rgba(*cc); c.fill()
ANG = rgb('#e2262f'); ANGF = lambda **k: F(**{**dict(o=1.05, b=-1.5, m=-.5, bh=-.3, lx=.5), **k})
def anger(c, x, y, h, p, t, face_=1, f=None, a=1., fl=1., sh=True, lean=0.):
    if a < 1: c.push_group()
    if sh: shadow(c, x, y, h, .4)
    k = dict(col=ANG, far=mixc(ANG, (.15, 0, .05, 1), .45), lw=.092, hk=.128); s_, c_ = surf(8, 8); J = guy(c_, x, y, h, p, face_, **k); r = .128*h; hx, hy = J['head']; fl > 0 and flame(c, hx, hy - r*.35, r*.95, t, lean=lean*face_, tall=1.25*fl); J = guy(c, x, y, h, p, face_, fc=f or ANGF(), **k)
    if a < 1: c.pop_group_to_source(); c.paint_with_alpha(a)
    return J
# ---------- sound ----------
SR = 48000; import stk
class Snd:
    def __init__(s, dur): s.d = dur; s.N = int(dur*SR); s.S = np.zeros(s.N); s.r = np.random.default_rng(3)
    def add(s, x, t, g=1.): i = max(0, int(t*SR)); e = min(s.N, i + len(x)); e > i and s.S.__setitem__(slice(i, e), s.S[i:e] + x[:e - i]*g)
    def ev(s, k, t, g=1.): s.add(stk.SFX[k](), t, g)
    def evs(s, L): [s.ev(*q) for q in L]
    def noise(s, t0, t1, g, lo, hi, fi=.2, fo=.2): n = int((t1 - t0)*SR); x = s.r.normal(0, 1, n + 4800); x = sosfilt(butter(2, hi/(SR/2), 'low', output='sos'), sosfilt(butter(2, lo/(SR/2), 'high', output='sos'), x))[4800:]; t = np.arange(n)/SR; s.add(x*np.minimum(1, t/fi)*np.minimum(1, (t1 - t0 - t)/fo), t0, g)
    def tone(s, t0, d, f0, f1, g, shape='sin', dec=4.): t = np.arange(int(d*SR))/SR; ph = 2*np.pi*np.cumsum(np.interp(t, [0, d], [f0, f1]))/SR; x = np.sin(ph) if shape == 'sin' else np.sign(np.sin(ph))*.5 + np.sin(ph*1.5)*.3; s.add(x*np.minimum(1, t*200)*np.exp(-t*dec)*np.minimum(1, (d - t)*60), t0, g)
    def horn(s, t0, d=.5, g=.35): t = np.arange(int(d*SR))/SR; x = sum(np.tanh(3*np.sin(2*np.pi*f*t)) for f in (392, 494))/2; s.add(x*np.minimum(1, t*80)*np.minimum(1, (d - t)*40), t0, g)
    def heart(s, t, g=.9): s.tone(t, .22, 62, 48, g, dec=14); s.tone(t + .19, .2, 60, 46, g*.7, dec=14)
    def mix(s, track, off, out, gain=((0, 1.),), rms=.19, sg=.62):
        """phonk from the first frame to the last; gain = envelope that lifts the quiet parts"""
        import glob; f = glob.glob('/home/claude/neon/phonk/' + track + '*')[0]; p = subprocess.run(["ffmpeg", "-v", "quiet", "-ss", str(off), "-t", str(s.d), "-i", f, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], stdout=subprocess.PIPE).stdout; q = np.frombuffer(p, np.float32).reshape(-1, 2)[:s.N].copy()
        if len(q) < s.N: q = np.vstack([q, np.zeros((s.N - len(q), 2), np.float32)])
        q *= np.interp(np.arange(s.N)/SR, [k for k, _ in gain], [v for _, v in gain])[:, None]; q *= rms/np.sqrt((q**2).mean()); X = q + np.stack([s.S, s.S], 1)*sg; X = np.tanh(X*1.1)/np.tanh(1.1); n = int(.04*SR); X[-n:] *= np.linspace(1, 0, n)[:, None]; wavfile.write(out, SR, (np.clip(X, -1, 1)*32000).astype(np.int16)); w = q.mean(1); print('music rms/2s', [round(float(np.sqrt((w[i*SR:(i + 2)*SR]**2).mean())), 2) for i in range(0, int(s.d) - 1, 2)])
OUT = '/home/claude/neon2/out3/'; os.makedirs(OUT, exist_ok=True)
CUTS = []                                                   # [(time, kind)] kinds: 'l' 'r' 'u' whip, 'z' punch in, 'o' punch out
def _mb(a, n, ax):
    k = np.zeros((1, n) if ax == 0 else (n, 1), np.float32); k[:] = 1./n; return cv2.filter2D(a, -1, k, borderType=cv2.BORDER_REFLECT)
_post0 = s2.post
def post2(a, t):
    a = _post0(a, t)
    for t0, kd in CUTS:
        d = t - t0; A, Z = .10, .20
        if not -A < d < Z: continue
        u = 1 - ((d + A)/A) if d < 0 else 1 - eout(d/Z); u = (1 + d/A)**2.2 if d < 0 else (1 - d/Z)**2.6
        if u < .01: continue
        if kd in 'lru':
            sg = {'l': -1, 'r': 1, 'u': -1}[kd]*(1 if d < 0 else -1); ax = 1 if kd == 'u' else 0; D_ = (H if ax else W)*.42*u*sg; M = np.float32([[1, 0, 0 if ax else D_], [0, 1, D_ if ax else 0]]); a = cv2.warpAffine(a, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT); n = int(150*u)*2 + 1; a = _mb(a, n, ax) if n > 3 else a
        else:
            k = 1 + (.55*u if (d < 0) == (kd == 'z') else -.0) + (.30*u if (d >= 0) and kd == 'z' else 0) + (.30*u if d < 0 and kd == 'o' else 0); acc = np.zeros_like(a, dtype=np.uint16)
            for i in range(5): M = cv2.getRotationMatrix2D((W/2, H*.46), 0, 1 + (k - 1)*(1 - .14*i)); acc += cv2.warpAffine(a, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
            a = (acc//5).astype(np.uint8)
    return a
s2.post = post2
_one0 = s2.one
def one2(draw, t): _dof['done'] = False; return _one0(draw, t)
s2.one = one2
def shots(SH): return lambda c, t: SH[max(k for k in range(len(SH)) if t >= SH[k][0] - 1e-6)][1](c, t)
def main(draw, dur, name, snd):
    """pv t1,t2.. -> /tmp/pv.jpg ; au ; go"""
    m = sys.argv[1]; tag = name.split(' ')[0]
    if m == 'pv':
        T = [float(x) for x in sys.argv[2].split(',')] if ',' in sys.argv[2] else list(np.arange(.05, dur, float(sys.argv[2]))); n = int(sys.argv[3]) if len(sys.argv) > 3 else 8; w = 1920//n; ims = []
        for t in T: im = cv2.resize(s2.frame(draw, t), (w, w*16//9), interpolation=cv2.INTER_AREA); cv2.putText(im, f'{t:.1f}', (5, 18), 0, .55, (0, 255, 255), 2); ims.append(im)
        while len(ims) % n: ims.append(np.zeros_like(ims[0]))
        cv2.imwrite('/tmp/pv.jpg', np.vstack([np.hstack(ims[i:i + n]) for i in range(0, len(ims), n)]), [1, 88])
    if m in ('au', 'go'): snd(OUT + tag + '.wav')
    if m == 'go':
        render(draw, dur, OUT + tag + '_v.mp4')
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", OUT + tag + '_v.mp4', "-i", OUT + tag + '.wav', "-c:v", "copy", "-af", "volume=-1.2dB,alimiter=limit=0.76:level=false", "-c:a", "aac", "-b:a", "224k", "-movflags", "+faststart", OUT + name + '.mp4'], check=True); print('done', name)
# ---------- light: actors live on their own layer, so they can catch light, throw shadows and mirror in wet ground ----------
DOF = _dof = {'on': True, 'done': False, 'r': 3.2}
def soften(c, r=None):
    """blur everything painted so far (the set), so the people stand in front of it"""
    r = r or _dof['r']; q = c.get_target(); q.flush(); b_ = np.frombuffer(q.get_data(), np.uint8).reshape(H, W, 4); sm = cv2.resize(b_, (W//2, H//2), interpolation=cv2.INTER_AREA); sm = cv2.GaussianBlur(sm, (0, 0), r/2); a = cv2.resize(sm, (W, H), interpolation=cv2.INTER_LINEAR); a[:, :, 3] = 255; im = cairo.ImageSurface.create_for_data(bytearray(a.tobytes()), cairo.FORMAT_ARGB32, W, H); c.save(); c.identity_matrix(); c.new_path(); c.reset_clip() if False else None; c.set_source_surface(im, 0, 0); c.paint(); c.restore()
def act(c, fn, rim=None, d=(-6, -5), cast=None, refl=None, tint=None, sweep=None):
    """fn(c) draws the actors with the current matrix. rim colour on the side d points to; cast=(ground_y_screen, shear, squash, alpha); refl=(ground_y_screen, alpha, length)"""
    m = c.get_matrix()
    if _dof['on'] and not _dof['done']: _dof['done'] = True; soften(c)
    s, q = surf(W, H); q.set_matrix(m); r = fn(q); q.identity_matrix(); q.new_path(); c.save(); c.identity_matrix(); c.new_path()
    if cast:
        gy, sx, sy, a = cast; c.save(); c.rectangle(0, gy - 30, W, H); c.clip(); c.transform(cairo.Matrix(1, 0, sx, -sy, -sx*gy, gy + sy*gy)); c.set_source_rgba(0, 0, .02, a); c.mask_surface(s, 0, 0); c.restore()
    if refl:
        gy, a, L = refl; c.save(); c.rectangle(0, gy, W, L); c.clip(); c.push_group(); c.transform(cairo.Matrix(1, 0, 0, -1, 0, 2*gy)); c.set_source_surface(s, 0, 0); c.paint(); p = c.pop_group(); g = cairo.LinearGradient(0, gy, 0, gy + L); g.add_color_stop_rgba(0, 0, 0, 0, a); g.add_color_stop_rgba(1, 0, 0, 0, 0); c.set_source(p); c.mask(g); c.restore()
    if tint: q.set_operator(cairo.OPERATOR_ATOP); q.set_source_rgba(*tint); q.paint(); q.set_operator(cairo.OPERATOR_OVER)
    if sweep: q.set_operator(cairo.OPERATOR_ATOP); q.set_source(sweep); q.paint(); q.set_operator(cairo.OPERATOR_OVER)
    if rim:
        s2_, k = surf(W, H); k.set_source_rgba(*rim); k.paint(); k.set_operator(cairo.OPERATOR_DEST_OUT); k.set_source_surface(s, -d[0], -d[1]); k.get_source().set_extend(cairo.EXTEND_PAD); k.paint(); q.set_operator(cairo.OPERATOR_ATOP); q.set_source_surface(s2_, 0, 0); q.paint(); q.set_operator(cairo.OPERATOR_OVER)
    c.set_source_surface(s, 0, 0); c.paint(); c.restore(); return r
def mirror(c, gy, a=.35, L=520, wob=0., t=0.):
    """everything already on the frame, mirrored in wet ground below gy"""
    m = c.get_matrix(); c.save(); c.identity_matrix(); src_ = c.get_target(); src_.flush(); b_ = np.frombuffer(src_.get_data(), np.uint8).reshape(H, W, 4); L = int(min(L, H - gy, gy)); gy = int(gy)
    if L < 20: c.restore(); return
    st_ = b_[gy - L:gy][::-1].copy(); st_ = cv2.blur(st_, (5, 13))
    if wob: xs = np.tile(np.arange(W, dtype=np.float32), (L, 1)); ys = np.tile(np.arange(L, dtype=np.float32)[:, None], (1, W)); xs += (wob*np.sin(ys*.11 + t*5)*(.3 + ys/L)).astype(np.float32); st_ = cv2.remap(st_, xs, ys, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    im = cairo.ImageSurface.create_for_data(bytearray(st_.tobytes()), cairo.FORMAT_ARGB32, W, L); g = cairo.LinearGradient(0, gy, 0, gy + L); g.add_color_stop_rgba(0, 0, 0, 0, a); g.add_color_stop_rgba(1, 0, 0, 0, 0); c.set_source_surface(im, 0, gy); c.mask(g); c.restore()
def cone(c, x, y0, y1, w0, w1, col, a, dx=0):
    g = cairo.LinearGradient(x, y0, x, y1); g.add_color_stop_rgba(0, *col[:3], a); g.add_color_stop_rgba(1, *col[:3], 0); c.set_source(g); c.move_to(x - w0, y0); c.line_to(x + w0, y0); c.line_to(x + w1 + dx, y1); c.line_to(x - w1 + dx, y1); c.close_path(); c.fill()
def side(c, col, a, right=True, w=700): g = cairo.LinearGradient(W if right else 0, 0, W - w if right else w, 0); g.add_color_stop_rgba(0, *col[:3], a); g.add_color_stop_rgba(1, *col[:3], 0); c.set_source(g); c.rectangle(0, 0, W, H); c.fill()
# colour grade per film: teal shadows / warm lights, a touch of film grain
GRADE = dict(sh=(0., 0., 0.), hi=(0., 0., 0.), sat=1.08, grain=1.4); _g = {}
_fin0 = finish
def finish(s, warm=1.0):
    a = _fin0(s)
    if 'l' not in _g:
        x = np.arange(256)/255.; cv = [np.clip((x + GRADE['sh'][k]*(1 - x)**3*x*4 + GRADE['hi'][k]*x**2*(1 - x)*3)*255, 0, 255) for k in (2, 1, 0)]; _g['l'] = np.stack(cv, 1).astype(np.uint8)[None]; r = np.random.default_rng(1); _g['n'] = [cv2.resize(r.normal(0, GRADE['grain'], (H//2 + 64, W//2 + 64)).astype(np.float32), None, fx=2, fy=2) for _ in range(3)]; _g['p'] = [np.clip(n, 0, 99).astype(np.uint8)[:H, :W] for n in _g['n']]; _g['m'] = [np.clip(-n, 0, 99).astype(np.uint8)[:H, :W] for n in _g['n']]; _g['i'] = 0
    a = cv2.LUT(a, _g['l'])
    if GRADE['sat'] != 1: k = GRADE['sat']; g3 = cv2.cvtColor(cv2.cvtColor(a, cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR); a = cv2.addWeighted(a, k, g3, 1 - k, 0)
    if GRADE['grain'] > 0: i = _g['i'] = (_g['i'] + 1) % 3; a = cv2.subtract(cv2.add(a, cv2.merge([_g['p'][i]]*3)), cv2.merge([_g['m'][i]]*3))
    return a
s2.finish = finish
