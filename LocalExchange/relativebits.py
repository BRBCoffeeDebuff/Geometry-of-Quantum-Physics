"""One conserved supply, many individually unreadable markers."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.stats import binom
from math import comb,log2,pi,sqrt
rng=np.random.default_rng(69006)
tol=1e-9
p4=np.array([.9955050625]+[.0007483125]*6+[.0000005625]*9)
code4=sorted(range(16),key=lambda i:(i^(i<<2)).bit_count())
tests=[('binary',np.array([.75,.25]),[0,1]),('fair',np.array([.5,.5]),[0,1]),
       ('ascending',p4,code4),('reversed',np.r_[p4[0],p4[:0:-1]],[0]+code4[:0:-1])]
def H(p):
    p=p[p>0]
    return -p@np.log2(p)
def S(M):
    v=np.linalg.eigvalsh(M)
    return H(v[v>1e-13])
def full(p,k,n):
    d=len(p)
    a=np.array([[(-1)**((x&j).bit_count()%2) for j in k] for x in range(d)])*np.sqrt(p)
    b=np.ones((1,1))
    for i in range(n):b=np.kron(b,a)
    J=d**n
    grid=np.indices((d,)*n).reshape(n,-1)
    h=grid.sum(axis=0)
    # Explicit source amplitudes for zero word at energy n(d-1).
    state=np.zeros((J,n*(d-1)+1))
    state[0,-1]=1.
    for i in range(n):
        out=np.zeros_like(state)
        for loc,s in zip(*np.nonzero(state)):
            for j in range(d):
                assert s>=j
                out[loc*d+j,s-j]+=np.sqrt(p[j])*state[loc,s]
        state=out
    R=state@state.T
    assert abs(np.trace(R)-1)<tol
    assert np.max(abs(R-np.outer(b[0],b[0])*(h[:,None]==h[None,:])))<tol
    # Compare dual bound with the projected Walsh measurement.
    F=np.sign(b)/sqrt(J)
    E=np.outer(F[0],F[0])*(h[:,None]==h[None,:])
    P=np.trace(E@R)
    assert min(np.linalg.eigvalsh(np.diag(R.sum(axis=1))/J-R/J))>-tol
    assert abs(R.sum()/J-P)<tol
    target=np.diag(np.diag(R))
    for j in range(d):
        r=np.sign(b[j*d**(n-1):(j+1)*d**(n-1)])
        M=R*(r.T@r)/len(r)
        assert np.max(abs(M-target))<tol
    return P,S(target)-S(R)
data=[]
cases=[]
for name,p,k in tests:
    d=len(p)
    q=np.sqrt(p)/sum(np.sqrt(p))
    var=q@np.arange(d)**2-(q@np.arange(d))**2
    w=r=np.ones(1)
    for n in range(1,513):
        w=np.convolve(w,p)
        r=np.convolve(r,q)
        if n not in (1,2,3,4,5,6,8,12,16,24,32,48,64,96,128,192,256,384,512):continue
        chi=n*H(p)-H(w)
        ratio=r@r
        logprob=n*log2(np.sqrt(p).sum()**2/d)+log2(ratio)
        if name=='fair':assert abs(comb(2*n,n)/4**n-ratio)<tol
        if d**n<=256:
            u,v=full(p,k,n)
            assert abs(u-2**logprob)<tol and abs(v-chi)<tol
            cases.append(dict(code=name,n=n,direct=u,entropy=v,prob_gap=abs(u-2**logprob),
                             entropy_gap=abs(v-chi)))
        data.append(dict(code=name,n=n,inventory=n*(d-1),mean_paid=n*(p@np.arange(d)),
                bits=chi,bits_each=chi/n,clocked_bits=H(p),single_word=1/d,
                all_log2=logprob,independent_log2=-n*log2(d),ratio=ratio,
                asymptotic=1/sqrt(4*pi*n*var)))
save('relativebits-data',data)
save('relativebits-checks',cases)
# Read parity through the two-level, one-excitation interference port.
def parity(p,factor):
    R=[]
    for bit in (0,1):
        v=np.kron([sqrt(1-p),sqrt(p)],[sqrt(1-p),(-1)**bit*sqrt(p)])
        rho=np.diag(v*v)
        rho[1,2]=rho[2,1]=v[1]*v[2]*factor
        R.append(rho)
    effect=.5*np.eye(4)
    effect[1,2]=effect[2,1]=.5
    u=.5+.5*np.trace(effect@(R[0]-R[1]))
    assert abs(u-.5-p*(1-p)*factor)<tol
    return u
N=600
K=50000
u=parity(.25,1.)
cut=int(np.ceil(N*(.5+u)/2))
trials=[]
for label,r in [('common',1.),('fresh',0.),('drift',.65),('flipped',-1.)]:
    prob=parity(.25,r)
    # Generate sector and port events rather than a precomputed success.
    J=rng.binomial(N,.375,K)
    Hs=rng.binomial(J,(1+r)/2)+rng.binomial(N-J,.5)
    se=sqrt(prob*(1-prob)/(N*K))
    assert abs(Hs.mean()/N-prob)<5*se
    fail=binom.cdf(cut-1,N,prob-.01) if label=='common' else binom.sf(cut-1,N,prob+.01)
    if label in ('common','fresh'):assert fail<.001
    trials.append(dict(law=label,contrast=r,blocks=N,reps=K,cut=cut,guess=prob,
        empirical=Hs.mean()/N,se=se,adverse_error=fail if label in ('fresh','common') else '',
        identify_second_given_first=prob if label!='flipped' else 1-prob))
save('relativebits-trials',trials)
fig,(a,b)=figure('relativebits','Two or more markers can carry relations while every single word stays hidden',(10.8,3.95))
for label,color,title in [('binary',blue,'one bit'),('ascending',orange,'four bits, low energy'),('reversed',green,'four bits, high energy')]:
    z=[r for r in data if r['code']==label]
    ns=[r['n'] for r in z]
    a.semilogx(ns,[r['bits_each']/r['clocked_bits'] for r in z],color=color,label=title,marker='.',ms=4)
    b.loglog(ns,[r['ratio'] for r in z],color=color,marker='.',ms=4)
    b.loglog(ns[-6:],[r['asymptotic'] for r in z[-6:]],ls=':',lw=1.5,color=color)
a.set(xlabel='number of markers sharing one supply',ylabel='fraction of clocked information',ylim=(-.035,1.04))
a.legend(fontsize=8,loc='upper left')
b.set(xlabel='number of markers sharing one supply',ylabel='success relative to a clocked reader')
b.text(.05,.07,'Dotted lines show the large-block limit.',fontsize=8,transform=b.transAxes)
finish(fig,'relativebits')
