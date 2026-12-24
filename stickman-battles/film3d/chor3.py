# fight choreography: planted feet with real steps, smooth body curves, every blow has wind-up, contact, follow-through
import math, numpy as np
from scipy.interpolate import PchipInterpolator
CHN=['x','h','le','nx','ny','fx','fy','sw','hd','pw','yaw','roll']
class F:
    def __init__(s,kind,side,**k0):
        s.kind,s.s=kind,side; s.K={c:{} for c in CHN}; s.ft={'N':[],'F':[]}; s.x0=k0['x']; base=dict(h=230,le=.1,nx=60,ny=-10,fx=-20,fy=-40,sw=60,hd=.05,pw=.3,yaw=0,roll=0); base.update({k:v for k,v in k0.items() if k in CHN}); s.key(0,**base); s.p0={'N':k0.get('N',s.x0+side*60),'F':k0.get('F',s.x0-side*70)}; s.contacts=[]
    def key(s,t,**k):
        for c,v in k.items(): s.K[c][t]=v
        return s
    def step(s,foot,t0,t1,x,lift=34,z=0): s.ft[foot].append((t0,t1,x,lift,z)); return s
    def run(s,t0,t1,x1,n,first='N',lift=70):
        x0=s.at(t0)[0] if False else s.xa(t0); T=(t1-t0)/n; f=first
        for i in range(n): a=t0+i*T-T*.35; s.step(f,max(t0,a),t0+(i+1)*T,x0+(x1-x0)*(i+1)/n+s.s*62,lift); f='F' if f=='N' else 'N'
        return s
    def xa(s,t): ks=sorted(s.K['x']); return float(np.interp(t,ks,[s.K['x'][k] for k in ks]))
    def ch(s,c,t):
        d=s.K[c]; ks=sorted(d)
        if len(ks)==1 or t<=ks[0]: return d[ks[0]]
        if t>=ks[-1]: return d[ks[-1]]
        if len(ks)==2: u=(t-ks[0])/(ks[1]-ks[0]); u=u*u*(3-2*u); return d[ks[0]]*(1-u)+d[ks[1]]*u
        key=(c,len(ks)); 
        if not hasattr(s,'_c'): s._c={}
        if key not in s._c: s._c[key]=PchipInterpolator(ks,[d[k] for k in ks])
        return float(s._c[key](t))
    def foot(s,f,t):
        x,z=s.p0[f],0.
        for a,b,x1,l,z1 in sorted(s.ft[f]):
            if t>=b: x,z=x1,z1
            elif t>a: u=(t-a)/(b-a); e=u*u*(3-2*u); return x+(x1-x)*e, z+(z1-z)*e+l*math.sin(math.pi*u)**.8
            else: break
        return x,z
    def at(s,t):
        v={c:s.ch(c,t) for c in CHN}; (nx,nz),(fx,fz)=s.foot('N',t),s.foot('F',t); s.yaw,s.roll=v['yaw'],v['roll']
        return [v['x'],v['h'],v['le'],v['nx'],v['ny'],v['fx'],v['fy'],nx,nz,fx,fz,math.radians(v['sw']),v['hd'],v['pw']]
    def lands(s): return sorted((b,f,x) for f in 'NF' for a,b,x,l,z in s.ft[f] if z==0)
