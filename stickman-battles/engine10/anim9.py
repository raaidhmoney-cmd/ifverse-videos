# key-pose animation: strong poses, ballistic flight, flips, feet that stay where they are put
from duel2d import *
def ps(h,ln,lf,lb,g,wa,bd=0,hd=0,oh=None,sw=1): return dict(h=h,ln=ln,bd=bd,hd=hd,lf=lf,lb=lb,g=g,wa=wa,oh=oh or (60,70),two=0. if oh else 1.,sw=sw)
G_=lambda h,dx:(dx,h-16)
def gp(h,ln,f,b,g,wa,**k): return ps(h,ln,(f,h-16),(b,h-16),g,wa,**k)
PO=dict(
 box=gp(262,10,84,-96,(62,-58),-60,oh=(92,-40)), jab=gp(254,16,120,-104,(36,-46),-60,oh=(206,-92)), cross=gp(240,28,130,-120,(204,-84),-20,bd=6,oh=(40,-46)), hookw=gp(250,-4,96,-104,(-74,-40),-120,oh=(70,-40)), hook=gp(240,24,130,-116,(158,-104),-30,bd=8,oh=(20,-30)),
 bodyw=gp(214,20,110,-110,(-50,40),90,oh=(70,-40)), body=gp(206,38,140,-126,(176,-6),0,oh=(40,-60)), uppw=gp(178,30,110,-104,(4,96),70,oh=(70,-30)), upp=ps(300,-16,(50,284),(-60,276),(118,-196),-90,bd=-8,oh=(-30,40)),
 elb=gp(238,26,130,-120,(60,-116),180,bd=10,oh=(40,-20)), palm=gp(226,30,150,-130,(200,-60),0,oh=(196,-30)),
 fknee=ps(280,8,(116,22),(-90,176),(70,-80),-60,bd=16,oh=(-60,20)), kneeh=ps(280,-14,(122,-10),(-60,210),(-20,10),-60,bd=10,oh=(-70,0)),
 dkick=ps(280,-64,(196,150),(190,176),(-60,10),160,bd=10,oh=(-70,40)), dkickw=ps(280,-20,(70,60),(60,80),(-40,-20),160,oh=(-50,10)), axek=ps(280,-26,(150,-150),(-20,262),(-50,30),150,oh=(-70,0)), axeh=ps(280,20,(196,30),(-40,250),(-60,40),150,oh=(-60,0)),
 round_=ps(280,-40,(236,-90),(-10,258),(-40,20),160,bd=14,oh=(60,-40)), roundw=ps(280,-10,(-60,120),(10,262),(-50,-30),160,oh=(70,-40)), sweep=gp(120,20,250,-60,(-60,60),160,oh=(-30,130)),
 bhand=ps(260,-60,(60,-150),(-30,-170),(-60,-150),-90,bd=-30,oh=(-40,-160)), lean=gp(214,-52,90,-90,(20,60),40,bd=-14,oh=(-40,90)),
 grabc=gp(250,6,90,-104,(150,-70),-60,oh=(60,-20)), headb=gp(232,40,130,-130,(90,-10),-60,bd=28,hd=16,oh=(80,10)),
 swg=gp(262,-12,100,-116,(170,-60),0,oh=(150,-30)), swgo=gp(276,0,90,-104,(20,-200),-90,oh=(0,-190)), swgb=gp(236,-26,110,-100,(-170,-20),180,oh=(-150,0)), swgd=gp(206,34,140,-120,(170,70),60,oh=(150,90)),
 hold=ps(280,10,(-30,250),(10,262),(-30,-120),-90,oh=(20,-130)),
 spinT=gp(256,4,104,-110,(110,-40),0), gsm0=ps(300,-16,(70,230),(-60,236),(-20,-196),-100,oh=(20,-190),bd=-10), gsm=gp(150,46,130,-110,(110,118),60,oh=(130,110),bd=16),
 wr1=ps(270,14,(150,190),(-120,236),(60,-40),-60,oh=(-60,20)), wr2=ps(270,14,(-110,236),(150,170),(-60,20),-60,oh=(60,-40)),
 shth0=ps(280,-12,(70,190),(-60,210),(-90,-60),-120,oh=(-80,-40)), shth=ps(280,24,(20,220),(-110,180),(170,-60),-20,oh=(150,-30)), nethr0=gp(250,-22,100,-112,(20,40),-60,oh=(-110,-80)), nethr=gp(230,30,150,-126,(20,60),-60,oh=(190,-70)), pull=gp(206,-34,150,-90,(60,20),-60,oh=(40,30)),
 netf=ps(280,26,(60,150),(20,170),(60,20),40,bd=20,oh=(50,40)), hsnap=gp(258,-22,90,-92,(50,40),20,bd=-26,hd=-44,oh=(-20,60)), hsnap2=gp(256,16,80,-104,(60,60),20,bd=14,hd=36,oh=(30,80)), dbl=gp(222,44,90,-110,(50,30),20,bd=30,hd=18,oh=(70,40)),
 jdive=ps(280,20,(-30,190),(-110,170),(40,-150),-100,oh=(10,-150),bd=4), stab=gp(176,40,140,-120,(120,60),76,bd=10), smash=ps(280,40,(30,190),(-110,160),(120,40),60,oh=(120,30),bd=14),
 kdrop=ps(260,-6,(90,60),(-30,150),(-60,-90),-90,oh=(60,-80)), roll=gp(110,60,60,-20,(50,40),40,bd=40,hd=20,oh=(60,60)),
 iai=gp(196,30,150,-140,(-60,60),170,oh=(-70,50)), iaih=ps(250,30,(170,220),(-150,190),(190,-40),-14,oh=(-60,60)), sheath=gp(160,10,110,-90,(-10,60),160,bd=6,oh=(-60,66)), lookd=gp(286,8,50,-50,(60,100),70,bd=14,hd=34,oh=(20,90)), laugh=gp(284,-12,70,-70,(60,70),60,bd=-10,hd=-14,oh=(-70,60)),
 smk=gp(210,10,90,-90,(40,-90),-60,oh=(56,-86)), smk2=gp(230,8,90,-90,(40,-90),-60,oh=(56,-86)),
 guard=gp(262,10,86,-104,(74,34),-52), low=gp(222,20,120,-120,(30,60),-35), stand=gp(296,0,26,-30,(36,112),62,oh=(6,120)),
 run=gp(262,30,90,-90,(-64,66),158), runhi=gp(262,26,90,-90,(-10,-70),-140),
 crouch=gp(176,30,70,-64,(-40,70),150), leap=ps(280,16,(60,210),(-70,236),(-30,-90),-140),
 over=gp(280,-16,70,-96,(-16,-132),-148,bd=-6), slam=gp(186,44,150,-134,(118,40),22,bd=12), slamf=gp(174,50,150,-134,(108,74),34,bd=14),
 aover=ps(280,-16,(70,150),(-70,170),(-24,-134),-158,bd=-14,hd=-4), ahit=ps(280,26,(20,216),(-96,176),(126,-12),-14,bd=10), afol=ps(280,40,(30,200),(-110,150),(84,84),66,bd=14),
 upw=gp(228,24,110,-116,(-36,88),142), uph=gp(262,2,140,-110,(120,-46),-30), upf=gp(286,-14,120,-100,(56,-140),-112,bd=-8),
 dnw=gp(284,-12,76,-100,(-4,-138),-136), dnh=gp(236,26,150,-124,(130,-6),2,bd=6), dnf=gp(214,34,150,-124,(74,92),74,bd=8),
 thw=gp(246,-4,90,-110,(-66,16),2), thh=gp(212,30,190,-150,(168,-22),0),
 blk=gp(252,-8,92,-112,(92,-24),-82), blkh=gp(236,-4,100,-110,(44,-126),-8), brace=gp(214,14,130,-140,(96,-20),-78),
 kw=ps(282,-6,(74,96),(-16,266),(-34,6),-150), kick=ps(276,-34,(262,-26),(-6,260),(-60,24),-168,bd=10), kickr=ps(276,-14,(90,120),(-20,262),(-30,30),-150),
 fkick=ps(280,-30,(268,6),(-26,112),(-60,10),-170,bd=12),
 hurt=gp(262,-30,96,-66,(66,64),-10,bd=-16,hd=-16), ahurt=ps(280,-26,(66,206),(-20,232),(44,84),30,bd=-22,hd=-16), fly=ps(280,34,(196,70),(176,120),(110,-10),-14,bd=12,hd=8),
 tuck=ps(280,44,(66,84),(28,96),(54,64),40,bd=26,hd=16), lay=ps(280,0,(24,268),(-14,262),(30,80),62), arch=ps(280,-34,(40,220),(-40,214),(-30,-80),-150,bd=-24,hd=-20),
 skid=gp(168,38,160,-140,(-74,8),-172,oh=(96,120)), skidb=gp(196,30,176,-120,(76,22),-40),
 limbo=ps(108,-72,(120,86),(60,92),(-52,42),172,bd=-8,hd=6), rise=gp(228,18,110,-90,(20,50),-30),
 thrw=gp(250,-22,110,-116,(-66,-84),-160,oh=(110,-20)), thrh=gp(232,30,170,-130,(140,-46),-20,oh=(-40,50)), empty=gp(262,6,84,-100,(58,46),-40,oh=(26,64)),
 upcw=gp(196,26,120,-100,(-30,96),60,oh=(60,20)), upc=ps(296,-16,(60,276),(-50,268),(96,-168),-90,bd=-10,oh=(-30,60)),
 kneel=gp(150,16,104,-70,(92,14),84,bd=10,hd=14), roar=gp(258,-20,110,-116,(-60,30),150,bd=-18,hd=-18,oh=(-70,40)), howl=gp(268,-8,100,-110,(-40,70),120,bd=-12,hd=-30,oh=(-60,60)),
 stomp0=ps(290,-12,(96,120),(-30,272),(-20,-110),-140), stomp=gp(204,30,140,-124,(70,70),60,oh=(-50,20)), ice=gp(258,-4,70,-80,(80,20),-60),
 lock=gp(226,24,120,-150,(104,-30),-62), hbw=gp(240,-18,110,-130,(74,10),-60,bd=-22,hd=-12), hb=gp(230,38,140,-140,(66,50),-50,bd=26,hd=14),
 chg=gp(214,-6,140,-130,(-30,-120),-116), high=gp(268,-10,110,-120,(10,-150),-92,bd=-8), adash=ps(270,34,(-20,214),(-120,180),(-70,40),166,bd=6),
 slide=gp(150,24,150,-140,(-40,60),168,bd=6), back=gp(288,2,40,-46,(26,104),70,oh=(-10,110)), sway=gp(270,-10,50,-60,(30,96),76,bd=8,hd=14,oh=(-10,100)))
