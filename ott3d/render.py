# usage: python3 render.py FIRST LAST  (inclusive) -> frames/NNN.png, skips existing, one frame at a time
import json,os,subprocess,sys,time
H=os.path.dirname(os.path.abspath(__file__)); P=json.load(open(H+'/poses.json')); os.makedirs(H+'/frames',exist_ok=True); T=time.time()
for i in range(int(sys.argv[1]),int(sys.argv[2])+1):
    out=f'{H}/frames/{i:03d}.png'
    if os.path.exists(out): continue
    if time.time()-T>250: print('MORE: run again'); break
    subprocess.run(['python3',H+'/px/anim2.py'],env={**os.environ,'POSE':json.dumps(P[i]),'OUT':out+'.tmp.png'},capture_output=True)
    if os.path.exists(out+'.tmp.png'): os.rename(out+'.tmp.png',out); print(i,'ok',flush=True)
    else: print(i,'FAIL'); break
else: print('DONE')
