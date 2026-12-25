import sys,os,subprocess
from concurrent.futures import ThreadPoolExecutor
N=int(sys.argv[1]); os.makedirs('seg',exist_ok=True); C=[(a,min(N,a+40)) for a in range(0,N,40)]
def go(c):
    o=f'seg/{c[0]:04d}.mp4'
    if os.path.exists(o): return
    e=dict(os.environ,OMP_NUM_THREADS='1'); r=subprocess.run([sys.executable,'render10.py','r',o+'.tmp.mp4',str(c[0]),str(c[1])],env=e,capture_output=True)
    if r.returncode==0: os.rename(o+'.tmp.mp4',o)
    else: print(r.stderr[-500:])
with ThreadPoolExecutor(2) as x: list(x.map(go,C))
print('ALL')
