"""29J. An explicit writable detector and the cost of reversing its record."""
from itertools import product
from math import pi
import numpy as np
from scipy.linalg import expm
from scipy.stats import unitary_group
from common import save
from exchange import E, BETA, PAY, SOURCE, block, distribution
from null_cost import gate

SEED, TOL = 2912101, 1e-9
PAIR = np.array(list(product(range(3),repeat=2)),dtype=float)
ROWS = {"equal":(1.,1.), "right":(.2,2.2), "left":(2.2,.2), "hold":(.7,1.4)}


def entropy(p):
    a = p[p>0]
    return -a @ np.log(a)


def calculate(e,beta,r,U,R,q):
    """Joint basis index = energy-state index times memory size plus memory label."""
    n,d = len(e),len(q)
    p,a = distribution(e,beta),r@beta
    assert np.max(abs(R-U.T))<TOL
    assert np.max(abs(U.T.conj()@U-np.eye(n*d)))<TOL
    # Forward from blank. Indices x,y,b. Reverse joint probabilities y,b,x,c.
    F = p[:,None,None]*abs(U[:,::d].T.reshape(n,n,d))**2
    laws = abs(R.T.reshape(n,d,n,d))**2
    B = p[:,None,None,None]*q[None,:,None,None]*laws
    assert np.max(abs(F.sum(axis=(1,2))-p))<TOL and abs(B.sum()-1)<TOL
    ft = F.sum(axis=(0,1))
    back = B.sum(axis=(0,1,2))
    fresh = np.einsum("y,yxc->c",p,laws[:,0])
    mean = (F.sum(axis=(0,2))-p)@e
    residual = e[None,:,None,:]-e[:,None,None,:]-r
    s = residual@beta
    direct = np.sum(F*(s+np.expm1(-s)))
    err = np.sum(F[np.max(abs(residual),axis=-1)>TOL])
    forward = mean@beta-ft@a
    naive = forward+fresh@np.expm1(-a)
    w = np.divide(np.exp(a),q,where=q>0,out=np.zeros(d))
    mix = B[:,:,:,0].sum(axis=(0,2))
    score = forward+mix@w-1
    missed = np.sum((F*np.exp(-s))[:,:,q==0])
    assert abs(score+missed-direct)<TOL and direct>=-TOL
    # Independently propagate the reverse mixture as a density operator.
    rho = (R*np.kron(p,q))@R.conj().T
    assert abs(np.trace(rho[::d,::d])-back[0])<TOL
    v = mix@(w**2)-(mix@w)**2
    return dict(gap=score,direct=direct,missed=missed,naive=naive,error=err,
                d1=mean[0],d2=mean[1],label1=ft[1],fresh1=fresh[1],
                blank=back[0],peak=w.max(),variance=v,Hforward=entropy(ft),
                Hreverse=entropy(back),Hprepare=entropy(q)),F


def flag(transport,theta):
    h = np.zeros((18,18),complex)
    # Joint input |11,0>, flag-only target |11,1> or |02,1>,|20,1>.
    targets = (5,13) if transport else (9,)
    for k,j in enumerate(targets):
        h[j,8] = theta*np.exp(1j*(.4+k))/np.sqrt(len(targets))
        h[8,j] = h[j,8].conjugate()
    assert np.linalg.norm(h@np.diag(PAIR.sum(1).repeat(2))-np.diag(PAIR.sum(1).repeat(2))@h)<TOL
    return expm(-1j*h),expm(-1j*h.conj())


def binary():
    rows, failures, rates = [],[],[]
    for name,beta in ROWS.items():
        for theta in (0.,pi/6,pi/4,pi/2):
            for moves in (False, True):
                u,v = flag(moves,theta)
                p = distribution(PAIR,beta)
                value = p[4]*np.sin(theta)**2
                expected = moves*value*(np.cosh(beta[0]-beta[1])-1)
                for prior in (0.,.2,.5,.8,1.):
                    q = np.array([1-prior,prior])
                    result,F = calculate(PAIR,beta,np.zeros((2,2)),u,v,q)
                    assert abs(result["direct"]-expected)<TOL
                    assert abs(result["error"]-moves*value)<TOL
                    assert max(abs(result[k]) for k in ("d1","d2","naive"))<TOL
                    assert max(abs(result[k]-value) for k in ("label1","fresh1"))<TOL
                    assert abs(result["blank"]-(1-prior)*(1-value)-prior*(value+expected))<TOL
                    record = dict(device="transfer" if moves else "still",row=name,theta=theta,q1=prior,
                                  variation=.5*sum(abs(F.sum(axis=(0,2))-p)),**result)
                    if prior==.5:
                        rows.append(record)
                        if name=="right" and theta==pi/2:
                            rates.append(result["blank"])
                    elif name=="right" and theta==pi/2:
                        failures.append(record)
    save("memory-data",rows)
    save("memory-support",failures)
    test = gate("return",rates[0]+.001,rates[1]-.001,.01,.95,.001)
    save("memory-cost",[test])
    rng = np.random.default_rng(SEED+1)
    trials = []
    for model,p in zip(("still","transfer"),rates):
        n = test["launches"]
        count = rng.binomial(n,p,10000)
        trials.append(dict(device=model,rate=p,runs=n,batches=len(count),
                           empirical=count.mean()/n,sd=count.std(ddof=1)/n,
                           reject=np.mean(count>=test["cutoff"])))
    save("memory-trials",trials)


def counter():
    rows = []
    idx = np.arange(240)
    # Add the source tag to the pointer before contact, subtract the final tag.
    perm = np.eye(240)[(idx//5)*5+(idx%5-SOURCE[idx//5])%5]
    for split in (False,True):
        for theta in (0.,pi/6,pi/4,pi/2):
            u,v = block(split,theta)
            U,R = [perm.T@np.kron(kernel,np.eye(5))@perm for kernel in (u,v)]
            for name,beta in BETA.items():
                a = PAY@beta
                tilt = np.exp(a)/np.exp(a).sum()
                for policy,q in (("uniform",np.ones(5)/5),("tilt",tilt)):
                    result,_ = calculate(E,beta,PAY,U,R,q)
                    assert abs(result["naive"]-result["gap"])<TOL
                    if policy=="tilt":
                        assert abs(result["peak"]-sum(np.exp(a)))<TOL
                    rows.append(dict(split=int(split),theta=theta,row=name,policy=policy,**result))
    save("memory-counter",rows)


def stress():
    rng = np.random.default_rng(SEED)
    rows = []
    for k in range(150):
        d = 2+k%5
        r = rng.uniform(-.65,.65,(d,2))
        r[0] = 0
        u = unitary_group.rvs(len(PAIR)*d,random_state=rng)
        beta = rng.uniform(.05,1.8,2)
        q = np.exp(r@beta)
        for policy,dist in (("tilt",q/q.sum()),("random",rng.dirichlet(np.ones(d)))):
            result,_ = calculate(PAIR,beta,r,u,u.T,dist)
            assert result["peak"]+TOL>=q.sum()
            rows.append(dict(case=k,d=d,policy=policy,**result))
    save("memory-random",rows)


if __name__=="__main__":
    binary()
    counter()
    stress()
