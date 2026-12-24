# FIRE against ICE: one continuous fight, 24 frames of fight time to the second
import sys,os,math,pickle,numpy as np; os.chdir('/home/claude/studio/usb2'); sys.path[:0]=['/home/claude/studio/usb2/f3','/home/claude/studio/usb2']
import chor3, heroes as Hr, scene_duel2 as D; F=chor3.F; os.chdir('/home/claude/studio/usb2/f3')
P2=2*math.pi
def fight():
    A=F('ff',1,x=-260,h=206,le=.14,nx=92,ny=30,fx=44,fy=26,hd=.0,N=-168,F=-372); B=F('if',-1,x=310,h=206,le=.12,nx=96,ny=26,fx=44,fy=20,hd=.0,N=222,F=420)
    # he throws ice, the fire man burns through it and is on him
    B.key(1.5,x=318,h=198,le=-.04,nx=30,ny=20,fx=60,fy=30).key(4,x=300,h=190,le=.34,nx=182,ny=22,fx=-30,fy=10).key(7,x=302,h=196,le=.26,nx=170,ny=14).key(11,x=314,h=206,le=.06,nx=100,ny=30,fx=50,fy=30)
    A.key(3,x=-258,h=188,le=.26,nx=20,ny=-10,fx=40,fy=20).key(6,x=-215,h=184,le=.30,nx=10,ny=60).key(8.5,x=-150,h=196,le=.22,nx=168,ny=50,fx=-30,fy=-20).key(11,x=-95,h=196,le=.12,nx=110,ny=-50,fx=30,fy=20).key(13.5,x=-40,h=192,le=.02,nx=10,ny=40,fx=60,fy=30)
    A.step('F',1,5,-300,30).step('N',5,8.5,-60,50).step('F',8,12,-110,40).step('N',11.5,15,112,40)
    # jab, cross, spinning kick
    A.key(16,x=18,h=196,le=.30,nx=162,ny=86,fx=30,fy=20).key(17,x=20,nx=158,ny=86,le=.31).key(19,x=34,h=200,le=.12,nx=60,ny=40,fx=-20,fy=10,yaw=0).key(21.2,x=66,h=184,le=.42,nx=10,ny=36,fx=176,fy=-34).key(22.4,x=70,h=184,le=.42,fx=172,fy=-34).key(24.5,x=78,h=200,le=.10,nx=50,ny=30,fx=20,fy=20,yaw=.5).key(27.5,x=92,h=212,le=-.10,nx=30,ny=20,yaw=3.6).key(31,x=112,h=226,le=-.52,nx=-10,ny=60,fx=-60,fy=10,yaw=P2,hd=.5).key(32.4,x=116,h=226,le=-.54,yaw=P2,hd=.5).key(36,x=126,h=200,le=.10,nx=80,ny=30,fx=40,fy=20,yaw=P2,hd=.0)
    A.step('F',15,19,-30,20).step('N',18.5,21,168,24).step('F',23,27,60,30).step('N',25,28,112,20).step('F',27.6,31,350,0,z=262).step('F',33,36.5,250,20)
    B.key(14,x=320,h=204,le=.04,nx=80,ny=50).key(16,x=322,h=204,le=.06,nx=70,ny=20,hd=.0).key(17.4,x=334,h=202,le=-.22,nx=10,ny=10,fx=-20,fy=-20,hd=-.95).key(19.5,x=344,h=202,le=-.12,nx=50,ny=20,hd=-.4).key(21.2,x=346,h=200,le=.04,hd=.0,nx=60,ny=0).key(22.8,x=368,h=196,le=.32,nx=60,ny=-50,fx=40,fy=-60,hd=.3).key(26,x=390,h=196,le=.24,nx=80,ny=-20,fx=50,fy=-10,hd=.1).key(30.6,x=398,h=200,le=.10,nx=66,ny=40,fx=60,fy=36,hd=.0).key(32.6,x=424,h=196,le=.10,nx=70,ny=-10,fx=60,fy=-20,hd=.6,pw=1.).key(36,x=540,h=176,le=.52,nx=70,ny=-60,fx=30,fy=-60,hd=.3).key(41,x=612,h=180,le=.36,nx=60,ny=-50,fx=10,fy=-50,hd=.0).key(44.5,x=620,h=204,le=.12,nx=70,ny=20,fx=-10,fy=-20)
    B.step('F',16.5,20,470,16).step('N',18,21,262,12).step('F',22.5,26,520,14).step('N',24,28,318,12).step('N',32,41,528,3).step('F',31.8,41,736,3)
    # the big one, and it is caught
    A.key(39,x=150,h=186,le=.30,nx=30,ny=10,fx=30,fy=20).key(43,x=214,h=214,le=.06,nx=-60,ny=70,fx=80,fy=30,yaw=P2).key(46.4,x=276,h=212,le=.36,nx=170,ny=6,fx=-46,fy=-30,hd=-.04,pw=1.2).key(48.5,x=284,h=208,le=.36,nx=164,ny=4,fx=-46,fy=-30)
    A.step('N',37,41,300,60).step('F',40.5,45,150,60).step('N',43,46,378,40)
    B.key(46.4,x=618,h=222,le=.06,nx=132,ny=8,fx=-60,fy=-34,hd=.0).key(48.5,x=624,h=216,le=.02,nx=138,ny=4,fx=-64,fy=-34); B.step('N',44,46.6,548,20)
    # it freezes; he looks at it; he is pulled in
    A.key(52,x=284,h=206,le=.30,nx=164,ny=8,hd=.05).key(56,x=280,h=204,le=.22,nx=166,ny=10,fx=-20,fy=-20,hd=.22).key(60,x=278,h=202,le=.20,nx=166,ny=10,fx=10,fy=0,hd=.20).key(63.4,x=318,h=196,le=.50,nx=140,ny=-40,fx=-40,fy=0,hd=.1).key(66,x=334,h=204,le=.40,nx=96,ny=-70,fx=-60,fy=20,hd=.0)
    B.key(56,x=624,h=220,le=.06,nx=136,ny=6,fx=-70,fy=-20,hd=.02).key(60,x=622,h=216,le=.02,nx=138,ny=8,fx=-66,fy=-40).key(63.4,x=600,h=184,le=.10,nx=70,ny=-46,fx=-40,fy=-90,hd=.1).key(66,x=562,h=212,le=.20,nx=30,ny=-60,fx=138,fy=34,hd=.0,pw=1.2).key(67.4,x=558,h=226,le=.08,nx=20,ny=-40,fx=112,fy=112).key(71,x=560,h=250,le=-.10,nx=20,ny=-20,fx=50,fy=170,hd=-.1).key(77,x=566,h=214,le=.10,nx=70,ny=10,fx=30,fy=30,hd=.0)
    B.step('F',62.5,65.5,620,24).step('N',60.5,63.5,470,16).step('F',73,77,680,20)
    A.key(67.4,x=332,h=214,le=.04,nx=30,ny=-40,fx=-70,fy=40,hd=-1.0).key(70.5,x=306,h=300,le=-.42,nx=70,ny=80,fx=60,fy=110,hd=-.7).key(75,x=250,h=236,le=-.30,nx=100,ny=30,fx=70,fy=60,hd=-.2).key(79,x=226,h=180,le=.12,nx=90,ny=-40,fx=60,fy=-50,hd=.2).key(84,x=232,h=200,le=.04,nx=120,ny=-20,fx=40,fy=-30,hd=.1).key(87.6,x=238,h=206,le=.02,nx=130,ny=20,fx=60,fy=30,hd=-.05)
    A.step('N',67.6,76.5,300,70).step('F',67.6,77.5,150,90)
    # flying kick, the frozen arm bursts
    B.key(81,x=560,h=150,le=.30,nx=10,ny=-50,fx=-50,fy=-50,hd=.0).key(84.4,x=520,h=262,le=.02,nx=30,ny=90,fx=60,fy=80).key(88,x=470,h=344,le=-.42,nx=-56,ny=74,fx=66,fy=30,hd=.42,pw=1.3).key(90,x=462,h=344,le=-.44,nx=-60,ny=78,fx=66,fy=34,hd=.42).key(95.5,x=436,h=200,le=.10,nx=40,ny=40,fx=40,fy=30,hd=.1).key(98,x=432,h=134,le=.46,nx=50,ny=-60,fx=-20,fy=-60,hd=-.1).key(104,x=432,h=214,le=.16,nx=92,ny=20,fx=-40,fy=-20,hd=.0).key(108,x=432,h=222,le=.10,nx=150,ny=44,fx=-60,fy=-40).key(124,x=432,h=224,le=.10,nx=152,ny=46,fx=-62,fy=-38)
    B.step('N',82.4,88,216,20,z=300).step('F',82.8,88,540,30,z=236).step('N',90.4,96.5,350,0).step('F',90.4,97,530,0).step('N',101,104,340,16)
    A.key(89.2,x=226,h=208,le=-.40,nx=110,ny=80,fx=40,fy=110,hd=-.7,roll=0).key(92,x=150,h=230,le=-.72,nx=120,ny=100,fx=90,fy=120,hd=-.5).key(96,x=0,h=190,le=-1.15,nx=110,ny=110,fx=90,fy=130,hd=-.2).key(100,x=-130,h=44,le=-1.42,nx=40,ny=120,fx=20,fy=130,hd=.25).key(102.5,x=-190,h=60,le=-1.38,nx=0,ny=90,fx=-30,fy=110,hd=.3).key(105,x=-240,h=34,le=-1.46,nx=-40,ny=40,fx=-60,fy=60,hd=.3).key(111,x=-300,h=30,le=-1.44,nx=-60,ny=10,fx=-80,fy=30,hd=.35).key(124,x=-304,h=30,le=-1.44,nx=-60,ny=6,fx=-80,fy=26,hd=.35)
    A.step('N',88.8,100,60,190).step('F',88.8,101,20,150).step('N',100,111,-110,10).step('F',101,111,-160,8)
    W_=lambda t: t if t<=0 else t+20 if t<81 else t+50           # room for two entrances and for the big powers
    for fi in(A,B):
        for ch in fi.K: base=fi.K[ch][0]; fi.K[ch]={W_(t):v for t,v in fi.K[ch].items()}; fi.K[ch][20]=base
        fi.ft={k:[(W_(a),W_(b),x,l,z) for a,b,x,l,z in v] for k,v in fi.ft.items()}
    A.key(3,h=214,le=.06,nx=58,ny=-34,fx=40,fy=-30,hd=.25).key(6.5,h=216,le=-.02,nx=96,ny=34,fx=-10,fy=40,hd=.1).key(9,h=206,le=.12,nx=84,ny=6,fx=80,fy=4,hd=.12).key(13,h=208,le=.10,nx=92,ny=30,fx=54,fy=34,hd=.0)
    B.key(4,h=212,le=.02,nx=70,ny=-60,fx=-20,fy=-50,hd=.2).key(10,h=214,le=-.02,nx=118,ny=6,fx=-40,fy=-40,hd=.12).key(16,h=210,le=.02,nx=128,ny=30,fx=-30,fy=-30,hd=.05)
    # back flip away, then everything he has got against a wall of ice
    B.key(96,roll=0).key(98,x=572,h=176,le=.34,nx=20,ny=-60,fx=-10,fy=-60,roll=0).key(101,x=628,h=300,le=-.10,nx=40,ny=130,fx=30,fy=130,roll=1.5).key(103.5,x=700,h=330,le=-.10,nx=30,ny=110,fx=20,fy=110,roll=3.9).key(107,x=784,h=190,le=.20,nx=60,ny=-40,fx=40,fy=-40,roll=P2).key(110,x=800,h=168,le=.36,nx=70,ny=-60,fx=30,fy=-70,hd=.0).key(115,x=802,h=204,le=.12,nx=90,ny=20,fx=50,fy=20).key(118.5,x=802,h=214,le=-.06,nx=60,ny=110,fx=60,fy=112).key(121,x=796,h=150,le=.46,nx=110,ny=-70,fx=104,fy=-74,hd=-.1).key(124,x=798,h=164,le=.36,nx=152,ny=14,fx=142,fy=2,hd=.0).key(129.4,x=812,h=168,le=.32,nx=146,ny=16,fx=136,fy=4)
    B.step('N',98.5,107,742,300).step('F',98.5,107.4,900,300)
    B.K['x'][131]=796.; B.K['h'][131]=140.; B.K['x'][134.4]=640.; B.K['h'][134.4]=420.; B.K['x'][138]=470.
    A.key(103,x=224,h=184,le=.20,nx=96,ny=-40,fx=20,fy=-70,hd=.3).key(108,x=224,h=190,le=.16,nx=96,ny=-30,fx=10,fy=-66,hd=.25).key(111.5,x=224,h=238,le=-.20,nx=120,ny=40,fx=70,fy=112,hd=-.7,pw=1.5).key(116.5,x=224,h=240,le=-.22,nx=122,ny=44,fx=66,fy=120,hd=-.75,pw=1.6).key(119.4,x=222,h=196,le=.04,nx=90,ny=10,fx=-70,fy=36,hd=.0).key(122,x=234,h=190,le=.34,nx=70,ny=-30,fx=180,fy=20,hd=-.05,pw=1.4).key(130,x=230,h=192,le=.30,nx=74,ny=-26,fx=178,fy=24,hd=-.05,pw=1.4)
    A.step('F',105,108.5,96,30).step('N',119.4,122,340,30)
    hits=[(9,'ignite'),(28.5,'melt'),(36,'jab'),(41.2,'cross'),(51,'kick'),(66.4,'catch'),(86,'upper'),(111.5,'roar'),(123.6,'wall'),(131.6,'burst'),(138,'smash'),(147,'land'),(150,'fall')]
    return dict(P=[A,B],hits=hits,n=174)
