import sys; sys.argv = ['x', 'none']
from film import *
s_, c = surf(W, H); t = 1.; BDX[0] = -3000
c.save(); ca(c, 60, -470, .93); arena(c, t, 0, (0, .5, 1, .5, 0)); shade(c, 60, -300, 1000, (1, .14, .10), .38); c.restore(); gloom(c, .12)
c.save(); ca(c, 60, -470, .93); life_(c, 560, P(hip=.44, lean=.34, n=(.16, -.02), f=(-.20, .10), nf=(.2, 0), ff=(-.2, 0), head=.2), t, -1, h=1120, label=None, big=1.1); shade(c, -430, -40, 620, (1, .95, .85), .34, ry=150); J = man(c, -330, 30, 900, P(LYING, head=-.25), -1); [mitt(c, *J[k], 62, RED_, '', -1) for k in ('fh', 'nh')]; c.restore()
text(c, '9', 330, 560, 560, rgb('#ff3b2a'), font='Anton', sp=0, out=.05); text(c, 'LIFE', 845, 260, 180, W1, font='Anton', sp=8, out=.06); text(c, 'YOU', 640, 850, 120, W1, sp=5)
cv2.imwrite('/home/claude/neon2/out3/9 - thumbnail.jpg', cv2.resize(finish(s_), (1280, 720), interpolation=cv2.INTER_AREA), [1, 93])
