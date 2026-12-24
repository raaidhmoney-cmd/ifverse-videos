import sys; sys.argv = ['x', 'none']
from film import *
s_, c = surf(W, H); c.save(); ca(c, -10, -262, 1.42); stage(c, 1., 0, 1.42, laugh=1.); c.restore(); gloom(c, .30); c.save(); ca(c, -10, -262, 1.42); shade(c, 0, -300, 620, (1, .9, .65), .45); lifter(c, 0, 2., WORDS, 1., name=None, dip=.10); J = None; mop(c, -470, -40, 1.35, 250) if False else None; c.restore()
text(c, 'THEY LAUGHED.', W/2, 232, 205, GOLD, font='Anton', sp=8, out=.055)
cv2.imwrite('/home/claude/neon2/out3/12 - He Took the Stage thumbnail.jpg', cv2.resize(finish(s_), (1280, 720), interpolation=cv2.INTER_AREA), [1, 93])
