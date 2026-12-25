def focus(cv,cx,cy,k,seed,col=(20,18,30),n=54):
    if k<=.02: return
    r=rnd(seed)
    for i in range(n): an=r.uniform(0,6.283); r0=r.uniform(600,880)*(1.25-.35*k); wd=r.uniform(.006,.022)*k; cv.drawPath(path_of([(cx+math.cos(an)*r0,cy+math.sin(an)*r0),(cx+math.cos(an-wd)*1900,cy+math.sin(an-wd)*1900),(cx+math.cos(an+wd)*1900,cy+math.sin(an+wd)*1900)],True),fill(col,200*k))
def wind(cv,s,x,y,z,vx,vy,f):         # dashes that hang in the air: the speed of the camera made visible
    sp=math.hypot(vx,vy)*z
    if sp<500: return
    k=min(1,(sp-500)/1800); ux,uy=vx/(sp/z),vy/(sp/z); L=min(520,sp*.085)/z; C0=430/z*1.0; g=430.
    i0,i1=int((x-900/z)//g),int((x+900/z)//g)+1; j0,j1=int((y-1200/z)//g),int((y+1200/z)//g)+1
    if (i1-i0)*(j1-j0)>700: return
    for i in range(i0,i1):
        for j in range(j0,j1):
            r=rnd(i*7919+j*104729); X=(i+r.random())*g; Y=(j+r.random())*g
            if Y>-10: continue
            l=L*r.uniform(.4,1.2); cv.drawLine(X,Y,X-ux*l,Y-uy*l,stroke((120,130,150),r.uniform(3,8)/z,130*k))
def sweep(w,fa,s,u0,u1,C_,n=20,st=.0050,al=1.):        # the sheet a blade cuts, thick and bright
    q=[fa(max(0,s-i*st)) for i in range(n)]; pt=lambda k,u:(k[0][0]+math.cos(math.radians(k[1]))*u,k[0][1]+math.sin(math.radians(k[1]))*u); L=sum(math.dist(pt(a,u1),pt(b,u1)) for a,b in zip(q,q[1:])); k=clamp((L-150)/330)*al
    if k<=0: return
    for c,a0,b0,o in((C_[0],u0,u1+16,150),(C_[1],u0+10,u1+6,225),(C_[2],lerp(u0,u1,.35),u1,235),(C_[3],lerp(u0,u1,.72),u1-4,245)):
        for i in range(n-1):
            v0,v1=i/(n-1),(i+1)/(n-1); a_=lerp(a0,b0,v0*.72); b_=lerp(a0,b0,v1*.72); pn_=fill(c,o*k*(1-v0)**1.1); pn_.setAntiAlias(False); w.drawPath(path_of([pt(q[i],a_),pt(q[i],b0),pt(q[i+1],b0),pt(q[i+1],b_)],True),pn_)
def crater(w,x,d,R,sd,hold=1.4):
    if d<0 or d>hold+.6: return
    r=rnd(sd); a_=1-smooth(hold,hold+.6,d); g=min(1,d/.05); w.drawOval(skia.Rect.MakeLTRB(x-R*g,-10,x+R*g,24),fill((120,124,138),200*a_)); w.drawOval(skia.Rect.MakeLTRB(x-R*.8*g,-4,x+R*.8*g,18),fill((60,62,76),230*a_))
    for i in range(13):
        s0=r.choice((-1,1)); X=x+s0*R*.6; pth=[(X,4)]
        for q in range(5): X+=s0*r.uniform(40,120)*g*R/170; pth.append((X,r.uniform(3,30)*(1 if q%2 else .3)))
        w.drawPath(path_of(pth),stroke(INK,6-i*.3,235*a_))
    for i in range(16):          # slabs thrown up by the blow
        a=-1.57+r.uniform(-1.15,1.15); v=r.uniform(500,1500)*(R/220)**.5; X=x+math.cos(a)*v*d; Y=-20+math.sin(a)*v*d+1500*d*d; z_=r.uniform(12,40)*(R/220)**.5
        if Y<4 or d<.1: w.save(); w.translate(X,min(-4,Y)); w.rotate(r.uniform(-500,500)*d); pa=path_of([(-z_,-z_*.5),(z_*.5,-z_*.8),(z_,z_*.4),(-z_*.3,z_*.7)],True); w.drawPath(pa,stroke(INK,7)); w.drawPath(pa,fill((168,172,186))); w.drawPath(path_of([(-z_,-z_*.5),(z_*.5,-z_*.8),(z_*.2,-z_*.1)],True),fill((224,228,238))); w.restore()
