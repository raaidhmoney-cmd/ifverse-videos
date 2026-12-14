import sys
sys.path.insert(0, '/home/claude/stick/santa')
import skia
import santa_kit as SK
import santa_sets as SS

W, H = 1080, 1920
panels = []

def p_hook(c, t):
    SS.north_pole(c, t, 0.0, ('HOUSES TONIGHT', '2,000,000,000'))
    for i, x in enumerate((-150, 80, 1050, 1250)):
        SK.elf(c, t, x, SK.G, 0.62, i, 'excited', 0.3 if x < 540 else -0.3)
    SK.santa(c, t, 560, SK.G, 1.25, 1.2, 'shock', 0.0, al1=-150, ar1=150, al2=-170, ar2=170)

def p_list(c, t):
    SS.office(c, t)
    SK.big_list(c, 540, 1050, 820, 1100, t, me_u=0.0, stamp_u=1.0, ring=1.0)

def p_list2(c, t):
    SS.office(c, t)
    SK.big_list(c, 540, 1050, 820, 1100, t, me_u=1.0, dog_u=1.0)

def p_barn(c, t):
    SS.barn(c, t)
    for i, x in enumerate((180, 540, 900)):
        SK.reindeer(c, t, x, SK.G, 0.95, i, 'angry', 0.0, sign=[('ON STRIKE', 'NO CARROTS', 'UNFAIR!')[i], ('!!!', 'NO FLY', ':(')[i]])
    SK.santa(c, t, 640, SK.G + 120, 1.0, 1.2, 'worried', -0.3)

def p_night(c, t):
    SS.modern_roof(c, t)
    SK.sleigh(c, 900, 1170, 0.9, t)
    SK.santa(c, t, 360, 1110, 1.0, 1.2, 'confused', 0.4)

def p_living(c, t):
    SS.living_room(c, t)
    SK.dog(c, 300, 1560, t, 1.0, 1, 'bark')
    SK.santa(c, t, 720, 1560, 0.95, 1.2, 'panic', -0.4, al1=-150, ar1=150, al2=-160, ar2=160)

def p_chim(c, t):
    SS.chimney_cut(c, t)
    SK.santa(c, t, 540, None, 1.0, 1.7, 'strain', 0.0, y=1000)

def p_house(c, t):
    SS.hero_house(c, t)
    SK.flying_team(c, 700, 420, 0.6, t)

def p_globe(c, t):
    SS.space(c, t)
    SK.globe(c, 540, 1150, 420, t, 1.0)
    SK.santa(c, t, 540, 735, 0.45, 1.1, 'panic', 0.0)

def p_morning(c, t):
    SS.living_room(c, t, morning=True, plate=False)
    SK.kid(c, t, 400, 1560, 1.0, 'cry', 0.2)
    SK.coal(c, 560, 1180, 0.9, 10, t)

for fn in (p_hook, p_list, p_list2, p_barn, p_night, p_living, p_chim, p_house, p_globe, p_morning):
    surf = skia.Surface(W, H)
    c = surf.getCanvas()
    c.clear(skia.ColorWHITE)
    try:
        fn(c, 1.3)
    except Exception as e:
        import traceback; print(fn.__name__, 'FAILED'); traceback.print_exc(limit=3)
    panels.append(surf.makeImageSnapshot())
sc = 0.3
cols = 5
out = skia.Surface(int(W * sc * cols), int(H * sc * 2))
oc = out.getCanvas()
for i, im in enumerate(panels):
    oc.save(); oc.translate((i % cols) * W * sc, (i // cols) * H * sc); oc.scale(sc, sc); oc.drawImage(im, 0, 0); oc.restore()
out.makeImageSnapshot().save('/home/claude/stick/santa/qa/kit_sheet.png', skia.kPNG)
print('ok')
