import cv2, numpy as np, sys
from PIL import Image, ImageDraw, ImageFont
F='/home/claude/kazreel/web/fonts/Poppins-Bold.ttf'
caps=sys.argv[1].split('|')
outs=[]
for i,c in enumerate(caps):
    im=cv2.imread(f'shot00{i}.jpg'); im=cv2.resize(im,(1080,1920),interpolation=cv2.INTER_AREA)
    # bloom: bright parts blurred at quarter size
    sm=cv2.resize(im,(270,480),interpolation=cv2.INTER_AREA); hi=cv2.subtract(sm,np.full_like(sm,222)); hi=cv2.GaussianBlur(hi,(0,0),9)
    im=cv2.add(im,cv2.multiply(cv2.resize(hi,(1080,1920)),np.full_like(im,1),scale=1))
    # gentle S-curve + saturation
    lut=np.clip(255*(1/(1+np.exp(-(np.arange(256)/255-.5)*5.5))-0.0601)/(0.9399-0.0601),0,255).astype(np.uint8)
    im=cv2.LUT(im,(lut*0.35+np.arange(256)*0.65).astype(np.uint8))
    hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); hsv[...,1]=cv2.LUT(hsv[...,1],np.clip(np.arange(256)*1.12,0,255).astype(np.uint8)); im=cv2.cvtColor(hsv,cv2.COLOR_HSV2BGR)
    # vignette
    y,x=np.ogrid[:1920,:1080]; v=1-0.32*(((x-540)/700)**2+((y-960)/1250)**2); v=np.clip(v,0,1)
    im=(im*v[...,None]).astype(np.uint8)
    p=Image.fromarray(cv2.cvtColor(im,cv2.COLOR_BGR2RGB)); d=ImageDraw.Draw(p); f=ImageFont.truetype(F,112)
    w=d.textlength(c,font=f); d.text(((1080-w)/2,1344-70),c,font=f,fill='white',stroke_width=11,stroke_fill='#15151f')
    p.save(f'ifv_frame{i+1}.jpg',quality=94); outs.append(p.resize((360,640)))
s=Image.new('RGB',(360*len(outs),640)); [s.paste(o,(i*360,0)) for i,o in enumerate(outs)]; s.save('ifv_sheet.jpg',quality=92)
