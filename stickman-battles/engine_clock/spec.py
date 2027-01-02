# PIRATE (S) vs CLOCK (G) -- PIRATE wins. CLOCK rewinds, freezes and returns everything.
exec(open('/home/claude/studio/usb17/common.py').read())
elem('sea',((0,60,110),(0,140,185),(80,215,230),(220,250,255)),(0,150,185),
 (('pi_b',(.03,.19,.33),.16,0),('pi_a',(.66,.10,.08),.14,0),('pi_d',(.05,.04,.05),.2,0),('pi_g',(.25,.85,.90),.3,1.0)))
elem('time',((10,70,40),(20,160,90),(255,205,70),(250,255,225)),(15,145,85),
 (('tm_b',(.02,.28,.14),.14,0),('tm_a',(.90,.70,.22),.12,.05),('tm_d',(.01,.09,.05),.2,0),('tm_g',(.45,1.0,.62),.3,1.0)))
NAMES={'S':'PIRATE','G':'CLOCK'}; EL={'S':'sea','G':'time'}
PAL={n:ELEM[EL[n]][0] for n in EL}; BAR={n:ELEM[EL[n]][1] for n in EL}
SEED=613; MUSIC=''; MUSIC_AT=0.0; DUR=16.6; GAP=190; MARGIN_=310
# 0) HOOK: a giant cutlass is already falling on frame 0
face(1,-1)
mv('S',0,'axek',-135,y=470); mv('S',.12,'axek',-112,y=430); mv('S',.22,'smash',-150,y=330,e='hit'); mv('G',0,'guard',165); mv('G',.18,'guard',155)
hurtv(.22,'G',3.0,.10); SHOCKS.append((.22,0)); SFX.append((.22,'boom',.3,.8)); whoosh_(.02,1.0)
mv('S',.34,'smash',-165,y=300); mv('G',.34,'hurt',250,y=300); mv('G',.56,'back',350,y=250,e='out'); mv('S',.6,'skid',-250); mv('G',.714,'skid',400)
SKIDS.append((.56,260,440))
# REWIND at .72: everything jumps back to the start of the swing
mv('S',.724,'axek',-135,y=450); mv('G',.724,'guard',165); DMG.append((.72,'G',-.10)); FEAR['S'].append((.72,1.1))
# 1) CLOCK has seen it: leans away, the blade hits the floor, he kicks, launches, juggles
mv('G',.86,'limbo',250); mv('S',.9,'smash',-60,y=None,e='hit'); crash(.9,90,.8); whoosh_(.78,1.0); SMILE['G'].append((.95,1.5))
blow('G',1.16,'crouch','fkick','guard',2.2,.05,x=90,tgt='chest',off=(160,0),thru=(70,0),dt=.12); take('S',1.16,-90,to=-180,pose='hurt',rec=.14)
blow('G',1.5,'uppw','upp','upp',3.0,.09,x=-80,tgt='chest',off=(70,0),thru=(60,0),dt=.15); take('S',1.5,-230,to=-290,pose='arch',rec=.32,ty=620,rot=-40)
mv('G',1.7,'crouch',-150); dust_(1.7,-150); mv('G',1.86,'leap',-200,y=620)
blow('G',2.02,'tuck','axek','low',2.8,.09,x=-240,y=640,tgt='chest',off=(140,220),thru=(80,-240),dt=.12,pt=.1)
mv('S',2.02,'ahurt',-330,y=600,rot=-40); mv('S',2.3,'down',-420,y=48,e='hit',rot=-90); crash(2.3,-420,1.2)
mv('G',2.4,'crouch',-100); dust_(2.4,-100); mv('G',2.65,'show',330); mv('S',2.55,'down',-425,y=48,rot=-90); mv('S',2.8,'kneel',-430,rot=0)
# 2) CANNON: three balls; CLOCK stops them in the air and sends them back
mv('S',2.95,'show',-380); mv('S',3.1,'palm',-370,e='hit'); mv('S',3.28,'chg',-385); mv('S',3.44,'palm',-370,e='hit'); mv('S',3.6,'chg',-385); mv('S',3.76,'palm',-370,e='hit')
mv('G',3.0,'stand',330); mv('G',3.35,'palm',320,e='hit'); mv('G',3.6,'palm',320); mv('G',3.9,'palm',315); mv('G',4.15,'show',320); mv('G',4.4,'smash',300,e='hit'); mv('G',4.75,'laugh',320); SMILE['G'].append((4.4,5.2))
for q in (3.1,3.44,3.76): SFX.append((q,'boom',.3,.8))
SFX+=[(3.45,'time',.4,1.0),(4.4,'whoosh',.3,1.0)]
mv('S',3.95,'guard',-330); FEAR['S'].append((3.9,4.7)); mv('S',4.4,'brace',-340)
hurtv(4.68,'S',3.0,.12); BOOMS.append((4.68,'G',-340,-220,330)); crash(4.7,-380,.8)
mv('S',4.95,'ahurt',-520,y=280,e='out',rot=-60); flip('S',5.25,'skid',-500,turn=-360); dust_(5.25,-500)
# 3) TIME STOP: PIRATE dashes in and is frozen mid-run; CLOCK walks round him
mv('S',5.45,'roar',-470); mv('S',5.62,'run',-250,run=True); whoosh_(5.5,1.0)
mv('S',5.75,'runhi',-140,y=None); mv('S',7.55,'runhi',-140); FEAR['S'].append((5.9,7.9))
mv('G',5.45,'stand',330); mv('G',5.75,'high',330); SFX.append((5.75,'time',.9,1.0))
mv('G',6.05,'stand',300); VANISH['G'].append((6.15,6.3)); SFX.append((6.15,'time',.3,.9))
mv('G',6.3,'show',-430,f=1); mv('G',6.55,'laugh',-425,f=1); mv('G',6.75,'crouch',-400,f=1); SMILE['G'].append((6.3,6.75))
mv('G',6.95,'fkick',-300,f=1,e='hit'); mv('G',7.12,'uppw',-310,f=1); mv('G',7.28,'upp',-290,f=1,e='hit'); mv('G',7.45,'crouch',-340,f=1)
for q in (6.95,7.28): SFX.append((q,'time',.25,.8))
STOP=(5.75,7.6); MARKS=[(6.95,-170,-170),(7.28,-150,-290)]
hurtv(7.6,'S',3.6,.22); crash(7.62,-120,1.0); BOOMS.append((7.6,'G',-140,-220,480))
mv('S',7.64,'runhi',-140); mv('S',7.9,'ahurt',220,y=520,e='out',rot=70); mv('S',8.2,'down',430,y=48,e='hit',rot=90); crash(8.2,430,1.3)
mv('G',7.75,'show',-330,f=1); mv('G',8.1,'laugh',-330,f=1); SMILE['G'].append((7.8,8.6))
# 4) CLOCK dives to finish; PIRATE rolls away and fights back on the ground
face(-1,1)
mv('S',8.45,'down',430,y=48,rot=90,f=-1); mv('G',8.5,'crouch',-200,f=1); mv('G',8.75,'leap',150,y=700,f=1); whoosh_(8.6,1.0)
mv('S',8.85,'kneel',560,rot=0,f=-1); mv('G',9.05,'smash',330,y=60,e='hit',f=1); crash(9.05,430,1.3); dust_(8.85,470)
mv('S',9.2,'crouch',520,f=-1); mv('G',9.25,'crouch',280,f=1)
blow('S',9.5,'thw','hook','guard',2.2,.06,x=420,tgt='head',off=(150,0),thru=(70,0),dt=.12,f=-1); take('G',9.5,270,to=200,pose='hsnap',rec=.12,f=1)
blow('G',9.82,'crouch','fknee','guard',2.2,.07,x=290,tgt='chest',off=(160,0),thru=(70,0),dt=.12,f=1); take('S',9.82,450,to=500,pose='hurt',rec=.13,f=-1)
blow('S',10.14,'crouch','sweep','low',2.2,.05,x=380,y=None,tgt='knL',off=(160,0),thru=(110,0),dt=.14,f=-1); flip('G',10.5,'skid',-60,turn=360,f=1); dust_(10.5,-60)
# 5) THE GREAT CLOCK: its hand falls on PIRATE. It looks finished.
mv('G',10.75,'crouch',-200,f=1); mv('G',11.0,'chg',-220,f=1); mv('G',11.2,'roar',-230,e='out',f=1); mv('G',11.45,'howl',-230,f=1)
BIG=(10.8,11.55,12.0,250); SFX+=[(10.85,'time',1.0,1.0),(11.55,'whoosh',.4,1.0)]
mv('S',10.9,'guard',300,f=-1); FEAR['S'].append((10.95,12.0)); mv('S',11.4,'brace',280,f=-1); mv('S',11.7,'blkh',270,f=-1)
hurtv(11.85,'S',3.4,.16); BOOMS.append((11.85,'G',270,-200,520)); crash(11.87,280,1.4)
mv('S',12.05,'ahurt',470,y=260,e='out',rot=60,f=-1); mv('S',12.3,'down',560,y=48,e='hit',rot=90,f=-1)
mv('G',12.05,'stand',-260,f=1); mv('G',12.3,'laugh',-260,f=1); SMILE['G'].append((12.0,12.6))
# 6) TURN: PIRATE throws the anchor chain into the clock and jams it
mv('S',12.5,'kneel',550,rot=0,f=-1); mv('S',12.7,'roar',540,f=-1); mv('S',12.85,'chg',540,f=-1); mv('S',13.05,'palm',520,e='hit',f=-1)
mv('G',12.65,'chg',-270,f=1); mv('G',13.05,'high',-270,f=1); mv('G',13.25,'brace',-280,f=1); FEAR['G'].append((13.1,14.4))
CHAIN=(13.05,13.22,14.0); SFX+=[(12.65,'time',.4,.8),(13.05,'whoosh',.3,1.0),(13.22,'shatter',.4,1.0)]
mv('S',13.4,'crouch',480,f=-1); mv('S',13.62,'run',-20,run=True,f=-1); whoosh_(13.45,1.0); mv('G',13.62,'guard',-290,f=1)
blow('S',13.8,'bodyw','body','guard',2.2,.07,x=-90,tgt='chest',off=(190,0),thru=(70,0),dt=.12,f=-1); take('G',13.8,-280,to=-330,pose='hurt',rec=.11,f=1)
blow('S',14.05,'hookw','hook','guard',2.2,.07,x=-170,tgt='head',off=(150,0),thru=(70,0),dt=.12,f=-1); take('G',14.05,-340,to=-380,pose='hsnap',rec=.11,f=1)
blow('S',14.34,'uppw','upp','upp',3.0,.10,x=-230,tgt='chest',off=(60,0),thru=(60,0),dt=.15,f=-1); take('G',14.34,-400,to=-420,pose='arch',rec=.34,ty=700,rot=-40,f=1)
# 7) FINISH: the giant anchor
mv('S',14.6,'crouch',-100,f=-1); dust_(14.6,-100); mv('S',14.8,'castup',-60,f=-1); mv('S',15.0,'high',-50,f=-1); mv('S',15.18,'smash',-110,e='hit',f=-1)
mv('G',14.75,'ahurt',-430,y=420,rot=-30); mv('G',15.0,'kneel',-450,rot=0); dust_(15.0,-450); mv('G',15.15,'blkh',-448); mv('G',15.32,'down',-455,y=48,e='hit',rot=90); FEAR['G'].append((14.8,15.3))
ANCHOR=(14.62,15.02,15.26,-440); SFX+=[(14.65,'sea',.8,1.0),(15.2,'boom',.6,1.0),(15.28,'shatter',.4,.9)]
hurtv(15.26,'G',3.8,1.0); crash(15.26,-440,2.0); BOOMS.append((15.26,'S',-440,-120,760))
mv('G',15.55,'down',-465,y=170,rot=60); mv('G',15.85,'down',-470,y=48,e='hit',rot=90); dust_(15.85,-465,1.3); mv('G',16.6,'down',-475,y=48,rot=90)
mv('S',15.55,'crouch',110,f=-1); mv('S',15.85,'show',150,f=-1); mv('S',16.15,'laugh',150,f=-1); mv('S',16.45,'high',150,f=-1); mv('S',16.6,'show',150,f=-1); SMILE['S'].append((15.55,19))
FAST=[(2.5,2.9,1.3),(5.25,5.6,1.3),(5.85,6.9,1.25),(8.3,8.6,1.3),(10.55,10.8,1.4),(12.35,12.6,1.3),(16.0,16.6,1.2)]
SLOW=[(4.6,4.72,.5),(7.58,7.72,.45),(11.8,11.92,.5),(13.2,13.3,.4),(15.18,15.36,.4)]
def dial(cv,x,y,r,turn,al,w=12,fill=None):
    if fill: cv.drawCircle(x,y,r,P(fill,int(al*.35)))
    cv.drawCircle(x,y,r,SP(FIRE['time'][0],w*1.6,al)); cv.drawCircle(x,y,r,SP(FIRE['time'][2],w*.7,al))
    for j in range(12):
        a=j*.5236; cv.drawLine(x+math.cos(a)*r*.78,y+math.sin(a)*r*.78,x+math.cos(a)*r*.92,y+math.sin(a)*r*.92,SP(FIRE['time'][0],w*.8,al))
    for L,k,wd in ((.72,turn,1.3),(.48,turn/12,1.9)):
        cv.drawLine(x,y,x+math.cos(k-1.5708)*r*L,y+math.sin(k-1.5708)*r*L,SP(FIRE['time'][0],w*wd,al))
