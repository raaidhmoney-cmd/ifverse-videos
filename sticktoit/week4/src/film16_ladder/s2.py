"""Stick To It engine 2: one continuous world, parallax layers, gliding camera, IK stick figures, impact FX."""
import math, random, subprocess, os, sys
import numpy as np, cv2, cairocffi as cairo
cv2.setNumThreads(1)
from multiprocessing import Process
sys.path.insert(0, '/home/claude/neon')
W, H, FPS = 1080, 1920, 60
PI = math.pi
def rgb(h, a=1.0):
    h = h.lstrip('#'); return tuple(int(h[i:i+2], 16) / 255 for i in (0, 2, 4)) + (a,)
def clamp(v, a=0., b=1.): return a if v < a else b if v > b else v
def ease(u): u = clamp(u); return u * u * (3 - 2 * u)
def eout(u): u = clamp(u); return 1 - (1 - u) ** 3
def ein(u): u = clamp(u); return u ** 3
def back(u): u = clamp(u); s = 1.7; return 1 + (s + 1) * (u - 1) ** 3 + s * (u - 1) ** 2
def seg(t, a, b): return clamp((t - a) / (b - a)) if b > a else float(t >= a)
def lerp(a, b, u): return a + (b - a) * u
def mixc(a, b, u): return tuple(lerp(p, q, u) for p, q in zip(a, b))
def K(t, keys, f=ease):
    """keyframes [(t, v[, easing])] ; v number or tuple"""
    if t <= keys[0][0]: return keys[0][1]
    for k0, k1 in zip(keys, keys[1:]):
        if t < k1[0]:
            g = k1[2] if len(k1) > 2 else f
            u = g((t - k0[0]) / (k1[0] - k0[0]))
            return tuple(lerp(p, q, u) for p, q in zip(k0[1], k1[1])) if isinstance(k0[1], tuple) else lerp(k0[1], k1[1], u)
    return keys[-1][1]
lin = lambda u: u
def smooth(keys):
    """monotone-ish Catmull-Rom path through keys: no stop at each key, so the camera glides"""
    T = [k[0] for k in keys]; V = [k[1] if isinstance(k[1], tuple) else (k[1],) for k in keys]; n = len(T); d = len(V[0])
    M = []
    for i in range(n):
        row = []
        for j in range(d):
            if i in (0, n - 1): row.append(0.); continue
            a = (V[i][j] - V[i-1][j]) / (T[i] - T[i-1]); b = (V[i+1][j] - V[i][j]) / (T[i+1] - T[i])
            row.append(0. if a * b <= 0 else 2 * a * b / (a + b))
        M.append(row)
    def f(t):
        if t <= T[0]: r = V[0]
        elif t >= T[-1]: r = V[-1]
        else:
            i = max(k for k in range(n) if T[k] <= t); h = T[i+1] - T[i]; u = (t - T[i]) / h
            a, b, c_, e = 2*u**3 - 3*u*u + 1, u**3 - 2*u*u + u, -2*u**3 + 3*u*u, u**3 - u*u
            r = tuple(a*V[i][j] + b*h*M[i][j] + c_*V[i+1][j] + e*h*M[i+1][j] for j in range(d))
        return r if d > 1 else r[0]
    return f

# ---------- drawing helpers ----------
def surf(w, h): s = cairo.ImageSurface(cairo.FORMAT_ARGB32, int(w), int(h)); return s, cairo.Context(s)
def poly(c, pts, col, close=True):
    c.set_source_rgba(*col); c.move_to(*pts[0])
    for p in pts[1:]: c.line_to(*p)
    if close: c.close_path(); c.fill()
def rr(c, x, y, w, h, r):
    r = min(r, w / 2, h / 2); c.new_sub_path(); c.arc(x+w-r, y+r, r, -PI/2, 0); c.arc(x+w-r, y+h-r, r, 0, PI/2); c.arc(x+r, y+h-r, r, PI/2, PI); c.arc(x+r, y+r, r, PI, 1.5*PI); c.close_path()
