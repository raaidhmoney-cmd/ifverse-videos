exec(open('/home/claude/studio/usb9/fxlib.py').read().replace('from met6 import *','from met9 import *')); exec(open('/home/claude/studio/usb9/draw6.py').read().replace('from fxlib import *','').split('def crumbs')[0])
exec(open('/home/claude/studio/usb9/power9.py').read()); exec(open('/home/claude/studio/usb9/common9.py').read())
N=int(round(TOT*FPS)); NS=int(os.environ.get('NS','4'))
def wp(M_,s,u): g,a=M_.wpn(s); a=math.radians(a); return (g[0]+math.cos(a)*u,g[1]+math.sin(a)*u)
def jt(M_,s,n): p=M_.at(s)[J[n]]; return (float(p[0]),float(p[1]))
def hip(M_,s): return jt(M_,s,'hip')
mid=lambda a,b,u=.5:(a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u)
def hc(M_,s): p=M_.at(s); n,h=p[J['neck']],p[J['head']]; L=math.hypot(h[0]-n[0],h[1]-n[1]) or 1; k=64*M_.sc; return (float(n[0]+(h[0]-n[0])/L*k),float(n[1]+(h[1]-n[1])/L*k))
def striker(M_,s,kinds):
    p=M_.at(s); f=M_.st(s)['f']; b=max(kinds,key=lambda k:f*p[J[k],0]); return b,(float(p[J[b],0]),float(p[J[b],1]))
# ---------- the clones: each one is a real body that comes in, strikes and goes up in smoke
CL=[]
for i,(th,ps_,sd,re_) in enumerate(CLN[:-1]):
    f=-sd; tg=jt(G,th,'chest') if re_=='dbl' else hc(G,th); M_=Man('c%d'%i,0,None,(0,-30),.95); air=ps_ in('round_','kneeh','axeh','upp'); y=(320 if ps_!='upp' else 300) if air else None; w_=dict(cross='box',round_='roundw',body='bodyw',kneeh='fknee',jab='box',axeh='axek',hook='hookw',upp='uppw')[ps_]
    kinds=FT if ps_ in('round_','axeh') else KN if ps_=='kneeh' else HA
    def mk(dx,dy): M_.K.clear(); M_.k(th-.17,w_,tg[0]+sd*430+dx,(y+90+dy) if air else (None if ps_=='upp' else 330),f=f); M_.k(th,ps_,tg[0]+sd*180+dx,(y+dy) if air else None,e='in',f=f); M_.k(th+.10,ps_,tg[0]+sd*174+dx,(y+dy) if air else None,f=f)
    mk(0,0); q=striker(M_,th,kinds)[1]; mk(tg[0]+sd*(46 if re_!='dbl' else 40)-q[0],(q[1]-tg[1]) if air else 0); CL.append((th,M_,sd))
RING=[]
for i,(dx,ps_) in enumerate(((-430,'low'),(410,'box'),(-700,'iai'),(690,'smk2'))): M_=Man('r%d'%i,0,None,(0,-30),.95); M_.k(13,ps_,-165+dx,None,f=1 if dx<0 else -1); M_.k(16,ps_,-165+dx,None,f=1 if dx<0 else -1); RING.append((14.06+.10*i,15.0+.125*i-.13,M_))
# ---------- what happens when
RC=[(1010,700),(1330,560)]          # marble columns he is thrown through
_x=[(s_,hip(N_,s_)[0]) for s_ in np.arange(6.5,7.05,.004)]; RCT=[next(s_ for s_,x in _x if x>cx-70) for cx,_ in RC]
gnd=lambda x:(x,-14.)
con=lambda s:mid(striker(N_,s,HA)[1],striker(G,s,HA)[1])
HITS=[(.30,hc(G,.30),2.0,'L',0),(2.44,gnd(wp(G,2.46,320)[0]),1.0,'F',-90),(2.96,hc(G,2.96),1.6,'L',0),(3.36,hc(G,3.36),1.0,'L',0),(3.54,hc(G,3.54),1.05,'L',0),(3.72,jt(G,3.72,'chest'),1.1,'L',0),(3.92,hc(G,3.92),1.2,'L',10),(4.12,hc(G,4.12),1.9,'L',-75),(4.50,striker(N_,4.5,HA)[1],.7,'F',180),(5.06,mid(hc(N_,5.06),hc(G,5.06)),1.7,'F',180),(5.62,gnd(hc(N_,5.62)[0]),1.7,'F',-90),(6.04,gnd(hc(N_,6.04)[0]),1.9,'F',-90)]+[(RCT[i],(RC[i][0]-60,hip(N_,RCT[i])[1]),1.3,'F',0) for i in(0,1)]+[
 (8.06,hc(G,8.06),1.7,'L',0),(8.40,jt(G,8.40,'chest'),1.0,'L',0),(8.62,jt(G,8.62,'chest'),1.0,'L',190),(8.84,jt(G,8.84,'chest'),1.1,'L',-30),(9.04,jt(G,9.04,'chest'),1.4,'L',150),(9.80,gnd(hc(G,9.8)[0]-90),1.8,'F',-90),(11.16,(-818,-330),1.7,'F',180),(12.90,gnd(hip(N_,12.90)[0]),1.7,'F',-90),(13.62,gnd(wp(G,13.62,330)[0]),1.3,'F',-90)]+[(q[0],jt(G,q[0],'chest') if q[3]=='dbl' else hc(G,q[0]),.95,'L',180 if q[2]>0 else 0) for q in CLN[:-1]]+[(15.92,hc(G,15.92),1.8,'L',180),(16.48,gnd(-150),1.4,'F',-90),(16.54,jt(N_,16.54,'chest'),1.4,'F',-60),
 (17.30,hc(N_,17.30),1.2,'F',0),(17.54,hc(N_,17.54),1.3,'F',0),(17.76,jt(N_,17.76,'chest'),1.3,'F',0),(18.02,hc(N_,18.02),2.0,'F',-78),(18.78,jt(N_,18.78,'chest'),1.9,'F',88),(19.02,gnd(1230),2.2,'F',-90),(19.52,gnd(1215),1.3,'F',-90),(22.30,con(22.30),2.5,'B',-90)]+[(q,hc(G,q) if i%2==0 else hc(N_,q),.85,'L' if i%2==0 else 'F',180 if i%2==0 else 0) for i,q in enumerate(ORA)]+[(24.26,mid(hc(N_,24.26),hc(G,24.26)),2.4,'B',-90),(26.64,mid(jt(N_,26.64,'chest'),jt(G,26.64,'chest')),2.4,'L',180)]
