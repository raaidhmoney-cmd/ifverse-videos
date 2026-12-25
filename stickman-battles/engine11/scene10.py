# PIRATE (the sea)  vs  PHARAOH (the desert)
from anim10 import *
PO.update(cast=gp(270,-6,80,-104,(40,60),62,oh=(190,-120)), castup=gp(280,-12,70,-100,(44,60),62,oh=(110,-210),bd=-8), hookpull=gp(222,-20,140,-110,(60,-50),-60,oh=(104,-40)), surf=gp(206,-6,110,-120,(-90,-60),-150,oh=(150,-40)),
 aim=gp(262,4,90,-100,(-40,60),130,oh=(200,-70)), aimk=gp(262,-10,90,-110,(-40,60),130,oh=(150,-140)), order=gp(276,-8,80,-100,(150,-150),-50,oh=(-50,60)), blind=gp(248,-10,86,-96,(60,70),40,bd=16,hd=20,oh=(46,-86)), touch=gp(290,2,40,-46,(50,100),70,bd=6,hd=-6,oh=(6,-150)), show=gp(290,-6,46,-50,(-40,80),130,oh=(120,-130)), pd=ps(280,14,(50,200),(-60,214),(60,60),60,oh=(70,40)))
PR=Man('PIRATE',0,None,(0,-30),1.0); PH=Man('PHARAOH',0,None,(0,-120),1.08); p,h=PR.k,PH.k
SH=(-150,560)      # where the hand of sand holds him
# 1 --- in the fist of the desert; he blows it up and kicks the king in the face
p(0,'arch',-150,560,f=1); p(.16,'tuck',-150,566); p(.32,'arch',-150,560); p(.48,'tuck',-150,566); p(.60,'arch',-150,570); p(.68,'leap',-120,600,e='hit'); p(.84,'dkickw',90,590); p(.95,'dkick',250,560,e='in'); p(1.03,'dkick',262,560); p(1.24,'tuck',60,640,rot=-230,ap=50); p(1.46,'skid',-120,None,rot=-360,ap=10); p(1.62,'low',-160,rot=-360,e='out')
h(0,'cast',440,f=-1); h(.30,'cast',440); h(.60,'cast',438); h(.80,'hurt',442); h(.95,'box',440); h(1.0,'hsnap',456,e='hit'); h(1.06,'hsnap',470); h(1.18,'fly',560,340,rot=-20); h(1.50,'skidb',980,None,rot=0,ap=60); h(1.72,'low',1040,e='out')
# 2 --- steel against bronze
p(1.74,'run',-150,rot=-360); p(2.0,'upw',230,rot=-360,run=True); p(2.10,'uph',300,rot=-360,e='hit'); p(2.16,'uph',304,rot=-360)
h(1.80,'run',1020); h(2.0,'dnw',700,run=True); h(2.10,'dnh',640,e='hit'); h(2.16,'dnh',638)
p(2.26,'over',300,rot=-360); p(2.34,'dnh',330,rot=-360,e='hit'); p(2.40,'dnh',332,rot=-360); h(2.27,'blk',660); h(2.34,'blk',668,e='hit'); h(2.40,'blk',676)
h(2.50,'thw',690); h(2.58,'thh',600,e='hit'); h(2.66,'thh',598); p(2.50,'guard',326,rot=-360); p(2.58,'lean',300,rot=-360,e='hit'); p(2.66,'lean',296,rot=-360)
h(2.76,'stomp',610); h(2.86,'sweep',560,e='hit'); h(2.96,'sweep',556); p(2.74,'crouch',300,rot=-360); p(2.86,'tuck',330,430,rot=-360,e='out'); p(2.98,'aover',370,520,rot=-360); p(3.10,'ahit',400,470,rot=-360,e='hit'); p(3.16,'ahit',402,466,rot=-360)
h(3.04,'blkh',600); h(3.10,'blkh',604,e='hit'); h(3.18,'blkh',606); p(3.28,'low',360,None,rot=-360)
h(3.28,'hbw',600); h(3.36,'hb',560,e='hit'); h(3.44,'hb',558); p(3.36,'box',372,rot=-360); p(3.40,'hsnap',350,rot=-360,e='hit'); p(3.48,'hsnap',340,rot=-360)
h(3.56,'kw',560,300); h(3.66,'kick',540,310,e='hit'); h(3.74,'kick',540,310); h(3.92,'guard',560,None); p(3.66,'hurt',336,rot=-360); p(3.70,'ahurt',300,330,rot=-360,e='hit'); p(3.86,'fly',60,360,rot=-380); p(4.10,'skidb',-330,None,rot=-360,ap=40); p(4.24,'low',-360,rot=-360,e='out')
# 3 --- sand in the eye, a storm, and down from the sky
h(4.14,'roll',556); h(4.24,'sweep',540); h(4.36,'cast',520,e='hit'); h(4.8,'cast',520)
p(4.44,'low',-356,rot=-360); p(4.50,'blind',-370,rot=-360,e='hit'); p(4.86,'blind',-376,rot=-360)
h(4.92,'castup',516,e='out'); h(5.5,'castup',510)
TOR=(4.86,6.05)
for i in range(1,12): u=i/11; p(4.90+.72*u,('ahurt','arch','fly','tuck')[i%4],-376+210*math.sin(u*15)*(1-.3*u),300+640*u**1.2,rot=-360-1440*u,e='lin')
h(5.56,'crouch',500); h(5.64,'leap',360,420,e='out'); h(5.86,'gsm0',-60,1080,e='out'); h(5.96,'gsm0',-120,1110); h(6.06,'smash',-190,1060,e='hit'); h(6.14,'smash',-196,1040)
p(5.80,'arch',-300,990,rot=-1800); p(6.02,'arch',-320,960,rot=-1800); p(6.06,'arch',-320,956,rot=-1800); p(6.10,'ahurt',-326,930,rot=-1790,e='hit'); p(6.28,'fly',-340,70,rot=-1836,e='in'); p(6.36,'lay',-340,40,rot=-1890,e='lin'); p(6.52,'lay',-340,54,rot=-1890,ap=30); p(6.70,'lay',-340,40,rot=-1890)
h(6.50,'stomp0',160,560); h(6.70,'crouch',260,None); h(6.90,'low',280,f=-1)
# 4 --- the sea answers: he rides it
GEY=6.92
p(6.92,'crouch',-360,None,rot=-1800,e='lin'); p(7.02,'roar',-370,rot=-1800,e='hit'); p(7.30,'roar',-372,rot=-1800); p(7.42,'leap',-520,380,rot=-1800,e='out'); p(7.56,'surf',-560,420+0,rot=-1800); p(7.86,'surf',-250,470,rot=-1812); p(8.10,'surf',150,430,rot=-1794); p(8.18,'roundw',250,430,rot=-1800); p(8.26,'round_',330,400,rot=-1800,e='hit'); p(8.34,'round_',336,398,rot=-1800); p(8.50,'box',360,None,rot=-1800)
WAV=(7.25,8.75)
h(7.10,'low',300); h(7.40,'guard',330); h(7.86,'brace',400); h(8.14,'brace',470); h(8.26,'box',500); h(8.31,'hsnap',520,e='hit'); h(8.38,'hsnap',536); h(8.54,'box',560)
# the hook: caught, pulled in, and beaten in the face
p(8.62,'jab',372,rot=-1800,e='hit'); p(8.70,'jab',374,rot=-1800); p(8.80,'hookpull',360,rot=-1800,e='in'); p(8.90,'hbw',356,rot=-1800); p(8.98,'headb',380,rot=-1800,e='hit'); p(9.05,'headb',382,rot=-1800)
h(8.62,'box',566); h(8.70,'dbl',560); h(8.80,'dbl',500,e='in'); h(8.98,'box',520); h(9.03,'hsnap',540,e='hit'); h(9.10,'hsnap',552)
def hitP(t,wind,hit,x,re,gx,ry=None): p(t-.08,wind,x-30,rot=-1800); p(t,hit,x,300 if hit=='upp' else None,rot=-1800,e='hit'); p(t+.05,hit,x+10,300 if hit=='upp' else None,rot=-1800); h(t-.03,'box',gx-4); h(t,'box',gx,e='lin'); h(t+.042,re,gx+18,ry,e='hit'); h(t+.08,re,gx+26,ry)
hitP(9.22,'hookw','cross',400,'hsnap2',566); hitP(9.40,'bodyw','body',420,'dbl',590); hitP(9.58,'hookw','hook',450,'hsnap',610); hitP(9.80,'uppw','upp',470,'hsnap',630)
h(9.96,'ahurt',700,430,rot=-20); p(9.98,'grabc',540,None,rot=-1800); p(10.06,'swgo',560,rot=-1800); h(10.10,'arch',700,640,rot=-80); h(10.26,'fly',500,120,rot=-150,e='in'); p(10.24,'swgb',560,rot=-1800,e='hit'); p(10.34,'swgb',560,rot=-1800); h(10.32,'lay',420,40,rot=-90,e='lin'); h(10.46,'lay',400,52,rot=-90,ap=40); h(10.62,'lay',390,40,rot=-90)
# 5 --- all cannons
h(10.80,'roll',560,e='in',rot=-180); h(11.0,'tuck',900,140,rot=-420,e='lin'); h(11.22,'skid',1120,None,rot=-720); h(11.36,'low',1140,rot=-720,e='out')
p(10.56,'low',540,rot=-1800); p(10.80,'back',380,rot=-1800); p(11.02,'order',300,rot=-1800,e='out'); p(11.36,'order',296,rot=-1800); p(11.46,'order',296,rot=-1800)
SHIP=(10.86,13.0); SHOT=[11.44,11.66,11.90,12.16]; BALL=[]          # when each cannon fires
h(11.50,'upw',1130,rot=-720); h(11.60,'uph',1110,rot=-720,e='hit'); h(11.68,'uph',1108,rot=-720); h(11.76,'leap',1090,380,rot=-720,e='out'); h(11.86,'tuck',1060,470,rot=-1000); h(11.98,'dnw',1030,None,rot=-1080); h(12.06,'dnh',1010,rot=-1080,e='hit'); h(12.14,'dnh',1008,rot=-1080); h(12.28,'stand',1010,rot=-1080); h(12.34,'fly',1040,330,rot=-1080,e='hit'); h(12.40,'fly',1090,330,rot=-1086); h(12.74,'fly',2060,470,rot=-1100,e='lin'); h(12.86,'arch',2110,450,rot=-1110); h(13.10,'lay',2060,60,rot=-1170,e='in'); h(13.36,'lay',2060,44,rot=-1170)
PYR=12.74; PX=2330
p(12.2,'order',300,rot=-1800); p(12.66,'laugh',300,rot=-1800); p(12.90,'laugh',300,rot=-1800)
# 6 --- the tomb
p(13.0,'run',320,rot=-1800); p(13.72,'high',1330,rot=-1800,run=True); p(13.86,'over',1400,rot=-1800); TMB=(13.92,15.44); p(13.98,'back',1420,rot=-1800); p(15.36,'back',1420,rot=-1800)
h(13.50,'kneel',2020,rot=-1080,e='out'); h(13.70,'cast',2010,rot=-1080); h(13.90,'cast',2006,rot=-1080,e='hit'); h(14.05,'cast',2000,rot=-1080); h(14.12,'run',1980,rot=-1080); h(14.38,'hookw',1690,rot=-1080,run=True)
for i,(t_,a_) in enumerate(((14.46,'cross'),(14.62,'jab'),(14.78,'hook'))): h(t_-.06,'hookw',1690,rot=-1080); h(t_,a_,1664,rot=-1080,e='hit'); h(t_+.04,a_,1662,rot=-1080)
h(14.92,'thw',1790,rot=-1080); h(15.02,'thh',1740,rot=-1080,e='hit'); h(15.12,'thh',1738,rot=-1080); h(15.28,'stand',1770,rot=-1080); h(15.44,'stand',1772,rot=-1080); h(15.52,'hsnap',1800,rot=-1080,e='hit'); h(15.60,'fly',1850,330,rot=-1090); h(15.82,'skidb',2080,None,rot=-1080,ap=40)
p(15.44,'kick',1430,300,rot=-1800,e='hit'); p(15.52,'kick',1440,300,rot=-1800); p(15.64,'chg',1480,None,rot=-1800); p(15.82,'adash',1800,300,rot=-1800,e='in'); p(15.92,'ahit',1900,300,rot=-1800,e='hit'); p(16.0,'ahit',1906,296,rot=-1800); h(15.92,'blk',2070,rot=-1080,e='hit'); h(16.0,'blk',2090,rot=-1080)
# 7 --- up the stones, into the sky
STN=[(1960,900,16.16),(1700,560,16.22),(2250,700,16.26),(1450,330,16.30)]
h(16.08,'gsm0',2120,360,rot=-1080); h(16.16,'gsm',2110,None,rot=-1080,e='in'); h(16.26,'gsm',2110,rot=-1080); p(16.10,'low',1930,None,rot=-1800); p(16.16,'dbl',1950,None,rot=-1800); p(16.22,'ahurt',1950,420,rot=-1800,e='lin'); p(16.42,'ahurt',1960,1160,rot=-1900,e='out'); p(16.62,'arch',1950,1240,rot=-2100); p(16.80,'box',1930,1230,rot=-2160)
h(16.34,'leap',2240,700+PO['leap']['h'],rot=-1080,e='out'); h(16.46,'crouch',2250,700+PO['crouch']['h']*1.08,rot=-1080); h(16.56,'leap',2190,1050,rot=-1080,e='out'); h(16.74,'hookw',2120,1210,rot=-1080); h(16.84,'cross',2080,1230,rot=-1080,e='hit')
AIR=[(16.84,'H','cross','hsnap'),(17.0,'P','jab','hsnap2'),(17.14,'H','elb','hsnap'),(17.28,'P','kneeh','hsnap'),(17.42,'H','hook','hsnap2'),(17.56,'P','cross','hsnap')]
for i,(t_,w_,a_,re) in enumerate(AIR):
    y_=1235-6*i; X=2010
    if w_=='H': h(t_-.05,'hookw',X+120,y_,rot=-1080); h(t_,a_,X+96,y_,rot=-1080,e='hit'); h(t_+.04,a_,X+92,y_,rot=-1080); p(t_,'box',X-96,y_,rot=-2160,e='lin'); p(t_+.04,re,X-112,y_,rot=-2160,e='hit')
    else: p(t_-.05,'hookw',X-120,y_,rot=-2160); p(t_,a_,X-96,y_,rot=-2160,e='hit'); p(t_+.04,a_,X-92,y_,rot=-2160); h(t_,'box',X+96,y_,rot=-1080,e='lin'); h(t_+.04,re,X+112,y_,rot=-1080,e='hit')
