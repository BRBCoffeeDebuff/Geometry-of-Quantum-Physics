"""Demand locations and transport between two detector timelines."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
import numpy as np
from scipy.optimize import linprog
from scipy.stats import binom
from common import save

TOL = 1e-8
def words(n):
    return map("".join,product("AB",repeat=n))


def lp(times,shares,labels,forward=False,L=1.):
    # Full source by chosen sink transport. Even supply at a winning site may move.
    n = len(labels)
    S = np.repeat(times,2)
    distance = abs(S[:,None]-np.array(times)[None,:])
    cross = np.tile(list("AB"),n)[:,None]!=np.array(list(labels))[None,:]
    costs = distance+L*cross
    A = np.vstack([np.kron(np.eye(2*n),np.ones((1,n))),
                   np.tile(np.eye(n),(1,2*n))])
    marginals = np.r_[np.column_stack([shares,1-np.array(shares)]).ravel(),np.ones(n)]
    bounds = (0,None)
    if forward:
        ok = (np.array(times)[None,:]>=S[:,None]).ravel()
        bounds = np.column_stack((np.zeros(len(ok)),ok))
    result = linprog(costs.ravel(),A_eq=A,b_eq=marginals,bounds=bounds)
    assert result.success and max(abs(A@result.x-marginals))<TOL
    return result.fun


def two(p,q,d):
    t = min(d,1)
    base = abs(p+q-1)
    return {"AA":2-p-q,"AB":base+2*t*min(1-p,q),
            "BA":base+2*t*min(p,1-q),"BB":p+q}


def winners(costs,tol=0):
    return " ".join(s for s in sorted(costs) if costs[s]<=min(costs.values())+tol)


def independent_integer(p,q,d):
    # Scale two-gate supplies to integral masses. A first sink of one unit
    # goes to the cheapest marginal increments relative to sending all to #2.
    mult = int(np.lcm(p.denominator,q.denominator))
    units = [(0,"A",p),(0,"B",1-p),(d,"A",q),(d,"B",1-q)]
    out = {}
    for a,b in words(2):
        slopes,base = [],0
        for t,x,v in units:
            r = (x!=b)+d-t
            base += r*v
            slopes.extend([(x!=a)+t-r]*int(v*mult))
        out[a+b] = base+sum(sorted(slopes)[:mult])/mult
    return out


def match(times,s):
    # Unconstrained pairings of opposite labels, or pay one half per singleton.
    @lru_cache(None)
    def solve(active):
        if not active:
            return 0.
        a,*tail = active
        options = [.5+solve(tuple(tail))]
        for i,b in enumerate(tail):
            if s[a]!=s[b]:
                options.append(abs(times[b]-times[a])+solve(tuple(tail[:i]+tail[i+1:])))
        return min(options)
    return solve(tuple(range(len(s))))


def adjacent(times):
    # Optimize labels freely. Singles or adjacent pairs.
    v = [0.,.5]
    for i in range(1,len(times)):
        v.append(min(v[-1]+.5,v[-2]+times[i]-times[i-1]))
    return v[-1]


def trains():
    rows = []
    for name,gaps in ([(str(d),[d]*(n-1)) for n in range(1,9) for d in (.25,1.,1.5)]
                      +[("irregular",[.52,.04,.8,.22,1.11]),
                        ("mixed",[1.,.7,.7,1.,.15,.15,1.]),
                        ("held",[.17,1.25,.83,.12,.51,.32])]):
        n = 1+len(gaps)
        t = np.cumsum([0.]+gaps)
        direct = {s:float(lp(t,[.5]*n,s)) for s in words(n)}
        pairs = {s:match(t,s) for s in direct}
        err = max(abs(direct[s]-pairs[s]) for s in direct)
        assert err<TOL and winners(direct,TOL)==winners(pairs,TOL)
        best = min(direct.values())
        assert abs(best-adjacent(t))<TOL
        count = len(winners(direct,TOL).split())
        if name in ("1.0","1.5"):
            assert count==2**n
        if name==".25" or name=="0.25":
            if n%2==0:
                assert count==2**(n//2)
                assert all(all(s[j]!=s[j+1] for j in range(0,n,2))
                           for s in winners(direct,TOL).split())
        rows.append(dict(gap=name,gates=n,gaps=" ".join(map(str,gaps)),minimum=best,
                         minimizers=count,all=2**n,max_lp_difference=err))
    save("routes-trains",rows)


def sweeps():
    rows = []
    cases = [(F(".55"),F(j,100),F(".25"),"sweep") for j in range(101)]
    cases.extend((F(p),F(q),F(d),tag) for p,q,d,tag in
                 [(".43",".18",".17","held"),(".43",".82",".17","held"),
                  (".5",".1","0","zero_time"),("0","1","1.7","dark"),
                  (".5",".5","1","tie"),(".55",".9","1.1","large")])
    for a,b,h in product((-1,1),repeat=3):
        cases.extend((F(".55")+a*F(".002"),F(q)+b*F(".002"),F(".25")+h*F(".005"),
                      "tolerance") for q in (".10",".90"))
    for p,q,d,tag in cases:
        ref = independent_integer(p,q,d)
        assert two(p,q,d)==ref
        if tag=="tolerance":
            assert winners(ref)==("AB" if q<F(".5") else "BA")
        forward = two(p,q,1)
        vals = [float(p),float(q)]
        t = [0.,float(d)]
        err = 0.
        for s,v in ref.items():
            assert v==two(q,p,d)[s[::-1]]==two(1-p,1-q,d)[s.translate(str.maketrans("AB","BA"))]
            err = max(err,abs(lp(t,vals,s)-float(v)))
            if d>0:
                err = max(err,abs(lp(t,vals,s,True)-float(forward[s])))
        assert err<TOL
        rows.append(dict(case=tag,p=float(p),q=float(q),gap=float(d),
                         **{s:float(v) for s,v in ref.items()},best=winners(ref),
                         forward_best=winners(forward) if d>0 else "simultaneous",
                         lp_error=err))
    assert all(lp([0.,.25],[.55,.9],s,L=0.)<TOL for s in words(2))
    save("routes-data",rows)


def forecasts():
    rows = []
    eta,b = .997,.0001
    for p in (.55,.10,.90):
        def g(t):
            return (1-b)*(.00075+.999*t+.00025*t*t)
        z = (1-b)*g(1-eta)
        a,c = g(1-p*eta),g(1-(1-p)*eta)
        rows.append(dict(A_share=p,silent=z,only_A=c-z,only_B=a-z,both=1-a-c+z,A_bit=1-a))
    save("routes-flags",rows)
    n,k = 128,96
    false_signal = binom.sf(k-1,n,.52)
    false_min_rejection = binom.cdf(k-1,n,.98)
    assert max(false_signal,false_min_rejection)<.005
    save("routes-test",[dict(blocks=n,threshold=k,causal_tail=false_signal,
                             minimum_tail=false_min_rejection)])


if __name__=="__main__":
    sweeps()
    trains()
    forecasts()
