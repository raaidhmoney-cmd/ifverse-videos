"""helper I of N. python3 helper.py I N   -> out/<global frame>.jpg ; run repeatedly until it prints ALLDONE"""
import sys,os,json,time,subprocess,glob
os.chdir('/home/claude/ott3d/p'); os.makedirs('out',exist_ok=True); os.makedirs('tmp_r',exist_ok=True); os.makedirs('r',exist_ok=True); T0=time.time()
I,N=int(sys.argv[1]),int(sys.argv[2])
T=json.load(open('shots.json')); SKIP=set()
todo=[(k,f,a+f) for k,a,b in T if k not in SKIP for f in range(b-a)]
HI={'X2','X3'}; FIX={'A2','A5'}
os.makedirs('fix',exist_ok=True); os.makedirs('hi',exist_ok=True)
hil=[x for x in todo if x[0] in HI][I::N]
fixl=[x for x in todo if x[0] in FIX][I::N]
rest=[x for x in todo if x[0] not in FIX|HI][::-1][I::N]
def done_elsewhere():
    W='/tmp/work'; subprocess.run(['git','-C',W,'fetch','-q','origin','+refs/heads/frames5*:refs/remotes/origin/frames5*'],capture_output=True)
    got=set()
    for pre in ['frames5-%d'%i for i in range(6)]+['frames5h-%d'%i for i in range(N)]:
        r=subprocess.run(['git','-C',W,'ls-tree','--name-only','origin/'+pre],capture_output=True,text=True)
        got|={int(n[:-4]) for n in r.stdout.split() if n.endswith('.jpg') and n[:-4].isdigit()}
    return got
while True:
    left=[x for x in hil if not os.path.exists(f'hi/{x[2]:05d}.jpg')]; dst='hi'
    if not left: left=[x for x in fixl if not os.path.exists(f'fix/{x[2]:05d}.jpg')]; dst='fix'
    if not left:
        got=done_elsewhere(); dst='out'
        left=[x for x in rest if x[2] not in got and not os.path.exists(f'out/{x[2]:05d}.jpg')]
    if not left: print('ALLDONE'); break
    if time.time()-T0>200: print('MORE',dst,len(left)); break
    k=left[0][0]; batch=[x for x in left if x[0]==k][:1 if dst=='hi' else 2]; pre=f'tmp_r/{k}'
    env=dict(os.environ,ATH='.02',N3='48'); env.pop('NDL',None)
    if dst in ('fix','hi'): env['NDL']='1'
    cmd=['python3','hook3hq.py' if k=='hook3' else 'sh.py']+([] if k=='hook3' else [k])+[pre,'24','1.4' if dst=='hi' else '1']+[str(x[1]) for x in batch]
    r=subprocess.run(cmd,env=env,capture_output=True,text=True)
    for _,f,g in batch:
        p=f'{pre}{f:03d}'
        if not os.path.exists(p+'.done'): print(r.stdout[-1500:],r.stderr[-3000:]); sys.exit('RENDER FAILED '+k+' '+str(f))
        c=subprocess.run(['python3','-c',f"import grade,cv2; o=cv2.imwrite; cv2.imwrite=lambda n,a: o(n,a,[1,98,cv2.IMWRITE_JPEG_SAMPLING_FACTOR,cv2.IMWRITE_JPEG_SAMPLING_FACTOR_444]); grade.shot('{k}','{p}','{dst}/{g:05d}.tmp.jpg')"],env=env,capture_output=True,text=True)
        if c.returncode: print(c.stderr[-3000:]); sys.exit('GRADE FAILED '+k)
        if dst=='hi':
            import cv2; t_=f'{dst}/{g:05d}.tmp.jpg'; im=cv2.resize(cv2.imread(t_),(1080,1920),interpolation=cv2.INTER_AREA); cv2.imwrite(t_,im,[1,98,cv2.IMWRITE_JPEG_SAMPLING_FACTOR,cv2.IMWRITE_JPEG_SAMPLING_FACTOR_444])
        os.rename(f'{dst}/{g:05d}.tmp.jpg',f'{dst}/{g:05d}.jpg')
        for q in glob.glob(p+'*'): os.remove(q)
    print(k,len(batch),'frames',int(time.time()-T0),'s',flush=True)