HITS=[(a,(b[0]-math.cos(math.radians(e))*(44 if b[1]<-40 and a not in(5.06,11.16,22.30,24.26,26.64) else 0),b[1]-math.sin(math.radians(e))*(34 if b[1]<-40 and a not in(5.06,11.16,22.30,24.26,26.64) else 0)),c,d,e) for a,b,c,d,e in HITS]; HITS.sort(key=lambda h:h[0]); NEG=(24.26,26.64)

# ---------- camera (fight time): a shot list
_g=np.arange(0,TEND+.1,1/60.)
def box(s,w='NG',pad=120):
    P_=[]
    for ch in w: p=(N_ if ch=='N' else G).at(s); P_+=[(p[:,0].min()-pad,p[:,1].min()-pad-30),(p[:,0].max()+pad,p[:,1].max()+pad*.5)]
    a=np.array(P_); return a[:,0].min(),a[:,0].max(),a[:,1].min(),a[:,1].max()
def frm(b,mn=560,up=0): w=max(mn,b[1]-b[0]); h=max(mn*1.2,b[3]-b[2]); z=min(1080/w,1380/h); return (b[0]+b[1])/2,(b[2]+b[3])/2-up/z,z
B2=lambda pad,mn=600,up=0:(lambda s:frm(box(s,'NG',pad),mn,up)); BN=lambda pad,mn=560,up=0:(lambda s:frm(box(s,'N',pad),mn,up)); BG=lambda pad,mn=560,up=0:(lambda s:frm(box(s,'G',pad),mn,up)); FX=lambda x,y,z,dz=0,s0=0:(lambda s:(x,y,z*(1+dz*(s-s0))))
FN=lambda z,dx=0:(lambda s:(hc(N_,s)[0]+dx,hc(N_,s)[1]+60/z,z)); FG=lambda z,dx=0:(lambda s:(hc(G,s)[0]+dx,hc(G,s)[1]+60/z,z))
_L=min(CLN,key=lambda q:q[0])
SHOTS=[(.60,B2(95,640)),(1.05,BG(150,620)),(1.50,BG(130,640)),(2.60,B2(75,760)),(3.28,B2(75,620)),(4.30,B2(48,500)),(4.95,B2(26,430)),(6.42,B2(70,760)),(7.14,lambda s:(hip(N_,min(s,7.02))[0]-60,-330,1.02)),(7.90,lambda s:B2(60,540)(max(s,7.36))),(8.27,B2(60,600)),(9.14,FX(140,-340,1.06)),(9.58,B2(60,640)),(9.90,BG(150,820)),(10.15,FX(-560,-420,.72)),(11.02,BN(170,640)),(11.14,BG(150,620)),(11.64,B2(110,900)),(12.38,B2(80,760)),(13.05,B2(70,760)),(13.60,B2(60,700)),(14.03,BG(120,600)),(14.98,FX(-165,-330,.80,.16,14.03)),(16.08,BG(150,760)),(16.44,BG(80,520)),(16.95,B2(70,800)),(18.12,B2(48,560)),(18.92,B2(80,760)),(20.02,B2(80,760)),(20.68,FG(2.05,60)),(21.36,lambda s:(hip(N_,s)[0]-60,lerp(-330,-640,smooth(20.75,21.3,s)),lerp(1.35,.72,smooth(20.75,21.3,s)))),(21.82,lambda s:(hip(G,s)[0]+40,lerp(-420,-640,smooth(21.36,21.7,s)),lerp(1.1,.74,smooth(21.36,21.7,s)))),(22.56,FX(1530,-640,.60)),(23.14,B2(40,470)),(23.52,FX(1540,-640,.62,.12,23.14)),(23.90,B2(30,430)),(24.46,B2(24,400)),(24.72,B2(130,800)),(25.05,BN(150,620)),(25.46,BG(150,620)),(25.82,BG(90,560)),(26.18,BN(90,560)),(26.72,B2(120,760)),(27.30,BN(150,640)),(27.66,B2(115,760)),(28.32,FG(1.75,30)),(28.74,FN(2.05,40)),(TEND+1,BG(125,600))]
CUTS=[1.05,2.60,4.30,4.95,7.14,8.27,9.14,9.58,9.90,10.15,11.02,11.14,13.60,14.03,14.98,16.44,18.12,20.02,20.68,21.36,21.82,22.56,23.14,23.52,24.46,24.72,25.05,25.46,25.82,26.18,26.72,27.30,27.66,28.32,28.74]
_c=[]
for s in _g: x,y,z=next(f for e,f in SHOTS if s<e)(s); z=min(2.2,z); y=min(y,-(1400-960)/z); _c.append((x,y,math.log(z)))
_c=np.array(_c); from scipy.ndimage import gaussian_filter1d as _gf
_e=np.searchsorted(_g,[0]+CUTS+[_g[-1]+1])
for a_,b_ in zip(_e,_e[1:]):
    for j,sg in((0,3.6),(1,3.6),(2,6.)): _c[a_:b_,j]=_gf(_c[a_:b_,j],sg,mode='nearest')
def _ci(s):
    i=min(len(_g)-2,max(0,int(s*60))); u=s*60-i; c=next((c for c in CUTS if _g[i]<c<=_g[i+1]+1e-9),None)
    if c is not None: u=0. if s<c else 1.
    q=_c[i]*(1-u)+_c[i+1]*u; return q[0],q[1],math.exp(q[2])
CLOSE=[(.04,.27,.38,.58,1.42,lambda s:mid(hc(G,.30),hc(N_,min(s,.40)),.42),-4),(3.84,3.90,3.98,4.06,2.1,lambda s:hc(G,s),4),(4.44,4.52,4.80,4.94,2.5,lambda s:mid(striker(N_,4.5,HA)[1],hc(G,4.6),.35),-5),(7.98,8.04,8.12,8.24,1.8,lambda s:hc(G,s),5),(15.86,15.92,15.98,16.08,1.8,lambda s:hc(G,s),-5),(17.48,17.54,17.62,17.70,1.9,lambda s:hc(N_,s),4),(18.70,18.78,18.84,18.92,1.35,lambda s:mid(hc(G,s),hc(N_,s)),-7),(12.44,12.52,12.60,12.70,1.2,lambda s:hip(N_,s),5)]
VTH={h[0]:vt(h[0])+.0005 for h in HITS}; VF=lambda th:int(math.ceil(vt(th)*60-1e-6))
def cam(t,s):
    x,y,z=_ci(s); ro=1.5*math.sin(t*1.1)+.6*math.sin(t*2.7); sx=sy=0.
    for a0,a1,b0,b1,zz,fn,rr in CLOSE:
        q=smooth(a0,a1,s)*(1-smooth(b0,b1,s))
        if q>0: p=fn(s); x=lerp(x,p[0],q); y=lerp(y,p[1],q); z=math.exp(lerp(math.log(z),math.log(zz),q)); ro+=rr*q
    for th,_,st_,_,an in HITS:
        d=t-VTH[th]
        if 0<=d<.6: e=22*st_*math.exp(-d/.10); a=math.radians(an); k=math.cos(d*78); sx+=e*(math.cos(a)*k+.4*math.sin(d*97+th)); sy+=e*(math.sin(a)*k+.4*math.cos(d*85+th)); ro+=e*.035*math.sin(d*72); z*=1+.0016*e
    for a_,b_,g_ in((9.82,10.3,8),(11.2,12.3,4),(16.45,17.0,9),(20.9,21.36,6),(21.36,21.82,7),(22.3,24.2,3),(25.46,26.6,3)):
        if a_<s<b_: sx+=g_*math.sin(t*131); sy+=g_*math.cos(t*113)
    y=min(y,-(1400-960)/z) if z<1.6 else y
    return x,y,z,sx,sy,ro
