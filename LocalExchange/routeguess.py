"""The score from commuting signs versus a complete route-word readout."""
from common import np,save,figure,finish,blue,orange,green,gray
from math import comb,sqrt,log,exp
from scipy.optimize import brentq
from functools import lru_cache
rng=np.random.default_rng(69002)
eps=1e-9
cap=.0015
def flips(m):
    return np.array([sum(1<<(i-2) for i in (j,j+2) if 2<=i<m+2) for j in range(m+2)])
@lru_cache(None)
def spectrum(m):
    def line(k):return np.array([comb(k+1,i)/(2**k) if i%2==0 else 0. for i in range(k+2)])
    p=np.convolve(line(m//2),line((m+1)//2))
    return np.arange(len(p))/(m+2),p
def values(m,s):
    x,w=spectrum(m)
    h=s/(s+x)  # scale before squaring to keep small endpoints finite
    A=w@h
    B=w@(h*h)
    return (w*x)@(h*h)/B,A*A/B,A/s
def solve(m,e):
    x,w=spectrum(m)
    if e<=0:return 2.**(-m),0.,np.inf
    if e>=x@w-1e-14:return 1.,np.inf,0.
    l=brentq(lambda u:values(m,np.exp(u))[0]-e,-m-40,40,xtol=1e-13)
    s=np.exp(l)
    err,p,A=values(m,s)
    assert abs(err-e)<eps
    return p,s,A
def independent(m,e):
    delta=flips(m)
    def err(r):return np.mean([(1-r**int(x).bit_count())/2 for x in delta])
    r=brentq(lambda u:err(u)-e,0,1)
    return ((1+sqrt(max(0.,1-r*r)))/2)**m
def matrices(m):
    n=2**(m+4)
    t=np.arange(n)
    H=.5*np.eye(n)
    for j in range(m+2):
        H[t,t^(5<<j)]-=(1-2*((t>>(j+1))&1))/(2*(m+2))
    loc=(t>>2)%(2**m)
    return H,loc
def physical(m,e):
    p,s,A=solve(m,e)
    f=flips(m)
    d=2**m
    # No spectral multiplicities used here. Invert a real matrix of flips.
    L=np.eye(d)/2
    for g in f:L[np.arange(d),np.arange(d)^g]-=1/(2*len(f))
    v=np.linalg.solve(L+s*np.eye(d),np.eye(d)[:,0])
    v/=np.linalg.norm(v)
    assert min(v)>0 and abs(v[0]**2-p)<eps
    C,loc=matrices(m)
    # Test full unconstrained support bound on all visible qubits.
    raw=np.linalg.eigvalsh(np.diag((loc==0).astype(float))-A*C)[-1]
    assert abs(raw-s*A)<eps
    val,F=np.linalg.eigh(C)
    omega=F[:,val<1e-8]@F[:,val<1e-8].T/4
    assert np.max(abs(np.diag(omega)-1/len(omega)))<eps
    # Apply the diagonal writing isometry, including every route and meter label.
    tag=v[loc[:,None]^np.arange(d)[None,:]]
    rho=omega*(tag@tag.T)
    obs=np.sum(C*rho)
    match=np.sum(np.diag(omega)*tag[np.arange(len(loc)),loc]**2)
    assert abs(obs-e)<eps and abs(match-p)<eps
    return dict(m=m,epsilon=e,exact=p,meter=match,negative=obs,
               maxeig=raw,support=s*A,margin=abs(raw-s*A))
data=[]
for m in (1,2,3,4,5,6,8,10,16,24,32,48,64,100,200,400):
    for e in (0.,cap,.01,.06,.2):
        p,s,A=solve(m,e)
        naive=min(1,2.**(-m)+sqrt((m+2)*e))
        full=np.mean(flips(m)!=0)/2 if m<60 else .5
        # The independent meter has four end flips and m-2 double flips for m>=2.
        if m<60:ind=independent(m,e)
        else:
            r=brentq(lambda t:(4*(1-t)+(m-2)*(1-t*t))/(2*(m+2))-e,0,1)
            ind=((1+sqrt(max(0.,1-r*r)))/2)**m
        mix=(e/full)+(1-e/full)*2.**(-m)
        assert max(mix,ind)<=p+eps and p<=naive+eps
        data.append(dict(m=m,epsilon=e,exact=p,random=2.**(-m),old=naive,rare=mix,
                        independent=ind,shift=s,slope=A if e>0 else ''))
save('routeguess-data',data)
cases=[physical(m,e) for m in range(1,6) for e in (cap,.02,.14)]
save('routeguess-checks',cases)
controls=[]
for m in (2,3,4):
    C,x=matrices(m)
    gap=[]
    for _ in range(40):
        # Random mixed state of the visible block and a remote register.
        F=rng.normal(size=(len(C),2**m,3))+1j*rng.normal(size=(len(C),2**m,3))
        F/=np.linalg.norm(F)
        U=np.linalg.qr(rng.normal(size=(2**m,2**m))+1j*rng.normal(size=(2**m,2**m)))[0]
        F=np.einsum('ij,ajk->aik',U,F)
        p=np.linalg.norm(F[np.arange(len(x)),x])**2
        z=F.reshape(len(x),-1)
        err=np.vdot(z,C@z).real
        P,s,A=solve(m,cap)
        slack=A*(err+s)-p
        assert slack>=-eps
        gap.append(slack)
    controls.append(dict(m=m,count=len(gap),min_tangent_slack=min(gap)))
save('routeguess-random',controls)
grid=[]
p,s,A=solve(4,cap)
for n in (30,120,480,1920):
    vals=[(cap+a)*values(4,a)[2] for a in np.exp(np.linspace(-12,3,n+1))]
    best=min(vals)
    assert best>=p-eps
    grid.append(dict(intervals=n,upper=best,excess=best-p))
save('routeguess-grid',grid)
# The same test as 69A. A reader informed of the basis violates the premise.
N=18000
L=30000
trials=[]
for name,q,u in [('zero',0.,1/16),('optimum',cap,p),('sparse',cap,2*cap+(1-2*cap)/16),
          ('independent',cap,independent(4,cap)),('basis disclosed',0.,1.)]:
    f=rng.binomial(N,q,L)
    g=rng.binomial(N,u,L)/N
    se=sqrt(u*(1-u)/(N*L))
    assert abs(g.mean()-u)<5*se+eps
    trials.append(dict(case=name,N=N,batches=L,expected=u,mean=g.mean(),se=se,
                   sign_error=q,calibrated=(f<=8).sum()))
save('routeguess-trials',trials)
fig,(a,b)=figure('routeguess','How well can an outside reader guess the entire middle?',(10.3,3.85))
mesh=np.linspace(0,.02,151)
a.plot(100*mesh,[100*solve(4,v)[0] for v in mesh],color=blue,label='exact ceiling')
a.plot(100*mesh,100*(1/16+np.sqrt(6*mesh)),color=gray,ls='--',label='projection bound')
a.scatter(100*cap,100*p,color=orange,zorder=4)
a.set(xlim=(0,2),xlabel='negative triples (%)',ylabel='all four routes right (%)',ylim=(0,44))
a.legend(fontsize=8,loc='upper left')
rows=[v for v in data if v['epsilon']==.01]
for key,c,label in [('exact',blue,'best joint record'),('rare',orange,'rare full write'),('independent',green,'independent markers')]:
    b.semilogy([v['m'] for v in rows if 2<=v['m']<=32],[v[key] for v in rows if 2<=v['m']<=32],color=c,label=label,marker='o',ms=3)
b.set(xlabel='interior route count at 1% negative triples',ylabel='probability of full success',ylim=(1e-8,.78))
b.legend(fontsize=8,loc='lower left')
finish(fig,'routeguess')
