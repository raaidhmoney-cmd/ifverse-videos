# chor3 fights -> primitives, capes that swing with every spin and roll, step and hit times
import sys,os,math,pickle,numpy as np; os.chdir('/home/claude/studio/usb2'); sys.path[:0]=['/home/claude/studio/usb2','/home/claude/studio/usb2/f3']
import scene_pre2 as P, scene_duel2 as D, chor3, pre2d
GY=898.; CL,CW=P.CL,P.CW
def tl(*S): T=[]; [T.extend([a+(b-a)*i/n for i in range(n)]) for a,b,n in S]; return T
T3=dict(V1=tl((0,46,46),(46,48.5,6),(48.5,70,21),(70,74,14),(74,94,17)),V2=tl((0,51,51),(51,62,16),(62,67.5,6),(67.5,71,10),(71,88,13)),V3=tl((0,7.5,7),(7.5,9.5,8),(9.5,17.5,8),(17.5,24,20),(24,32,8),(32,34.5,8),(34.5,56,15)),
 K1=tl((0,9.5,10),(9.5,12,5),(12,17.5,6),(17.5,20,7),(20,48,28),(48,50,5),(50,66,15),(66,70,7),(70,92,18)),K2=tl((0,22,22),(22,34,20),(34,56,22),(56,60,12),(60,88,20)))
def conv(prims,MI): inv={v:k for k,v in MI.items()}; return [(int(p[0]),inv[int(p[1])],[float(x) for x in p[2:24]]+[0]*(24-len(p))) for p in prims]
def JJ(fi,t,nm,shots):
    J=pre2d.jj(fi,t); k=fi.kind; w,d=J['wN'],J['d']; at=lambda q:(w[0]+d[0]*q,w[1]+d[1]*q); J['f']=t; J['n']=nm; J['l']=t
    if k not in('fk','ik'): r={'hammer':(128,186),'spear':(168,250),'axe':(80,150),'twin':(20,175),'shield':(-40,40),'archer':(0,10)}[k]; J['base'],J['tip']=at(r[0]),at(r[1])
    if k=='archer': J['nock']=not any(a<=t<a+7 for a,_ in shots) and t<33
    return J
def fwd(p,hip,y,r):   # figure space -> world (rolled about the hip, then turned)
    x,yy,z=p[...,0]-hip[0],p[...,1]-hip[1],p[...,2]; c,s=math.cos(r),math.sin(r); x,yy=x*c-yy*s,x*s+yy*c; c,s=math.cos(y),math.sin(y); return np.stack([x*c+z*s+hip[0],yy+hip[1],-x*s+z*c],-1)
def inv(p,hip,y,r):
    x,yy,z=p[...,0]-hip[0],p[...,1]-hip[1],p[...,2]; c,s=math.cos(y),math.sin(y); x,z=x*c-z*s,x*s+z*c; c,s=math.cos(r),math.sin(r); x,yy=x*c+yy*s,-x*s+yy*c; return np.stack([x+hip[0],yy+hip[1],z],-1)
def cloth(get,sg,n,w=0):   # get(t)->J ; one cape per whole frame of fight time, 8 sub steps
    out=[]; pos=None; back0=-sg; u=np.linspace(-1,1,CW); Z=1.6
    for f in range(-22,n+1):
        for sub in range(8):
            t=max(0,f+sub/8) if f>=0 else 0.; J=get(min(t,n-1e-3)); hip=J['hip']; Y,Rl=J['yaw'],J['roll']; sx,sy=J['sh']; hx,hy=hip; back=back0; q_=(u+1)*.5
            an=np.stack([sx+(hx-sx)*q_*.62+back*(13+5*np.sin(q_*3.1)),sy-12+(hy-sy)*q_*.62,(-8+10*np.sin(u*2.2))*Z],-1)
            if pos is None:
                v=np.arange(CL)[:,None]; pos=np.stack([an[None,:,0]+back*v*14.,an[None,:,1]+v*4.5+u[None]*v*4.6,np.repeat(an[None,:,2],CL,0)+6*np.sin(v*.6+u[None]*4)],-1); rest_u=np.linalg.norm(np.diff(pos,axis=1),axis=-1); pos=fwd(pos,hip,Y,Rl); prev=pos.copy(); rest_v=15.5
            A=fwd(an,hip,Y,Rl); dt=1/8; tt=f+sub/8; vel=(pos-prev)*.985; m=np.linalg.norm(vel,axis=-1,keepdims=True); vel*=np.minimum(1,9/np.maximum(m,1e-6)); prev=pos.copy(); gu=1+.5*math.sin(tt*.23+w)+.4*math.sin(tt*.61); vv=np.arange(CL)[:,None]/CL; wind=np.zeros_like(pos); boost=1+1.5*max(0,J['pw']-1); b2=back*math.cos(Y)
            wind[...,0]=b2*(1.7+.8*gu)*boost+.8*np.sin(tt*.55+vv*5+np.arange(CW)*.35); wind[...,1]=1.05-1.0*max(0,J['pw']-1)*1.3+.6*np.sin(tt*.8+vv*7); wind[...,2]=1.9*np.sin(tt*.42+vv*6+np.arange(CW)*.7); pos=pos+vel+wind*dt*dt*3.; pos[0]=A
            for it in range(12):
                for ax in(0,1):
                    for par in(0,1):
                        if ax==0: m=(CL-par)//2; a_,b_=pos[par:par+2*m:2],pos[par+1:par+1+2*m:2]; r_=rest_v; wa=np.where((np.arange(m)*2+par)[:,None,None]==0,0.,.5); wb=1-wa
                        else: m=(CW-par)//2; a_,b_=pos[:,par:par+2*m:2],pos[:,par+1:par+1+2*m:2]; r_=rest_u[:,par:par+2*m:2][...,None]; wa=wb=.5
                        d=b_-a_; L=np.linalg.norm(d,axis=-1,keepdims=True)+1e-6; c=d*(1-r_/L); a_+=c*wa; b_-=c*wb
                pos[0]=A
            lo=inv(pos,hip,Y,Rl); l0=lo.copy()
            for p,q,r in((J['hip'],J['ch'],34),(J['hip'],J['kF'],24),(J['hip'],J['kN'],24)):
                pa=lo[1:,:,:2]-np.array(p); ba=np.array(q)-np.array(p); h=np.clip((pa@ba)/(ba@ba),0,1); c=pa-h[...,None]*ba; z=lo[1:,:,2]/Z*.8; L=np.sqrt((c**2).sum(-1)+z**2)+1e-6; k=np.clip(r/L-1,0,None); lo[1:,:,0]+=c[...,0]*k; lo[1:,:,1]+=c[...,1]*k; lo[1:,:,2]+=lo[1:,:,2]*k; s_=(lo[1:,:,0]-(p[0]+h*ba[0]))*back; m_=(s_<16)&(L<r*1.6); lo[1:,:,0]+=np.where(m_,back*(16-s_)*.35,0)
            pos=pos+fwd(lo,hip,Y,Rl)-fwd(l0,hip,Y,Rl); pos[...,1]=np.minimum(pos[...,1],GY-3)
        if f>=0: lo=inv(pos,hip,Y,Rl); lo[...,2]/=Z; out.append(lo.astype(np.float32))
    return out