def hud(cv,s):
    def lev(ks_):
        v=g=1.
        for tm,dv in ks_:
            if s>=tm: v-=dv; g-=dv*smooth(tm+.2,tm+.5,s)
        return max(0,v),max(0,g)
    a,ag=lev([(5.06,.07),(5.62,.08),(6.04,.09),(12.90,.08),(16.54,.07),(17.30,.03),(17.54,.04),(17.76,.04),(18.02,.07),(18.78,.08),(19.02,.05)]+[(q,.01) for q in ORA[1::2]]+[(24.26,.07)]); b,bg=lev([(.30,.06),(2.96,.05),(3.36,.02),(3.54,.02),(3.72,.03),(3.92,.03),(4.12,.05),(8.06,.05),(8.40,.03),(8.62,.03),(8.84,.03),(9.04,.05)]+[(q[0],.018) for q in CLN[:-1]]+[(15.92,.06)]+[(q,.01) for q in ORA[::2]]+[(24.26,.07),(29.42,1.)])
    bar(cv,40,490,170,a,ag,(134,40,236),False,0); bar(cv,590,1040,170,b,bg,(250,130,14),True,0); text(cv,'NINJA',112,232,40,(104,24,200),(255,255,255)); text(cv,'GLADIATOR',914,232,40,(214,92,0),(255,255,255))
AN=[(0,.8),(.35,.9),(.8,.2),(2.7,.2),(2.96,.8),(3.3,.5),(4.12,1.),(4.6,.2),(7.3,0),(8.0,.4),(8.3,1.2),(9.1,1.2),(9.6,.2),(11.6,.4),(12.4,.2),(13.5,0),(15.8,0),(15.9,1.),(16.3,.3),(19.,0),(20.6,0),(21.0,1.4),(24.2,1.),(24.6,.4),(25.4,.6),(26.6,1.6),(27.2,.6),(27.6,.1),(31,0)]
AG=[(0,.5),(.35,.2),(1.6,.5),(2.4,.8),(3.,0),(4.9,0),(5.1,.8),(6.4,.9),(6.8,.3),(7.6,0),(9.3,.1),(9.7,1.5),(10.3,.8),(11.1,1.2),(11.7,.6),(12.9,.8),(13.6,1.2),(14.2,.3),(15.,0),(16.2,.2),(16.45,1.7),(16.9,.9),(18.1,.8),(19.1,.9),(19.9,.6),(21.3,.6),(21.6,1.5),(24.2,1.2),(24.6,.3),(25.4,1.),(26.6,1.6),(27.1,.6),(27.5,.2),(28.7,0),(31,0)]
def scarf(s,f):
    p=N_.at(s); nk=p[J['neck']]; pr0=(float(nk[0])-f*10,float(nk[1])+4); out=[]
    for c_ in range(2):
        pr=pr0
        for i in range(9):
            q=jt(N_,max(0,s-.020*(i+1)),'neck'); tx=q[0]-f*(20+(i+1)*(25-c_*3))+math.sin(s*8-i*.8+c_)*4; ty=q[1]+8+(i+1)*(5+7*c_)+math.sin(s*9-i*.95+c_*1.3)*(3+i*2.2); dx,dy=tx-pr[0],ty-pr[1]; L=math.hypot(dx,dy) or 1; g=min(L,34)/L; nx=(pr[0]+dx*g,min(-10,pr[1]+dy*g)); out.append(((*pr,-30.-c_*5),(*nx,-31.-c_*5),12.5-i*.55,12-i*.55,'nvi')); pr=nx
    return out
TALK=json.load(open('talk9.json')) if os.path.exists('talk9.json') else {}
def speak(w,t):
    for k_,v_ in TALK.items():
        if k_[0]==w and v_[1]<=t<v_[1]+v_[5]: return .35+.65*abs(math.sin(t*19))*nz1(t*11,3)+.15
    return 0.
NHID=lambda s:7.02<=s<7.32 or 13.54<=s<15.80
NDRAW=lambda s:8.22<=s<9.48 or 16.40<=s<16.60 or s>=25.25
GARM=lambda s:s<2.965 or 11.50<=s<16.46 or 25.30<=s<28.86
_h0=G.wpn(2.96); _h1=G.wpn(11.50); STK=((640-math.cos(1.08)*318,-math.sin(1.08)*318),62.)
def tri_at(s):          # the trident when nobody holds it
    if 2.965<=s<3.42: u=(s-2.965)/.455; return (lerp(_h0[0][0],STK[0][0],u),lerp(_h0[0][1],STK[0][1],u)-1500*u*(1-u)),lerp(_h0[1],62-720,u)
    if 3.42<=s<11.0: return STK
    if 11.0<=s<11.5: u=((s-11.0)/.5)**.8; return (lerp(700,_h1[0][0],u),lerp(-620,_h1[0][1],u)-500*u*(1-u)),lerp(_h1[1]-1080,_h1[1],u)
