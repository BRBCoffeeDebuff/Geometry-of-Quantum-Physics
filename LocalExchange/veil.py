"""Direct discrimination on small product spaces and long-line position probabilities."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import eigh_tridiagonal,expm
rng=np.random.default_rng(621231)
def reduce(z,axes):
    shape=z.shape
    rest=[i for i in range(z.ndim) if i not in axes]
    v=z.transpose(axes+rest).reshape(np.prod([shape[i] for i in axes]),-1)
    return v@v.conj().T
def distance(A,B):
    return sum(abs(np.linalg.eigvalsh(A-B)))/2
checks=[]
for N in [3,4,5]:
    m=N-1
    R=2**m
    for trial in range(6):
        gaps=rng.uniform(0.,1.,m)
        H=np.zeros((2,N,R,2,N,R))
        for s in range(2):
            for i in range(N):
                for a in range(R):
                    H[s,i,a,s,i,a]=sum(d for j,d in enumerate(gaps) if a&(1<<j))
                    if i<m:
                        b=a^(s<<i)
                        H[s,i,a,s,i+1,b]=H[s,i+1,b,s,i,a]=1
        U=expm(-1j*rng.uniform(0.,8.)*H.reshape(2*N*R,-1))
        u,v=(U[:,j].reshape([2,N]+[2]*m) for j in [0,N*R])
        p=rng.uniform(.05,.95)
        a,b=np.sqrt(p),np.sqrt(1-p)*np.exp(2j*np.pi*rng.random())
        y=a*u+b*v
        recovered=(U.conj().T@y.ravel())[[0,N*R]]
        assert np.linalg.norm(recovered-[a,b])<1.e-9
        w0,w1=[np.sum(abs(z.reshape(2,N,R))**2,axis=(0,2)) for z in [u,v]]
        for hidden in range(m+1):
            for which in ['prefix','hole']:
                ids=list(range(hidden))
                if which=='hole':ids.extend(range(hidden+1,m))
                for pos in [True,False]:
                    axes=([0,1] if pos else [0])+[m+1-i for i in ids]
                    A=reduce(y,axes)
                    B=reduce(a*u-b*v,axes)
                    mix=p*reduce(u,axes)+(1-p)*reduce(v,axes)
                    theory=abs(a*b)*np.sqrt(w1[:hidden+1]@(np.ones(hidden+1) if pos else w0[:hidden+1]))
                    d=distance(A,mix)
                    contrast=distance(A,B)
                    assert abs(d-theory)<1.e-9 and abs(contrast-2*d)<1.e-9
                    # Synthetic randomization control.
                    assert np.linalg.norm(.5*(A+B)-mix)<1.e-9
                    checks.append(dict(sites=N,trial=trial,p=p,access=which,first_missing=hidden+1,
                                       position=int(pos),distance=d,opposite=contrast,error=abs(d-theory)))
save('veil-tests',checks)
def propagate(n,c,t):
    e,V=eigh_tridiagonal(c*(1-np.arange(1,n+1,dtype=float)**-2),np.ones(n-1))
    return abs((V*V[0])@np.exp(-1j*np.outer(e,t)))**2
times=np.arange(1.,81.)
rows,steps=[],[]
for n in [64,128,256,384]:
    ref=propagate(n,0.,times)
    for c in [0.,.25,.5,1.]:
        p=propagate(n,c,times)
        for m in (0,7,n-1):
            q=p[:m+1].sum(axis=0)
            pos=np.sqrt(q)
            lost=np.sqrt((p[:m+1]*ref[:m+1]).sum(axis=0))
            steps.append(dict(sites=n,c=c,prefix=m,opposite=pos[59],lost=lost[59]))
            if n==384:
                rows.extend(dict(c=c,time=t,prefix=m,blank=x,contrast=y,mixed=y/2,lost=f)
                            for t,x,y,f in zip(times,q,pos,lost))
for c in [0.,.25,.5,1.]:
    for col in ['opposite','lost']:
        a,b=[r[col] for r in steps if r['c']==c and r['prefix']==7 and r['sites']>=256]
        assert abs(a-b)<1.e-9
save('veil-data',rows)
save('veil-steps',steps)
fig,(a,b)=figure('veil','How much phase information survives a missing bit?',size=(10.2,3.85))
for ax,c,title in [(a,.25,'Weaker marks, complete escape'),(b,1.,'Stronger marks, trapped component')]:
    rr=[r for r in rows if r['prefix']==7 and r['c']==c]
    ax.plot(times,[r['contrast'] for r in rr],color=blue,label='Position and seven bits')
    ax.plot(times,[r['lost'] for r in rr],color=orange,label='Seven bits without position')
    ax.axhline(1.,ls='--',color=gray,label='Full access')
    ax.set(title=title,ylabel='Best probability difference',xlabel='Time in inverse hopping units',ylim=(-.04,1.08))
    ax.legend(fontsize=8,loc='upper right',bbox_to_anchor=(1.,.92))
finish(fig,'veil')
print(max(r['error'] for r in checks))
