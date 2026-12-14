import sys
sys.path.insert(0, '/home/claude/stick'); sys.path.insert(0, '/home/claude/stick/ghost')
import skia
import ghost_kit as GK
import stick as S
from stick import figure
W, H = 1080, 1920
tiles = []
def tile(fn):
    sf = skia.Surface(W, H); c = sf.getCanvas(); c.clear(skia.ColorWHITE); fn(c); tiles.append(sf.makeImageSnapshot())
def t1(c):
    GK.bedroom(c, 0.3)
    p = GK.ghost_pose(400, 1080, 1.0, 0.3, expr='happy', al1=-40, al2=-120, ar1=40, ar2=120)
    GK.ghost_hero(c, p, 0.3)
def t2(c):
    GK.living(c, 1.0)
    PC = GK.PC
    PC.tv(c, 800, 1330, 0, 'static', 1.0, 1.0); PC.tv_stand(c, 800, 1330)
    p = S.P(**dict(x=300, y=0, s=1.0, ground=GK.G, facing=0.3, expr='angry', **GK.DAD)) if hasattr(S, 'P') else GK.P(x=300, y=0, s=1.0, ground=GK.G, facing=0.3, expr='angry', **GK.DAD)
    figure(c, p, 0.0)
    GK.dog(c, 620, GK.G, 0.1, 0.95, -1, 'bark')
    GK.woof(c, 700, 1180, 1.0)
    GK.thermostat(c, 980, 900, 1.0, '60', 1.0)
def t3(c):
    g = GK.bathroom(c, 0.0)
    GK.mirror_inside(c, g, 0.0, brush=(520, 860, -10))
    GK.spooky(c, 0.0, 0.8)
    p = GK.ghost_pose(520, 1180, 1.0, 0.0, expr='excited', facing=0.0)
    GK.ghost_hero(c, p, 0.0)
def t4(c):
    GK.living(c, 1.0)
    GK.poster(c, 540, 900, 1.4, -4, 0.2)
    GK.fridge(c, 60, GK.G, 300, 1000, 1.0)
    GK.mug(c, 900, 1300, 1.2, 1.0, 1.0, 0.4)
    GK.stamp(c, 'GROUNDED', 540, 1500, 1.0)
for f in (t1, t2, t3, t4):
    tile(f)
sheet = skia.Surface(W * 4 // 3, H // 3); c = sheet.getCanvas()
for i, im in enumerate(tiles):
    c.drawImage(im.resize(W // 3, H // 3), i * W // 3, 0)
sheet.makeImageSnapshot().save('/home/claude/stick/ghost/kit_test.png', skia.kPNG)
