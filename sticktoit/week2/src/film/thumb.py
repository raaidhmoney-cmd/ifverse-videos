src = open('/home/claude/neon2/film/film.py').read().split('if __name__')[0]; exec(src)
def T(c):
    blurbg(c, 'th', lambda q: (q.save(), ca(q, 60, -330, 1.7), hall(q, 0., 0., 1., 'night', mark=True), q.restore()), 22); dark(c, .12)
    c.save(); ca(c, 0, 0, 1); guy(c, 740, 1830, 3000, P(gait(1500, 3000), n=(.03, .33)), 1, col=mixc(MAN, rgb('#1a2236'), .45), lw=.068, hk=.112, prop=lambda c_, nh, fh, hd: box(c_, nh[0] - 210, nh[1] + 20, 420, 300, rgb('#4a3a30'), 26, INK, 22)); c.restore()
    c.save(); ca(c, 0, 0, 1); guy(c, -470, 1560, 1700, P(STANDK, head=-.10), 1, col=YEL, lw=.08, hk=.14, fc=F(o=1.3, lx=1, ly=-1, b=1.2, bh=.6, m=-.55), hair=HAIR); c.restore()
    text(c, "NOW?", 1085, 420, 250, YEL, font="Gochi Hand", sp=6, out=.055, rot=-.05)
s_, c_ = surf(W, H); T(c_); im = finish(s_); cv2.imwrite('/home/claude/neon2/out/film thumbnail.jpg', cv2.resize(im, (1280, 720), interpolation=cv2.INTER_AREA), [1, 94])