# he hooks him and rides him down through the stone
p(17.72,'hookpull',1950,1260,rot=-2160); h(17.72,'dbl',2060,1250,rot=-1080); p(17.86,'pd',1980,1330,rot=-2160); h(17.86,'arch',1990,1300,rot=-1200); PD0,PD1=17.92,18.20
p(PD0,'pd',1968,1330,rot=-2160); h(PD0,'lay',1960,1290,rot=-1260,e='lin'); p(PD1,'pd',1962,250,rot=-2160,e='in'); h(PD1,'lay',1960,150,rot=-1260,e='in'); h(PD1+.06,'lay',1960,60,rot=-1300,e='lin'); h(18.40,'lay',1990,70,rot=-1350,ap=30); h(18.56,'lay',2000,40,rot=-1350)
p(18.30,'crouch',1960,300,rot=-2160); p(18.50,'tuck',1740,420,rot=-1980,ap=60); p(18.74,'skid',1500,None,rot=-1800); p(18.90,'low',1450,rot=-1800,e='out')
# 9 --- Anubis and the Kraken
h(18.96,'kneel',2080,rot=-1440,e='out'); h(19.16,'castup',2080,rot=-1440,e='hit'); h(19.60,'castup',2080,rot=-1440); h(19.86,'low',2060,rot=-1440)
p(19.40,'low',1446,rot=-1800); p(19.56,'roar',1440,rot=-1800,e='hit'); p(19.90,'roar',1440,rot=-1800); ANU=19.14; KRA=19.54; PAN=(19.96,20.36)
p(20.10,'run',1440,rot=-1800); h(20.10,'run',2060,rot=-1440); p(20.44,'over',1590,rot=-1800,run=True); h(20.44,'dnw',1970,rot=-1440,run=True); CL1=20.52; p(CL1,'dnh',1622,rot=-1800,e='hit'); h(CL1,'dnh',1936,rot=-1440,e='hit'); p(20.62,'dnh',1620,rot=-1800); h(20.62,'dnh',1938,rot=-1440)
# a tentacle takes the king by the feet
def rag(M_,t0,t1,a0,a1,px,py,R,m=8,pw=1.35):
    for i in range(1,m+1): u=i/m; w=u**pw; a=math.radians(lerp(a0,a1,w)); M_.k(lerp(t0,t1,u),'hold',px+math.cos(a)*R,max(56,py+math.sin(a)*R),rot=-(lerp(a0,a1,w)-90)*1.-1440,e='lin',f=-1)
