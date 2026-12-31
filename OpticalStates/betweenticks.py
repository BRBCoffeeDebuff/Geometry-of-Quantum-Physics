"""Measure continuous dates between six whole readings, with no event filter."""
from itertools import combinations, permutations
import numpy as np
from numpy.polynomial.legendre import leggauss
from common import save

N = 6
k = np.arange(N)
edges = [(0,1),(0,2),(0,3),(2,3),(1,3),(1,2)]
goal = np.array([[int(i in e) for e in edges] for i in range(4)])
F = np.exp(-2j*np.pi*np.outer(k,k)/N)/np.sqrt(N)
tol = 1.e-9
rng = np.random.default_rng(5808)


def weights(t):
    # Finite sum is evaluated as a sine ratio in this independent comparison.
    s = t[None,:]-k[:,None]
    s = (s+3)%6-3
    return (np.sinc(s)/np.sinc(s/6))**2


def propagate(t,angle=0.,d=0.,offset=0.):
    R = np.eye(6)
    c,s = np.cos(angle),np.sin(angle)
    R[:2,:2] = [[c,-s],[s,c]]
    z = np.exp(-2j*np.pi*np.outer(k/N+offset,t))
    p = np.ones(N)/N + d*np.array([-1.,0,0,0,0,1.])
    V = R@F.conj().T@(np.sqrt(p)[:,None]*z)
    return abs(V)**2


def readout(B):
    q = goal@B
    assert np.max(abs(q.sum(axis=0)-2))<tol
    return q, np.sort(q,axis=0)[:2].sum(axis=0)


def score(Q):
    return np.sum(Q*(1-Q),axis=0)


def fraction(B,ell):
    return max(0.,(1-2*np.hypot(1,2/np.pi)*np.sqrt(ell*(1-ell)))/(4*B))


held = rng.uniform(-7,13,320)
assert np.max(abs(propagate(held)-weights(held)))<tol
grid = np.linspace(0,6,601)
q,low = readout(propagate(grid))
save("betweenticks-data",[dict(t=t,low=l,mix=m,q1=a,q2=b,q3=c,q4=d)
     for t,l,m,(a,b,c,d) in zip(grid,low,score(q),q.T)])
# Independently integrate the overlap kernels by Gauss quadrature and apply
# every relabeling. These are full-period means, not input frequencies.
H = []
for order in (24,48,96):
    t,w = leggauss(order)
    U = propagate(3*(t+1))
    H.append((U*(w/2))@U.T)
rows = []
maxerr = np.zeros(3)
for perm in permutations(range(6)):
    Y = goal[:,perm]
    G = Y.T@Y
    pairs = [(i,j) for i,j in combinations(range(6),2) if G[i,j]==0]
    gaps = [min(j-i,6-j+i) for i,j in pairs]
    exact = (35+sum([0,4,4/3,1][g] for g in gaps))/108
    means = np.array([2-np.sum(G*A) for A in H])
    maxerr = np.maximum(maxerr,abs(means-exact))
    mid = np.sort(Y@propagate(k+.5),axis=0)[:2].sum(axis=0)
    assert mid.min() >= 1-2*np.sqrt(3)/9-tol
    rows.append(dict(order="p"+"".join(str(i) for i in perm),
                     gaps="d"+"".join(map(str,sorted(gaps))),mix=exact,
                     quadrature=means[-1],mid_min=mid.min(),mid_max=mid.max()))
assert maxerr[-1]<tol
save("betweenticks-orders",rows)
checks=[]
for name,ang,d,width in (("ideal",0.,0.,0.),("weight",0.,.01,0.),
                         ("sorter",.04,0.,0.),("bands",0.,0.,.02),
                         ("both",.03,.004,.01)):
    B=5/12+5*d/6+width/2
    def run(t):
        a,w = leggauss(8)
        return sum(u*propagate(t,ang,d,width*(1+x)/2)/2 for x,u in zip(a,w))
    miss = np.max(((1-goal)*(goal@run(k))).sum(axis=0))
    assert miss<.05 and B<=.43
    a,b = (np.mean(readout(run(5*(np.arange(m)+.5)/m))[1]>.05) for m in (2000,8000))
    mid = readout(run(k[:-1]+.5))[1].min()
    assert min(a,b) > fraction(B,.05)
    checks.append(dict(case=name,cost=B,miss=miss,mid=mid,lower=fraction(B,.05),
                       grid2000=a,grid8000=b))
save("betweenticks-tests",checks)
# Two-sided spectrum: integrate a compact pulse across input time bins.
for n in (40,160):
    t = (np.arange(n)+.5)/n
    for shift in (-.4,0.,.4):
        ids = np.floor(k[:,None]+shift+.5+.1*(t-.5)).astype(int)
        out = (goal[:,ids]*(2*np.sin(np.pi*t)**2)).mean(axis=-1)
        assert np.linalg.norm(out-goal)<tol
print("errors",maxerr,"orders",min(r["mix"] for r in rows),max(r["mix"] for r in rows))
print("refinement",max(abs(r["grid8000"]-r["grid2000"]) for r in checks),checks[-1])
