import sys
sys.path.insert(0, '/home/claude/stick'); sys.path.insert(0, '/home/claude/stick/ghost')
import skia
import ghost_kit as GK
W, H = 1080, 1920
tiles = []
def tile(fn):
    sf = skia.Surface(W, H); c = sf.getCanvas(); c.clear(skia.ColorWHITE); fn(c); tiles.append(sf.makeImageSnapshot())
def t1(c):
    GK.bedroom(c, 0.3)
    for k, x in enumerate((300, 700)):
        p = GK.ghost_pose(x, 1050, 1.0, 0.3 + k, expr='happy' if k == 0 else 'shock', al1=-40, al2=-120, ar1=40, ar2=120)
        GK.ghost_hero(c, p, 0.3 + k)
def t2(c):
    GK.living(c, 1.0)
    GK.poster(c, 540, 800, 1.6, -4, 0.2)
    GK.dog(c, 540, GK.G, 0.1, 1.6, -1, 'bark')
def t3(c):
    GK.living(c, 1.0)
    GK.dog(c, 300, GK.G, 0.3, 1.6, 1, 'stare')
    GK.dog(c, 780, GK.G, 0.3, 1.6, -1, 'sad')
for f in (t1, t2, t3):
    tile(f)
sheet = skia.Surface(W, H // 3); c = sheet.getCanvas()
for i, im in enumerate(tiles):
    c.drawImage(im.resize(W // 3, H // 3), i * W // 3, 0)
sheet.makeImageSnapshot().save('/home/claude/stick/ghost/kit_test2.png', skia.kPNG)
