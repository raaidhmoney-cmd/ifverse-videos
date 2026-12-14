import sys
sys.path.insert(0, '/home/claude/stick')
import skia
import stick as S
import kit as K
from stick import C, pose, figure

JG_PJ = dict(hair='pony', hair_col='#6b3e26', top='#cdb8ff', pants='#a991f0')
JB_PJ = dict(hair='boy', hair_col='#6b3e26', top='#cdb8ff', pants='#a991f0')
JB = dict(hair='boy', hair_col='#6b3e26', top='#8e5cf0', pants='#3f5a8a')
BRO = dict(hair='boy', hair_col='#2b1d14', top='#ff9f1c', pants='#3f5a8a')
F1 = dict(hair='pony', hair_col='#1d1d24', dress='#ff8fb8')
F2 = dict(hair='bun', hair_col='#d08a3c', dress='#4fc3c6')
sf = skia.Surface(1080, 1920)
c = sf.getCanvas()
K.room(c, 1560, 330)
for i, (st, ex) in enumerate([(JG_PJ, 'happy'), (JB_PJ, 'shock'), (JB, 'grin'), (BRO, 'normal'), (F1, 'happy'), (F2, 'smile')]):
    x = 110 + i * 172
    figure(c, pose(x=x, y=0, s=0.62, ground=1500 if i < 3 else 1700, expr=ex, **st), 0.0)
sf.makeImageSnapshot().resize(540, 960).save('qa/looks.png', skia.kPNG)
