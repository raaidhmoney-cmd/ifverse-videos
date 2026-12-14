"""Sets and props for 'If I Were a Cat'."""
import math
import sys

import numpy as np
import skia

sys.path.insert(0, '/home/claude/stick')
import kit as K  # noqa: E402
import stick as S  # noqa: E402
from stick import C, INK, WHITE, clamp, fill, lerp, line, oval, rrect, shape, stroke, text  # noqa: E402

GROUND = 1600       # where people/cats stand in the living room
FLOOR_Y = 1560      # wall/floor line


# ----------------------------------------------------------------------------------------------- living room
def living(c, night=False, clock=None, t=0.0, curtains=True, tv_on=True, tv_state='ok', door=False, table_items=None):
    wall = '#fdf0dc' if not night else '#2b3358'
    floor = '#cfa982' if not night else '#4a3f55'
    plank = '#b88f66' if not night else '#3b3346'
    K.room(c, FLOOR_Y, None, -800, 1900, wall=wall, floor=floor, plank=plank,
           base='#ffffff' if not night else '#8f8aa8')
    K.window(c, 640, 520, 300, 360, curtains=None, night=night)
    if curtains:
        curtain(c, 600, 470, 1500, night)
        curtain(c, 960, 470, 1500, night)
        line(c, 560, 470, 1010, 470, 10, '#8d5e3b')
    if clock is not None:
        wall_clock(c, 230, 560, 70, clock, night)
    K.frame_pic(c, 330, 700, 160, 120, 2)
    if door:
        front_door(c, -420, night)


def curtain(c, x, top, bottom, night=False, grab=None):
    col = '#e8796f' if not night else '#8a4b56'
    pts = [(x - 40, top), (x + 40, top), (x + 46, bottom), (x - 46, bottom)]
    shape(c, pts, col, 6)
    for k in (-20, 0, 20):
        c.drawLine(x + k, top + 10, x + k * 1.2, bottom - 10, stroke('#00000022' if False else _dark(col), 3))


def _dark(col):
    h = col.lstrip('#')
    r, g, b = int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)
    return '#%02x%02x%02x' % (int(r * 0.8), int(g * 0.8), int(b * 0.8))


def wall_clock(c, x, y, r, hhmm, night=False):
    c.drawCircle(x, y, r, fill('#ffffff'))
    c.drawCircle(x, y, r, stroke(INK, 7))
    h, m = hhmm
    for k in range(12):
        a = k * math.pi / 6
        c.drawLine(x + math.cos(a) * r * 0.8, y + math.sin(a) * r * 0.8, x + math.cos(a) * r * 0.92,
                   y + math.sin(a) * r * 0.92, stroke(INK, 3))
    ah = math.radians((h % 12 + m / 60) * 30 - 90)
    am = math.radians(m * 6 - 90)
    c.drawLine(x, y, x + math.cos(ah) * r * 0.5, y + math.sin(ah) * r * 0.5, stroke(INK, 7))
    c.drawLine(x, y, x + math.cos(am) * r * 0.75, y + math.sin(am) * r * 0.75, stroke(INK, 5))
    c.drawCircle(x, y, 6, fill(INK))


def front_door(c, x, night=False):
    rrect(c, x, FLOOR_Y - 620, 300, 620, 8, '#b5743f' if not night else '#6b4a33', 7)
    rrect(c, x + 40, FLOOR_Y - 560, 220, 220, 6, None, 5)
    rrect(c, x + 40, FLOOR_Y - 300, 220, 220, 6, None, 5)
    c.drawCircle(x + 260, FLOOR_Y - 320, 12, fill('#ffd23f'))
    c.drawCircle(x + 260, FLOOR_Y - 320, 12, stroke(INK, 4))


def coffee_table(c, x, top_y, w=330):
    rrect(c, x - w / 2, top_y, w, 30, 10, '#a8744c', 7)
    for lx in (x - w / 2 + 30, x + w / 2 - 30):
        line(c, lx, top_y + 30, lx, GROUND - 20, 12, '#8d5e3b')