def tl(*S): T=[]; [T.extend([a+(b-a)*i/n for i in range(n)]) for a,b,n in S]; return T
SH9=dict(I1=tl((2,8.6,9),(8.6,9.6,3),(9.6,13,8)),I2=tl((6,18,20)),S1=tl((19.4,20.6,4),(20.6,28.3,9),(28.3,29.1,3),(29.1,35.9,7),(35.9,37,4),(37,41.1,4),(41.1,42.2,4),(42.2,50.7,10),(50.7,52.2,8),(52.2,66,14)),S2=tl((65.6,66.6,4),(66.6,69,8),(69,80,28)),S3=tl((77,81,18)),S4=tl((80.4,85.4,8),(85.4,87.6,14),(87.6,94,9)),B1=tl((94.5,109,13)),C1=tl((107,111,6),(111,117.5,22)),C2=tl((117.5,121.4,5),(121.4,123.4,4),(123.4,130.4,24)),S5=tl((130.4,136.4,11),(136.4,137.8,6),(137.8,140.4,22),(140.4,143.6,7)),S6=tl((141.5,162,22),(162,172,18)))
class Rope:      # head band and sash ends
    def __init__(s,n,L): s.n,s.l=n,L/(n-1); s.p=None
    def step(s,a,dr,wind,t,ph,sub=4):
        a=np.array(a,float); dr=np.array(dr,float)
        if s.p is None: s.p=a+dr*np.arange(s.n)[:,None]*s.l; s.q=s.p.copy()
        i=np.arange(s.n)[:,None]/s.n
        for k in range(sub):
            v=(s.p-s.q)*.955; m=np.linalg.norm(v,axis=1,keepdims=True); v*=np.minimum(1,26/np.maximum(m,1e-6)); s.q=s.p.copy(); w=np.array([wind[0]*(1+.5*math.sin(t*.7+ph)),wind[1]+.55,0.])+np.concatenate([np.sin(t*.9+i*7+ph)*.4,np.sin(t*1.25+i*8+ph*2)*.9,np.sin(t*1.05+i*6+ph*3)*.9],1); s.p=s.p+v+w*(.4+i)*.9; s.p[0]=a; s.p[1]=a+dr*s.l*.9
            for it in range(10):
                d=s.p[1:]-s.p[:-1]; L=np.linalg.norm(d,axis=1,keepdims=True)+1e-6; c=d*(1-s.l/L)*.5
                for par in(0,1): s.p[par:-1:2]+=c[par::2][:len(s.p[par:-1:2])]; s.p[par+1::2]-=c[par::2][:len(s.p[par+1::2])]
                s.p[0]=a
            s.p[:,1]=np.minimum(s.p[:,1],893)