FLY=[(4.12,grille,hc(G,4.12),(520,-900),900),(9.04,plate,jt(G,9.04,'shL'),(-620,-760),-700),(24.27,helm,hc(G,24.26),(-420,-1150),-560)]          # armour that breaks off
def bodies(s,t):          # everything solid, back to front
    a,b=N_.at(s),G.at(s); fN,fG=N_.st(s)['f'],G.st(s)['f']; vis=0 if s<4.12 else 1 if s<24.27 else 2; L_=[]
    BG_=body9(b,'G',fG,None,max(speak('g',t),.9 if s>28.8 else 0,.7 if any(0<=s-h[0]<.18 and h[3]!='F' for h in HITS) else 0),vis,1 if s<9.04 else 0); gG,aG=G.wpn(s)
    if G.at(s)[:,1].max()>-60: floor_clip(BG_)
    if GARM(s): BG_=BG_+trident(gG,aG,40.,G.sc)
    R_=[]
    if not NHID(s):
        d=NDRAW(s); BN_=body9(a,'N',fN,scarf(s,fN),0.,drawn=d); 
        if a[:,1].max()>-60: floor_clip(BN_)
        if d: g_,an_=N_.wpn(s); BN_=BN_+ninjato(g_,an_,44.)
        R_=BN_
    if 28.86<=s: 
        d=s-28.86; r_=math.radians(aG)
        for i,u0 in enumerate((-160,-10,240)): c0=(gG0[0]+math.cos(gA0)*u0*1.1,gG0[1]+math.sin(gA0)*u0*1.1); dl=max(0,d-(2-i)*.07); y=min(-14-(28 if i==2 else 0)*0,c0[1]+1700*dl*dl); fl=clamp((y-c0[1])/max(1,-14-c0[1])); L_.append(tripart((c0[0]+(i-1)*60*fl,y),lerp(math.degrees(gA0),(0,176,8)[i],fl),i,G.sc))
    if (tq:=tri_at(s)): L_.append(trident(tq[0],tq[1],20.,G.sc))
    for i,(t0,t1,M_) in enumerate(RING):
        if t0<=s<t1: q=M_.at(s); f=M_.st(s)['f']; L_.append(body9(q,'N',f))
    for th,M_,sd in CL:
        if th-.15<=s<th+.10: L_.append(body9(M_.at(s),'N',-sd))
    if KAW<=s<KAW+.9: d=s-KAW; h0=hip(N_,KAW); L_.append(logp((h0[0]+430*d,min(-46,h0[1]+900*d*d)),620*d if h0[1]+900*d*d<-46 else 620*math.sqrt(max(0,(-46-h0[1])/900))))
    for t0,fn,p0,v,sp in FLY:
        d=s-t0
        if 0<=d<1.4: y=p0[1]+v[1]*d+1250*d*d; L_.append(fn((p0[0]+v[0]*min(d,1.),min(-30,y)),sp*min(d,1.)))
    for ts in(11.70,11.94,12.06):          # throwing stars
        d=s-ts; p0=striker(N_,ts,HA)[1]
        if 0<=d<.30: q=hc(G,min(12.1,ts+.13)); u=d/.13; p=(lerp(p0[0],q[0],u),lerp(p0[1],q[1]+90,u)) if u<1 else (q[0]-900*(d-.13)*(1 if ts!=11.94 else -1),q[1]+90-900*(d-.13)); L_.append(star(p,d*60,1.35))
    front_N=(s<1.05 or 2.6<s<4.95 or 7.7<s<9.5 or 15.8<s<16.4 or 26.3<s<27)
    L_+=[BG_,R_] if front_N else [R_,BG_]
    return [q for q in L_ if q]
_w=G.wpn(28.86); gG0=_w[0]; gA0=math.radians(_w[1])
def cfall(s,i):          # the columns go down like dominoes, away from him
    t0=(None,FALL+.06,11.86,12.12)[i]
    if t0 is None: return 0.
    return 84*clamp((s-t0)/(.95 if i==1 else .6))**2.2
CBK=(13.62,12.16,12.46,12.72)
def fistfire(w,s,t,k):
    for M_,C_,on in((G,FC,16.7<s<19.7 or 21.4<s<24.3 or 9.62<s<9.85 or 11.0<s<11.3),(N_,LC,20.95<s<24.3)):
        if not on: continue
        for h_ in HA: p=jt(M_,s,h_); q=jt(M_,s-.03,h_); v=(q[0]-p[0],q[1]-p[1]); m=math.hypot(*v); an=math.atan2(v[1]-50,v[0]); grp(); [tongue(w,p,an+(i-2)*.36,(95+min(190,m*1.6)*(1-.2*abs(i-2))+40*nz1(i+t*8,2))*k,52*(k if k==1. else .62),i,t,C_,.95) for i in range(5)]; flush(w)
def giant9(cv,M_,who,s,t,k,cx,sc,C_,tr,z):        # the same body, 2.6 times as big, made of light
    if k<=.02: return
    ox,oy,rr,_,x=tr; d=(cx-x)*z; P_=body9(M_.at(s),who,M_.st(s)['f'],scarf(s,M_.st(s)['f']) if who=='N' else None,.6,1 if who=='G' else 0,1); r_=render(P_,(ox+d*math.cos(rr),oy+d*math.sin(rr),rr,z*sc*(.45+.55*k),cx),[],1)
    if r_ is None: return
    m=r_[0]; l=m[...,:3].astype(np.float32).mean(2)/np.maximum(m[...,3],1); l=np.clip((l*(1.55 if who=='N' else 1.25)),0,1); idx=(l*255).astype(np.uint8); lut=np.array([[np.interp(v/255.,(0,.30,.62,1.),(C_[0][c],C_[1][c],C_[2][c],C_[3][c])) for c in range(3)] for v in range(256)],np.float32); rgb=lut[idx]; al=m[...,3:4].astype(np.float32)/255*.92*min(1,k*1.2); out=np.concatenate([rgb*al,al*255],2).astype(np.uint8); cv.drawImage(img(np.ascontiguousarray(out)),r_[1],r_[2])
