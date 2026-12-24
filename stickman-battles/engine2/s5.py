from eng import *
t0=time.time(); FY=1560; rr=random.Random(9)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); C=(540,690); R=262; d=np.hypot(xx-C[0],yy-C[1]); th=np.arctan2(yy-C[1],xx-C[0])
# night sky -> storm blue, lit by corona
bg=np.stack([.018+.05*np.exp(-(d/900)**2),.030+.05*np.exp(-(d/900)**2),.075+.07*np.exp(-(d/1100)**2)],-1).astype(np.float32)
nb=fbm2(H,W,420,4,6,1.6); bg+=(np.clip(nb-.47,0,1)*2.2)[...,None]*np.array([.10,.10,.22])*(.4+np.exp(-(d/650)**2))[...,None]
def stars(c):
    for i in range(420):
        x,y=rr.uniform(0,W),rr.uniform(0,FY-60); r=rr.random()**4*2.6+.5; c.drawCircle(x,y,r,pt((225,235,255),rr.uniform(50,235)))
bg=bg.astype(np.float32); addl(bg,sk(stars),.9)
# corona: domain-warped streamers
P1=fbm2(720,2048,60,11,5); P2=fbm2(720,2048,26,12,5)
def polar(Pn,sc,sw): 
    u=((th/(2*math.pi)+.5)*2047); v=np.clip((d-R)*sc,0,719); return cv2.remap(Pn,(u+sw*v).astype(np.float32)%2047,v.astype(np.float32),cv2.INTER_LINEAR)
r1=np.clip((d-R)/R,0,9); n1=polar(P1,.35,.16); n2=polar(P2,.8,-.10)
ln=1+.9*np.sin(th*3+1.1)*.5+.6*np.sin(th*7+.4)*.4
cor=np.exp(-r1*3.0/np.clip(ln,.45,2))*(0.35+1.9*np.clip(n1-.32,0,1)*1.6)+np.exp(-r1*11)*1.35+np.exp(-r1*1.05)*.20*np.clip(n2*1.6-.35,0,2)
ray=np.clip(np.sin(th*13+n1*5)*.5+.5,0,1)**5; cor+=ray*np.exp(-r1*1.5)*.34
cor*=np.clip((d-R+6)/9,0,1)
bg+=(cor[...,None]*np.array([1.0,.60,.20])*1.15+np.clip(cor-.55,0,3)[...,None]*np.array([.7,.85,1.0]))
hz=np.exp(-(d/560)**2)[...,None]*np.array([.20,.10,.03]); bg+=hz; bg=bg.astype(np.float32)
# SUN fighter: plasma body, limbs bursting from behind the disc
setenv((1.,.72,.38),(.95,.45,.12),(.6,.25,.03),(1,.9,.6)); LIGHTS[:]=[]
PL=mat('pl',(1.,.42,.05),.2,0,.6,.5,6,.012); HOT=mat('hot',(1.,.66,.16),.2,.45,.8,.3,6,.02)
SU=fig(dict(hip=(0,150),ch=(0,-60),hd=(0,-292),aN=((60,-60),(330,-150),(420,-330),-1.2),aF=((-60,-60),(-330,-150),(-420,-330),-1.95),lN=((40,100),(60,130),(80,150),None),lF=((-40,100),(-60,130),(-80,150),None)),PL,HOT,HOT,EYEW,o=C,s=1.0,face=0)
LS=layer(SU); gl=np.dstack([LS[...,:3]*np.array([1,.55,.18],np.float32),LS[...,3]]); addl(bg,G(gl,60),1.0); addl(bg,G(gl,18),.7); over(bg,LS)
def flares(c):
    for i in range(90):
        a=rr.uniform(0,6.28); q=rr.uniform(R*1.1,R*2.4); x,y=C[0]+math.cos(a)*q,C[1]+math.sin(a)*q; l=rr.uniform(6,34); c.drawLine(x,y,x+math.cos(a)*l,y+math.sin(a)*l,pt((255,rr.randint(150,225),70),rr.uniform(120,255),rr.uniform(1.5,4.5)))
