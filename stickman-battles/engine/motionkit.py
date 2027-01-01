# Impact feel, applied over tail.py: trauma^2 smooth shake + kick along the strike, punch-in on big hits, squash on the victim.
# Ideas read (not copied): Eiserloh trauma shake as in CodingQuests/godot-game-feel-lab (MIT): decay 1.5/s, squash with elastic return.
_base_cam, _base_body = cam, body
def _noise(x,s): return .6*math.sin(x*1.0+s)+.3*math.sin(x*2.31+s*1.7)+.1*math.sin(x*4.87+s*2.9)
def _ease(u): u=max(0,min(1,u)); return u*u*(3-2*u)
_BIG=[h for h in HITS if h[6]!='block' and h[5]>=2.6]
def cam(o,t):
    cx,cy,z,_,_,roll=_base_cam(o,t)
    tr=kx=ky=env=0.; focus=cx
    for h in HITS:
        if h[6]=='block': continue
        d=o-out_t(h[0])
        if 0<=d<.6:
            tr+=max(0,min(.75,.22*h[5])-1.6*d)
            (ax,ay),(vx,vy)=contact(h); L=math.hypot(vx-ax,vy-ay) or 1; k=11*h[5]*math.exp(-d/.045)*math.cos(d*55)
            kx+=(vx-ax)/L*k; ky+=(vy-ay)/L*k
    for h in _BIG:
        d=o-out_t(h[0]); e=_ease((d+.09)/.09)*(1-_ease((d-.12)/.30))
        if e>env: env=e; focus=contact(h)[1][0]
    tr=min(1,tr); sx=tr*tr*38*_noise(o*70,1.3)+kx; sy=tr*tr*38*_noise(o*70,4.1)+ky
    z2=z*(1+.13*env)
    nx=cx+(focus-cx)*.45*env
    if env>0:
        xs=np.concatenate([M[n].at(t)[:,0] for n in 'SG' if not hidden(n,t)] or [np.array([nx])])
        half=540/z2-70; lo,hi=xs.max()-half,xs.min()+half
        if lo>hi: z2=max(z,540/((xs.max()-xs.min())/2+70)); nx=(xs.max()+xs.min())/2
        else: nx=min(hi,max(lo,nx))
    return nx, 8-(GY-1060)/z2, z2, sx, sy, roll
def body(n,o,t):
    p,P_=_base_body(n,o,t)
    for h in HITS:
        d=o-out_t(h[0])
        if h[3]==n and h[6]!='block' and 0<=d<.24:
            s=.13*min(1,h[5]/2.6)*math.exp(-d/.075)*math.cos(d*34)*_ease(d/.012)
            hx=p[J['hip'],0]; p=p.copy(); p[:,0]=hx+(p[:,0]-hx)*(1+s); p[:,1]*=(1-s)
            return p,figp(p,M[n].st(t)['f'],SZ,PAL[n],n=='S')
    return p,P_
