# NINJA (shadow)  vs  GLADIATOR (molten fire)
from anim9 import *
N_=Man('NINJA',0,None,(0,-30),.95); G=Man('GLADIATOR',0,None,(0,-120),1.10); n,g=N_.k,G.k
# 1 --- a knee in the face, straight away
n(0,'fknee',-420,560,f=1); n(.14,'fknee',-260,590); n(.30,'kneeh',34,452,e='in'); n(.38,'kneeh',50,456); n(.60,'tuck',-120,560,rot=-200,ap=60); n(.84,'skid',-300,None,rot=-360,ap=10); n(1.02,'crouch',-360,rot=-360,e='out')
g(0,'low',300,f=-1); g(.16,'thw',290); g(.30,'thw',240,e='in'); g(.35,'hsnap',250,e='hit'); g(.39,'hsnap',262); g(.46,'fly',330,330,rot=-24); g(.78,'skidb',760,None,rot=0,ap=60); g(1.02,'low',850,e='out')
# 2 --- the trident finds only air
g(1.12,'run',840); g(1.52,'thw',470,run=True); g(1.64,'thh',330,e='hit'); g(1.74,'thw',300); g(1.90,'thw',210); g(2.02,'thh',60,e='hit'); g(2.12,'thw',40); g(2.30,'dnw',-40); g(2.44,'slam',-130,e='hit'); g(2.62,'slamf',-132)
n(1.30,'box',-330); n(1.50,'box',-300); n(1.64,'lean',-320,e='hit'); n(1.80,'crouch',-350); n(1.92,'arch',-430,270,rot=-60); n(2.08,'bhand',-560,250,rot=-190); n(2.24,'crouch',-700,None,rot=-360); n(2.32,'crouch',-690,rot=-360); n(2.46,'leap',-560,520,rot=-360,e='out')
n(2.62,'tuck',-480,560,rot=-240); n(2.76,'crouch',-420,250,rot=0); n(2.84,'dkickw',-380,300,rot=0); n(2.96,'round_',-330,340,rot=0,e='hit'); n(3.04,'round_',-326,342,rot=0); n(3.20,'box',-380,None,rot=0)
g(2.84,'low',-130); g(2.96,'box',-128); g(3.005,'hsnap',-112,e='hit'); g(3.08,'hsnap',-108); g(3.24,'box',-90)
# 3 --- fists: jab, jab, body, hook, uppercut
def pn(t,wind,hit,x,re,gx): n(t-.075,wind,x-24); n(t,hit,x,e='hit'); n(t+.045,hit,x+12); g(t-.03,'box',gx-4); g(t,'box',gx,e='lin'); g(t+.042,re,gx+18,e='hit'); g(t+.075,re,gx+24)
pn(3.36,'box','jab',-362,'hsnap',-70); pn(3.54,'hookw','cross',-336,'hsnap2',-44); pn(3.72,'bodyw','body',-300,'dbl',-10); pn(3.92,'hookw','hook',-276,'hsnap2',22); pn(4.12,'uppw','upp',-236,'hsnap',52)
N_.K[-2]['y']=N_.K[-1]['y']=300/.95
g(4.30,'hurt',100); g(4.42,'low',90)
n(4.28,'box',-226,None); n(4.40,'hookw',-206); n(4.50,'cross',-184,e='hit')
g(4.50,'grabc',88,e='hit'); g(4.86,'grabc',84); n(4.86,'cross',-180)          # he catches the fist
g(4.96,'hbw',90); g(5.06,'headb',62,e='hit'); g(5.14,'headb',62); n(5.06,'box',-128,e='in'); n(5.105,'hsnap',-142,e='hit'); n(5.16,'hsnap',-152)
# he swings him over his head, left and right, like a rag
def arc(t0,t1,a0,a1,px,m=8,R=330,rr=90.):
    for i in range(1,m+1): u=i/m; w=u**1.35; a=math.radians(lerp(a0,a1,w)); n(lerp(t0,t1,u),'hold',px+math.cos(a)*R,max(56,300+math.sin(a)*R),rot=0-(lerp(a0,a1,w)-90)*1.+0,e='lin',f=1)