def box(c, x, y, w, h, col, r=0, line=None, lw=5):
    (rr(c, x, y, w, h, r) if r else c.rectangle(x, y, w, h)); c.set_source_rgba(*col)
    if line: c.fill_preserve(); c.set_source_rgba(*line); c.set_line_width(lw); c.stroke()
    else: c.fill()
def circ(c, x, y, r, col): c.new_sub_path(); c.arc(x, y, max(r, .1), 0, 2*PI); c.set_source_rgba(*col); c.fill()
def vgrad(c, x, y, w, h, stops):
    g = cairo.LinearGradient(0, y, 0, y + h)
    for s, col in stops: g.add_color_stop_rgba(s, *col)
    c.set_source(g); c.rectangle(x, y, w, h); c.fill()
def shade(c, x, y, r, col, a, ry=None):
    c.save(); c.translate(x, y); c.scale(1, (ry or r) / r); g = cairo.RadialGradient(0, 0, 0, 0, 0, r)
    g.add_color_stop_rgba(0, *col[:3], a); g.add_color_stop_rgba(.55, *col[:3], a * .35); g.add_color_stop_rgba(1, *col[:3], 0)
    c.set_source(g); c.arc(0, 0, r, 0, 2*PI); c.fill(); c.restore()
def text(c, s, x, y, size, col=(1, 1, 1, 1), font="Montserrat", sp=2, out=0.16, a=1., rot=0., scale=1., align=.5):
    if a <= .01 or not s: return
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(scale, scale)
    c.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if font != "Anton" else cairo.FONT_WEIGHT_NORMAL); c.set_font_size(size)
    adv = [c.text_extents(ch)[4] + sp for ch in s]; px = -(sum(adv) - sp) * align
    c.new_path()
    for ch, ad in zip(s, adv): c.move_to(px, 0); c.text_path(ch); px += ad
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    if out: c.set_source_rgba(.02, .02, .05, a * .92); c.set_line_width(size * out * 2); c.stroke_preserve()
    c.set_source_rgba(*col[:3], col[3] * a); c.fill(); c.restore()

# ---------- figure ----------
WHITE = rgb('#f7f8fc'); INK = rgb('#0b0d16')
def ik(a, b, l1, l2, bend):
    dx, dy = b[0]-a[0], b[1]-a[1]; d = max(1e-3, math.hypot(dx, dy)); L = (l1 + l2) * .999
    if d > L: b = (a[0] + dx/d*L, a[1] + dy/d*L); dx, dy, d = b[0]-a[0], b[1]-a[1], L
    q = clamp((l1*l1 + d*d - l2*l2) / (2*l1*d), -1, 1); h = l1 * math.sqrt(1 - q*q)
    return (a[0] + dx/d*l1*q - dy/d*h*bend, a[1] + dy/d*l1*q + dx/d*h*bend), b
# pose units = body height. x forward, y up from the ground under the hip for feet; hands relative to the shoulder (y down +)
STAND = dict(hip=.46, lean=.04, head=0., n=(.05, .33), f=(.0, .33), nf=(.05, 0.), ff=(-.05, 0.), rot=0., hx=0.)
def P(base=None, **k): d = dict(base or STAND); d.update(k); return d
def blend(a, b, u):
    if u <= 0: return a
    if u >= 1: return b
    return {k: (tuple(lerp(p, q, u) for p, q in zip(a[k], b[k])) if isinstance(a[k], tuple) else lerp(a[k], b[k], u)) for k in a}
def seq(t, keys):
    """pose keyframes [(t, pose, easing?)] ; a pose may be a function of t"""
    ev = lambda p: p(t) if callable(p) else p
    if t <= keys[0][0]: return ev(keys[0][1])
    for k0, k1 in zip(keys, keys[1:]):
        if t < k1[0]:
            g = k1[2] if len(k1) > 2 else ease
            return blend(ev(k0[1]), ev(k1[1]), g((t - k0[0]) / (k1[0] - k0[0])))
    return ev(keys[-1][1])
