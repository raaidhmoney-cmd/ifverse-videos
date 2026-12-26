import time,sys,os; sys.argv=['h','r/t8','8','1','20','21']
import world; o=world.shoot
def sh(p,s=24,pc=1.): t=time.time(); o(p,s,pc); print('R',round(time.time()-t,1),flush=True)
src=open('hook1.py').read().replace("from world import *","from world import *; from prof2 import shoot")
open('prof2.py','w').write("import world,time\ndef shoot(p,s=24,pc=1.):\n    t=time.time(); world.shoot(p,s,pc); print('R',round(time.time()-t,1),flush=True)\n")
t=time.time(); exec(src); print('tot',time.time()-t)
