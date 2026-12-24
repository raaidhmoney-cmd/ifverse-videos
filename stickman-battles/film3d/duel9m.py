# the second exchange: ice barrage, the burning quake, the ice blade
from duel9 import *
def fight():
    A=F('ff',1,x=224,h=192,le=.16,nx=96,ny=-26,fx=10,fy=-60,hd=.2,N=300,F=130); B=F('if',-1,x=800,h=186,le=.22,nx=70,ny=-30,fx=40,fy=-20,hd=.0,N=742,F=900); O=300
    k=lambda f,t,**v: f.key(O+t,**v)
    for f_,v in((A,dict(x=224,h=192,le=.16,nx=96,ny=-26,fx=10,fy=-60,hd=.2)),(B,dict(x=800,h=186,le=.22,nx=70,ny=-30,fx=40,fy=-20,hd=.0,sw=20))): f_.key(O,**v)
    k(B,3.5,x=808,h=206,le=-.10,nx=70,ny=10,fx=-60,fy=100); k(B,6.5,x=792,h=188,le=.36,nx=-10,ny=0,fx=182,fy=24); k(B,9,x=800,h=202,le=-.06,nx=-50,ny=104,fx=90,fy=0); k(B,11.5,x=792,h=188,le=.36,nx=182,ny=22,fx=0,fy=-20); k(B,14.2,x=800,h=204,le=-.06,nx=90,ny=10,fx=-54,fy=106); k(B,17,x=790,h=182,le=.38,nx=0,ny=-10,fx=180,fy=-2); k(B,22,x=806,h=202,le=.04,nx=90,ny=30,fx=40,fy=20); k(B,27.6,x=812,h=150,le=.28,nx=20,ny=-60,fx=-20,fy=-60); k(B,32.6,x=850,h=378,le=.10,nx=60,ny=110,fx=40,fy=110,hd=.4); k(B,38,x=880,h=164,le=.36,nx=60,ny=-50,fx=20,fy=-50,hd=.0,sw=40)
    B.step('N',O+28.8,O+37.4,818,0,z=0).step('F',O+28.8,O+38,980,0,z=0); B.ft['N'][-1]=(O+28.8,O+37.4,818,330,0); B.ft['F'][-1]=(O+28.8,O+38,980,330,0)
    k(B,41,x=880,h=208,le=.04,nx=88,ny=20,fx=40,fy=0,sw=70); k(B,44.5,x=876,h=212,le=.02,nx=92,ny=30,sw=86,hd=.05); k(B,48,x=862,h=214,le=-.08,nx=10,ny=130,fx=60,fy=30,sw=128); k(B,50.2,x=838,h=184,le=.40,nx=164,ny=4,fx=-40,fy=0,sw=2); k(B,51.8,x=832,h=182,le=.44,nx=120,ny=-80,sw=-50); k(B,54,x=850,h=202,le=.02,nx=-30,ny=70,fx=60,fy=20,sw=118); k(B,56,x=834,h=194,le=.24,nx=112,ny=64,fx=-10,fy=0,sw=24); k(B,58.4,x=831,h=193,le=.26,nx=112,ny=62,sw=26); k(B,61,x=838,h=204,le=-.04,nx=50,ny=104,fx=20,fy=20,sw=82); k(B,63.6,x=860,h=192,le=.26,nx=84,ny=30,fx=60,fy=-50,sw=100,hd=.45); k(B,65,x=880,h=190,le=.34,nx=92,ny=20,sw=100,hd=.45); k(B,70,x=930,h=172,le=.42,nx=80,ny=-40,fx=30,fy=-60,sw=-20,hd=.2)
    B.step('N',O+45.6,O+48.6,762,24).step('F',O+49.4,O+52.6,922,14).step('N',O+64,O+71,858,3).step('F',O+63.8,O+71,1038,3)
    k(B,74,x=926,h=222,le=-.06,nx=60,ny=130,fx=50,fy=132,hd=-.2,sw=90); k(B,77.4,x=912,h=140,le=.60,nx=110,ny=-104,fx=100,fy=-104,hd=.1,sw=-30); k(B,82,x=912,h=144,le=.56,nx=108,ny=-100,fx=100,fy=-100); k(B,90,x=908,h=208,le=.10,nx=90,ny=20,fx=40,fy=10,hd=.0); k(B,96,x=908,h=208,le=.10)
    k(A,4,x=226,h=200,le=.10,nx=100,ny=-10,fx=50,fy=30,hd=.0); k(A,8.5,x=258,h=184,le=.46,nx=90,ny=-40,fx=-50,fy=0,hd=-.1); k(A,12.4,x=330,h=112,le=.98,nx=50,ny=-60,fx=-30,fy=-20,hd=-.5); k(A,13.4,x=342,h=114,le=.94,hd=-.45); k(A,15.4,x=372,h=184,le=.36,nx=60,ny=-20,fx=-60,fy=40,hd=-.1); k(A,17.6,x=402,h=192,le=.26,nx=30,ny=-40,fx=176,fy=52,hd=.0); k(A,18.6,x=408,h=192,le=.24,fx=172,fy=54); k(A,21,x=432,h=136,le=.42,nx=60,ny=-60,fx=10,fy=-70); k(A,25,x=470,h=440,le=.26,nx=60,ny=20,fx=-20,fy=130,roll=0); k(A,28.6,x=498,h=372,le=.50,nx=40,ny=0,fx=-30,fy=150,roll=0); k(A,31,x=510,h=128,le=.86,nx=60,ny=-30,fx=62,fy=-170,hd=-.2); k(A,36,x=510,h=126,le=.84,nx=62,ny=-30,fx=62,fy=-168,hd=-.35); k(A,41,x=508,h=196,le=.18,nx=96,ny=-10,fx=40,fy=20,hd=.0); k(A,47,x=512,h=200,le=.10,nx=100,ny=10,fx=50,fy=24)
    A.step('N',O+5,O+9,372,40).step('F',O+8.6,O+12,236,40).step('N',O+12.8,O+16.2,488,50).step('F',O+15.4,O+18.4,326,40).step('N',O+21.8,O+31,616,330).step('F',O+21.6,O+31,404,360)
    k(A,50.2,x=486,h=178,le=-.66,nx=60,ny=20,fx=20,fy=40,hd=-.4); k(A,51.4,x=486,h=178,le=-.64); k(A,53.4,x=488,h=190,le=-.16,nx=90,ny=40,fx=20,fy=20,hd=-.1); k(A,56,x=500,h=200,le=.10,nx=104,ny=108,fx=-30,fy=-10,hd=.0); k(A,58.4,x=493,h=194,le=.06,nx=100,ny=106,fx=-40,fy=-10); k(A,61,x=520,h=188,le=.16,nx=110,ny=90,fx=-60,fy=0); k(A,63.6,x=630,h=178,le=.40,nx=60,ny=60,fx=150,fy=-22,hd=.05); k(A,65,x=640,h=178,le=.42,nx=60,ny=58,fx=154,fy=-20); k(A,70,x=650,h=202,le=.12,nx=96,ny=10,fx=50,fy=10)
    A.step('F',O+47.6,O+50.2,346,24).step('N',O+59.8,O+62.9,748,30).step('F',O+61.4,O+64.4,540,20)
    k(A,76,x=664,h=196,le=.14,nx=96,ny=10); k(A,78.6,x=656,h=230,le=-.20,nx=100,ny=90,fx=60,fy=100,hd=-.6); k(A,82,x=580,h=360,le=-.50,nx=110,ny=100,fx=90,fy=120,hd=-.5); k(A,88,x=370,h=170,le=.30,nx=60,ny=-60,fx=30,fy=-60,hd=.2); k(A,92,x=296,h=150,le=.50,nx=60,ny=-110,fx=20,fy=-70,hd=.3); k(A,96,x=284,h=158,le=.44,nx=60,ny=-100,fx=20,fy=-66,hd=.1)
    A.step('N',O+77.8,O+87.6,450,240).step('F',O+77.8,O+88,250,260).step('N',O+88,O+93,374,2).step('F',O+88.2,O+93,184,2)
    return dict(P=[A,B],hits=[(312.6,'miss'),(317.6,'melt2'),(331,'quake'),(350.2,'slash'),(356,'clang'),(363.6,'gut'),(377.6,'erupt'),(388,'skid')],n=396)
