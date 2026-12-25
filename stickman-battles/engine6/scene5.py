from duel2d import *
# LASER (left, magenta) vs MIRROR (right, chrome). every blow falls on a beat of ELECTROSOULS
PB=.4689332
TH=dict(ref=.50,d1=1.10,d2=1.35,d3=1.60,cut=2.70,kick=3.45,c1=4.85,c2=5.35,c3=5.85,smash=6.35,fall=6.95,z1=8.40,z2=9.40,z3=10.40,j1=10.95,j2=11.50,k2=12.05,dome=13.05,fire=15.30,ball=16.85,fall2=17.75)
BT=dict(ref=1,d1=2,d2=2.5,d3=3,cut=5,kick=6.5,c1=9,c2=10,c3=11,smash=12,fall=13,z1=16.5,z2=18.5,z3=20.5,j1=21.5,j2=22.5,k2=23.5,dome=25,fire=31,ball=34,fall2=36)
G='13_17'
A=Fighter(1,250,[Seg(0,'144_07',-66,[(0,1.27),(.50,1.33),(.9,1.38),(1.7,1.44)]),
  Seg(1.72,'09_01',-81,[(1.72,.20),(2.40,.86)],bl=.12),
  Seg(2.36,'02_07',-72.7,[(2.36,.62),(2.56,1.12),(2.70,1.60),(2.80,1.78),(3.2,2.0)],bl=.12),
  Seg(3.45,G,-45,[(3.45,6.4),(4.3,7.2)],bl=.16),
  Seg(4.28,'144_07',-66,[(4.28,.95),(4.56,1.28),(5.9,1.44)],bl=.14),
  Seg(6.35,'90_12',-89,[(6.35,3.95),(6.43,4.02),(6.95,4.70),(7.03,4.80),(7.3,5.2)],bl=.05),
  Seg(7.35,'140_02',11.5,[(7.35,1.6),(7.9,2.25),(8.5,2.45),(8.9,3.3),(9.2,3.9),(9.5,4.0),(9.9,4.9),(10.05,5.1)],bl=.16),
  Seg(9.98,'144_07',-66,[(9.98,.95),(10.2,1.28),(10.5,1.36)],bl=.14),
  Seg(10.56,'09_01',-81,[(10.56,.25),(10.86,.60)],bl=.10),
  Seg(10.83,'144_20',-108,[(10.83,1.54),(10.95,1.655),(11.05,1.70),(11.50,2.13),(11.60,2.2)],bl=.10),
  Seg(11.60,'135_04',-76.5,[(11.60,4.45),(12.05,4.90),(12.25,4.97),(12.7,5.4)],bl=.16),
  Seg(12.70,G,-45,[(12.70,6.4),(14.05,7.4)],bl=.20),
  Seg(14.00,'74_07',145.7,[(14.00,1.30),(14.7,1.48),(15.1,1.55),(15.30,1.76),(16.9,2.2)],bl=.24),
  Seg(17.10,G,-45,[(17.10,6.3),(20,7.7)],bl=.35)],mat=RED,name='LASER')
B=Fighter(-1,-900,[Seg(0,'144_07',-66,[(0,1.26),(.5,1.30),(1.0,1.22),(1.10,1.34),(1.22,1.18),(1.35,1.34),(1.48,1.16),(1.60,1.34),(2.1,1.5)]),
  Seg(2.10,G,-45,[(2.10,6.4),(2.95,7.1)],bl=.16),
  Seg(2.95,'135_04',-76.5,[(2.95,4.42),(3.45,4.90),(3.62,4.97),(4.05,5.4)],bl=.10),
  Seg(4.05,G,-45,[(4.05,6.4),(5.95,8.05)],bl=.16),
  Seg(5.95,G,-45,[(5.95,8.35),(6.35,9.0),(6.55,9.1),(7.0,9.5)],bl=.12),
  Seg(7.00,G,-45,[(7.00,6.4),(8.40,7.4),(9.3,6.5),(9.4,6.5)],bl=.2),
  Seg(9.40,'144_07',-66,[(9.40,1.0),(9.65,1.25),(10.35,1.40)],bl=.16),
  Seg(10.40,G,-45,[(10.40,6.4),(12.05,7.4)],bl=.14),
  Seg(12.05,G,-45,[(12.05,6.5),(12.5,7.0)],bl=.10),
  Seg(12.55,'90_14',-89,[(12.55,2.30),(12.95,2.85),(15.2,3.3),(16.85,3.45)],bl=.18),
  Seg(16.85,'90_12',-89,[(16.85,3.95),(16.95,4.05),(17.75,4.70),(17.83,4.80),(18.3,5.2),(20,5.4)],bl=.05)],mat=STEEL,name='MIRROR')