g(5.30,'swg',60); n(5.30,'hold',-250,330,rot=-90+0,f=1)
g(5.46,'swgo',60); g(5.62,'swgb',62,e='hit'); g(5.72,'swgb',62); g(5.88,'swgo',60); g(6.04,'swgd',56,e='hit'); g(6.14,'swgd',56)
arc(5.32,5.62,176,-48,62); n(5.72,'hold',290,56,rot=N_.K[-1]['rot'],e='lin'); arc(5.72,6.04,-48,228,62); n(6.14,'hold',-160,56,rot=N_.K[-1]['rot'],e='lin')
R0=N_.K[-1]['rot']
g(6.30,'swgo',60); g(6.44,'swgb',60,f=-1); g(6.52,'swgb',60); 
for i in range(1,7): u=i/6; a=math.radians(lerp(228,30,u)); n(6.14+.30*u,'hold',62+math.cos(a)*300,300+math.sin(a)*300,rot=R0+198*u,e='lin')
n(6.96,'arch',1290,330,rot=R0+520,e='lin'); n(7.04,'arch',1420,300,rot=R0+560,e='lin'); n(7.30,'tuck',1900,120,rot=R0+900,e='lin')
g(6.70,'laugh',70,f=1); g(7.20,'laugh',80)
KAW=7.02      # in truth it is a log
# 4 --- behind you
n(7.32,'smk',-190,None,rot=0,e='lin',f=1); n(7.52,'smk2',-190); n(7.94,'roundw',-160,300); n(8.06,'round_',-120,380,e='hit'); n(8.14,'round_',-116,384)
g(7.74,'laugh',84); g(8.06,'laugh',86); g(8.105,'hsnap2',104,e='hit'); g(8.16,'hsnap2',120); 
def zip_(t,x0,y0,x1,y1,f,re,gx,gy=None,gr=0):          # through him like a blade of light
    n(t-.07,'iai',x0,y0,e='in',f=f); n(t,'iaih',(x0+x1)/2,(y0+y1)/2,e='lin'); n(t+.05,'iaih',x1,y1,e='lin'); g(t,re,gx,gy,rot=gr,e='hit'); g(t+.07,re,gx+f*14,gy,rot=gr)
g(8.26,'hurt',150)
zip_(8.40,-330,230,620,240,1,'hsnap',170); zip_(8.62,640,420,-260,240,-1,'dbl',150); zip_(8.84,-300,240,560,640,1,'hsnap2',176); zip_(9.04,520,720,-60,230,-1,'hsnap',160)
n(9.26,'skid',-340,None,f=1,e='out'); n(9.40,'low',-400)
g(9.24,'hurt',190); g(9.46,'low',200,f=-1)
# 5 --- the ground of Rome
g(9.62,'gsm0',196,430,ap=40); g(9.80,'gsm',180,None,e='in'); g(10.02,'gsm',180); g(10.3,'low',190)
COL=[(-560,760,9.92),(-900,980,10.02),(-1240,680,10.12),(-1580,900,10.22)]         # marble columns: x, height, when
def ctop(i,t): x,h,t0=COL[i]; u=clamp((t-t0)/.34); return h*(1-(1-u)**3)
n(9.80,'low',-420); n(9.92,'crouch',-440); n(10.06,'leap',-560,330,rot=0,e='out',f=-1)
WX=-900+118
for i in range(9): n(10.18+i*.085,('wr1','wr2')[i%2],WX+0,350+i*88,rot=-90,e='lin',f=-1)
n(11.02,'tuck',-820,1180,rot=-300,e='out'); n(11.14,'skid',-900,980+PO['skid']['h']*.95,rot=-360,f=1); n(11.30,'crouch',-900,980+PO['crouch']['h']*.95,rot=-360)
g(10.5,'run',190); g(11.02,'hookw',-690,run=True); g(11.16,'cross',-752,e='hit'); g(11.30,'cross',-756); g(11.5,'low',-740)
FALL=11.16       # he punches the column down
def cang(t): return 86*clamp((t-FALL-.10)/1.02)**2.1       # it falls to the right... over his head
def onc(t,u):                # a point on the falling column's upper side
    a=math.radians(cang(t)); X0,Y0=-900-118*0+118,0; return (-900+u*math.sin(a)+118*(1-math.cos(a)) , u*math.cos(a)+118*math.sin(a))
