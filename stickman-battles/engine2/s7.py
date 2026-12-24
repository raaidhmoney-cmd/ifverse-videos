from eng import *
t0=time.time(); FY=1530; bg,yy,xx=studio(FY,(.955,.985,1.0)); rr=random.Random(5)
WB=mat('wb',(.04,.33,.78),.05,0,1,1,5,.011,.97); WT=mat('wt',(.35,.80,1.0),.04,0,1,.6,5,.016,.88); WD=mat('wd',(.42,.82,1.0),.03,.12,1,.3,0,1.,.80); WS=mat('ws',(.10,.50,.92),.03,0,1,.4,5,.010,.62); YB=mat('yb',(1.,.66,.03),.10,0,1,1,1); YD=mat('yd',(.20,.15,.10),.2,0,.9,1,1); OBL=mat('obl',(.10,.55,1.),.2,.35,.9,0); YBL=mat('ybl',(1.,.72,.05),.2,.35,.9,0)
setenv((.98,1,1.02),(.50,.62,.74),(.02,.10,.18)); C=(600,640); R=318
LIGHTS[:]=[[C[0],C[1],160,1.1,.85,.25,260]]
# back glow
d=np.hypot(xx-C[0],yy-C[1]); t=np.exp(-(d/520)**2)[...,None]*.55; bg=bg*(1-t)+np.array([.55,.84,1.],np.float32)*t; bg=bg.astype(np.float32)
# OCEAN lifting the orb
OC=fig(dict(hip=(0,250),ch=(8,40),hd=(-34,-112),aN=((34,14),(150,-70),(196,-196),-1.35),aF=((-20,12),(-60,-112),(70,-240),-1.1),lN=((14,258),(120,380),(104,570),(66,20)),lF=((-10,256),(-110,390),(-150,570),(-20+80,20))),WB,WT,GOLD,EYEW,o=(330,940),s=1.0,face=1,look=-.75)
LO=layer(OC)
# THUNDER inside the orb, curled and struggling
TH=fig(dict(hip=(10,96),ch=(-14,-56),hd=(-6,-180),aN=((14,-70),(132,-112),(196,-40),.2),aF=((-44,-70),(-150,-20),(-196,-112),3.5),lN=((22,104),(126,130),(92,248),None),lF=((-4,100),(-110,170),(-60,276),None)),YB,YD,SIL,EYEW,o=(C[0]-2,C[1]+0),s=.86,face=1,look=.12)
ins=np.ones((H,W,3),np.float32)*np.array([.30,.70,.97],np.float32)
sh_=np.clip(d/R,0,1); depth=(1-sh_**2)**.5; ins*= (0.62+.52*np.clip(1-(yy-(C[1]-R))/(2*R),0,1))[...,None]; n1=fbm2(H,W,90,3); ca=(1-np.abs(2*n1-1))**10; ins+=ca[...,None]*np.array([.35,.45,.45])*1.0
def inner(c):
    for i in range(7):
        a=i/7*6.283+.3; bolt(c,C[0]+math.cos(a)*40,C[1]+math.sin(a)*40-40,C[0]+math.cos(a)*R*.93,C[1]+math.sin(a)*R*.93,rr,(255,214,40),(255,255,235),8,.4,.17,18)
glo=np.exp(-(np.hypot(xx-C[0],yy-C[1]+30)/200)**2)[...,None]*.55; ins=ins*(1-glo)+np.array([1,.96,.70])*glo; ins=ins.astype(np.float32)
over(ins,sk(inner)); LT=inkit(layer(TH),3); over(ins,LT)
def bub(c):
    for i in range(46):
        a=rr.uniform(0,6.28); q=R*.93*rr.random()**.5; x,y=C[0]+math.cos(a)*q,C[1]+math.sin(a)*q; r=rr.uniform(3,15)*(1.2-q/R); c.drawCircle(x,y,r,pt((255,255,255),70)); c.drawCircle(x,y,r,pt((255,255,255),210,1.8)); c.drawCircle(x-r*.35,y-r*.35,r*.22,pt((255,255,255),255))
