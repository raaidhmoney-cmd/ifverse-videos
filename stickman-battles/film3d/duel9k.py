# the last power: everything after the fight
from duel9 import *
import duel9 as _d
def fight():
    X=_d.fight(); A,B=X['P']
    A.key(176,x=-300,h=40,le=-1.30,nx=-50,ny=-40,fx=-80,fy=-20,hd=.6).key(181,x=-286,h=84,le=-.40,nx=30,ny=-90,fx=-70,fy=-70,hd=.7).key(186,x=-280,h=134,le=.42,nx=60,ny=-84,fx=20,fy=-96,hd=.55).key(191,x=-280,h=138,le=.22,nx=56,ny=-70,fx=10,fy=-90,hd=-.35).key(200,x=-280,h=139,le=.10,nx=70,ny=-20,fx=30,fy=-50,hd=-.75).key(206,x=-280,h=139,le=.02,nx=84,ny=30,fx=50,fy=10,hd=-.8).key(240,x=-280,h=139,le=.02,nx=84,ny=30,fx=50,fy=10,hd=-.8)
    A.step('N',176,182,-206,60).step('F',177,184,-404,10)
    B.key(177,x=432,h=214,le=.14,nx=110,ny=-20,fx=-20,fy=-50,hd=.1).key(183,h=208,le=.22,nx=80,ny=-60,fx=70,fy=-60,hd=.15).key(189,h=236,le=-.12,nx=84,ny=128,fx=70,fy=134,hd=-.45,pw=1.3).key(195,h=238,le=-.13,nx=82,ny=132,fx=66,fy=138,hd=-.45).key(198,h=196,le=.36,nx=172,ny=-34,fx=50,fy=140,hd=-.05).key(207,h=200,le=.28,nx=168,ny=-20,fx=50,fy=142,hd=-.1).key(210.5,h=222,le=-.10,nx=90,ny=20,fx=30,fy=150,hd=-.3).key(213.4,h=172,le=.50,nx=30,ny=-60,fx=150,fy=-60,hd=.05).key(217,h=170,le=.50,nx=30,ny=-60,fx=148,fy=-64).key(223,h=236,le=.02,nx=40,ny=-90,fx=10,fy=-96,hd=.1,yaw=0).key(229,h=244,le=-.02,nx=30,ny=-100,fx=-10,fy=-100,yaw=.45,hd=.05).key(240,h=246,le=-.02,nx=28,ny=-102,fx=-8,fy=-102,yaw=.55,hd=.0)
    B.step('N',195,198,318,20).step('F',211,213.4,560,14); X['hits']=X['hits']+[(198,'wave'),(214.5,'final')]; X['n']=240; return X
SHK=dict(K1=tl((172,186.5,20)),K2=tl((186,196.8,32)),K3=tl((196.4,206.2,26)),K4=tl((206.0,210.4,24)),K5=tl((210.6,214.2,9),(214.2,214.8,3),(214.8,216.6,22),(216.6,223,20)),K6=tl((222,238,36)))
def build():
    X=fight(); A,B=X['P']; ROP={}
    for q,fi in enumerate((A,B)):
        s=fi.s; R=[Rope(12,150),Rope(11,118),Rope(12,170),Rope(11,140)]; out={}
        for t in np.arange(150,240,.5):
            J,_,_,_=pose(fi,t); hx,hy=J['hd']; hp=J['hip']; an=[(hx-s*46,hy-16,10),(hx-s*46,hy-13,4),(hp[0]-s*20,hp[1]-4,14),(hp[0]-s*20,hp[1]-2,-8)]; dr=[(-s*.98,-.1,.1),(-s*.95,.2,0),(-s*.8,.5,.1),(-s*.8,.4,-.1)]
            for k,r in enumerate(R): a=fwd(np.array(an[k],float),hp,J['yaw'],J['roll']); d=fwd(np.array(an[k],float)+np.array(dr[k]),hp,J['yaw'],J['roll'])-a; r.step(a,d,(.85*(1 if q else -1),0),t*2,k*1.7+q)
            out[t]=[r.p.copy() for r in R]
        ROP[q]=out
    O={}
    for k,T in SHK.items():
        fr=[]
        for t in T:
            row=[]
            for q,fi in enumerate((A,B)):
                J,P,kN,kF=pose(fi,t); i=math.floor(t*2)/2; u=(t-i)*2; st=[ribbon(ROP[q][i][m]*(1-u)+ROP[q][min(239.5,i+.5)][m]*u,w) for m,w in enumerate((17,15,30,26))]
                row.append(dict(s=fi.s,prims=[(int(p[0]),inv[int(p[1])],[float(v) for v in p[2:24]]+[0]*(24-len(p))) for p in P],strips=st,hip=J['hip'],hh=898-J['hip'][1],yaw=J['yaw'],roll=J['roll'],J={m:tuple(map(float,J[m])) for m in('hip','ch','sh','eN','wN','eF','wF','kN','aN','kF','aF','hd')}))
            fr.append(row)
        O[k]=dict(T=T,fr=fr)
    O['hits']=X['hits']; O['lands']=[p.lands() for p in X['P']]; pickle.dump(O,open('duel9k.pkl','wb')); print({k:len(v) for k,v in SHK.items()},sum(map(len,SHK.values())))
if __name__=='__main__': build()
