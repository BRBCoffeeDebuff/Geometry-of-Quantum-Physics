"""29Z. The same returned channel with different access to arrival information."""
from math import sqrt
import numpy as np
from scipy.stats import unitary_group
from common import save
from translate import device,X,HAD
from null_cost import gate

SEED=2912801
TOL=1.e-9
Z=np.diag([1.,-1.])
MAXD=5*sqrt(5)/18


def apparatus(N,deg,rng):
    energy=np.repeat(np.arange(N+1),deg)
    sums=(np.arange(2)[:,None]+energy).ravel()
    U=np.zeros((len(sums),len(sums)),complex)
    for j in range(N+2):
        ids=np.flatnonzero(sums==j)
        U[np.ix_(ids,ids)]=unitary_group.rvs(len(ids),random_state=rng)
    return U


def assess(U,rho,N,deg=2):
    # Full density matrices. The observer has the apparatus only, never the returned wave.
    size=deg*(N+1)
    idx=np.repeat(np.arange(N+1),deg)
    joint=(np.arange(2)[:,None]+idx).ravel()
    assert np.max(abs(U*(joint[:,None]-joint[None,:])))<TOL
    assert np.max(abs(U.conj().T@U-np.eye(2*size)))<TOL
    def outputs(w):
        state=U@np.kron(w,rho)@U.conj().T
        state=state.reshape(2,size,2,size)
        return np.trace(state,axis1=1,axis2=3),np.trace(state,axis1=0,axis2=2),state
    chan=0.
    for E in np.eye(4).reshape(4,2,2):
        target=(25*E+10*X@E@X+Z@E@Z)/36
        chan=max(chan,np.max(abs(outputs(E)[0]-target)))
    p=[]
    for j in (0,1):
        state=outputs(np.diag(np.eye(2)[j]))[2]
        p.append(np.diagonal(state.reshape(2*size,2*size)).real.reshape(2,N+1,deg).sum(axis=-1))
    A,B=p[0]
    C,D=p[1]
    f=(B.sum()+C.sum())/2
    visibility=np.sum(np.sqrt(A*D)+np.sqrt(B*C))
    bound=np.sum(np.sqrt(A*C)+np.sqrt(D*B))
    e=0.
    states=[]
    for sign in (0,1):
        wave,bath,_=outputs(np.outer(HAD[sign],HAD[sign]))
        e+=.5*(HAD[1-sign]@wave@HAD[1-sign]).real
        states.append(bath)
    def distance(pair):
        return np.abs(np.linalg.eigvalsh(pair[0]-pair[1])).sum()/2
    def kernel_weight(pair):
        # Maximal individual success if only one sign can ever be reported.
        tests=[]
        for j in (0,1):
            lam,V=np.linalg.eigh(pair[1-j])
            P=V[:,lam<1.e-11]
            tests.append(np.trace(P.conj().T@pair[j]@P).real)
        return max(tests)
    diagonal=[s*(idx[:,None]==idx[None,:]) for s in states]
    tv=distance(diagonal)
    # Maximal posterior among nonempty effects. Restrict to the support
    # instead of artificially regularizing exactly empty outcome spaces.
    lam,M=np.linalg.eigh(diagonal[0]+diagonal[1])
    Y=M[:,lam>1.e-11]/np.sqrt(lam[lam>1.e-11])
    posterior=max(np.linalg.eigvalsh(Y.conj().T@s@Y).max() for s in diagonal)
    # A measurement comparing change and stay inside each energy eigenspace.
    observable=np.zeros((deg,deg))
    if deg>=2:
        observable[:2,:2]=X
    fixed=np.trace(np.kron(np.eye(N+1),observable)@(states[0]-states[1])).real/2
    w=np.diag(rho).real.reshape(N+1,deg).sum(axis=1)
    adjacent=np.sqrt(w[1:]*w[:-1]).sum()
    S=.8*(1-e)+.2*f
    G=.5*(1+tv)
    assert max(tv-bound,bound-adjacent,abs(fixed)-tv,1-2*e-visibility)<TOL
    if N==2:
        assert S<=5/6-w[1]/30+TOL
        assert .9*S+.1*G<=cap()+TOL
    return dict(error=e,f=f,S=S,channel_error=chan,guess=G,
                confidence=posterior,fixed_guess=.5*(1+fixed),unrestricted=.5*(1+distance(states)),
                flux_tv=bound,adjacent=adjacent,empty_kernel_test=kernel_weight(diagonal),
                free_kernel_test=kernel_weight(states),total=.9*S+.1*G)


