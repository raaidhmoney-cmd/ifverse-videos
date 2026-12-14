"""Render raw scene stills (no edit) at given times for a quick look: python3 ep_stills.py out.png t1 t2 ..."""
import sys
sys.path.insert(0, '/home/claude/stick/phone')
import numpy as np  # noqa: E402
import skia  # noqa: E402
from PIL import Image  # noqa: E402
import phone_ep as B  # noqa: E402


def frame(t):
    s = skia.Surface(1080, 1920)
    c = s.getCanvas()
    c.clear(skia.ColorWHITE)
    for t0, t1, fn in B.SHOTS:
        if t0 <= t < t1:
            c.save()
            fn(c, t)
            c.restore()
            break
    return s.makeImageSnapshot().toarray()[:, :, :3][:, :, ::-1]


if __name__ == '__main__':
    out = sys.argv[1]
    ts = [float(x) for x in sys.argv[2:]]
    tiles = [Image.fromarray(np.ascontiguousarray(frame(t))).resize((270, 480)) for t in ts]
    cols = 7
    rows = (len(tiles) + cols - 1) // cols
    sheet = Image.new('RGB', (cols * 270, rows * 480), 'white')
    for i, im in enumerate(tiles):
        sheet.paste(im, ((i % cols) * 270, (i // cols) * 480))
    sheet.save(out)
    print('ok')
