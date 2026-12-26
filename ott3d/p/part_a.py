from eng import *
VO=json.load(open('words.json')); WD=VO['words']; CW=VO.get('cap',WD); SOL=dict(t=0,vis=[]); CUR0=CUR
def at(w,n=0):
    for q,s,e in WD:
        if re.sub(r'[^a-z]','',q.lower())==w:
            if n==0: return s
            n-=1
    raise KeyError(w)
def endof(w,n=0):
    for q,s,e in WD:
        if re.sub(r'[^a-z]','',q.lower())==w:
            if n==0: return e
            n-=1
def ah(w,n=0):
    """start of a word in the opening lines"""
    return [s for q,s,e in CW if re.sub(r'[^a-z]','',q.lower())==w][n]
DUR=round((VO['dur']+.30)*30)/30
D_=.03
def VIS(t):
    for v,a,b in VO['vis']:
        if a-.02<=t<b: return v
def bef(w,n=0):
    """start of the word just before the n-th w"""
    for i,(q,s,e) in enumerate(WD):
        if re.sub(r'[^a-z]','',q.lower())==w:
            if n==0: return WD[i-1][1]
            n-=1
    raise KeyError(w)
def dp(k,P): return Cam(*CAMS[k]).pt(P)[2]
def legs(ph,a=1): s=math.sin(ph)*a; lg=lambda q,x:((x+70*q,1500-30*max(0,q)),(x+135*q,1680-50*max(0,math.cos(ph)*(1 if q==s else -1))*a)); return (lg(s,630),lg(-s,770))

LK=dict(N='lamp',A='gold',J='gold',B='gold',Q='gold',G='gold',D='gold',C='day',H='day',I='day',S='lamp',E='lamp',K='lamp')
LT['lamp']=((1.0,.97,.95),(255,216,150),.80,(34,30,92),.34,(1,-.8)); GR['lamp']=(1.015,.995,1.0)
INK=K.INK; F_=lambda s:skia.Font(TF,s)
def tx(cv,q,x,y,s,c,al=.5): F=F_(s); cv.drawTextBlob(skia.TextBlob.MakeFromString(q,F),x-F.measureText(q)*al,y,K.P(c))
def lampband(c):
    def fn(cv):
        q=skia.Path(); q.moveTo(452,474); q.cubicTo(462,232,938,232,948,474); q.close(); K.shape(cv,q,c,17); K.rpoly(cv,[(424,452),(976,452),(976,500),(424,500)],c,20,16); K.rpoly(cv,[(456,400),(944,400),(944,440),(456,440)],(60,56,70),8,9); cv.drawCircle(700,402,58,K.P((230,234,244))); cv.drawCircle(700,402,58,K.P(INK,1,14)); cv.drawCircle(700,402,40,K.P((255,240,170)))
    return fn
def overall(c):
    def fn(cv):
        K.rpoly(cv,[(590,1010),(810,1010),(836,1370),(564,1370)],c,26,14); [cv.drawLine(700+s*88,1020,700+s*118,826,K.P(INK,1,50)) or cv.drawLine(700+s*88,1020,700+s*118,826,K.P(c,1,24)) for s in(-1,1)]; [cv.drawCircle(700+s*86,1030,15,K.P((240,200,100))) or cv.drawCircle(700+s*86,1030,15,K.P(INK,1,7)) for s in(-1,1)]; K.rpoly(cv,[(640,1120),(760,1120),(760,1220),(640,1220)],K.lt(c,.12),12,9)
        for x,y,r in((612,1290,22),(770,1300,28),(730,1080,15)): cv.drawPath(K.oval(x,y,r,r*.7),K.P((92,64,52,150)))
    return fn
def dirt(cv,L): [cv.drawPath(K.oval(x,y,r,r*.6),K.P((110,76,58,120))) for x,y,r in L]
def backof(b,belt=None):
    """turn a costume round: plain back with a seam (and belt), nothing that belongs on the front"""
    if b.get('rear'):
        c=b['shirt']; b['tie']=None
        def bk(cv):
            K.rpoly(cv,[(664,838),(736,838),(736,1424),(664,1424)],c,0,0) if 0 else cv.drawRect(skia.Rect.MakeLTRB(640,884,772,1428),K.P(c)); cv.drawLine(700,900,700,1428,K.P((*K.dk(c,.62),200),1,8))
            if belt: cv.drawLine(502,1215,898,1215,K.P(INK,1,60)); cv.drawLine(512,1215,888,1215,K.P(belt,1,38))
            K.rpoly(cv,[(590,792),(810,792),(822,852),(700,872),(578,852)],K.lt(c,.14),14,13)
        b['bodyover']=bk
    return b
