"""One normalized wave, repeated gains and unconditional neighbor reports."""
from fractions import Fraction as F
import numpy as np
from common import save

rng = np.random.default_rng(5812)
tol = 1.e-9
g = np.array([.25,1.,4.])
examples = ["half","ordinary","square","silent","coin","three"]
powers = dict(half=.5,ordinary=1.,square=2.)


def chances(p,kind):
    if kind=="silent":
        # Turn on only above 90%, with equal chance of either active sign.
        u = np.clip(10*(p-.9),0.,1.)
        return np.array([u/2,1-u,u/2])
    if kind=="coin":
        return np.array([.5,0.,.5])
    if kind=="three":
        return np.array([.64,.2,.16])*(1+(g-1)*p)
    s = powers[kind]
    v = (1+ (4**s-1)*p**s/(p**s+(1-p)**s))/(1+4**s)
    return np.array([1-v,0.,v])


def measure(p,q,kind):
    shares = np.maximum(0.,[p,q,1-p-q])
    V = np.exp(2j*np.pi*rng.random(3))*np.sqrt(shares)
    before = chances(q,kind)
    M = np.zeros((3,3))
    for j,prob in enumerate(chances(p,kind)):
        W = V.copy()
        W[0] *= np.sqrt(g[j])
        W /= np.linalg.norm(W)
        M[j] = prob*chances(abs(W[1])**2,kind)
    test = np.array([chances(q/(1+(l-1)*p),kind) for l in g])
    after = M.sum(axis=0)
    assert max(abs(after-chances(p,kind)@test)) < tol
    assert abs(after.sum()-1)<tol and M.min()>=-tol
    if kind in ("ordinary","coin","silent","three") or p+q>=1-1.e-14:
        assert max(abs(after-before))<tol
    return before[2],after[2]


rows = []
cases = [("edge",t,1-t) for t in np.linspace(0,1,61)]
cases += [("third",t,(1-t)/2) for t in np.linspace(0,1,121)]
cases += [("faint",p,1/3) for p in np.geomspace(1.e-6,.1,41)]
cases += [("random",p,q) for p,q,_ in rng.dirichlet(np.ones(3),size=100)]
cases += [("threshold",p,(1-p)*.99) for p in (.899,.9,.901,.95,.999)]
for kind in examples:
    for test,p,q in cases:
        a,b = measure(p,q,kind)
        rows.append(dict(rule=kind,test=test,p=p,q=q,before=a,after=b,delta=b-a))
save("faintport-data",rows)

def frac(x):
    return (1+15*x*x/(x*x+(1-x)**2))/17


a = frac(F(1,3))
b = a*frac(F(1,6))+(1-a)*frac(F(4,9))
assert b-a==F(14607,154037)
assert abs(measure(1/3,1/3,"square")[1]-float(b))<tol
# With two ports enumerate repeated probing of just port 1. Compare the law
# of the final transformed probability to its initial value by exact summation.
tree = []
for kind,s in powers.items():
    V = np.array([[np.sqrt(.3),1j*np.sqrt(.7)]])
    w = np.ones(1)
    for n in range(13):
        p = abs(V[:,0])**2
        u = p**s/(p**s+abs(V[:,1])**(2*s))
        assert abs(w@u-.3**s/(.3**s+.7**s))<tol
        tree.append(dict(rule=kind,steps=n,mean_power=w@p,transformed=w@u,
                         residual=w@np.minimum(p,abs(V[:,1])**2)))
        if n==12:
            break
        v = np.array([chances(x,kind)[2] for x in p])
        w = np.r_[w*v,w*(1-v)]
        V = np.vstack((V*[2,1],V*[.5,1]))
        V /= np.linalg.norm(V,axis=1)[:,None]
save("faintport-tree",tree)
print(len(rows),len(tree),a,b,float(b-a))
for name in examples:
    print(name,max(abs(x["delta"]) for x in rows if x["rule"]==name and x["test"]=="edge"),
          max(abs(x["delta"]) for x in rows if x["rule"]==name))
