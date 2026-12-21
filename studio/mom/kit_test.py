import sys
sys.path.insert(0,'/home/claude/stick/mom'); sys.path.insert(0,'/home/claude/stick')
import skia, stick as S, mom_kit as M
from stick import C
sets=[M.master_bedroom,M.upstairs_hall,M.kitchen,M.living,M.dining,M.laundry_room]
sf=skia.Surface(810,960); cs=sf.getCanvas(); cs.clear(C('#333333'))
big=skia.Surface(1080,1920)
for k,fn in enumerate(sets):
    c=big.getCanvas(); c.clear(C('#ffffff')); c.save(); fn(c,0.5)
    if k==0: M.person(c,0.5,M.HM,300,expr='shock'); 
    if k==1:
        p,j=M.person(c,0.5,M.HM,540,expr='blank'); M.eyebags(c,j); M.mug(c,j['hr'][0] if 'hr' in j else 640,1180,1.0,1,0.5)
    if k==2:
        M.counter(c,100,1000); [M.lunchbox(c,250+i*250,1150,('#ff4d4d','#5ad1ff','#ffd23f')[i]) for i in range(3)]; M.sandwich(c,500,1000)
    if k==3: M.person(c,0.5,M.SON,400,expr='shout'); M.person(c,0.5,M.DAD,760,expr='normal'); M.shoe(c,600,1500)
    if k==4: M.person(c,0.5,M.MOMS,700,expr='happy'); M.pancakes(c,300,1200); M.fridge(c,-100+400,1560,1)
    if k==5: M.laundry_pile(c,540,1560); [M.sock(c,200+i*60,900,1,i*30,M.SOCK_COLS[i]) for i in range(12)]; M.basket(c,850,1560)
    c.restore()
    img=big.makeImageSnapshot().resize(270*3//3*1,480)
    cs.drawImage(img,(k%3)*270*3//3*1*1 if False else (k%3)*810//3*1, (k//3)*480)
sf.makeImageSnapshot().save('qa/kit.png',skia.kPNG)