def cup(c, x, y, ang=0.0, s=1.0, col='#ff8f6b'):
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    shape(c, [(-22 * s, -44 * s), (22 * s, -44 * s), (17 * s, 0), (-17 * s, 0)], col, 5 * s)
    c.drawCircle(27 * s, -24 * s, 11 * s, stroke(INK, 5 * s))
    c.restore()


def vase(c, x, y, ang=0.0, s=1.0):
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    shape(c, [(-14 * s, -80 * s), (14 * s, -80 * s), (30 * s, -40 * s), (22 * s, 0), (-22 * s, 0), (-30 * s, -40 * s)],
          '#5fb4e8', 5 * s, smooth_k=0.15)
    K.flower(c, 0, -76 * s, 0.8 * s)
    c.restore()


def remote(c, x, y, ang=0.0, s=1.0):
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    rrect(c, -40 * s, -12 * s, 80 * s, 24 * s, 8 * s, '#33333d', 4 * s)
    for k in range(3):
        c.drawCircle(-20 * s + k * 18 * s, 0, 4 * s, fill('#ff5d5d' if k == 0 else '#9aa3ad'))
    c.restore()


def tv(c, x, base_y, ang=0.0, state='ok', t=0.0, s=1.0):
    """TV standing with its bottom centre at (x, base_y); ang tips it over (pivot at the front-bottom corner)."""
    c.save()
    c.translate(x, base_y)
    c.rotate(ang)
    rrect(c, -60 * s, -26 * s, 120 * s, 26 * s, 8 * s, '#2a2a33', 6 * s)
    rrect(c, -170 * s, -230 * s, 340 * s, 210 * s, 14 * s, '#2a2a33', 7 * s)
    scr = skia.Rect.MakeXYWH(-150 * s, -212 * s, 300 * s, 174 * s)
    if state == 'ok':
        sh = skia.Paint(AntiAlias=True)
        sh.setShader(skia.GradientShader.MakeLinear([skia.Point(0, -212 * s), skia.Point(0, -38 * s)],
                                                    [C('#7ad3ff'), C('#b7f0c0')]))
        c.drawRect(scr, sh)
        c.drawCircle(60 * s, -150 * s, 28 * s, fill('#ffd84a'))
        shape(c, [(-150 * s, -38 * s), (-60 * s, -110 * s), (10 * s, -60 * s), (80 * s, -120 * s), (150 * s, -38 * s)],
              '#58b97c', 0)
    elif state == 'static':
        rng = np.random.default_rng(int(t * 30))
        c.drawRect(scr, fill('#9aa3ad'))
        for k in range(60):
            yy = -212 * s + rng.uniform(0, 174 * s)
            c.drawRect(skia.Rect.MakeXYWH(-150 * s, yy, 300 * s, rng.uniform(1, 4) * s),
                       fill('#ffffff' if k % 2 else '#33333d', 0.7))
    else:
        c.drawRect(scr, fill('#111118'))
        for a, b in (((-60, -200), (10, -120)), ((10, -120), (-40, -60)), ((10, -120), (90, -80)), ((-40, -60), (-80, -40))):
            c.drawLine(a[0] * s, a[1] * s, b[0] * s, b[1] * s, stroke('#ffffff', 3 * s))
    c.restore()


def tv_stand(c, x, y, w=420):
    rrect(c, x - w / 2, y, w, GROUND - y - 10, 10, '#c48d5f', 7)
    line(c, x - w / 2 + 20, y + (GROUND - y) / 2, x + w / 2 - 20, y + (GROUND - y) / 2, 5)


def couch_front(c, x, s=1.0, col='#7fb2ff'):
    K.couch(c, x, GROUND - 6, s, col=col)


