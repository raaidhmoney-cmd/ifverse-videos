"""the crowd: eight friends you can tell apart at a glance"""
from w import *
PC = [rgb('#e08a6b'), rgb('#7fb7e6'), rgb('#e6c76a'), rgb('#b590dc'), rgb('#86c79a'), rgb('#e58fb0'), rgb('#c0a183'), rgb('#8fd0cc')]
def hat_(kind, col):
    def f(c, J, h):
        hx, hy = J['head']; r = .112*h; c.save(); c.translate(hx, hy)
        if kind == 'cap': c.new_sub_path(); c.arc(0, -r*.28, r*.98, PI, 2*PI); c.close_path(); c.set_source_rgba(*col); c.fill_preserve(); c.set_source_rgba(*INK); c.set_line_width(max(4, h*.012)); c.stroke(); box(c, r*.35, -r*.42, r*1.25, r*.24, col, r*.1, INK, max(4, h*.010))
        if kind == 'top': box(c, -r*.62, -r*2.05, r*1.24, r*1.25, col, r*.12, INK, max(4, h*.012)); box(c, -r*1.05, -r*.96, r*2.1, r*.24, col, r*.1, INK, max(4, h*.010))
        if kind == 'beanie': c.new_sub_path(); c.arc(0, -r*.25, r*1.02, PI, 2*PI); c.close_path(); c.set_source_rgba(*col); c.fill_preserve(); c.set_source_rgba(*INK); c.set_line_width(max(4, h*.012)); c.stroke(); box(c, -r*1.08, -r*.42, r*2.16, r*.36, mixc(col, W1, .25), r*.14, INK, max(4, h*.010)); circ(c, 0, -r*1.38, r*.24, INK); circ(c, 0, -r*1.38, r*.17, W1)
        if kind == 'glasses': [(circ(c, x*r, -r*.02, r*.31, INK), circ(c, x*r, -r*.02, r*.23, (.75, .9, 1, .85))) for x in (.02, .64)]; ln(c, [(r*.25, -r*.04), (r*.42, -r*.04)], r*.10, INK)
        if kind == 'shades': box(c, -r*.28, -r*.22, r*.55, r*.36, INK, r*.1); box(c, r*.40, -r*.22, r*.52, r*.36, INK, r*.1); ln(c, [(-r*.9, -r*.1), (r*.8, -r*.12)], r*.09, INK)
        if kind == 'bun': circ(c, -r*.35, -r*1.25, r*.50, INK); circ(c, -r*.35, -r*1.25, r*.40, col)
        if kind == 'chef': [circ(c, x*r, -r*1.55, r*.52, INK) for x in (-.55, 0, .55)]; box(c, -r*.80, -r*1.45, r*1.6, r*.80, W1, r*.08, INK, max(4, h*.010)); [circ(c, x*r, -r*1.55, r*.43, W1) for x in (-.55, 0, .55)]; box(c, -r*.72, -r*1.30, r*1.44, r*.3, W1)
        c.restore()
    return f
PH = [('cap', rgb('#c23a3a')), ('glasses', None), ('beanie', rgb('#3a7f6a')), ('shades', None), ('top', rgb('#2b2f45')), ('bun', rgb('#7a2f4a')), (None, None), ('cap', rgb('#e8e8f0'))]
def pal(c, i, x, y, p, f, face_=1, h=500, t=0., a=1.):
    i %= 8; k, cc = PH[i]; f = dict(f); f['o'] *= bl(t, i*.37) if t else 1; p = alive(p, t, i*1.3); J = guy(c, x, y, h, p, face_, col=PC[i], lw=.070, hk=.112, fc=f, hair=None if k in ('cap', 'top', 'beanie') else mixc(PC[i], INK, .72), shoes=OFF, a=a)
    if k and a > .5: c.save(); c.translate(J['head'][0], J['head'][1]); c.scale(face_, 1); c.translate(-J['head'][0], -J['head'][1]); hat_(k, cc)(c, J, h); c.restore()
    return J
def buddy(c, x, y, p, f, face_=1, h=520, t=0., hat='beanie', a=1.):      # the one who stays
    f = dict(f); f['o'] *= bl(t, 1.9) if t else 1; p = alive(p, t, 2.); J = guy(c, x, y, h, p, face_, col=rgb('#8fd8a6'), lw=.070, hk=.112, fc=f, hair=None if hat else rgb('#3a2a20'), shoes=rgb('#a5552f'), a=a)
    if hat: c.save(); c.translate(J['head'][0], J['head'][1]); c.scale(face_, 1); c.translate(-J['head'][0], -J['head'][1]); hat_(hat, rgb('#d8783a') if hat != 'chef' else W1)(c, J, h); c.restore()
    return J
def kid_(c, x, y, s=1., face_=1, t=0., f=None, p=None): return boy(c, x, y, p or STANDK, f or F(o=1.1*bl(t, .2), m=.6), 1., face_, h=300*s)
