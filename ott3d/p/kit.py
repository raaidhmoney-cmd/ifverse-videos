import sys,os; sys.path.insert(0,'/home/claude/ott3d'); from lib3d import *; import OpenEXR
OVER=1.3; SS=1.5; Q=1
F32=np.float32
def finish(out,samples,bgim=None,haze=None,far=70,sat=1.14,con=1.07,ink=(30,20,32),tint=(1,1,1)):
    s=bpy.context.scene; s.cycles.samples=samples; s.render.filepath='/tmp/'+out+'.exr'; os.environ.get('SKIP') or bpy.ops.render.render(write_still=True)
    ch={k:v.pixels.astype(F32) for p in OpenEXR.File('/tmp/'+out+'.exr',separate_channels=True).parts for k,v in p.channels.items()}; g=lambda t:ch['ViewLayer.'+t]
    rgb=np.dstack([g('Combined.'+c) for c in'RGB'])*np.array(tint,F32); a=g('Combined.A')[...,None]; z=np.minimum(g('Depth.Z'),1e4); N=np.dstack([g('Normal.'+c) for c in'XYZ']); ID=g('Object Index.X')
    H,W=z.shape; HO,WO=int(1920*OVER*Q),int(1080*OVER*Q); dn=lambda x:cv2.resize(x,(WO,HO),interpolation=cv2.INTER_AREA)
    srgb=lambda x: np.where(x<=.0031308,x*12.92,1.055*np.power(np.maximum(x,1e-6),1/2.4)-.055)
    al=np.clip(a,0,1); col=srgb(np.clip(rgb/np.maximum(a,1e-4),0,None)); col=col/(1+np.maximum(col-.86,0)*.62)
    if haze: f=np.clip((z-haze[1])/haze[2],0,haze[3])[...,None]; col=col*(1-f)+np.array(haze[0],F32)/255*f
    e=np.zeros((H,W),F32); nd=e.copy()
    for dy,dx in((0,1),(1,0)):
        sh=lambda x: np.roll(x,(-dy,-dx),(0,1)); e=np.maximum(e,(sh(ID)!=ID)*.9); e=np.maximum(e,(np.abs(sh(z)-z)>np.minimum(sh(z),z)*.05)*1.); nd=np.maximum(nd,np.clip((1-np.sum(sh(N)*N,2))*1.6-.45,0,1)*.7)
    soft=cv2.dilate((ID==7500).astype(np.uint8),np.ones((9,9),np.uint8))>0; e=np.maximum(e,nd).astype(F32); e[soft]=0; e[:2]=e[-2:]=0; e[:,:2]=e[:,-2:]=0; k=np.ones((3,3),np.uint8); zn=cv2.erode(z,k); e*=np.clip(1.15-zn/far,0,1); near=zn<far*.28
    e=np.where(near,cv2.dilate(e,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(5,5))),cv2.dilate(e,np.ones((2,2),np.uint8))); e=np.clip(cv2.GaussianBlur(e,(0,0),.7)*1.15,0,1)[...,None]
    gr=lambda im:(lambda g:((g+(im-g)*sat)-.5)*con+.5)(im.mean(2,keepdims=True)); ik=np.array(ink,F32)/255
    if bgim is not None:
        im=col*al+cv2.resize(bgim,(W,H),interpolation=cv2.INTER_CUBIC)*(1-al); im=im*(1-e)+ik*e; im=dn(np.clip(gr(im),0,1).astype(F32)); z=cv2.resize(z,(WO,HO),interpolation=cv2.INTER_NEAREST)
        np.savez(out+'.npz',im=(im*255).astype(np.uint8),z=z.astype(F32)); cv2.imwrite(out+'.jpg',(im[...,::-1]*255).astype(np.uint8))
    else:
        A=np.maximum(al,e); im=np.where(al>.02,np.clip(gr(col),0,1),0); P=np.minimum((im*al)*(1-e)+ik*e,A); r=dn(np.dstack([P,A]).astype(F32)); np.save(out+'.npy',(r*255).astype(np.uint8)); P,A=r[...,:3],r[...,3:]; cv2.imwrite(out+'.jpg',((P+(1-A)*.6)[...,::-1]*255).astype(np.uint8))
