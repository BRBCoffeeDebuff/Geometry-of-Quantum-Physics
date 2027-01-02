"""89T. Keep all launches. Separate Fourier taggers versus joint tests."""
from itertools import product
from common import np, save, figure, finish, blue, green, orange, gray

name = "pairarrival"
rng = np.random.default_rng(89020)
tol = 1e-9
pi = np.pi


def basis(d,L):
    return np.exp(-2j*pi*np.outer(np.arange(L)/L,np.arange(d)))/np.sqrt(L)


def joint(d):
    k = np.arange(d)
    labels = (k[:,None]+k).ravel()
    n = np.bincount(labels)
    return (labels==np.arange(2*d-1)[:,None])/np.sqrt(n[:,None]), n


def phase(z,a):
    return z*np.exp(1j*a*np.arange(len(z)))/np.sqrt(len(z))


def experiment(z,L,theta,rel=0.):
    d = len(z)
    V = basis(d,L)
    f,g = phase(z,theta),phase(z,theta+rel)
    q1,q2 = abs(V@f)**2,abs(V@g)**2
    W,n = joint(d)
    resolved = abs(W@np.kron(f,g))**2
    return q1@q2, resolved.sum(), (n@resolved)/L, (n@resolved)/d, np.max(q1)


def J(z,N):
    # Direct quadrature on a different mesh, no sum blocks.
    a = np.exp(2j*pi*np.outer(np.arange(N)/N,np.arange(len(z))))
    return np.mean(abs(a@z)**4)


def mixed(z,L,grid):
    d = len(z)
    t = 2*pi*np.arange(grid)/grid+.25
    a = np.array([phase(z,x) for x in t]).T
    b = np.array([np.kron(u,u) for u in a.T]).T
    rho = a@a.conj().T/grid
    same = b@b.conj().T/grid
    separate = np.kron(rho,rho)
    W,n = joint(d)
    X = basis(d,L)
    rows = np.array([np.kron(v,v) for v in X])
    coll = rows.conj().T@rows
    P = W.T@W
    def score(E,r):
        return np.sum(E.T*r).real
    # Only the effect is compared. The two output instruments need not agree.
    err = np.linalg.norm(coll-(W.T*(n/L))@W)
    assert err<tol and np.linalg.norm(rho-np.eye(d)/d)<tol
    assert abs(score(coll,separate)-1/L)<tol
    assert abs(score(P,separate)-(2*d-1)/d**2)<tol
    point = experiment(z,L,0)
    assert abs(score(coll,same)-point[0])<tol and abs(score(P,same)-point[1])<tol
    assert abs(score(np.kron(np.eye(d),np.eye(d)),same)-1)<tol
    return dict(d=d,L=L,grid=grid,defect=err,same=score(coll,same),fresh=score(coll,separate),
                joint_same=score(P,same),joint_fresh=score(P,separate),
                single_error=np.linalg.norm(rho-np.eye(d)/d))


def run(z,case):
    d = len(z)
    L = 2*d-1
    j = J(z,4*d+3)
    theta = .263
    c,p,w,b,peak = experiment(z,L,theta)
    ref = j/(L*d*d)
    D = (2*d**3+d)/3-j
    err = max(abs(c-ref),abs(b-j/d**3),abs(w-c),abs(J(z,2*d-1)-j)/d**3,
              abs(experiment(z,L,0)[0]-c),abs(experiment(z,L+7,theta)[0]*(L+7)/L-c))
    assert err<tol and D/d**3<=1-p+tol
    coarse = experiment(z,L-1,theta)[0]
    extra = 2*((z[-1]*z[0].conjugate())**2*np.exp(1j*(L-1)*theta)).real
    assert abs(coarse-(j+extra)/((L-1)*d*d))<tol
    return dict(d=d,case=case,L=L,collision=c,optimal_joint=p,flat_coupling=b,
                best_label_at_offset=peak,independent=1/L,alias=coarse,
                ideal_J=j,max_discrepancy=err)


trials,data,twirls,controls,jitter = [],[],[],[],[]
for d in range(2,9):
    rows = [run(np.array(q,dtype=complex),"sign") for q in product([-1,1],repeat=d)]
    trials.append(dict(d=d,profiles=len(rows),max_error=max(r["max_discrepancy"] for r in rows),
                       min_joint=min(r["optimal_joint"] for r in rows),
                       unit_joint=sum(1-r["optimal_joint"]<tol for r in rows)))