def back_fx(cv,o,t):
    if REW0<=o<REW0+REWD: dial(cv,0,-380,330,-(o-REW0)*26,235,15,FIRE['time'][3])
    a,b=STOP
    if a<=t<b:
        u=min(1,(t-a)/.25); al=int(255*min(1,(b-t)/.15))
        cv.drawCircle(30,-330,1700*u,P((205,225,215),int(al*.28))); dial(cv,30,-430,380*u,o*.9 if t<a+.25 else .22/1,int(al*.75),13)
        for tm,x,y in MARKS:
            if t>=tm: dial(cv,x,y,62,0,al,8,(255,255,255)); star(cv,x,y,80,10,FIRE['time'][2],al,int(tm*9))
    a,m,b,x=BIG
    if a<=t<b+.35:
        g=min(1,(t-a)/.35); al=255 if t<b+.1 else int(255*max(0,1-(t-b-.1)/.25)); cy=-600
        dial(cv,x,cy,215*g,(t-a)*5,al,16,FIRE['time'][3])
        f_=max(0,min(1,(t-m)/(11.85-m)))**2; an=-1.5708+f_*3.1416; L=540*g
        ex,ey=x+math.cos(an)*L,cy+math.sin(an)*L
        for col,wd in ((FIRE['time'][0],74),(FIRE['time'][1],48),(FIRE['time'][3],14)): cv.drawLine(x,cy,ex,ey,SP(col,wd*g+2,al))
        cv.drawPath(poly([(ex+math.cos(an)*120,ey+math.sin(an)*120),(ex+math.cos(an+1.9)*90,ey+math.sin(an+1.9)*90),(ex+math.cos(an-1.9)*90,ey+math.sin(an-1.9)*90)]),P(FIRE['time'][1],al))
    a,m,b,x=ANCHOR
    if a<=t<b+.5:
        g=min(1,(t-a)/.3); fall=max(0,min(1,(t-m)/(b-m)))**3; al=255 if t<b+.25 else int(255*(1-(t-b-.25)/.25))
        tip=-640+fall*650; top=tip-520*g
        def anchor(col,w):
            cv.drawLine(x,top,x,tip-20,SP(col,w,al)); cv.drawLine(x-150*g,top+110*g,x+150*g,top+110*g,SP(col,w*.8,al))
            pa=skia.Path(); pa.moveTo(x-230*g,tip-190*g); pa.quadTo(x-190*g,tip,x,tip); pa.quadTo(x+190*g,tip,x+230*g,tip-190*g); cv.drawPath(pa,SP(col,w,al))
            cv.drawCircle(x,top-55*g,55*g,SP(col,w*.6,al))
            for sx in (-1,1): cv.drawPath(poly([(x+sx*230*g,tip-270*g),(x+sx*170*g,tip-160*g),(x+sx*290*g,tip-150*g)]),P(col,al))
        anchor((10,35,70),82*g+6); anchor(FIRE['sea'][1],52*g+4); anchor(FIRE['sea'][3],12*g+2)
