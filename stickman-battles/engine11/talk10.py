import sys,json; sys.argv=['x']
from scene10 import *
import soundfile as sf
PICK=json.load(open('pick_takes.json'))
# key: (fight time or None=absolute video time, offset, speed, semitones, gain)
T={'h01':(0,.05,1.06,-2,1.2),'p01':(1.30,.07,1.05,-1,1.15),'h02':(3.95,0,1.15,-2,1.15),'p02':(4.86,.09,1.05,0,1.15),'p03':(6.98,0,1.0,-1,1.25),'h03':(8.55,.25,1.1,-2,1.1),'p04':(10.65,0,1.15,-1,1.25),'h04':(11.90,.22,1.05,-2,1.15),'h05':(13.50,0,1.0,-2,1.15),'p05':(15.46,0,1.08,-1,1.2),
   'h06':(19.10,0,1.05,-2,1.3),'p06':(21.86,0,1.02,-1,1.3),'h07':(23.30,.11,1.15,-2,1.15),'p07':(24.45,.19,1.1,-1,1.2),'h08':(26.62,0,1.3,-2,1.1),'p08':(28.24,.04,1.0,-1,1.45),'h09':(29.12,0,1.15,-1,1.35)}
D={}; MAXD={'h10':.95}
for k_,(s_,o,sp,se,g) in T.items():
    tk=PICK[k_]; x,sr=sf.read(f'/home/claude/tts/out/{k_}_{tk}.wav'); q=np.where(np.abs(x)>.06*np.abs(x).max())[0]; d=(q[-1]-q[0])/sr/sp; d=min(d,MAXD.get(k_,9)); t0=o if s_==0 else vt(s_)+o; D[k_]=[tk,round(t0,3),sp,se,g,round(d,2)]
json.dump(D,open('talk10.json','w')); L=sorted(D.items(),key=lambda v:v[1][1])
for (a,b),(c,d) in zip(L,L[1:]+[L[-1]]): print(a,b[1],round(b[1]+b[5],2),'OVERLAP' if b[1]+b[5]>d[1]+.02 and a!=c else '')
print('TOT',TOT)
