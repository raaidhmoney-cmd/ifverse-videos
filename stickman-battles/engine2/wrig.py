mat('rw',(.50,.035,.02),.20,.9,wear=.6,clear=.7); mat('bw',(.03,.13,.50),.18,.9,wear=.5,clear=.8); mat('rb',(.13,.075,.065),.34,.9,wear=.8); mat('bb',(.09,.13,.24),.30,.9,wear=.7); mat('gold',(.85,.50,.14),.20,1,wear=.6); mat('plume',(.62,.03,.02),.75,0,wear=.2); mat('leath',(.10,.05,.03),.6,.1,wear=.7); mat('edge',(.9,.9,.94),.08,1,wear=.2)
MT=np.array(ML,np.float32); MT0=MT.copy()
BK={'hammer':1.42,'shield':1.34,'axe':1.18,'spear':.98,'twin':.92,'archer':.95}
def JJ(f,a):
    n,l,t0,t1=shot(f); A0=ACT[n][a]; k,s=A0['k'],A0['s']; J=solve(state(f,a),s>0); J['k']=k; J['f']=f; J['n']=n; J['l']=l
    if k in('fk','ik'): return J
    w,d=J['wN'],J['d']; at=lambda q:(w[0]+d[0]*q,w[1]+d[1]*q)
    if k in('hammer','spear','axe'): g=at({'hammer':-62,'spear':-84,'axe':-56}[k]); J['eF'],J['wF']=ik(J['sh'],g,UA,FA,s)
    r={'hammer':(128,186),'spear':(168,250),'axe':(80,150),'twin':(20,175),'shield':(-40,40),'archer':(0,10)}[k]; J['base'],J['tip']=at(r[0]),at(r[1])
    if k=='archer':
        J['nock']=n!='V3' or l<12
        if n=='V3' and 12<=l<16.2: u=(l-12)/4.2; J['arrow']=(1330-u*(1330-905),J['wN'][1]+4+u*6)
        if 'arrow' in J: q=J['arrow']; J['base'],J['tip']=(q[0]+80,q[1]),(q[0]-10,q[1])
    return J
