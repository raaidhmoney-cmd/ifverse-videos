def frame(i,sub=None):
    global CAPES
    if CAPES is None: CAPES=sim()
    f,dt=TM[i]; LIB.settime(float(f*.012)); c=cam(f); bg,bc=background(c); bg=bg.copy(); sn,l_,a0,b0=shot(f); ac=ACT[sn]; na=len(ac)
    g1,g2=eyegain(f); MT[:]=MT0; MT[MI['eyef'],:3]=MT0[MI['eyef'],:3]*g1; MT[MI['eyei'],:3]=MT0[MI['eyei'],:3]*g2
    A=armylayer(f,c,bc,armyset(f)); s=(1.1 if sn in('W','R') else 2.1)*bc[0]**1.7; A=G(A,s) if s>.8 else A; bg=bg*(1-A[...,3:])+A[...,:3]
    if c[2]>1.45: bg=G(bg.astype(np.float32),min(7,(c[2]-1.45)*5.5+.6))
    hz=NZ[:H,:W] if NZ.shape[0]>=H else cv2.resize(NZ,(W,H)); hx=np.roll(hz,int(f*3),1); band=np.exp(-((YY+OY-((GY-60-c[1])*c[2]+540))/(150*c[2]))**2); a=(np.clip(hx*1.9-.62,0,1)*band*.40)[...,None]; bg=bg*(1-a)+np.array([.80,.49,.28],np.float32)*a
    d0=dust(f,c,False)[...,None]; bg=bg*(1-d0*.85)+d0*.85*np.array([.82,.50,.29],np.float32); bg=bg.astype(np.float32)
    q0,q1=max(a0,f-.3*dt),min(b0-1e-3,f+.3*dt); c0_,c1_=cam(q0),cam(q1); mv=0
    for q in range(na):
        Ja,Jb=JJ(q0,q),JJ(q1,q)
        for kk_ in('hip','hd','wN','tip','aN','aF'): u_,v_=W2S(Ja[kk_],c0_),W2S(Jb[kk_],c1_); mv=max(mv,math.hypot(u_[0]-v_[0],u_[1]-v_[1]))
    sub=sub or int(min(18 if na<3 else 9,max(5,mv/5.5)))
    L=lightsat(f); jit=[((z_*.618034+.5)%1,(z_+.5)/sub) for z_ in range(sub)]; lay=[(np.zeros((H,W,4),np.float32),np.zeros((H,W,4),np.float32)) for _ in ac]; zt=np.zeros((H,W),np.float32)
    for k in range(sub):
        g=min(b0-1e-3,max(a0,f+(k/sub-.5+.5/sub)*dt*.6)); cc=cam(g); jx,jy=jit[k]
        for q,A0 in enumerate(ac):
            J=JJ(g,q); C_,B_=lay[q]; ca=acam(cc,A0)
            if A0['cape']: cp_=CAPES[(sn,q)]; j=int(g)-a0; u=g-int(g); drawcape(cp_[j]*(1-u)+cp_[j+1]*u,1 if A0['s']>0 else 0,ca,L,C_,1/sub,jx,jy,zt)
            zb=np.zeros((H,W),np.float32); drawsdf(rig2(J),ca,L,B_,zb,1/sub,jx,jy)
    gy=int(round((GY-c[1])*c[2]+540-OY)); sha=np.zeros((H,W),np.float32); al=np.zeros((H,W),np.float32)
    for q in range(na): al=np.maximum(al,np.maximum(lay[q][0][...,3],lay[q][1][...,3]))
    if gy<H+50:
        M_=np.float32([[1,0.34,-.34*gy],[0,-1/.92,gy*(1+1/.92)]]); sha=cv2.warpAffine(al,M_,(W,H),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP)
        rr=np.clip((YY-gy)/(260*c[2]),0,1); s1,s2=G(sha,3),G(sha,16); sh_=(s1*(1-rr)+s2*rr)*(YY>=gy-2); bg*=1-sh_[...,None]*np.array([.72,.66,.56],np.float32)*(1-.35*rr[...,None])
        ct=np.zeros((H,W),np.float32)
        for q,A0 in enumerate(ac):
            p=state(f,q); ca=acam(c,A0); g_=(GY-ca[1])*ca[2]+540-OY
            for x,h in((p[7],p[8]),(p[9],p[10])): X=(x-ca[0])*ca[2]+960; w=42*ca[2]; ct=np.maximum(ct,np.exp(-((XX-X)/w)**2-((YY-g_)/(8*c[2]))**2)*max(0,1-h/60))
        bg*=1-ct[...,None]*.62
        for l in L: X,Y=W2S((l[0],GY),c); hh=GY-l[1]; k=1/(1+(hh/(l[6]*1.6))**2); e=np.exp(-((XX-X)/(210*c[2]))**2-((YY-gy-20)/(64*c[2]))**2)*(YY>gy-60)*k*.16; bg+=e[...,None]*np.array(l[3:6],np.float32)*np.array([.5,.36,.25],np.float32)
    bg=bg.astype(np.float32)
    for q in range(na):
        for l in lay[q]: bg=bg*(1-np.clip(l[...,3:],0,1))+l[...,:3]
    for q,A0 in enumerate(ac):
        if A0['k'] in('shield',) or (A0['k'] =='archer' and not (sn=='V3' and 12<=l_<16.2)) or (sn=='W' and A0['k'] in('twin','axe')): continue
        kg=A0['k'] in('fk','ik'); pw=state(f,q)[13]*(1 if kg else .5); z=energy(f,acam(c,A0),q,pw); red=A0['s']>0; e=ramp(z,red)*(1 if kg else .8); bg=bg*(1-np.clip(z*(.55 if red else .25),0,.8)[...,None])+e; e=e.astype(np.float32); bg+=G(e,26)*.20+G(e,70)*.08
    bg=bg.astype(np.float32)
    for h,f0,k in((H1,138.2,.85),(H2,191.2,.85),(H3,224,.7)): bg=shock(bg,f,h,f0,c,k)
    for s_,t0,x in(('K1',52,586),('K2',77,1334)):
        t=f-t0
        if sn==s_ and t>=0: X=(x-c[0])*c[2]+960; k=min(1,t/5); w=(120+20*math.sin(f))*c[2]; n=cv2.remap(NZF,np.mod(XX/c[2]*1.2,1023).astype(np.float32),np.mod(YY/c[2]*.8+f*24,1023).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP); b=np.exp(-((XX-X)/w)**2)*np.clip(n*2.8-1.05,0,1.2)*k*.36; e=ramp(b,s_=='K1').astype(np.float32)*(.10+.90*(1-al))[...,None]; bg+=e*.8+G(e,34)*.2
    if sn in('K1','K2') and l_>=5:  # eye glare
        J=JJ(f,0); X,Y=W2S((J['hd'][0]+J['s']*24,J['hd'][1]-2),c); t=l_-5.5; k=max(0,min(1,t+1))*(.10+.9*math.exp(-max(0,t)/3.)); col=np.array([1.,.55,.18] if sn=='K1' else [.25,.65,1.],np.float32); bg+=((np.exp(-np.hypot(XX-X,(YY-Y)*1.6)/60)*.7+np.exp(-np.abs(YY-Y)/3.2-np.abs(XX-X)/520)*2.2)*k)[...,None]*col
    bg=bg.astype(np.float32); particles(bg,f,c,dt); ember_field(bg,f,c)
    d1=dust(f,c,True)[...,None]; bg=bg*(1-d1*.80)+d1*.80*np.array([.78,.48,.28],np.float32); bg=bg.astype(np.float32)
