"""DID WE WIN? - cinema kit: people with faces, the hall, paper, shoes, subtitles"""
import inspect
import s2; from sets import *
src = inspect.getsource(s2.man).replace("def man(", "def guy(").replace("armband=None):", "armband=None, hk=.118, fc=None, hair=None, shoes=None):") \
    .replace("hr = .083*h", "hr = hk*h").replace("*hr*1.35", "*hr*1.10") \
    .replace("    if outline: circ(c, *head, hr + max(2.5, h*.007), INK)\n", "    if hair: tuft(c, head, hr, hd, hair)\n    if outline: circ(c, *head, hr + max(2.5, h*.007), INK)\n") \
    .replace("    if prop: prop(c, nh, fh, head)\n", "    if fc: facefx(c, head, hr, hd, fc)\n    if shoes: [shoe(c, q_, h, shoes) for q_ in (fft, nft)]\n    if prop: prop(c, nh, fh, head)\n")
exec(src, globals())
YEL = rgb('#ffcb3d'); GREY = rgb('#8b8f9c'); SKIN = rgb('#eceef4')
def kc(s): return mixc(GREY, YEL, s)
def tuft(c, hd_, hr, an, col):
    c.save(); c.translate(*hd_); c.rotate(an*.5); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for ww, cc in ((.24, INK), (.13, col)):
        c.set_line_width(hr*ww); c.set_source_rgba(*cc)
        for a, l, b in ((-.42, .62, -.35), (-.02, .78, -.30), (.36, .55, -.22)): c.move_to(math.sin(a)*hr*.9, -math.cos(a)*hr*.9); c.curve_to(math.sin(a)*hr*1.15, -math.cos(a)*hr*1.25, (math.sin(a) + b*.5)*hr*1.1, -(1 + l*.7)*hr, (math.sin(a) + b)*hr, -(1 + l*.75)*hr); c.stroke()
    c.restore()
def F(**k): d = dict(o=1., lx=0., ly=0., b=0., bh=0., m=.2, mo=0., tear=0., cx=.32, sp=.33, sw=0., happy=0.); d.update(k); return d
def fmix(a, b, u): return {k: lerp(a[k], b[k], ease(u)) for k in a}
def facefx(c, head, hr, an, f):
    c.save(); c.translate(*head); c.rotate(an*.55); c.scale(hr, hr); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); o = clamp(f['o'], .0, 1.25)
    for s_ in (-1, 1):
        ex = f['cx'] + s_*f['sp']*(1 - .16*(s_ > 0)*abs(f['cx'])*2) + f['lx']*.07; ey = -.02 + f['ly']*.08
        if f['happy'] > .5: c.set_source_rgba(*INK); c.set_line_width(.085); c.new_sub_path(); c.arc(ex, ey + .10, .15, PI*1.12, PI*1.88); c.stroke()
        elif o < .16: c.set_source_rgba(*INK); c.set_line_width(.075); c.move_to(ex - .13, ey + .04); c.curve_to(ex - .05, ey + .09, ex + .05, ey + .09, ex + .13, ey + .04); c.stroke()
        else:
            c.save(); c.translate(ex, ey); c.scale(.118, .215*o); c.arc(0, 0, 1, 0, 2*PI); c.restore(); c.set_source_rgba(*INK); c.fill()
            circ(c, ex + .035 + f['lx']*.02, ey - .085*o, .042, (1, 1, 1, .95)); f['tear'] > .02 and circ(c, ex - .04, ey + .09*o, .026, (1, 1, 1, .7))
        c.set_source_rgba(*INK); c.set_line_width(.072); by = -.40 - f['bh']*.10; sl = -f['b']*.12*s_      # + = worried, - = determined
        c.move_to(ex - .15, by + sl); c.line_to(ex + .15, by - sl); c.stroke()
    mx, my = f['cx'] + f['lx']*.03, .43
    if f['mo'] > .06:
        c.save(); c.translate(mx, my + .02); c.scale(.17 + .10*max(0, f['m']), .20*f['mo']); c.arc(0, 0, 1, 0, 2*PI) if f['m'] < .3 else (c.arc(0, -.35, 1, 0, PI), c.close_path()); c.restore(); c.set_source_rgba(*rgb('#3a1420')); c.fill_preserve(); c.set_source_rgba(*INK); c.set_line_width(.05); c.stroke()
    else: c.set_source_rgba(*INK); c.set_line_width(.07); w = .17; c.move_to(mx - w, my - f['m']*.07); c.curve_to(mx - w*.4, my + f['m']*.13, mx + w*.4, my + f['m']*.13, mx + w, my - f['m']*.07); c.stroke()
    if f['tear'] > .02:
        q = f['tear']; x_ = f['cx'] + f['sp'] + .02; y0 = .20; y1 = y0 + .85*q
        c.set_source_rgba(.62, .84, 1, .85); c.set_line_width(.055); c.move_to(x_, y0); c.line_to(x_ + .03, y1); c.stroke(); circ(c, x_ + .03, y1, .060, (.72, .90, 1, .95)); circ(c, x_ + .015, y1 - .02, .02, (1, 1, 1, .9))
    if f['sw'] > 0: [circ(c, x_, y_ + f['sw']*k_*.2, .045, (.7, .88, 1, .85)) for x_, y_, k_ in ((-.45, -.35, 1), (-.62, .05, 1.6), (.0, -.66, .7))]
    c.restore()
