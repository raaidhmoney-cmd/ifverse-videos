"""render worker i of n.  python3 worker.py I N   -> out/<global frame>.jpg ; run repeatedly until it prints ALLDONE"""
import sys,os,json,time,subprocess,glob
os.chdir('/home/claude/ott3d/p'); os.makedirs('out',exist_ok=True); os.makedirs('tmp_r',exist_ok=True); os.makedirs('r',exist_ok=True); T0=time.time()
I,N=int(sys.argv[1]),int(sys.argv[2])
T=json.load(open('shots.json')); SKIP=set()
todo=[(k,f,a+f) for k,a,b in T if k not in SKIP for f in range(b-a)]
mine=[x for j,x in enumerate(todo) if j%N==I]
env=dict(os.environ,ATH='.02',N3='48')
while True:
    left=[x for x in mine if not os.path.exists(f'out/{x[2]:05d}.jpg')]
    if not left: print('ALLDONE',len(mine)); break
    if time.time()-T0>200: print('MORE',len(left),'of',len(mine)); break
    k=left[0][0]; batch=[x for x in left if x[0]==k][:2]; pre=f'tmp_r/{k}'
    cmd=['python3','hook3hq.py' if k=='hook3' else 'sh.py']+([] if k=='hook3' else [k])+[pre,'24','1']+[str(x[1]) for x in batch]
    r=subprocess.run(cmd,env=env,capture_output=True,text=True)
    for _,f,g in batch:
        p=f'{pre}{f:03d}'
        if not os.path.exists(p+'.done'): print(r.stdout[-1500:],r.stderr[-3000:]); sys.exit('RENDER FAILED '+k+' '+str(f))
        c=subprocess.run(['python3','-c',f"import grade,cv2; o=cv2.imwrite; cv2.imwrite=lambda n,a: o(n,a,[1,98,cv2.IMWRITE_JPEG_SAMPLING_FACTOR,cv2.IMWRITE_JPEG_SAMPLING_FACTOR_444]); grade.shot('{k}','{p}','out/{g:05d}.tmp.jpg')"],env=env,capture_output=True,text=True)
        if c.returncode: print(c.stderr[-3000:]); sys.exit('GRADE FAILED '+k)
        os.rename(f'out/{g:05d}.tmp.jpg',f'out/{g:05d}.jpg')
        for q in glob.glob(p+'*'): os.remove(q)
    print(k,len(batch),'frames',int(time.time()-T0),'s',flush=True)
