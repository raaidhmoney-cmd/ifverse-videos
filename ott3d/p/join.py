"""grade + speed blur + captions + sound for the hook"""
import sys,json,subprocess,os; from world import *; import soundfile as sf; from scipy.signal import resample_poly
from scipy.signal import butter,sosfilt
W,H,FPS=1080,1920,30; SH=[('hook1',0,41),('hook2',41,69),('hook3',69,117)]; N=117; LEAD=.06
WD=json.load(open('/home/claude/qt/s10/k0_9.json')); CAP=[]
def sp(i): return WD[i][1]+LEAD
for i0,i1,tx in((0,2,'My plane'),(2,3,'has'),(3,5,'no fuel!'),(5,7,'And kids'),(7,9,'are riding'),(9,10,'bikes'),(10,12,'on my'),(12,13,'runway!')): CAP.append([sp(i0),sp(i1) if i1<13 else N/FPS,tx])
CF=skia.Typeface.MakeFromFile('/home/claude/ott3d/MPLUSRounded1c-ExtraBold.ttf')
def cap(im,t,k):
    g=[c for c in CAP if c[0]-1e-3<=t<c[1]-1e-3]
    if not g: return im
    a,b,x=g[0]; A=np.dstack([im,np.full(im.shape[:2],255,np.uint8)]).copy(); S=skia.Surface(A); cv=S.getCanvas(); hot=False; F=skia.Font(CF,80 if hot else 72); F.setSubpixel(True); w=F.measureText(x); u=min(1,(t-a)/.10); s=(.82+.18*(1-(1-u)**3))*(1+.07*math.sin(math.pi*min(1,u))); B=skia.TextBlob.MakeFromString(x,F); y={'hook1':1500,'hook2':1610,'hook3':1500}[k]
    cv.save(); cv.translate(540,y); cv.scale(s,s); P=lambda c,sw=0,bl=0:skia.Paint(AntiAlias=True,Color=skia.Color(*c),**(dict(Style=skia.Paint.kStrokeAndFill_Style,StrokeWidth=sw,StrokeJoin=skia.Paint.kRound_Join) if sw else {}),**(dict(MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,bl)) if bl else {}))
    cv.drawTextBlob(B,-w/2,6,P((0,0,0,150),14,7)); cv.drawTextBlob(B,-w/2,0,P((22,14,28,255),15)); cv.drawTextBlob(B,-w/2,0,P((255,218,70,255) if hot else (255,255,255,255))); cv.restore(); S.flushAndSubmit(); return A[...,:3]
SK={'hook1':sky(((70,110,214),(150,140,226),(255,170,150),(255,214,140)),hor=.72),'hook3':sky(((60,104,214),(140,136,226),(255,184,158)),hor=.27)}; SK['hook2']=SK['hook1']
YY,XX=np.mgrid[0:H,0:W].astype(F32)
def speed(im,ID,vp,amt):
    """streak only the ground that rushes past, along the lines to the vanishing point"""
    m=(((ID>=7600)&(ID<=7603))|(ID==7650)).astype(np.uint8)*255; m=cv2.erode(m,np.ones((5,5),np.uint8)); acc=np.zeros(im.shape,F32); wt=np.zeros((H,W,1),F32); mf=(m/255.).astype(F32)[...,None]; src=im*mf
    for i in range(33): k=1+amt*(i/32-.5); mx=vp[0]+(XX-vp[0])*k; my=vp[1]+(YY-vp[1])*k; acc+=cv2.remap(src,mx,my,cv2.INTER_LINEAR); wt+=cv2.remap(mf,mx,my,cv2.INTER_LINEAR)[...,None]
    bl=acc/np.maximum(wt,.2); a=cv2.GaussianBlur(m,(0,0),1.2).astype(F32)[...,None]/255*np.minimum(1,wt/7); return im*(1-a)+bl*a
def birds(bg,k,t):
    if k=='hook2': return bg
    b=(np.clip(bg,0,1)*255).astype(np.uint8).copy(); g=random.Random(5); X0,Y0=(840,560) if k=='hook1' else (300,300)
    for i in range(6):
        dx,dy=(-150,-60,20,70,140,175)[i],(20,-70,40,-110,-20,-85)[i]; sp=g.uniform(150,260); x=X0+dx+sp*t*(1 if k=='hook1' else -.7); y=Y0+dy-sp*.55*t+8*math.sin(t*6+i); s=g.uniform(10,17)*(1-.12*t); fl=math.sin(t*19+i*1.7); P=[]
        for u in np.linspace(-1,1,13): P.append((x+u*s*1.9,y-s*(abs(u)**.7)*(.62+.42*fl)*(1.15-.35*abs(u))+s*.25*abs(u)))
        cv2.polylines(b,[(np.array(P)*16).astype(np.int32)],False,(58,42,78),max(2,int(s*.17)),cv2.LINE_AA,4); cv2.ellipse(b,(int(x*16),int((y+2)*16)),(int(s*.42*16),int(s*.20*16)),-15,0,360,(58,42,78),-1,cv2.LINE_AA,4)
    return b.astype(F32)/255