FIGHTS={}
# ================================================================= 1. hammer against shield
def V1():
    H=F('hammer',1,x=380,h=214,le=.34,nx=-16,ny=44,sw=128,hd=.0,N=430,F=300); S=F('shield',-1,x=1080,h=214,le=.12,nx=62,ny=-10,fx=-40,fy=-10,sw=64,N=1010,F=1160)
    H.key(4,x=470,h=226,le=.30,nx=-22,ny=60,sw=134).key(8,x=575,h=224,le=.02,nx=-4,ny=118,sw=126,hd=.1).key(10,x=612,h=238,le=-.10,nx=6,ny=132,sw=118).key(12,x=640,h=184,le=.48,nx=112,ny=42,sw=6,hd=.12,pw=1.)
    H.key(14,x=644,h=182,le=.46,nx=112,ny=46,sw=8).key(18,x=628,h=212,le=.06,nx=66,ny=92,sw=62,pw=.4).key(22,x=618,h=214,le=.10,nx=74,ny=50,sw=24,yaw=0).key(24,yaw=.5,h=204,le=.22,nx=104,ny=26,sw=4).key(27,yaw=3.6).key(30,x=700,h=192,le=.34,nx=122,ny=22,sw=-2,yaw=2*math.pi,pw=1.).key(32,x=706,yaw=2*math.pi,nx=120,ny=22,sw=0)
    H.key(36,x=720,h=196,le=.20,nx=40,ny=70,sw=80,pw=.4).key(39,x=745,h=300,le=-.18,nx=-6,ny=136,sw=124).key(42,x=796,h=360,le=-.10,nx=0,ny=140,sw=128).key(45,x=846,h=250,le=.50,nx=96,ny=60,sw=30,pw=1.).key(47,x=856,h=150,le=.86,nx=96,ny=-70,sw=-34,hd=-.2,pw=1.).key(53,x=858,h=158,le=.80,nx=94,ny=-66,sw=-32,hd=.3,pw=.4)
    H.key(56,x=852,h=176,le=.50,nx=80,ny=-60,sw=-44,hd=.1).key(58,x=836,h=206,le=-.10,nx=40,ny=-60,sw=-70,hd=-.6).key(61,x=790,h=216,le=-.40,nx=20,ny=-50,sw=-96,hd=-.6).key(65,x=752,h=204,le=-.12,nx=36,ny=-60,sw=-86,hd=-.1).key(69,x=742,h=200,le=.10,nx=44,ny=-50,sw=-70,hd=.1).key(71,x=730,h=232,le=-.46,nx=20,ny=60,sw=40,hd=-.8,pw=1.).key(76,x=600,h=300,le=-1.05,nx=30,ny=110,sw=120,hd=-.5).key(83,x=470,h=70,le=-1.38,nx=-10,ny=90,sw=150,hd=-.1).key(86,x=430,h=30,le=-1.50,nx=-20,ny=60,sw=165,hd=.3,pw=.3).key(94,x=380,h=26,le=-1.44,nx=-30,ny=20,sw=176,hd=.5)
    H.run(0,10,612,3,'F'); H.step('N',10,12,706,20); H.step('F',14,18,540,14); H.step('N',22,26,690,24).step('F',25,30,610,30); H.step('N',37,46,936,250); H.step('F',37,47,766,200); H.step('F',57,61,690,26).step('N',60,65,808,26).step('N',71,84,560,190).step('F',71,86,500,150).step('N',86,94,505,8).step('F',86,94,452,8)
    S.key(6,x=1082,h=206,le=.16,nx=70,ny=20,sw=70).key(11,x=1080,h=196,le=.12,nx=66,ny=44,sw=74,pw=.6).key(12,x=1084,h=184,le=.02,nx=58,ny=36,sw=76,pw=1.).key(15,x=1112,h=166,le=-.12,nx=52,ny=30,sw=80).key(20,x=1122,h=196,le=.06,nx=64,ny=8,sw=70,pw=.3).key(27,x=1124,h=192,le=.14,nx=66,ny=6,sw=66).key(30,x=1132,h=186,le=.0,nx=54,ny=4,sw=70,pw=1.).key(33,x=1180,h=196,le=-.26,nx=-16,ny=40,sw=96,hd=-.2).key(38,x=1196,h=206,le=-.06,nx=30,ny=10,sw=84,hd=.1)
    S.key(41,x=1204,h=172,le=.12,nx=50,ny=-10,sw=90).key(44,x=1300,h=226,le=-.18,nx=40,ny=10,sw=100).key(47,x=1400,h=186,le=.10,nx=56,ny=-6,sw=100).key(51,x=1370,h=176,le=.40,nx=60,ny=0,sw=110,pw=.5).key(56,x=1140,h=206,le=.52,nx=124,ny=18,sw=126,pw=1.).key(58,x=1112,h=208,le=.50,nx=128,ny=18,sw=130).key(63,x=1080,h=200,le=.30,nx=60,ny=0,fx=-60,fy=-30,sw=200).key(68,x=1050,h=176,le=.36,nx=30,ny=-20,fx=-90,fy=-60,sw=226).key(71,x=1004,h=236,le=.10,nx=-24,ny=-66,fx=110,fy=80,sw=60,pw=1.).key(75,x=996,h=250,le=-.10,nx=-34,ny=-70,fx=70,fy=140,sw=104).key(82,x=985,h=240,le=.02,nx=20,ny=-70,fx=10,fy=120,sw=92,pw=.4).key(94,x=985,h=244,le=-.04,nx=36,ny=-60,fx=4,fy=136,sw=90)
    S.step('F',12,16,1196,8).step('N',14,18,1046,8).step('F',30,35,1262,10).step('N',31,36,1110,10).step('F',40,46,1480,70).step('N',41,47,1320,60).step('N',50,55,1060,50).step('F',53,58,1190,40).step('N',60,65,1000,26).step('F',66,71,1086,30)
    return dict(P=[H,S],hits=[(12,'big'),(30,'big'),(47,'ground'),(57,'bash'),(71,'finish'),(85,'fall')],n=94)
