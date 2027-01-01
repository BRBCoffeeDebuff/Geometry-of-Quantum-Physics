"""Moment estimates, a rare-event control, and noisy field-bracket vectors."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.special import ndtr
from scipy.integrate import quad
name="commonvector"
rng=np.random.default_rng(72015)
gains=np.array([.05,1.95])
s=.2
r=gains+s*s
def phi(x):
    return np.exp(-x*x/2)/np.sqrt(2*np.pi)
for v in r:
    for j,c in [(2,v),(4,3*v*v)]:
        value=quad(lambda x: x**j*phi(x/np.sqrt(v))/np.sqrt(v),-np.inf,np.inf)[0]
        assert abs(value-c)<1.e-10
def design(n,m,shared):
    mean=np.mean((gains-1)**2) if shared else 0.
    x=(gains-1)**2+2*r**2/n
    y=(gains-1)**2+2*r**2/m
    V=(np.mean(x*y) if shared else x.mean()*y.mean())-mean**2
    return dict(n=n,m=m,shared=int(shared),varianceA=x.mean(),varianceB=y.mean(),
                cross=mean,mean_square_difference=x.mean()+y.mean()-2*mean,
                variance_product=V)
rows=[design(n,2*n,h) for n in [1,8,32] for h in (True,False)]
save(name+'-data',rows)
def read(v,n):
    shape=(len(v),n)
    y=np.sqrt(v[:,None])*rng.normal(size=shape)+s*rng.normal(size=shape)
    return (y*y).mean(axis=1)-s*s-1.
trials=[]
for d in rows:
    n,m=d['n'],d['m']
    for N in (2000,20000):
        a=rng.choice(gains,size=N)
        b=a if d['shared'] else rng.choice(gains,size=N)
        x=read(a,n)
        y=read(b,m)
        z=x*y
        se=np.sqrt(d['variance_product']/N)
        assert abs(z.mean()-d['cross'])<=5*se+1.e-5
        assert abs(x.mean())<5*np.sqrt(d['varianceA']/N)+1.e-5
        assert abs(y.mean())<5*np.sqrt(d['varianceB']/N)+1.e-5
        risk=d['variance_product']/N/(abs(d['cross']-.40)-.05)**2
        if n==32 and N==20000:
            assert risk<.001
        trials.append(dict(n=n,m=m,N=N,shared=d['shared'],meanA=x.mean()+1.,
            meanB=y.mean()+1.,cross=z.mean(),se=se,mean_sq_diff=np.mean((x-y)**2),
            chebyshev_if_tested=risk))
save(name+'-trials',trials)
# A faithful classical distribution on pairs of positive integers,
# with product marginals also normal but nearly identical rare events at high n.
spikes=[]
for n in range(1,33):
    p=2.**(-n)
    q=p/2
    # Signal 1 + (1_{n}-p)/sqrt(p). Values are nonnegative.
    variance=1-p
    cov=(p-p*p+3*p**4-p*p)/p
    mixed=(3*p*p*q*q-p*q)/np.sqrt(p*q)
    err=2*(variance-cov)
    assert abs(err-2*(p-3*p**3))<1.e-14
    spikes.append(dict(n=n,p=p,variance=variance,same_cov=cov,
        same_mse=err,next_cov=mixed,next_mse=variance+(1-q)-2*mixed))
save(name+'-spikes',spikes)

# A noisy quadrature pointer integrates y on |y|<=R, zero otherwise.
def score(x,R):
    hi=(R-x)/s
    lo=(-R-x)/s
    return x*(ndtr(hi)-ndtr(lo))+s*(phi(lo)-phi(hi))
def local(X,R):
    e,U=np.linalg.eigh(X)
    return (U*score(e,R))@U.conj().T
for u in [-2.,0.,1.]:
    for R in [1.,2.,8.]:
        z=quad(lambda y:y*phi((y-u)/s)/s,-R,R,epsabs=1.e-12)[0]
        assert abs(z-score(u,R))<1.e-10
fields=[]
for dim in (2,6,16,32):
    a=np.diag(np.sqrt(np.arange(1,dim)),1)
    X=a+a.T
    Y=-1j*(a-a.T)
    for shared,G in [(1,gains),(0,np.ones(2))]:
        ref=np.kron(np.ones(2)/np.sqrt(2),np.eye(dim)[0])
        scale=np.kron(np.diag(G),np.eye(dim))
        target=scale@ref
        U=np.kron(np.diag(np.sqrt(G)),X)
        V=np.kron(np.diag(np.sqrt(G)),Y)
        assert np.linalg.norm((U@V-V@U)@ref/(2j)-target)<1.e-12
        assert np.linalg.norm((U@V-V@U)/(2j)-scale)>1.
        for R in [1.,2.,4.,8.,12.,20.,40.]:
            A,B=local(U,R),local(V,R)
            out=(A@B-B@A)@ref/(2j)
            fit=ref.conj()@out
            assert abs(fit.imag)<1.e-12
            err=np.linalg.norm(out-target)
            residual=np.linalg.norm(out-fit*ref)
            if R==40.:
                assert err<1.e-9 and abs(residual-(.95 if shared else 0.))<1.e-9
            assert np.linalg.norm((A@A-A@A)@ref)<1.e-12
            fields.append(dict(dim=dim,variable=shared,cut=R,mean=fit.real,
                          error=err,distance_to_scalar=residual))
save(name+'-bracket',fields)
fig,(ax,bx)=figure(name,'Why sharing a few extreme readings is not enough',(11.25,4.25))
for key,col,label in [('same_mse',blue,'Same batch index'),('next_mse',orange,'Neighboring indices')]:
    ax.semilogy([r['n'] for r in spikes],[r[key] for r in spikes],color=col,label=label)
ax.set(title='Rare-event counterexample',xlabel='Index of rare event',ylabel='Mean squared disagreement')
ax.legend(fontsize=8)
for h,col,label in [(1,blue,'Fluctuating gain'),(0,orange,'Fixed gain')]:
    t=[r for r in fields if r['dim']==32 and r['variable']==h]
    bx.semilogx([r['cut'] for r in t],[r['distance_to_scalar'] for r in t],
                color=col,marker='o',label=label)
bx.axhline(.95,color=gray,lw=.9,ls=':')
bx.set(title='Two quadratures reveal the shared vector',xlabel='Largest retained pointer magnitude',
       ylabel='Distance from the vacuum line')
bx.legend(fontsize=8)
finish(fig,name)
