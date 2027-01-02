exec(open('/home/claude/studio/usb17/head.py').read())
import os,sys
_HERE=os.path.dirname(os.path.abspath(__file__))
exec(open(_HERE+'/spec.py').read().replace('def dial(',"REW0=1e9; REWD=.55\ndef dial(",1))
TAILSRC__=open('/home/claude/studio/usb17/tail.py').read()
def rep(a,b):
    global TAILSRC__
    assert TAILSRC__.count(a)==1,a; TAILSRC__=TAILSRC__.replace(a,b)
rep('ZFIX=.9;','ZFIX=1.0;')
rep('afterimages(cv,t); ','')
rep('for t0,x,s in DUSTS:','for t0,x,s in []:')
rep("MARGIN=globals().get('MARGIN_',190)","MARGIN=195")
rep("xs+=[p[J[q]][0] for q in ('hip','head')]","xs+=list(p[:,0])")
rep("_cx=_camx()\n","""_at1={n:M[n].at for n in 'SG'}
def _fit(t):
    if hidden('S',t) or hidden('G',t): return 0.
    p=_at1['S'](t); q=_at1['G'](t); x=np.concatenate([p[:,0],q[:,0]])
    ex=max(0,(x.max()-x.min())-(1080-220)/ZFIX); return math.copysign(ex/2,q[J['hip']][0]-p[J['hip']][0])
def _gap(t):                      # never let the two bodies stand inside each other
    if hidden('S',t) or hidden('G',t): return 0.
    d=1. if t<6.2 else -1.
    p=_at1['S'](t); q=_at1['G'](t)
    sx=_fit(t); g=d*((q[J['hip']][0]-sx)-(p[J['hip']][0]+sx))
    dy=abs(q[J['hip']][1]-p[J['hip']][1])
    near=min([abs(t-h[0]) for h in HITS if h[7]]+[9.])
    want=200+70*max(0,min(1,(near-.06)/.14))
    return d*max(0,want-g)*max(0,min(1,(420-dy)/160))
def _wrap2(n,sg):
    def at(t):
        p=_at1[n](t).copy(); g=_gap(t); frozen=STOP[0]<=t<STOP[1]
        push=(0. if frozen else -g/2) if n=='S' else (g if frozen else g/2)
        p[:,0]+=sg*_fit(t)+push; p[:,1]+=max(0,-990-p[:,1].min()); return p
    M[n].at=at
_wrap2('S',1); _wrap2('G',-1)
_cx=_camx()
""")
CUT__=TAILSRC__.index("if __name__=='__main__':")
exec(TAILSRC__[:CUT__])
ps=open('/home/claude/studio/usb17/post.py').read()
a0="ex,ey=h[0]+ux*190,h[1]+uy*190; cv.drawLine"
ps=ps.replace("elif kind in('LIGHT','PIRATE'):","elif kind=='CLOCK':\n        ex,ey=h[0]+ux*210,h[1]+uy*210; cv.drawLine(h[0]-ux*80,h[1]-uy*80,ex,ey,SP(c[0],24)); cv.drawLine(h[0]-ux*80,h[1]-uy*80,ex,ey,SP(c[2],10)); cv.drawPath(poly([(ex+ux*80,ey+uy*80),(ex-uy*44,ey+ux*44),(ex+uy*44,ey-ux*44)]),P(c[2])); cv.drawCircle(h[0]-ux*80,h[1]-uy*80,26,SP(c[2],12))\n    elif kind in('LIGHT','PIRATE'):")
ps=ps.replace("if kind=='PIRATE':","if kind=='CLOCK':\n        dial(cv,0,-128,46,o*4,255,6,(255,255,255))\n    elif kind=='PIRATE':")
# giant cutlass for the opening
a2="px,py=-uy,ux; L=200 if kind=='LIGHT'"
assert a2 in ps
ps=ps.replace(a2,"gk=1+1.3*max(0,min(1,(.62-t)/.24)) if t<.72 else 1\n        px,py=-uy,ux; cv.save(); cv.translate(h[0],h[1]); cv.scale(gk,gk); cv.translate(-h[0],-h[1]); L=200 if kind=='LIGHT'")
a3="SP((150,100,10),18))"
assert a3 in ps
ps=ps.replace(a3,a3+"; cv.restore()",1)
exec(ps)
if os.environ.get('KIT'): exec(open('/home/claude/studio/usb17/motionkit.py').read())
# the rewind: output time goes back over the first swing, then carries on
_bt,_bo=anim_t,out_t; RA=.72; REWD=.55; REW0=_bo(RA)
def anim_t(o):
    if o<REW0: return _bt(o)
    if o<REW0+REWD:
        u=(o-REW0)/REWD; u=u*u*(3-2*u); return RA-.002-u*(RA-.08)
    return _bt(o-REWD)
def out_t(a): return _bo(a) if a<RA else _bo(a)+REWD
NF=int((_O[-1]+REWD)*FPS)
exec(TAILSRC__[CUT__:])
