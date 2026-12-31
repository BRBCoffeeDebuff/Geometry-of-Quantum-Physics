"""29T. Error-free time labels, interference, and a geometric waiting law."""
from math import pi,sqrt
import numpy as np
from scipy.linalg import expm
from scipy.stats import unitary_group
from common import save
from null_cost import gate

NS=(2,3,4,5,8,16,32,64)
TOL=1.e-9
SEED=2912201


def kernel(n,t):
    j=np.arange(n)
    return np.exp(-t*np.sin(pi*(j[:,None]-j)/n)**2)


def walk(n,t):
    shift=np.roll(np.eye(n),1,axis=0)
    G=(shift+shift.T-2*np.eye(n))/4
    return expm(t*G)[:,0]


def rates(n):
    return np.sin(pi*np.arange(1,n//2+1)/n)**2


def absorption(n,t):
    G=np.diag(-np.r_[rates(n),0.])+np.diag(rates(n),1)
    return expm(t*G)[0,-1]


def fraction(n,t):
    G=kernel(n,t)
    ev=np.linalg.eigvalsh(G)[0]
    return max(0.,ev)


def survey():
    rows=[]
    means=[]
    for n in NS:
        r=rates(n)
        mu=(1/r).sum()
        assert abs(mu-(n*n+(2 if n%2==0 else -1))/6)<TOL
        means.append(dict(n=n,stages=len(r),mean=mu,variance=(1/r**2).sum(),mean_fixed_neighbor=mu*r[0]))
        for t in sorted(set([0.,.01,.5,1.,2.,4.,8.,mu/2,mu,2*mu,5*mu,10*mu])):
            p=walk(n,t)
            f=fraction(n,t)
            y=absorption(n,t)
            assert abs(y-f)<TOL and abs(n*p[n//2]-f)<TOL
            assert np.min(p)>=-TOL and abs(p.sum()-1)<TOL
            assert np.max(np.diff(p[:n//2+1]))<TOL
            rows.append(dict(n=n,duration=t,neighbor=kernel(n,t)[0,1],gram=f,opposite=p[n//2],
                             waiting_cdf=y,unresolved=1-y,phase_only=0.))
    save("when-data",rows)
    save("when-means",means)


def factor(G):
    # Pure-state columns, preserving the exact support up to roundoff.
    val,vec=np.linalg.eigh(G)
    assert val.min()>-TOL
    take=val>2.e-13
    return np.sqrt(val[take])[:,None]*vec[:,take].conj().T


def sequential(n,times,kind):
    # Compressed undecided states are subnormalized. Fresh probes are independent.
    R=np.ones((1,n))
    prior=0.
    success=np.zeros((n,n))
    fail=1.
    rows=[]
    for t in times:
        H=kernel(n,t-prior)
        Hstates=factor(H)
        before=np.stack([np.kron(R[:,i],Hstates[:,i]) for i in range(n)],axis=1)
        G=before.conj().T@before
        # Find the greatest new extraction directly on the actual memory states.
        prob=max(0.,np.linalg.eigvalsh(G)[0])
        undecided=factor(G-prob*np.eye(n))
        after=np.vstack((sqrt(prob)*np.eye(n),undecided))
        # Polar matching from input span to output span, with a possible enlargement.
        U,_,V=np.linalg.svd(after@before.conj().T,full_matrices=False)
        mapped=(U@V)@before
        err=np.max(abs(mapped-after))
        assert np.max(abs(mapped.conj().T@mapped-G))<TOL
        assert err<1.e-6
        success+=abs(mapped[:n])**2
        R=mapped[n:]
        p=absorption(n,t)
        assert np.max(abs(success-p*np.eye(n)))<TOL
        assert np.max(abs(R.conj().T@R+success-kernel(n,t)))<TOL
        fail*=1-fraction(n,t-prior)
        assert 1-fail<=p+TOL
        rows.append(dict(n=n,schedule=kind,time=t,coherent=np.trace(success)/n,added=prob,
                         reset=1-fail,target=p,memory_rows=len(R),amplitude_residual=err))
        prior=t
    return rows


def online():
    rows=[]
    for n in (2,3,4,5,8):
        rows+=sequential(n,[.75,1.8,3.,4.,7.,10.],"irregular")
        rows+=sequential(n,np.arange(1.,9.),"regular")
    save("when-sequential",rows)
    ref=[]
    for n in (2,3,4,5,8,16,32):
        mu=sum(1/rates(n))
        for divisions in (1,2,4,8,16,32,64,128):
            dt=mu/divisions
            f=absorption(n,dt)
            reset=-np.expm1(divisions*np.log1p(-f))
            ref.append(dict(n=n,checks=divisions,deadline=mu,step=dt,keep=absorption(n,mu),
                            reset=reset,mean_lower=mu,mean_grid_upper=mu+dt))
    save("when-reset",ref)


def simulate():
    rng=np.random.default_rng(SEED)
    rows=[]
    for n in NS:
        r=rates(n)
        mu=(1/r).sum()
        N=100000
        samples=sum(rng.exponential(1/v,N) for v in r)
        at=np.mean(samples<=mu)
        rows.append(dict(n=n,trials=N,mean=samples.mean(),mean_se=samples.std(ddof=1)/sqrt(N),
                         mean_target=mu,by_mean=at,rate_se=sqrt(at*(1-at)/N),target=absorption(n,mu)))
    save("when-sampling",rows)


def robust(n,g,e):
    return max(0.,sqrt(g)-sqrt((n-1)*e))**2/n


def readout():
    n=8
    k=n//2
    t=4.
    G=kernel(n,t)
    alpha=np.exp(2j*pi*np.arange(n)*k/n)
    f=alpha/sqrt(n)
    # Signal propagation on random input phases, including the correct inverse setting.
    rng=np.random.default_rng(SEED+1)
    probs=[]
    for _ in range(100):
        z=1j**rng.integers(4,size=n)
        psi=z/sqrt(n)
        r=G*np.outer(psi,psi.conj())
        probs.append(((f*z).conj()@r@(f*z)).real)
    y=np.mean(probs)
    assert max(abs(np.array(probs)-fraction(n,t)/n))<TOL
    g,e=.4,.001
    # Trace-preserving instrument achieving the lower bound at this operating point.
    J=np.empty((n,n),complex)
    for i in range(n):
        J[i]=-alpha*sqrt(e/(n-1))
        J[i,i]=alpha[i]*sqrt(g)
    K=np.vstack((J,np.full((1,n),sqrt(1-g-e))))
    assert max(abs(np.sum(abs(K)**2,axis=0)-1))<TOL
    sat=np.sum(abs((K/sqrt(n))@f.conj())**2)
    assert abs(sat-robust(n,g,e))<TOL
    # Escape by supplying the phases. A fresh uniform coherent state can avoid the dark mode.
    spoof=abs(np.vdot(f,np.ones(n)/sqrt(n)))**2
    models={"clock":y,"sharp_null":sat,"record_all":1/n,"phase_leak":spoof,
            "misses_10pct":.90*y+.10/n,"no_wait":0.}
    bias=.001
    test=gate("eight_times",sat-bias,y+bias,.01,.95,bias)
    assert test["sense"]=="at_most"
    save("when-cost",[test])
    rows=[]
    for name,p in models.items():
        hits=rng.binomial(test["launches"],p,20000)
        rows.append(dict(model=name,monitored=p,batches=len(hits),
                         mean=hits.mean()/test["launches"],reject=np.mean(hits<=test["cutoff"])))
    save("when-trials",rows)

def channels():
    # General report channels, rerouting and a vacuum dimension.
    rng=np.random.default_rng(SEED+2)
    rows=[]
    for n in (2,3,4,5,8):
        f=np.exp(2j*pi*np.arange(n)*(n//2)/n)
        for trial in range(15):
            # Start with a mostly correct register, then mix all its outgoing directions.
            v=np.zeros(((n+1)**2,n),complex)
            v[np.arange(n)*(n+2),np.arange(n)]=1
            v+=.0005*2**trial*unitary_group.rvs(len(v),random_state=rng)[:,:n]
            v=np.linalg.qr(v,mode="reduced")[0].reshape(n+1,n+1,n)
            J=np.sum(abs(v)**2,axis=1)
            g=np.trace(J[:n])/n
            e=J[:n].sum()/n-g
            e=max(0.,e)
            direct=0.
            allphases=np.indices((4,)*(n-1)).reshape(n-1,-1)
            z=1j**np.vstack((np.zeros(4**(n-1)),allphases))
            # One phase held at zero is just a global reference.
            wave=np.einsum("abi,ix->abx",v,z)/sqrt(n)
            amp=np.einsum("abx,bx->ax",wave[:,:n],(f[:,None]*z).conj())/sqrt(n)
            direct=np.mean(np.sum(abs(amp)**2,axis=0)+np.sum(abs(wave[:,n])**2,axis=0)/n)
            diag=np.diagonal(v[:,:n],axis1=1,axis2=2)
            formula=(np.sum(abs(diag@f.conj())**2)+n-np.sum(abs(diag)**2))/n**2
            assert abs(direct-formula)<TOL and direct>=robust(n,g,e)-TOL
            rows.append(dict(n=n,trial=trial,correct=g,wrong=e,miss=1-g-e,prob=direct,
                             average=formula,lower=robust(n,g,e),phase_cases=z.shape[1]))
    save("when-channels",rows)


if __name__=="__main__":
    survey()
    online()
    simulate()
    readout()
    channels()