hx=lambda F_,t:float(F_.at(t)[0,0])
def place(F_,t0,t1,x,kind='io',dy=0): F_.off=list(F_.off)+[(t0,t1,float(x-F_.at(t1)[0,0]),dy,kind)]
A.rx=[(.50,.45,.15),(3.45,.55,.22),(8.0,.12,.1),(9.0,.12,.1),(15.30,.05,.1)]
B.rx=[(1.10,.10,.08),(1.35,.10,.08),(1.60,.12,.08),(8.40,-.55,.24),(9.40,-.6,.26),(10.40,-.7,.28),(10.95,.45,.15),(11.50,.45,.15),(12.05,.6,.24)]
B.off=[]; place(B,-1,0,hx(A,0)+600)
A.off=[(.50,.8,-70,0,'out')]
XB=hx(B,1.6); place(B,1.8,2.1,XB)               # his image stays here, in the glass
CUTX=XB; place(A,1.75,2.66,XB-215)
place(B,2.2,2.9,XB+250); _k=min(('ftL','ftR'),key=lambda n:B.at(3.45)[J[n],0]); B.off.append((2.95,3.45,float(A.at(3.45)[J['chest'],0]+26-B.at(3.45)[J[_k],0]),0,'io')); KF1=_k
A.off.append((3.45,4.0,-230,0,'out')); place(A,4.0,4.4,hx(A,4.4))
AXC=hx(A,5.0)
A.lock=((13.95,17.4),); place(B,4.4,5.5,AXC+330)                       # gone into the mirrors
PANES=[(4.32,4.85,AXC+430,0,1.),(4.44,5.35,AXC+690,-40,1.),(4.56,5.85,AXC+350,-520,.92)]   # appear, broken, x, y, scale
_h=min(('haL','haR'),key=lambda n:B.at(6.35)[J[n],0]); B.off.append((5.86,6.33,float(A.at(6.30)[J['head'],0]+34-B.at(6.33)[J[_h],0]),0,'in')); HB=_h
B.lift=[(0,0),(4.5,0),(5.5,520),(5.86,520),(6.0,470),(6.33,70),(6.36,60),(6.6,0),(12.05,0),(16.85,0),(20,0)]
A.off.append((6.35,6.95,-190,140,'arc')); A.off.append((6.95,7.3,-40,0,'out'))
place(B,6.4,7.2,hx(A,8.0)+590)
B.off.append((8.40,8.75,-46,0,'out')); B.off.append((9.40,9.7,-46,0,'out')); B.off.append((10.40,10.7,-60,0,'out'))
place(A,8.6,10.0,hx(A,10.0))
place(A,10.5,10.9,hx(B,10.95)-205); A.off.append((11.02,11.46,70,0,'io')); B.off.append((10.95,11.2,40,0,'out')); B.off.append((11.50,11.8,50,0,'out'))
_k=max(('ftL','ftR'),key=lambda n:A.at(12.05)[J[n],0]); A.off.append((11.6,12.05,float(B.at(12.05)[J['chest'],0]-26-A.at(12.05)[J[_k],0]),0,'io')); KF2=_k
B.off.append((12.05,12.6,330,0,'out')); place(A,12.4,13.4,hx(A,12.2)-60)
AXD=hx(A,15.3); place(B,12.6,13.0,AXD+610)
B.off.append((16.85,17.75,120,150,'arc'))
def bp(F_,t,n): p=F_.at(t)[J[n]]; return (float(p[0]),float(p[1]))
def slow():     # the clock: every event sits on its beat; a short hold at each blow
    ks=sorted(BT,key=lambda k:BT[k]); an=[(TH[k],BT[k]*PB,k) for k in ks]; an=[(0.,0.,'')]+an+[(18.75,38.5*PB,'')]
    soft=('d1','d2','d3','dome','fire','fall','fall2'); X=[];Y=[]
    for (t0,v0,k0),(t1,v1,k1) in zip(an,an[1:]):
        X.append(v0);Y.append(t0)
        h=0 if k0=='' else .035 if k0 in soft else .16 if k0 in('smash','ball') else .085
        if h: X.append(v0+h);Y.append(t0+h*(.12 if k0 not in soft else .4))
        if k1=='smash' or k1=='ball': X.append(v1-(.34 if k1=='ball' else .17));Y.append(t1-(.13 if k1=='ball' else .11))
    X.append(an[-1][1]);Y.append(an[-1][0]); n=int(an[-1][1]*FPS); return [float(np.interp(i/FPS,X,Y)) for i in range(n)]
if __name__=='__main__':
    a,b,c=map(float,sys.argv[1].split(',')); L=list(np.arange(a,b,c)); cols=11; T=slow(); print(len(T)/60); d=np.diff(T)*60; print('speed',[round(float(d[i:i+15].mean()),2) for i in range(0,len(d),15)])
    s=skia.Surface(2420,240*((len(L)+cols-1)//cols)); cv=s.getCanvas(); cv.clear(skia.ColorWHITE)
    for i,t in enumerate(L):
        cv.save(); cv.clipRect(skia.Rect.MakeXYWH(220*(i%cols),240*(i//cols),218,240)); cv.translate(220*(i%cols)+110,240*(i//cols)+225); cv.scale(.17,.17); m=(hx(A,t)+hx(B,t))/2; cv.translate(-m,0); cv.drawLine(m-900,0,m+900,0,stroke((0,0,0),6)); draw_f(cv,B.at(t),STEEL,-1,[]); draw_f(cv,A.at(t),RED,1,[]); cv.restore(); text(cv,f'{t:.2f}|{hx(A,t):.0f},{hx(B,t):.0f}',220*(i%cols)+90,240*(i//cols)+14,16,(255,255,255),(60,60,60))
    s.makeImageSnapshot().save('/tmp/ref/d.png',skia.kPNG)