def box(c, x, ground, w=150, h=95, bulge=0.0, torn=0.0, s=1.0, open_=True):
    """Cardboard box standing on the ground, centred at x."""
    wv, hv = w * s, h * s
    bx = bulge * 26 * s
    pts = [(x - wv / 2 - bx * 0.4, ground - hv), (x + wv / 2 + bx * 0.4, ground - hv),
           (x + wv / 2 + bx, ground - hv * 0.5), (x + wv / 2 + bx * 0.2, ground), (x - wv / 2 - bx * 0.2, ground),
           (x - wv / 2 - bx, ground - hv * 0.5)]
    shape(c, pts, '#d9a15c', 6 * s, smooth_k=0.1)
    if open_:
        shape(c, [(x - wv / 2 - bx * 0.4, ground - hv), (x - wv / 2 - 40 * s, ground - hv - 34 * s),
                  (x - wv / 2 + 20 * s, ground - hv - 20 * s), (x - wv / 2 + 30 * s, ground - hv)], '#e8b675', 5 * s)
        shape(c, [(x + wv / 2 + bx * 0.4, ground - hv), (x + wv / 2 + 40 * s, ground - hv - 34 * s),
                  (x + wv / 2 - 20 * s, ground - hv - 20 * s), (x + wv / 2 - 30 * s, ground - hv)], '#e8b675', 5 * s)
    c.drawLine(x - 20 * s, ground - hv * 0.6, x + 20 * s, ground - hv * 0.6, stroke('#b07a3c', 4 * s))
    if torn > 0:
        for sx in (-1, 1):
            ex = x + sx * (wv / 2 + bx)
            pts2 = [(ex, ground - hv * 0.75)]
            for k in range(5):
                pts2.append((ex + sx * (8 if k % 2 else -4) * s * torn, ground - hv * (0.75 - 0.1 * k)))
            c.drawPath(S.path_of(pts2), stroke(INK, 4 * s))


def box_front(c, x, ground, w=150, h=95, bulge=0.0, s=1.0):
    """The front face of the box again (drawn over the cat sitting inside)."""
    wv, hv = w * s, h * s
    bx = bulge * 26 * s
    pts = [(x - wv / 2 - bx * 0.6, ground - hv * 0.62), (x + wv / 2 + bx * 0.6, ground - hv * 0.62),
           (x + wv / 2 + bx * 0.9, ground - hv * 0.4), (x + wv / 2 + bx * 0.2, ground), (x - wv / 2 - bx * 0.2, ground),
           (x - wv / 2 - bx * 0.9, ground - hv * 0.4)]
    shape(c, pts, '#d9a15c', 6 * s, smooth_k=0.1)
    text(c, 'FRAGILE', x, ground - hv * 0.25, 22 * s, '#b0523c', outline=0)


def vacuum(c, x, ground, s=1.0, dir=-1, on=False, t=0.0, angry=0.0):
    """Upright vacuum cleaner standing at x; the head faces dir."""
    c.save()
    c.translate(x, ground)
    c.scale(-dir, 1)
    rrect(c, -70 * s, -60 * s, 140 * s, 60 * s, 20 * s, '#e53b3b', 7 * s)
    c.drawLine(0, -60 * s, 30 * s, -330 * s, stroke(INK, 18 * s))
    c.drawLine(0, -60 * s, 30 * s, -330 * s, stroke('#9aa3ad', 11 * s))
    rrect(c, -60 * s, -260 * s, 110 * s, 180 * s, 34 * s, '#e53b3b', 7 * s)
    rrect(c, 8 * s, -350 * s, 60 * s, 28 * s, 12 * s, '#33333d', 6 * s)
    # angry face on the body
    ex = -10 * s
    for sx in (-1, 1):
        c.drawCircle(ex + sx * 22 * s, -190 * s, 13 * s, fill('#ffffff'))
        c.drawCircle(ex + sx * 22 * s, -190 * s, 13 * s, stroke(INK, 4 * s))
        c.drawCircle(ex + sx * 22 * s - 4 * s, -188 * s, 6 * s, fill(INK))
        c.drawLine(ex + sx * 36 * s, -214 * s - 8 * s * angry * (1 if sx > 0 else 1),
                   ex + sx * 8 * s, -206 * s + 4 * s * angry, stroke(INK, 5 * s))
    rrect(c, ex - 26 * s, -160 * s, 52 * s, 22 * s, 8 * s, '#5b1a24', 4 * s)
    for k in range(4):
        c.drawLine(ex - 20 * s + k * 13 * s, -160 * s, ex - 20 * s + k * 13 * s, -138 * s, stroke('#ffffff', 3 * s))
    if on:
        for k in range(3):
            a = (t * 9 + k * 0.33) % 1.0
            c.drawCircle(70 * s + a * 60 * s, -20 * s, (6 + 10 * a) * s, stroke('#9aa3ad', 3 * s, 1 - a))
    c.restore()


