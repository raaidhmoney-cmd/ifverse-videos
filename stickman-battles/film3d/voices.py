import numpy as np, kokoro_onnx, json
from scipy.signal import resample_poly, fftconvolve, butter, sosfilt
from scipy.io import wavfile
D='/home/claude/studio/ep1_restaurant/.models/kokoro/'; K=kokoro_onnx.Kokoro(D+'kokoro-v1.0.onnx',D+'voices-v1.0.bin'); SR=48000; rs=np.random.RandomState(2)
def f(x,lo,hi): return sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),x)
def say(txt,v,sp,semi,out,mixv=None):
    st=K.get_voice_style(v); st=st if mixv is None else st*.6+K.get_voice_style(mixv)*.4
    r=2**(semi/12.); x,sr=K.create(txt,voice=st,speed=sp/r,lang='en-us' if v[0]=='a' else 'en-gb'); x=np.asarray(x,np.float64)
    p=int(round(1000/r)); x=resample_poly(x,2*p,1000)      # 24k -> 48k and lower
    e=np.abs(x)>.012; i=np.where(e)[0]; x=x[max(0,i[0]-600):i[-1]+3500]; x/=np.abs(x).max()
    t=np.arange(len(x))/SR; low=np.interp(t*.5,t,x[:]) ; sub=f(np.tanh(x*3)*np.sign(np.sin(2*np.pi*46*t)),50,240)*.22   # growl under the voice
    y=x*.9+sub*np.convolve(np.abs(x),np.ones(1200)/1200,'same')*4+f(np.tanh(x*2.5),1500,5000)*.22; y=np.tanh(y*1.5); y/=np.abs(y).max()
    wavfile.write(out,SR,(y*30000).astype(np.int16)); env=np.convolve(np.abs(y),np.ones(2400)/2400,'same'); print(out,round(len(y)/SR,2)); return y,env/env.max()
a,ea=say('You stole our river.','am_fenrir',.92,-3.2,'v_fire.wav','am_onyx'); b,eb=say('No... You did.','bm_george',.88,-2.2,'v_ice.wav','bm_lewis')
import json; tf,ti=.12,1.92
def env(e,t0): n=np.arange(0,len(e),2000); return [[t0-.02]+[t0+i/SR for i in n]+[t0+len(e)/SR+.25],[0]+[float(min(1,e[i]*1.3)) for i in n]+[0]]
json.dump(dict(fire=env(ea,tf),ice=env(eb,ti),tf=tf,ti=ti),open('vo.json','w'))
try:
    from faster_whisper import WhisperModel
    import glob; m=glob.glob('/home/claude/studio/**/models--Systran--faster-whisper*/snapshots/*',recursive=True); print(m[:1])
    if m:
        w=WhisperModel(m[0],compute_type='int8')
        for n in('v_fire.wav','v_ice.wav'): print(n,[(s.text,s.avg_logprob) for s in w.transcribe(n,language='en',word_timestamps=True)[0]])
except Exception as e: print(e)