def cam(C,over=OVER): l,t,f,r=C; return camera(l,t,f/over,r)
# ---------- painted sky with modelled clouds
def cloudmap(w,h,cl,light=(-.5,-.62,.6),hi=(255,255,255),lo=(150,182,232),seed=1):
    rg=np.random.default_rng(seed); out=np.zeros((h,w,3),F32); al=np.zeros((h,w),F32); L=np.array(light,F32); L/=np.linalg.norm(L); hi,lo=np.array(hi,F32)/255,np.array(lo,F32)/255
    for (cx,cy,s) in cl:
        k=w/1080; cx,cy,s=cx*k,cy*k,s*k; x0,x1=int(max(0,cx-3*s)),int(min(w,cx+3*s)); y0,y1=int(max(0,cy-2.6*s)),int(min(h,cy+1.2*s))
        if x1<=x0 or y1<=y0: continue
        X,Y=np.meshgrid(np.arange(x0,x1,dtype=F32),np.arange(y0,y1,dtype=F32)); B=[(-1.5,.1,.5),(-.85,-.22,.72),(0,-.5,.95),(.85,-.2,.75),(1.55,.12,.46)]; P=list(B)
        for a,b,r in B:
            for _ in range(13): t=rg.uniform(-math.pi,0) if rg.random()<.8 else rg.uniform(0,math.pi); q=r*rg.uniform(.55,.98); P.append((a+math.cos(t)*q,b+math.sin(t)*q,r*rg.uniform(.2,.42)))
        Z=np.full(X.shape,-1.,F32)
        for a,b,r in P:
            d=1-((X-cx-a*s)**2+(Y-cy-b*s)**2)/(r*s)**2; zz=np.where(d>0,np.sqrt(np.maximum(d,0))*r*s*.8+r*s*.25,-1); m=8.*k; dlt=np.clip((zz-Z)/m,-8,8); Z=np.where(np.maximum(zz,Z)<0,np.maximum(zz,Z),np.where(np.minimum(zz,Z)<0,np.maximum(zz,Z),np.maximum(zz,Z)+m*.5*np.exp(-np.abs(dlt))))
        flat=1/(1+np.exp((Y-(cy+.5*s))/(.05*s))); a=np.clip((Z+1)*.5,0,1)*(Z>0); a=cv2.GaussianBlur(a.astype(F32),(0,0),1.3*k)*flat; Zs=cv2.GaussianBlur(np.maximum(Z,0),(0,0),2.2*k); gx=cv2.Sobel(Zs,cv2.CV_32F,1,0,scale=.125); gy=cv2.Sobel(Zs,cv2.CV_32F,0,1,scale=.125); n=1/np.sqrt(gx**2+gy**2+1); lam=(-gx*L[0]-gy*L[1]+L[2])*n
        hgt=np.clip((cy+.55*s-Y)/(1.5*s),0,1); v=np.clip(.12+.62*np.clip(lam,0,1)+.42*hgt,0,1); v=v*v*(3-2*v); v=cv2.GaussianBlur(v.astype(F32),(0,0),1.2*k)[...,None]; c=lo+(hi-lo)*v; A=a[...,None]
        out[y0:y1,x0:x1]=out[y0:y1,x0:x1]*(1-A)+c*A; al[y0:y1,x0:x1]=al[y0:y1,x0:x1]*(1-a)+a
    return out,al[...,None]
def sky2(cols,cl=(),hor=.6,hi=(255,255,255),lo=(168,196,240),stars=0,moon=None,glow=None,light=(-.5,-.62,.6),seed=1):
    w,h=int(1080*OVER*Q),int(1920*OVER*Q); s=skia.Surface(w,h); cv=s.getCanvas(); cv.scale(w/1080,h/1920)
    cv.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(0,0),skia.Point(0,1920*hor)],[skia.Color(*c) for c in cols],[i/(len(cols)-1) for i in range(len(cols))]))); r=random.Random(4)
    for _ in range(stars): a=r.randint(90,255); cv.drawCircle(r.random()*1080,r.random()*1200,r.choice((1.2,1.7,2.6)),skia.Paint(AntiAlias=True,Color=skia.Color(255,250,225,a)))
    for g in(glow or()): x,y,R,c,a=g; cv.drawCircle(x,y,R,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial(skia.Point(x,y),R,[skia.Color(*c,a),skia.Color(*c,int(a*.35)),skia.Color(*c,0)],[0,.35,1])))
    if moon: x,y,R=moon; cv.drawCircle(x,y,R,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial(skia.Point(x-R*.3,y-R*.3),R*1.6,[skia.Color(255,255,240),skia.Color(226,226,214)]))); [cv.drawCircle(x+a*R,y+b*R,q*R,skia.Paint(AntiAlias=True,Color=skia.Color(196,200,204,150))) for a,b,q in((-.35,.1,.2),(.3,-.35,.14),(.2,.42,.24),(-.1,-.5,.1))]
    im=s.toarray()[:,:,2::-1].astype(F32)/255
    if cl: c,a=cloudmap(w,h,cl,light,hi,lo,seed); im=im*(1-a)+c
    return im
# ---------- vectorised leaves and grass
def mesh(V,F,m,g=7500,smooth=False):
    me=bpy.data.meshes.new('v'); nv,nf=len(V),len(F); k=F.shape[1]; me.vertices.add(nv); me.vertices.foreach_set('co',V.astype(F32).ravel()); me.loops.add(nf*k); me.loops.foreach_set('vertex_index',F.astype(np.int32).ravel()); me.polygons.add(nf); me.polygons.foreach_set('loop_start',np.arange(0,nf*k,k,dtype=np.int32)); me.update(); me.validate()
    return add(me,m,g,smooth=smooth)