def bowl(c, x, ground, s=1.0, food=1.0, water=False):
    shape(c, [(x - 60 * s, ground - 40 * s), (x + 60 * s, ground - 40 * s), (x + 44 * s, ground), (x - 44 * s, ground)],
          '#5b8def' if not water else '#4fc3a1', 6 * s)
    if food > 0:
        for k in range(7):
            fx = x - 40 * s + k * 13 * s
            c.drawCircle(fx, ground - 42 * s - (k % 2) * 6 * s * food, 8 * s, fill('#a0683f'))
    if water:
        oval(c, x, ground - 40 * s, 56 * s, 8 * s, '#9ad7ff', 3 * s)


def cucumber(c, x, ground, s=1.0, ang=0.0):
    c.save()
    c.translate(x, ground - 24 * s)
    c.rotate(ang)
    rrect(c, -90 * s, -24 * s, 180 * s, 48 * s, 24 * s, '#4caf50', 6 * s)
    for k in range(6):
        c.drawCircle(-60 * s + k * 24 * s, -6 * s + (k % 2) * 10 * s, 3 * s, fill('#2e7d32'))
    c.restore()


def laser(c, x, y, t=0.0, r=14):
    c.drawCircle(x, y, r * 2.2, fill('#ff2d2d', 0.18))
    c.drawCircle(x, y, r, fill('#ff2d2d'))
    c.drawCircle(x, y, r * 0.45, fill('#ffffff', 0.8))


def laser_pointer(c, x, y, ang=0.0):
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    rrect(c, -8, -40, 16, 60, 6, '#9aa3ad', 4)
    c.drawCircle(0, -40, 5, fill('#ff2d2d'))
    c.restore()


def bathtub(c, x, ground, water=1.0, splash=0.0, t=0.0):
    w = 520
    top = ground - 230
    rrect(c, x - w / 2, top, w, 230, 60, '#ffffff', 8)
    if water > 0:
        c.save()
        cl = skia.Path()
        cl.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - w / 2 + 18, top + 18, w - 36, 194), 48, 48))
        c.clipPath(cl, skia.ClipOp.kIntersect, True)
        c.drawRect(skia.Rect.MakeXYWH(x - w / 2, top + 50 + (1 - water) * 120, w, 300), fill('#8fd6ff'))
        c.restore()
    rrect(c, x - w / 2, top, w, 230, 60, None, 8)
    for lx in (x - w / 2 + 60, x + w / 2 - 60):
        rrect(c, lx - 18, ground - 14, 36, 22, 8, '#ffd23f', 5)
    for k in range(6):
        bx = x - 150 + k * 60
        c.drawCircle(bx, top + 30 - (k % 2) * 12, 18 + (k % 3) * 6, fill('#ffffff'))
        c.drawCircle(bx, top + 30 - (k % 2) * 12, 18 + (k % 3) * 6, stroke('#b9d7ea', 4))


