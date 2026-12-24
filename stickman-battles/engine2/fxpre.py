H1,H2,H3,H4=(645.,592.),(1147.,492.),(898.,560.),(545.,596.)
def bursts():
    B=[]; r=np.random.RandomState(5)
    def add(f0,p,n,col,sp,ang=(0,6.283),life=(10,30),g=.55,size=(1.,2.6),kind='spark',grow=0): B.append(dict(f=f0,p=p,n=n,col=col,g=g,kind=kind,grow=grow,a=r.uniform(*ang,n),s=sp*r.gamma(1.6,.5,n),l=r.uniform(*life,n),w=r.uniform(*size,n),t=r.uniform(0,1,n)))
    F_,I_=(9,3.3,.7),(1.2,4.4,9)
    for f,p in((138.2,H1),(191.2,H2),(224,H3)): add(f,p,110,F_,28,life=(7,24)); add(f,p,90,I_,28,life=(7,24),g=.4); add(f,p,36,(.9,.9,1.),4,life=(14,30),kind='smoke',size=(20,46),g=-.03,grow=1.5)
    add(224,H3,60,(5,7,9),20,life=(10,26),size=(2.5,5)); add(145.4,H4,60,I_,24,ang=(2.2,4.2),life=(6,18))
    return B
BU=bursts()
def dustevents():
    r=np.random.RandomState(8); E=[]
    def e(f,x,n,sx=60,vy=-1.2,vx=0,s=(30,80),l=(18,44),a=.5):
        for i in range(n): E.append((f+r.uniform(-1,1),x+r.normal(0,sx),GY-r.uniform(0,18),vx+r.normal(0,1.5),vy*r.uniform(.2,1.4),r.uniform(*s),r.uniform(*l),a*r.uniform(.5,1),r.randint(0,900)))
    for f in range(92,124,2):
        for a in range(6): J=state(f,a); e(f,J[7] if J[8]<J[10] else J[9],3,18,-1.4,-1.6*ACT['R'][a]['s'],(22,62),(16,32),.5)
    e(138.3,420,18,50,-1.6,-1.); e(138.3,860,16,50,-1.4,1.4); e(159,40,24,50,-2.,-1.4,(30,84),(18,40),.65)
    for f in range(159,166): e(f,state(f,0)[7],4,26,-1.3,-2,(22,60),(16,30),.55)
    e(170,1440,10,40,-1.4,1.); e(191.5,1080,22,70,-1.8,0); e(207,1476,12,40,-1.6,1)
    for f in range(208,222,2): J=state(f,1); e(f,J[7] if J[8]<J[10] else J[9],4,18,-1.4,-1.6,(22,60),(16,32),.55)
    e(224.4,780,16,60,-1.6,-1); e(229,800,14,40,-1.8,-1)
    for f in range(52,66,2): e(f,586,4,120,-1.6,0,(24,60),(18,40),.4)
    for f in range(77,92,2): e(f,1334,4,120,-1.6,0,(24,60),(18,40),.4)
    return E
DUST=dustevents()
def mkready():
    r=random.Random(4); S=[]
    for red in(1,0):
        for ri,row in enumerate((78,72,66,56,48,42)):
            for i in range(15 if row>60 else 10): sg=-1 if red else 1; S.append((row,sg*(1.7+i*1.18+(ri%2)*.6+r.uniform(-.12,.12)),red,r.uniform(0,30),'ready',r.uniform(.94,1.08)))
    return sorted(S,key=lambda s:-s[0])
READY=mkready()
def armyset(f):
    n,l,_,_=shot(f)
    if n in('W','K1','K2'): return READY
    if n=='R': return [(row,x-(1 if x>0 else -1)*(l*.13)*(1+.1*math.sin(ph)),red,ph,'charge',sz) for row,x,red,ph,m,sz in READY]
    return ARMY
def lightsat(f):
    L=[]; r=random.Random(int(f*3)); n=shot(f)[0]
    if n in('W','R'): return [[*JJ(f,a)['tip'],75,*[v*1.6 for v in ((1.,.40,.09) if ACT[n][a]['s']>0 else (.16,.50,1.))],70] for a in range(len(ACT[n])-2,len(ACT[n]))]
    for a,A0 in enumerate(ACT[n]):
        J=JJ(f,a); col=(1.,.40,.09) if A0['s']>0 else (.16,.50,1.); kg=A0['k'] in('fk','ik'); k=(1.3+3.2*J['pw'] if kg else 1.+1.6*J['pw'])*(.86+.28*r.random())
        for u in((.35,.85) if kg else (.6,)): p=[J['base'][i]+(J['tip'][i]-J['base'][i])*u for i in(0,1)]; L.append([*p,75,*[v*k for v in col],78])
    for h,f0 in((H1,138.2),(H2,191.2),(H3,224)):
        t=f-f0
        if 0<=t<12 and shot(f0)[0]==n: a=5*math.exp(-t/2.2)+.8; L.append([*h,95,a,a*.80,a*.60,95])
    return L
def eyegain(f):
    n,l,_,_=shot(f)
    if n=='W': return .55,.55
    if n in('K1','K2'): t0=6 if n=='K1' else 5; g=.02 if l<t0 else 1.+3.2*math.exp(-(l-t0)/3.); return g,g
    return 1.,1.