def rig2(J):
    k=J['k']; s=J['s']; red=s>0
    if k=='fk' or k=='ik': return rig(J,red)
    f=BK[k]; B,A,D,T_=('rb','rw','fd','gold') if red else ('bb','bw','id','ia'); P=[]; lp=lambda a,b,t:tuple(a[i]+(b[i]-a[i])*t for i in range(len(a)))
    def limb(a,b,c,r0,r1,r2,z0,z1,z2,leg):
        r0,r1,r2=r0*f,r1*f,r2*f; a,b,c=(*a,z0),(*b,z1),(*c,z2); P.extend([cap(a,b,r0,r1,B,5.),cap(b,c,r1,r2,B,5.),cap(lp(b,c,.22),lp(b,c,.84),r1*1.24,r2*1.24,A,3.),cap(lp(b,c,.84),lp(b,c,.88),r2*1.36,r2*1.36,T_),cap((b[0],b[1],b[2]+3),(b[0]+s*2,b[1],b[2]+6),r1*1.12,r1*1.02,T_,2.)])
    def foot(a,q,z):
        an=math.atan2(a[1]-q[1],a[0]-q[0]); P.append(cap((*a,z),(a[0]+s*30,a[1]+4+max(0,-math.cos(an)*s)*18,z+3),13*f,10*f,D,6.))
    limb(J['hip'],J['kF'],J['aF'],14,12,10,-14,-20,-22,1); foot(J['aF'],J['kF'],-24); limb(J['sh'],J['eF'],J['wF'],11,10,8.6,-26,-36,-14 if k!='shield' else -30,0); wf=(*J['wF'],-14); P.append(cap(wf,(wf[0]+2,wf[1],wf[2]+2),13*f**.5,12*f**.5,D,3.))
    hip,ch=(*J['hip'],0),(*J['ch'],0); P+=[cap(hip,ch,14*f,19*f,B,10.),cap(ch,lp(ch,(*J['hd'],0),.5),12,9.5,B,8.)]; a=J['le']*s; m=lp(hip,ch,.78)
    P+=[sh(2,A,(m[0],m[1],5),rot(0,.18*s,a),(23*f,30,19*f,12),8.),sh(2,T_,(m[0]+s*3,m[1]-2,5+17*f),rot(0,.28*s,a),(4,24,6,3),2.),sh(2,T_,(m[0]+s*3,m[1]-10,5+17*f),rot(0,.28*s,a),(17*f,4,6,3),2.)]
    q=lp(hip,ch,.07); P+=[cap((q[0]-6,q[1],3),(q[0]+6,q[1],4),17.5*f,17.5*f,'leath',2.),sh(3,T_,(q[0]+s*6,q[1],18*f),rot(0,.3*s,a),(10,5,0))]
    limb(J['hip'],J['kN'],J['aN'],15,12.5,10.5,14,24,22,1); foot(J['aN'],J['kN'],24)
    hx,hy=J['hd']; q=J['hq']*s*.8; c_,s_=math.cos(q),math.sin(q); T=lambda x,y,z:(hx+x*c_-y*s_,hy+x*s_+y*c_,z); t=J['f']; P.append(cap((hx,hy,0),(hx+1,hy,0),46,46,B))
    ch_=lambda pts,m,k_=4.:[P.append(cap(T(*p[:3]),T(*r[:3]),p[3],r[3],m,k_)) for p,r in zip(pts,pts[1:])]
    if k not in('twin','archer'): P.append(cap(T(-s*6,-12,0),T(-s*5,-13,0),46.5,46.5,A)); 
    if k=='hammer':
        for sx,zz in((s,18),(-s,-6)): ch_([(sx*30,-30,zz,13),(sx*58,-34,zz,12),(sx*76,-56,zz,9),(sx*74,-84,zz,3)],'gold')
        P.append(sh(2,'gold',T(s*4,-24,30),rot(0,.2*s,q),(6,34,22,4)))
    if k=='spear':
        w=math.sin(t*.5)*6; ch_([(s*8,-52,0,10),(-s*10,-74,0,15),(-s*40,-84,0,17),(-s*74,-72+w,0,15),(-s*104,-46+w*2,0,8),(-s*122,-18+w*3,0,3)],'plume',10.); P.append(cap(T(s*20,-46,10),T(-s*30,-48,10),6,6,'gold'))
    if k=='axe':
        for i,(ax,hh) in enumerate(((26,30),(8,44),(-14,48),(-34,38),(-48,24))): an=q+(-s*0+(ax*-.016)*-1)*1.; c0=T(s*ax,-46+abs(ax-0)*.42,6); an=q+s*ax*.020; P.append(sh(4,'edge',(c0[0]+math.sin(an)*hh*.5,c0[1]-math.cos(an)*hh*.5,6),rot(0,.4,math.pi+an),(9,hh*.7,7,hh)))
        for dx in(-16,14): c0=(J['sh'][0]+s*dx,J['sh'][1]-10); P.append(cap((*c0,34),(c0[0]-s*10+dx*.4,c0[1]-34,38),10,1.5,'edge',3.))
    if k=='shield':
        for ax,hh,tl in((-20,44,-.3),(0,66,-.05),(20,40,.25)): an=q+tl; c0=T(ax,-46,8); P.append(sh(4,'ic',(c0[0]+math.sin(an)*hh*.45,c0[1]-math.cos(an)*hh*.45,8),rot(0,.5,math.pi+an),(10,hh*.6,8,hh*.8)))
        P.append(cap(T(s*40,-18,16),T(-s*40,-20,16),7,7,'ia'))
    if k=='twin':
        n=14
        for i in range(n): a0,a1=2*math.pi*i/n,2*math.pi*(i+1)/n; g=lambda z:T(math.cos(z)*44,-17,math.sin(z)*44); P.append(cap(g(a0),g(a1),8,8,'bw',2.))
        for o in(0,1): w=math.sin(t*.55+o)*9; ch_([(-s*42,-16+o*5,-4-o*8,7),(-s*72,-22+w*.5+o*8,-6,7),(-s*104,-14+w+o*14,-6,6),(-s*138,-18+w*1.7+o*18,-6,3)],'bw')
    if k=='archer':
        P.append(cap(T(-s*8,-8,-2),T(-s*22,-24,-4),50,34,'bw',8.)); P.append(cap(T(-s*22,-24,-4),T(-s*60,14,-6),34,7,'bw',10.)); P.append(cap((J['ch'][0]-s*8,J['ch'][1]+6,-20),(J['ch'][0]-s*34,J['ch'][1]-54,-26),13,14,'leath'))
        for i in(-1,0,1): b0=(J['ch'][0]-s*36+i*7,J['ch'][1]-58); P.append(cap((*b0,-26),(b0[0]-s*8,b0[1]-24,-26),2.6,2.6,'ic'))
    e='eyef' if red else 'eyei'
    for x0,y0,x1,y1 in((s*41,2,s*22,-4),(s*8,-1,s*1,-5)): z=lambda x,y:math.sqrt(max(1,45.6**2-x*x-y*y)); P.append(cap(T(x0,y0,z(x0,y0)-.6),T(x1,y1,z(x1,y1)-.6),4.4,5.0,e))
    limb(J['sh'],J['eN'],J['wN'],12,10.5,9,26,38,36,0); P+=[cap((J['sh'][0]-s*4,J['sh'][1]-4,30),(J['sh'][0]+s*12,J['sh'][1]+4,40),18*f,14*f,A,6.),cap((J['sh'][0]+s*2,J['sh'][1]-10*f,40),(J['sh'][0]+s*13,J['sh'][1]-1,48),7,7,T_,2.)]
    w=J['wN']; d=J['d']; z=40; a=math.atan2(d[1],d[0])-math.pi/2; at=lambda q,zz=40:(w[0]+d[0]*q,w[1]+d[1]*q,zz); pp=lambda q,r,zz=40:(w[0]+d[0]*q-d[1]*r,w[1]+d[1]*q+d[0]*r,zz); P.append(cap(at(-4),at(6),14*f**.5,13*f**.5,D,4.))
    if k=='hammer': P+=[cap(at(-84),at(150),6.5,6.5,'leath'),cap(at(-88),at(-90),11,11,'gold'),sh(2,'fh',at(158),rot(0,.25,a),(62,31,30,8)),cap(pp(158,-60),pp(158,-66),25,25,'fbl'),cap(pp(158,60),pp(158,66),25,25,'fbl'),sh(2,'gold',at(158),rot(0,.25,a),(20,34,33,5)),cap(at(120),at(128),12,12,'gold')]
    if k=='spear': P+=[cap(at(-120),at(172),5,5,'leath'),cap(at(-122),at(-124),8,8,'gold'),cap(at(160),at(172),10,8,'gold'),sh(4,'fbl',at(212),rot(0,.3,a),(17,46,7,62)),cap(at(150),(at(130)[0]-s*14,at(130)[1]+18,40),9,4,'plume')]
    if k=='axe':
        P+=[cap(at(-74),at(140),6,6,'leath'),cap(at(-76),at(-78),10,10,'gold'),sh(2,'gold',at(112),rot(0,.2,a),(16,17,12,4)),cap(at(140),at(168),7,1.5,'edge')]
        for q in(-1,1): P+=[sh(4,'edge',pp(112,q*34),rot(0,0,a+q*math.pi/2*-1),(44,30,8,300)),cap(pp(150,q*56),pp(74,q*56),4.2,4.2,'fbl'),cap(pp(112,q*62),pp(112,q*63),7,7,'fbl')]
    if k=='shield':
        c0=(w[0]+s*20,w[1]+6,58); Q=rot(0,-.80*s,J['le']*s*.35); P+=[sh(2,'ia',c0,Q,(62,112,9,7)),sh(2,'ibl',(c0[0]+s*4,c0[1],c0[2]+6),Q,(51,100,9,6)),sh(4,'bw',(c0[0]+s*9,c0[1],c0[2]+12),Q,(24,60,8,44)),sh(3,'ia',(c0[0]+s*10,c0[1]-14,c0[2]+16),Q,(17,8,0))]
        d2=d; w2=J['wF']; g=lambda q:(w2[0]+d2[0]*q,w2[1]+d2[1]*q,-14); P+=[cap(g(-22),g(96),5.5,5.5,'leath'),cap(g(108),g(109),23,23,'ia')]+[cap(g(108),(g(108)[0]+math.cos(i)*36,g(108)[1]+math.sin(i)*36,-14),9,1.5,'ic') for i in np.arange(0,6.2,.785)]
    if k=='twin':
        for w2,zz,o in((J['wN'],40,0),(J['wF'],-14,.35)): a2=math.atan2(-d[1],d[0]*s)+o; dd=(s*math.cos(a2),-math.sin(a2)); r_=math.atan2(dd[1],dd[0])-math.pi/2; g=lambda q:(w2[0]+dd[0]*q,w2[1]+dd[1]*q,zz); P+=[cap(g(-26),g(16),5,5,'leath'),sh(3,'ia',g(18),[1,0,0,0,0,1,0,-1,0] if 0 else rot(0,0,r_),(13,6,0)),sh(4,'ibl',g(18+80),rot(0,.32,r_),(11,82,5.5,60))]
    if k=='archer':
        pt=lambda t_:pp(8-t_*t_*52,t_*118); ts=np.linspace(-1,1,13)
        for t0,t1 in zip(ts,ts[1:]): P.append(cap(pt(t0),pt(t1),4+5*(1-abs(t0)),4+5*(1-abs(t1)),'ia' if abs(t0+t1)>.35 else 'bw',2.))
        for t0 in(-1,1): P.append(cap(pt(t0),(pt(t0)[0]-d[0]*6,pt(t0)[1]-t0*0-d[1]*6,40),8,2,'ic'))
        n_=(*J['wF'],34) if J['nock'] else pp(-44,0); P+=[cap(pt(-1),n_,1.3,1.3,'edge'),cap(n_,pt(1),1.3,1.3,'edge')]
        if J['nock']: P+=[cap(n_,(n_[0]+d[0]*150,n_[1]+d[1]*150,40),2.6,2.6,'edge'),sh(4,'ibl',(n_[0]+d[0]*166,n_[1]+d[1]*166,40),rot(0,.3,a),(10,22,6,32))]
        if 'arrow' in J: x,y=J['arrow']; P+=[cap((x+130,y,40),(x,y,40),3,3,'edge'),sh(4,'ibl',(x-16,y,40),rot(0,.3,math.pi/2),(13,28,7,40)),cap((x+130,y,40),(x+112,y,40),8,2,'ic')]
    return P
def acam(c,A0):
    if A0['sc']==1 and not A0['dy']: return c
    q=A0['sc']; return (A0['x0']-(A0['x0']-c[0])/q,GY-(GY+A0['dy']-c[1])/q,c[2]*q)