# ================================================================= 2. spear against twin blades
def V2():
    A=F('spear',1,x=700,h=214,le=.08,nx=34,ny=-6,sw=6,N=764,F=610); B=F('twin',-1,x=1370,h=190,le=.40,nx=20,ny=-60,fx=-40,fy=-60,sw=-30,N=1310,F=1440); p2=math.pi
    A.key(3,x=690,h=206,le=-.08,nx=-20,ny=0,sw=4).key(6,x=742,h=192,le=.44,nx=112,ny=2,sw=2,pw=1.).key(9,x=720,h=204,le=.02,nx=0,ny=14,sw=0).key(12,x=764,h=192,le=.42,nx=112,ny=20,sw=6,pw=1.).key(15,x=745,h=206,le=.0,nx=0,ny=0,sw=2).key(18,x=800,h=190,le=.44,nx=110,ny=-6,sw=-2,pw=1.).key(20,x=802,h=196,le=.30,nx=86,ny=40,sw=34)
    A.key(25,x=775,h=204,le=-.02,nx=50,ny=30,sw=84,pw=.4).key(30,x=752,h=194,le=-.14,nx=58,ny=34,sw=84,pw=1.).key(33,x=728,h=200,le=-.06,nx=60,ny=10,sw=100).key(36,x=712,h=188,le=-.18,nx=58,ny=20,sw=104,pw=1.).key(40,x=684,h=198,le=-.06,nx=60,ny=60,sw=74).key(43,x=662,h=172,le=-.22,nx=56,ny=70,sw=50,pw=1.)
    A.key(47,x=640,h=176,le=-.04,nx=10,ny=-10,sw=-14,pw=.4).key(51,x=676,h=140,le=.46,nx=96,ny=-70,sw=-10,pw=1.).key(54,x=690,h=150,le=.40,nx=80,ny=-60,sw=-6,hd=-.2,yaw=0).key(58,x=700,h=200,le=.02,nx=50,ny=20,sw=40,yaw=.5,hd=-.4).key(62,x=700,h=216,le=-.12,nx=10,ny=120,sw=112,yaw=p2-.2,hd=0,pw=.6).key(65,x=690,h=222,le=-.10,nx=10,ny=130,sw=112,yaw=p2).key(68,x=700,h=176,le=.52,nx=104,ny=40,sw=8,yaw=p2,pw=1.).key(71,x=690,h=172,le=.50,nx=100,ny=36,sw=6,pw=1.).key(76,x=680,h=214,le=.12,nx=60,ny=30,sw=40,pw=.4).key(81,x=676,h=240,le=-.04,nx=70,ny=20,sw=92).key(88,x=676,h=246,le=-.06,nx=70,ny=10,sw=90,yaw=p2)
    A.step('N',4,6,826,24).step('N',10,12,850,14).step('F',14,17,690,20).step('N',16,18,886,16).step('F',29,32,610,20).step('N',31,35,780,20).step('F',35,39,570,20).step('N',38,42,726,20).step('F',42,46,560,14).step('N',48,51,780,14).step('F',57,63,770,30).step('N',62,68,612,40).step('F',68,74,756,16)
    B.key(4,x=1270,h=200,le=.44).key(6,x=1246,h=196,le=-.36,nx=-20,ny=20,sw=60,hd=.2).key(9,x=1240,h=200,le=.14,nx=20,ny=-20,sw=20).key(12,x=1236,h=108,le=.42,nx=30,ny=-10,fx=-50,fy=-10,sw=10,hd=-.3).key(15,x=1222,h=176,le=.20,nx=40,ny=10,sw=40).key(18,x=1224,h=198,le=-.06,nx=84,ny=10,fx=70,fy=26,sw=70,pw=1.).key(21,x=1200,h=196,le=.24,nx=30,ny=70,sw=110,yaw=0,pw=.5).key(24,yaw=-2.4,x=1160).key(27,yaw=-5.2,x=1120).key(30,x=1086,h=200,le=.24,nx=124,ny=24,fx=70,fy=90,sw=10,yaw=-2*p2,pw=1.).key(33,x=1070,h=200,le=.16,nx=60,ny=-40,fx=40,fy=110,sw=-50).key(36,x=1044,h=194,le=.32,nx=70,ny=-50,fx=128,fy=26,sw=-22,pw=1.).key(40,x=1016,h=212,le=-.06,nx=-10,ny=120,fx=20,fy=120,sw=114).key(43,x=990,h=180,le=.42,nx=112,ny=30,fx=116,fy=44,sw=14,pw=1.)
    B.key(46,x=980,h=190,le=.14,nx=50,ny=-40,fx=20,fy=-40,sw=-20,roll=0).key(49,x=964,h=158,le=.34,nx=20,ny=-70,sw=-50).key(52,x=905,h=340,le=.30,nx=30,ny=90,fx=10,fy=90,sw=70,roll=-.5).key(57,x=720,h=560,le=.62,nx=30,ny=-20,fx=20,fy=-10,sw=10,roll=-3.2).key(61,x=540,h=440,le=.42,nx=20,ny=30,sw=50,roll=-5.4,yaw=-2*p2).key(64,x=412,h=176,le=.40,nx=50,ny=-60,fx=-40,fy=60,sw=-20,roll=-2*p2,yaw=-2.6*p2).key(66,x=400,h=170,le=.20,nx=60,ny=60,fx=50,fy=60,sw=50,yaw=-3*p2)
    B.key(68,x=396,h=160,le=.06,nx=66,ny=96,fx=60,fy=92,sw=66,yaw=-3*p2,pw=1.,hd=0).key(70,x=380,h=128,le=-.02,nx=54,ny=84,fx=50,fy=80,sw=70).key(76,x=250,h=112,le=.10,nx=50,ny=50,fx=44,fy=46,sw=60,hd=.1).key(81,x=190,h=108,le=.36,nx=40,ny=-60,fx=30,fy=-90,sw=-40,hd=.3).key(88,x=178,h=106,le=.46,nx=36,ny=-66,fx=26,fy=-100,sw=-44,hd=.5)
    B.step('F',0,4,1330,60).step('N',2,6,1176,60).step('F',8,12,1330,20).step('N',15,18,1160,24).step('F',20,25,1140,34).step('N',24,30,1012,34).step('F',29,33,1130,24).step('N',33,36,976,24).step('F',36,40,1070,24).step('N',40,43,916,24).step('F',44,48,1040,20).step('N',50,64,480,330).step('F',51,64,350,360).step('N',70,80,262,4).step('F',70,80,120,4)
    return dict(P=[A,B],hits=[(18,'clash'),(30,'clash'),(36,'clash'),(43,'clash'),(51,'sweep'),(64,'land'),(68,'finish'),(79,'skid')],n=88)