def gait(dist, h, run=False, lean=None, power=1.):
    """foot-planted walk/run: dist = distance travelled (px)"""
    D = (1.75 if run else .92) * h; ph = (dist / D) % 1.0; st = .30 if run else .55; S = D * st / h; lift = .26 if run else .09
    def foot(p):
        p %= 1.
        if p < st: return (S/2 - S*p/st, 0.)
        u = (p - st) / (1 - st); e = u*u*(3-2*u)
        return (-S/2 + S*e, lift * math.sin(PI*u) ** .8 * (1.15 - .4*u))
    a, b = foot(ph), foot(ph + .5); sw = math.cos(2*PI*ph)
    bob = abs(math.sin(2*PI*ph + (.5 if run else 0)))
    if run:
        return P(hip=.435 + .035*bob, lean=.26 if lean is None else lean, n=(.02 - .24*sw, .17 - .09*max(0, -sw)), f=(.02 + .24*sw, .17 - .09*max(0, sw)), nf=a, ff=b, head=-.08)
    return P(hip=.445 + .012*bob, lean=.06 if lean is None else lean, n=(.02 - .15*sw*power, .31), f=(.02 + .15*sw*power, .31), nf=a, ff=b)
def keep_in(c, s, x, y, size, sp=3, m=30, font="Montserrat"):
    """a name is never cut by the edge of the picture while the head under it is visible"""
    X, Y = c.user_to_device(x, y); k = math.hypot(*c.user_to_device_distance(1, 0)); c.save(); c.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size); w = sum(c.text_extents(q)[4] + sp for q in s)*k/2 + m; c.restore()
    if 2*w > W: return x
    X2 = max(X, w) if X >= 0 else w + 3*X if X > -w else X
    if X2 == X: X2 = min(X, W - w) if X <= W else W - w + 3*(X - W) if X < W + w else X
    return x + (X2 - X)/k
