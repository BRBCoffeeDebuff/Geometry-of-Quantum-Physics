"""Separation of a packet from an apparatus subspace and one conventional approach."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.optimize import minimize_scalar
from scipy.linalg import expm
from scipy.stats import binom
name="onepacket"
rng=np.random.default_rng(71005)

def bounds(h):
    A=np.exp(-2*h)
    C=np.exp(-2.5*h)
    return A,C,A*np.sqrt(1-C*C)-C*np.sqrt(1-A*A)
rows=[]
for h in [.1,.25,.5,1.,4.]:
    A,C,d=bounds(h)
    u=np.array([A,np.sqrt(1-A*A)])
    def overlap(x):
        return np.dot(u,[x,np.sqrt(1-x*x)])
    z=minimize_scalar(lambda x:-overlap(x),bounds=(0,C),method='bounded')
    best=max(-z.fun,overlap(C),overlap(0))
    assert abs(np.sqrt(1-best**2)-d)<1e-8 if h<=1 else abs(best-np.sqrt(1-d*d))<1e-13
    rows.append(dict(log_variance=h,A=A,C=C,gap=d,overlap=best))
# Atom at zero plus 2, with equal weights.
m=lambda n:2**(n-1)
assert m(3)==m(2)**2
save(name+'-data',rows)
fig,(a,b)=figure(name,"Can bounded probes approach a chosen one-particle packet?",(10.8,3.95))
h=np.linspace(0,2,401)
a.plot(h,bounds(h)[2],color=blue)
a.plot([r['log_variance'] for r in rows[:-1]],[r['gap'] for r in rows[:-1]],'o',color=orange)
a.set(xlabel="Log variance of squared scale",ylabel="Lower bound on norm distance",title="Indeterminate lognormal models")
rows=[]
tlist=np.array([.8,.4,.2,.1])
for n,col in [(2,gray),(5,orange),(24,blue)]:
    X=np.diag(np.sqrt(np.arange(1,n)),1)
    X=X+X.T
    v=np.eye(n)[0]
    vals=[]
    for t in tlist:
        U=expm(1j*t*X)
        diff=(U-U.conj().T)@v/(2j*t)
        err=np.linalg.norm(diff-X@v)
        exact=np.sqrt(1-2*np.exp(-t*t/2)-np.expm1(-2*t*t)/(2*t*t))
        if n==24:
            assert abs(err/exact-1)<1e-8
        if n==2:
            assert abs(err/exact-1)>.01
        vals.append(err)
        rows.append(dict(levels=n,t=t,error=err,analytic=exact,dark=np.linalg.norm(diff)**2*t*t))
    b.loglog(tlist,vals,'o-',label=str(n)+' levels',color=col)
b.set(xlabel="Dimensionless pulse area",ylabel="Packet norm error",title="A fixed-scale oscillator can converge")
b.legend()
save(name+'-pulse',rows)
rows=[]
t=.4
for coherent in [True,False]:
    p=-np.expm1(-2*t*t)/2 if coherent else .5
    worst=p+(.03 if coherent else -.03)
    risk=binom.sf(299,1000,worst) if coherent else binom.cdf(299,1000,worst)
    assert risk<.001
    for n in [20000,200000]:
        phase=t*rng.normal(size=n)
        if not coherent:
            phase+=rng.uniform(0,np.pi,n)
        hits=np.mean(rng.random(n)<np.sin(phase)**2)
        se=np.sqrt(p*(1-p)/n)
        assert abs(hits-p)<5*se
        rows.append(dict(coherent=coherent,n=n,hits=hits,prob=p,se=se,worst=worst,risk=risk))
save(name+'-trials',rows)
finish(fig,name)