RX,RY=1960,330; h(20.74,'hurt',1900,rot=-1440); h(20.84,'hold',1940,560,rot=-1440-60,e='lin'); rag(PH,20.86,21.10,110,-42,RX,RY,430); h(21.18,'hold',PH.K[-1]['x']*1.08,56,rot=PH.K[-1]['rot'],e='lin'); rag(PH,21.18,21.46,-42,222,RX,RY,430); h(21.54,'hold',PH.K[-1]['x']*1.08,56,rot=PH.K[-1]['rot'],e='lin'); rag(PH,21.54,21.80,222,60,RX,RY,430); TS=[21.10,21.46]
_r=PH.K[-1]['rot']; h(21.98,'tuck',2500,700,rot=_r+200,e='lin'); h(22.20,'skid',2760,None,rot=-1440,f=-1); h(22.36,'low',2780,rot=-1440,e='out')
# the fist of Anubis takes the pirate
GRB=21.0; p(20.74,'guard',1650,rot=-1800); p(20.96,'low',1640,rot=-1800); p(21.0,'ahurt',1640,330,rot=-1800,e='hit'); p(21.30,'arch',1700,900,rot=-1800,e='out'); p(21.44,'tuck',1710,920,rot=-1800); p(21.58,'arch',1700,915,rot=-1800); THR=21.66; p(THR,'arch',1690,900,rot=-1800); p(21.90,'tuck',1300,560,rot=-2300,e='in'); p(22.06,'skid',1040,None,rot=-2520); p(22.20,'low',1010,rot=-2520,e='out')
ADN=(22.20,22.80)       # the Kraken pulls Anubis down
p(22.34,'order',1010,rot=-2520,e='hit'); p(22.62,'order',1010,rot=-2520); p(22.74,'run',1020,rot=-2520); 
h(22.70,'low',2780,rot=-1440); h(22.80,'run',2770,rot=-1440)
# 10 --- steel, again and again, across the whole ground
p(23.10,'upw',1660,rot=-2520,run=True); h(23.10,'dnw',2040,rot=-1440,run=True)
FAST=[(23.18,'uph','dnh',1850),(23.32,'dnh','blk',1960),(23.46,'dnh','uph',2060),(23.60,'thh','blk',2180),(23.74,'uph','dnh',2100),(23.88,'dnh','blkh',2000)]
WD={'uph':'upw','dnh':'dnw','thh':'thw','blk':'guard','blkh':'guard'}
for t_,a_,b_,cx_ in FAST: p(t_-.055,WD[a_],cx_-190,rot=-2520); p(t_,a_,cx_-172,rot=-2520,e='hit'); h(t_-.055,WD[b_],cx_+190,rot=-1440); h(t_,b_,cx_+168,rot=-1440,e='hit')
LCK=(24.02,24.86); p(24.02,'lock',1862,rot=-2520,e='hit'); h(24.02,'lock',2146,rot=-1440,e='hit'); p(24.46,'lock',1880,rot=-2520); h(24.46,'lock',2160,rot=-1440); p(24.86,'lock',1866,rot=-2520); h(24.86,'lock',2142,rot=-1440)
PST=24.98; p(PST-.05,'aim',1866,rot=-2520); p(PST,'aim',1866,rot=-2520); p(PST+.05,'aimk',1840,rot=-2520,e='hit'); h(PST,'lock',2142,rot=-1440); h(PST+.05,'dbl',2180,rot=-1440,e='hit'); h(PST+.16,'fly',2320,330,rot=-1440); h(25.36,'skidb',2700,None,rot=-1440,ap=40); h(25.52,'low',2740,rot=-1440,e='out'); p(25.30,'low',1700,rot=-2520); 
# 11 --- the sun of Egypt against one cut
SUN=(25.60,26.62); h(25.72,'castup',2740,rot=-1440,e='hit'); h(26.16,'castup',2740,rot=-1440); p(25.7,'iai',1690,rot=-2520); p(26.16,'iai',1686,rot=-2520)
h(26.26,'run',2720,rot=-1440); h(26.54,'thw',2300,rot=-1440,run=True); FIN=26.64; h(26.64,'thh',2120,rot=-1440,e='hit'); h(27.0,'thh',1980,rot=-1440,e='out'); p(26.26,'run',1700,rot=-2520); p(26.54,'iai',2060,rot=-2520,run=True); p(26.62,'iaih',2180,250,rot=-2520,e='in'); p(26.68,'iaih',2420,240,rot=-2520,e='lin'); p(26.84,'slide',2720,None,rot=-2520,e='lin'); p(27.2,'slide',2800,rot=-2520,e='out')
h(27.34,'stand',1960,rot=-1440); h(27.54,'laugh',1960,rot=-1440); h(28.12,'laugh',1960,rot=-1440); h(28.86,'laugh',1960,rot=-1440); h(29.0,'touch',1960,rot=-1440,e='out'); h(29.70,'touch',1960,rot=-1440); h(29.86,'kneel',1955,rot=-1440,e='in'); h(31,'kneel',1955,rot=-1440)
p(27.8,'slide',2800,rot=-2520); p(28.1,'stand',2790,rot=-2520,f=-1); p(28.26,'show',2790,rot=-2520,e='out'); p(29.0,'show',2790,rot=-2520); p(31,'show',2790,rot=-2520)
CRM=29.55      # the king turns to sand
for M_ in(PR,PH): M_.K.sort(key=lambda q:q['t'])
def hcen(M_,s): q=M_.at(s); a,b=q[J['neck']],q[J['head']]; L=math.hypot(b[0]-a[0],b[1]-a[1]) or 1; k=64*M_.sc; return (float(a[0]+(b[0]-a[0])/L*k),float(a[1]+(b[1]-a[1])/L*k))
HA=('haL','haR'); FT=('ftL','ftR'); KN=('knL','knR'); EL=('elL','elR')
def striker(M_,s,kinds): q=M_.at(s); f=M_.st(s)['f']; b=max(kinds,key=lambda k:f*q[J[k],0]); return b,(float(q[J[b],0]),float(q[J[b],1]))
def align(A_,B_,t,kinds,head=True,gap=None,lo=.10,hi=.06):
    gap=gap if gap is not None else (62*B_.sc+20 if head else 48*B_.sc)
    for _ in range(3):
        b,q=striker(A_,t,kinds); f=A_.st(t)['f']; c=hcen(B_,t) if head else tuple(map(float,B_.at(t)[J['chest'],:2])); dx,dy=c[0]-f*gap-q[0],c[1]-q[1]
        for k in A_.K:
            if t-lo<=k['t']<=t+hi:
                k['x']+=dx/A_.sc
                if k['y'] is not None and k['n'] not in('upp','uppw') and not 16.7<t<17.7: k['y']-=dy/A_.sc
                elif b[:2]=='ha' and abs(k['t']-t)<hi and k['t']>=t-1e-6: P_=dict(k['P']); n_='g' if b=='haR' else 'oh'; P_[n_]=(P_[n_][0],P_[n_][1]+dy/A_.sc); k['P']=P_
