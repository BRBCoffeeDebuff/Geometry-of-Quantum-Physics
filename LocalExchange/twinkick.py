"""Compare two independent charge rotations without a fixed frequency standard."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.stats import binom
from scipy.integrate import quad
pi=np.pi
tol=1e-9
rng=np.random.default_rng(69014)
def direct(x,J,t,u=None):
    # One copy in each arm of the controlled operation. Recombine the control.
    U=np.diag(np.exp(2j*pi*t*x))
    V=np.diag(np.exp(2j*pi*(t if u is None else u)*x))
    Psi=np.sqrt(J)
    dark=(U@Psi-Psi@V.T)/2
    bright=(U@Psi+Psi@V.T)/2
    a=np.linalg.norm(dark)**2
    assert abs(a+np.linalg.norm(bright)**2-1)<tol
    return a

def avg(x,J):
    return .5*np.sum(J*(1-np.sinc(2*np.subtract.outer(x,x))))
lam=.5*(1-1/(2*pi))
rows=[]
for name,x,p in [('fixed',[7],[1]),('two values',[0,1.25],[.8,.2]),
        ('tiny jitter',[3,3.02],[.5,.5]),('folded',[0,16],[.8,.2]),
        ('three values',[0,.51,1.02],[.2,.6,.2]),('rare large',[0,75.2],[.999,.001])]:
    x,p=np.array(x),np.array(p)
    J=np.outer(p,p)
    a=avg(x,J)
    q=max(p[(x>=z)&(x<=z+1)].sum() for z in x)
    assert a+tol>=lam*(1-q)
    k=quad(lambda t:direct(x,J,t),0.,1.,epsabs=1e-12,epsrel=1e-12,limit=600)[0]
    assert abs(k-a)<tol
    grid=[np.mean([direct(x,J,t) for t in np.arange(m)/m]) for m in (8,16,64,512)]
    rows.append(dict(case=name,concentration=q,dark=a,guarantee=max(0,1-a/lam),
                        quadrature=k,grid8=grid[0],grid16=grid[1],grid64=grid[2],grid512=grid[3]))
save('twinkick-data',rows)
checks=[]
for n in [2,3,5,10]:
    errors=[]
    for _ in range(250):
        x=rng.normal(size=n)*rng.uniform(0,30)
        p=rng.dirichlet(.3*np.ones(n))
        t=rng.uniform()
        J=np.outer(p,p)
        err=abs(direct(x,J,t)-.5*(1-abs(p@np.exp(2j*pi*t*x))**2))
        q=max(p[(x>=z)&(x<=z+1)].sum() for z in x)
        b=avg(x,J)-lam*(1-q)
        shift=abs(direct(x+123,J,t)-direct(x,J,t))
        assert err<tol and shift<tol and b>=-tol
        errors.append([err,shift,b])
    z=np.array(errors)
    checks.append(dict(levels=n,N=len(z),max_error=max(z[:,0]),max_shift=max(z[:,1]),smallest_slack=min(z[:,2])))
save('twinkick-checks',checks)
# One equal binary law. Correlation and a mismatch of the two kicks.
controls=[]
for shared in (0.,.25,.5,.75,1.):
    J=shared*np.eye(2)/2+(1-shared)*np.ones((2,2))/4
    for shift in [0.,10.,100.,1000.]:
        x=np.array([0.,2.])+shift
        r=avg(x,J)
        assert abs(r-.25*(1-shared))<tol
        theta=1/2000
        m=quad(lambda t:direct(x,J,t,t+theta),0.,1.,epsabs=1e-12)[0]
        controls.append(dict(shared=shared,offset=shift,dark=r,mismatch=theta,unequal_dark=m))
save('twinkick-controls',controls)
# Bounded random continuous strengths, frequency known only to be outside
# two specified windows. Check all-minus outcomes by coherent ancilla tensor.
filters=[]
for x in (0.,.1,.5,.6,1.51,1.8,2.,3.,8.,32.):
    G=np.array([x,x-2])
    dark=.5*(1-np.sinc(2*G))
    gx,gw=np.polynomial.legendre.leggauss(128)
    v=np.abs(1-np.exp(2j*pi*np.outer((gx+1)/2,G)))**2/4
    v=np.outer(*v.T)
    sim=gw@v@gw/4
    assert abs(sim-dark.prod())<tol
    far=bool((abs(G)>.5).all())
    if far: assert sim>lam**2-tol
    filters.append(dict(x=x,outside=int(far),both_dark=sim,limit=lam**2 if far else 0))
save('twinkick-filters',filters)
trials=[]
for name,r in [('null',.2*lam-.005),('near ideal',.010)]:
    n=400
    K=50000
    risk=binom.cdf(13,n,r) if name=='null' else binom.sf(13,n,r)
    assert risk<.001
    z=rng.binomial(n,r,K)
    se=np.sqrt(r*(1-r)/(n*K))
    assert abs(z.mean()/n-r)<5*se
    trials.append(dict(case=name,N=n,cut=13,error=r,risk=risk,batches=K,simulated=z.mean()/n,se=se,
                      pass_fraction=(z<=13).mean()))
save('twinkick-trials',trials)
fig,(a,b)=figure('twinkick','One comparison of two independently prepared copies',(10.3,3.8))
x=np.linspace(0,35,1401)
a.plot(x,.16*(1-np.cos(2*pi*np.outer(x,np.arange(16)/16)).mean(1)),color=orange,label='16 fixed choices')
a.plot(x,.16*(1-np.sinc(2*x)),color=blue,label='continuous choices')
a.set(xlabel='separation in units of the test width',ylabel='dark probability at 80/20',ylim=(-.004,.265))
a.legend(fontsize=8,loc='upper right')
x=np.linspace(0,1,200)
b.plot(x,.25*(1-x),color=green)
b.scatter([v["shared"] for v in controls[::4]],[v["dark"] for v in controls[::4]],c=green)
b.set(xlabel='fraction of pairs sharing the same draw',ylabel='dark probability at 50/50',ylim=(-.004,.265))
b.text(.49,.195,'Same marginal law\nfor every pair source',fontsize=9)
finish(fig,'twinkick')
