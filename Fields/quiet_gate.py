"""Feasibility search. A polynomial example certifies the alternative cap only."""
import numpy as np
from scipy.linalg import block_diag
from scipy.optimize import minimize
from scipy.special import gamma,rgamma,gammaln
from quiet import bound
from regions import save


def matrices(n):
    # Normalization chosen to make the positive-frequency energy diagonal 1.
    j = np.arange(n)+1.5
    d = j[:,None]-j
    s = j[:,None]+j

    def gram(p):
        return (2*np.sqrt(np.outer(j,j))*np.exp(gammaln((s-p+1)/2)-gammaln((s+p+1)/2))
                *gamma(p)/2**p*rgamma((p+d+1)/2)*rgamma((p-d+1)/2))
    N,E = gram(2),gram(1)
    A = np.diag((-1.)**np.arange(n))
    B = A@N@A
    M = (A@N+N@A)/2
    assert max(abs(np.diag(E)-1)) < 1e-11
    return N,E,B,M


def quadratic(P,b=0.,kind="eq"):
    return dict(fun=lambda x:x@P@x-b,jac=lambda x:2*P@x,type=kind)


def optimize(n,complex_start):
    N,E,B,M = matrices(n)
    y = np.zeros(n)
    y[:2] = 1/np.sqrt(np.diag(N)[:2])
    y /= np.sqrt(y@N@y)
    extra = []
    if complex_start:
        x = np.sin(np.arange(n)*.7+.1)*.1
        y = np.r_[y,x]
        N,E,B = [block_diag(P,P) for P in (N,E,B)]
        zero = M*0
        extra = [quadratic(np.block([[zero,M],[M,zero]]))]
        M = block_diag(M,-M)
    result = minimize(quadratic(E)["fun"],y,jac=quadratic(E)["jac"],
                      constraints=[quadratic(N,1.),quadratic(M),
                                   quadratic(-B,-.9999,"ineq")]+extra,
                      method="SLSQP",options=dict(ftol=1e-12,maxiter=400))
    v = result.x
    residual = max(abs(v@N@v-1),abs(v@M@v),max(0,v@B@v-.9999),
                   *[abs(q["fun"](v)) for q in extra])
    return dict(terms=n,complex_start=int(complex_start),success=int(result.success),
                norm_error=residual,ratio=v@B@v,mean=v@E@v)


def main():
    rows = [optimize(n,c) for n in (2,4,6,10,16,24,32) for c in (False,True)]
    save("quiet-feasibility",rows)
    # Analytic two-term profile. No optimization needed for feasibility.
    N,E,B,M = matrices(2)
    v = 1/np.sqrt(np.diag(N))
    v /= np.sqrt(v@N@v)
    assert abs(v@M@v) < 1.e-12
    mean,r = v@E@v, v@B@v
    cap = 2.75
    assert mean < cap and 0 < r < 1
    floor = bound(cap)
    observed = .8*floor/(1-.2*floor)-.0001
    count = int(np.ceil(np.log(.05)/np.log1p(-observed)))
    save("quiet-alternative",[dict(c0=v[0],c1=v[1],ratio=r,mean=mean,cap=cap,
          ratio_floor=floor,observed_floor=observed,gates=count)])
    print("Feasible cap",mean,r,observed,count)


if __name__ == "__main__":
    main()