def ribbon(p,w): n=len(p); g=np.zeros((n,5,3),np.float32); t=np.gradient(p,axis=0); t/=np.linalg.norm(t,axis=1,keepdims=True)+1e-6; up=np.cross(t,[0,0,1.]); up/=np.linalg.norm(up,axis=1,keepdims=True)+1e-6; k=(1-.35*np.arange(n)/n)[:,None]; return np.stack([p+up*w*(i/4-.5)*k+np.array([0,0,w*.25*(i/4-.5)]) for i in range(5)],1).astype(np.float32)
def fwd(p,hip,y,r): x,yy,z=p[...,0]-hip[0],p[...,1]-hip[1],p[...,2]; c,s=math.cos(r),math.sin(r); x,yy=x*c-yy*s,x*s+yy*c; c,s=math.cos(y),math.sin(y); return np.stack([x*c+z*s+hip[0],yy+hip[1],-x*s+z*c],-1)
inv={v:k for k,v in D.MI.items()}
def pose(fi,t):
    J=D.solve(fi.at(t),fi.s>0); J['yaw'],J['roll']=fi.yaw,fi.roll; P,kN,kF=Hr.rig(J,fi.s>0); return J,P,kN,kF
if __name__=='__main__':
    X=fight(); A,B=X['P']; ROP={}; grid=np.arange(0,174,.5)
    for q,fi in enumerate((A,B)):
        s=fi.s; R=[Rope(12,150),Rope(11,118),Rope(12,170),Rope(11,140)]; out=[]
        for t in list(np.arange(-12,0,.5))+list(grid):
            tt=max(0,t); J,_,_,_=pose(fi,tt); hx,hy=J['hd']; hp=J['hip']; an=[(hx-s*46,hy-16,10),(hx-s*46,hy-13,4),(hp[0]-s*20,hp[1]-4,14),(hp[0]-s*20,hp[1]-2,-8)]; dr=[(-s*.98,-.1,.1),(-s*.95,.2,0),(-s*.8,.5,.1),(-s*.8,.4,-.1)]
            for k,r in enumerate(R):
                a=fwd(np.array(an[k],float),hp,J['yaw'],J['roll']); d=fwd(np.array(an[k],float)+np.array(dr[k]),hp,J['yaw'],J['roll'])-a; r.step(a,d,(-s*.85,0),t*2,k*1.7+q)
            if t>=0: out.append([r.p.copy() for r in R])
        ROP[q]=out
    O={}
    for k,T in SH9.items():
        fr=[]
        for t in T:
            row=[]
            for q,fi in enumerate((A,B)):
                J,P,kN,kF=pose(fi,t); i=min(len(ROP[q])-2,int(t*2)); u=t*2-i; st=[ribbon(ROP[q][i][m]*(1-u)+ROP[q][i+1][m]*u,w) for m,w in enumerate((17,15,30,26))]
                row.append(dict(s=fi.s,prims=[(int(p[0]),inv[int(p[1])],[float(v) for v in p[2:24]]+[0]*(24-len(p))) for p in P],strips=st,hip=J['hip'],hh=898-J['hip'][1],yaw=J['yaw'],roll=J['roll'],head=J['hd'],hand=kN[:2],back=kF[:2],J={m:tuple(map(float,J[m])) for m in('hip','ch','sh','eN','wN','eF','wF','kN','aN','kF','aF')}))
            fr.append(row)
        O[k]=dict(T=T,fr=fr)
    O['hits']=X['hits']; O['lands']=[p.lands() for p in X['P']]; pickle.dump(O,open('duel9.pkl','wb')); print({k:len(v) for k,v in SH9.items()},sum(map(len,SH9.values())))
