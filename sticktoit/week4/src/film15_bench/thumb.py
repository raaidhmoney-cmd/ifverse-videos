import sys; sys.argv = ['x', 'none']
from film import *
s_, c = surf(W, H); t = 1.; V(c, 0., 40, -330, 1.42); hall(c, t, 40, 1.42, 1., .02); c.restore(); gloom(c, .25); V(c, 0., 40, -330, 1.42); shade(c, 330, -330, 560, (1, .93, .74), .45); buff(c, -330, 50, 430, FP(n=(.05, .34), f=(-.05, .34)), 0., True, 1); tag(c, -330, -455, 'SKINNY', bad=True); buff(c, 330, 60, 590, FP(n=(.10, .31), f=(-.10, .31), nf=(.13, 0), ff=(-.13, 0)), .95, True, 1); shp(c, [(-150, -300), (0, -300), (0, -350), (90, -265), (0, -180), (0, -230), (-150, -230)], GOLD, 13); c.restore()
text(c, 'THEY LAUGHED', W/2, 205, 165, W1, font='Anton', sp=8, out=.055)
cv2.imwrite('/home/claude/neon2/out3/15 - They Filmed Him thumbnail.jpg', cv2.resize(finish(s_), (1280, 720), interpolation=cv2.INTER_AREA), [1, 93])
