"""An anchored difference and a symmetric hidden-plan counterexample."""
import itertools
import numpy as np
from scipy.integrate import quad
from common import save


def phi(x):
    return np.exp(-x*x/2)/np.sqrt(2*np.pi)


def integrate(c, r):
    # Form the joint density of all signs and one noisy look at the last.
    s, x, y = np.array(list(itertools.product((-1, 1), repeat=3))).T
    w = sum((1+c*s*b)*(1+c*x*b)*(1+c*y*b)/16 for b in (-1, 1))
    def integrand(l):
        mass = w*phi(l-r*y)
        A = np.tanh(r*l)
        imbalance = c*(s+A)/(1+c*c*s*A)
        return mass@(imbalance*(y-x)/2)
    def second(l):
        # Given first sign positive, the remaining prior mean of Y is c^2.
        plus = (1+c*c)*phi(l-r)/2
        minus = (1-c*c)*phi(l+r)/2
        value = (plus-minus)/(plus+minus)
        return (value-c*c)**2*(plus+minus)
    d = quad(integrand, -r-12, r+12, epsabs=1.e-13, epsrel=1.e-12)[0]
    g = quad(second, -r-12, r+12, epsabs=1.e-13, epsrel=1.e-12)[0]
    return d, g*c/(2*(1+c*c)**2)


def full(c):
    cost = fresh = 0.
    for s,x,y in itertools.product((-1,1),repeat=3):
        v = np.sqrt([.5,.5])
        for answer in (s,x,y):
            v *= np.sqrt((1+c*answer*np.array([-1,1]))/2)
        w = v@v
        if w==0:
            continue
        m = .5+.5*c*(s+y)/(1+c*c*s*y)
        cost += w*(m-.5)*(y-x)
        fresh += w*.5*c*s*(y-x)
    return cost, fresh


def blind(c=.6, t=.15, b=.24):
    # Both later sign means are calibrated even after conditioning on the
    # extra bit. Only the product of those signs reveals the bit.
    rows = []
    for s,h,x,y in itertools.product((-1,1),repeat=4):
        p = (1+c*s)/2
        m = p+t*h
        a = c*(2*m-1)
        w = (1+a*(x+y)+(c*c+b*h)*x*y)/16
        assert w>=0
        rows.append(dict(first=s, bit=h, now=x, later=y, prior=p, written=m, probability=w,
                         swap=(m-.5)*(y-x), product=(m-p)*(x*y-c*c)))
    for s,x,y in itertools.product((-1,1),repeat=3):
        w = sum(z["probability"] for z in rows if (z["first"],z["now"],z["later"])==(s,x,y))
        want = (1+c*c*(s*x+s*y+x*y))/8
        assert abs(w-want)<1.e-12
    for s,h in itertools.product((-1,1),repeat=2):
        group = [z for z in rows if z["first"]==s and z["bit"]==h]
        for k in ("now","later"):
            assert abs(sum(z["probability"]*(z[k]-c*(2*z["written"]-1)) for z in group))<1.e-12
    g,h = [sum(z["probability"]*z[k] for z in rows) for k in ("swap","product")]
    assert abs(g)<1.e-12 and abs(h-t*b)<1.e-12
    save("twosigns-control",rows)
    return g,h


rows = []
for c in np.r_[np.arange(50)/50, np.sqrt(np.sqrt(5)-2)]:
    D,f = full(c)
    limit = c*(1-c*c)/(2*(1+c*c))
    for r in (0.,.5,1.,2.):
        d,e = integrate(c,r)
        assert max(abs(D-limit),abs(d-e),abs(f),d-D,-d)<1.e-8
        rows.append(dict(contrast=c, hint=r, fresh=f, full=D, formula=limit, noisy=d, moment=e))
assert max(map(abs,full(1.)))<1.e-12
save("twosigns-data",rows)
print(len(rows),max(abs(a["noisy"]-a["moment"]) for a in rows),blind())
print(next(a for a in rows if a["contrast"]==.6 and a["hint"]==1.))
