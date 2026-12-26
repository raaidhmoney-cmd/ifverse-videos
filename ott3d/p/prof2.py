import world,time
def shoot(p,s=24,pc=1.):
    t=time.time(); world.shoot(p,s,pc); print('R',round(time.time()-t,1),flush=True)