def man(c, x, y, h, p, face=1, col=WHITE, label=None, lab_col=None, a=1., lw=.058, far=None, lsize=None, eyes=None, prop=None, outline=True, lab_dy=0, armband=None):
    """x,y = ground point under the hip. returns joints in world px"""
    far = far or (col if 'kb' in p else mixc(col, (.30, .32, .42, 1), .55)); w = h * lw
    hip = (p['hx']*h, -p['hip']*h); T = .30*h; ln = p['lean']
    sh = (hip[0] + math.sin(ln)*T, hip[1] - math.cos(ln)*T); hr = .083*h; hd = ln*.6 + p['head']
    head = (sh[0] + math.sin(hd)*hr*1.35, sh[1] - math.cos(hd)*hr*1.35)
    s0 = (lerp(hip[0], sh[0], .9), lerp(hip[1], sh[1], .9)); AL, LL = .185*h, .238*h
    def arm(q): return ik(s0, (s0[0] + q[0]*h, s0[1] + q[1]*h), AL, AL, p['ab'] if 'ab' in p and q is p['n'] else -p['ab'] if 'ab' in p else 1)
    def leg(q): return ik(hip, (hip[0] + q[0]*h, -q[1]*h), LL, LL, p['kb'] if 'kb' in p and q is p['nf'] else -p['kb'] if 'kb' in p else -1)
    (ne, nh), (fe, fh), (nk, nft), (fk, fft) = arm(p['n']), arm(p['f']), leg(p['nf']), leg(p['ff'])
    c.save(); c.translate(x, y); c.scale(face, 1)
    if p['rot']: c.translate(hip[0], hip[1]); c.rotate(p['rot']); c.translate(-hip[0], -hip[1])
    if a < 1: c.push_group()
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    def limb(pts, cc, ww=w):
        c.new_path(); c.move_to(*pts[0]); [c.line_to(*q) for q in pts[1:]]
        if outline: c.set_source_rgba(*INK); c.set_line_width(ww + max(5, h*.014)); c.stroke_preserve()
        c.set_source_rgba(*cc); c.set_line_width(ww); c.stroke()
        if outline and h > 200:                              # light from the upper left, soft shade on the lower right
            lum = cc[0]*.3 + cc[1]*.59 + cc[2]*.11; o = ww*.25; c.set_line_width(ww*.44)
            sh_ = (.36, .42, .62, .24) if lum > .8 else (0, 0, .03, .20); c.set_source_rgba(*sh_); c.move_to(pts[0][0] + o, pts[0][1] + o*.6); [c.line_to(q[0] + o, q[1] + o*.6) for q in pts[1:]]; c.stroke()
            if lum <= .8: c.set_source_rgba(1, 1, 1, .15); c.set_line_width(ww*.36); c.move_to(pts[0][0] - o, pts[0][1] - o*.6); [c.line_to(q[0] - o, q[1] - o*.6) for q in pts[1:]]; c.stroke()
    toe = .055*h
    def lg(k, f, cc, q): limb([hip, k, f, (f[0] + (toe if 'kb' not in p or f[0] > hip[0] else -toe)*math.cos(q), f[1] - toe*math.sin(q))], cc)
    lg(fk, fft, far, -min(.9, p['ff'][1]*4)); limb([s0, fe, fh], far)
    limb([hip, sh], col, w*1.18); lg(nk, nft, col, -min(.9, p['nf'][1]*4))
    if outline: circ(c, *head, hr + max(2.5, h*.007), INK)
    circ(c, *head, hr, col)
    if outline and h > 200:
        lum = col[0]*.3 + col[1]*.59 + col[2]*.11; g = cairo.RadialGradient(head[0] - hr*.35, head[1] - hr*.4, hr*.15, head[0], head[1], hr)
        g.add_color_stop_rgba(0, 1, 1, 1, .0 if lum > .8 else .34); g.add_color_stop_rgba(.55, 1, 1, 1, 0); g.add_color_stop_rgba(.62, .30, .36, .58, 0); g.add_color_stop_rgba(1, .30, .36, .58, .42 if lum > .8 else .30); c.set_source(g); c.arc(*head, hr, 0, 2*PI); c.fill()
    if eyes:
        for ex in (.25, .65): 
            c.set_source_rgba(*eyes); c.set_line_width(hr*.2); c.move_to(head[0] + hr*(ex-.16), head[1] - hr*.22); c.line_to(head[0] + hr*(ex+.14), head[1] - hr*.02); c.stroke()
    if prop: prop(c, nh, fh, head)
    limb([s0, ne, nh], col)
    if a < 1: c.pop_group_to_source(); c.paint_with_alpha(a)
    m = c.get_matrix(); c.restore()
    if label and abs(p['rot']) < 1.1: lx_, ly_, ls_ = x + face*head[0]*(0 if p['rot'] else 1), y + head[1] - hr*1.75 + lab_dy, lsize or h*.066; text(c, label, keep_in(c, label, lx_, ly_, ls_), ly_, ls_, lab_col or (1, 1, 1, 1), sp=3, a=a)
    f = lambda q: (x + face*q[0], y + q[1])
    return dict(head=f(head), nh=f(nh), fh=f(fh), sh=f(sh), hip=f(hip), nf=f(nft), ff=f(fft))
def shadow(c, x, y, h, a=.45): shade(c, x, y + 4, h*.26, (0, 0, 0), a, ry=h*.035)