def cannon(cv,x,y,d_,trail):
    if trail:
        for q in (3,2,1): cv.drawCircle(x-q*48*d_,y,40-q*7,P((150,150,160),140-q*30))
    cv.drawCircle(x,y,48,P((35,35,45))); cv.drawCircle(x-13,y-14,13,P((165,175,190)))
def front_fx(cv,o,t):
    for i,(fire,y) in enumerate(((3.1,-200),(3.44,-320),(3.76,-250))):
        stop=3.34+i*.34; x0=-220; xs=-60+i*72; back=4.4+i*.1; arr=back+.28-i*.1*0
        if fire<=t<stop: u=(t-fire)/(stop-fire); cannon(cv,x0+(xs-x0)*u,y,1,True)
        elif stop<=t<back: cannon(cv,xs+math.sin(o*60)*4,y,1,False); dial(cv,xs,y,80,o*2,230,7)
        elif back<=t<4.68: u=(t-back)/(4.68-back); cannon(cv,xs+(-340-xs)*u,y+(-220-y)*u,-1,True)
    a,h,b=CHAIN
    if a<=t<b:
        x0,y0=jp('S','haR',t); gx,gy=jp('G','head',t); u=min(1,(t-a)/(h-a)); x1=x0+(gx-x0)*u; y1=y0+(gy-110-y0)*u
        n=int(math.hypot(x1-x0,y1-y0)/46)+1
        for k in range(n+1):
            px,py=x0+(x1-x0)*k/n,y0+(y1-y0)*k/n; cv.drawOval(skia.Rect.MakeXYWH(px-26,py-15,52,30),SP((60,70,90),11))
        cv.drawCircle(x1,y1,30,P(FIRE['sea'][1])); cv.drawCircle(x1,y1,30,SP((10,35,70),9))
        if t>=h:
            rn=random.Random(int(o*30))
            for j in range(9):
                an=rn.uniform(0,6.28); L=rn.uniform(60,190); cv.drawLine(x1,y1,x1+math.cos(an)*L,y1+math.sin(an)*L,SP(FIRE['time'][2],9))
    shockrings(cv,t)
