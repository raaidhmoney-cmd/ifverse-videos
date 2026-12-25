# VIKING (ice, axe)  vs  KNIGHT (crimson, sword)
from anim8 import *
V=Man('VIKING',0,None,(0,-92)); K_=Man('KNIGHT',0,None,(6,-36)); v,k=V.k,K_.k
b='io'
# 1 --- they meet in the air
v(0,'aover',-345,500,f=1); k(0,'aover',345,530,f=-1)
v(.16,'aover',-300,600); k(.16,'aover',300,620)
v(.30,'ahit',-232,640,e='hit'); k(.30,'ahit',232,650,e='hit')
v(.40,'afol',-228,646); k(.40,'afol',228,652)
v(.62,'tuck',-430,560,rot=-170,ap=50); k(.62,'tuck',430,560,rot=-170,ap=50)
v(.95,'skid',-560,None,rot=-360,ap=30); k(.98,'skid',570,None,rot=-360,ap=30)
v(1.30,'low',-720,rot=-360,e='out'); k(1.34,'low',740,rot=-360,e='out')
# 2 --- he runs, jumps, comes down like a hammer ; the knight goes over him
v(1.38,'run',-700,rot=-360); v(1.90,'crouch',-300,rot=-360,run=True); v(2.02,'leap',-190,360,rot=-360)
v(2.30,'aover',60,690,rot=0,ap=60); v(2.52,'slam',190,None,rot=0,e='in'); v(2.62,'slamf',190,e='out')
k(1.45,'run',720,rot=-360); k(1.98,'crouch',520,rot=-360,run=True); k(2.16,'crouch',505,rot=-360)
k(2.44,'leap',420,560,rot=-300,ap=40); k(2.80,'aover',170,930,rot=-190,ap=40); k(2.92,'ahit',120,930,rot=-170,e='hit')
v(2.76,'crouch',185); v(2.92,'blkh',180,e='hit'); v(3.06,'blkh',182); v(3.20,'low',190,f=-1)
k(3.24,'tuck',-120,560,rot=-40,ap=30); k(3.44,'skid',-330,None,rot=0,ap=0); k(3.52,'skid',-400,rot=0,e='out',f=1); K_.K[-2]['f']=1
# 3 --- three cuts and a kick, all the way across the floor
k(3.60,'run',-390); k(3.84,'upw',-240,run=True); k(3.96,'uph',-160,e='hit'); k(4.06,'upf',-140); k(4.16,'dnw',-90); k(4.28,'dnh',10,e='hit'); k(4.38,'dnf',30); k(4.50,'thw',110); k(4.62,'thh',250,e='hit'); k(4.72,'thh',262)
k(4.84,'kw',400); k(4.96,'kick',470,e='hit'); k(5.10,'kick',476); k(5.30,'guard',500)
v(3.80,'low',200); v(3.96,'blk',215,e='hit'); v(4.12,'low',300); v(4.28,'blkh',350,e='hit'); v(4.44,'low',470); v(4.62,'blk',560,e='hit'); v(4.80,'guard',690)
v(4.96,'hurt',712,e='hit'); v(5.02,'fly',760,250,rot=-20); v(5.38,'fly',1120,190,rot=-150,ap=170); v(5.44,'tuck',1160,70,rot=-200,e='lin'); v(5.74,'tuck',1420,130,rot=-420,ap=110); v(5.98,'skid',1600,None,rot=-720); v(6.34,'low',1780,rot=-720,e='out')
# 4 --- the axe that comes back
v(6.62,'thrw',1770,rot=-720); v(6.80,'thrh',1730,rot=-720,e='hit'); v(6.98,'thrh',1726,rot=-720); v(7.3,'empty',1740,rot=-720)
THROW,CATCH=6.80,9.02
k(6.10,'run',520); k(6.92,'slide',1010,run=True); k(7.02,'limbo',1070); k(7.44,'limbo',1310,e='out'); k(7.62,'rise',1340); k(7.95,'guard',1360); k(8.34,'dnw',1390); k(8.46,'dnw',1392)
k(8.52,'hurt',1410,e='hit'); k(8.76,'ahurt',1530,300,rot=20,ap=60)
v(8.40,'empty',1750,rot=-720); v(8.66,'upcw',1670,rot=-720); v(8.80,'upc',1640,296,rot=-720,e='hit'); v(8.94,'upc',1640,300,rot=-720)
# 5 --- up into the sky: five hits
k(8.80,'ahurt',1545,330,rot=10); k(8.90,'arch',1540,470,rot=-20,e='lin'); k(9.36,'arch',1520,1040,rot=-380,e='out')
v(9.04,'crouch',1650,rot=-720); v(9.12,'crouch',1650,rot=-720); v(9.34,'aover',1800,1010,rot=-720,e='out'); v(9.44,'ahit',1716,1050,rot=-720,e='hit')
def hitk(t,x,y,r,x1,y1,r1,t1): k(t,'ahurt',x,y,rot=r,e='out'); k(t1,'ahurt',x1,y1,rot=r1,e='out')
k(9.44,'arch',1518,1046,rot=-400); k(9.52,'ahurt',1490,1080,rot=-430,e='out'); k(9.66,'arch',1420,1150,rot=-520,e='out')
v(9.50,'afol',1700,1060,rot=-720); v(9.60,'adash',1330,1130,rot=-720,e='in'); v(9.62,'upw',1200,1150,rot=-720,f=1); V.K[-1]['y']=1150; v(9.70,'uph',1235,1170,rot=-720,e='hit')
k(9.70,'arch',1420,1156,rot=-530); k(9.80,'ahurt',1470,1230,rot=-600,e='out'); k(9.92,'arch',1530,1310,rot=-700,e='out')
v(9.76,'upf',1250,1190,rot=-720); v(9.86,'tuck',1560,1360,rot=-540,e='in'); v(9.90,'dnw',1740,1340,rot=-720,f=-1); V.K[-1]['y']=1340; v(9.98,'dnh',1700,1330,rot=-720,e='hit')
k(9.98,'arch',1526,1316,rot=-710); k(10.06,'ahurt',1480,1360,rot=-760,e='out'); k(10.20,'arch',1450,1450,rot=-860,e='out')
v(10.04,'dnf',1690,1330,rot=-720); v(10.16,'crouch',1470,1210,rot=-720,e='in'); V.K[-1]['y']=1210; v(10.26,'fkick',1440,1240,rot=-790,e='hit')
k(10.26,'fly',1452,1470,rot=-880); k(10.62,'arch',1470,1800,rot=-1080,e='out'); k(10.98,'arch',1476,1810,rot=-1160)
v(10.34,'kickr',1440,1260,rot=-760); v(10.62,'tuck',1600,1950,rot=-1080,e='out'); v(10.84,'aover',1640,2010,rot=-1080); v(10.98,'ahit',1610,1960,rot=-1080,e='hit'); v(11.10,'afol',1600,1940,rot=-1080)
k(11.04,'fly',1470,1740,rot=-1130); k(11.24,'fly',1450,60,rot=-1160,e='in'); k(11.30,'lay',1450,40,rot=-1170,e='lin'); k(11.42,'lay',1450,46,rot=-1170,ap=20); k(12.10,'lay',1450,42,rot=-1170)
v(11.56,'tuck',1260,700,rot=-1440,e='in'); v(11.74,'slam',1130,None,rot=-1440,e='in',f=1); v(12.05,'low',1100,rot=-1440)
# 6 --- ENOUGH: he comes back at the speed of light
k(12.36,'kneel',1440,rot=-1080); k(12.60,'kneel',1440,rot=-1080); k(12.80,'roar',1430,rot=-1080,e='hit',f=-1); K_.K[-2]['f']=-1; K_.K[-3]['f']=-1; k(13.16,'roar',1430,rot=-1080)
v(12.70,'guard',1090,rot=-1440); v(12.84,'brace',1070,rot=-1440,e='hit'); v(13.20,'brace',930,rot=-1440,e='out')
k(13.28,'slide',1420,rot=-1080); k(13.40,'thh',930,240,rot=-1080,e='in'); k(13.46,'dnf',560,240,rot=-1080,e='lin'); k(13.56,'upw',470,None,rot=-1080,e='out',f=1)
v(13.36,'brace',930,rot=-1440); v(13.42,'ahurt',940,330,rot=-1430,e='hit'); v(13.62,'arch',960,440,rot=-1500,e='out')
k(13.62,'crouch',470,rot=-1080); k(13.72,'uph',900,470,rot=-1080,e='in'); k(13.80,'upf',1330,820,rot=-1080,e='lin'); k(13.88,'aover',1390,860,rot=-1080,f=-1)
v(13.70,'arch',962,440,rot=-1510); v(13.78,'ahurt',990,520,rot=-1560,e='out'); v(13.94,'arch',1010,600,rot=-1640,e='out')
k(13.96,'aover',1370,860,rot=-1080); k(14.06,'ahit',1060,640,rot=-1080,e='in'); k(14.13,'afol',640,360,rot=-1080,e='lin'); k(14.22,'skid',540,None,rot=-1080,f=1)
v(14.04,'arch',1012,600,rot=-1650); v(14.12,'ahurt',1000,680,rot=-1700,e='out'); v(14.30,'arch',990,760,rot=-1780,e='out')
k(14.30,'crouch',540,rot=-1080); k(14.48,'aover',690,1010,rot=-1080,e='out'); k(14.60,'aover',720,1030,rot=-1080); k(14.72,'ahit',800,930,rot=-1080,e='hit'); k(14.84,'afol',810,900,rot=-1080); k(15.14,'skid',860,None,rot=-1080,ap=10,e='in'); k(15.40,'guard',900,rot=-1080)
v(14.60,'arch',990,790,rot=-1800); v(14.72,'arch',995,790,rot=-1800); v(14.76,'fly',1040,760,rot=-1830); v(15.02,'fly',1560,120,rot=-1950,e='lin'); v(15.08,'tuck',1620,70,rot=-2010,e='lin'); v(15.34,'tuck',1900,150,rot=-2300,ap=90); v(15.54,'skid',2060,None,rot=-2520,f=-1); V.K[-2]['f']=1; v(15.86,'low',2200,rot=-2520,e='out')
# 7 --- frozen, then thrown up on pillars of ice
v(16.14,'stomp0',2190,290,rot=-2520); v(16.30,'stomp',2160,None,rot=-2520,e='hit'); v(16.6,'stomp',2160,rot=-2520); v(17.5,'guard',2170,rot=-2520)
FRZ,BRK=16.62,17.66
k(16.40,'brace',910,rot=-1080); k(16.62,'ice',912,rot=-1080); k(17.50,'ice',912,rot=-1080); k(17.66,'roar',912,rot=-1080,e='hit'); k(17.9,'guard',930,rot=-1080)
PIL=[(960,680,18.10),(1240,470,18.24),(1530,760,18.36),(1830,430,18.02)]     # x, height, when
v(17.72,'stomp0',2160,290,rot=-2520); v(17.92,'stomp',2130,None,rot=-2520,e='hit')
def ptop(i,t): x,h,t0=PIL[i]; u=clamp((t-t0)/.42); return h*(1-(1-u)**3)
def on(i,pose): return ptop(i,99)+PO[pose]['h']
k(18.10,'low',960,rot=-1080); k(18.24,'crouch',960,PO['crouch']['h']+ptop(0,18.24),rot=-1080,e='lin'); k(18.34,'crouch',960,PO['crouch']['h']+ptop(0,18.34),rot=-1080,e='lin'); k(18.54,'low',960,on(0,'low'),rot=-1080,e='out')
v(18.12,'run',2100,rot=-2520); v(18.30,'crouch',2010,rot=-2520,run=True); v(18.56,'crouch',1840,on(3,'crouch'),rot=-2520,ap=130); v(18.64,'crouch',1826,on(3,'crouch'),rot=-2520); v(18.94,'crouch',1540,on(2,'crouch'),rot=-2880,ap=190); v(19.02,'crouch',1526,on(2,'crouch'),rot=-2880)
k(18.80,'crouch',960,on(0,'crouch'),rot=-1080); k(18.92,'crouch',964,on(0,'crouch'),rot=-1080); k(19.22,'aover',1070,1240,rot=-1080,e='out'); k(19.36,'ahit',1070,1270,rot=-1080,e='hit'); k(19.48,'afol',1084,1270,rot=-1080)
v(19.22,'aover',1540,1230,rot=-2880,e='out'); v(19.36,'ahit',1500,1262,rot=-2880,e='hit'); v(19.48,'afol',1486,1262,rot=-2880)
k(19.86,'crouch',1530,on(2,'crouch'),rot=-720,ap=120); k(19.98,'upw',1530,on(2,'upw'),rot=-720,f=-1)
v(19.82,'skid',970,on(0,'skid'),rot=-2520,ap=120); v(19.98,'low',960,on(0,'low'),rot=-2520,f=1)
CUT=20.40
k(20.26,'thw',1530,on(2,'thw'),rot=-720); k(20.40,'uph',1520,on(2,'uph'),rot=-720,e='hit'); k(20.56,'upf',1520,on(2,'upf'),rot=-720)
v(20.40,'low',960,on(0,'low'),rot=-2520); v(20.62,'crouch',950,on(0,'crouch')-30,rot=-2520); v(20.86,'leap',1060,1130,rot=-2520,e='out')
k(20.68,'crouch',1520,on(2,'crouch')-30,rot=-720); k(20.88,'leap',1450,1160,rot=-720,e='out')
ORB=[(20.98,1.0),(21.18,1.),(21.38,1.),(21.58,1.)]           # falling and fighting, round each other
def orb(i,s): a=math.radians(-20+i*168)*1.; cx,cy=1260+i*18,1080-i*215; return cx+s*(-math.cos(a))*205,cy+s*math.sin(a)*95
for i,(t_,_) in enumerate(ORB):
    xa,ya=orb(i,1); xb,yb=orb(i,-1); fa=1 if xb>xa else -1; pp=('ahit','uph','ahit','dnh')[i]; wd=('aover','upw','aover','dnw')[i]
    if i: v(t_-.09,wd,xa-fa*50,ya+15,rot=-2520-360*i,f=fa); k(t_-.09,('aover','dnw','upw','aover')[i],xb+fa*50,yb+15,rot=-720-360*i,f=-fa)
    else: v(t_-.05,wd,xa-40,ya,rot=-2520,f=fa); k(t_-.05,'aover',xb+40,yb,rot=-720,f=-fa)
    v(t_,pp,xa,ya,rot=-2520-360*i,e='hit'); k(t_,('ahit','dnh','uph','ahit')[i],xb,yb,rot=-720-360*i,e='hit')