def pk(J,cape):
    k=J['k']; MI,rg=(D.MI,D.rig(J,k=='fk')) if k in('fk','ik') else (P.MI,P.rig2(J)); d=dict(k=k,s=J['s'],prims=conv(rg,MI),cape=cape,x=float(J['hip'][0]),yaw=J['yaw'],roll=J['roll'],hh=float(GY-J['hip'][1]))
    for q in('base','tip','hd','sh','wF','wN','d','aN','aF','hip'): d[q]=tuple(map(float,J[q]))
    return d
def world(d,p): q=fwd(np.array([p[0],p[1],0.]),d['hip'],d['yaw'],d['roll']); return (float(q[0]),float(q[1]))
def seg(a,b,c,d):
    best=(1e9,None)
    for u in np.linspace(0,1,25):
        p=np.array(a)*(1-u)+np.array(b)*u
        for v in np.linspace(0,1,25):
            q=np.array(c)*(1-v)+np.array(d)*v; e=float(((p-q)**2).sum())
            if e<best[0]: best=(e,(p+q)/2)
    return tuple(map(float,best[1]))
def fight(nm,T,cape=True):
    X=chor3.FIGHTS[nm](); shots=[h for h in X['hits'] if h[1]=='shot']; get=[(lambda t,p=p:JJ(p,t,nm,shots)) for p in X['P']]; n=X['n']; C=[cloth(g,p.s,n,i) if cape and p.kind in('fk','ik','axe','archer') else None for i,(g,p) in enumerate(zip(get,X['P']))]
    def cp(i,t):
        if C[i] is None: return None
        j=min(n-1,int(t)); u=t-j; return C[i][j]*(1-u)+C[i][min(n,j+1)]*u
    def at(t): return [pk(get[i](t),cp(i,t)) for i in(0,1)]
    fr=[at(t) for t in T]; H=[]
    for t,ty in X['hits']:
        a,b=at(t); W=lambda d,q:world(d,d[q])
        if ty in('clash','big','graze','huge'):
            p=seg(W(a,'base'),W(a,'tip'),W(b,'base'),W(b,'tip')) if nm!='V1' else W(a,'tip')
        elif ty=='bash': p=W(b,'wN')
        elif ty=='finish': p={'V1':world(a,(a['hd'][0]+30,a['hd'][1]+34)),'V2':W(a,'tip'),'V3':W(a,'wN')}[nm]
        elif ty=='kick': p=(a['hip'][0]+30,a['hip'][1]-60)
        elif ty in('ground','stab'): d=a if ty=='ground' else b; p=(W(d,'tip')[0],GY)
        elif ty=='wall': p=(1290.,GY-150)
        else: d={'land':b,'skid':b,'fall':a,'sweep':b,'slide':b,'miss':a,'shot':a}[ty]; p=(W(d,'hip')[0],GY)
        if nm=='V3' and ty=='clash': p=world(b,b['tip'])
        H.append((t,ty,p))
    L=[[(tt,f,x) for tt,f,x in p.lands()] for p in X['P']]
    return dict(T=T,fr=fr,hits=H,lands=L,kinds=[p.kind for p in X['P']],x={k:v for k,v in X.items() if k in('arrows','spikes','wave','wall')},n=n)
if __name__=='__main__':
    o={k:fight(k,T) for k,T in T3.items()}; o['S1']=fight('S1',[float(t)*1.25 for t in range(2,34)]); o['pairs']={k:fight(k,[float(t) for t in range(0,chor3.FIGHTS[k]()['n'],2)],False)['fr'] for k in('V1','V2')}
    pickle.dump(o,open('f3/film3.pkl','wb')); print({k:(len(v['T']),[(h[0],h[1],tuple(int(q) for q in h[2])) for h in v['hits']]) for k,v in o.items() if k!='pairs'})