for t_,k_,h_ in((.95,FT,1),(8.26,FT,1),(9.22,HA,1),(9.40,HA,0),(9.58,HA,1),(9.80,HA,1)): align(PR,PH,t_,k_,h_)
align(PH,PR,3.66,FT,0); align(PH,PR,6.06,HA,0)
for t_,w_,a_,re in AIR: align(*((PH,PR) if w_=='H' else (PR,PH)),t_,HA if a_ not in('elb','kneeh') else EL if a_=='elb' else KN,1,lo=.055,hi=.05)
STOP=[(.62,.07),(.95,.13),(2.10,.06),(2.34,.05),(3.10,.06),(3.36,.09),(3.66,.09),(4.50,.04),(6.06,.12),(6.28,.10),(7.02,.05),(8.26,.11),(8.62,.04),(8.98,.09),(9.22,.07),(9.40,.07),(9.58,.07),(9.80,.12),(10.26,.10),(11.60,.05),(12.06,.05),(12.34,.11),(12.76,.09),(13.92,.07),(14.46,.05),(14.62,.05),(14.78,.06),(15.02,.09),(15.44,.10),(15.92,.07),(16.16,.08)]+[(q[0],.05) for q in AIR]+[(18.20,.12),(20.52,.10),(21.0,.05),(21.10,.09),(21.46,.10),(22.72,.10)]+[(q[0],.035) for q in FAST]+[(24.02,.07),(24.98,.12),(26.64,.13)]
SLOW=[(.80,.92,.45),(5.98,6.05,.5),(8.14,8.24,.5),(9.70,9.78,.55),(12.24,12.32,.45),(15.30,15.42,.6),(17.74,17.92,.45),(19.96,20.34,.5),(26.54,26.62,.4)]
TEND=30.5
_dt=1/600.; _tau=[0.]; _cur=0.; _stops=sorted(STOP); _i=0; _hold=0.
while _cur<TEND:
    if _hold>0: _hold-=_dt; _cur+=_dt*.04
    else:
        r_=1.
        for a_,b_,q_ in SLOW: w_=smooth(a_-.05,a_+.02,_cur)*(1-smooth(b_-.02,b_+.05,_cur)); r_=min(r_,lerp(1,q_,w_))
        n_t=_cur+_dt*r_
        if _i<len(_stops) and n_t>=_stops[_i][0]: _hold=_stops[_i][1]; _i+=1
        _cur=n_t
    _tau.append(_cur)
_tau=np.array(_tau); _tv=np.arange(len(_tau))*_dt; TOT=float(int(_tv[-1]*60)/60.); tau=lambda t:float(np.interp(t,_tv,_tau)); vt=lambda s:float(np.interp(s,_tau,_tv))
