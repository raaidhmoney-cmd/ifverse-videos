import json,subprocess,os,cv2,numpy as np
for n,a,b in json.load(open('shots.json')):
    if n.startswith('hook') or n.startswith('X'): continue
    m=(b-a)//2; o=f'hq/all/{n}_'
    if os.path.exists(f'hq/all/{n}.jpg'): continue
    r=subprocess.run(['python3','sh.py',n,o,'6','.25',str(m)],env={**os.environ,'ATH':'.03'},capture_output=True,text=True,timeout=500)
    g=subprocess.run(['python3','grade.py',n,f'{o}{m:03d}',f'hq/all/{n}.jpg'],capture_output=True,text=True)
    print(n,'ok' if os.path.exists(f'hq/all/{n}.jpg') else (r.stderr+g.stderr)[-300:],flush=True)
print('DONE')
