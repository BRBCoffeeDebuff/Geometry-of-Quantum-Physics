"""90J. A fixed monotone time-resolving receiver at fixed integrated coherence."""
from itertools import product
from math import pi,sqrt
from scipy.optimize import linprog
from common import np, figure, save, finish, blue, orange, green, gray

name = "everytable"
rng = np.random.default_rng(90010)
tol = 1e-9
geometry,checks,counts,controls,examples,inputs,costs = [],[],[],[],[],[],[]
directions = [np.array([[1,z],[1,-z]])/sqrt(2) for z in np.exp(2j*pi*np.arange(3)/3)]
U = np.vstack(directions+[sqrt(.33)*np.eye(2)])
m = len(U)
patterns = np.array(list(product((0,1),repeat=m)))
null = np.column_stack([-U[:,1],U[:,0]])/np.linalg.norm(U,axis=1)[:,None]
plain = np.array([1.,2.])/sqrt(5)
sq = abs(U@null.T)**2
assert np.diag(sq).max()<tol
mu = min(sq[~np.eye(m,dtype=bool)].min(),min(abs(U@plain)**2))
minrow = min(np.linalg.norm(U,axis=1)**2)


def budget(lam):
    return min(mu*lam/(2*m),minrow*lam/(8*m))


def complete(G,bits,lam):
    # Create the source only. The receiver need not know its construction.
    tag = np.where(bits[:,None],plain[None,:],null).T*sqrt(lam/(2*m))
    C = G-tag@tag.conj().T
    L = np.linalg.cholesky(C)
    for rep in range(1,1001):
        R,_ = np.linalg.qr(rng.normal(size=(2,2))+1j*rng.normal(size=(2,2)))
        fill = L@R
        fraction = abs(U@fill)**2
        if min((fraction/fraction.sum(axis=1,keepdims=True)).ravel())>=1/(4*m):
            return np.column_stack((tag,fill)),rep
    raise RuntimeError("no completion found")


def propagate(W):
    # Rebuild the fields via interference, independently of matrix products.
    a,b = W
    out = []
    for j in range(3):
        for sign in [1,-1]:
            out.append((a+sign*np.exp(2j*pi*j/3)*b)/sqrt(2))
    return abs(np.array(out+[sqrt(.33)*a,sqrt(.33)*b]))**2


def receive(E,h):
    return np.all(E>h,axis=1).astype(int)


def outcome(bits):
    return bits[:,::2]+2*bits[:,1::2]


b = .0001
def photon(t,split):
    e = .70*t
    zero = (1-b)**2*(1-e)**2
    both = b*(1-(1-b)*(1-e)**2)+split*(1-b)*e**2
    return [zero,(1-zero-both)/2,(1-zero-both)/2,both]


targets = {"pair":np.array([photon(1,0)]*3+[photon(.33,1)]),
           "arbitrary":rng.dirichlet([1.,1.,1.,1.],size=4)}
occupations = [("orthogonal",np.eye(2)),("near",np.array([[1,.9],[.9,1]])),
               ("almost",np.array([[1,.9999],[.9999,1]])),
               ("complex",np.array([[.73,.21+.55j],[.21-.55j,1.35]]))]