def shoe(c, q, h, col):
    x, y = q; k = h/520.; c.save(); c.translate(x, y); c.scale(k, k); c.move_to(-26, -30); c.curve_to(-30, -6, -30, 4, -24, 10); c.line_to(56, 10); c.curve_to(62, -4, 46, -14, 26, -18); c.line_to(14, -34); c.close_path(); c.set_source_rgba(*col); c.fill_preserve(); c.set_source_rgba(*INK); c.set_line_width(6); c.stroke(); box(c, -27, 4, 86, 11, (1, 1, 1, 1), 5, INK, 4); c.restore()
def ca(c, x, y, z, roll=0.): c.translate(W/2, H/2); c.rotate(roll); c.scale(z, z); c.translate(-x, -y)
def hh(t, a=5.): return a*(math.sin(t*1.1) + .5*math.sin(t*2.3 + 1)), a*(.7*math.sin(t*1.4 + 2) + .4*math.sin(t*2.9))
HAND_ = "Gochi Hand"
def say(c, s, x, y, t, t0, t1, size=64, kid=True, col=None, align=.5):
    a = min(seg(t, t0, t0 + .12), 1 - seg(t, t1 - .18, t1))
    if a > 0: text(c, s, x, y - 10*(1 - eout(seg(t, t0, t0 + .25))), size, col or (YEL if kid else (1, 1, 1, 1)), font=HAND_ if kid else "Montserrat", sp=1, out=.07 if kid else .06, a=a, align=align, scale=lerp(.86, 1, back(seg(t, t0, t0 + .22))))
def bars(c): c.set_source_rgba(0, 0, 0, 1); c.rectangle(0, 0, W, 138); c.rectangle(0, H - 138, W, 138); c.fill()
def dark(c, a): c.set_source_rgba(0, 0, 0, a); c.paint()
# ---------- the drawing ----------
def crayon(c, pts, col, w, seed=0):
    r = random.Random(seed); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(2):
        c.set_source_rgba(*col[:3], .85 if k == 0 else .45); c.set_line_width(w*(1 if k == 0 else .6)); c.move_to(*pts[0])
        for p in pts[1:]: c.line_to(p[0] + r.uniform(-1, 1)*w*.22*(k + .4), p[1] + r.uniform(-1, 1)*w*.22*(k + .4))
        c.stroke()