def bathroom(c):
    c.drawRect(skia.Rect.MakeLTRB(-800, -900, 1900, FLOOR_Y), fill('#e3f4fb'))
    for yy in range(-900, FLOOR_Y, 90):
        line(c, -800, yy, 1900, yy, 3, '#bfe0ee')
    for xx in range(-800, 1900, 90):
        line(c, xx, -900, xx, FLOOR_Y, 3, '#bfe0ee')
    c.drawRect(skia.Rect.MakeLTRB(-800, FLOOR_Y, 1900, 2800), fill('#b8c7d6'))
    for k in range(1, 9):
        line(c, -800, FLOOR_Y + k * k * 9 + 18 * k, 1900, FLOOR_Y + k * k * 9 + 18 * k, 4, '#9fb0c2')
    line(c, -800, FLOOR_Y, 1900, FLOOR_Y, 7)
    rrect(c, 760, 560, 200, 260, 20, '#dff3ff', 8)


def water_drops(c, x, y, t, n=14, spread=500, seed=4, a=1.0):
    rng = np.random.default_rng(seed)
    for k in range(n):
        ang = rng.uniform(-math.pi, 0)
        sp = rng.uniform(0.4, 1.0) * spread
        px = x + math.cos(ang) * sp * t * 2.2
        py = y + math.sin(ang) * sp * t * 2.2 + 1500 * t * t
        c.drawCircle(px, py, rng.uniform(8, 16), fill('#6fc3ff', a))
        c.drawCircle(px, py, rng.uniform(8, 16), stroke(INK, 2.5, a * 0.6))


def carrier(c, x, ground, s=1.0, door_open=1.0, eyes=0.0, t=0.0):
    rrect(c, x - 130 * s, ground - 170 * s, 260 * s, 170 * s, 30 * s, '#7a8fa6', 7 * s)
    rrect(c, x - 70 * s, ground - 230 * s, 140 * s, 70 * s, 26 * s, None, 9 * s)
    for k in range(3):
        c.drawLine(x - 110 * s + k * 30 * s, ground - 140 * s, x - 110 * s + k * 30 * s, ground - 40 * s,
                   stroke('#55657a', 5 * s))
    gx = x + 120 * s
    if door_open < 0.5:
        rrect(c, gx - 10 * s, ground - 150 * s, 20 * s, 130 * s, 6 * s, '#c0c4cc', 5 * s)
        for k in range(4):
            c.drawLine(gx - 8 * s, ground - 140 * s + k * 34 * s, gx + 8 * s, ground - 140 * s + k * 34 * s,
                       stroke(INK, 4 * s))
    else:
        c.drawLine(gx, ground - 150 * s, gx + 100 * s, ground - 170 * s, stroke('#c0c4cc', 10 * s))
    if eyes > 0:
        for sx in (-1, 1):
            oval(c, gx - 50 * s + sx * 22 * s, ground - 90 * s, 14 * s, 16 * s * eyes, '#fff6a8', 3 * s)
            c.drawCircle(gx - 50 * s + sx * 22 * s, ground - 88 * s, 6 * s * eyes, fill(INK))


def treat(c, x, y, s=1.0):
    shape(c, [(x - 14 * s, y), (x, y - 12 * s), (x + 14 * s, y), (x, y + 12 * s)], '#c47b3e', 4 * s)


def laptop(c, x, ground_y, s=1.0, open_=1.0, typed=''):
    rrect(c, x - 110 * s, ground_y - 16 * s, 220 * s, 16 * s, 6 * s, '#c0c4cc', 5 * s)
    if open_ > 0:
        c.save()
        c.translate(x, ground_y - 16 * s)
        c.skew(-0.25 * open_, 0)
        rrect(c, -105 * s, -140 * s * open_, 210 * s, 140 * s * open_, 10 * s, '#2a2a33', 5 * s)
        c.drawRect(skia.Rect.MakeXYWH(-92 * s, -128 * s * open_, 184 * s, 116 * s * open_), fill('#eef6ff'))
        if typed:
            text(c, typed[-12:], -84 * s, -70 * s * open_, 22 * s, '#1d1d24', outline=0, align='left')
        c.restore()


