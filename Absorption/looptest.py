"""A virtual loop of experimental settings. Each block starts from a fresh input."""
from itertools import product
from math import exp, log, sqrt
import numpy as np
from scipy.optimize import linprog
from common import save

BITS = np.array(list(product((0,1),repeat=2)))
HIDDEN = np.array(list(product((0.,.4,.8),repeat=4)))
SEED = 3002101


def corners(m):
    t = np.arange(m)/m
    u,v = np.zeros(m),np.ones(m)
    return np.vstack([np.column_stack(x) for x in [(t,u),(v,t),(1-t,v),(u,1-t)]])


def forward(x,y,a):
    return np.array([x,a*x+(1-a)*y])


def instrument(x,y,a):
    # Independent two-level preparations followed by a classical mixture
    # of an identity channel and copy of the first computational basis state.
    psi = np.kron(np.sqrt([1-x,x]),np.sqrt([1-y,y]))
    rho = np.outer(psi,psi)
    copy = np.zeros((4,4))
    for k,(i,j) in enumerate(BITS):
        K = np.zeros((4,4))
        K[3*i,k] = 1
        copy += K@rho@K.T
    out = (1-a)*rho+a*copy
    assert abs(np.trace(out)-1)<1e-10
    return np.diag(out)


def lattice(m,a):
    V = np.array(list(product(np.arange(m+1)/m,repeat=2)))
    Y = np.array([forward(x,y,a) for x,y in V])
    diff = V[:,None,:]-V[None,:,:]
    dots = np.sum(diff*(Y[:,None,:]-Y[None,:,:]),axis=2)
    assert dots.min()>-1e-9
    return V,Y


def feasible(V,Y):
    # Necessary supporting-plane inequalities for a scalar value at every vertex.
    n = len(V)
    A,rhs = [],[]
    for i,j in product(range(n),repeat=2):
        if i==j:
            continue
        v = np.zeros(n)
        v[i],v[j] = 1.,-1.
        A.append(v)
        rhs.append(-Y[i]@(V[j]-V[i]))
    r = linprog(np.zeros(n),A_ub=A,b_ub=rhs,bounds=(None,None))
    assert r.status in (0,2)
    return r.success


def hidden(t):
    # Find the complete active set including ties for each fixed random world.
    values = t@BITS.T-HIDDEN
    tied = values>=values.max(axis=1,keepdims=True)-1e-11
    return values.max(axis=1),tied


def shortcuts(S):
    # Change the hidden law with settings to force a desired pair. Deliberate bypass.
    for k,b in enumerate(BITS):
        z = np.full(4,4.)
        z[k] = 0.
        assert np.all(np.argmax(S@BITS.T-z,axis=1)==k)


def comparison(m,a):
    S = corners(m)
    increments = np.roll(S,-1,axis=0)-S
    H = [hidden(t) for t in S]
    paths = np.zeros(len(HIDDEN))
    worst = paths.copy()
    values,raw,readout = [],[],[]
    for k,((x,y),dt) in enumerate(zip(S,increments)):
        f,tied = H[k]
        g = H[(k+1)%len(H)][0]
        binary = BITS@dt
        # Any tie handling, including a different favorable choice on every edge.
        favorable = np.where(tied,binary,-np.inf).max(axis=1)
        assert max(favorable-g+f)<1e-9
        worst += favorable
        # A deterministic first minimizer to check finite mesh convergence.
        paths += binary[tied.argmax(axis=1)]
        prob = instrument(x,y,a)
        classical = np.array([(x if i else 1-x)*(a*(i==j)+(1-a)*(y if j else 1-y))
                              for i,j in BITS])
        assert max(abs(prob-classical))<1e-9
        assert max(abs(prob@BITS-forward(x,y,a)))<1e-9
        values.append(prob@binary)
        raw.append([m*v for v in binary])
        readout.append(prob)
    assert worst.max()<1e-9
    actual = sum(values)
    assert abs(actual-(a-(2-a)/m))<1e-9
    # Changed readout: two independent primitive bits, followed by a noisy copy.
    pure = np.sum(S*increments)
    assert abs(pure+2/m)<1e-9
    return dict(mesh=m,copy=a,loop=actual,mean=actual/4,unmixed_loop=pure,
                hidden_mean_loop=paths.mean(),worst_tie_loop=worst.max()),S,np.array(raw),np.array(readout)


def main():
    rows,samples,settings = [],[],[]
    nrep = 131072
    rng = np.random.default_rng(SEED)
    cases = list(product((5,1,2,3,4,8,16,32,64,7),(.75,.43)))
    radius = sqrt(2*log(2*len(cases)/.01)/nrep)
    for m,a in cases:
        row,S,score,probs = comparison(m,a)
        shortcuts(S)
        rows.append(row)
        # Independent sampling without use of computed output probabilities.
        j = rng.integers(0,len(S),nrep)
        first = rng.random(nrep)<S[j,0]
        second = np.where(rng.random(nrep)<a,first,rng.random(nrep)<S[j,1])
        sample = np.mean(score[j,2*first+second])
        assert abs(sample-row["mean"])<radius
        samples.append(dict(mesh=m,copy=a,draws=nrep,mean=sample,expected=row["mean"],
                            joint_radius=radius))
        if m==5 and a==.75:
            V,Y = lattice(m,a)
            assert not feasible(V,Y) and feasible(V,V)
            for i,((x,y),pv,sc) in enumerate(zip(S,probs,score)):
                settings.append(dict(segment=i,x=x,y=y,P00=pv[0],P01=pv[1],P10=pv[2],
                                     P11=pv[3],mean_score=pv@sc))
    save("looptest-data",rows)
    save("looptest-settings",settings)
    save("looptest-sample",samples)
    n,k = 8192,512
    p,q = .015,.125-.015
    size = exp(-(k-n*p)**2/(2*n))
    miss = exp(-(n*q-k+1)**2/(2*n))
    assert size<.005 and miss<.05
    save("looptest-test",[dict(blocks=n,threshold=k,size_upper=size,power_lower=1-miss)])


if __name__=="__main__":
    main()
