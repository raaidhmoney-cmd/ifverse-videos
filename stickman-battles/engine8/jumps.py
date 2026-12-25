import sys; sys.argv=['x','n']
exec(open('render6.py').read().split("if __name__=='__main__':")[0])
for nm,fn in(('PENCIL',lambda t:A.at(t)),('ERASER',bj)):
    P=np.array([fn(t)[:,:2] for t in T]); d=np.linalg.norm(np.diff(P,axis=0),axis=2); a=np.abs(np.diff(d,axis=0)).max(1); m=d.max(1); hipd=d[:,0]
    bad=[(round(T[i],2),JN[int(d[i].argmax())],int(m[i])) for i in range(len(m)) if m[i]>75]
    print(nm,'fast frames',bad[:60])
    # feet that slide while on the ground
    for s in'LR':
        j=J['to'+s]; y=P[:,j,1]; g=(y[1:]>-26)&(y[:-1]>-26); v=np.abs(np.diff(P[:,j,0])); sl=[(round(T[i],2),int(v[i])) for i in range(len(v)) if g[i] and v[i]>9]; print('  slide',s,sl[:50])
