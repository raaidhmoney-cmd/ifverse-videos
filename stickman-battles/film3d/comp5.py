import sys,os; os.chdir('/home/claude/studio/usb2/f3'); _n=sys.argv[1]; _a5=sys.argv; sys.argv=['x','V1']; _s=open('compf.py').read(); exec(_s[:_s.index('def frame(f)')]); sys.argv=_a5; SH=_n
import pickle
CP=pickle.load(open(f'c5_{SH}.pkl','rb'))['T'] if os.path.exists(f'c5_{SH}.pkl') else None
NFR=dict(WP=31,RH=28,RS=20,FT=16,TP=28,V1a=len(CP) if SH=='V1a' else 0,KS=34,CS=21,V1b=42); NF=RR=NFR[SH]; DD=os.environ.get('RD','f5'); ACTION=True; SUBS={}
EXP=dict(WP=.95,RH=.90,RS=.90,FT=.95,TP=1.08,V1a=.90,KS=.86,CS=1.02,V1b=.90)[SH]
R=random.Random(sum(map(ord,SH))); side={'WP':0,'RH':0,'FT':0,'RS':1}.get(SH,.45); nE=dict(TP=60,CS=70).get(SH,130)
EM=[dict(x=R.gauss(0,1),y=R.random(),v=R.uniform(35,150),w=R.uniform(12,45),p=R.uniform(0,6.28),s=R.choice([1,1,2,2,3]),f=R.uniform(.3,1),z=R.uniform(.6,1.6),k='I' if R.random()<side else 'F',big=R.random()<(.12 if SH in('WP','RH','RS','KS') else .05),R=R.uniform(8,26)) for _ in range(nE)]
SEGM=[0]*NF; _pc=None
for f_ in range(NF):
    j=0
    if have(f_):
        b_=json.load(open(f'{DD}/{SH}{f_:03d}.json'))['cam']
        if _pc: g_=f_-_pc[0]; j=math.dist(_pc[1][0],b_[0])>.6*g_ or abs(_pc[1][2]-b_[2])>1.6*g_
        _pc=(f_,b_)
    SEGM[f_]=(SEGM[f_-1] if f_ else 0)+(1 if j else 0)
# a frame that was not drawn on its own takes the side of the cut it can copy from
_near=near
def near(f):
    a,b=_near(f)
    if a!=b and a>=0 and have(b) and b<NF and SEGM[a]!=SEGM[b]: return (a,a)
    return a,b
def rd(f,_r=rd):
    a,b=near(f); return rd1(a) if a==b else _r(f)
def J(f,_J=J):
    a,b=near(f); return json.load(open(f'{DD}/{SH}{a:03d}.json')) if a==b else _J(f)
CF=0; OD=os.environ.get('OD','out'); os.makedirs(OD,exist_ok=True)
def ex(q): return 0<=q<NF and have(q) and SEGM[q]==SEGM[CF]
def puff(a,x,y,age,s,k=.7,col=DUST,seed=0):
    r=s*(50+150*(1-math.exp(-age/7.))); al=k*math.exp(-age/15.)*min(1,(age+1)/2.); n=scr(T1,0,0,W,H,seed*300-age*3,age*5+seed*90,1.1)*.6+scr(T2,0,0,W,H,-seed*200+age*4,age*7)*.4
    m=np.exp(-((xx-x)/r)**2-((yy-y+r*.16)/(r*.36))**2)*np.clip(n*2.6-.75,0,1.1)*al; m=np.clip(G(m.astype(np.float32),3),0,.9)[...,None]; return a*(1-m)+m*np.array(col,np.float32)
