import os; os.chdir('/home/claude/studio/usb2/f3'); exec(open('f5head.py').read())
F3=pickle.load(open('film3.pkl','rb')); MX=__import__('mathutils'); Mx=MX.Matrix; rad=math.radians
def fmat(d,x0,loc,yaw,s):   # figure -> world: rolled about the hip, turned, then set on the ground
    hp=Mx.Translation(((d['hip'][0]-x0)*U if 'hip' in d else 0,0,d.get('hh',0)*U)); return Mx.Translation(loc)@Mx.Rotation(yaw,4,'Z')@Mx.Scale(s,4)@hp@Mx.Rotation(d.get('yaw',0),4,'Z')@Mx.Rotation(d.get('roll',0),4,'Y')@hp.inverted()
HO=[]
def figs(L):   # L: (pose, loc, yaw, scale)
    global HO
    for o in HO:
        me=o.data if o.type=='MESH' else None; bpy.data.objects.remove(o)
        if me and me.users==0: bpy.data.meshes.remove(me)
    HO=[]; out=[]
    for d,loc,yw,s in L:
        ob=build('k',d,d['x'],True); m=fmat(d,d['x'],loc,yw,s)
        for o in ob: o.matrix_world=m; HO.append(o)
        out.append(lambda p,z=40,m=m,d=d: m@Vector(Q((p[0]-d['x'],p[1]-GYP,z))))
    return out
def cam(tg,az,el,dist,lens=35,fs=2.8,roll=0,foc=None):
    a,e=rad(az),rad(el); tg=Vector(tg); c.location=tg+Vector((math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e)))*dist; c.location.z=max(c.location.z,.10); c.rotation_euler=((tg-c.location).to_track_quat('-Z','Y')@MX.Quaternion((0,0,1),rad(roll))).to_euler(); cd.lens=lens; cd.dof.aperture_fstop=fs; cd.dof.focus_distance=foc or (tg-c.location).length
def tl(*S): T=[]; [T.extend([a+(b-a)*i/n for i in range(n)]) for a,b,n in S]; return T
ip=lambda x,a,b: float(np.interp(x,a,b)); mix=lambda a,b,u: Vector(a).lerp(Vector(b),u)
# who else fights behind them
BGP={'V1a':[(-8.6,1.7),(-5.6,1.9),(-2.6,1.75),(.3,1.9),(3.2,1.7),(-9.3,-.6),(4.4,-.5),(6.4,1.8)],'V1b':[(-8.6,1.7),(-5.6,1.9),(-2.6,1.75),(.3,1.9),(3.2,1.7),(-9.3,-.6),(4.4,-.5)],'KS':[(-7.6,1.75),(-4.4,1.9),(4.2,1.9),(7.2,1.75),(-6.2,-.4),(6.2,-.5)],'CS':[(x,y) for x in(-9,-6.2,-3.4,-.6,2.2) for y in(1.6,.2,-1.4)]}
PM={}; PRS=[]
if SHN in BGP:
    for v_ in('V1','V2'):
        FR=F3['pairs'][v_]; PM[v_]=[[merged(f'p{v_}{a}{i}',d[a]) for i,d in enumerate(FR)] for a in(0,1)]
    rp=random.Random(4)
    for i,(x,y) in enumerate(BGP[SHN]):
        v_='V2' if (i%2==0 or SHN[:2]=='V1' and abs(x+3)<4) else 'V1'; s_=rp.uniform(.72,.78); PRS.append((v_,x+rp.uniform(-.2,.2),y,rp.uniform(0,60),s_,rp.uniform(-.1,.1),[nob(PM[v_][a][0],(x,y,.035),0,s_) for a in(0,1)]))
