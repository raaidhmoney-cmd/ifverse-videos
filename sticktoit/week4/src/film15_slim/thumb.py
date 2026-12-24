import sys; sys.argv = ['x', 'none']
from film import *
s_, c = surf(W, H); t = 1.; c.save(); ca(c, 210, -400, 1.28); wall(c, 'day', t, 210, 1.28); mirror_(c, t, lambda c: buff(c, 40, -46, 610, FLEX(1), 1., True, 1, shadow_=False)); shade(c, 40, -430, 420, (1, .9, .6), .25); buff(c, -235, 90, 500, FLEX(1), 0., True, 1); c.restore(); text(c, 'ONLY HE', 1490, 480, 200, W1, font='Anton', sp=8, out=.055); text(c, 'SAW IT', 1490, 700, 200, GOLD, font='Anton', sp=8, out=.055)
cv2.imwrite('/home/claude/neon2/out3/15 - The Wind Blew Him Away thumbnail.jpg', cv2.resize(finish(s_), (1280, 720), interpolation=cv2.INTER_AREA), [1, 93])