def frame(f):
    global CF; CF=f; I=J(f); t=I['t']; a=cv2.resize(mblur(rd(f),f),(W,H),interpolation=cv2.INTER_CUBIC); a=np.nan_to_num(np.maximum(a,0),posinf=30); L=np.zeros((H,W,3),np.float32); D3=(.62,.76,.90) if SH=='RS' else DUST; u=f/max(1,NF-1)
    if SH in('RH','RS'): a=mist(a,900,130,.13,t,DUST,80 if SH=='RH' else -80,-20); a=mist(a,640,70,.12,t+4,DUST)
    if SH=='FT': a=mist(a,800,70,.24,t,DUST,110,-20); a=mist(a,960,110,.18,t+3,DUST,160,-30)
    if SH=='WP': a=mist(a,900,150,.12,t,DUST)
    if SH in('V1a','V1b','KS'): a=mist(a,900,110,.24,t,DUST); a=mist(a,620,60,.12,t+5,DUST)
    if SH=='CS': a=mist(a,900,150,.24,t,DUST)
    if SH=='TP': a=mist(a,540,420,.16,t,DUST,60,-10,None,.95)
    # eyes burn when they shout
    if SH in('WP','RH','RS'):
        e=np.interp(f,[20,27,NF],[0,1,1]) if SH=='WP' else np.interp(f,[8,14,NF],[0,1.,.8]); hx,hy,hz=I['h2'][0]; rad=560/max(.6,hz); br=np.clip(a.max(-1)-1.1,0,2.5); m=np.exp(-(((xx-hx)/(rad*.55))**2+((yy-hy)/(rad*.4))**2))*br*e; g=m[...,None]*np.array([.5,1.3,2.2] if SH=='RS' else [2.4,.85,.12],np.float32); a=a+g*.35+G(g,14)*.35+G(g,45)*.35
    glow=np.zeros((H,W,3),np.float32); sw=[]; pr=[I]+[J(f-h) if ex(f-h) else None for h in(1,2)]
    for i,(kd,b,tp) in enumerate(I.get('w2',[])):
        if b[2]<.25 or tp[2]<.25: continue
        path=[(0.,b,tp)]
        for h in(1,2):
            if pr[h] is None or len(pr[h]['w2'])<=i: break
            (_,b0,t0),(_,b1,t1)=pr[h-1]['w2'][i],pr[h]['w2'][i]; mv=math.hypot(t1[0]-t0[0],t1[1]-t0[1]); n_=min(12,int(mv/26)+1) if mv>6 else 0
            for s_ in range(1,n_+1): v=s_/n_; path.append((h-1+v,lp(b0,b1,v),lp(t0,t1,v)))
        pts=[]
        for age,bb,tt in path:
            sc=max(30,math.hypot(tt[0]-bb[0],tt[1]-bb[1]))/1.05; kk=1. if age==0 else .80-.22*age; r=random.Random(5+int(age*97)); n_=26 if age==0 else 20; king=SH=='KS'
            for q in range(n_): v=q/(n_-1); v=v if age==0 else .25+.75*v; x,y=lp(bb,tt,v); pts.append((x+r.gauss(0,.03*sc),y-r.uniform(-.02,.08)*sc-age*4,min(120 if not king else 46,r.uniform(.045,.10)*sc*kk*(1 if king else 2.2))))
        sw.append((kd,pts))
    for kd,pts in sw:
        k_={'F':.92,'I':.60}[kd]*(.9+.1*math.sin(f*1.9))*((.62 if CP[f]<66.4 else .95) if SH=='KS' else .55 if SH!='WP' else .40); o=flame(pts,kd,t,k_,{'F':1.25,'I':.8}[kd])
        if o: s,q,c=o; a[s]=a[s]*(1-np.clip(q*{'F':.35,'I':.15}[kd],0,.85))+c; glow[s]+=c
    if sw: a+=G(glow,18)*.24+G(glow,70)*.14
    for i,(fi,ty,pos) in enumerate(I.get('hits',[])):
        fi=int(round(fi))
        age=f-fi
        if age<0 or age>26 or (SEGM[fi]!=SEGM[f] and age>5): continue
        x,y,z=proj(I,pos); 
        if z<.3: continue
        sz=3.9/z; tl_=(CP[f]-CP[fi]) if CP else age
        if ty in('big','clash','bash','finish','huge','graze','kick'):
            g,nn,shd,rg,ss=dict(big=(.75,300,30,.6,.62),clash=(.6,240,14,.0,.5),bash=(.65,220,20,.4,.55),finish=(1.,420,54,.9,.85),huge=(1.1,520,64,1.,1.),graze=(.4,140,0,0,.4),kick=(.35,60,0,0,.4))[ty]; a=burst(a,L,I,x,y,age/24.,tl_*.6,g,None,f,nn,shd,rg,ss*sz); fz=math.exp(-age/.7)*(.34 if ty!='finish' else .8)*(ty not in('kick','graze')); a=a*(1+fz*.5)+fz*np.array([1.,.93,.82],np.float32)*.5
        if ty in('ground','fall','skid','land','stab','slide'):
            a=puff(a,x,y,tl_,sz*(1.9 if ty=='ground' else 1.1),.85 if ty=='ground' else .6,DUST,i)
            if ty=='ground': a=burst(a,L,I,x,y-10,age/24.,tl_*.6,.5,None,f,260,0,.0,.6*sz); fz=math.exp(-age/.8)*.35; a=a*(1+fz*.4)+fz*np.array([1.,.8,.5],np.float32)*.4
    if SH=='KS' and 'w2' in I and CP[f]>=49 and CP[f]<66.5:   # locked blades keep grinding
        (_,b0,t0),(_,b1,t1)=I['w2'][:2]; r=random.Random(f); hx,hy=[(b0[q]+t0[q]+b1[q]+t1[q])/4 for q in(0,1)]; q_=4./max(.6,(b0[2]+b1[2])/2)
        for i in range(34): an=r.uniform(-2.9,-.2); q=r.uniform(5,150)*q_; ln=r.uniform(12,70)*q_; line(L,hx+math.cos(an)*q,hy+math.sin(an)*q,hx+math.cos(an)*(q+ln),hy+math.sin(an)*(q+ln)+4,r.choice([1,2,3]),[v*r.uniform(.4,1) for v in(COLS['I'] if r.random()<.4 else COLS['F'])])
        dd=np.hypot(xx-hx,yy-hy); a+=(np.exp(-(dd/(46*q_))**2)*(1.6+.7*math.sin(f*2.3)))[...,None]*np.array([1.,.88,.74],np.float32)
    zm=1+u*.16; dr=-1 if SH=='RS' else 1
    for e in EM:
        bi=e['k']; cx=960 if side in(0,1) else(560 if bi=='F' else 1360); x=cx+e['x']*.36*W+e['w']*math.sin(t*1.3+e['p'])+dr*(34*t)%700*e['z']; y=((e['y']*1200-e['v']*t*(1 if bi=='F' else -.45))%1200)-60; x=960+(x-960)*zm; y=540+(y-540)*zm; fl=e['f']*(.6+.4*math.sin(t*9*e['z']+e['p']*3))
        if e['big']:
            R_=e['R']*zm; X0,X1,Y0,Y1=max(0,int(x-R_*1.4)),min(W,int(x+R_*1.4)),max(0,int(y-R_*1.4)),min(H,int(y+R_*1.4))
            if X1>X0 and Y1>Y0: q=np.hypot(xx[Y0:Y1,X0:X1]-x,yy[Y0:Y1,X0:X1]-y); a[Y0:Y1,X0:X1]+=((np.clip((R_-q)/2,0,1)*(.6+.4*(q/R_)**3))*fl*.24)[...,None]*np.array(BIG[bi],np.float32)
            continue
        vx=34*e['z']+e['w']*1.3*math.cos(t*1.3+e['p']); vy=-e['v'] if bi=='F' else e['v']*.45; line(L,x,y,x-vx*.03,y-vy*.03,e['s'],[v*fl*.8 for v in COLS[bi]])
    a+=L*.85+G(L,3)*.5+G(L,12)*.35; return finish(a,I,f,t)
if __name__=='__main__':
    FR=[int(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 and sys.argv[2]!='all' else None
    if FR:
        for f in FR: cv2.imwrite(f'/tmp/ref/c_{SH}{f:03d}.jpg',frame(f)[...,::-1],[1,90]); print(SH,f,flush=True)
    else:
        p=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s 1920x1080 -r 24 -i - -c:v libx264 -crf 12 -preset fast -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 {OD}/{SH}.tmp.mp4',shell=True,stdin=subprocess.PIPE)
        for f in range(NF): p.stdin.write(frame(f).tobytes())
        p.stdin.close(); p.wait(); os.rename(f'{OD}/{SH}.tmp.mp4',f'{OD}/{SH}.mp4'); print('ok',SH,NF)