def bird(c, x, y, s=1.0, t=0.0, look=1):
    oval(c, x, y, 26 * s, 20 * s, '#5bc0eb', 4 * s)
    c.drawCircle(x + look * 20 * s, y - 16 * s, 13 * s, fill('#5bc0eb'))
    c.drawCircle(x + look * 20 * s, y - 16 * s, 13 * s, stroke(INK, 4 * s))
    c.drawCircle(x + look * 24 * s, y - 19 * s, 3.5 * s, fill(INK))
    shape(c, [(x + look * 32 * s, y - 18 * s), (x + look * 44 * s, y - 14 * s), (x + look * 32 * s, y - 10 * s)],
          '#ffb020', 2.5 * s)
    wing = math.sin(t * 30) * 10 * s
    shape(c, [(x - 6 * s, y - 4 * s), (x - 30 * s * look, y - 10 * s - wing), (x - 10 * s, y + 8 * s)], '#3a9fd0', 3 * s)


def cat_bed(c, x, ground, s=1.0, price=True):
    oval(c, x, ground - 40 * s, 120 * s, 46 * s, '#9b6fd8', 6 * s)
    oval(c, x, ground - 52 * s, 86 * s, 26 * s, '#c9a8f5', 4 * s)
    if price:
        c.save()
        c.translate(x + 110 * s, ground - 100 * s)
        c.rotate(12)
        rrect(c, -50 * s, -24 * s, 100 * s, 48 * s, 10 * s, '#ffffff', 4 * s)
        text(c, '$100', 0, 12 * s, 30 * s, '#e5243b', outline=0)
        c.restore()


def dino_costume(c, j, q, t=0.0):
    """Green dinosaur hood + back spikes drawn over the cat."""
    s = q['s']
    dr = q['dir']
    F, B = j['front'], j['back']
    for k in range(6):
        u = 0.15 + k * 0.15
        x = lerp(B[0], F[0], u)
        y = lerp(B[1], F[1], u) - j['T'] * 0.55
        shape(c, [(x - 14 * s, y + 6 * s), (x, y - 26 * s), (x + 14 * s, y + 6 * s)], '#3fbf6a', 4 * s)
    hx, hy = j['head']
    R = j['R']
    c.save()
    c.translate(hx, hy)
    pa = skia.Path()
    pa.addArc(skia.Rect.MakeLTRB(-R * 1.12, -R * 1.12, R * 1.12, R * 1.12), 180, 180)
    c.drawPath(pa, stroke('#3fbf6a', R * 0.32))
    c.drawPath(pa, stroke(INK, 4 * s))
    for k in range(3):
        a = math.radians(-150 + k * 60)
        x, y = math.cos(a) * R * 1.2, math.sin(a) * R * 1.2
        shape(c, [(x - 10 * s, y), (x, y - 24 * s), (x + 10 * s, y)], '#ffd23f', 3 * s)
    c.restore()


def camera_flash(c, x, y, u):
    if 0 < u < 1:
        S.burst(c, x, y, 120 * (1 - u), '#ffffff', 14, 4)


def mom_bed(c, t, s=1.0):
    pass


# ------------------------------------------------------------------------------------------- quality layer
def soft_shadow(c, x, y, w, h=None, a=0.22, blur=14):
    h = h if h is not None else w * 0.16
    p = fill('#000000', a)
    p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    c.drawOval(skia.Rect.MakeLTRB(x - w, y - h, x + w, y + h), p)


def grad_rect(c, rect, top, bottom):
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeLinear([skia.Point(0, rect.top()), skia.Point(0, rect.bottom())],
                                               [C(top), C(bottom)]))
    c.drawRect(rect, p)


