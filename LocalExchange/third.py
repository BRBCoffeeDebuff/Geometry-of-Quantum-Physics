"""Product triples, delayed pair counts and reconstruction without launch times."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import convolution_matrix
rng=np.random.default_rng(6313)
def choose(p,shots):
    if shots==0:return p
    return rng.multinomial(shots,p.ravel()/p.sum()).reshape(p.shape)/shots
def measurements(rho,shots=0):
    n=len(rho)
    p=rho.diagonal().real
    tr=choose(np.einsum('i,j,k->ijk',p,p,p),shots)
    i,j,k=np.indices(tr.shape)
    def hist(d,w):return np.bincount(d.ravel()+n-1,weights=w.ravel(),minlength=2*n-1)
    C=hist(i-j,tr)
    M=hist(i-j,(i-k)*tr)
    out=[]
    for d in range(1,n):
        e=np.eye(n+d,n)
        late=np.roll(e,d,axis=0)
        h=0j
        for phase in (1,1j):
            A=np.array([(e+s*phase*late)/2 for s in (1,-1)])
            probs=(A@rho@A.conj().transpose(0,2,1)).diagonal(axis1=1,axis2=2).real
            pr=choose(np.maximum(probs[:,:,None]*p,0.),shots)
            a,b=np.indices((n+d,n))
            h+=phase*hist(a-b,pr[0]-pr[1])
        out.append(h[:2*n-1])
    return C,M,out
def invert(C,M,out):
    n=len(out)+1
    if C[-1]<=0:raise ValueError("empty edge")
    m=n-1-M[-1]/C[-1]
    mat=np.column_stack([np.pad((k-m)*C-M,(k,n-1-k)) for k in range(n)])
    _,_,V=np.linalg.svd(mat,full_matrices=False)
    p=V[-1]/V[-1].sum()
    rho=np.diag(p+0j)
    for d,h in enumerate(out,1):
        D=convolution_matrix(p[::-1],n)[:,d:]
        sol=np.linalg.lstsq(D,h,rcond=None)[0]
        rho+=np.diag(sol,-d)+np.diag(sol.conj(),d)
    return rho
def check(rho,C,M,out):
    p=np.diag(rho).real
    j=np.arange(len(p))
    obs=[C,M]+out
    expected=[p,p*(j-p@j)]+[np.pad(np.diag(rho,-d),(d,0)) for d in j[1:]]
    return max(abs(row-np.convolve(ref,p[::-1])).max() for row,ref in zip(obs,expected))
def state(X):
    A=np.array(X,complex)
    s=A@A.conj().T
    return s/s.trace()
def rand(n,r):
    return state(rng.normal(size=(n,r))+1j*rng.normal(size=(n,r)))
cases={'early25':np.diag([.25,.75]),'early75':np.diag([.75,.25]),
       'pure':state([[1],[1j],[1]]),'zero':state([[1],[1]]),
       'mixed':state([[1,0],[1j,1],[1,1j]]),
       'rank2':rand(5,2),'rank5':rand(5,5)}
rows=[]
for name,r in cases.items():
    obs=measurements(r)
    rec=invert(*obs)
    defect=check(r,*obs)
    err=np.linalg.norm(rec-r)
    assert max(defect,err)<1.e-8
    for (i,j),v in np.ndenumerate(r):
        rows.append(dict(case=name,i=i,j=j,real=v.real,imag=v.imag,real_fit=rec[i,j].real,
                         imag_fit=rec[i,j].imag,error=err,defect=defect))
save("third-data",rows)
control=[]
for p in [.25,.75]:
    for mode in ('independent','shared','independent jitter','common jitter'):
        # A pure early slot with jitter, or an actual two-slot mixture.
        V=np.array([p,1-p])
        joint=np.einsum('i,j,k->ijk',V,V,V)
        if mode in ('shared','common jitter'):
            joint[:]=0.
            joint[0,0,0]=p
            joint[1,1,1]=1-p
        control.append(dict(p=p,mode=mode,pair=joint[0,1].sum(),triple=joint[0,1,1]))
save('third-control',control)
steps=[]
for name in ('mixed','rank2'):
    rho=cases[name]
    for shots in (1000,10000,100000,1000000):
        for run in range(64):
            fit=invert(*measurements(rho,shots))
            steps.append(dict(name=name,shots=shots,run=run,frobenius=np.linalg.norm(rho-fit),
                              minimum=np.linalg.eigvalsh(fit)[0]))
save("third-steps",steps)
fig,(A,B)=figure('third','Relative arrival times can identify a mixed pulse',size=(10,3.7))
for p,sign,col in [(.25,1,blue),(.75,-1,orange)]:
    r=next(x for x in control if x['p']==p)
    A.bar(np.arange(2)-sign*.17,[r['pair'],r['triple']],.33,color=col,label=f'Early probability {p}')
A.set_xticks([0,1],['Second is late','Second and third are late'])
A.set(ylabel='Probability with first early',ylim=(0,.3))
A.legend(fontsize=8)
for name,col,label in [('mixed',blue,'Three slots'),('rank2',orange,'Five slots')]:
    n=sorted(set(r['shots'] for r in steps))
    a,b,c=np.array([np.quantile([r['frobenius'] for r in steps if r['name']==name and r['shots']==k],
                                 [.1,.5,.9]) for k in n]).T
    B.loglog(n,b,'o-',color=col,label=label)
    B.fill_between(n,a,c,color=col,alpha=.12)
    print(name,b,c,np.mean([r["minimum"]<0 for r in steps if r["name"]==name]))
B.set(xlabel='Trials per setting',ylabel='Matrix error, median and 10–90% range')
B.legend(fontsize=8)
finish(fig,'third')
