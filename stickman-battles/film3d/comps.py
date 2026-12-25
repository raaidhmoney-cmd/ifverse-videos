import re,os,time,subprocess,pickle
L={}
for p in('duel9i.pkl','duel9.pkl','duel9m.pkl','duel9k.pkl'):
    for k,v in pickle.load(open(p,'rb')).items():
        if k not in('hits','lands'): L.setdefault(k,len(v['T']))
need={}
for f in('run9.sh','run9x.sh'):
    for m in re.finditer(r'^([A-Z]\d) (\d+) (\d+) (\d+)$',open(f).read(),re.M): k,a,b,s=m[1],*map(int,m.groups()[1:]); need.setdefault(k,set()).update(range(a,min(b,L[k]),s))
need={k:set(range(L[k])) for k in need}; done=set()
while len(done)<len(need):
    for k,fr in list(need.items()):
        if k in done: continue
        if os.path.exists(f'o9/{k}.mp4'): done.add(k); continue
        if all(os.path.exists(f'f9/{k}{f:03d}.json') for f in fr):
            t=time.time(); time.sleep(3); q=subprocess.run(['nice','-n','5','python3','comp11.py',k,'all'],capture_output=True,text=True); print(k,q.stdout[-60:].strip(),q.stderr[-300:],round(time.time()-t),flush=True); done.add(k)
    time.sleep(10)
print('COMPSDONE',flush=True)