n(11.46,'leap',-760,1240,rot=-360,e='out'); n(11.60,'shth0',-600,1330,rot=-360); n(11.70,'shth',-560,1330,rot=-360,e='hit'); n(11.84,'shth0',-470,1300,rot=-360); n(11.94,'shth',-430,1270,rot=-360,e='hit'); n(12.06,'shth',-390,1200,rot=-360)
g(11.62,'run',-720); g(11.70,'spinT',-660); g(12.10,dict(PO['spinT'],wa=-1080),-560,e='lin'); g(12.20,dict(PO['nethr0'],wa=-1140),-540); g(12.36,dict(PO['nethr'],wa=-1140),-500,e='hit',f=1); g(12.52,dict(PO['nethr'],wa=-1140),-496)
n(12.40,'arch',-260,980,rot=-420); n(12.52,'netf',-230,900,rot=-450,e='out'); n(12.66,'netf',-220,860,rot=-460)
g(12.66,dict(PO['pull'],wa=-1140),-520,e='hit'); g(12.86,dict(PO['pull'],wa=-1140),-530)
n(12.90,'netf',-60,60,rot=-560,e='in'); n(13.0,'netf',-50,70,rot=-560,ap=30); n(13.66,'netf',-40,58,rot=-560)
g(13.02,dict(PO['crouch'],wa=-930),-500); g(13.26,dict(PO['jdive'],wa=-990),-300,760,e='out'); g(13.36,dict(PO['jdive'],wa=-990),-250,780); g(13.62,dict(PO['stab'],wa=-1000),-190,None,e='in'); g(13.92,dict(PO['stab'],wa=-1000),-190)
VAN=13.54
# 6 --- which one is real?  all of them
n(13.68,'smk',900,None,rot=0,e='lin',f=-1); n(14.9,'smk2',900)
g(14.14,dict(PO['low'],wa=-1115),-190); g(14.50,dict(PO['low'],wa=-1115),-170,f=-1); g(14.80,dict(PO['low'],wa=-1115),-160,f=1)
CLN=[(15.00,'cross',-1,'hsnap'),(15.13,'round_',1,'hsnap2'),(15.26,'body',-1,'dbl'),(15.38,'kneeh',1,'hsnap'),(15.50,'jab',-1,'hsnap2'),(15.61,'axeh',1,'dbl'),(15.72,'hook',-1,'hsnap2'),(15.82,'upp',1,'hsnap'),(15.92,'dkick',-1,'hurt')]
cx=-160.
for t_,p_,sd,re in CLN: cx+=-sd*26; g(t_,dict(PO[re],wa=-1100),cx,e='hit',f=sd)
g(16.06,dict(PO['dbl'],wa=-1100),-150,f=1); g(16.30,dict(PO['kneel'],wa=-1100),-150); g(16.48,dict(PO['roar'],wa=-930),-150,e='hit'); g(16.74,dict(PO['roar'],wa=-930),-150)
n(15.84,'dkickw',360,330,f=-1); n(15.92,'dkick',130,330,e='hit'); n(16.04,'tuck',300,420,rot=-180); n(16.22,'skid',420,None,rot=-360); n(16.46,'iai',330,rot=-360); n(16.54,'ahurt',420,360,rot=-360,e='hit'); n(16.84,'skidb',820,None,rot=-360,ap=60); n(16.96,'low',860,rot=-360,e='out')
# 7 --- fists of fire
g(16.86,'run',-140); g(17.18,'hookw',560,run=True)
def gp_(t,wind,hit,x,re,nx,ny=None): g(t-.09,wind,x-30); g(t,hit,x,e='hit'); g(t+.05,hit,x+4); n(t-.03,'box',nx-6,rot=-360) if ny is None and t<17.9 else None; n(t,'box',nx,None,rot=-360,e='lin'); n(t+.042,re,nx+20,ny,rot=-360,e='hit'); n(t+.08,re,nx+34,ny,rot=-360)
gp_(17.30,'hookw','cross',606,'hsnap',925); gp_(17.54,'hookw','hook',690,'hsnap2',1005); gp_(17.76,'bodyw','body',760,'dbl',1075); gp_(18.02,'uppw','upp',830,'hsnap',1130,300)
G.K[-2]['y']=G.K[-1]['y']=300/1.1
n(18.40,'arch',1190,980,rot=-520,e='out'); n(18.62,'arch',1210,1040,rot=-600)
g(18.18,'crouch',850,None); g(18.28,'crouch',860); g(18.56,'smk',1010,1090,e='out'); g(18.66,'gsm0',1040,1130); g(18.78,'smash',1080,1100,e='hit'); g(18.88,'smash',1090,1080)
n(18.78,'ahurt',1214,1010,rot=-620,e='hit'); n(18.98,'fly',1230,70,rot=-660,e='in'); n(19.06,'lay',1230,40,rot=-810,e='lin'); n(19.24,'lay',1230,52,rot=-810,ap=40); n(19.44,'lay',1230,40,rot=-810)
g(19.10,'kdrop',1170,900); g(19.52,'kdrop',1200,150,e='in'); g(19.66,'kneel',1210,None); g(19.90,'low',1200)
n(19.50,'roll',1420,rot=-720,e='in'); n(19.72,'tuck',1700,140,rot=-1080,e='lin'); n(19.96,'skid',1900,None,rot=-1440,f=-1); n(20.2,'low',1960,rot=-1440,e='out')
N_.K[-3]['f']=1
# 8 --- the giants behind them
g(20.10,'laugh',1190,f=1); g(20.6,'laugh',1180)
n(20.75,'sheath',1950,rot=-1440); n(21.10,'roar',1940,rot=-1440,e='hit'); n(21.5,'box',1930,rot=-1440)
g(21.10,'low',1160); g(21.40,'roar',1150,e='hit'); g(21.8,'box',1150)
n(21.86,'run',1920,rot=-1440); n(22.16,'hookw',1700,rot=-1440,run=True); n(22.30,'cross',1775,rot=-1440,e='hit'); g(21.86,'run',1160); g(22.16,'hookw',1330,run=True); g(22.30,'cross',1290,e='hit')
n(22.42,'cross',1777,rot=-1440); g(22.42,'cross',1288)
ORA=[22.62,22.74,22.86,22.97,23.08,23.18,23.28,23.37,23.46,23.55,23.63,23.71,23.79]
for i,t_ in enumerate(ORA):
    a_=('jab','cross','hook')[i%3]; b_=('cross','jab','hook')[i%3]; w=smooth(22.6,23.8,t_)
    if i%2==0: n(t_,a_,1690-6*i,rot=-1440,e='hit'); (g(t_,'box',1396-6*i,e='lin'),g(t_+.036,'hsnap2' if i%4 else 'hsnap',1380-6*i,e='hit'))
    else: g(t_,b_,1396-6*i,e='hit'); (n(t_,'box',1690-6*i,rot=-1440,e='lin'),n(t_+.036,'hsnap2' if i%4==1 else 'hsnap',1706-6*i,rot=-1440,e='hit'))
