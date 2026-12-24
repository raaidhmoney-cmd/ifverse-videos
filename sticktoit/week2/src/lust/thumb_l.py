from lust import *
s_, c = surf(W, H); bgroom(c, 0, 1.0); pinkedge(c, .55)
c.save(); ca(c, 0, 0, 1.); lust(c, 600, 1800, 2300, 1.3, face_=-1, n=(.318, .072), f=(-.14, .2), rise=1., cn=[.1, .9, 1., 1.1]); c.restore()
c.save(); ca(c, 560, -1905, .92); guy(c, 0, 0, 2250, P(STAND, head=-.08), 1, col=MAN, lw=.068, hk=.112, fc=F(o=1.15, lx=.9, ly=-.25, pk=1., bh=.7, m=.2, mo=.35), hair=HAIR); c.restore()
text(c, "2 AM", 990, 330, 290, w_, font="Anton", sp=8, out=.05)
im = finish(s_); cv2.imwrite('/home/claude/neon2/out/lust_thumb.jpg', cv2.resize(im, (1280, 720), interpolation=cv2.INTER_AREA), [1, 93])