def arcpts(x, y, r, a0=0., a1=2*PI, n=26): return [(x + r*math.cos(a0 + (a1 - a0)*i/n), y + r*math.sin(a0 + (a1 - a0)*i/n)) for i in range(n + 1)]
BLU = rgb('#2f6fd6'); RED_ = rgb('#dd4a55')
STROKES = [(arcpts(-30, -34, 19), BLU, 7), ([(-30, -15), (-30, 32)], BLU, 7), ([(-30, 0), (-62, -30)], BLU, 7), ([(-30, 0), (2, -30)], BLU, 7), ([(-30, 32), (-50, 66)], BLU, 7), ([(-30, 32), (-10, 66)], BLU, 7), (arcpts(-31, -30, 9, .3, PI - .3, 8), BLU, 4), (arcpts(58, 2, 25), YEL, 8), (arcpts(58, 2, 12), YEL, 12), ([(46, -20), (36, -58)], RED_, 7), ([(70, -20), (80, -58)], RED_, 7), ([(54, 4), (59, -7), (59, 13)], rgb('#a86a00'), 4)]
def paper(c, x, y, s, rot=0., prog=1., back_=False, dusty=0., a=1.):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); c.push_group() if a < 1 else None
    c.rectangle(-106, -76, 220, 160); c.set_source_rgba(0, 0, 0, .28); c.fill(); box(c, -110, -80, 220, 160, rgb('#fbf3dc') if not back_ else rgb('#efe4c6'), 3, rgb('#2a2433'), 2.2)
    if not back_:
        n = prog*len(STROKES)
        for i, (p, col, w) in enumerate(STROKES):
            u = clamp(n - i)
            if u > 0: crayon(c, p[:max(2, int(math.ceil(len(p)*u)))] if len(p) > 3 else [p[0], (lerp(p[0][0], p[1][0], u), lerp(p[0][1], p[1][1], u))] + (list(p[2:]) if u >= 1 else []), col, w, seed=i)
        if dusty > 0: c.set_source_rgba(.55, .52, .50, .55*dusty); c.rectangle(-109, -79, 218, 158); c.fill()
    else:
        text(c, "To me when I'm big:", 0, -32, 20, rgb('#3b4a78'), font=HAND_, sp=.4, out=0); text(c, "DID WE WIN?", 0, 20, 32, BLU, font=HAND_, sp=1, out=0); crayon(c, [(-80, 34), (-30, 38), (30, 33), (82, 37)], YEL, 5, 3)
    c.set_source_rgba(0, 0, 0, .06); c.set_line_width(1.6); c.move_to(0, -79); c.line_to(0, 79); c.move_to(-109, 0); c.line_to(109, 0); c.stroke()
    if a < 1: c.pop_group_to_source(); c.paint_with_alpha(a)
    c.restore()
def medal(c, x, y, s, rot=0.):                               # cut out of yellow paper
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); crayon(c, [(-3, -20), (-16, -70)], RED_, 7, 1); crayon(c, [(3, -20), (16, -70)], RED_, 7, 2); circ(c, 0, 0, 27, INK); circ(c, 0, 0, 23, YEL); text(c, "1", 0, 12, 34, rgb('#a86a00'), font=HAND_, sp=0, out=0); c.restore()
# ---------- the hall ----------
PX, PY = 300, -418                                           # where the drawing hangs
def outside(c, x, y, w, h, wea, t):
    c.save(); c.rectangle(x, y, w, h); c.clip()
    top, bot = dict(night=('#0a1230', '#1d2f5c'), rain=('#141b28', '#33435a'), snow=('#4c607f', '#b9c9da'), fire=('#0a0f2a', '#2a1f4c'), dawn=('#5e6fb8', '#ffd6a0'), day=('#7db8ea', '#fff0cc'), dusk=('#2b2250', '#e88a62'))[wea]
    vgrad(c, x, y, w, h, [(0, rgb(top)), (1, rgb(bot))]); r = random.Random(4); bx = x - 10
    while bx < x + w:
        ww = r.uniform(40, 80); hh_ = r.uniform(.25, .55)*h; k = .0 if wea in ('day', 'dawn') else 1; c.set_source_rgba(*mixc(rgb(top), (0, 0, 0, 1), .25 if k else -.0)[:3], .85); c.rectangle(bx, y + h - hh_, ww, hh_); c.fill()
        if k: [box(c, bx + 8 + 16*i, y + h - hh_ + 12 + 24*j, 7, 11, (1, .85, .55, .75)) for i in range(int(ww/18)) for j in range(int(hh_/26)) if r.random() < .3]
        bx += ww + 4
    if wea == 'rain':
        c.set_line_width(2)
        for i in range(46): v = r.uniform(700, 1100); yy = y + (t*v + r.uniform(0, 900)) % (h + 80) - 60; xx = x + r.uniform(0, w + 40); c.set_source_rgba(.8, .88, 1, .5); c.move_to(xx, yy); c.line_to(xx - 6, yy + 34); c.stroke()
    if wea == 'snow': [circ(c, x + (r.uniform(0, w) + 12*math.sin(t + i)) % w, y + (t*r.uniform(40, 90) + r.uniform(0, h)) % h, r.uniform(2, 4.5), (1, 1, 1, .9)) for i in range(34)]
    if wea == 'fire':
        for i in range(4):
            q = ((t*.8 + i*.27) % 1.); fx, fy = x + w*(.2 + .22*i), y + h*(.22 + .12*(i % 2)); cc = (YEL, RED_, rgb('#6fd0ff'), rgb('#ff9ad0'))[i]
            for k in range(14): an = 2*PI*k/14; c.set_source_rgba(*cc[:3], 1 - q); c.set_line_width(3); c.move_to(fx + math.cos(an)*40*q, fy + math.sin(an)*40*q); c.line_to(fx + math.cos(an)*66*eout(q), fy + math.sin(an)*66*eout(q) + 14*q*q); c.stroke()
    c.restore()
