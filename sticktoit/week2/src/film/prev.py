import sys; sys.path.insert(0, '/home/claude/neon2/film')
import kit
exec(open('/home/claude/neon2/film/film.py').read()); 
if 'SHOTS' not in globals(): SHOTS=[(0,s_draw),(3,s_tape),(6,s_years),(8.4,s_b1),(11.6,s_b1c),(14,s_b2),(16.8,s_b3),(19.4,s_b3c),(20.8,s_b4),(23.2,s_b5),(25.4,s_b6),(28,s_c1),(34,s_c2),(38,s_c3),(46,s_c4),(50,s_d1),(54.6,s_d2),(55.8,s_d2k),(56.9,s_d2b),(58.1,s_d3),(60,None)]
def draw(c,t):
    i=max(k for k in range(len(SHOTS)) if t>=SHOTS[k][0]-1e-6); SHOTS[i][1](c,t); bars(c)
import kit as _k
def pv(ts,path='/tmp/nf.jpg',cols=4,w=480):
    ims=[]
    for t in ts:
        s_,c_=surf(W,H); draw(c_,t); im=finish(s_)[138:942]; im=cv2.resize(im,(w,int(w*804/1920)),interpolation=cv2.INTER_AREA); cv2.putText(im,f'{t:.1f}',(5,16),0,.5,(0,255,255),1); ims.append(im)
    while len(ims)%cols: ims.append(np.zeros_like(ims[0]))
    cv2.imwrite(path,np.vstack([np.hstack(ims[i:i+cols]) for i in range(0,len(ims),cols)]),[1,88])
if __name__=='__main__': pv([float(x) for x in sys.argv[1].split(',')],cols=int(sys.argv[2]) if len(sys.argv)>2 else 4,w=int(sys.argv[3]) if len(sys.argv)>3 else 480)