# ---------- fx (deterministic) ----------
def burst(c, x, y, t, t0, col=(1, .95, .8, 1), R=260, n=14, seed=0, life=.38):
    u = (t - t0) / life
    if not 0 <= u < 1: return
    r = random.Random(seed); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(n):
        an = 2*PI*i/n + r.uniform(-.15, .15); L = R * r.uniform(.6, 1.15); e = eout(u)
        c.set_source_rgba(*col[:3], (1-u)); c.set_line_width(9 * (1-u) + 1)
        c.move_to(x + math.cos(an)*L*max(0, e-.35), y + math.sin(an)*L*max(0, e-.35)); c.line_to(x + math.cos(an)*L*e, y + math.sin(an)*L*e); c.stroke()
    if u < .12: circ(c, x, y, R*.13*(1-u*6), (1, 1, 1, .85))
    c.new_sub_path(); c.arc(x, y, R*.9*eout(u), 0, 2*PI); c.set_source_rgba(*col[:3], .5*(1-u)); c.set_line_width(7*(1-u)+.5); c.stroke()
def dust(c, x, y, t, t0, n=10, seed=0, col=(.75, .66, .6, 1), R=90, life=.8, vx=0., a=.4):
    u = (t - t0) / life
    if not 0 <= u < 1: return
    r = random.Random(seed)
    for i in range(n):
        dx = r.uniform(-1, 1)*R*1.3*eout(u) + vx*u; dy = -r.uniform(.1, 1)*R*.7*eout(u); circ(c, x+dx, y+dy, r.uniform(.12, .32)*R*(.5+u*.8), (*col[:3], a*(1-u)**1.5))
def debris(c, x, y, t, t0, n=16, seed=0, col=(.8, .8, .85, 1), v=900, size=26, ground=None, life=1.4, dirx=.6, g=2400):
    u = t - t0
    if not 0 <= u < life: return
    r = random.Random(seed)
    for i in range(n):
        vx = v*(dirx + r.uniform(-.7, .7)); vy = -v*r.uniform(.2, 1.1); px = x + vx*u; py = y + r.uniform(-90, 90) + vy*u + .5*g*u*u
        if ground is not None: py = min(py, ground - 6)
        s = size*r.uniform(.4, 1.15); c.save(); c.translate(px, py); c.rotate(r.uniform(0, 6) + (u*r.uniform(-12, 12) if ground is None or py < ground-7 else 0))
        k = r.uniform(.7, 1.1); c.rectangle(-s/2, -s*.32, s, s*.64); c.set_source_rgba(min(1, col[0]*k), min(1, col[1]*k), min(1, col[2]*k), clamp((life-u)*3)); c.fill_preserve(); c.set_source_rgba(*INK[:3], clamp((life-u)*3)); c.set_line_width(3); c.stroke(); c.restore()
def shaker(hits):
    """hits [(t, amp)] -> f(t) = (dx, dy)"""
    def f(t):
        x = y = 0.
        for t0, A in hits:
            d = t - t0
            if 0 <= d < .7: k = A*math.exp(-d*7); x += k*math.sin(d*62); y += k*math.cos(d*51)
        return x, y
    return f

# ---------- frame / render ----------
_v = None
def finish(s, warm=1.0):
    global _v
    a = np.frombuffer(s.get_data(), np.uint8).reshape(H, W, 4)[:, :, :3]
    if _v is None:
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); d = np.sqrt(((xx - W/2)/(W*.80))**2 + ((yy - H*.5)/(H*.72))**2)
        m = np.clip(1.10 - .55*d*d, .5, 1.); _v = cv2.merge([(m*255).astype(np.uint8)]*3)
        x = np.arange(256)/255.; _v = (_v, np.clip((x + .10*(x - .5)*(1 - abs(2*x-1)))*255*1.0, 0, 255).astype(np.uint8))
    return cv2.LUT(cv2.multiply(a, _v[0], scale=1/255.), _v[1])
class ED:                                                    # set by each film
    HITS = []; SOFT = []; BEAT = None; DROP = None; END = 999; SPEED = None; FG = None; CAM = None; NOBLUR = []
