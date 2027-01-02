"""89W. Random pairs, coherent sum sectors and a finite prediction check."""
from common import np, save, figure, finish, blue, green, orange, gray
from itertools import product
name = "randompair"
rng = np.random.default_rng(89023)
tol = 1e-9


def counts(d,n):
    a = np.array([1.])
    for _ in range(n):
        a = np.convolve(a,np.ones(d)/d)
    return a


def trace(a):
    return np.sum(abs(np.linalg.eigvalsh(a)))/2


def pair(d,rho):
    k = np.arange(d)
    s = (k[:,None]+k).ravel()
    sizes = np.bincount(s)
    same = s[:,None]==s
    target = same/d**2
    w = (s==np.arange(2*d-1)[:,None])/np.sqrt(sizes[:,None])
    t = sizes/d**2
    p = np.bincount(s,weights=np.diag(rho).real)
    a = np.diag(w@rho@w.T).real
    e = np.maximum(0.,p-a)
    # A different implementation of the time average by quadrature.
    errors = []
    for m in (2*d-1,4*d+1):
        v = np.exp(2j*np.pi*np.outer(np.arange(m)/m,s))
        avg = rho*(v.T@v.conj()/m)
        errors.append(np.linalg.norm(avg-rho*same))
    distance = trace(avg-target)
    low = .5*(np.sum(abs(a-t))+e.sum())
    upper = .5*np.sqrt((p-t)**2+4*t*e).sum()
    simple = np.sum(abs(p-t))/2 + np.sqrt(e.sum())
    assert max(errors)<tol and low-tol<=distance<=upper+tol<=simple+2*tol
    z = k/(d-1)-.5
    return dict(eps=e.sum(),mean=np.dot(p,np.linspace(-.5,.5,len(p))),
                raw_cross=np.diag(rho).real@np.kron(z,z),distance=distance,
                low=low,high=upper,simple=simple,quad_error=max(errors))