def eas(u,e):
    if e=='io': return u*u*(3-2*u)
    if e=='out': return 1-(1-u)**3
    if e=='in': return u**2.6
    if e=='hit': return u**3.4
    return u
TH,SH_=133.,142.
def ik2(a,h,l1,l2,bend):       # joint on the side "bend" of the line a->h
    dx,dy=h[0]-a[0],h[1]-a[1]; d=math.hypot(dx,dy) or 1; m=(l1+l2)*.992
    if d>m: h=(a[0]+dx/d*m,a[1]+dy/d*m); d=m
    if d<abs(l1-l2)+8: d=abs(l1-l2)+8
    c=clamp((l1*l1+d*d-l2*l2)/(2*l1*d),-1,1); b=math.atan2(dy,dx); q=math.acos(c); E=[(a[0]+math.cos(b+s*q)*l1,a[1]+math.sin(b+s*q)*l1) for s in(1,-1)]
    return max(E,key=lambda v:(v[0]-a[0])*bend[0]+(v[1]-a[1])*bend[1]),h
class Man:
    def __init__(s,name,x,wl2,grips,sc=1.): s.sc=sc; s.name,s.K,s.g2,s.free=name,[],wl2,[]; s.grips=grips; s.x0=x
    def k(s,t,pose,x,y=None,rot=0.,e='io',f=None,ap=0.,run=False):
        P_=dict(PO[pose]) if isinstance(pose,str) else dict(pose); f=f if f is not None else (s.K[-1]['f'] if s.K else 1)
        s.K.append(dict(t=t,P=P_,x=float(x)/s.sc,y=None if y is None else y/s.sc,rot=rot,e=e,f=f,ap=ap/s.sc,run=run,n=pose)); return s
    def seg(s,t):
        K=s.K
        if t<=K[0]['t']: return K[0],K[0],0.
        for a,b in zip(K,K[1:]):
            if t<b['t']: return a,b,(t-a['t'])/(b['t']-a['t'])
        return K[-1],K[-1],0.
    def st(s,t):
        a,b,u=s.seg(t); A_,B_=a['P'],b['P']; e=eas(u,b['e']); r={}
        air=a['y'] is not None or b['y'] is not None
        for k in('h','ln','bd','hd','wa','two'): r[k]=lerp(A_[k],B_[k],e)
        for k in('g','oh'): r[k]=(lerp(A_[k][0],B_[k][0],e),lerp(A_[k][1],B_[k][1],e))
        r['rot']=lerp(a['rot'],b['rot'],u if air and b['e'] in('io','lin') else e); f=a['f'] if u<1 else b['f']; r['f']=f
        ya=a['y'] if a['y'] is not None else A_['h']; yb=b['y'] if b['y'] is not None else B_['h']; ux=u if (air and b['e']=='io') or b['run'] else e; uy=u if air and b['e']=='io' else e
        r['x']=lerp(a['x'],b['x'],ux); r['y']=lerp(ya,yb,uy)+4*b['ap']*uy*(1-uy); r['air']=air; R=math.radians(r['rot']); ca,sa=math.cos(R),math.sin(R)
        L=[]
        for q in('lf','lb'):
            if not air and not b['run']:          # both on the floor: feet stay, or step
                p0,p1=a['x']+a['f']*A_[q][0],b['x']+b['f']*B_[q][0]; d=abs(p1-p0)
                if d<16: X=p0+(p1-p0)*e; li=0
                else: v=clamp((u-(.0 if q=='lf' else .12))/.80) if b['e']!='hit' else clamp(u/.95)**1.6; v=v*v*(3-2*v); X=p0+(p1-p0)*v; li=min(70,.22*d)*math.sin(math.pi*v)*(1 if b['e']!='out' else .12)
                L.append((f*(X-r['x']),r['y']-16-li))
            elif b['run']:
                ph=(r['x']-a['x'])/640.*(1 if b['x']>a['x'] else -1)+(0 if q=='lf' else .5); L.append(runft(ph,r['y']))
                w=min(1,u*6,(1-u)*6); o=(lerp(A_[q][0],B_[q][0],u),r['y']-16); L[-1]=(lerp(o[0],L[-1][0],w),lerp(o[1],L[-1][1],w))
            else: L.append((lerp(A_[q][0],B_[q][0],e),lerp(A_[q][1],B_[q][1],e)))
        if b['run']: r['y']+=14*abs(math.sin((r['x']-a['x'])/640.*6.283))
        r['L']=L; r['c']=(ca,sa); return r
    def tw(s,r,p):      # body frame (forward, down) -> world
        ca,sa=r['c']; X,Y=p[0]*ca-p[1]*sa,p[0]*sa+p[1]*ca; return (r['x']+r['f']*X,-r['y']+Y)
    def rig(s,t):
        P_,G,an,r=s.rig0(t)
        if s.sc!=1.: P_=P_*s.sc; G=(G[0]*s.sc,G[1]*s.sc); r=dict(r,x=r['x']*s.sc,y=r['y']*s.sc)
        return P_,G,an,r
    def rig0(s,t):
        r=s.st(t); up=lambda a:(math.sin(math.radians(a)),-math.cos(math.radians(a))); a1=r['ln']; a2=a1+r['bd']; a3=a2+r['hd']
        c=(68*up(a1)[0],68*up(a1)[1]); nk=(c[0]+46*up(a2)[0],c[1]+46*up(a2)[1]); hd=(nk[0]+31*up(a3)[0],nk[1]+31*up(a3)[1]); fw=(-up(a2)[1],up(a2)[0]); sh=(nk[0]-up(a2)[0]*16,nk[1]-up(a2)[1]*16)
        wa=math.radians(r['wa']); g=(c[0]+r['g'][0],c[1]+r['g'][1]); d=(math.cos(wa),math.sin(wa)); h1=(g[0]+d[0]*s.grips[0],g[1]+d[1]*s.grips[0]); h2=(g[0]+d[0]*s.grips[1],g[1]+d[1]*s.grips[1]); o=(c[0]+r['oh'][0],c[1]+r['oh'][1]); k=r['two']; h2=(lerp(o[0],h2[0],k),lerp(o[1],h2[1],k))
        B={}; B['hip']=(0,0); B['chest']=c; B['neck']=nk; B['head']=hd; bend=(-fw[0]*.35+.0,1.)
        for n,h,sx in(('R',h1,8),('L',h2,-6)):
            a_=(sh[0]+fw[0]*sx,sh[1]+fw[1]*sx); e_,h_=ik2(a_,h,112.,112.,(-.55,1.)); B['sh'+n],B['el'+n],B['ha'+n]=a_,e_,h_
        for n,q,sx in(('L',r['L'][0],7),('R',r['L'][1],-7)):
            a_=(sx,4); k_,f_=ik2(a_,q,TH,SH_,(1.,-.12)); B['th'+n],B['kn'+n],B['ft'+n]=a_,k_,f_; sh_=(f_[0]-k_[0],f_[1]-k_[1]); m=math.hypot(*sh_) or 1; ta=math.atan2(sh_[1],sh_[0])-1.45
            if not r['air'] or r['L'][0 if n=='L' else 1][1]>r['y']-60: ta=-math.atan2(r['c'][1],r['c'][0])*0+0.02
            B['to'+n]=(f_[0]+math.cos(ta)*36,f_[1]+math.sin(ta)*36)
        z=dict(L=24.,R=-24.); P_=np.zeros((18,3))
        for n,v in B.items(): X,Y=s.tw(r,v); P_[J[n]]=(X,Y,z.get(n[-1],0.) if n[:2] in('sh','el','ha','th','kn','ft','to') and n not in('chest',) else 0.)
        G=s.tw(r,g); q=s.tw(r,(g[0]+d[0],g[1]+d[1])); an=math.degrees(math.atan2(q[1]-G[1],q[0]-G[0])); return P_,G,an,r
    def at(s,t): return s.rig(t)[0]
    def wpn(s,t): _,g,a,_=s.rig(t); return g,a
def runft(ph,y):         # one foot of a sprint, relative to the hip
    q=ph%1
    if q<.36: u=q/.36; return (lerp(150,-190,u),y-16)
    u=(q-.36)/.64; return (lerp(-190,150,u*u*(3-2*u)),y-16-150*math.sin(math.pi*min(1,u*1.15))**.9*(1 if u<.87 else .8)*(1-.35*u))
