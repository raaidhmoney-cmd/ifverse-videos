s=open('voices.py').read(); i=s.index("a,ea=say("); exec(s[:i])
L=dict(n1=('Two kings.','bm_daniel',.84,-2.4,'am_onyx'),n1b=('One river.','bm_daniel',.84,-2.4,'am_onyx'),n2=('But the river... was already dead.','bm_daniel',.88,-2.4,'am_onyx'),war=('War!','am_fenrir',.62,-3.4,'am_onyx'),back=("The river... it's back.",'bm_george',.88,-2.2,'bm_lewis'),turn=("Now... it's my turn.",'am_onyx',.80,-5.0,'bm_daniel'))
E={}
for k,(tx,v,sp,se,mx) in L.items(): y,e=say(tx,v,sp,se,f'v_{k}.wav',mx); E[k]=e
def env(e,t0): n=np.arange(0,len(e),2000); return [[t0-.02]+[t0+i/SR for i in n]+[t0+len(e)/SR+.3],[0]+[float(min(1,e[i]*1.3)) for i in n]+[0]]
hw=np.interp(np.arange(0,int(.72*SR)),[0,2000,int(.5*SR),int(.72*SR)],[.2,1,.9,.3])
json.dump(dict(HT=env(hw,36/24.),LO=env(E['back'],.62),DK=env(E['turn'],1.40)),open('vof.json','w'))
from faster_whisper import WhisperModel
w=WhisperModel('tiny.en',compute_type='int8',local_files_only=True)
for k in L: x=resample_poly(wavfile.read(f'v_{k}.wav')[1]/32768.,1,3).astype(np.float32); x=np.pad(x,8000); print(k,''.join(q.text for q in w.transcribe(x,language='en')[0]))