# ================================================================= 3. two arrows against an axe
def V3():
    A=F('archer',-1,x=1440,h=212,le=-.06,nx=92,ny=12,fx=-34,fy=12,sw=2,N=1380,F=1520); X=F('axe',1,x=430,h=214,le=.30,nx=-10,ny=20,sw=118,N=490,F=350)
    A.key(3,fx=-38,fy=14,pw=.9).key(5,x=1448,le=-.14,nx=92,ny=18,fx=-80,fy=40,sw=4,pw=.4).key(9,x=1444,le=.02,fx=-60,fy=60,nx=70,ny=-6,sw=-8).key(12,x=1444,le=-.02,fx=30,fy=0,nx=90,ny=4,sw=-6).key(16,x=1442,h=206,le=-.08,nx=94,ny=0,fx=-40,fy=6,sw=-6,pw=.9).key(18,x=1450,le=-.16,fx=-84,fy=34,nx=92,ny=6,sw=-4).key(22,x=1452,fx=-50,fy=50,nx=60,ny=0,sw=0,le=.0).key(25,x=1452,h=196,le=.10,fx=20,fy=-6,nx=80,ny=-10,sw=-10).key(28,x=1462,h=190,le=-.04,nx=80,ny=-6,fx=-30,fy=0,sw=-8,pw=.8)
    A.key(31,x=1510,h=214,le=-.20,nx=56,ny=70,fx=-10,fy=70,sw=80,pw=1.).key(33,x=1526,h=190,le=-.22,nx=52,ny=62,fx=10,fy=60,sw=84,pw=1.).key(37,x=1580,h=150,le=-.50,nx=44,ny=100,fx=-60,fy=30,sw=96,hd=-.4,pw=.8).key(42,x=1648,h=42,le=-.78,nx=30,ny=70,fx=-96,fy=-92,sw=80,hd=.1,pw=.4).key(46,x=1656,h=30,le=-.62,nx=40,ny=10,sw=40,hd=.3).key(56,x=1658,h=30,le=-.56,nx=44,ny=-10,sw=26,hd=.34)
    A.step('F',29,33,1630,30).step('N',31,34,1476,30).step('N',36,42,1540,60).step('F',35,41,1580,50)
    X.key(5,x=520,h=214,le=.30,nx=-10,ny=30,sw=120).key(7,x=560,h=206,le=.10,nx=60,ny=90,sw=80,pw=.8).key(8.5,x=586,h=204,le=.24,nx=104,ny=26,sw=14,pw=1.).key(11,x=630,h=210,le=.30,nx=40,ny=-50,sw=-60,pw=.4).key(15,x=740,h=200,le=.36,nx=-20,ny=-10,sw=170).key(18,x=850,h=120,le=-.40,nx=-10,ny=10,sw=175,hd=.6).key(20,x=930,h=74,le=-1.05,nx=-20,ny=-10,sw=182,hd=.9,pw=.6).key(24,x=1070,h=78,le=-.80,nx=-30,ny=-20,sw=196,hd=.6).key(28,x=1160,h=196,le=.10,nx=-40,ny=40,sw=160,hd=.1).key(30,x=1200,h=300,le=-.10,nx=-10,ny=130,sw=124,pw=.8).key(33,x=1256,h=226,le=.52,nx=112,ny=52,sw=20,pw=1.).key(36,x=1262,h=190,le=.50,nx=108,ny=40,sw=16).key(41,x=1262,h=212,le=.24,nx=84,ny=0,sw=2,pw=.6).key(47,x=1264,h=240,le=.0,nx=40,ny=-10,sw=70).key(56,x=1264,h=246,le=-.04,nx=30,ny=10,sw=104,hd=.0)
    X.run(0,6,560,2,'N').step('N',8,12,740,50).step('F',12,16,800,50).step('N',16,20,1050,26).step('F',16,21,1000,20).step('N',20,25,1200,2).step('F',20,26,1080,2).step('N',27,33,1340,120).step('F',26,34,1170,110)
    return dict(P=[A,X],hits=[(5,'shot'),(8.5,'clash'),(18,'shot'),(21,'slide'),(33,'finish'),(42,'fall')],n=56,arrows=[(5,8.5,(1330,0),(735,0)),(18,23,(1330,0),(560,0))])