print('ready',time.time()-T0,flush=True)
S_=.78; E_=U*S_; TS=F3.get(SHN,{}).get('T'); KIN={'F':1,'I':2}
CUT=dict(V1a=('V1',[t for t in F3['V1']['T'] if t<55]),V1b=('V1',[57.+i*.0 for i in range(0)]+tl((57.,69.,13),(69.,75.,18),(75.,86.,11))),KS=('K1',tl((46.5,48.5,3),(48.5,50.,6),(50.,66.,10),(66.,71.,9),(71,78,6))),WP=('S1',F3['S1']['T']))
WX=dict(V1=(-3.0,760),K1=(0.,1020),S1=(-8.75,604))
LEN5=dict(WP=31,RH=28,RS=20,FT=16,TP=28,V1a=len(CUT['V1a'][1]),KS=len(CUT['KS'][1]),CS=21,V1b=len(CUT['V1b'][1]))
if SHN in CUT:
    nm,TT_=CUT[SHN]; import subprocess; pk5=f'c5_{SHN}.pkl'
    if not os.path.exists(pk5) or os.path.getmtime(pk5)<max(os.path.getmtime(q) for q in('film5d.py','chor3.py','exp3.py')): subprocess.run([sys.executable if 'python' in sys.executable else 'python3','-c',f"import sys; sys.path[:0]=['/home/claude/studio/usb2/f3','/home/claude/studio/usb2']; import exp3,pickle; pickle.dump(exp3.fight({nm!r},{TT_!r}),open('f3/{pk5}','wb'))"],check=True)
    G=pickle.load(open(pk5,'rb'))
