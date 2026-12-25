import os,sys; a,b,st,o=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
L=','.join(f'{f/60:.4f}' for f in range(a,b,st)); os.environ.update(NS='1',OUT=o); sys.exit(os.system(f'python3 render10.py s {L} 200 15 >/dev/null 2>&1'))