xa,ya=V.K[-1]['x'],V.K[-1]['y']; sd=1 if xa<K_.K[-1]['x'] else -1
v(21.66,'afol',xa-sd*20,ya-10,rot=-3600); k(21.66,'afol',K_.K[-1]['x']+sd*20,K_.K[-1]['y']-10,rot=-1800)
v(22.02,'skid',900,None,rot=-3960,ap=80,f=1); k(22.04,'skid',1780,None,rot=-2160,ap=80,f=-1)
for M_ in(V,K_): M_.K[-2]['f']=M_.K[-1]['f']
v(22.34,'low',760,rot=-3960,e='out'); k(22.36,'low',1930,rot=-2160,e='out')
# 8 --- lion and wolf
k(22.58,'kneel',1930,rot=-2160); k(22.78,'high',1930,rot=-2160,e='hit'); k(24.9,'high',1930,rot=-2160)
v(22.9,'guard',760,rot=-3960); v(23.5,'stand',750,rot=-3960); v(24.05,'stand',750,rot=-3960); v(24.22,'howl',750,rot=-3960,e='hit'); v(24.98,'howl',750,rot=-3960)
v(25.14,'run',760,rot=-3960); v(25.72,'upw',1080,rot=-3960,run=True); v(25.86,'lock',1150,rot=-3960,e='hit')
k(25.14,'run',1920,rot=-2160); k(25.72,'dnw',1580,rot=-2160,run=True); k(25.86,'lock',1500,rot=-2160,e='hit')
v(26.1,'lock',1160,rot=-3960); k(26.1,'lock',1510,rot=-2160); v(26.55,'lock',1420,rot=-3960); k(26.55,'lock',1770,rot=-2160); v(26.75,'lock',1430,rot=-3960); k(26.75,'lock',1780,rot=-2160); v(27.25,'lock',1160,rot=-3960); k(27.25,'lock',1510,rot=-2160)
v(27.5,'hbw',1165,rot=-3960); v(27.62,'hb',1245,rot=-3960,e='hit'); v(27.8,'hb',1250,rot=-3960)
k(27.58,'lock',1508,rot=-2160); k(27.62,'hurt',1540,rot=-2160,e='hit'); k(27.72,'fly',1600,300,rot=-2190); k(28.06,'tuck',1840,330,rot=-2420,ap=120); k(28.30,'skid',2040,None,rot=-2520); k(28.56,'low',2140,rot=-2520,e='out')
v(28.0,'crouch',1240,rot=-3960); v(28.40,'skid',820,None,rot=-4320,ap=220); V.K[-1]['y']=None; v(28.62,'low',700,rot=-4320,e='out')
# 9 --- the last one
k(28.86,'high',2150,rot=-2520); k(30.05,'high',2150,rot=-2520); v(28.95,'chg',690,rot=-4320); v(30.05,'chg',690,rot=-4320)
k(30.15,'run',2140,rot=-2520); k(30.46,'crouch',1880,rot=-2520,run=True); k(30.74,'aover',1600,700,rot=-2520,e='out')
v(30.15,'run',700,rot=-4320); v(30.46,'crouch',960,rot=-4320,run=True); v(30.74,'aover',1240,700,rot=-4320,e='out')
k(30.86,'ahit',1530,700,rot=-2520,e='hit'); v(30.86,'ahit',1310,700,rot=-4320,e='hit'); FIN=30.86
k(30.96,'afol',1500,700,rot=-2520); v(30.96,'afol',1340,700,rot=-4320)
k(31.24,'slide',1120,None,rot=-2520,e='lin'); k(31.7,'slide',1010,rot=-2520,e='out'); v(31.24,'slide',1720,None,rot=-4320,e='lin'); v(31.7,'slide',1830,rot=-4320,e='out')
k(32.5,'back',1000,rot=-2520); v(32.5,'back',1840,rot=-4320); k(33.05,'back',1000,rot=-2520); v(33.12,'back',1840,rot=-4320); k(33.42,'kneel',996,rot=-2520,e='in'); v(33.50,'kneel',1844,rot=-4320,e='in'); k(33.75,'kneel',996,rot=-2520); v(33.80,'kneel',1844,rot=-4320); k(34.6,'low',960,rot=-2520); v(34.6,'low',1880,rot=-4320)
for M_ in(V,K_): M_.K.sort(key=lambda q:q['t'])
# ---------------- time: frozen on the big hits, slow on the big moments
STOP=[(.30,.09),(2.52,.07),(2.92,.07),(3.96,.04),(4.28,.04),(4.62,.05),(4.96,.10),(8.52,.09),(8.80,.10),(9.44,.05),(9.70,.05),(9.98,.05),(10.26,.06),(10.98,.13),(11.27,.09),(13.41,.05),(13.75,.05),(14.09,.05),(14.72,.11),(17.66,.07),(19.36,.10),(20.40,.08),(20.98,.05),(21.18,.05),(21.38,.05),(21.58,.07),(25.86,.09),(27.62,.12),(30.86,.10)]
SLOW=[(.05,.26,.60),(6.98,7.26,.34),(10.70,10.95,.50),(11.05,11.22,.62),(14.52,14.68,.6),(17.5,17.62,.6),(26.35,27.22,.55),(27.40,27.58,.55),(28.95,29.30,.45),(29.45,30.0,.62),(30.60,30.82,.42)]
_dt=1/600.; _tau=[0.]; _st=dict(); TEND=33.98
_cur=0.; _stops=sorted(STOP); _i=0; _hold=0.
while _cur<TEND:
    if _hold>0: _hold-=_dt; _cur+=_dt*.04
    else:
        r_=1.
        for a_,b_,q_ in SLOW:
            w_=smooth(a_-.05,a_+.02,_cur)*(1-smooth(b_-.02,b_+.05,_cur)); r_=min(r_,lerp(1,q_,w_))
        n_=_cur+_dt*r_
        if _i<len(_stops) and n_>=_stops[_i][0]: _hold=_stops[_i][1]; _i+=1
        _cur=n_
    _tau.append(_cur)
_tau=np.array(_tau); _tv=np.arange(len(_tau))*_dt; TOT=float(int(_tv[-1]*60)/60.); tau=lambda t:float(np.interp(t,_tv,_tau)); vt=lambda s:float(np.interp(s,_tau,_tv))
A,B=V,K_