# ================================================================= the kings
def K1():
    A=F('fk',1,x=640,h=236,le=.02,nx=70,ny=30,fx=-20,fy=-50,sw=70,N=712,F=560); B=F('ik',-1,x=1330,h=236,le=.02,nx=70,ny=30,fx=-20,fy=-50,sw=60,N=1258,F=1410); p2=math.pi
    A.key(4,x=690,h=230,le=.10,nx=20,ny=80,sw=110).key(7,x=760,h=250,le=-.08,nx=-6,ny=130,sw=126,pw=.6).key(10,x=812,h=198,le=.44,nx=112,ny=60,sw=26,hd=.1,pw=1.).key(12,x=816,h=194,le=.42,nx=110,ny=56,sw=24).key(16,x=800,h=176,le=.30,nx=30,ny=-10,sw=-20,pw=.4).key(19,x=792,h=112,le=.50,nx=0,ny=-30,sw=-40,hd=-.3).key(22,x=800,h=120,le=.46,nx=-10,ny=-50,sw=-60).key(26,x=850,h=226,le=.12,nx=96,ny=100,sw=62,pw=1.).key(29,x=850,h=236,le=-.10,nx=40,ny=130,sw=104)
    A.key(33,x=812,h=204,le=-.24,nx=50,ny=10,sw=-14,pw=.8).key(36,x=800,h=206,le=-.10,nx=60,ny=-10,sw=-34,pw=1.).key(40,x=806,h=200,le=.14,nx=30,ny=10,sw=30,yaw=0,pw=.5).key(43,yaw=1.9,nx=80,ny=20,sw=10).key(46,yaw=4.6,nx=110,ny=30,sw=10).key(49,x=850,h=196,le=.36,nx=112,ny=46,sw=22,yaw=2*p2,pw=1.).key(52,x=856,h=194,le=.40,nx=106,ny=50,sw=40).key(60,x=872,h=200,le=.44,nx=100,ny=44,sw=44,pw=1.).key(66,x=880,h=196,le=.46,nx=98,ny=40,sw=48,pw=1.2)
    A.key(69,x=862,h=206,le=.0,nx=60,ny=50,sw=70,hd=-.5).key(72,x=780,h=190,le=-.30,nx=40,ny=20,sw=20,hd=-.4,pw=.8).key(78,x=590,h=160,le=.34,nx=20,ny=-60,sw=-56,hd=.0).key(84,x=490,h=150,le=.46,nx=26,ny=-66,sw=-52,hd=.1).key(92,x=470,h=166,le=.36,nx=30,ny=-56,sw=-46,hd=.1)
    A.step('N',3,7,810,40).step('F',5,10,700,30).step('N',7,10,890,30).step('F',22,26,770,20).step('N',30,33,870,14).step('F',31,34,690,14).step('N',42,46,930,30).step('F',44,49,740,30).step('N',69,72,850,30).step('N',72,84,560,3).step('F',70,72,680,20).step('F',72,84,380,3)
    B.key(6,x=1300,h=226,le=.0,nx=60,ny=70,sw=80).key(10,x=1290,h=200,le=-.10,nx=62,ny=90,sw=40,pw=1.).key(12,x=1300,h=190,le=-.12,nx=58,ny=84,sw=42).key(15,x=1262,h=206,le=.14,nx=10,ny=90,sw=112).key(18,x=1216,h=200,le=.34,nx=116,ny=40,sw=16,pw=1.).key(20,x=1206,h=200,le=.36,nx=104,ny=0,sw=-14).key(22,x=1210,h=206,le=.10,nx=50,ny=-30,sw=-30,pw=.4).key(26,x=1250,h=210,le=-.40,nx=10,ny=-20,sw=-10,hd=-.3).key(29,x=1262,h=206,le=-.08,nx=-20,ny=10,sw=6,hd=.1).key(33,x=1190,h=186,le=.46,nx=124,ny=10,sw=2,pw=1.).key(36,x=1184,h=188,le=.42,nx=112,ny=-20,sw=-20).key(41,x=1230,h=206,le=.0,nx=60,ny=20,sw=50,pw=.4).key(46,x=1250,h=200,le=-.06,nx=62,ny=50,sw=64)
    B.key(49,x=1262,h=192,le=-.10,nx=60,ny=60,sw=56,pw=1.).key(52,x=1266,h=186,le=-.02,nx=66,ny=60,sw=58).key(60,x=1262,h=192,le=.26,nx=84,ny=52,sw=54,pw=1.).key(66,x=1262,h=190,le=.36,nx=92,ny=48,sw=52,pw=1.2).key(68,x=1262,h=226,le=-.20,nx=70,ny=40,sw=80,pw=1.).key(70,x=1240,h=232,le=-.44,nx=40,ny=30,sw=100).key(74,x=1230,h=230,le=-.10,nx=50,ny=10,sw=70,pw=.4).key(82,x=1226,h=234,le=.04,nx=70,ny=20,sw=60).key(92,x=1226,h=236,le=.04,nx=72,ny=24,sw=58)
    B.step('F',10,13,1420,8).step('N',13,18,1130,30).step('F',15,19,1330,20).step('F',22,26,1390,24).step('N',23,27,1180,20).step('N',29,33,1090,24).step('F',31,34,1310,20).step('N',36,40,1160,20).step('F',37,42,1360,20).step('F',49,53,1390,8).step('N',66,69,1010,0,z=215).step('N',70,75,1160,20)
    return dict(P=[A,B],hits=[(10,'big'),(18.5,'miss'),(26,'graze'),(35,'clash'),(49,'big'),(69,'kick'),(84,'skid')],n=92)