def living_hq(c, night=False, clock=None, t=0.0, sunbeam=True, x0=-800, x1=1900):
    """Living room with wallpaper, light and depth."""
    if not night:
        grad_rect(c, skia.Rect.MakeLTRB(x0, -900, x1, FLOOR_Y), '#fff6e6', '#f6e2c4')
        for xx in range(int(x0), int(x1), 64):
            c.drawRect(skia.Rect.MakeXYWH(xx, -900, 22, FLOOR_Y + 900), fill('#f1d9b5', 0.45))
        for yy in range(-860, FLOOR_Y - 200, 128):
            for xx in range(int(x0), int(x1), 128):
                cx, cy = xx + 64 * ((yy // 128) % 2), yy
                S.shape(c, [(cx, cy - 10), (cx + 8, cy), (cx, cy + 10), (cx - 8, cy)], '#e9c99c', 0)
    else:
        grad_rect(c, skia.Rect.MakeLTRB(x0, -900, x1, FLOOR_Y), '#1c2346', '#2d3560')
        for xx in range(int(x0), int(x1), 64):
            c.drawRect(skia.Rect.MakeXYWH(xx, -900, 22, FLOOR_Y + 900), fill('#26305a', 0.6))
    # floor
    fl_top, fl_bot = ('#d6ad80', '#b98c5c') if not night else ('#41385a', '#2b2540')
    grad_rect(c, skia.Rect.MakeLTRB(x0, FLOOR_Y, x1, FLOOR_Y + 900), fl_top, fl_bot)
    for k in range(1, 10):
        y = FLOOR_Y + k * k * 8 + 16 * k
        c.drawLine(x0, y, x1, y, stroke('#a87b4e' if not night else '#251f36', 4))
    for k in range(-12, 30):
        xx = k * 120
        c.drawLine(xx, FLOOR_Y, xx - 260, FLOOR_Y + 900, stroke('#a87b4e' if not night else '#251f36', 2.5, 0.5))
    # baseboard with contact shadow
    c.drawRect(skia.Rect.MakeLTRB(x0, FLOOR_Y - 36, x1, FLOOR_Y), fill('#ffffff' if not night else '#8f8aa8'))
    sh = fill('#000000', 0.18)
    sh.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 10))
    c.drawRect(skia.Rect.MakeLTRB(x0, FLOOR_Y, x1, FLOOR_Y + 16), sh)
    line(c, x0, FLOOR_Y - 36, x1, FLOOR_Y - 36, 5)
    line(c, x0, FLOOR_Y, x1, FLOOR_Y, 6)
    # window, curtains, light
    K.window(c, 640, 520, 300, 360, curtains=None, night=night)
    curtain(c, 600, 470, 1500, night)
    curtain(c, 960, 470, 1500, night)
    line(c, 540, 470, 1030, 470, 12, '#8d5e3b')
    if sunbeam:
        beam = skia.Paint(AntiAlias=True)
        col0, col1 = ('#fff3c4', '#fff3c4') if not night else ('#b9c8ff', '#b9c8ff')
        beam.setShader(skia.GradientShader.MakeLinear([skia.Point(790, 520), skia.Point(500, 1700)],
                                                      [C(col0, 0.55 if not night else 0.35), C(col1, 0.0)]))
        pa = S.path_of([(640, 880), (940, 880), (820, 1720), (260, 1720)], True)
        c.drawPath(pa, beam)
    # shelf with books and a plant
    rrect(c, 120, 880, 300, 22, 6, '#a8744c', 5)
    for k, (h, col) in enumerate(((110, '#e5243b'), (96, '#5b8def'), (120, '#ffb020'), (88, '#4caf7a'))):
        rrect(c, 140 + k * 34, 880 - h, 30, h, 4, col, 4)
    K.plant(c, 360, 880, 0.55)
    if clock is not None:
        wall_clock(c, 260, 560, 74, clock, night)
    K.frame_pic(c, 1080, 640, 170, 210, 0)


def rug(c, x, y, w=520, h=70, night=False):
    oval(c, x, y, w / 2, h / 2, '#e88a7d' if not night else '#6e4660', 6)
    oval(c, x, y, w / 2 - 34, h / 2 - 12, None, 4, '#fff0e0' if not night else '#9b7a90')


def fg_blur_plant(c, x, y, s=1.4, blur=10):
    p = skia.Paint()
    p.setImageFilter(skia.ImageFilters.Blur(blur, blur))
    c.saveLayer(skia.Rect.MakeLTRB(x - 260 * s, y - 380 * s, x + 260 * s, y + 30), p)
    K.plant(c, x, y, s)
    c.restore()


