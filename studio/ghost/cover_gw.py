"""Cover / thumbnail frame for IF I WERE A GHOST.   python cover_gw.py [t] [out]"""
import sys

sys.path.insert(0, '/home/claude/stick')
sys.path.insert(0, '/home/claude/stick/boy')
sys.path.insert(0, '/home/claude/stick/old')
sys.path.insert(0, '/home/claude/stick/baby')
sys.path.insert(0, '/home/claude/stick/billionaire')
sys.path.insert(0, '/home/claude/stick/ghost')
import skia  # noqa: E402

import gw_edit as E  # noqa: E402
import stick as S  # noqa: E402

t = float(sys.argv[1]) if len(sys.argv) > 1 else 11.7
out = sys.argv[2] if len(sys.argv) > 2 else '/home/claude/stick/deliver/If I Were a Ghost - cover.jpg'
sf = skia.Surface(1080, 1920)
c = sf.getCanvas()
E.scene(c, t, False)
E.vignette(c)
c.save()
c.translate(540, 330)
c.rotate(-4)
S.rrect(c, -490, -150, 980, 300, 46, '#141418', 0)
S.text(c, 'IF I WERE', 0, -30, 110, '#ffffff', outline=0)
S.text(c, 'A GHOST', 0, 110, 120, '#bff3ff', outline=0)
c.restore()
c.save()
c.translate(540, 1660)
c.rotate(3)
S.rrect(c, -390, -80, 780, 150, 40, '#7a5ac8', 10)
S.text(c, 'GHOST SCHOOL', 0, 28, 84, '#ffffff', outline=0)
c.restore()
sf.makeImageSnapshot().save(out, skia.kJPEG, 93)
print(out)
