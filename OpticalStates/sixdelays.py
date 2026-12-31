"""Six equally spaced launches. Direct propagation, clock witness and mesh LP."""
import numpy as np
from scipy.optimize import linprog
from numpy.polynomial.legendre import leggauss
from common import save

rng = np.random.default_rng(5807)
N = 6
j = np.arange(N)
edges = [(0,1),(0,2),(0,3),(2,3),(1,3),(1,2)]
goal = np.array([[int(i in e) for e in edges] for i in range(4)])
tol = 1.e-9


def design(x,der=False):
    t = 2*np.pi*j[1:]
    a = np.outer(x,t)
    if der:
        return np.column_stack((np.zeros(len(x)),-t*np.sin(a),t*np.cos(a)))
    return np.column_stack((np.ones(len(x)),np.cos(a),np.sin(a)))


h = j/N
coef = np.linalg.solve(np.vstack((design(h),design(h[1:],True))),np.r_[h,np.ones(N-1)])
C = np.hypot(coef[1:N],coef[N:]).sum()
assert abs(coef[0]-5/12)<tol and C<.673
grid = np.r_[np.linspace(0,1,481),rng.uniform(0,3,10000)]
gap = grid - design(grid)@coef
assert gap.min() > -tol
save("sixdelays-curve",[dict(cycles=x,bound=x-d) for x,d in zip(grid[:481],gap[:481])])
for size in (60,61,121,241,480):
    nodes = np.arange(size)/size
    A = design(nodes).T
    b = np.eye(11)[0]
    opt = linprog(nodes,A_eq=A,b_eq=b,method="highs")
    assert opt.success and np.max(abs(A@opt.x-b)) < 1.e-7
    assert opt.fun >= 5/12 - 1.e-7
    if size%6==0:
        assert abs(opt.fun-5/12) < 1.e-7
    print(size,opt.fun,np.max(abs(A@opt.x-b)))

F = np.exp(-2j*np.pi*np.outer(h,j))/np.sqrt(N)
# Isometric six-shape router, followed by splitting each shape.
U = np.vstack([np.diag(mask)@F.conj().T/np.sqrt(2.) for mask in goal])
# Flatten the outgoing subspaces to one amplitude each and infer a new isometry.
Y = goal/np.sqrt(2.)
Yf = Y@F.conj().T
norms = np.linalg.norm(Yf,axis=0)
idx = norms > 1.e-8
R = Yf[:,idx]/norms[idx]
weights = norms[idx]**2/N
rows = []


def example(tag,A,x,p,delays=j,width=0.,order=1):
    assert np.linalg.norm(A.conj().T@A-np.eye(len(x)))<tol
    cap = max(np.linalg.norm(B,2)**2 for B in np.split(A,4))
    offsets,wts = leggauss(order)
    M = np.zeros((6,6),complex)
    out = np.zeros((4,6))
    mean = 0.
    for a,w in zip(offsets,wts/2):
        nu = x+width*(1+a)/2
        v = np.sqrt(p[:,None])*np.exp(-2j*np.pi*np.outer(nu,delays))
        out += 2*w*np.sum(abs((A@v).reshape(4,-1,N))**2,axis=1)
        M += w*v.conj().T@v
        mean += w*(p@nu)
    assert np.max(abs(out.sum(axis=0)-2))<tol
    residual = np.max(abs(M-np.eye(6)))
    err = max(np.sum(out[:,k]*(1-goal[:,k])) for k in j)
    if cap<=.5+tol and err<.5 and np.allclose(delays,j):
        assert residual <= 2*np.sqrt(err*(1-err))+tol
        assert mean >= 5/12-C*residual-tol
    rows.append(dict(case=tag,width=width,order=order,mean=mean,cap=cap,miss=err,
                     overlap=residual,**{"p"+str(k):a for k,a in enumerate(p)}))
    return out


p = np.ones(6)/6
assert np.linalg.norm(example("clock",U,h,p)-goal)<tol
for d in (.002,.02,.1):
    a,b = (example("band",U,h,p,width=d,order=n) for n in (8,16))
    assert max(np.linalg.norm(a-b),np.linalg.norm(a-goal)) < tol
for d in np.linspace(0,.16,33):
    example("shift_weight",U,h,p+np.array([d,0,0,0,0,-d]))
stationary = np.vstack([np.diag(q)/np.sqrt(2.) for q in goal])
assert np.max(abs(example("stationary",stationary,h,p)-.5))<tol
example("wrong_delay",U,h,p,delays=np.array([0,1,2,3,4,4]))
a = example("no_cap",R,h[idx],weights)
assert max(np.linalg.norm(a-goal),abs(rows[-1]["mean"]-.25)) < tol
assert rows[-1]["cap"]>.5
# Recover physical frequency labels for the shortened vector.
rows[-1].update({"p"+str(k):v for k,v in enumerate(norms**2/N)})
save("sixdelays-data",rows)
print(len(rows),C,rows[-1])
