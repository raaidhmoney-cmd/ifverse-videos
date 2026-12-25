import sys; sys.argv=['x','n']
exec(open('draw7.py').read())
T=np.arange(0,TOT,1/60.)
for nm,F_ in(('A',A),('B',B)):
    P=np.array([F_.at(t)[:,:2] for t in T]); d=np.linalg.norm(np.diff(P,axis=0),axis=2); m=d.max(1); print(nm,'fast',[(round(T[i],2),JN[int(d[i].argmax())],int(m[i])) for i in range(len(m)) if m[i]>85])
    for s in 'LR':
        j=J['to'+s]; y=P[:,j,1]; g=(y[1:]>-26)&(y[:-1]>-26); v=np.abs(np.diff(P[:,j,0])); sl=[round(T[i],1) for i in range(len(v)) if g[i] and v[i]>10]; print(' slide',s,sorted(set(sl)))
for nm,fn in(('gripA',handA),('shield',lambda t:shc(t)[0]),('kat',lambda t:kat(t)[0]),('spearA',lambda t:(spearst(t)[0]*3,0)),('katA',lambda t:(kat(t)[1]*3,0))):
    P=np.array([fn(t) for t in T if nm!='kat' and nm!='katA' or t<34.3]); d=np.linalg.norm(np.diff(P,axis=0),axis=1); print(nm,[(round(T[i],2),int(d[i])) for i in range(len(d)) if d[i]>80])