n(23.92,'hookw',1640,rot=-1440); g(23.92,'hookw',1300); n(24.14,'hookw',1636,rot=-1440); g(24.14,'hookw',1304); XC=24.26
n(24.26,dict(PO['cross'],hd=-30),1612,rot=-1440,e='hit'); g(24.26,dict(PO['cross'],hd=-30),1322,e='hit'); n(24.40,dict(PO['cross'],hd=-38),1614,rot=-1440); g(24.40,dict(PO['cross'],hd=-38),1320)
n(24.48,'fly',1690,320,rot=-1460); n(24.80,'tuck',1980,300,rot=-1700,ap=110); n(25.04,'skid',2200,None,rot=-1800); n(25.26,'low',2300,rot=-1800,e='out')
g(24.48,'fly',1230,320,rot=-20); g(24.82,'tuck',880,300,rot=-250,ap=110); g(25.08,'skidb',660,None,rot=-360); g(25.30,'low',560,rot=-360,e='out')
# 9 --- one cut
g(25.46,'thw',560,rot=-360); g(26.1,'thw',566,rot=-360); n(25.46,'iai',2300,rot=-1800); n(26.1,'iai',2296,rot=-1800)
g(26.20,'run',580,rot=-360); g(26.52,'thw',1080,rot=-360,run=True); g(26.64,'thh',1290,rot=-360,e='hit'); g(27.0,'thh',1420,rot=-360,e='out')
n(26.20,'run',2280,rot=-1800); n(26.52,'iai',1760,rot=-1800,run=True); n(26.62,'iaih',1500,250,rot=-1800,e='in'); FIN=26.64; n(26.68,'iaih',1200,240,rot=-1800,e='lin'); n(26.84,'slide',760,None,rot=-1800,e='lin'); n(27.2,'slide',640,rot=-1800,e='out')
n(27.7,'sheath',640,rot=-1800); n(30.4,'sheath',640,rot=-1800)
g(27.4,'stand',1430,rot=-360); g(27.62,'laugh',1430,rot=-360); g(28.3,'laugh',1430,rot=-360); g(28.75,'lookd',1430,rot=-360); g(29.30,'lookd',1430,rot=-360); g(29.52,'kneel',1425,rot=-360,e='in'); g(30.4,'kneel',1425,rot=-360)
for M_ in(N_,G): M_.K.sort(key=lambda q:q['t'])

