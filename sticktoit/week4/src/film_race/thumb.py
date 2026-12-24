import sys; sys.argv = ['x', 'none']
from film import *
s_, c = surf(W, H); t = 2.; c.save(); ca(c, 190, -395, 1.22); stadium(c, t, 'night', 0., tape=False); shade(c, -150, 20, 520, (1, .9, .6), .4, ry=120)
J = fr(c, -150, P(STANDL, head=-.1), t, -1, 30, h=560, label=None); light(c, J['nh'][0], J['nh'][1] - 20, 1.5); c.restore()
text(c, 'HE', 1390, 560, 270, W1, font='Anton', sp=8, out=.05); text(c, 'STOPPED.', 1390, 840, 270, GOLD, font='Anton', sp=6, out=.05)
cv2.imwrite('/home/claude/neon2/out3/11 - His Friend Stopped thumbnail.jpg', cv2.resize(finish(s_), (1280, 720), interpolation=cv2.INTER_AREA), [1, 93])