def frame(n):
    k,a,b=next(s for s in SH if s[1]<=n<s[2]); f=n-a; im,z,ID=ink(f'r/{k}{f:03d}',birds(SK[k],k,f/30),None if k=='hook2' else ((255,206,176),30,260,.55),rk=.25 if k=='hook2' else .62)
    if k=='hook1': im=speed(im,ID,(540,1330),.075)
    if k=='hook3': im=speed(im,ID,(545,560),.085)
    y,x=(YY-H*.46)/H,(XX-W/2)/W; im=im*(1-.34*np.clip((x*x*1.1+y*y*1.2)-.12,0,1))[...,None]
    g=cv2.resize(cv2.GaussianBlur(cv2.resize(np.maximum(im-.78,0).astype(F32),(270,480),interpolation=cv2.INTER_AREA),(0,0),9),(W,H)); im=np.clip(im+g*.35,0,1)
    d=min(f,b-a-1-f) if n not in range(0,3) else 9                         # fast push across every cut
    if a and f<3: s=1+(.09,.04,.012)[f]
    elif b<N and b-1-n<2: s=1+(.06,.025)[b-1-n]
    else: s=1.
    if s>1:
        acc=np.zeros(im.shape,F32); im=im.astype(F32)
        for i in range(17): q=1+(s-1)*(i/16); M=np.float32([[q,0,W/2*(1-q)],[0,q,H*.45*(1-q)]]); acc+=cv2.warpAffine(im,M,(W,H),borderMode=cv2.BORDER_REPLICATE)
        im=acc/17
    im=(np.clip(im,0,1)*255+.5).astype(np.uint8); return cap(np.ascontiguousarray(im),n/FPS,k)
def sound():
    SR=48000; n=int(N/FPS*SR); R=np.random.default_rng(3); T=np.arange(n)/SR; out=np.zeros((n+SR,2),F32); bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x); lp=lambda x,f:sosfilt(butter(2,f,'low',fs=SR,output='sos'),x); hp=lambda x,f:sosfilt(butter(2,f,'high',fs=SR,output='sos'),x); nm=lambda x:x/max(1e-9,abs(x).max())
    def put(x,t,db,pan=0): i=int(t*SR); x=np.asarray(x); m=min(len(x),len(out)-i); g=10**(db/20); out[i:i+m,0]+=x[:m]*g*math.sqrt((1-pan)/2)*1.414; out[i:i+m,1]+=x[:m]*g*math.sqrt((1+pan)/2)*1.414
    v,sr=sf.read('/home/claude/qt/s10/k0_9.wav'); v=resample_poly(v.astype(np.float64),SR,sr); act=v[abs(v)>.02]; v=v/np.sqrt((act**2).mean())*10**(-15/20); v=np.tanh(v*1.1)/1.1; put(v,LEAD,0)
    wind=nm(bp(R.normal(size=n),180,900)*(.7+.3*np.sin(T*5.1)+.2*np.sin(T*11.7))); cab=np.where((T>41/30)&(T<69/30),.35,1.); put(wind*cab,0,-23); put(nm(lp(R.normal(size=n),120)),0,-24)
    for q in np.arange(0,41/30,.043): t=np.arange(int(.02*SR))/SR; put(nm(hp(R.normal(size=len(t)),2500)*np.exp(-t*300)),q,-33,-.3)                      # freewheel ticks
    for q in np.arange(41/30,N/30,.3125): t=np.arange(int(.15*SR))/SR; e=np.minimum(1,t/.004)*np.minimum(1,(.15-t)/.01); put(nm(np.sin(2*np.pi*930*t)+.4*np.sin(2*np.pi*1860*t))*e,q,-27,.2)      # cockpit warning
    t=np.arange(int(1.2*SR))/SR; boom=nm(np.sin(2*np.pi*np.cumsum(44+70*np.exp(-t*18))/SR)*np.exp(-t*4)+lp(R.normal(size=len(t)),300)*np.exp(-t*9)); put(boom,0,-13); put(boom,69/30,-12)
    for c in(41,69): t=np.arange(int(.32*SR))/SR; w=nm(bp(R.normal(size=len(t)),500,5000)*np.sin(np.pi*t/.32)**2); put(w,c/30-.16,-19,(-.4 if c==41 else .4))
    m=np.zeros(n)                                                                                                                                   # tense pulse under it all
    for i,q in enumerate(np.arange(0,N/30,60/148/2)): t=np.arange(int(.26*SR))/SR; f=(55,55,65.4,55,55,73.4,65.4,51.9)[i%8]; x=(np.sin(2*np.pi*f*t)+.5*np.sin(4*np.pi*f*t)+.25*np.sin(6*np.pi*f*t))*np.exp(-t*11)*np.minimum(1,t/.004); j=int(q*SR); l=min(len(x),n-j); m[j:j+l]+=x[:l]
    st=sum(np.sin(2*np.pi*f*T*(1+.002*np.sin(T*31)))+.4*np.sin(4*np.pi*f*T) for f in(220,261.6,329.6))*(.15+.85*(T/T[-1])**2)*(.75+.25*np.sin(2*np.pi*9.8*T)); put(nm(m),0,-20); put(nm(lp(st,2600)),0,-28)
    t=np.arange(int(1.3*SR))/SR; put(nm(bp(R.normal(size=len(t)),400,5000)*(t/1.3)**2.5),N/30-1.3,-22); x=out[:n]; x[-600:]*=np.linspace(1,0,600)[:,None]; sf.write('hook_pre.wav',x*.7,SR)
    subprocess.run('ffmpeg -y -loglevel error -i hook_pre.wav -af loudnorm=I=-14:TP=-1.2:LRA=9,aresample=48000 hook.wav',shell=True,check=True)
if __name__=='__main__':
    if sys.argv[1]=='s': cv2.imwrite(sys.argv[2],np.hstack([cv2.resize(frame(int(x)),(540,960),interpolation=cv2.INTER_AREA) for x in sys.argv[3:]])[...,::-1])
    elif sys.argv[1]=='snd': sound()
    else:
        sound(); O=sys.argv[2]; p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-i','hook.wav','-map','0:v','-map','1:a','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-preset','slow','-crf','15','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','256k','-t',str(N/30),'-movflags','+faststart',O],stdin=subprocess.PIPE)
        for n in range(N): p.stdin.write(frame(n).tobytes())
        p.stdin.close(); p.wait(); print('OK')