def small(d,n):
    # All input blocks here are permutation symmetric. No time average yet.
    indices = np.array(list(product(range(d),repeat=n)))
    s = indices.sum(axis=1)
    z = np.arange(d)/(d-1)-.5
    total = n*(d-1)//2
    def unit(w):
        return w/np.linalg.norm(w)
    # Equal superposition in each occupied total.
    states = dict(aligned=unit(np.ones(len(s))),fixed=unit((s==total).astype(float)),
                  residue=unit((s%d==0).astype(float)))
    sign = np.exp(1j*rng.uniform(0,2*np.pi,len(s)))
    # A symmetric, generally non-Hankel amplitude on occupation histograms.
    _,hist = np.unique(np.sort(indices,axis=1),axis=0,return_inverse=True)
    states["correlated"] = unit(sign[hist])
    c = counts(d,n)
    assert np.max(abs(c-np.bincount(s)/d**n))<tol
    pfull = np.bincount(s,weights=abs(states["residue"])**2)
    assert abs(np.sum(abs(pfull-c))/2-(1-1/d))<tol
    for size in range(1,n):
        mat = states["residue"].reshape(d**size,-1)
        # Within each total row amplitudes coincide. Compare every diagonal
        # and all within-sector coherences using row norms and differences.
        labels = indices[::d**(n-size),:size].sum(axis=1)
        means = np.unique(labels,return_index=True)[1]
        err = max(np.max(abs(np.sum(abs(mat)**2,axis=1)-1/d**size)),
                  np.max(abs(mat-mat[means[labels]])))
        assert err<tol
        marginal.append(dict(d=d,N=n,observed=size,largest_entry_error=err,
                             whole_TV=1-1/d,p_correct_equal_priors=1-1/(2*d)))
    for label,w in states.items():
        m = w.reshape(d*d,-1)
        obs = pair(d,m@m.conj().T)
        if label=="fixed":
            rest = counts(d,n-2)
            sums = np.arange(2*d-1)
            pn = counts(d,2)*np.array([rest[total-j] if 0<=total-j<len(rest) else 0 for j in sums])/c[total]
            assert abs(obs["distance"]-np.sum(abs(pn-counts(d,2)))/2)<tol
        if label in ("aligned","residue"):
            assert obs["distance"]<tol
        data.append(dict(d=d,N=n,case=label,**obs))
        pred = predictive(d,n,abs(w)**2)
        A,limit = finite(n,obs["eps"],obs["raw_cross"])
        assert pred[0]<=A+tol and obs["distance"]<=limit+tol
        prefixes.append(dict(d=d,N=n,case=label,W=pred[0],bound=A,
                   movement=pred[1],movement_bound=.5/np.sqrt(n//2),martingale_error=pred[2]))
    # Identical diagonal frequencies but incoherent within each sum.
    data.append(dict(d=d,N=n,case="dephased",**pair(d,np.eye(d*d)/d**2)))
    parts = [unit(np.exp(t*z)) for t in (-2.,2.)]
    blend = sum(np.outer(np.kron(x,x),np.kron(x,x)) for x in parts)/2
    alt = pair(d,blend)
    assert abs(alt["mean"])<tol and alt["eps"]<tol and alt["raw_cross"]>.01
    data.append(dict(d=d,N=n,case="tilt_mixture",**alt))


def predictive(d,n,pi):
    # Direct prediction after every prefix, skipping zero-mass histories only.
    w = change = error = variance_spent = 0.
    for m in range(1,n//2+1):
        q = pi.reshape(d**m,d,d,-1).sum(axis=3)
        t = q.sum(axis=(1,2))
        p = np.divide(q.sum(axis=2),t[:,None],out=np.zeros((len(t),d)),where=t[:,None]>0)
        wt = q.sum(axis=2)
        after = np.divide(q,wt[:,:,None],out=np.zeros_like(q),where=wt[:,:,None]>0)
        error = max(error,abs((wt[:,:,None]*after).sum(axis=1)-p*t[:,None]).max())
        cdf = p.cumsum(axis=1)[:,:-1]
        diff = after.cumsum(axis=2)[:,:,:-1]-cdf[:,None,:]
        w += t@abs(cdf-np.arange(1,d)/d).mean(axis=1)
        change += (wt*abs(diff).mean(axis=2)).sum()
        variance_spent += (wt*(diff**2).mean(axis=2)).sum()
    assert error<tol and variance_spent<=.25+tol
    l = n//2
    assert change/l<=.5/np.sqrt(l)+tol
    return w/l,change/l,error


def finite(n,eps,c):
    L = n//2
    delta = np.sqrt(max(0.,eps))
    A = 4*delta+1/np.sqrt(L)+np.sqrt(max(c,0)+1/(4*(n-L)))
    b = 2*A+.5/np.sqrt(L)
    h = (b/4)**(1/3)
    return A,min(1.,3*delta+4*h*h+2*b/h)


data,marginal,prefixes,checks,scales,budget = [],[],[],[],[],[]
for d,n in ((2,6),(3,6),(4,5),(3,7),(7,5)):
    small(d,n)
for d in (2,3,5,7):
    k = np.arange(d)
    s = (k[:,None]+k).ravel()
    for n in range(8):
        masses = rng.dirichlet(np.ones(2*d-1))
        pure = np.zeros((d*d,d*d),complex)
        incoherent = np.zeros_like(pure)
        for j,m in enumerate(masses):
            sel = np.flatnonzero(s==j)
            u = np.ones(len(sel))/np.sqrt(len(sel))
            v = rng.normal(size=len(sel))+1j*rng.normal(size=len(sel))
            v = v/np.linalg.norm(v)
            alpha = np.vdot(u,v)
            b = v-alpha*u
            pure[np.ix_(sel,sel)] = m*np.outer(v,v.conj())
            incoherent[np.ix_(sel,sel)] = m*(abs(alpha)**2*np.outer(u,u)+np.outer(b,b.conj()))
        a,q = pair(d,pure),pair(d,incoherent)
        # The pure block gives the upper endpoint, diagonal separation the lower.
        checks.append(dict(d=d,run=n,top=abs(a["distance"]-a["high"]),
                           bottom=abs(q["distance"]-q["low"]),
                           same_record=abs(a["eps"]-q["eps"])))
        assert max(list(checks[-1].values())[2:])<tol
for n in (10**k for k in range(2,13)):
    for eps,c in ((0.,0.),(1e-10,1e-8),(1e-6,.001)):
        A,b = finite(n,eps,c)
        # Exact pair law for a Dicke string with half of each label.
        exact = 1/(2*(n-1))
        if not eps:
            assert exact<=b
        scales.append(dict(N=n,eps=eps,positive_cross=c,W_bound=A,trace_bound=b,
                           exact_balanced_binary_if_zero=exact if not eps else ""))
for n in (5000,50000,500000):
    t = counts(3,2)
    c = np.floor(t*n).astype(int)
    c[np.argsort(-(t*n-c),kind="stable")[:n-sum(c)]] += 1
    radius = np.sqrt(np.log(32/.005)/(2*n))
    eps = -np.expm1(np.log(.005)/n)+.0005
    v = np.sum(abs(t-c/n))/2
    budget.append(dict(N_trials=n,counts=" ".join(map(str,c)),observed_TV=v,TV_radius=radius,
                  bias=.0005,rejection_upper=eps,trace_upper=v+radius+.0005+np.sqrt(eps)))
classes = []
for d,n in ((2,5),(3,4),(4,3),(5,8),(8,11)):
    # Map total probabilities to the reduced sum distribution by
    # counting all completions of each prefix sum.
    full,less = counts(d,n),counts(d,n-1)
    k = np.arange(len(full))
    M = np.zeros((len(less),len(full)))
    for s in range(len(less)):
        M[s,s:s+d] = less[s]/(d*full[s:s+d])
    rank = np.linalg.matrix_rank(M,tol=1e-12)
    assert len(full)-rank==d-1
    vertices = np.array([d*full*(k%d==j) for j in range(d)])
    assert np.linalg.norm(M@vertices.T-less[:,None])<tol
    assert np.max(abs(abs(vertices-full).sum(axis=1)/2-(1-1/d)))<tol
    mix = rng.dirichlet(np.ones(d))
    example = mix@vertices
    back = np.bincount(k%d,weights=example)
    assert np.max(abs(back-mix))<tol
    # Exact connectivity by unit transfers, independently of rank calculation.
    sites = list(product(range(d),repeat=n)) if d**n<=1000 else []
    components = ""
    if sites:
        left = set(sites)
        components = 0
        while left:
            w = left.pop()
            s = sum(w)
            stack = [w]
            components += 1
            while stack:
                w = stack.pop()
                assert sum(w)==s
                for i in range(n):
                    for j in range(n):
                        if i!=j and w[i]>0 and w[j]<d-1:
                            v = list(w)
                            v[i] -= 1
                            v[j] += 1
                            a = tuple(v)
                            if a in left:
                                left.remove(a)
                                stack.append(a)
        assert components==len(full)
    classes.append(dict(d=d,N=n,sums=len(full),components=components,rank=rank,
                free_dimension=len(full)-rank,max_trace=1-1/d,recovery_error=max(abs(back-mix))))
save(name+"-classes",classes)
for tag,rows in (("data",data),("marginals",marginal),("prefix",prefixes),
                 ("trials",checks),("size",scales),("budget",budget)):
    save(name+"-"+tag,rows)
fig,(a,b) = figure(name,"An entire run can hide a constraint from every smaller sample",(10.45,3.84))
d,n = 3,7
for ax,m,txt in ((a,6,"Any six of seven photons"),(b,7,"All seven photons")):
    p = counts(d,m)
    x = np.arange(len(p))
    alt = p if m<n else p*d*(x%d==0)
    ax.bar(x-.19,p,.38,color=blue,label="Shared clock")
    ax.bar(x+.19,alt,.38,color=orange,label="Total divisible by three")
    ax.set(xlabel="Sum of the frequency indices",title=txt,ylim=(0,.57))
    ax.set_xticks(x[::2])
a.set_ylabel("Probability")
a.legend(fontsize=9)
finish(fig,name)