def example(N,t=1.,z=0.,coherent=True):
    # Width two with middle weight z, or width three with shifted fraction 1-t.
    if N==2:
        w=np.array([.5*(1-z),z,.5*(1-z)])
        u=np.array([0.,0.,5/9])
    else:
        w=np.array([t,1-t,t,1-t])*.5
        u=np.array([0.,0.,5/9,5/9])
    U=device(u,u[::-1])
    amp=np.sqrt(w)
    rho=np.outer(amp,amp)
    if not coherent:
        # Preserve all two-gap coherences but remove coherences joining parities.
        rho*=np.equal.outer(np.arange(N+1)%2,np.arange(N+1)%2)
    return assess(U,np.kron(rho,np.diag([1.,0.])),N)


def families():
    rows=[]
    for N in (2,3):
        for t in ([1.] if N==2 else [*np.linspace(0.,1.,21),.17,.83]):
            for coherent in (True,False):
                r=example(N,t,coherent=coherent)
                pred=.5+MAXD*sqrt(t*(1-t))*coherent
                assert max(abs(r["S"]-5/6),abs(r["guess"]-pred),r["channel_error"],
                           abs(r["fixed_guess"]-pred),r["empty_kernel_test"])<TOL
                expected=.5+2.5/sqrt(26) if coherent and 0<t<1 else .5
                assert abs(expected-r["confidence"])<TOL
                if coherent:
                    assert abs(r["unrestricted"]-.5-sqrt(250)/36)<TOL
                rows.append(dict(N=N,t=t,coherent=int(coherent),prediction=pred,**r))
    return rows


def near():
    for z in (0.,1.e-8,1.e-6,1.e-4,.001,.003,.01,.03,.05,.1,.2,.4,.5,.9,1.):
        r=example(2,z=z)
        delta=max(0,5/6-r["S"])
        assert abs(delta-z/30)<TOL
        guess=.5+sqrt(5*z*(1-z)/18)
        assert abs(guess-r["guess"])<TOL
        if 0.<z<1.:
            assert abs(r["confidence"]-1)<TOL
        yield dict(z=z,perfect_rate=2*min(z,(1-z)*5/18),deficit=delta,prediction=guess,limit=.5+sqrt(15*delta*(1-30*delta)) if delta<=1/60 else .5+sqrt(.125),
                   **r)


def arbitrary():
    rng=np.random.default_rng(SEED)
    for N in (1,2,3,4,5,8):
        for d in (1,2,3):
            for mode in ("pure","mixed"):
                for trial in range(8):
                    shape=((N+1)*d,1 if mode=="pure" else 3)
                    V=rng.normal(size=shape)+1j*rng.normal(size=shape)
                    sigma=V@V.conj().T
                    r=assess(apparatus(N,d,rng),sigma/np.trace(sigma),N,d)
                    yield dict(N=N,degeneracy=d,mode=mode,trial=trial,**r)


def cap():
    return .8+(.0059**.5-.03)/2


def costs():
    design=.8+sqrt(5)/72
    plan=gate("wave_and_guess",cap()+.001,design-.001,.01,.95,.001)
    rng=np.random.default_rng(SEED+1)
    for name,p in (("cap",cap()+.001),("design",design-.001)):
        y=rng.binomial(plan["launches"],p,50000)
        yield dict(**plan,case=name,rate=p,replications=len(y),rejected=np.mean(y>=plan["cutoff"]))


if __name__=="__main__":
    save("reader-data",families())
    save("reader-near",list(near()))
    save("reader-random",list(arbitrary()))
    save("reader-cost",list(costs()))
