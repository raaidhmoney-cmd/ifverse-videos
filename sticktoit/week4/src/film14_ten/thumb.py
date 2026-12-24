import sys; sys.argv = ['x', 'none']
from film import *
s_, c = surf(W, H); t = 6.2; x0, x1 = V(c, 0., -800, -330, 1.72); room(c, t, x0, x1, door=1., poster=False); shade(c, -1080, -300, 620, (1, .86, .55), .45); kid(c, -1040, 20, P(STAND, n=(.24, -.22), head=-.10), t, 1, h=430, label=None); pplane(c, -885, -400, 1.25, -.45); you_(c, -470, 0, P(SITB, lean=.05, head=-.05), t, -1, h=400, label=None); c.restore(); text(c, 'DID WE', 1300, 235, 190, W1, font='Anton', sp=8, out=.055); text(c, 'MAKE IT?', 1300, 435, 190, GOLD, font='Anton', sp=8, out=.055)
cv2.imwrite('/home/claude/neon2/out3/14 - His 10 Year Old Self Knocked thumbnail.jpg', cv2.resize(finish(s_), (1280, 720), interpolation=cv2.INTER_AREA), [1, 93])
