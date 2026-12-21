"""Cover / thumbnail frame for I WOKE UP AS MY MOM.   python cover_phone.py [t] [out]"""
import sys

sys.path.insert(0, '/home/claude/stick')
sys.path[:0] = ['/home/claude/stick/santa', '/home/claude/stick/teacher', '/home/claude/stick/mom', '/home/claude/stick/phone', '/home/claude/stick/hero', '/home/claude/stick/ghost']
import skia  # noqa: E402

import teacher_edit as E  # noqa: E402
import stick as S  # noqa: E402

t = float(sys.argv[1]) if len(sys.argv) > 1 else 38.6
out = sys.argv[2] if len(sys.argv) > 2 else '/home/claude/stick/deliver/I Woke Up as My Teacher - cover.jpg'
sf = skia.Surface(1080, 1920)
c = sf.getCanvas()
E.scene(c, t, False)
E.vignette(c)
c.save()
c.translate(540, 330)
c.rotate(-4)
S.rrect(c, -500, -150, 1000, 300, 46, '#141418', 0)
S.text(c, 'I WOKE UP AS', 0, -30, 104, '#ffffff', outline=0)
S.text(c, "MY TEACHER", 0, 110, 110, '#ffd23f', outline=0)
c.restore()
sf.makeImageSnapshot().save(out, skia.kJPEG, 93)
print(out)