addl(bg,sk(flares))
# MOON disc: real cratered rock, back-lit
ROCK=mat('rock',(.20,.23,.32),.80,0,.05,1,0,.02)
setenv((.16,.19,.30),(.05,.06,.10),(.95,.60,.26),(.2,.24,.36)); LIGHTS[:]=[[C[0]-150,C[1]+420,420,.30,.46,.95,300]]
crat=[]; LM=layer([cap((C[0],C[1],0),(C[0]+1,C[1],0),R,R,ROCK)],zmax=R+4)
# crater relief on the disc (height map -> relight)
hm=(fbm2(H,W,40,31,6)-.5)*26
for i in range(46):
    a=rr.uniform(0,6.28);q=R*.93*rr.random()**.5; x,y=C[0]+math.cos(a)*q,C[1]+math.sin(a)*q; r=rr.random()**2.4*58+9; f=(1-(q/R)**2)**.5; ca,sa=math.cos(a),math.sin(a); dx,dy=xx-x,yy-y; e=np.hypot((dx*ca+dy*sa)/max(.25,f),(-dx*sa+dy*ca))/r
    hm+=np.where(e<1,-(1-e**2)*.9,0)*r*.35+np.exp(-((e-1.05)/.16)**2)*r*.13
gx,gy=cv2.Sobel(hm,cv2.CV_32F,1,0,ksize=3)/8,cv2.Sobel(hm,cv2.CV_32F,0,1,ksize=3)/8; sha=np.clip(1+(-gx*.35+gy*.95)*1.25,.25,2.2); LM[...,:3]*=sha[...,None]; over(bg,LM)
edge=np.exp(-np.abs(d-R)/3.2)*1.5+np.exp(-np.abs(d-R)/16)*.55; bg+=(edge*(.75+.5*np.sin(th*2+2.4)**2))[...,None]*np.array([1,.90,.70]); bg=bg.astype(np.float32)
# diamond-ring flare
dx,dy=C[0]+math.cos(-.72)*R,C[1]+math.sin(-.72)*R; e=np.hypot(xx-dx,yy-dy); fl=np.exp(-(e/26)**2)*2.2+np.exp(-e/70)*.8; fl+=np.exp(-np.abs(yy-dy)/3.2)*np.exp(-np.abs(xx-dx)/210)*1.1+np.exp(-np.abs(xx-dx)/2.6)*np.exp(-np.abs(yy-dy)/150)*.8; bg+=fl[...,None]*np.array([1,.95,.86]); bg=bg.astype(np.float32)
# sea floor + reflection of the eclipse
sea=yy>FY; src=np.clip(2*FY-yy,0,H-1); amp=(yy-FY)/360*46+4; nn=fbm2(H,W,46,21,5,3.2); wx=(xx+(nn-.5)*amp*3.2).astype(np.float32); wy=(FY-(yy-FY)*2.45+(nn-.5)*amp*2.2).astype(np.float32); rf=cv2.remap(bg,wx,wy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
gn=np.clip(1-(yy-FY)/470,0,1); wa=np.array([.008,.03,.08]); hl=np.clip((nn-.60)*6,0,1)**2; w=rf*(.40+.35*gn)[...,None]*np.array([.75,.85,1.0])+wa+(hl*np.exp(-(np.abs(xx-540)/300)**2)*.40)[...,None]*np.array([1,.62,.28]); m=np.clip((yy-FY)/3,0,1)[...,None]; bg=(bg*(1-m)+w*m).astype(np.float32)
# MOON + OCEAN heroes, rim-lit by the ring
setenv((.42,.48,.66),(.10,.13,.24),(1.15,.66,.26),(.9,.95,1.1)); LIGHTS[:]=[[540,900,60,1.0,.62,.28,330],[540,1500,420,.25,.42,.75,520]]
MO=mat('mo',(.74,.79,.92),.08,0,1,1,1); MD=mat('md',(.17,.22,.46),.12,0,1,1,1); WB=mat('wb',(.03,.27,.70),.05,0,1,1,5,.012); WT=mat('wt',(.22,.62,.95),.05,0,1,.8,5,.016)
A=layer(fig(dict(hip=(0,235),ch=(-6,30),hd=(-10,-122),aN=((30,6),(116,-120),(74,-262),-1.62),aF=((-40,6),(-128,-116),(-92,-262),-1.52),lN=((16,240),(140,330),(150,560),(62,18)),lF=((-12,240),(-120,390),(-230,560),(40,20))),MO,MD,GOLD,EYEB,o=(330,1010),s=.94,face=1,look=-.5))
B=layer(fig(dict(hip=(0,235),ch=(6,30),hd=(10,-122),aN=((36,6),(150,40),(232,-84),-.9),aF=((-30,6),(-116,-120),(-74,-262),-1.52),lN=((14,240),(104,366),(140,560),(60,18)),lF=((-16,240),(-98,370),(-84,560),(-60,18))),WB,WT,GOLD,EYEW,o=(752,1010),s=.94,face=-1,look=.5))
both=A*(1-B[...,3:])+B; r=np.zeros_like(both); n=H-FY; r[FY:]=both[FY-n:FY][::-1]*(np.clip(1-np.arange(n)/340,0,1)[:,None,None]*.5); r=cv2.remap(G(r,2),wx,yy,cv2.INTER_LINEAR); over(bg,r)
# twin power beams holding the moon in place
def beam(c):
    for x0,x1,col in((302,470,(150,190,255)),(780,610,(40,150,255))):
        for w_,a_,b_ in((60,60,26),(30,120,12),(12,235,3)):
            c.drawLine(x0,744,x1,C[1]+R*.80,pt(col if w_>12 else (240,250,255),a_,w_,b_))
addl(bg,sk(beam),1.0)
for L in(A,B): over(bg,inkit(L,3,(.01,.015,.035)))
# splash crown
SP=mat('sp',(.20,.55,.95),.04,0,1,.4,0,1.,.8); pr=[]
for cx in(130,480,672,895):
    for i in range(15):
        a=rr.uniform(-2.6,-.5); q=rr.uniform(16,84); x,y=cx+math.cos(a)*q*1.1,FY+6+math.sin(a)*q; r=rr.uniform(3,9); pr.append(cap((x,y,30),(x-math.cos(a)*r*1.6,y-math.sin(a)*r*1.6,30),r,r*.4,SP))
for i in range(0,len(pr),15): over(bg,layer(pr[i:i+15]))
def ringsf(c):
    for cx in(130,480,672,895):
        for q in(46,84): c.drawOval(skia.Rect(cx-q,FY+14-q*.15,cx+q,FY+14+q*.15),pt((190,225,255),150,2.6))
over(bg,sk(ringsf))
# 99% meter
SB=mat('sbar',(1.,.60,.08),.2,.6,.9,0); b=bar(90,990,150,SB,.985); over(bg,G(np.dstack([b[...,:3]*0,b[...,3]*.5]),14)); addl(bg,G(np.dstack([b[...,:3]*np.array([1,.5,.1],np.float32)*(b[...,:1]>.5),b[...,3]]),22),.6); over(bg,inkit(b,3))
def crack(c):
    for x,y,a in((860,150,.3),(860,150,2.4),(860,150,-1.0),(860,150,4.2),(905,140,.9)):
        q=skia.Path(); q.moveTo(x,y)
        for i in range(4): x+=math.cos(a)*18+rr.uniform(-8,8); y+=math.sin(a)*9+rr.uniform(-5,5); q.lineTo(x,min(172,max(128,y)))
        c.drawPath(q,pt((10,8,14),255,5)); c.drawPath(q,pt((255,248,225),255,2))
over(bg,sk(crack)); over(bg,sk(lambda c:(text(c,"99%",540,268,88,(255,244,190),(255,138,10),0,12,white=False),text(c,"ECLIPSE!",540,1790,104,(205,225,255),(84,120,232),-3,13))))
finish(bg,'img_sun.png',.30,.90,1.03,.35); print(time.time()-t0)
