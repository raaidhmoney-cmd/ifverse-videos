import sys; sys.argv = ['x', 'none']
from film import *
s_, c = surf(W, H); t = 30.; outside(c, t, 0, 1.6, 900)
c.save(); ca(c, 780, -262, 1.62); carriage(c, 7, t, 0, lamp=.9, plate=('', 0.)); c.restore()
gloom(c, .30); shade(c, 960, 640, 900, (1, .42, .18), .42); shade(c, 960, 700, 420, (1, .85, .6), .22)
r = random.Random(6)
for side_ in (-1, 1):                                        # what he put off, left and right
    for col in range(3):
        for row in range(6): bx(c, 960 + side_*(610 + 250*col) + r.uniform(-8, 8), 1110 - 184*row, 0, WORDS[(col*5 + row*3 + (side_ > 0)*7) % len(WORDS)], 1.62, r.uniform(-.05, .05))
c.set_source_rgba(.03, .02, .06, .48); c.rectangle(0, 0, W, H); c.fill(); shade(c, 960, 760, 560, (1, .62, .3), .55)
J = who(c, 930, t, P(hip=.37, lean=.10, n=(.30, -.34), f=(-.27, -.35), nf=(.27, 0), ff=(-.27, 0), head=.18), None, 1, 0., 1062, 745)
hy = max(J['nh'][1], J['fh'][1]); print(J['nh'], J['fh'], J['head'])
c.save(); c.translate(960, hy + 6); c.rotate(-.03); bx(c, 0, 0, 0, '', 1., 0, .55, wd=1330, ht=330); text(c, 'TOMORROW', 0, -62, 246, INK, font='Anton', sp=8, out=0); c.restore()
text(c, 'YOU', 1300, 790, 160, W1, sp=6)
cv2.imwrite('/home/claude/neon2/out3/8 - thumbnail.jpg', cv2.resize(finish(s_), (1280, 720), interpolation=cv2.INTER_AREA), [1, 93])
