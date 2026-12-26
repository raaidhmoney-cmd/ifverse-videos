def shot(t):
    for f,a,b in SH:
        if a-1e-6<=t<b-1e-6: return f,a,b
    return SH[-1]
NOW={}
def cover(cv,d):
    """draw the set again wherever it stands nearer than depth d (seen from the plate camera)"""
    if 'z' not in NOW: U=NOW['u']; NOW['z']=cv2.remap(plate(NOW['k'])['z'],U[...,0]-.5,U[...,1]-.5,cv2.INTER_NEAREST,borderMode=cv2.BORDER_REPLICATE)
    m=(NOW['z']<d).astype(np.uint8)*255; m=cv2.GaussianBlur(cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((9,9),np.uint8)),(3,3),0); im=NOW['im']; M=np.dstack([cv2.multiply(im,cv2.merge([m]*3),scale=1/255.),m]); cv.drawImage(skia.Image.fromarray(np.ascontiguousarray(M),skia.kRGBA_8888_ColorType,skia.kPremul_AlphaType),0,0)
SHAFT={}
def frame(t,n=None):
    K.T=t; f,a,b=shot(t); SC.clear(); tm=lambda k:min(t+k/68,b-1e-4); c0,k,bl,d0,o=f(tm(0),a,b); CUR['L']=o.get('L',LK.get(k,'night')); c1=f(tm(.93),a,b)[0]
    P0=c0.pt((0,0,1.5)); P1=c1.pt((0,0,1.5)); mv=math.hypot(P0[0]-P1[0],P0[1]-P1[1]); nc=4 if mv<5 else(7 if mv<14 else 12); nc=min(nc,n) if n else nc; n=n or max(o.get('n',4),nc); last=-1; still=t<1e-6; acc=np.zeros((H,W,3),F32)
    for i in range(n):
        q=0 if still else i/n; cam,_,bl,dr,o=f(tm(q),a,b); ci=i*nc//n
        if ci!=last: last=ci; uu=solve(k,f(tm(0 if still else ci/nc),a,b)[0],((ci*.618+.31)%1-.5,(ci*.382+.17)%1-.5) if nc>1 else (0,0)); im,m=warp(k,uu,bl,o.get('occ')); NOW.clear(); NOW.update(k=k,u=uu,im=im)
        A,S=surf(im); cv=S.getCanvas(); CUR['i']={}; dr(cv)
        if m is not None: M=np.dstack([(im*(m[...,None]/255.)).astype(np.uint8),m]); cv.drawImage(skia.Image.fromarray(np.ascontiguousarray(M),skia.kRGBA_8888_ColorType,skia.kPremul_AlphaType),0,0)
        S.flushAndSubmit(); cv2.accumulate(A[...,:3],acc)
    im=grade((acc/n+.5).astype(np.uint8),CUR['L']); im=cv2.convertScaleAbs(im,alpha=1.17,beta=5) if k in 'WH' else im; sh_=SHAFT.get(k); im=shafts(im,t,(-120 if sh_[1]>0 else 1200),sh_[1],sh_[2],sh_[0]) if sh_ else im; im=cv2.addWeighted(im,1.28,cv2.GaussianBlur(im,(0,0),1.6),-.28,0); A,S=surf(im); cv=S.getCanvas()
    if o.get('rays') and 0<=t-o['rays'][0]<.3: rays(cv,o['rays'][1],o['rays'][2],(t-o['rays'][0])/.3)
    if k not in 'MD': motes(cv,t,16 if CUR['L']=='day' else 30,*{'lamp':((255,226,160),150),'day':((255,255,236),110),'gold':((255,226,160),170),'dusk':((210,255,150),220),'night':((200,226,255),120)}[CUR['L']])
    S.flushAndSubmit(); im=A[...,:3].copy()
    if o.get('post'):
        acc=np.zeros((H,W,3),F32)
        for i in range(8): A,S=surf(im); o['post'](S.getCanvas(),t if t>DUR-1.5/FPS else min(t+i/8*.5/FPS,DUR-1/FPS),a); S.flushAndSubmit(); cv2.accumulate(A[...,:3],acc)
        im=(acc/8+.5).astype(np.uint8)
    for g,s,_ in SH[1:]:
        d=(t-s)*FPS; k_=TR[g.__name__]
        if k_[:4]=='whip' and -5<=d<5: im=whip(im,d,1 if k_=='whipL' else -1)
        elif k_=='punch' and -3<=d<4: im=punch(im,d)
    return im if NOCAP else capdraw(im,t)
