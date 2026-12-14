"""Cover / thumbnail frame for IF I WERE A BABY.   python cover_baby.py [t] [out]"""
import sys

sys.path.insert(0, '/home/claude/stick')
sys.path.insert(0, '/home/claude/stick/boy')
sys.path.insert(0, '/home/claude/stick/old')
sys.path.insert(0, '/home/claude/stick/baby')
import skia  # noqa: E402

import baby_edit as E  # noqa: E402
import stick as S  # noqa: E402

t = float(sys.argv[1]) if len(sys.argv) > 1 else 50.75
out = sys.argv[2] if len(sys.argv) > 2 else '/home/claude/stick/deliver/If I Were a Baby - cover.jpg'
sf = skia.Surface(1080, 1920)
c = sf.getCanvas()
E.scene(c, t, False)
E.vignette(c)
c.save()
c.translate(540, 330)
c.rotate(-4)
S.rrect(c, -490, -150, 980, 300, 46, '#141418', 0)
S.text(c, 'IF I WERE', 0, -30, 110, '#ffffff', outline=0)
S.text(c, 'A BABY', 0, 110, 132, '#ffb3d1', outline=0)
c.restore()
c.save()
c.translate(540, 1660)
c.rotate(3)
S.rrect(c, -370, -80, 740, 150, 40, '#ff2d55', 10)
S.text(c, 'MY FIRST WORD', 0, 28, 84, '#ffffff', outline=0)
c.restore()
sf.makeImageSnapshot().save(out, skia.kJPEG, 93)
print(out)
