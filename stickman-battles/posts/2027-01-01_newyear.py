exec(open('p1.py').read())
# panel 1
floor_line(622)
a=man('flame','castup',330,622,1,'smile',.64)
b=man('frost','show',750,622,-1,'smile',.64)
bubble(['New year, new me!','Gym at 5 AM. Every day.'],340,26,(a['head'][0]+40,a['head'][1]-62),44)
bubble(['I’M IN!!'],850,150,(b['head'][0],b['head'][1]-58),52)
tag('JAN 1',40,662-0,(225,60,20)) if False else None
tag('JAN 1',36,536,(225,60,20))
cv.drawRect(skia.Rect.MakeXYWH(0,668,W_,16),fill(INK))
# panel 2
floor_line(1284)
a=man('flame','lay',330,1250,1,'blink',.64,rot=-90)
b=man('frost','crouch',820,1284,-1,'fear',.64)
bubble(['Bro… it’s 5 AM.'],760,716,(b['head'][0]-10,b['head'][1]-60),46)
bubble(['New year starts','on Monday.'],290,892,(a['head'][0],a['head'][1]-64),46)
tag('JAN 2',36,702,(30,100,220))
f=skia.Font(TF,28); s='@ultrastickmanbattles'; cv.drawString(s,W_-f.measureText(s)-24,1332,f,fill((120,120,130)))
surf.makeImageSnapshot().save('p1.png',skia.kPNG)