def back9(w,s,t,f):
    for i,(x,h) in enumerate(RC):
        if s<RCT[i]: w.save(); w.translate(x,0); mcol(w,h,180,sd=i+5); w.restore()
        else: colburst(w,x,h,180,s-RCT[i],900,21+i)
    for i,(x,h,t0) in enumerate(COL):
        if s<t0: continue
        if s<CBK[i]: h_=ctop(i,s); w.save(); w.translate(x-90,0); w.rotate(-cfall(s,i)); w.translate(90,0); w.clipRect(skia.Rect.MakeLTRB(-400,-3000,400,6)) if cfall(s,i)<=0 else None; w.translate(0,h-h_); mcol(w,h,180,sd=i+11,base=h_>h*.95) if h_>20 else None; w.restore()
        else: colburst(w,x-(h*.5 if i else 0),h if not i else 260,180 if not i else 300,s-CBK[i],-200,31+i)
        if s-t0<.7: puffs(w,(x,-8),s-t0,50+i,14,110,0,.8,(196,186,186),260,190); colburst(w,x,120,240,s-t0,0,61+i)
    w.save(); w.clipRect(skia.Rect.MakeLTRB(-9000,-6000,12000,4)); aura(w,N_,s,0 if NHID(s) else ks(s,AN),LC,47,1.15); aura(w,G,s,ks(s,AG),FC,11,1.2); w.restore()
    for i,(th,M_,sd) in enumerate(CL): smoke(w,(hip(M_,th)[0]+sd*60,hip(M_,th)[1]),s-th-.06,125,40+i,.36)
    fistfire(w,s,t,1.)
    if 8.25<s<9.45 or 26.5<s<27.1 or 10.05<s<10.2 or 2.62<s<2.8 or 11.4<s<11.6 or 25.95<s<26.5: ghosts8(w,N_,s,LC,5,.020,.55)
    if 1.3<s<1.7 or 13.2<s<13.66 or 18.4<s<18.8 or 26.3<s<26.9: ghosts8(w,G,s,FC,4,.022,.4)
    if 5.35<s<6.95: ghosts8(w,N_,s,LC,5,.022,.45)
    if 18.8<s<19.06: p=hip(N_,s); grp(); [tongue(w,(p[0]+(i-4)*30,p[1]+60-abs(i-4)*14),-1.57+(i-4)*.05,480+220*nz1(i+t*7,3),100,i,t,FC,.9) for i in range(9)]; flush(w)
    for x_,t_,R_,sd in((hc(N_,5.62)[0],5.62,150,41),(hc(N_,6.04)[0],6.04,180,47),(110,9.80,190,43),(-60,12.90,170,44),(hip(N_,13.62)[0],13.62,130,45),(-150,16.48,190,46),(1230,19.02,320,48),(1215,19.52,150,49),(wp(G,2.46,320)[0],2.44,90,50)): crater(w,x_,s-t_,R_,sd,.9 if R_<300 else 1.2)
    cracks(w,100,-1700,s,9.80,1-smooth(10.9,11.3,s)); cracks(w,-150,700,s,16.40,1-smooth(17.1,17.4,s)); cracks(w,-150,-800,s,16.40,1-smooth(17.1,17.4,s))
    for x_,t_,h_ in((-20,9.86,330),(-250,9.91,420),(-480,9.97,520),(-420,16.50,620),(90,16.50,680),(-640,16.60,760),(300,16.55,820),(430,16.58,900),(1230,19.03,520)): eruption(w,x_,s,t_,h_,int(abs(x_))+3,t)
    if 21.6<s<24.3: ground(w,1290,s,smooth(21.6,21.9,s),FC,5); ground(w,1770,s,smooth(21.6,21.9,s),LC,6)
    for M_,C_ in((N_,LC),(G,FC)):
        if M_ is N_ and (NHID(s) or NHID(max(0,s-.09))): continue
        for n_,wd in(('haL',74),('haR',74),('ftL',84),('ftR',84)):
            for c,k_ in((C_[1],1.),(C_[2],.62),(C_[3],.28)): trail(w,M_,s,n_,c,wd*k_,230,.075)
    for i,(th,p,S_,pw,an) in enumerate(HITS):
        d=s-th; dv=t-VTH[th]
        if not -1e-6<=dv<.8: continue
        if an==-90 and p[1]>-30: wave(w,(p[0],0),dv,520*S_,FC,.40,.13,40); wave(w,(p[0],0),dv-.07,380*S_,FC,.36,.13,26)
        a=math.radians(an); w.save(); w.clipRect(skia.Rect.MakeLTRB(-9000,-6000,12000,6))
        if pw=='B': hitb(w,p,dv,S_*1.1,a,FC,300+i,.42); hitb(w,p,dv,S_,a+math.pi,LC,340+i,.42); hitb(w,p,dv,S_*.8,a+1.57,LC,350+i,.36)
        else: hitb(w,p,dv,S_,a,FC if pw=='F' else LC,300+i,.30+.04*S_)
        w.restore()
        if pw=='F' and S_>=1.6 and an==-90: blast(w,(p[0]-120*S_*.5,-40),d,62*S_,500+i,FC,.45); blast(w,(p[0]+120*S_*.5,-40),d,62*S_,520+i,FC,.45)
    for M_,t_,n_,dx in((N_,.86,8,-150),(G,.80,9,150),(G,1.16,5,120),(G,1.6,4,60),(N_,2.24,5,-80),(N_,3.2,4,0),(G,3.0,6,120),(G,4.2,5,90),(N_,9.12,9,-190),(G,8.1,7,90),(G,10.52,8,110),(G,13.65,4,0),(N_,16.24,7,120),(G,16.9,8,-110),(N_,16.86,8,150),(N_,19.98,9,180),(N_,21.9,7,90),(G,21.9,7,-90),(N_,25.04,9,180),(G,25.08,9,-180),(G,26.22,7,-90),(N_,26.22,7,90),(N_,26.86,12,-200),(G,26.74,8,160),(G,29.5,4,0),(G,18.2,5,0)):
        for q in range(n_):
            t0=t_+q*.045
            if t0<s<t0+.75 and not(M_ is N_ and NHID(t0)): p_=M_.at(t0); y_=max(p_[J['ftL'],1],p_[J['ftR'],1]); X=float(p_[J['ftL' if q%2 else 'ftR'],0]); puffs(w,(X,-5),s-t0,int(t0*100)+q,3,52,dx,.7,(190,186,196)) if y_>-60 else None
def front9(w,s,t,f):
    if NDRAW(s) and s<27.3: sweep(w,N_.wpn,s,40,225,LC,16,.0045)
    if GARM(s) and s>1.05 and not 14.0<s<16.6 and not 12.13<s<12.7: sweep(w,G.wpn,s,90,380,FC,18,.0048,.9)
    fistfire(w,s,t,.42)
    for t_,p0,p1 in((8.40,(-420,-330),(760,-330)),(8.62,(760,-560),(-380,-250)),(8.84,(-420,-160),(700,-780)),(9.04,(640,-860),(-200,-180))): zipl(w,p0,p1,s-t_,LC,44,.34)
    if s>=FIN: zipl(w,(1980,-330),(840,-250),s-FIN,LC,80,.55)
    if 12.40<=s<VAN: k=min(1,(s-12.40)/.12); hd=striker(G,min(s,12.7),HA)[1] if s<13.02 else None; b=hip(N_,s); b=(b[0],b[1]-20); a=striker(G,s,HA)[1]; w.save(); w.clipRect(skia.Rect.MakeLTRB(-9000,-6000,12000,8)); net9(w,a if s<13.02 else (b[0]-60,-10),(lerp(a[0],b[0],k),lerp(a[1],b[1],k)),k,1. if k>=1 else k,t); w.restore()
    elif VAN<=s<14.4: q=1-smooth(14.1,14.4,s); net9(w,(-150,-8),(-60,-10),.75*q+.01,1,t) if False else None
    for p,t_,R_,sd in((hip(N_,7.02),7.0,190,3),((-190,-240),7.30,190,4),((hip(N_,13.5)[0],-90),13.52,210,5),((360,-330),15.78,170,6)): smoke(w,p,s-t_,R_*.9,sd,.40)
    for i,(t0,t1,M_) in enumerate(RING): p=hip(M_,14); smoke(w,p,s-t0+.05,170,20+i,.5); smoke(w,p,s-t1+.03,170,30+i,.5)
    if 25.2<s<25.6: p=G.wpn(s); [tongue(w,(p[0][0]+math.cos(math.radians(p[1]))*u,p[0][1]+math.sin(math.radians(p[1]))*u),-1.57+.2*nz1(u+t*5,1),190*(1-smooth(25.35,25.6,s)),70,int(u)&31,t,FC,1) for u in range(-200,340,60)]
    for i,(th,p,S_,pw,an) in enumerate(HITS):
        dv=t-VTH[th]; d=s-th
        if not 0<=dv<.8: continue
        C_=LC if pw=='L' else FC; hitf(w,p,dv,S_,C_,300+i); pal=[(255,236,190),(255,255,255),(255,150,40)] if pw=='F' else [(250,240,255),(255,255,255),(178,96,255)] if pw=='L' else [(255,236,190),(178,96,255),(255,150,40),(255,255,255)]
        sparks(w,p,dv,int(th*100),int(15*S_),pal,1500*S_**.6,.38,1900,an,46,6.*S_**.5)
        if an==-90 and p[1]>-30: puffs(w,p,d,i*9,int(8*S_),84,0,.8,(206,198,198),900,70)
