"""Cover / thumbnail frame for IF I WERE A BILLIONAIRE.   python cover_bill.py [t] [out]"""
import sys

sys.path.insert(0, '/home/claude/stick')
sys.path.insert(0, '/home/claude/stick/boy')
sys.path.insert(0, '/home/claude/stick/old')
sys.path.insert(0, '/home/claude/stick/baby')
sys.path.insert(0, '/home/claude/stick/billionaire')
import skia  # noqa: E402

import bill_edit as E  # noqa: E402
import stick as S  # noqa: E402

t = float(sys.argv[1]) if len(sys.argv) > 1 else 1.62
out = sys.argv[2] if len(sys.argv) > 2 else '/home/claude/stick/deliver/If I Were a Billionaire - cover.jpg'
sf = skia.Surface(1080, 1920)
c = sf.getCanvas()
E.scene(c, t, False)
E.vignette(c)
c.save()
c.translate(540, 330)
c.rotate(-4)
S.rrect(c, -490, -150, 980, 300, 46, '#141418', 0)
S.text(c, 'IF I WERE', 0, -30, 110, '#ffffff', outline=0)
S.text(c, 'A BILLIONAIRE', 0, 110, 112, '#f2c14e', outline=0)
c.restore()
c.save()
c.translate(540, 1660)
c.rotate(3)
S.rrect(c, -390, -80, 780, 150, 40, '#2e7d32', 10)
S.text(c, '$1,000,000,000', 0, 28, 84, '#ffffff', outline=0)
c.restore()
sf.makeImageSnapshot().save(out, skia.kJPEG, 93)
print(out)