RG=np.random.default_rng(7)
def leaves(balls,cols,n,size,squash=1):
    """balls (x,y,z,r); n leaves on each; three tones picked by how the leaf faces the sun"""
    V=[];T=[]
    for x,y,z,r in balls:
        d=RG.normal(size=(n,3)); d/=np.linalg.norm(d,axis=1,keepdims=True); d=d[d[:,2]>-.55]; m=len(d); p=np.array((x,y,z))+d*r*RG.uniform(.82,1.1,(m,1))*np.array((1,1,squash)); u=np.cross(d+RG.normal(size=(m,3))*.45,RG.normal(size=(m,3))); u/=np.linalg.norm(u,axis=1,keepdims=True); w=np.cross(u,d+RG.normal(size=(m,3))*.3); w/=np.linalg.norm(w,axis=1,keepdims=True); s=size*RG.uniform(.7,1.3,(m,1)); u=u*s; w=w*s*.52
        V.append(np.stack([p-u,p+w*.9-u*.1,p+u,p-w*.9-u*.1],1)); q=d@np.array((-.45,-.45,.77))+RG.uniform(-.38,.38,m); T.append(np.digitize(q,(-.12,.5)))
    V=np.concatenate(V); T=np.concatenate(T)
    for k in range(3):
        v=V[T==k]
        if len(v): mesh(v.reshape(-1,3),np.arange(len(v)*4).reshape(-1,4),mat(cols[k],.1,2,rough=.6))
GREENS=(((48,112,58),(80,156,62),(132,196,78)),((60,124,50),(104,174,58),(160,212,82)),((40,104,72),(66,146,84),(116,188,104)))
def tree2(x,y,z,h,c=0,dens=1.):
    tr=mat((122,84,56),.2,4,stretch=(1,1,.3)); g=grp(); cyl((x,y,z-.3),(x+.02*h,y,z+h*.52),h*.052,tr,g=g,r2=h*.032); cyl((x+.01*h,y,z+h*.36),(x+.16*h,y-.03*h,z+h*.6),h*.026,tr,g=g,r2=h*.014); cyl((x+.01*h,y,z+h*.32),(x-.15*h,y+.02*h,z+h*.56),h*.026,tr,g=g,r2=h*.014)
    B=[(0,0,.7,.24),(-.18,.03,.56,.18),(.19,-.04,.58,.19),(.03,.1,.86,.17),(-.1,-.13,.64,.17),(.09,-.14,.74,.17),(-.13,.0,.8,.13)]; B=[(x+a*h,y+b*h,z+q*h,r*h) for a,b,q,r in B]
    for a,b,q,r in B: ball((a,b,q),r*.9,mat(GREENS[c][0],.2,3),7500,bump=.25,sub=3)
    leaves(B,GREENS[c],int(620*dens),h*.022/dens**.5)
def hedge2(x0,y0,x1,y1,h,n,c=0,dens=420,ls=.075):
    B=[]
    for i in range(n): t=(i+.5)/n; B.append((x0+(x1-x0)*t+RG.uniform(-.15,.15),y0+(y1-y0)*t+RG.uniform(-.15,.15),h*.5+RG.uniform(-.06,.1)*h,h*RG.uniform(.5,.64)))
    for b in B: ball(b[:3],b[3]*.92,mat(GREENS[c][0],.2,3),7500,bump=.25,sub=3)
    leaves(B,GREENS[c],dens,ls)
def grass(P,z,col,hmin,hmax,blades=6):
    n=len(P)*blades; X=np.repeat(P[:,0],blades); Y=np.repeat(P[:,1],blades); Z=np.repeat(z,blades); h=np.repeat(RG.uniform(hmin,hmax,len(P)),blades)*RG.uniform(.7,1.15,n); a=RG.uniform(0,2*np.pi,n); l=RG.uniform(.2,.7,n)*h; dx,dy=np.cos(a),np.sin(a); w=.007+.045*h*.4; X=X+dx*.035; Y=Y+dy*.035
    pt=lambda t,lf,wd,s:np.stack([X+dx*l*lf-dy*w*wd*s,Y+dy*l*lf+dx*w*wd*s,Z-.02+h*t],1)
    V=np.stack([pt(0,0,1,1),pt(0,0,1,-1),pt(.45,.2,.85,1),pt(.45,.2,.85,-1),pt(.8,.58,.5,1),pt(.8,.58,.5,-1),pt(1,1,.05,1),pt(1,1,.05,-1)],1).reshape(-1,3); b=np.arange(n)[:,None]*8; F=np.concatenate([b+np.array(q) for q in((0,1,3,2),(2,3,5,4),(4,5,7,6))]); mesh(V,F,mat(col,.12,2,rough=.55),smooth=True)
