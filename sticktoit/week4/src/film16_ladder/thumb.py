import sys; sys.argv = ['x', 'none']
from film import *
s_, c = surf(W, H); t = 1.; sky(c, t, 'dusk', cy=-430, z=1.36); view(c, 0., -120, -470, 1.36); world(c, t, .10, (.45, .20, .35, .14)); you(c, LX, 0, LAD(.6), t, .30, 1, 7, lab=(-128, 4))
they(c, LX + 68, -358, REACH, t, 1); they(c, LX - 235, 0, gait(-900, 405, True), t, 0); they(c, LX - 400, 0, gait(-780, 405, True), t, 3); they(c, 190, H1 - 6, gait(200, 405, True), t, 2); c.restore()
text(c, 'THEY USED HIM', W/2, 1715, 140, W1, font='Anton', sp=5, out=.055); text(c, 'AS A LADDER', W/2, 1868, 140, rgb('#ffd25e'), font='Anton', sp=5, out=.055)
cv2.imwrite('/home/claude/neon2/out3/16 - They Used Him as a Ladder thumbnail.jpg', finish(s_), [1, 92])
