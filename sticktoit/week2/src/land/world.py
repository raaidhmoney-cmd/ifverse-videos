from s2 import *
GY = 665            # screen y of the ground line at zoom 1
class Cam:
    def __init__(s, x, y, z, sx=0, sy=0): s.x, s.y, s.z, s.sx, s.sy = x, y, z, sx, sy
    def apply(s, c): c.translate(W/2 + s.sx, GY + s.sy); c.scale(s.z, s.z); c.translate(-s.x, -s.y)
def strip(c, img, cam, p, base, a=1., w=2400, flip=False):
    """tiling parallax strip; base = world y of the strip bottom"""
    z = 1 + (cam.z - 1)*p; h = img.get_height(); y = GY + cam.sy*p + (base - cam.y*p)*z - h*z
    x0 = W/2 + cam.sx*p - cam.x*p*z; w_ = w*z; k = math.floor(-x0 / w_)
    while x0 + k*w_ < W:
        c.save(); c.translate(x0 + k*w_, y); c.scale(z, z); c.set_source_surface(img, 0, 0); c.get_source().set_filter(cairo.FILTER_BILINEAR); c.rectangle(0, 0, w + 1, h); c.clip(); c.paint_with_alpha(a); c.restore(); k += 1
def ridge(w, h, lo, hi, step, col0, col1, seed, mesa=False, rim=None):
    s, c = surf(w, h); r = random.Random(seed); n = int(w/step); v = [r.uniform(lo, hi) for _ in range(n)]; pts = []
    for i in range(n + 1):
        y = h - v[i % n]*h; x = i*step
        if mesa: pts += [(x + step*.12, y), (x + step*.62, y - r.Random(i).uniform(0, 8) if False else y), (x + step*.80, h - (v[i % n]*.55 + v[(i+1) % n]*.45)*h*.6)]
        else: pts += [(x, y), (x + step*.5, y + (r.random()-.5)*0)]
    c.move_to(0, h); [c.line_to(*q) for q in pts]; c.line_to(w, h); c.close_path()
    g = cairo.LinearGradient(0, h*(1-hi), 0, h); g.add_color_stop_rgba(0, *col0); g.add_color_stop_rgba(1, *col1); c.set_source(g)
    if rim: c.fill_preserve(); c.set_source_rgba(*rim); c.set_line_width(5); c.stroke()
    else: c.fill()
    return s
def sky_img(stops, stars=0, sun=None, clouds=0, ccol=(1, 1, 1, .05), seed=1):
    s, c = surf(W, H); vgrad(c, 0, 0, W, H, stops); r = random.Random(seed)
    for _ in range(stars): circ(c, r.uniform(0, W), r.uniform(0, 620), r.uniform(.8, 2.6), (1, 1, 1, r.uniform(.25, .95)))
    if sun:
        x, y, R, col = sun; x *= W/1080; y *= .565; shade(c, x, y, R*4.2, col, .35); circ(c, x, y, R, mixc(col, (1, 1, 1, 1), .35))
    for _ in range(clouds):
        x, y, ww = r.uniform(-100, W), r.uniform(90, 520), r.uniform(260, 620)
        for k in range(7): shade(c, x + ww*(k/6.), y + r.uniform(-14, 14), ww*.24, ccol, ccol[3]*3, ry=ww*.055)
    return s
def speedlines(c, t, a, seed=0, n=16, y0=60, y1=1000, col=(1, 1, 1, 1)):
    r = random.Random(seed); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(n):
        y = r.uniform(y0, y1); L = r.uniform(160, 460); sp = r.uniform(3200, 5200); x = W + 500 - ((t*sp + r.uniform(0, 3000)) % (W + 1500))
        c.set_source_rgba(*col[:3], a*r.uniform(.25, 1)); c.set_line_width(r.uniform(2, 5)); c.move_to(x, y); c.line_to(x + L, y); c.stroke()
def mux(video, events, track, offset, dur, out, music_db=-7):
    import stk
    wav = out + ".wav"; stk.make_sfx(events, dur, wav)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", video, "-ss", str(offset), "-t", str(dur), "-i", "/home/claude/neon/phonk/" + track, "-i", wav, "-filter_complex",
        f"[1:a]aresample=48000,dynaudnorm=f=250:g=9:m=5,volume={music_db}dB,afade=t=in:st=0:d=0.03,afade=t=out:st={dur-.7}:d=0.7[m];[2:a]volume=-3dB[s];[m][s]amix=inputs=2:normalize=0,alimiter=limit=0.92[a]",
        "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", str(dur), "-movflags", "+faststart", out], check=True); os.remove(wav)
