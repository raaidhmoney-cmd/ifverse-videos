"""Cover / thumbnail frame for IF I WERE A FISH."""
import sys

sys.path.insert(0, '/home/claude/stick/fish')
import skia  # noqa: E402

import edit_fish as E  # noqa: E402
import kit as K  # noqa: E402
import stick as S  # noqa: E402

t = float(sys.argv[1]) if len(sys.argv) > 1 else 66.1
out = sys.argv[2] if len(sys.argv) > 2 else '/home/claude/stick/deliver/If I Were a Fish - cover.jpg'
sf = skia.Surface(1080, 1920)
c = sf.getCanvas()
E.scene(c, t, False)
E.vignette(c)
c.save()
c.translate(540, 330)
c.rotate(-4)
S.rrect(c, -470, -150, 940, 300, 46, '#141418', 0)
S.text(c, 'IF I WERE', 0, -30, 110, '#ffffff', outline=0)
S.text(c, 'A FISH', 0, 110, 150, '#ffb347', outline=0)
c.restore()
c.save()
c.translate(540, 1660)
c.rotate(3)
S.rrect(c, -330, -80, 660, 150, 40, '#ff2d55', 10)
S.text(c, '20 FISH RULES', 0, 28, 84, '#ffffff', outline=0)
c.restore()

sf.makeImageSnapshot().save(out, skia.kJPEG, 93)
print(out)
