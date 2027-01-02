"""Read a port prepared dark. Each arm is an independent Jacobi matrix."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import expm
def model(K,gaps,L,extras=False):
    m=len(K)
    blocks=[]
    for j,d in enumerate(gaps):
        n=L+int(extras)*j
        X=np.diag(np.full(n,d,dtype=float))
        for i in range(1,L):X[i,i-1]=X[i-1,i]=1.
        if extras: X[L:,L:]=np.diag(np.arange(j)+j+8.)
        blocks.append(X)
    h=np.zeros((2+sum(len(b) for b in blocks),)*2,complex)
    pos=2
    arms=[]
    for k,X in zip(K,blocks):
        sl=slice(pos,pos+len(X))
        h[sl,sl]=X
        h[pos,:2]=k
        h[:2,pos]=k.conj()
        arms.append(sl)
        pos+=len(X)
    return h,arms
def rays(m):
    return np.array([[1.,np.exp(-2j*np.pi*j/m)] for j in range(m)])/np.sqrt(m)
def perp(k):return np.array([-k[1],k[0]])/np.linalg.norm(k)
def check(name,K,gaps,L,extras=False):
    H,arms=model(K,gaps,L,extras)
    I=np.eye(2)
    M=sum(np.outer(k.conj(),k) for k in K)
    assert np.linalg.norm(M-I)<1.e-10
    err=unequal=0.
    for z in (1.1+.7j,-1.3+.4j,2.1+.9j):
        v=[np.linalg.inv(z*np.eye(len(H[s,s]))-H[s,s])[0,0] for s in arms]
        R=np.linalg.inv(z*np.eye(len(H))-H)[:2,:2]
        err=max(err,np.linalg.norm(R-np.linalg.inv(z*I-K.conj().T@np.diag(v)@K)))
        unequal=max(unequal,max(abs(np.array(v)-v[0])))
    e,V=np.linalg.eigh(H)
    rows=[]
    for t in np.linspace(0.,20.,101):
        W=(V*np.exp(-1j*t*e))@V[:2].conj().T
        A=W[:2]
        defect=np.linalg.norm(A-np.trace(A)*I/2)
        dark=[np.linalg.norm(W[s]@perp(k))**2 for k,s in zip(K,arms)]
        power=[np.linalg.norm(W[s])**2/np.linalg.norm(k)**2 for k,s in zip(K,arms)]
        rows.append(dict(case=name,time=t,dark1=dark[0],worst_dark=max(dark),source=defect,
                         spread=max(power)-min(power),spectral_difference=unequal,inverse_error=err))
    assert err<1.e-9
    if name!='unequal':
        assert max(r['worst_dark'] for r in rows)<1.e-9
        if name!='binary':assert max(r['source'] for r in rows)<1.e-9
    if name in ('binary','two bases'):assert max(r['spread'] for r in rows)>.01
    return rows

K=rays(3)
d=[.5,1.5,.5]
rows=[]
for name,X,g,L,ex in [('matched',K,[.5]*3,80,False),('unequal',K,d,80,False),
                      ('invisible',K,[.5]*3,10,True),('binary',np.eye(2),[.5,1.5],16,False),
                      ('two bases',rays(4),[.5,1.5,.5,1.5],16,False)]:
    y=check(name,X,g,L,ex)
    rows+=y
    print(name,max(r['worst_dark'] for r in y),max(r['spread'] for r in y),y[-1]['dark1'])
    if name=='unequal': assert abs(y[-1]['dark1']-.09185878808995)<1.e-9
save("unlit-data",rows)
H,S=model(K,d,10)
trend=[]
for t in 2.**(-np.arange(9)):
    u=expm(-1j*t*H)[S[0],:2]@perp(K[0])
    q=np.linalg.norm(u)**2
    trend.append(dict(time=t,dark=q,leading=t**8/10368,ratio=10368*q/t**8))
save("unlit-steps",trend)
assert abs(trend[-1]['ratio']-1)<.001
fig,(a,b)=figure('unlit','A dark output tests the other contacts',size=(10.2,3.75))
for name,col in [('matched',blue),('unequal',orange)]:
    r=[x for x in rows if x['case']==name]
    a.plot([x['time'] for x in r],[x['dark1'] for x in r],color=col,label=name.capitalize())
a.set(title='Input perpendicular to the first ray',xlabel='Time in inverse hopping units',ylabel='Probability at the first port')
a.legend(fontsize=8,loc='lower right',bbox_to_anchor=(1.,.11))
for name,col,title in [('two bases',green,'Two bases'),('matched',blue,'Matched trine')]:
    r=[x for x in rows if x['case']==name]
    b.plot([x['time'] for x in r],[x['spread'] for x in r],color=col,label=title)
b.set(title='All dark tests pass in both examples',xlabel='Time in inverse hopping units',ylabel='Spread of response factors')
b.legend(fontsize=8,loc='center right')
finish(fig,'unlit')
