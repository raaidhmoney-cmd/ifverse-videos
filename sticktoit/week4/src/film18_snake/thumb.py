import sys; sys.argv = ['x', 'none']
from film import *
s_, c = surf(W, H); t = .02; jungle(c, t); c.save(); c.translate(W/2 + 10, 1120); c.scale(1.1, 1.1); c.translate(-W/2 - 20, -1060); serpent(c, t, .95, holder(t, .95, W1)); c.restore(); title(c, t, 1.2)
cv2.imwrite('/home/claude/neon2/out3/18 - Who Can Escape the Snakes Stomach thumbnail.jpg', finish(s_), [1, 92])