def warp(t):
    """time nearly stops on every hit, then catches up: the hit itself stays on the beat"""
    for h in ED.HITS:
        d = (t - h)/.30
        if -1 < d < 1: return h + .30*(.30*d + .70*d*abs(d)**1.6)
    return t
def one(draw, t):
    s, c = surf(W, H); draw(c, t)
    if ED.FG: ED.FG(c, t)
    return s
def post(a, t):
    k = 0.; r = 0.; ca = 0.
    for n, h in enumerate(ED.HITS):
        d = t - h
        if 0 <= d < .55: e = math.exp(-d*9); k += .085*e; r += (1.1 if n % 2 else -1.1)*e; ca = max(ca, 7*(1 - d/.12)) if d < .12 else ca
        elif -.30 < d < 0: k += .030*ease((d + .30)/.30)
    if ED.BEAT and ED.DROP is not None and ED.DROP <= t < ED.END: k += .011*math.exp(-((t - ED.DROP) % ED.BEAT)*14)
    if k > .0015:
        M = cv2.getRotationMatrix2D((W/2, H*.56), r, 1 + k + abs(r)*.012); a = cv2.warpAffine(a, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    if ca > .8:
        q = int(round(ca)); b_, g_, r_ = cv2.split(a); b_ = np.roll(b_, -q, 1); r_ = np.roll(r_, q, 1); a = cv2.merge([b_, g_, r_])
    return a
def frame(draw, t):
    tw = warp(t); n = 1
    if ED.SPEED and not any(a <= t < b for a, b in ED.NOBLUR):
        v = ED.SPEED(tw)/FPS; n = 4 if v > 13 else 3 if v > 7 else 1
    if n == 1: a = finish(one(draw, tw))
    else:                                                    # half-open shutter
        acc = None
        for q in range(n):
            im = np.frombuffer(one(draw, warp(t + q*.55/FPS/n)).get_data(), np.uint8).reshape(H, W, 4).astype(np.uint16); acc = im if acc is None else cv2.add(acc, im)
        m = (acc//n).astype(np.uint8); s = cairo.ImageSurface.create_for_data(bytearray(m.tobytes()), cairo.FORMAT_ARGB32, W, H); a = finish(s)
    return post(a, t)
def _part(draw, i0, i1, path):
    cv2.setNumThreads(1)
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-threads", "1", "-c:v", "libx264", "-preset", "fast", "-crf", "17", "-pix_fmt", "yuv420p", path], stdin=subprocess.PIPE)
    for i in range(i0, i1): p.stdin.write(cv2.cvtColor(frame(draw, i/FPS), cv2.COLOR_BGR2RGB).tobytes())
    p.stdin.close(); p.wait()
def render(draw, dur, out):
    out = os.path.abspath(out)
    n = round(dur*FPS); m = n//2; ps = [Process(target=_part, args=(draw, a, b, f"{out}.p{k}.mp4")) for k, (a, b) in enumerate(((0, m), (m, n)))]
    [p.start() for p in ps]; [p.join() for p in ps]
    open(out + ".txt", "w").write("".join(f"file '{out}.p{k}.mp4'\n" for k in (0, 1)))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", out + ".txt", "-c", "copy", out], check=True)
    [os.remove(f) for f in (f"{out}.p0.mp4", f"{out}.p1.mp4", out + ".txt")]
def sheet(draw, times, path, cols=6, w=300):
    ims = [cv2.resize(frame(draw, t), (w, w*9//16), interpolation=cv2.INTER_AREA) for t in times]
    for im, t in zip(ims, times): cv2.putText(im, f"{t:.1f}", (6, 22), 0, .6, (0, 255, 255), 2)
    while len(ims) % cols: ims.append(np.zeros_like(ims[0]))
    cv2.imwrite(path, np.vstack([np.hstack(ims[i:i+cols]) for i in range(0, len(ims), cols)]), [1, 86])