def grade(c, warm=0.06, glow=0.0):
    """Light colour grade over the frame (warm overlay + subtle top light)."""
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(0, 1920)],
                                               [C('#fff2d6', warm), C('#000000', warm * 0.6)]))
    c.drawRect(skia.Rect.MakeWH(1080, 1920), p)


def goldfish(c, x, y, s=1.0, t=0.0, ang=0.0, dir=1, expr='shock', mouth=0.5, eye_pop=0.0, look=(0.0, 0.0),
             facing=0.6, tuft=True, flap=1.0, alpha=1.0, wet=1.0):
    """Cartoon goldfish with the boy's black tuft. (x, y) is the body centre, dir=1 faces right."""
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    c.scale(dir * s, s)
    lw = 7.0
    body, belly, fin = '#ff8a3d', '#ffc27a', '#ff6a2a'
    fl = math.sin(t * 16) * 12 * flap
    shape(c, [(-82, 0), (-158, -62 + fl), (-136, fl * 0.3), (-158, 62 + fl)], fin, lw)
    for k in (-1, 1):
        c.drawLine(-100, k * 6, -146, k * 40 + fl * 0.8, stroke('#d9561f', 4))
    shape(c, [(-46, -52), (-14, -102 - fl * 0.3), (34, -58)], fin, lw)
    c.drawOval(skia.Rect.MakeLTRB(-102, -66, 102, 66), fill(body))
    c.save()
    pa = skia.Path()
    pa.addOval(skia.Rect.MakeLTRB(-102, -66, 102, 66))
    c.clipPath(pa, skia.ClipOp.kIntersect, True)
    c.drawOval(skia.Rect.MakeLTRB(-90, 4, 96, 96), fill(belly))
    for i in range(3):
        for j in range(2):
            cx, cy = -60 + i * 30, -24 + j * 30 + (i % 2) * 12
            pa2 = skia.Path()
            pa2.addArc(skia.Rect.MakeXYWH(cx - 13, cy - 13, 26, 26), 300, 120)
            c.drawPath(pa2, stroke('#d9561f', 4))
    if wet > 0:
        c.drawOval(skia.Rect.MakeLTRB(-40, -52, 40, -34), fill('#ffffff', 0.45 * wet))
    c.restore()
    c.drawOval(skia.Rect.MakeLTRB(-102, -66, 102, 66), stroke(INK, lw))
    pa3 = skia.Path()
    pa3.addArc(skia.Rect.MakeXYWH(-6, -44, 50, 88), 100, 160)
    c.drawPath(pa3, stroke(INK, 5))
    pf = math.sin(t * 22) * 14 * flap
    shape(c, [(-6, 20), (-46, 44 + pf), (-30, 58 + pf), (8, 34)], fin, 5)
    if tuft:
        for i, a in enumerate((-30, -8, 14)):
            r = math.radians(a - 90)
            bx, by = 46 + math.cos(r) * 58, -4 + math.sin(r) * 58
            perp = (-math.sin(r), math.cos(r))
            tx, ty = bx + math.cos(r + 0.25) * 34, by + math.sin(r + 0.25) * 34
            shape(c, [(bx + perp[0] * 10, by + perp[1] * 10), (tx, ty), (bx - perp[0] * 10, by - perp[1] * 10)],
                  '#1d1d24', 0)
    fq = dict(expr=expr, eye_pop=eye_pop, look=look, facing=facing, mouth='none', hair=None)
    c.save()
    c.translate(50, -10)
    S.face(c, fq, 50, t)
    c.restore()
    mo = clamp(mouth)
    c.drawOval(skia.Rect.MakeLTRB(88, 10 - 4 - 12 * mo, 108, 10 + 4 + 12 * mo), fill('#c23a2a'))
    c.drawOval(skia.Rect.MakeLTRB(88, 10 - 4 - 12 * mo, 108, 10 + 4 + 12 * mo), stroke(INK, 5))
    c.restore()