_acc=[None]
CUTT=[]
def sunburst(cv,c,k,C_,sd):          # for a few frames the whole picture belongs to the blow
    cv.drawRect(skia.Rect.MakeWH(W,H),fill(C_[2],150*k)); r=rnd(int(sd)); a=r.uniform(0,.3)
    while a<6.4:
        wd=r.uniform(.05,.15); cv.drawPath(path_of([(c[0]+math.cos(a+wd/2)*90,c[1]+math.sin(a+wd/2)*90),(c[0]+math.cos(a)*2400,c[1]+math.sin(a)*2400),(c[0]+math.cos(a+wd)*2400,c[1]+math.sin(a+wd)*2400)],True),fill(C_[1],215*k)); a+=wd+r.uniform(.05,.16)
def post(cv,surf,t,s,S):          # the lens itself feels the blow: a ripple, split colours, whip pans
    import cv2
    if not CUTT: CUTT.extend((vt(c),i) for i,c in enumerate((4.95,7.14,9.14,9.90,11.02,13.60,16.44,20.02,21.36,24.72,26.18,27.30,27.66)))
    rip=[(t-VTH[th],S(p),S_,an) for th,p,S_,pw,an in HITS if S_>=1.55 and 0<t-VTH[th]<.30]; wh=[(t-c,i) for c,i in CUTT if abs(t-c)<.058]
    if not rip and not wh: return
    a=surf.toarray(colorType=skia.kRGBA_8888_ColorType)[...,:3]
    for dv,c,S_,an in rip:
        u=dv/.30; R=60+1350*u; A_=(17*S_)*(1-u)**1.2; y0=max(0,int(c[1]-R-170)); y1=min(H,int(c[1]+R+170))
        if y1-y0<8 or A_<1: continue
        yy,xx=np.mgrid[y0//4:(y1+3)//4+1,0:W//4+1].astype(np.float32); X,Y=xx*4,yy*4; dx,dy=X-c[0],Y-c[1]; d=np.sqrt(dx*dx+dy*dy)+1e-3; q=(d-R)/95.; g=A_*np.exp(-q*q)*np.sin(q*1.8+.6); mxh=X.shape[0]*4
        gx=cv2.resize(dx/d*g,((W//4+1)*4,mxh),interpolation=1); gy=cv2.resize(dy/d*g,((W//4+1)*4,mxh),interpolation=1); h=min(H-(y0//4)*4,mxh); Y0=(y0//4)*4; GX,GY=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(Y0,Y0+h,dtype=np.float32)); a=a.copy(); a[Y0:Y0+h]=cv2.remap(a[:],(GX-gx[:h,:W]).astype(np.float32),(GY-gy[:h,:W]).astype(np.float32),1,borderMode=cv2.BORDER_REFLECT)
        if dv<.13:
            e=(1-dv/.13)*7*S_; ca,sa=math.cos(math.radians(an)),math.sin(math.radians(an)); ch=list(cv2.split(a)); f_=lambda im,q: cv2.warpAffine(im,np.float32([[1,0,q*ca],[0,1,q*sa]]),(W,H),borderMode=cv2.BORDER_REPLICATE); a=cv2.merge([f_(ch[0],e),ch[1],f_(ch[2],-e)])
    for dt,i in wh:
        k=(1-abs(dt)/.058); L=int(260*k)|1
        if L>4: sh_=(150*k*(1 if dt<0 else -1))*(1 if i%2 else -1); a=cv2.warpAffine(a,np.float32([[1,0,sh_],[0,1,0]]),(W,H),borderMode=cv2.BORDER_REFLECT); a=cv2.blur(cv2.blur(a,(L,1)),(max(1,L//2),1))
    o=np.empty((H,W,4),np.uint8); o[...,:3]=a; o[...,3]=255; cv.drawImage(img(o),0,0)
def panel9(cv,poly,off,M_,who,s,t,C_,zc,cen,rr):          # a face cuts into the picture
    cv.save(); cv.translate(off,0); pa=path_of(poly,True); cv.drawPath(pa,stroke((20,12,30),40)); cv.drawPath(pa,stroke((255,255,255),24)); cv.save(); cv.clipPath(pa,True)
    ys=[p[1] for p in poly]; p=skia.Paint(); p.setShader(skia.GradientShader.MakeLinear([skia.Point(0,min(ys)),skia.Point(0,max(ys))],[C(C_[0]),C(C_[1]),C(C_[2])],[0,.55,1])); cv.drawRect(skia.Rect.MakeLTRB(-50,min(ys)-50,1130,max(ys)+50),p); r=rnd(5 if who=='N' else 9); f=M_.st(s)['f']
    for i in range(34): y=r.uniform(min(ys),max(ys)); l=r.uniform(260,900); x=((r.random()*2200-f*t*r.uniform(3800,6500))%2200)-600; cv.drawLine(x,y,x+l,y-l*.10,stroke(C_[3] if i%3 else C_[2],r.uniform(3,15),r.uniform(90,220)))
    q=M_.at(s).copy(); h=hc(M_,s); P_=body9(q,who,f,scarf(s,f) if who=='N' else None,.95 if who=='G' else 0,1,0); r_=render(P_,(cen[0],cen[1]-h[1]*zc,rr,zc,h[0]),[],2)
    if r_: cv.drawImage(img(r_[0]),r_[1],r_[2])
    cv.restore(); cv.restore()
def frame(surf,f):
    t=f/60.; s=min(TEND-.001,tau(t)); cv=surf.getCanvas(); x,y,z,sx,sy,ro=cam(t,s); neg=any(VF(k)<=f<VF(k)+4 for k in NEG); rr=math.radians(ro); Yz=y*z; ox,oy=540+sx+Yz*math.sin(rr),960+sy-Yz*math.cos(rr); FY=oy
    cv.clear(skia.ColorWHITE if not neg else C((14,8,24)))
    if not neg:
        p=skia.Paint(); p.setShader(skia.GradientShader.MakeRadial(skia.Point(540,800),1250,[C((255,255,255)),C((253,253,255)),C((238,237,246))],[0,.60,1])); cv.drawRect(skia.Rect.MakeWH(W,H),p)
        if FY<2300: cv.save(); cv.translate(ox,oy); cv.rotate(ro); p=skia.Paint(); p.setShader(skia.GradientShader.MakeLinear([skia.Point(0,0),skia.Point(0,600)],[C((226,222,232)),C((252,252,254))])); cv.drawRect(skia.Rect.MakeLTRB(-2600,0,2600,2600),p); cv.restore()
        for th,p_,S_,pw,an in HITS:
            dv=t-VTH[th]
            if S_>=1.6 and 0<=dv<.13: X=(p_[0]-x)*z; Y=p_[1]*z; sunburst(cv,(ox+X*math.cos(rr)-Y*math.sin(rr),oy+X*math.sin(rr)+Y*math.cos(rr)),(1-dv/.13)**.8,LC if pw=='L' else FC,int(th*10)+f//2)
    def world(c): c.translate(ox,oy); c.rotate(ro); c.scale(z,z); c.translate(-x,0)
    x2,y2,_=_ci(max(0,s-.02)); vx,vy=(x-x2)/.02,(y-y2)/.02
    if any(s-.02<c<=s for c in CUTS): vx=vy=0
    La=[]
    for th,p_,S_,pw,_ in HITS:
        d=s-th
        if 0<=d<.25: e=1.2*S_*math.exp(-d/.07); c_=(1.2,.62,.15) if pw=='F' else (.62,.25,1.2) if pw=='L' else (1.,.8,.95); La.append((p_[0],p_[1],110,c_[0]*e,c_[1]*e,c_[2]*e,130*S_**.5))
    a,b=N_.at(s),G.at(s); ka,kk=0 if NHID(s) else ks(s,AN),ks(s,AG); La.append((float(a[1,0])-130,float(a[1,1])-60,170,.5*ka,.16*ka,.95*ka,150)); La.append((float(b[1,0])+130,float(b[1,1])-60,170,1.1*kk,.5*kk,.08*kk,150))
    def layer(ss,tt,jx,jy,k):
        Lm=skia.Surface(W,H); c_=Lm.getCanvas(); c_.clear(0); hx,hy=-math.sin(rr),math.cos(rr); fx0,fy0=ox+hx*13*z,oy+hy*13*z; ux,uy=math.cos(rr),math.sin(rr); c_.clipPath(path_of([(fx0-4000*ux,fy0-4000*uy),(fx0+4000*ux,fy0+4000*uy),(fx0+4000*ux-6000*hx,fy0+4000*uy-6000*hy),(fx0-4000*ux-6000*hx,fy0-4000*uy-6000*hy)],True),True)
        for P_ in bodies(ss,tt):
            r_=render(P_,(ox+jx,oy+jy,rr,z,x),La[:12],k)
            if r_ is None: continue
            M_=r_[0]
            if neg: l=M_[...,:3].max(2); M_=M_.copy(); a_=M_[...,3]; hi=np.where(l>95,255,np.where(l>40,200,20)).astype(np.uint8); M_[...,0]=np.minimum(hi,a_); M_[...,1]=np.minimum((hi*.95).astype(np.uint8),a_); M_[...,2]=np.minimum(hi,a_)
            c_.drawImage(img(M_),r_[1],r_[2])
        return Lm
    s1=min(TEND-.001,tau(t+.0052)); mv=max(float(np.abs(N_.at(s1)[:,:2]-a[:,:2]).max()) if not NHID(s) and not NHID(s1) else 0,float(np.abs(G.at(s1)[:,:2]-b[:,:2]).max()),float(np.abs(np.array(wp(G,s1,300))-np.array(wp(G,s,300))).max()) if GARM(s) else 0,25 if any(th-.15<=s<th for th,_,_ in CL) else 0)*z
    flip=any(M_.st(max(0,tau(max(0,t-.0027))))['f']!=M_.st(min(TEND-.001,tau(t+.0027)))['f'] for M_ in(N_,G))
    if neg or NS<2 or mv<5 or flip: met_=layer(s,t,0,0,1 if NS<2 else 2).makeImageSnapshot()
    else:          # true motion blur: several moments inside one frame, averaged
        n=4 if mv<22 else 7; A=np.zeros((H,W*4),np.float32); JT=((.125,.375),(.375,-.125),(-.125,-.375),(-.375,.125),(.25,.1),(-.25,-.1),(0,.3))
        import cv2
        for i in range(n): S_=layer(min(TEND-.001,max(0,tau(max(0,t+.0052*(i/(n-1)-.5))))),t,*JT[i],1); cv2.accumulate(S_.toarray(colorType=skia.kRGBA_8888_ColorType,alphaType=skia.kPremul_AlphaType).reshape(H,W*4),A)
        px=cv2.convertScaleAbs(A,alpha=1./n); Sf=skia.Surface(W,H); Sf.getCanvas().clear(0); Sf.getCanvas().drawImage(img(px.reshape(H,W,4)),0,0); met_=Sf.makeImageSnapshot()
    def rec(fn):
        R1_=skia.PictureRecorder(); w=R1_.beginRecording(skia.Rect.MakeLTRB(-9000,-6000,12000,3500))
        if not neg: fn(w,s,t,f)
        return R1_.finishRecordingAsPicture()
    back,front=rec(back9),rec(front9)
    if not neg and FY<2100:
        ly=skia.Paint(); ly.setAlphaf(.26); ly.setImageFilter(skia.ImageFilters.Blur(1.6,3.2)); cv.saveLayer(None,ly); cv.save(); cv.translate(ox,oy); cv.rotate(ro); cv.scale(1,-1); cv.rotate(-ro); cv.translate(-ox,-oy); cv.drawImage(met_,0,0); cv.restore()
        q=skia.Paint(); q.setBlendMode(skia.BlendMode.kDstIn); q.setShader(skia.GradientShader.MakeLinear([skia.Point(0,FY),skia.Point(0,FY+330)],[C((0,0,0),255),C((0,0,0),0)])); cv.drawRect(skia.Rect.MakeWH(W,H),q); cv.restore()
    if neg:
        HC=next(p for th,p,*_ in HITS if th in NEG and VF(th)<=f<VF(th)+4); r=rnd(4+f); X=(HC[0]-x)*z; Y=HC[1]*z; cc=(ox+X*math.cos(rr)-Y*math.sin(rr),oy+X*math.sin(rr)+Y*math.cos(rr))
        for i in range(46): an=r.uniform(0,6.283); r0=r.uniform(330,520); q=(cc[0]+math.cos(an)*r0,cc[1]+math.sin(an)*r0); wd=r.uniform(.008,.03); cv.drawPath(path_of([q,(cc[0]+math.cos(an-wd)*2100,cc[1]+math.sin(an-wd)*2100),(cc[0]+math.cos(an+wd)*2100,cc[1]+math.sin(an+wd)*2100)],True),fill((255,255,255)))
    cv.save(); world(cv)
    if not neg: wind(cv,s,x,y,z,vx,vy,f)
    cv.drawLine(-9000,1,12000,1,stroke((156,150,166) if not neg else (255,255,255),2.5))
    for M_,q in((N_,a),(G,b)):
        if M_ is N_ and NHID(s): continue
        up=clamp(1+(float(q[:,1].max()))/700); cv.save(); cv.translate(float(q[0,0]),5); cv.scale(1,.11); radial(cv,0,0,190,[C((0,0,0),(115 if not neg else 0)*up),C((0,0,0),0)],[0,1]); cv.restore()
    if not neg and 20.75<s<24.6:
        cv.restore(); ka_=smooth(20.78,21.15,s)*(1-smooth(24.28,24.55,s)); kg_=smooth(21.38,21.66,s)*(1-smooth(24.28,24.55,s)); T=(ox,oy,rr,z,x)
        if s<21.36: giant9(cv,N_,'N',s,t,ka_,hip(N_,s)[0]+30,2.6,LC,T,z)
        elif s<21.82: giant9(cv,G,'G',s,t,kg_,hip(G,s)[0],2.4,FC,T,z)
        else: giant9(cv,G,'G',s,t,kg_,1535.,2.4,FC,T,z); giant9(cv,N_,'N',s,t,ka_,1535.,2.4,LC,T,z)
        cv.save(); world(cv)
    cv.drawPicture(back); cv.restore(); cv.drawImage(met_,0,0); cv.save(); world(cv); cv.drawPicture(front); cv.restore()
    S=lambda p:(ox+(p[0]-x)*z*math.cos(rr)-p[1]*z*math.sin(rr),oy+(p[0]-x)*z*math.sin(rr)+p[1]*z*math.cos(rr))
    if not neg:
        for th in NEG:
            n_=f-VF(th)-4
            if 0<=n_<12: cv.drawRect(skia.Rect.MakeWH(W,H),fill((255,255,255),220*(1-n_/12)))
        for th,p_,S_,pw,_ in HITS:
            n_=(t-VTH[th])*60
            if S_>=1.6 and 0<=n_<9: focus(cv,*S(p_),.9*(1-n_/9),f//2+7,(24,16,36))
        if s<.30: focus(cv,*S(HITS[0][1]),.8,f//3+3,(34,22,50),50)
        for a_,b_,fn in((1.5,1.64,lambda:hc(G,s)),(6.46,6.9,lambda:hip(N_,s)),(8.28,9.02,lambda:hip(G,s)),(13.38,13.6,lambda:hip(G,s)),(16.96,17.28,lambda:hc(G,s)),(18.6,18.77,lambda:hip(N_,s)),(22.0,22.28,lambda:(1535,-600)),(24.0,24.24,lambda:mid(hc(N_,s),hc(G,s))),(26.3,26.62,lambda:mid(hip(N_,s),hip(G,s)))):
            if a_<s<b_: focus(cv,*S(fn()),.7,f//2,(44,34,64),46)
        post(cv,surf,t,s,S)
        if 21.83<s<22.24:
            tp=t-vt(21.84); te=vt(22.22)-t; e1=1-(1-clamp(tp/.13))**3; e2=1-(1-clamp((tp-.10)/.13))**3; o=1-clamp(te/.10)
            if tp>0: panel9(cv,[(-60,330),(1140,230),(1140,800),(-60,930)],-1300*(1-e1)-1300*o**2+26*tp*3,G,'G',s,t,FC,3.1+.5*tp,(560+20*tp,640),-.05)
            if tp>.1: panel9(cv,[(-60,990),(1140,860),(1140,1440),(-60,1540)],1300*(1-e2)+1300*o**2-26*tp*3,N_,'N',s,t,LC,3.3+.5*tp,(540-20*tp,1235),-.05)
        hud(cv,s)
if __name__=='__main__':
    surf=skia.Surface(W,H); print('N',N,TOT)
    if sys.argv[1] in('s','S'):         # S: list given in fight time
        import cv2,time; v=[float(q) for q in sys.argv[2].split(',')]; fs=[min(N-1,int(round((vt(q) if sys.argv[1]=='S' else q)*60))) for q in v]; ims=[]; q0=time.time(); w_=int(sys.argv[3]) if len(sys.argv)>3 else 360; cols=int(sys.argv[4]) if len(sys.argv)>4 else 7
        for f in fs: frame(surf,f); im=cv2.resize(surf.toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3],(w_,w_*16//9),interpolation=3); cv2.putText(im,f'{tau(f/60):.2f}/{f/60:.2f}',(6,w_//22+8),0,w_/800+.1,(0,0,255),1); ims.append(im[:int(w_*1.6)])
        print('s/frame',round((time.time()-q0)/len(fs),2))
        while len(ims)%cols: ims.append(ims[0]*0)
        cv2.imwrite(os.environ.get('OUT','/tmp/ref/d.jpg'),np.vstack([np.hstack(ims[i:i+cols]) for i in range(0,len(ims),cols)]),[1,90])
    else:
        p=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt bgra -s {W}x{H} -r {FPS} -i - -c:v libx264 -crf 15 -preset fast -pix_fmt yuv420p {sys.argv[2]}',shell=True,stdin=subprocess.PIPE)
        a_,b_=int(sys.argv[3]),min(N,int(sys.argv[4]))
        for f in range(a_,b_): frame(surf,f); p.stdin.write(surf.toarray(colorType=skia.kBGRA_8888_ColorType).tobytes())
        p.stdin.close(); p.wait(); print('done')
