import sys; sys.argv = ['x', 'none']
from film import *
s_, c = surf(W, H); t = 1.; SPL[0] = W/2
def L(c): sky(c, t, DAY, cx=0, hy=790); yard(c, True, t); sd(c, -80); rd(c, -80, 0, P(STD, n=(.30, -.16), f=(.10, .02)), t, 1, False); money(c, 62, -258, 5, .9); hs(c, 190, 0, P(UP, n=(.18, -.26), f=(-.1, -.28)), t, -1, True, 270)
def R(c): sky(c, t, DAY, cx=300, hy=790, sun=(1790, 120)); yard(c, False, t); J = pd(c, -110, 0, POINT, t, 1, False); finger(c, J); bike(c, 96, 0, rgb('#4a86c9')); yo(c, 262, 0, ASK, t, -1, True, 270)
half(c, t, True, 50, -222, 1.30, L); half(c, t, False, 60, -222, 1.30, R); line_(c); text(c, 'RICH DAD', 480, 1052, 158, rgb('#ffd25e'), font='Anton', sp=5, out=.06); text(c, 'POOR DAD', 1440, 1052, 158, W1, font='Anton', sp=5, out=.06); circ(c, 960, 992, 88, INK); circ(c, 960, 992, 76, rgb('#e0383a')); text(c, 'VS', 960, 1029, 92, W1, font='Anton', sp=3, out=0)
cv2.imwrite('/home/claude/neon2/out3/17 - Rich Dad vs Poor Dad thumbnail.jpg', cv2.resize(finish(s_), (1280, 720), interpolation=cv2.INTER_AREA), [1, 93])
