import sys; sys.argv=['x','A']; exec(open('compv.py').read().split("if __name__")[0]); 
from PIL import Image,ImageDraw,ImageFont
fo=ImageFont.truetype('cinzel.ttf',190); s='THE LAST RIVER'; sp=14
def mask():
    im=Image.new('L',(W,H)); d=ImageDraw.Draw(im); ww=sum(d.textlength(c,font=fo)+sp for c in s)-sp; k=min(1,1560/ww); f=ImageFont.truetype('cinzel.ttf',int(190*k)); g=sp*k; ww=sum(d.textlength(c,font=f)+g for c in s)-g; x=(W-ww)/2
    for c in s: d.text((x,H/2),c,font=f,fill=255,anchor='lm'); x+=d.textlength(c,font=f)+g
    return np.asarray(im,np.float32)/255
M=mask(); r=random.Random(3); EMB=[(r.uniform(150,1770),r.uniform(0,1200),r.uniform(40,170),r.uniform(0,6.3),r.choice([1,1,2,3]),r.uniform(.3,1)) for _ in range(150)]
def tframe(i,n=39):
    t=11.3+i/24; z=1+.035*i/n; Mt=cv2.getRotationMatrix2D((960,540),0,z); m=cv2.warpAffine(M,Mt,(W,H),flags=cv2.INTER_CUBIC); m=np.clip(m,0,1); ins=np.clip(1-cv2.GaussianBlur(1-m,(0,0),7)*1.35,0,1)*m; sd=1/(1+np.exp(-(xx-960)/60)); n1=scr(T2,0,0,W,H,0,t*260); n2=scr(T1,0,0,W,H,200,-t*40); heat=math.exp(-i/13)
    fc=np.array([1.5,.36,.05],np.float32)*(.45+1.4*n1[...,None])+np.clip(n1[...,None]*2.2-1.0,0,1)*np.array([2.4,1.7,.5],np.float32); ic=np.array([.22,.62,1.15],np.float32)*(.55+1.1*n2[...,None])+np.clip(n2[...,None]*2.4-1.15,0,1)*np.array([1.4,1.8,2.],np.float32); c=fc*(1-sd[...,None])+ic*sd[...,None]; bev=np.clip(m-cv2.GaussianBlur(np.roll(m,(2,2),(0,1)),(0,0),1.6),0,1)[...,None]
    a=(c*m[...,None]*(.62+2.2*heat)+bev*1.1*m[...,None]).astype(np.float32); lk=np.zeros((H,W),np.float32); q=np.zeros_like(a)
    fl=np.clip(G(m,16)*2.4*np.clip(n1*2.4-.95,0,1),0,1)*np.clip((590-yy)/90,0,1)*(1-sd); a+=tone((fl*.75*(.35+heat))[...,None],'F')*(1-m[...,None]*.7)
    L=np.zeros((H,W,3),np.float32)
    for x,y,v,p,s_,f_ in EMB: X=x+20*math.sin(t*1.5+p); Y=(y-v*t)%1200-60; ice=x>960; Y=Y if not ice else 1080-Y; line(L,X,Y,X,Y+(v*.05 if not ice else -v*.05),s_,[q_*f_*(.5+.5*math.sin(t*8+p*3))*.8 for q_ in((1.2,2.4,3.6) if ice else (7,2.6,.5))])
    a+=L*.7+G(L,4)*.4; a+=G(a,10)*.20+G(a,42)*.24+G(a,120)*.30*(.5+heat); a+=math.exp(-i/1.7)*np.array([1.7,1.8,2.],np.float32)+(np.exp(-np.abs(yy-540)/3)*np.exp(-np.abs(xx-960)/(300+900*(1-heat)))*2.2*heat)[...,None]*np.array([.7,.85,1.],np.float32)
    x=np.clip((a*(2.51*a+.03))/(a*(2.43*a+.59)+.14),0,1)**(1/2.2); g=np.random.RandomState(i).normal(0,1,(H//2,W//2)).astype(np.float32); x+=cv2.resize(g,(W,H))[...,None]*.010
    x*=min(1,(n-i)/9.); b=int(H*.055); x=np.clip(x,0,1); x[:b]=0; x[-b:]=0; return (x*255+.5).astype(np.uint8)
if __name__=='__main__':
    import sys
    p=subprocess.Popen('ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s 1920x1080 -r 24 -i - -c:v libx264 -crf 12 -preset fast -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 v_T.mp4',shell=True,stdin=subprocess.PIPE)
    for i in range(39):
        im=tframe(i); p.stdin.write(im.tobytes())
        if i in(1,6,20): cv2.imwrite(f'/tmp/ref/t{i}.jpg',cv2.resize(im[...,::-1],(960,540),interpolation=cv2.INTER_AREA))
    p.stdin.close(); p.wait()