def hcen(M_,s): p=M_.at(s); a,b=p[J['neck']],p[J['head']]; L=math.hypot(b[0]-a[0],b[1]-a[1]) or 1; k=64*M_.sc; return (float(a[0]+(b[0]-a[0])/L*k),float(a[1]+(b[1]-a[1])/L*k))
HA=('haL','haR'); FT=('ftL','ftR'); KN=('knL','knR')
def striker(M_,s,kinds): p=M_.at(s); f=M_.st(s)['f']; b=max(kinds,key=lambda k:f*p[J[k],0]); return b,(float(p[J[b],0]),float(p[J[b],1]))
def align(A_,B_,t,kinds,head=True,gap=None,lo=.10,hi=.06,dy_=0):       # move the striker until fist, foot or knee really touches
    gap=gap if gap is not None else (62*B_.sc+20 if head else 48*B_.sc)
    for _ in range(3):
        b,q=striker(A_,t,kinds); f=A_.st(t)['f']; c=hcen(B_,t) if head else tuple(map(float,B_.at(t)[J['chest'],:2])); c=(c[0],c[1]+dy_); dx,dy=c[0]-f*gap-q[0],c[1]-q[1]
        for k in A_.K:
            if t-lo<=k['t']<=t+hi:
                k['x']+=dx/A_.sc
                if k['y'] is not None and k['n'] not in('upp','uppw'): k['y']-=dy/A_.sc
                elif b[:2]=='ha' and abs(k['t']-t)<hi and k['t']>=t-1e-6: P_=dict(k['P']); n_='g' if b=='haR' else 'oh'; P_[n_]=(P_[n_][0],P_[n_][1]+dy/A_.sc); k['P']=P_
for t_,k_,h_ in((.30,KN,1),(2.96,FT,1),(3.36,HA,1),(3.54,HA,1),(3.72,HA,0),(3.92,HA,1),(4.12,HA,1),(8.06,FT,1),(15.92,FT,1)): align(N_,G,t_,k_,h_)
for t_,h_ in((17.30,1),(17.54,1),(17.76,0),(18.02,1),(18.78,0)): align(G,N_,t_,HA,h_)
for i_,t_ in enumerate(ORA): align(*((N_,G) if i_%2==0 else (G,N_)),t_,HA,1,lo=.03,hi=.03)
align(N_,G,24.26,HA,1,lo=.02,hi=.2)
STOP=[(.30,.13),(1.64,.03),(2.44,.05),(2.96,.10),(3.36,.05),(3.54,.05),(3.72,.06),(3.92,.06),(4.12,.12),(4.50,.05),(5.06,.10),(5.62,.08),(6.04,.09),(7.03,.06),(8.06,.12),(8.40,.05),(8.62,.05),(8.84,.05),(9.04,.08),(9.80,.09),(11.16,.09),(12.90,.09),(13.62,.08)]+[(q[0],.03) for q in CLN[:-1]]+[(15.92,.09),(16.48,.09),(17.30,.09),(17.54,.08),(17.76,.09),(18.02,.13),(18.78,.12),(19.02,.10),(19.52,.08),(22.30,.14)]+[(q,.022) for q in ORA]+[(24.26,.20),(26.64,.12)]
SLOW=[(.17,.28,.42),(4.02,4.10,.6),(4.55,4.82,.75),(7.96,8.04,.5),(13.40,13.56,.6),(18.66,18.76,.5),(21.84,22.12,.42),(24.02,24.24,.62),(26.54,26.62,.4)]
TEND=30.0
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
A,B=N_,G
