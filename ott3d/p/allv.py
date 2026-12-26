# start/mid/end of every shot at low res -> hq/v/SHOT_i.jpg (skips done)
import json,subprocess,os,sys,time
t0=time.time(); os.makedirs('hq/v',exist_ok=True)
S=[s for s in json.load(open('shots.json')) ]
for name,a,b in S:
    n=b-a; fr=[2,n//2,n-2]; need=[(i,m) for i,m in enumerate(fr) if not os.path.exists(f'hq/v/{name}_{i}.jpg')]
    if not need: continue
    if time.time()-t0>430: print('MORE'); break
    for i,m in need:
        j=f'hq/v/{name}_{i}.jpg'
        r=subprocess.run(f'ATH=.04 timeout 200 python3 sh.py {name} hq/v/{name}_ 5 .25 {m} && python3 grade.py {name} hq/v/{name}_{m:03d} {j}',shell=True,capture_output=True,text=True)
        if not os.path.exists(j): print('FAIL',name,m,r.stderr[-600:],r.stdout[-300:])
else: print('ALL')
