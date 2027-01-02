"""89X. Binary time-averaged states and the information in one erasure."""
from math import comb
from itertools import product
from scipy.optimize import linprog
from common import np, save, figure, finish, blue, green, orange, gray
rng = np.random.default_rng(89024)
name = "oneomitted"
tol = 1e-9


def binomial(n):
    return np.array([comb(n,j)/2**n for j in range(n+1)])


def drop(n):
    # Remove a uniformly selected bit, conditional on S=s.
    M = np.zeros((n,n+1))
    j = np.arange(n)
    M[j,j] = (n-j)/n
    M[j,j+1] = (j+1)/n
    return M


def sharp(n):
    u,v = binomial(n),binomial(n-1)
    k = np.arange(n)
    left,right = np.cumsum(u)[:-1],np.cumsum(u[::-1])[-2::-1]
    E = (-1.)**k/v
    A = np.where(np.arange(n+1)[:,None]>k,left,-right)*E
    best = -1.
    for i in range(n-1):
        scores = u @ abs(A[:,[i]]-A[:,i+1:])
        if scores.max()>best:
            best,i0,j0 = scores.max(),i,i+1+int(np.argmax(scores))
    outer = np.max(4*left*right/v)
    assert best <= outer+tol
    g = A[:,i0]-A[:,j0]
    h = u*(-1.)**np.arange(n+1)*g
    assert max(abs(sum(h)),abs(sum(h[::2])),abs(sum(abs(drop(n)@h))-1))<tol
    assert abs(sum(abs(h))-best)<tol
    return best,outer,i0,j0


def lp(n):
    # Optimize over signed count perturbations, no gradient construction.
    # The auxiliary n entries dominate both signs of the erased histogram.
    T = drop(n)
    a = np.block([[T,-np.eye(n)],[-T,-np.eye(n)],
                  [np.zeros((1,n+1)),np.ones((1,n))]])
    b = np.r_[np.zeros(2*n),2.]
    eq = np.zeros((2,2*n+1))
    eq[0,:n+1:2] = 1
    eq[1,1:n+1:2] = 1
    best = 0.
    for mask in product([0.,1.],repeat=n):
        result = linprog(-np.r_[0.,mask,np.zeros(n)],A_ub=a,b_ub=b,
                         A_eq=eq,b_eq=[0.,0.],bounds=(None,None),method="highs")
        assert result.success
        best = max(best,-result.fun)
    return best


