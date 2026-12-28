"""29B. Controlled rotation, arbitrary destructive effects and a retained probe."""
from math import pi,sqrt,exp,ceil
import numpy as np
from scipy.stats import poisson,binom
from common import save


def clock_weights(mu,n=32):
    assert poisson.sf(n-1,mu)<1.e-16
    p=poisson.pmf(np.arange(n),mu)
    return p/p.sum()


def angle_rule(order,span=pi):
    x,p=np.polynomial.legendre.leggauss(order)
    return (x+1)*span/2,p/2


def direct(rho,effects,labels,rule,rate=1.):
    """Evolve the joint state, trace out the system, then correct and read the qubit."""
    size=len(rho)
    assert np.linalg.norm(sum(effects)-np.eye(size))<1.e-11
    assert min(np.linalg.eigvalsh(effects).ravel())>-1.e-10
    start=np.kron(np.ones((2,2))/2,rho)
    dark=np.array([1,-1])/sqrt(2)
    result=0.
    for theta,weight in zip(*rule):
        phase=np.r_[np.ones(size),np.exp(-1j*rate*theta*np.arange(size))]
        joint=(start*phase[:,None]*phase[None,:].conj()).reshape(2,size,2,size)
        probes=np.einsum("aibj,mji->mab",joint,effects,optimize=True)
        assert abs(np.trace(probes.sum(axis=0))-1)<1.e-10
        undo=np.column_stack((np.ones(len(labels)),np.exp(1j*theta*labels)))
        post=probes*undo[:,:,None]*undo[:,None,:].conj()
        result+=weight*(dark@post.sum(axis=0)@dark).real
    assert -1.e-12<=result<=1+1.e-12
    return max(0.,min(1.,result))


def instrument(p,kind):
    n=np.arange(len(p))
    if kind=="exact":
        return n,np.eye(len(p))
    if kind=="hidden":
        a=np.eye(len(p))*.5
        a[0]+=.5
        return 2*n,a
    if kind=="same_marginal":
        return n,np.outer(p,np.ones(len(p)))
    if kind=="off_by_one":
        return n+1,np.eye(len(p))
    if kind=="quarter_step":
        return n+.25*(n!=0),np.eye(len(p))
    if kind=="always_mean":
        return np.array([1.]),np.ones((1,len(p)))
    raise ValueError(kind)


def trials():
    for n in range(1,10001):
        threshold=int(binom.ppf(.99,n,.01))+1
        size=binom.sf(threshold-1,n,.01)
        power=binom.sf(threshold-1,n,.045)
        if size<=.01 and power>=.95:
            return n,threshold,size,power
    raise AssertionError


def run():
    rows=[]
    for mu in (.25,1.,2.3):
        p=clock_weights(mu)
        levels=np.arange(len(p))
        for kind in ("exact","hidden","same_marginal","off_by_one","quarter_step","always_mean"):
            y,m=instrument(p,kind)
            joint=m*p
            gap=levels[None,:]-y[:,None]
            alarm=np.sum(joint*(1-np.sinc(gap)))/2
            wrong=np.sum(joint*(abs(gap)>=.5))
            effects=np.array([np.diag(r) for r in m])
            lo=direct(np.diag(p),effects,y,angle_rule(16))
            hi=direct(np.diag(p),effects,y,angle_rule(96))
            assert abs(hi-alarm)<1.e-9
            if kind!="quarter_step":
                assert abs(2*alarm-wrong)<1.e-12
            if kind=="same_marginal":
                assert np.max(abs(m@p-p))<1.e-12
            if kind=="hidden":
                assert abs(alarm-.5*(1-exp(-mu)))<1.e-12
            rows.append(dict(mu=mu,device=kind,mismatch=wrong,readout_mean=y@(m@p),
                             alarm=hi,formula=alarm,delta16=abs(lo-alarm),delta96=abs(hi-alarm)))
    save("clock-data",rows)
    print("Max angle errors",max(r["delta16"] for r in rows),max(r["delta96"] for r in rows))
    print("Design",trials())
    # The same probability law for a classical phase tag with a probabilistic binary analyzer.
    rng=np.random.default_rng(2912026)
    samples=[]
    for nshots in (25000,100000):
        n=rng.poisson(1.,nshots)
        y=rng.poisson(1.,nshots)
        theta=rng.uniform(0.,pi,nshots)
        dark=rng.random(nshots)<np.sin(theta*(n-y)/2)**2
        p=clock_weights(1.)
        target=(1-p@p)/2
        samples.append(dict(shots=nshots,alarms=int(dark.sum()),estimated=dark.mean(),
                            expected=target,se=sqrt(target*(1-target)/nshots)))
    save("clock-sample",samples)
    controls()
    grid()


def controls():
    rows=[]
    for n in (0,1,2,10,50,100):
        for rate in (1.,1.001,1.01):
            phase,weight=angle_rule(200)
            alarm=weight@np.sin(phase*n*(rate-1)/2)**2
            assert abs(alarm-.5*(1-np.sinc(n*(rate-1))))<1.e-12
            rows.append(dict(n=n,rate=rate,observed=alarm))
    save("clock-rate",rows)
    v=np.array([1.,1.,1.])/sqrt(3)
    reflection=np.eye(3)-2*np.outer(v,v)
    eff=np.array([np.outer(w,w) for w in reflection])
    p=direct(np.outer(v,v),eff,np.arange(3),angle_rule(48))
    q=direct(np.diag(v*v),eff,np.arange(3),angle_rule(48))
    assert abs(p-2/3)<1.e-12 and abs(q-4/9)<1.e-12
    print("Coherence failure",p,q)
    # Arbitrary effects including a spectator in degenerate clock blocks.
    # Here choose the equivalent effects after fixing the spectator in its initial state.
    z=np.array([[.5,.3j],[-.3j,.5]])
    effects=np.array([z,np.eye(2)-z])
    assert abs(direct(np.diag([.2,.8]),effects,np.arange(2),angle_rule(64))-.25)<1.e-12
    theta,weight=angle_rule(96)
    # An apparatus learning the chosen angle can spoof the continuous-reading test.
    y=2*pi/theta
    assert min(y)>1 and weight@np.sin(theta*y/2)**2<1.e-12


def grid():
    rows=[]
    for count in (1,2,4,8,16):
        theta=pi*(np.arange(count)+.5)/count
        for k in range(4*count+1):
            alarm=np.mean(np.sin(theta*k/2)**2)
            rows.append(dict(settings=count,error=k,dark=alarm))
            if 0<k<2*count:
                assert abs(alarm-.5)<1.e-12
            if k==4*count:
                assert alarm<1.e-12
    save("clock-grid",rows)


if __name__=="__main__":
    run()
