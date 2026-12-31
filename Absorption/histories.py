"""Independent string enumeration, constrained walks and average traffic costs."""
from itertools import product
from math import cos,pi,log,log2
from collections import Counter
import numpy as np
from scipy.stats import binom
from common import save
from balance import cost,rate

WIDTHS = (1,2,4,3)
WEIGHTS = (0.,.1,.25,.5,1.,.37)


def adjacency(m,w):
    a = np.diag(np.ones(m),1)
    a = a+a.T
    a[0,0] += w
    a[m,m] += w
    return a


def theory(m,w):
    A = adjacency(m,w)
    eig,Q = np.linalg.eigh(A)
    r = eig[-1]
    v = abs(Q[:,-1])
    P = A*v[None,:]/(r*v[:,None])
    mu = v*v
    assert np.max(abs(P.sum(axis=1)-1)) < 1e-9
    assert np.max(abs(mu@P-mu)) < 1e-9
    # m>=1. An A bit steps down except at zero, where it stays.
    A_bit = np.tril(P,-1)
    A_bit[0,0] = P[0,0]
    assert abs((mu@A_bit).sum()-.5) < 1e-9
    flow = .5*np.dot(mu,P.diagonal())
    H = -sum(mu[i]*p*log2(p) for i,row in enumerate(P) for p in row if p>0)
    target = log2(r) - (2*flow*log2(w) if w else 0)
    assert abs(H-target)<1e-9
    if w==0:
        assert abs(r-2*cos(pi/(m+2)))<1e-9
    if w==1:
        assert abs(flow-rate(m/2))<1e-9 and abs(H-1)<1e-9
    # Derivative of the limiting log partition sum wrt log w.
    h = 1e-5
    def pressure(t):
        return log(np.linalg.eigvalsh(adjacency(m,w*np.exp(t)))[-1])
    err = abs((pressure(h)-pressure(-h))/(4*h)-flow)
    assert err<1e-6
    return dict(capacity=m/2,weight=w,rho=r,flow=flow,bits_per_gate=H,
                triple_equal=2*(mu@A_bit@A_bit@A_bit).sum(),derivative_error=err)


def counts():
    vals,part = [],[]
    for m in WIDTHS:
        for n in range(1,13):
            records = np.array(list(product([0,1],repeat=n)))
            path = np.c_[np.zeros(len(records),int),np.cumsum(1-2*records,axis=1)]
            width = np.ptp(path,axis=1)
            allowed = int(np.sum(width<=m))
            big,small = (int(np.linalg.matrix_power(adjacency(k,0),n).sum())
                         for k in (m,m-1))
            assert big-small == allowed
            actual = Counter(int(2*cost(bits,m/2)) for bits in records)
            assert actual[0] == allowed
            if m==2:
                assert allowed==(3+(n%2))*2**(n//2)-2
            # Endpoint equality requires zero total displacement.
            same = int(np.linalg.matrix_power(adjacency(m,0),n).trace())
            assert same==int(np.maximum(m+1-width[path[:,-1]==0],0).sum())
            vals.append(dict(capacity=m/2,n=n,attainable=allowed,all_strings=2**n,
                             fair_mass=allowed/2**n,labeled_paths=big,closed_paths=same))
            fixed = Counter(int(2*cost(bits,m/2,0)) for bits in records)
            for w in WEIGHTS:
                z = sum(w**j*v for j,v in actual.items())
                z0 = sum(w**j*v for j,v in fixed.items())
                M = np.linalg.matrix_power(adjacency(m,w),n)
                err = abs(z0-M[0].sum())/max(1,z0)
                assert err<1e-9 and z0<=z+1e-9 and z<=M.sum()+1e-9
                part.append(dict(capacity=m/2,n=n,weight=w,free_sum=z,
                                 start0_sum=z0,all_starts_sum=M.sum(),relative_error=err))
    save("histories-counts",vals)
    save("histories-weights",part)


def main():
    counts()
    save("histories-data",[theory(m,w) for m in WIDTHS for w in WEIGHTS])
    n,k,e = 600,75,36
    # The ideal triple count is binomial under independent fair destinations.
    err = binom.sf(e,3*n,.006)
    size = binom.sf(k-1,3*n,.006)
    miss = err+binom.cdf(k+e-1,n,.25)
    assert size<.005 and miss<.05
    save("histories-test",[dict(triples=n,threshold=k,allowance=e,
                                size_upper=size,power_lower=1-miss)])
    # At zero storage every history is an equally costly minimizer.
    for b in product([0,1],repeat=8):
        assert cost(b,0)==4


if __name__=="__main__":
    main()