for label,G in occupations:
    lam = np.linalg.eigvalsh(G)[0]
    limit = budget(lam)
    h = limit/2
    observed,aggregate,coarse = [],[],[]
    expected = np.diag(U@G@U.conj().T).real
    for j,bits in enumerate(patterns):
        W,reps = complete(G,bits,lam)
        actual = W@W.conj().T
        E = propagate(W)
        power = E.sum(axis=1)
        e1 = np.max(abs(actual-G))
        e2 = np.max(abs(power-expected))
        error = max(e1,e2,np.max(abs(E-abs(U@W)**2)))
        hit = receive(E,h)
        assert np.array_equal(hit,bits) and error<tol
        smallest = min(E[hit==1].min(axis=1),default=np.inf)
        largest = max(E[hit==0].min(axis=1),default=0.)
        assert smallest>=limit*(1-tol) and largest<tol*h
        for sign in [-1,1]:
            assert np.array_equal(receive(E+sign*h/2,h),bits)
        observed.append(hit)
        aggregate.append(power>.2)
        coarse.append(receive(E,.1*lam))
        checks.append(dict(matrix=label,pattern=j,rows="b"+"".join(map(str,hit)),
                           error=error,trials=reps,weakest=smallest if sum(hit) else "",
                           highest_miss=largest,threshold=h))
        if label=="near" and j==int("10100111",2):
            picture = E.copy()
            for k in range(W.shape[1]):
                inputs.append(dict(bin=k,Areal=W[0,k].real,Aimag=W[0,k].imag,
                                   Breal=W[1,k].real,Bimag=W[1,k].imag))
                for i in range(m):
                    examples.append(dict(row=i,bin=k,power=E[i,k],above=int(E[i,k]>h)))
    result = outcome(np.array(observed))
    indicator = (result[:,:,None]==np.arange(4)).reshape(len(patterns),16).T.astype(float)
    assert np.unique(result,axis=0).shape[0]==256
    geometry.append(dict(matrix=label,lambda_min=lam,tag_factor=mu,minimum_bound=limit,
                     threshold=h,tolerance=h/2,patterns=len(np.unique(result,axis=0)),
                     maximum_error=max(r["error"] for r in checks if r["matrix"]==label)))
    for model,target in targets.items():
        # First mix by independent preassigned records. Also ask an LP to
        # find any nonnegative weights on the actual propagated response table.
        prior = target[np.arange(4),outcome(patterns)].prod(axis=1)
        prediction = (indicator@prior).reshape(4,4)
        lp = linprog(np.zeros(256),A_eq=indicator,b_eq=target.ravel(),method="highs")
        assert lp.success and abs(sum(prior)-1)<tol and abs(lp.x.sum()-1)<tol
        fitted = (indicator@lp.x).reshape(4,4)
        assert max(abs(prediction-target).max(),abs(fitted-target).max())<tol
        for j,k in product(range(4),range(4)):
            counts.append(dict(matrix=label,law=model,setting=j,outcome=k,
                               target=target[j,k],product=prediction[j,k],
                               linear_program=fitted[j,k],support=sum(lp.x>tol)))
    for kind,array in (("integrate",aggregate),("coarse",coarse),
                       ("repeat",np.array(observed)[:,[0,1,0,3,4,5,6,7]])):
        total = len(np.unique(array,axis=0))
        controls.append(dict(matrix=label,variant=kind,patterns=total))
        assert total<256

# At exact rank one this particular paired input has a permanently dark row.
for _ in range(300):
    v = rng.normal(size=10)+1j*rng.normal(size=10)
    W = np.array([v,v])/np.linalg.norm(v)
    assert max(propagate(W)[1])<tol
controls.append(dict(matrix="equal rank one",variant="all positive thresholds",
                     patterns="at most 128"))
for a in np.linspace(0,8,81):
    lam = 10.**(-a)
    costs.append(dict(one_minus_coherence=lam,threshold=budget(lam)/2,
                      power_error=budget(lam)/4))
for tag,rows in (("data",geometry),("assignments",checks),("counts",counts),("controls",controls),
                 ("example",examples),("input",inputs),("cost",costs)):
    save(name+"-"+tag,rows)

fig,(a,bx) = figure(name,"One fixed rule can imitate every count table",(10.9,4.1))
floor = budget(.1)/2
a.imshow((picture>floor).astype(float),aspect="auto",cmap="Blues",vmin=-.05,vmax=1.2)
a.set(title="A single dim bin prevents a count",xlabel="Time window",
      xticks=np.arange(10),yticks=np.arange(8),
      yticklabels=["0° A","0° B","120° A","120° B","240° A","240° B","Direct A","Direct B"])
for i,j in zip(*np.where(picture<=floor)):
    a.text(j,i,"×",color=orange,ha="center",va="center",fontsize=15)
bx.loglog([r["one_minus_coherence"] for r in costs],[r["power_error"] for r in costs],
          color=blue)
bx.scatter([1,.1,.0001],[budget(v)/4 for v in (1,.1,.0001)],color=orange,zorder=5)
bx.set(title="Increasing overlap demands sensitivity",xlabel="One minus amplitude coherence",
       ylabel="Allowed error in each bin's energy")
finish(fig,name)