def waves(cv,x,y,s,t,n=4,col=(255,214,110),dirn=None,a=230,sp=1.5):
    """rings of sound"""
    for i in range(n):
        q=(t*sp+i/n)%1; r=s*(.35+1.5*q); al=int(a*(1-q)*min(1,q*6)); rc=skia.Rect.MakeLTRB(x-r,y-r,x+r,y+r)
        for w,c in((s*.12+7,INK_(al*.55)),(s*.07+2,(*col,al))):
            p=skia.Paint(AntiAlias=True,Color=skia.Color(*c),Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap)
            [cv.drawArc(rc,b-34,68,False,p) for b in((180,0) if dirn is None else dirn)]
INK_=lambda a:(20,12,36,int(a))
def glow(cv,x,y,r,col,a): cv.drawCircle(x,y,r,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial(skia.Point(x,y),r,[skia.Color(*col,int(a)),skia.Color(*col,int(a*.4)),skia.Color(*col,0)],[0,.4,1])))
def beamlight(cv,x,y,ang,L,w0,w1,col=(255,240,180),a=120):
    c,s=math.cos(ang),math.sin(ang); n=(-s,c); p=K.poly([(x+n[0]*w0,y+n[1]*w0),(x+c*L+n[0]*w1,y+s*L+n[1]*w1),(x+c*L-n[0]*w1,y+s*L-n[1]*w1),(x-n[0]*w0,y-n[1]*w0)]); cv.drawPath(p,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([skia.Point(x,y),skia.Point(x+c*L,y+s*L)],[skia.Color(*col,a),skia.Color(*col,0)]),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,8)))
def dark(cv,a,x=540,y=960,r0=300,r1=1300,col=(8,8,34)): cv.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeRadial(skia.Point(x,y),r1,[skia.Color(*col,0),skia.Color(*col,0),skia.Color(*col,int(a))],[0,r0/r1,1])))
def sweat(cv,x,y,r): p=skia.Path(); p.moveTo(x,y-r*1.8); p.cubicTo(x-r*1.5,y+r*.6,x+r*1.5,y+r*.6,x,y-r*1.8); cv.drawPath(p,K.P((140,212,255))); cv.drawPath(p,K.P(INK,1,max(2,r*.28)))
def talkm(t,on=True): return .25+.75*abs(math.sin(t*15))*(.6+.4*math.sin(t*6.3)) if on else 0
def lens(t,s=0): return (.018*math.sin(t*1.7+s),.012*math.sin(t*2.3+s))
def loot(cv,cam,P,t,n=16,v=3.4,seed=4,col=((250,246,232),(236,240,248),(206,214,230))):
    """papers and box doors thrown up from P, tumbling down in front of the camera"""
    r=random.Random(seed); X,Y,d=cam.pt(P); s=cam.f/d
    for i in range(n):
        a=r.uniform(-2.6,-.55); q=v*r.uniform(.6,1.25); e=t+r.uniform(-.10,.06)
        if e<=0 or e>1.5: continue
        px,py=X+math.cos(a)*q*e*s*.8,Y+(math.sin(a)*q*e+3.0*e*e)*s; w=r.uniform(.07,.16)*s*(1+.5*e); cv.save(); cv.translate(px,py); cv.rotate(e*420*(1 if i%2 else -1)+i*40); cv.scale(1,.35+.65*abs(math.cos(e*7+i))); K.rpoly(cv,[(-w,-w*.62),(w,-w*.62),(w,w*.62),(-w,w*.62)],col[i%3],5,max(3,.022*s)); cv.restore()
def chunks(cv,cam,P,e,n=22,seed=5,v=(2.6,5.4),near=1.):
    r=random.Random(seed); X,Y,d=cam.pt(P); s=cam.f/d
    for i in range(n):
        a=r.uniform(-2.8,-.35); q=r.uniform(*v); px,py=X+math.cos(a)*q*e*s*.8,Y+(math.sin(a)*q*e+4.6*e*e)*s; w=r.uniform(.05,.16)*s*near*(1+.8*e)
        if e<1.1: cv.save(); cv.translate(px,py); cv.rotate(e*500*(1 if i%2 else -1)+i*30); K.rpoly(cv,[(-w,-w*.6),(w*.8,-w*.8),(w,w*.6),(-w*.7,w*.8)],((186,174,162),(150,132,122),(214,202,188))[i%3],6,max(3,.03*s)); cv.restore()