def hall(c, t, L=0., d=0., wea='night', pic=None, mark=False, cab=0., lamp=1., pap=None, peek=False):
    """L 0 night .. 1 morning ; d door open ; pic draws on the wall behind the cabinet"""
    m = lambda a, b: mixc(rgb(a), rgb(b), L)
    vgrad(c, -1500, -1800, 3000, 1800, [(0, m('#0c101c', '#8fa3c4')), (.55, m('#222c46', '#d9c6b0')), (1, m('#2c3753', '#ead6b8'))])
    c.set_source_rgba(1, 1, 1, .025); [c.rectangle(k*150 - 1500, -1800, 74, 1600) for k in range(20)]; c.fill()       # wallpaper
    box(c, -1500, -190, 3000, 190, m('#1f2740', '#b79a80')); box(c, -1500, -204, 3000, 16, m('#2a3450', '#f0dfc4'))
    for k in range(20): box(c, k*150 - 1500 + 14, -170, 122, 142, m('#263050', '#c3a78c'), 4, (*m('#0e1322', '#8f7660')[:3], .9), 3)
    vgrad(c, -1500, 0, 3000, 900, [(0, m('#2a2230', '#a87c5c')), (.35, m('#1a1522', '#7d5a44')), (1, m('#0a080f', '#3f2c24'))]); c.set_source_rgba(0, 0, 0, .20); c.set_line_width(4)
    for k in range(24): c.move_to(k*140 - 1600, 0); c.line_to(k*140 - 1800, 900); c.stroke()
    box(c, -1500, -6, 3000, 10, m('#0d1120', '#7c6450'))
    # window beside the door
    outside(c, -140, -650, 210, 230, wea, t); [box(c, *q, m('#3b4763', '#f4e8d2'), 0, INK, 5) for q in ((-154, -664, 238, 14), (-154, -420, 238, 18), (-154, -664, 14, 250), (70, -664, 14, 250), (-41, -650, 10, 230))]
    if L > .4: poly(c, [(-140, -420), (70, -420), (330, 260), (0, 260)], (1, .92, .72, .20*L))
    # door
    outside(c, -425, -580, 240, 580, wea, t) if d > 0 else None
    if d > 0 and wea in ('dawn', 'day', 'dusk'): poly(c, [(-425, 0), (-185, 0), (-185 + 620*d, 330), (-425 + 300*d, 330)], (1, .9, .68, .34*d))
    lw_ = 240*(1 - .82*d); box(c, -425, -580, lw_, 580, m('#4a3440', '#8d5a44'), 3, INK, 7)
    for yy, hh_ in ((-540, 210), (-300, 250)): box(c, -425 + lw_*.14, yy, lw_*.72, hh_, m('#573d49', '#9c674f'), 4, (*INK[:3], .6), 4)
    circ(c, -425 + lw_*.88, -285, 11*min(1, lw_/120), m('#a08848', '#ffd873'))
    for q in ((-449, -606, 24, 606), (-185, -606, 24, 606), (-449, -606, 288, 26)): box(c, *q, m('#33405e', '#f2e3ca'), 0, INK, 6)
    # drawing or its pale mark
    if mark: box(c, PX - 105, PY - 76, 210, 152, (1, 1, 1, .045 + .05*L), 3)
    if pic: pic(c)
    # paper corner behind the cabinet
    if peek: poly(c, [(424, -2), (424, -70), (398, -34), (404, -2)], rgb('#efe6cc')); c.set_source_rgba(*INK); c.set_line_width(3); c.move_to(424, -70); c.line_to(398, -34); c.line_to(404, -2); c.stroke()
    if pap: pap(c)
    cx_ = 424 + cab; box(c, cx_, -470, 270, 470, m('#3c2a2c', '#8a5a40'), 6, INK, 8); [box(c, cx_ + 14 + 124*k, -452, 118, 432, m('#47323a', '#9a6849'), 4, (*INK[:3], .7), 4) for k in (0, 1)]; [circ(c, cx_ + 122 + 26*k, -240, 8, m('#a08848', '#ffd873')) for k in (0, 1)]
    box(c, cx_ + 60, -548, 110, 78, m('#2c3a54', '#6d8bb0'), 8, INK, 6)
    # shoe bench
    box(c, 96, -126, 300, 24, m('#6a4a3a', '#c08a5e'), 6, INK, 7); [box(c, x_, -102, 18, 104, m('#553a30', '#a5734e'), 0, INK, 5) for x_ in (112, 362)]; box(c, 118, -48, 256, 12, m('#553a30', '#a5734e'), 0, INK, 4)
    if lamp > 0: g = cairo.LinearGradient(0, -1000, 0, 200); g.add_color_stop_rgba(0, 1, .86, .58, .30*lamp); g.add_color_stop_rgba(1, 1, .82, .5, .07*lamp); c.set_source(g); c.move_to(150, -1000); c.line_to(300, -1000); c.line_to(560, 180); c.line_to(-110, 180); c.close_path(); c.fill()