def K2():
    A=F('fk',1,x=470,h=170,le=.36,nx=30,ny=-56,sw=-46,N=560,F=380,hd=.1); B=F('ik',-1,x=1430,h=236,le=.04,nx=72,ny=24,sw=58,N=1360,F=1510)
    B.key(4,x=1428,h=252,le=-.12,nx=20,ny=130,fx=20,fy=120,sw=-80,pw=.8).key(8,x=1420,h=150,le=.44,nx=60,ny=-10,fx=56,fy=0,sw=-88,hd=.2,pw=1.6).key(20,x=1420,h=152,le=.42,nx=60,ny=-10,fx=56,fy=0,sw=-88,pw=1.4).key(26,x=1424,h=200,le=.06,nx=40,ny=40,fx=40,fy=40,sw=20,pw=.5).key(31,x=1430,h=214,le=-.10,nx=60,ny=70,fx=100,fy=70,sw=84,pw=1.4).key(40,x=1434,h=206,le=.02,nx=66,ny=64,fx=108,fy=60,sw=84,pw=1.5).key(43,x=1450,h=194,le=-.20,nx=50,ny=50,fx=60,fy=70,sw=80,hd=-.2,pw=1.).key(48,x=1440,h=204,le=-.04,nx=20,ny=60,fx=-20,fy=-40,sw=100,pw=.6).key(54,x=1400,h=210,le=.10,nx=-10,ny=90,sw=122,pw=.8).key(57,x=1378,h=196,le=.44,nx=112,ny=52,sw=30,pw=1.4).key(60,x=1378,h=192,le=.42,nx=108,ny=48,sw=36,pw=1.4)
    B.key(63,x=1412,h=220,le=-.40,nx=60,ny=80,sw=80,hd=-.5).key(70,x=1560,h=230,le=-.50,nx=40,ny=60,sw=60,hd=-.3).key(77,x=1730,h=150,le=.30,nx=40,ny=-50,sw=-50,hd=.0).key(88,x=1790,h=150,le=.44,nx=36,ny=-60,sw=-52,hd=.1)
    B.step('N',42,45,1370,8).step('F',46,51,1440,30).step('N',50,55,1268,40).step('F',52,57,1430,30).step('N',62,74,1640,70).step('F',62,75,1840,60).step('N',75,84,1710,3).step('F',75,84,1900,3)
    A.key(5,x=474,h=176,le=.30).key(10,x=490,h=200,le=.10,nx=50,ny=-10,sw=10,hd=-.1).key(15,x=560,h=214,le=.36,nx=-10,ny=20,sw=130).key(19,x=690,h=206,le=.40,nx=-20,ny=40,sw=140).key(21,x=750,h=236,le=.20,nx=-10,ny=90,sw=130,pw=.8).key(26,x=850,h=470,le=-.10,nx=-6,ny=134,sw=126,pw=1.4).key(29,x=890,h=500,le=.0,nx=10,ny=136,sw=120,pw=1.6).key(32,x=930,h=420,le=.44,nx=112,ny=50,sw=10,pw=1.8).key(36,x=968,h=170,le=.70,nx=90,ny=-60,sw=-40,pw=1.).key(40,x=972,h=150,le=.62,nx=70,ny=-60,sw=-44,hd=.3).key(46,x=968,h=190,le=.36,nx=20,ny=-10,sw=-60,hd=.0).key(51,x=950,h=212,le=.10,nx=-10,ny=70,sw=140,pw=.8).key(54,x=956,h=214,le=.0,nx=-6,ny=110,sw=126).key(57,x=940,h=196,le=.42,nx=112,ny=56,sw=28,pw=1.4).key(60,x=940,h=192,le=.42,nx=108,ny=52,sw=34,pw=1.4)
    A.key(63,x=905,h=220,le=-.40,nx=60,ny=80,sw=80,hd=-.5).key(70,x=800,h=230,le=-.50,nx=40,ny=60,sw=60,hd=-.3).key(77,x=630,h=150,le=.30,nx=40,ny=-50,sw=-50,hd=.0).key(88,x=570,h=150,le=.44,nx=36,ny=-60,sw=-52,hd=.1)
    A.step('F',10,14,600,40).step('N',13,17,760,50).step('F',16,20,820,40).step('N',20,36,1062,330).step('F',21,37,888,330).step('F',46,51,850,20).step('N',51,56,1046,20).step('N',62,74,700,70).step('F',62,75,500,60).step('N',75,84,650,3).step('F',75,84,460,3)
    return dict(P=[A,B],hits=[(8,'stab'),(36,'ground'),(42,'wall'),(57,'huge'),(76,'skid')],n=88,spikes=(8,24,1330,640),wave=(32,42),wall=(29,34,1290,42))
# one warrior alone: he wakes his weapon
def S1():
    H=F('hammer',1,x=600,h=262,le=.10,nx=46,ny=-104,sw=-74,hd=.55,pw=.1,N=640,F=552)
    H.key(9,x=600,h=260,le=.12,nx=48,ny=-102,sw=-72,hd=.50).key(13,h=250,le=.20,nx=50,ny=-100,sw=-66,hd=.2).key(20,x=604,h=250,le=.04,nx=96,ny=-10,sw=10,hd=.0,pw=.8).key(26,x=606,h=246,le=.02,nx=104,ny=0,sw=52,hd=-.02,pw=1.).key(32,x=606,h=246,le=.05,nx=100,ny=-22,sw=60,hd=.02).key(44,x=606,h=247,le=.05,nx=99,ny=-24,sw=61,hd=.02)
    H.step('N',15,20,668,16); return dict(P=[H,H],hits=[],n=44)
FIGHTS.update(V1=V1,V2=V2,V3=V3,K1=K1,K2=K2,S1=S1)