for d in (2,3,4,5,8,13,31):
    k,L = np.arange(d),2*d-1
    cases = dict(aligned=np.ones(d,complex),flip=np.where(k==d-1,-1.,1.),
                 bent=np.exp(1j*pi*(k/d)**2),uniform_phase=np.exp(.75j+.632j*k),
                 random=np.exp(2j*pi*rng.random(d)))
    for case,z in cases.items():
        data.append(run(z,case))
        if d<=8:
            for m in (L,2*L+1):
                twirls.append(dict(case=case,**mixed(z,L,m)))
    # A geometric progression is accepted perfectly without flat magnitudes.
    z = .8**k
    z = z*np.sqrt(d/(z@z))
    w = experiment(z,L,0)
    assert abs(w[1]-1)<tol
    W,n = joint(d)
    entangled = W[d-1].reshape(d,d)
    assert np.linalg.norm(entangled@entangled.T-np.eye(d)/d)<tol
    V = basis(d,L)
    c_ent = np.sum(abs(np.diag(V@entangled@V.T))**2)
    assert abs(c_ent-d/L)<tol
    controls.append(dict(d=d,geometric_pass=w[1],geometric_collision=w[0],
                         anti_diagonal_collision=c_ent,aligned_collision=data[-5]["collision"],anti_diagonal_pass=np.sum(abs(W@entangled.ravel())**2)))
    if d in (3,8,31):
        for case in ("aligned","flip"):
            z = cases[case]
            for r in np.linspace(0,pi,101):
                c,p,q,b,_ = experiment(z,L,.74,r)
                assert abs(c-q)<tol
                jitter.append(dict(d=d,case=case,relative_rad=r,collision=c,joint=p))


def detector(q,eta=.70,dark=.001,L=5):
    u = eta+(1-eta)*dark
    equal = eta**2*q+(u*u-eta**2)/L
    return np.array([(1-u)**2,u*(1-u),u*(1-u),equal,u*u-equal])


def simulate(z,n,shared):
    # Physical order. Start with a new hidden clock, calculate tag probabilities,
    # draw labels and missed events in each arm. No moment used to generate data.
    d,L = len(z),5
    V = basis(d,L)
    common = rng.uniform(0,2*pi,n)
    def draw(t):
        v = z[None,:]*np.exp(1j*np.outer(t,np.arange(d)))/np.sqrt(d)
        prob = abs(v@V.T)**2
        j = np.sum(rng.random((n,1))>prob.cumsum(axis=1),axis=1)
        return np.where(rng.random(n)<.70,j,np.where(rng.random(n)<.001,rng.integers(L,size=n),-1))
    a,b = draw(common),draw(common if shared else rng.uniform(0,2*pi,n))
    cat = np.select([(a<0)&(b<0),b<0,a<0,a==b],[0,1,2,3],default=4)
    return np.bincount(cat,minlength=5)


records,budget = [],[]
for n in (4000,40000):
    for shared in (True,False):
        predicted,observed = [],[]
        for z in (np.ones(3),np.array([1,1,-1])):
            q = experiment(z,5,0)[0] if shared else .2
            p = detector(q)
            counts = simulate(z,n,shared)
            assert counts.sum()==n and abs(p.sum()-1)<tol
            for j,event in enumerate(("none","A_only","B_only","same","different")):
                records.append(dict(n=n,shared=int(shared),last=int(z[-1]),event=event,
                                    predicted=p[j],count=counts[j],fraction=counts[j]/n,
                                    mc_se=np.sqrt(p[j]*(1-p[j])/n)))
            predicted.append(p[3])
            observed.append(counts[3]/n)
        budget.append(dict(n=n,shared=int(shared),nominal=predicted[0]-predicted[1],
                   simulated=observed[0]-observed[1],bias_pair=.014,
                   positive_if_above=.014+np.sqrt(np.log(200)/n),
                   discrepancy_if_above=.014+np.sqrt(np.log(400)/n)))
for label,rs in (("data",data),("twirl",twirls),("controls",controls),("jitter",jitter),
                 ("records",records),("budget",budget),("trials",trials)):
    save(name+"-"+label,rs)

fig,(a,b) = figure(name,"What remains when the launch time is hidden?",(10.3,3.94))
for panel,same,title in ((a,True,"A common origin"),(b,False,"A fresh origin for each photon")):
    idx = np.arange(5)
    for last,shift,col,tag in ((1,-.19,blue,"Aligned"),(-1,.19,orange,"Third phase reversed")):
        rows = [r for r in records if r["shared"]==same and r["n"]==4000 and r["last"]==last]
        panel.bar(idx+shift,[r["predicted"] for r in rows],.36,color=col,label=tag)
        panel.errorbar(idx+shift,[r["fraction"] for r in rows],
                       yerr=[2*r["mc_se"] for r in rows],fmt=".",color="#132f40",capsize=2)
    panel.set(title=title,ylim=(0,.51),xticks=idx,xticklabels=["Neither","A only","B only","Same","Different"])
    panel.set_xlabel("Tags per attempted pair")
a.set_ylabel("Probability per trigger")
a.legend(fontsize=8,loc="upper left")
finish(fig,name)