def motes(c, t, a=.5, x0=-300, x1=560, y0=-900, y1=60, n=46):
    q = random.Random(12)
    for i in range(n): x = q.uniform(x0, x1) + 26*math.sin(t*q.uniform(.2, .6) + i); y = y0 + (q.uniform(0, y1 - y0) - t*q.uniform(6, 26)) % (y1 - y0); circ(c, x, y, q.uniform(1.4, 4.2), (1, .93, .78, a*q.uniform(.25, 1)*(.6 + .4*math.sin(t*1.7 + i*2))))
def cord(c, L): c.set_source_rgba(*INK); c.set_line_width(6); c.move_to(225, -1600); c.line_to(225, -1010); c.stroke(); poly(c, [(150, -960), (190, -1016), (260, -1016), (300, -960)], mixc(rgb('#39415a'), rgb('#8d7a66'), L)); box(c, 190, -962, 70, 14, (1, .92, .7, 1) if L < .5 else (1, 1, 1, .8), 6)
_BL = {}
def blurbg(c, key, paint, r=26, dx=0., a=1.):
    if key not in _BL:
        s, q = surf(W, H); paint(q); k = np.frombuffer(s.get_data(), np.uint8).reshape(H, W, 4).copy(); sm = cv2.GaussianBlur(cv2.resize(k, None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA), (0, 0), r/4, borderType=cv2.BORDER_REPLICATE); hh_ = int(H*(W + 400)/W); k = cv2.resize(sm, (W + 400, hh_), interpolation=cv2.INTER_CUBIC); k[:, :, 3] = 255; k = k[(hh_ - H)//2:(hh_ - H)//2 + H].copy()
        _BL[key] = cairo.ImageSurface.create_for_data(bytearray(k.tobytes()), cairo.FORMAT_ARGB32, W + 400, H)
    c.set_source_surface(_BL[key], -200 + dx, 0); c.paint_with_alpha(a)
