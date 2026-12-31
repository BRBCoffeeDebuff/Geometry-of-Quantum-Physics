"""A physical split, a random group, and a fractional law which cannot refine."""
from itertools import product
from math import ceil, comb, exp, log, sqrt
import numpy as np
from scipy.optimize import brentq, linprog
from common import save

X = .5-2*sqrt(2)/9
ALPHA = 1.5


def fractional(x,alpha=ALPHA):
    a,b = x**alpha,(1-x)**alpha
    return np.array([0.,a,b,1-a-b])


def integer(x,n):
    a,b = x**n,(1-x)**n
    return np.array([1.,0.,0.,0.]) if n==0 else np.array([0.,a,b,1-a-b])


def excess(x,alpha=ALPHA):
    return (1-x)**alpha-x**alpha-(1-2*x)


def lp(c,eq,f,ineq,g):
    result = linprog(c,A_ub=ineq,b_ub=g,A_eq=eq,b_eq=f,method="highs",
                     options={"primal_feasibility_tolerance":1e-10,"dual_feasibility_tolerance":1e-10})
    assert result.success
    return result.fun


def single(x,alpha):
    t = fractional(x,alpha)
    g = excess(x,alpha)
    lam = 1-t[3]/(2*x*(1-x))
    best = lam*integer(x,1)+(1-lam)*integer(x,2)
    # Four unconstrained absolute errors, all counts up to 256 allowed.
    m = 257
    a = np.array([integer(x,n) for n in range(m)]).T
    tv = lp(np.r_[np.zeros(m),np.full(4,.5)],np.array([np.r_[np.ones(m),np.zeros(4)]]),
            [1],np.block([[a,-np.eye(4)],[-a,-np.eye(4)]]),np.r_[t,-t])
    assert -1e-12<=lam<=1+1e-12 and abs(tv-g/2)<1e-8
    assert abs(np.sum(abs(t-best))-g)<1e-12
    return dict(alpha=alpha,weaker=x,weak_only=t[1],strong_only=t[2],both=t[3],bound=1-2*x,
                gap=g,nearest_weight_one=lam,TV=g/2,LP=tv)


def extrema(lam):
    # x=y^2. The derivative in x is a quadratic in y.
    y,z = [(1.5+j*sqrt(2.25-8*lam*(1-lam)))/(4*(1-lam)) for j in [-1,1]]
    e = lambda x: lam*x+(1-lam)*x*x-x**1.5
    return y*y,z*z,e(y*y),e(z*z)


def uniform():
    lam = brentq(lambda a:sum(extrema(a)[2:]),0,.5,xtol=1e-15)
    x,y,err,low = extrema(lam)
    assert abs(err+low)<1e-13
    rows = []
    for steps in (32,256,2048):
        z = np.linspace(0,1,steps+1)
        n = np.arange(65)
        a = z[:,None]**n[None,:]
        t = z**1.5
        bottom = lp(np.r_[np.zeros(len(n)),1],np.array([np.r_[np.ones(len(n)),0]]),[1],
                    np.c_[np.vstack((a,-a)),-np.ones(2*len(z))],np.r_[t,-t])
        assert bottom<err+1e-9
        rows.append(dict(grid_steps=steps,fit=lam,small=x,large=y,uniform_error=err,
                         sampled_LP=bottom,shortfall=err-bottom))
    assert abs(bottom-err)<1e-8
    return rows


def exact_pattern(w,alpha):
    # Invert subset sums without using a photon count law.
    m = len(w)
    A = np.array([[(i & j)==j for j in range(1<<m)] for i in range(1<<m)],float)
    target = (A[:,[1<<i for i in range(m)]]@w)**alpha
    out = np.linalg.solve(A,target)
    assert abs(sum(out)-1)<1e-10 and np.max(abs(A@out-target))<1e-10
    return out


def random_group(m,n,x):
    # Independent ordered allocations, followed by a software coin for each occupied cell.
    seen = np.zeros(m+1)
    for draw in product(range(m),repeat=n):
        seen[len(set(draw))] += 1
    seen /= m**n
    direct = seen@x**np.arange(m+1)
    avg = sum(comb(m,j)*x**j*(1-x)**(m-j)*(j/m)**n for j in range(m+1))
    assert abs(direct-avg)<1e-12
    return dict(cells=m,number=n,retain=x,true=x**n,masked=direct,bernstein=avg,bias=direct-x**n)


def main():
    save("divide-data",[single(x,a) for a in (1.,1.25,1.5,1.75,2.)
                        for x in (1/7,X,2/9,.25,.5)])
    save("divide-uniform",uniform())
    save("divide-groups",[random_group(m,n,x) for n in (0,1,2,3,4)
                          for m in (2,3,4,8,16) for x in (1/7,X,2/9,.5)])
    split = []
    for m in range(2,7):
        for a in (1,1.5,2,2.5,3,3.5,4.5,5.5):
            p = exact_pattern(np.ones(m)/m,a)
            assert (min(p)<-1e-9)==(a<m-1 and int(a)!=a)
            split.append(dict(outputs=m,exponent=a,minimum=min(p),
                              all_click=p[-1],possible=bool(min(p)>-1e-10)))
    save("divide-extend",split)
    t = fractional(X)
    s = t[2]-t[1]
    fake = (1-s)/2
    lam = 1-t[3]/(2*fake*(1-fake))
    assert 0<lam<1 and max(abs(t-lam*integer(fake,1)-(1-lam)*integer(fake,2)))<1e-12
    # One uniform threshold across both outputs with cumulative exposure checks.
    controls = []
    for name,p in [("vacuum",integer(X,0)),("one",integer(X,1)),("two",integer(X,2)),
                   ("three",integer(X,3)),("Poisson mean 1.5",np.array(
                       [exp(-1.5),exp(-1.5*(1-X))-exp(-1.5),exp(-1.5*X)-exp(-1.5),
                        1+exp(-1.5)-exp(-1.5*X)-exp(-1.5*(1-X))])),
                   ("common local threshold",np.array([X,0,1-2*X,X])),
                   ("fractional",t),("wrong fraction",lam*integer(fake,1)+(1-lam)*integer(fake,2))]:
        controls.append(dict(law=name,quiet=p[0],weak=p[1],strong=p[2],both=p[3],signed=p[2]-p[1]))
    save("divide-controls",controls)
    gap = excess(X)
    bias,risk = .002,.01
    save("divide-test",[dict(weak=X,limit=1-2*X,alternative=s,midpoint=(s+1-2*X)/2,
                             systematic=bias,risk=risk,trials=ceil(2*log(1/risk)/(gap/2-bias)**2),
                             fake_weak=fake,fake_weight_one=lam)])


if __name__=="__main__":
    main()