TO=dict(WP=70,RH=72,RS=74,FT=76,TP=78,V1a=80,KS=84,CS=86,V1b=88)
FY=-.55
for f in range(F0,min(F1,LEN5[SHN]),STEP):
    t1=time.time(); fn=f'{ODIR}/{SHN}{f:03d}'
    if os.path.exists(fn+'.json') and os.path.exists(fn+'.exr'): continue
    t=f/24.+TO[SHN]; info={}; wave(t); sh=lambda a,k:a*(math.sin(t*1.1*k)*.6+math.sin(t*2.3*k+1)*.4); n_=LEN5[SHN]; u=f/max(1,n_-1); w=[]; heads=[]; LH.data.energy=0
    for o in LP: o.data.energy=0
    for o,yw,s,ph in WAIT: o.scale=(s,s,s*(1+.007*math.sin(t*2.4+ph))); o.rotation_euler=(.012*math.sin(t*1.3+ph),.010*math.sin(t*1.7+ph*2),yw+.03*math.sin(t*.9+ph))
    if SHN in CUT:
        nm=CUT[SHN][0]; T=G['T'][f]; D2=G['fr'][f]; wx,c0=WX[nm]; s5=S_ if nm!='K1' else .98; e5=U*s5; y5=FY if nm!='K1' else 0.; X=lambda px:wx+(px-c0)*e5
        if nm=='S1': gz=ground(wx,-2.35); P5=[figs([(D2[0],(wx,-2.35,gz),0,s5)])[0]]; D2=D2[:1]
        else: P5=figs([(d,(X(d['x']),y5,.035),-.05,s5) for d in D2])
        for d,W5 in zip(D2,P5):
            k=d['k']; heads.append(tuple(W5(d['hd'],0)))
            if k in('hammer','spear','axe','fk','twin','ik'): w.append((('F' if d['s']>0 else 'I'),tuple(W5(d['base'])),tuple(W5(d['tip']))))
        H=[]
        for ht,ty,p in G['hits']:
            i=[j for j,v in enumerate(G['T']) if v>=ht-1e-6]
            if i and not(i[0]==0 and G['T'][0]>ht+.01): H.append((i[0],ty,(X(p[0]),y5-.12,.035+(898-p[1])*e5)))
        info['hits']=H; act=[h for h in H if h[0]<=f]; sk=0
        if act and act[-1][1] in('big','ground','bash','finish','huge','kick','clash'): sk={'ground':.09,'big':.06,'finish':.06}.get(act[-1][1],.04)*math.exp(-(f-act[-1][0])/3.5); LH.location=Vector(act[-1][2])+Vector((0,-.3,.2)); LH.data.energy=(150 if act[-1][1]!='ground' else 60)*math.exp(-(f-act[-1][0])/4.5)
        jx,jz=sk*math.sin(f*2.7),sk*math.cos(f*3.3)
    if SHN=='WP':
        d=D2[0]; a=P5[0](d['tip']); h=P5[0](d['hd'],0); v=sm(ip(f,[13,25],[0,1])); tg=mix(P5[0](((d['base'][0]+d['tip'][0])/2,(d['base'][1]+d['tip'][1])/2)),Vector(h)+Vector((.05,0,-.06)),v); cam(tg,ip(f,[0,12,25,31],[8,4,46,54]),ip(f,[0,14,26],[10,4,2]),ip(f,[0,12,20,31],[1.15,.95,1.55,1.32]),40,2.0)
    if SHN in('RH','RS'):
        s=-1 if SHN=='RH' else 1; k='hammer' if s<0 else 'shield'; L=FD['run'][k]; sp=.166; x=s*(5.2-sp*f); d=dict(L[f%10]); P5=figs([(d,(x,-.35,.035),0,.80)]); W5=P5[0]; hx=W5(d['hd'],0); heads=[tuple(hx)]; w=[('F',tuple(W5(d['base'])),tuple(W5(d['tip'])))] if s<0 else []
        st=f; bob=.03*math.sin(f*.63)
        if s<0: v=sm(ip(f,[2,17],[0,1])); a=mix(W5(d['base']),W5(d['tip']),.6); tg=mix(a,Vector((hx.x-.10,-.35,hx.z-.36)),v); cam(tg+Vector((0,0,bob*.5)),ip(f,[0,14,27],[20,52,66]),ip(f,[0,14,27],[12,4,1]),ip(f,[0,14,27],[1.25,2.2,2.75]),32,2.8)
        else: v=sm(u); tg=Vector((hx.x+.08,-.35,hx.z-ip(v,[0,1],[.1,.34]))); cam(tg,ip(v,[0,1],[-84,-100]),ip(v,[0,.7,1],[64,16,3]),ip(v,[0,1],[3.4,2.5]),30,3.2)
    if SHN=='FT': st=f; cam((-3.4,-.12,.62),84,-9,2.9,20,5.6); c.location=(-.5+.10*u,-.12,.13); c.rotation_euler=(Vector((-4.,-.05,.95-.15*u))-c.location).to_track_quat('-Z','Y').to_euler(); cd.dof.focus_distance=2.0
    if SHN=='TP': st=f; q_=sm(u); c.location=(.25-.2*q_,-.9*(1-q_)-.05,10.4-3.8*q_); c.rotation_euler=((Vector((0,0,0))-c.location).to_track_quat('-Z','Y')@MX.Quaternion((0,0,1),rad(-26+34*q_))).to_euler() ; cd.lens=26; cd.dof.aperture_fstop=5.6; cd.dof.focus_distance=9.5-3.8*q_
    if SHN in RUNS:
        fr_={'RH':6.7,'RS':6.7,'FT':1.15,'TP':4.7}[SHN]
        for o,k,side,off,y0,ph,s,v in RNS:
            x=side*(fr_+off-.166*v*st); hd=(SHN in('RH','FT') and side>0) or (SHN=='RS' and side<0) or (SHN in('RH','RS') and abs(y0+.35)<.62 and off<1.6); o.hide_render=hd
            if SHN=='TP': lim=.42+off*.62; q0=side*x; x=side*(q0 if q0>lim+.8 else lim+.8*math.exp((q0-lim-.8)/.8))
            on=abs(x)<10.3; y=y0*(1 if on else 1+.10*(abs(x)-10.3)); o.data=RUN[k][int(ph+st+100)%10]; o.location=(x,y,.035 if on else ground(x,y)-.02); o.scale=(s,s,s); o.rotation_euler=(0,0,.05*math.sin(ph))
    if SHN in('V1a','V1b'):
        a,b=[X(d['x']) for d in D2]; mid_=(a+b)/2; hh=lambda px:.035+px*e5
        if SHN=='V1a':
            if T<13.4: q=ip(T,[0,12],[0,1]); cam((ip(q,[0,1],[mid_-.15,mid_+.1])+jx,FY,hh(ip(q,[0,1],[300,290]))+jz),ip(q,[0,1],[-27,-16]),ip(q,[0,1],[2,6]),ip(q,[0,1],[4.3,3.6]),32,2.8)
            elif T<37: q=ip(T,[13.4,37],[0,1]); cam((mid_+jx,FY,hh(270)+jz),ip(q,[0,1],[34,14]),ip(q,[0,1],[-1,5]),ip(q,[0,1],[3.7,3.3]),32,2.8)
            elif T<45.2: q=ip(T,[37,45.2],[0,1]); cam((a+.25,FY,hh(ip(q,[0,1],[330,380]))),ip(q,[0,1],[62,54]),ip(q,[0,1],[-16,-12]),3.2,26,4)
            else: q=ip(T,[45.2,55],[0,1]); cam((mid_-.05+jx,FY,hh(230)+jz),ip(q,[0,1],[-14,-4]),ip(q,[0,1],[42,24]),ip(q,[0,1],[4.6,4.0]),32,3.5)
        else:
            if T<69: q=ip(T,[57,69],[0,1]); cam((mid_+.05+jx,FY,hh(290)+jz),ip(q,[0,1],[-34,-20]),ip(q,[0,1],[4,0]),ip(q,[0,1],[3.4,2.9]),34,2.6)
            else: q=ip(T,[69,86],[0,1]); cam((ip(q,[0,.35,1],[mid_,mid_-.2,mid_-.35])+jx,FY,hh(ip(q,[0,.5,1],[318,305,225]))+jz),ip(q,[0,1],[20,4]),ip(q,[0,1],[-3,2]),ip(q,[0,.5,1],[3.45,3.7,4.7]),32,2.8)
    if SHN=='KS':
        a,b=[X(d['x']) for d in D2]; cx=(Vector(w[0][1]).lerp(Vector(w[0][2]),.5)+Vector(w[1][1]).lerp(Vector(w[1][2]),.5))/2
        if T<66.4: q=ip(f,[0,18],[0,1]); q=sm(min(1,q)); cam(mix(cx+Vector((jx,0,jz)),Vector(heads[0]).lerp(cx,.35),q),ip(q,[0,1],[-18,30]),ip(q,[0,1],[14,2]),ip(q,[0,1],[1.9,2.1]),38,2.0)
        else: q=ip(T,[66.4,78],[0,1]); cam((ip(q,[0,1],[(a+b)/2,(a+b)/2-.3])+jx,0,1.35+jz),ip(q,[0,1],[-24,-10]),ip(q,[0,1],[-6,0]),ip(q,[0,1],[4.6,6.2]),30,3.2)
    if SHN=='CS': q=sm(u); c.location=(-1.2-1.3*q+sh(.02,1),-7.4-1.2*q,1.45+1.9*q); c.rotation_euler=(Vector((-19-8*q,60,7.5+1.2*q))-c.location).to_track_quat('-Z','Y').to_euler(); cd.lens=32+6*q; cd.dof.aperture_fstop=5.6; cd.dof.focus_distance=9+30*q
    for v_,x,y,d0,s_,yw,ob in PRS:
        FR=F3['pairs'][v_]; m=len(FR); q=(f*.95+d0)/2; q=q%(2*(m-1)); q=q if q<m else 2*(m-1)-q; i=min(m-1,int(q)); cc=dict(V1=760,V2=760)[v_]
        for a_ in(0,1): d=FR[i][a_]; ob[a_].data=PM[v_][a_][i]; ob[a_].matrix_world=fmat(d,d['x'],(x+(d['x']-cc)*U*s_*.62,y,.035),yw,s_)
    li=[0,2]
    for q_,(k,a,b) in enumerate(w[:2]):
        if k=='F' or nm=='K1':
            i0=0 if k=='F' else 2
            for h_,u_ in((0,.3),(1,.8)): LP[i0+h_].location=Vector(a).lerp(Vector(b),u_)+Vector((0,-.12,0)); LP[i0+h_].data.energy=(24 if SHN=='KS' else 9)*(.9+.1*math.sin(f*2.1)+.07*math.sin(f*3.7))
    bpy.context.view_layer.update(); info.update(shot=SHN,f=f,t=t,w=w,heads=heads); info['w2']=[(k,P2(a),P2(b)) for k,a,b in w]; info['h2']=[P2(h) for h in heads]; info['sun']=P2(c.location+sdv*4000); info['gnd']=[P2((x,0,z)) for x in(-1.5,1.5) for z in(0,1,2.5)]; info['cam']=[tuple(c.location),tuple(c.rotation_euler),cd.lens]
    r.filepath=fn+'.exr'; bpy.ops.render.render(write_still=True); json.dump(info,open(fn+'.json','w')); print(fn,round(time.time()-t1,1),flush=True)