over(ins,sk(bub))
# refraction: lens warp + surface ripple
wob=1+.018*np.sin(np.arctan2(yy-C[1],xx-C[0])*7+1)+.012*np.sin(np.arctan2(yy-C[1],xx-C[0])*12); RR=R*wob; u=d/RR; k=np.where(u<1,.80+.20*u**2.2,1.); n2=(fbm2(H,W,60,8)-.5)*22; n3=(fbm2(H,W,60,9)-.5)*22
wx=(C[0]+(xx-C[0])*k+n2*u**2).astype(np.float32); wy=(C[1]+(yy-C[1])*k+n3*u**2).astype(np.float32); ins=cv2.remap(ins,wx,wy,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
nz=np.sqrt(np.clip(1-u**2,0,1)); fr=(1-nz)**2.6; ins=ins*(1-.80*fr[...,None])+np.array([.02,.26,.62])*(.80*fr[...,None]); rim=np.exp(-((u-.955)/.022)**2); ins+=rim[...,None]*np.array([.42,.70,.85])*(.25+.75*np.clip(.5-(yy-C[1])/R*.7+(xx-C[0])/R*.2,0,1))[...,None]
def spec(c):
    p=skia.Path(); p.addArc(skia.Rect(C[0]-R*.86,C[1]-R*.86,C[0]+R*.86,C[1]+R*.86),212,40); c.drawPath(p,pt((255,255,255),200,20,6)); p2=skia.Path(); p2.addArc(skia.Rect(C[0]-R*.80,C[1]-R*.80,C[0]+R*.80,C[1]+R*.80),268,9); c.drawPath(p2,pt((255,255,255),235,22,5)); p3=skia.Path(); p3.addArc(skia.Rect(C[0]-R*.87,C[1]-R*.87,C[0]+R*.87,C[1]+R*.87),25,48); c.drawPath(p3,pt((210,245,255),150,13,6))
over(ins,sk(spec)); am=np.clip((1-u)*RR/1.6,0,1)[...,None]; ORB=np.dstack([ins*am,am]).astype(np.float32)
# rising water column, shaded like the orb
y0,y1=C[1]+R*.80,FY+16; tt=np.clip((yy-y0)/(y1-y0),0,1); cx0=C[0]+34+18*np.sin(tt*5+.6)
hw=62+74*(1-tt)**3.2+120*tt**6+7*np.sin(yy*.045+np.sin(xx*.02)*2)+4*np.sin(yy*.11+1); un=(xx-cx0)/hw; ins2=np.abs(un)<1; nn=np.sqrt(np.clip(1-un**2,0,1)); ang=np.arcsin(np.clip(un,-1,1))
q1=fbm2(700,1400,46,41,5,2.4); mu=((ang*190+tt*620+300)%1399).astype(np.float32); mv=((tt*560-ang*130+260)%699).astype(np.float32); hx=cv2.remap(q1,mu,mv,cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
ln=(1-np.abs(2*hx-1))**9; gxx=cv2.Sobel(hx,cv2.CV_32F,1,0,ksize=5)*.35
colw=np.stack([.10+.26*nn,.46+.30*nn,.86+.12*nn],-1)*(.72+.75*hx)[...,None]; colw+=ln[...,None]*np.array([.75,.85,.85])*.9; colw+=np.clip(gxx,0,1)[...,None]*np.array([.8,.95,1.]); colw+=(np.exp(-((un+.52)/.10)**2)*.55*(.4+hx))[...,None]; fr2=(1-nn)**2.2; colw=colw*(1-.7*fr2[...,None])+np.array([.02,.24,.60])*(.7*fr2[...,None])
al=np.clip((1-np.abs(un))*hw/2.,0,1)*np.clip((yy-y0)/6,0,1)*np.clip((y1-yy)/16,0,1); COL=np.dstack([colw*al[...,None],al]).astype(np.float32)*.96
LR1=COL
both=LR1.copy()
for L in(ORB,inkit(LO,3)): both=both*(1-L[...,3:])+L
over(bg,reflect(both,FY,yy,.55,360))
sd=np.zeros((H,W),np.float32)
for cx,w_,a_ in((205,110,.7),(470,115,.7),(600,330,.42)): sd=np.maximum(sd,a_*np.exp(-((xx-cx)/w_)**2-((yy-FY-6)/(12+w_*.07))**2))
bg*=(1-sd[...,None]*np.array([.80,.62,.45])); 
# puddle sheet
pu=np.clip(1-((xx-560)/620)**2-((yy-FY-46)/62)**2,0,1); pu=(np.clip(pu*5,0,1)*.40)[...,None]; bg=bg*(1-pu)+np.array([.35,.74,.98])*pu; bg=bg.astype(np.float32)
def rings(c):
    for x,y,r in((600,FY+40,200),(600,FY+40,300),(600,FY+40,410),(205,FY+18,90),(470,FY+18,95)): c.drawOval(skia.Rect(x-r,y-r*.13,x+r,y+r*.13),pt((255,255,255),200,3)); c.drawOval(skia.Rect(x-r,y-r*.13+4,x+r,y+r*.13+4),pt((20,110,190),110,2.4))
over(bg,sk(rings)); over(bg,inkit(LR1,2,(.03,.20,.42))); over(bg,G(np.dstack([ORB[...,:3]*0,ORB[...,3]*.22]),16)); over(bg,inkit(ORB,3,(.02,.16,.36))); over(bg,inkit(LO,3))
def foam(c):
    for i in range(170):
        a=rr.uniform(-3.05,-.09); q=abs(rr.gauss(0,1))*92+16; x,y=C[0]+44+math.cos(a)*q*1.9,FY+14+math.sin(a)*q*.62; r=rr.uniform(3,17)*(1-min(.75,q/330)); c.drawCircle(x,y,r+1.8,pt((20,104,190),150)); c.drawCircle(x,y,r,pt((236,250,255),250)); c.drawCircle(x-r*.2,y+r*.25,r*.62,pt((176,226,252),150))
over(bg,sk(foam))
# droplets as real SDF beads
pr=[]
for i in range(70):
    a=rr.uniform(0,6.28); q=rr.uniform(R*1.05,R*1.75); x,y=C[0]+math.cos(a)*q,C[1]+math.sin(a)*q
    if y>FY-20 or y<275 or (x<470 and y>760): continue
    r=rr.uniform(4,15); pr.append(cap((x,y,0),(x+math.cos(a)*r*.9,y+math.sin(a)*r*.9,0),r,r*.55,WD))
for i in range(0,len(pr),6): over(bg,inkit(layer(pr[i:i+6]),2,(.03,.22,.46)))
def fork(c):
    for a in(-.5,.25,3.5): bolt(c,C[0]+math.cos(a)*R,C[1]+math.sin(a)*R,C[0]+math.cos(a)*R*1.36,C[1]+math.sin(a)*R*1.36,rr,(255,196,20),(255,255,225),6,.3,.2,10)
over(bg,sk(fork))
for b in(bar(44,452,140,OBL,.52),bar(628,1036,140,YBL,.34,False)): over(bg,G(np.dstack([b[...,:3]*0,b[...,3]*.35]),10)); over(bg,inkit(b,3))
over(bg,sk(lambda c:(text(c,"OCEAN",132,226,44,(90,205,255),(0,88,196),0,8),text(c,"THUNDER",922,226,44,(255,214,60),(226,138,0),0,8),text(c,"WATER PRISON!",540,1770,88,(120,222,255),(0,92,214),-3,13))))
finish(bg,'img_ocean.png',.35,.97,1.05); print(time.time()-t0)