SHK=dict(M1=tl((300.5,311.4,13),(311.4,313.6,11),(313.6,317.2,5),(317.2,318.6,7)),M2=tl((318.6,330.6,14),(330.6,332.4,9),(332.4,339,9)),M3=tl((339,344.6,10),(344.6,349.2,5),(349.2,351.8,10)),M4=tl((351.8,355.8,5),(355.8,357.8,15),(357.8,363.4,6),(363.4,365.2,11),(365.2,371,7)),M5=tl((372,377.4,7),(377.4,380.4,12),(380.4,394,16)))
def build(fight=fight,SHK=SHK,out='duel9m.pkl',rng=(292,396),wd=.85):
    X=fight(); A,B=X['P']; ROP={}
    for q,fi in enumerate((A,B)):
        s=fi.s; R=[Rope(12,150),Rope(11,118),Rope(12,170),Rope(11,140)]; ot={}
        for t in np.arange(rng[0],rng[1],.5):
            J,_,_,_=pose(fi,max(0,t)); hx,hy=J['hd']; hp=J['hip']; an=[(hx-s*46,hy-16,10),(hx-s*46,hy-13,4),(hp[0]-s*20,hp[1]-4,14),(hp[0]-s*20,hp[1]-2,-8)]; dr=[(-s*.98,-.1,.1),(-s*.95,.2,0),(-s*.8,.5,.1),(-s*.8,.4,-.1)]
            for k,r in enumerate(R): a=fwd(np.array(an[k],float),hp,J['yaw'],J['roll']); d=fwd(np.array(an[k],float)+np.array(dr[k]),hp,J['yaw'],J['roll'])-a; r.step(a,d,(-s*wd,0),t*2,k*1.7+q)
            ot[t]=[r.p.copy() for r in R]
        ROP[q]=ot
    O={}
    for k,T in SHK.items():
        fr=[]
        for t in T:
            row=[]
            for q,fi in enumerate((A,B)):
                J,P,kN,kF=pose(fi,t); i=math.floor(t*2)/2; u=(t-i)*2; st=[ribbon(ROP[q][i][m]*(1-u)+ROP[q][min(rng[1]-.5,i+.5)][m]*u,w) for m,w in enumerate((17,15,30,26))]
                row.append(dict(s=fi.s,prims=[(int(p[0]),inv[int(p[1])],[float(v) for v in p[2:24]]+[0]*(24-len(p))) for p in P],strips=st,hip=J['hip'],hh=898-J['hip'][1],yaw=J['yaw'],roll=J['roll'],J={m:tuple(map(float,J[m])) for m in('hip','ch','sh','eN','wN','eF','wF','kN','aN','kF','aF','hd')}))
            fr.append(row)
        O[k]=dict(T=T,fr=fr)
    O['hits']=X['hits']; O['lands']=[p.lands() for p in X['P']]; pickle.dump(O,open(out,'wb')); print(out,{k:len(v) for k,v in SHK.items()},sum(map(len,SHK.values())))
if __name__=='__main__':
    import duel9 as _d; build(); build(_d.fight,dict(I0=tl((0,2.2,30))),'duel9i.pkl',(-10,6))
