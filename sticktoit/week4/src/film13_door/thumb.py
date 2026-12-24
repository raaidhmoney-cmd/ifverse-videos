import sys; sys.argv = ['x', 'none']
from film import *
s_, c = surf(W, H); t = 1.2; x0, x1 = v0(c, 0., 0, -470, 1.02); walls(c, x0, x1, t); doorF(c, t, dust_=.8); shade(c, 0, -420, 700, (1, .85, .6), .35)
for i in range(22): sd = -1 if i % 2 else 1; k = i//2; folk(c, i, sd*(690 + 74*k), -20 + 40*(k % 3), PANIC(t, i), t, -sd)
me_(c, -10, 30, P(STAND, n=(.10, -.33), f=(-.10, -.33), head=-.05), t, label=None, h=620); water(c, t, x0, x1, 120.); c.restore(); text(c, 'NOBODY TRIED', W/2, 262, 225, GOLD, font='Anton', sp=8, out=.055)
cv2.imwrite('/home/claude/neon2/out3/13 - Nobody Tried the Door thumbnail.jpg', cv2.resize(finish(s_), (1280, 720), interpolation=cv2.INTER_AREA), [1, 93])