def adversary(n):
    assert n%2==0
    u,v = binomial(n),binomial(n-1)
    k = np.arange(n+1)
    p = u*(1+(-1.)**k*np.sign(k-n/2))
    erased = drop(n)@p
    total = sum(abs(p-u))/2
    delta = sum(abs(erased-v))/2
    err = abs(p[::2].sum()-.5)
    assert max(err,abs(p.sum()-1),abs(2*delta-u[n//2]),abs(2*total-1+u[n//2]))<tol
    return dict(N=n,full_TV=total,erased_TV=delta,ratio=total/delta,parity_error=err)


def blocks(n):
    # Build the projector after each omission by matching actual bit strings.
    target = binomial(n)
    strings = np.array(list(product([0,1],repeat=n)))
    vals = []
    for s in range(n+1):
        bits = strings[strings.sum(axis=1)==s]
        m = len(bits)
        Q = np.zeros((m,m))
        for j in range(n):
            same = bits[:,j,None]==bits[None,:,j]
            Q += same/same.sum(axis=1,keepdims=True)/n
        P = np.ones((m,m))/m
        eig = np.linalg.eigvalsh(Q-P)
        top = 0 if m==1 else 1/(n-1)
        assert abs(eig[-1]-top)<tol and eig[0]>-tol
        vals.append((bits,Q,P))
    for kind in ("random","broken","perfect","coherent_leakage"):
        masses = rng.dirichlet(np.ones(n+1)) if kind=="random" else target
        dist = failure = leakage = 0.
        er = np.zeros(n)
        for s,(bits,Q,P) in enumerate(vals):
            m = len(bits)
            r = np.ones(m)/np.sqrt(m)
            if kind=="random":
                r = rng.normal(size=m)+1j*rng.normal(size=m)
            elif m>1 and kind!="perfect":
                t = bits[:,0]-bits[:,0].mean()
                t /= np.linalg.norm(t)
                r = t if kind=="broken" else (r+.002*t)
            r = r/np.linalg.norm(r)
            rho = masses[s]*np.outer(r,r.conj())
            # Directly read each omitted total from the computational basis.
            for j in range(n):
                er += np.bincount(s-bits[:,j],weights=rho.diagonal().real,minlength=n)/n
            dist += abs(np.linalg.eigvalsh(rho-target[s]*P)).sum()/2
            failure += (rho*(np.eye(m)-Q)).sum().real
            leakage += (rho*(np.eye(m)-P)).sum().real
        assert leakage<=(n-1)/(n-2)*failure+tol
        assert np.max(abs(er-drop(n)@masses))<tol
        bound = abs(masses-target).sum()/2+np.sqrt(max(0.,(n-1)*failure/(n-2)))
        assert dist <= bound+tol
        checks.append(dict(N=n,case=kind,trace=dist,failure=failure,leakage=leakage,
                           direct_bound=bound,erased_error=abs(er-binomial(n-1)).sum()/2))


trials,data,examples,checks,budget = [],[],[],[],[]
for n in list(range(3,17))+[20,24,32,40,50,64,80,100,128,180,200,256]:
    K,outer,i,j = sharp(n)
    data.append(dict(N=n,K=K,unconstrained=outer,left_edge=i,right_edge=j))
    if n%2==0:
        ex = adversary(n)
        assert ex["ratio"]<=K+tol
        examples.append(ex)
    if n<=8:
        sol = lp(n)
        assert abs(sol-K)<1e-7
        trials.append(dict(N=n,linear_program=sol,edge_formula=K,error=abs(sol-K)))
        blocks(n)


def rounded(p,m):
    q = np.floor(p*m).astype(int)
    q[np.argsort(-(p*m-q),kind="stable")[:m-q.sum()]] += 1
    return q/m


n = 40
K = sharp(n)[0]
for m in (10000,100000,1000000):
    alpha = .0025
    bias = .0002
    def limit(p):
        q = rounded(p,m)
        return abs(q-p).sum()/2+np.sqrt((len(p)*np.log(2)-np.log(alpha))/(2*m))+bias
    total = limit(binomial(n))
    delta = limit(binomial(n-1))
    parity = abs(rounded(binomial(n),m)[::2].sum()-.5)+np.sqrt(np.log(2/alpha)/(2*m))+bias
    beta = -np.expm1(np.log(alpha)/m)+bias
    leak = np.sqrt(beta*(n-1)/(n-2))
    budget.append(dict(N=n,blocks_each=m,K=K,erased=delta,full=total,parity=parity,sym_failure=beta,
                       earlier_data=min(1,leak+parity+K*delta),with_total=min(1,leak+total)))
for tag,rows in (("data",data),("trials",trials),("examples",examples),("checks",checks),("budget",budget)):
    save(name+"-"+tag,rows)
fig,(a,b) = figure(name,"One missing frequency can hide a global difference",(10.5,3.9))
n = 40
k = np.arange(n+1)
p = binomial(n)
q = p*(1+(-1.)**k*np.sign(k-n/2))
a.plot(k,p,"o-",ms=3.6,color=blue,label="Shared clock")
a.bar(k,q,width=.68,color=orange,alpha=.74,label="Same parity, altered totals")
a.set(xlabel="Number in the higher line",ylabel="Probability",xlim=(9,31),title="40 photons, central counts")
a.legend(fontsize=8,loc="upper left")
x = [r["N"] for r in examples]
b.plot(x,[r["full_TV"] for r in examples],"o-",ms=4,color=orange,label="All photons")
b.plot(x,[r["erased_TV"] for r in examples],"o-",ms=4,color=blue,label="Any one omitted")
b.set(xlabel="Photon count (log scale)",ylabel="Trace distance",ylim=(0,.52),title="The same construction at larger sizes")
b.set_xscale("log")
b.legend(fontsize=8,loc="center right")
finish(fig,name)