NOCAP=False
CF=skia.Typeface.MakeFromFile('/home/claude/ott3d/MPLUSRounded1c-ExtraBold.ttf')
def groups():
    """one or two spoken words at a time, never across a pause or a full stop"""
    G=[];i=0
    while i<len(CW):
        q,a,b=CW[i]; k=1
        if i+1<len(CW) and not re.search(r'[.!?,:]$',q) and CW[i+1][1]-b<.22 and len(q)+len(CW[i+1][0])<=15: k=2
        if k==2 and i+2<len(CW) and not re.search(r'[.!?,:]$',CW[i+1][0]) and CW[i+2][1]-CW[i+1][2]<.22 and re.search(r'[.!?,:]$',CW[i+2][0]) and sum(len(CW[i+j][0]) for j in range(3))<=15: k=3
        G.append([a-.03,CW[i+k-1][2],' '.join((w[0].rstrip(',') if 'a.m.' in w[0] else re.sub(r'[.,!:]+$','',w[0])) for w in CW[i:i+k])]); i+=k
    for g in G: g[0]=round(g[0]*FPS)/FPS; g[0]=min([c for _,c,_ in SH if abs(c-g[0])<2.1/FPS] or [g[0]],key=lambda c:abs(c-g[0]))
    for j,g in enumerate(G): n=G[j+1][0] if j+1<len(G) else DUR; g[1]=n if n-g[1]<.5 else g[1]+.45
    return G
CG=groups()
def capdraw(im,t):
    """small white rounded captions, one or two words"""
    t=min(t+1e-4,DUR-1e-3); g=[x for x in CG if x[0]<=t<x[1]]
    if not g: return im
    a,b,x=g[0]; A,S=surf(im); cv=S.getCanvas(); F=skia.Font(CF,72); F.setEdging(skia.Font.Edging.kSubpixelAntiAlias); F.setSubpixel(True); F.setHinting(skia.FontHinting.kNone); w=F.measureText(x); m=min(1,900/w); k=(.90+.10*ease((t-a)/.09))*m; B=skia.TextBlob.MakeFromString(x,F); cv.save(); cv.translate(540,1345); cv.scale(k,k)
    cv.drawTextBlob(B,-w/2,5,skia.Paint(AntiAlias=True,Color=skia.Color(0,0,0,150),Style=skia.Paint.kStrokeAndFill_Style,StrokeWidth=12,StrokeJoin=skia.Paint.kRound_Join,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,7)))
    cv.drawTextBlob(B,-w/2,0,skia.Paint(AntiAlias=True,Color=skia.Color(14,10,18),Style=skia.Paint.kStroke_Style,StrokeWidth=11,StrokeJoin=skia.Paint.kRound_Join)); cv.drawTextBlob(B,-w/2,0,skia.Paint(AntiAlias=True,Color=skia.Color(255,255,255))); cv.restore(); S.flushAndSubmit(); return A[...,:3]
if __name__=='__main__':
    import subprocess
    if sys.argv[1]=='s':
        r=[cv2.resize(frame(float(x),2)[...,::-1],(432,768),interpolation=cv2.INTER_AREA) for x in sys.argv[2:]]; n=min(len(r),6); r+= [np.zeros_like(r[0])]*(-len(r)%n); cv2.imwrite('d.jpg',np.vstack([np.hstack(r[i:i+n]) for i in range(0,len(r),n)]))
    elif sys.argv[1]=='x': [cv2.imwrite(f'x{i}.png',frame(float(x))[...,::-1]) for i,x in enumerate(sys.argv[2:])]
    else:
        NOCAP=True; a,b=int(sys.argv[2]),int(sys.argv[3]); o=f'out/p{a:05d}.mp4'
        if os.path.exists(o): sys.exit()
        p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','12','-preset','medium','-threads','1','-pix_fmt','yuv420p',o+'.tmp.mp4'],stdin=subprocess.PIPE)
        for i in range(a,b): p.stdin.write(frame(i/FPS).tobytes())
        p.stdin.close(); p.wait(); os.replace(o+'.tmp.mp4',o)
