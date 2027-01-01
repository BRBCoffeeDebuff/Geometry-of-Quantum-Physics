"""One unknown qubit. Compare positive effects with an independent angle grid LP."""
from scipy.optimize import linprog
from common import np, save, figure, finish, blue, orange, green, gray

name = "pursemeter"
rng = np.random.default_rng(81015)


def meter(d, a):
    u, c = 1-2*a, 1-2*d
    if c <= u:
        # off-diagonal response can vanish even at the exact midpoint
        knots = [(u, 1., 1., c/u if u else 0.)]
    else:
        p = (1-c*c)/(1-u*u)
        knots = [(r, w, w*(r/c)**2, w*r/c) for r,w in [(1.,1-p),(u,p)]]
    effects, values = [], []
    for r, w, b, k in knots:
        for s in [-1,1]:
            effects.append(.5*np.array([[w,s*k],[s*k,b]]))
            values.append(.5*(1+s*r))
    return np.array(values), np.array(effects)


def grid(d, a, n):
    # Bloch directions, no calibration symmetry, no choice of estimator shape.
    values = np.array([0,a,1-a,1])
    x = np.tile(np.cos(2*np.pi*np.arange(n)/n),len(values))
    z = np.tile(np.sin(2*np.pi*np.arange(n)/n),len(values))
    m = np.repeat(2*values-1,n)
    band = np.repeat([0,1,1,0],n)
    result = linprog(-band*(1+x), A_eq=[np.ones(len(x)),x,z,m*z],
                     b_eq=[1,0,0,1-2*d],bounds=(0,None),
                     options={"primal_feasibility_tolerance":1e-10,
                              "dual_feasibility_tolerance":1e-10})
    assert result.success
    return -result.fun


def check(d, a):
    q,E = meter(d,a)
    s = np.array([[1,1],[1,-1],[np.sqrt(2),0],[0,np.sqrt(2)]])/np.sqrt(2)
    U,_ = np.linalg.qr(rng.normal(size=(2,2))+1j*rng.normal(size=(2,2)))
    E = U@E@U.conj().T
    assert np.linalg.eigvalsh(E).min() > -1e-11
    assert np.max(abs(E.sum(0)-np.eye(2))) < 1e-11
    prob = np.einsum("si,kij,sj->sk",(s@U.T).conj(),E,s@U.T).real
    assert np.max(abs(prob@q-[1-d,d,.5,.5])) < 1e-11
    band = ((q>=a-1e-14)&(q<=1-a+1e-14)).astype(float)
    val = prob@band
    moment = prob@(q*(1-q))
    bound = min(1.,d*(1-d)/(a*(1-a)))
    assert abs(val[2]-bound) < 1e-11 and moment[2]<=d*(1-d)+1e-11
    for i,y in enumerate(q):
        effects.append(dict(error=d,edge=a,index=i,q=y,
                            **dict(zip(["P_north","P_south","P_target","P_orthogonal"],prob[:,i]))))
    return dict(error=d,edge=a,bound=bound,reached=val[2],other=val[3],
                target_moment=moment[2],moment_cap=d*(1-d)), q, prob, band


data, effects, grids, trials = [], [], [], []
for a in [.25,.125,.375,.5]:
    for d in [.05,.01,.2,0.,a,.5]:
        row,q,P,event = check(d,a)
        data.append(row)
        for n in [32,128,512,2048]:
            score = grid(d,a,n)
            gap = row["bound"]-score
            grids.append(dict(edge=a,error=d,directions=n,LP=score,gap=gap))
            assert gap > -1e-8
        assert abs(gap)<.0002
        for n in [10000,400000]:
            samples = [rng.multinomial(n,np.maximum(0,p)/np.maximum(0,p).sum()) for p in P]
            means = np.array(samples)@q/n
            tail = samples[2]@event/n
            err = .5*(1-means[0]+means[1])
            trials.append(dict(edge=a,error=d,per_input=n,observed_error=err,
                               band=tail,absolute_difference=abs(row["bound"]-tail)))
            if n==400000:
                assert abs(row["bound"]-tail)<.006 and abs(err-d)<.006

save(name+"-data",data)
save(name+"-effects",effects)
save(name+"-grid",grids)
save(name+"-trials",trials)
print("Max fine LP gap",max(abs(r["gap"]) for r in grids if r["directions"]==2048))
print(trials[1])

# Deterministic informed, two-copy and asymmetric controls
tests = []
for model in ["projective","informed","two copies","unbounded","asymmetric"]:
    for p in [0.,.5,1.]:
        probs, q = {
            "projective": ([1-p,p],[0,1]),
            "informed": ([1],[p]),
            "two copies": ([(1-p)**2,2*p*(1-p),p*p],[0,.5,1]),
            "unbounded": ([.5,.5*(1-p),.5*p],[.5,-.5,1.5]),
            "asymmetric": ([1-p,p],[.10,1])}[model]
        probs,q = np.array(probs),np.array(q)
        tests.append(dict(model=model,p=p,mean=probs@q,
                          band=probs@((q>=.25)&(q<=.75)),moment=probs@(q*(1-q))))
save(name+"-controls",tests)

fig,(left,right) = figure(name,"Can a single qubit announce a fractional payment?",(10.6,4.05))
ds = np.linspace(0,.25,501)
for a,color in zip([.125,.25,.5],[green,blue,orange]):
    label = f"{a:g} to {1-a:g}" if a<.5 else "Exactly half"
    left.plot(ds,np.minimum(1,ds*(1-ds)/(a*(1-a))),color=color,label=label)
    sub = [r for r in grids if r["directions"]==2048 and r["edge"]==a and r["error"]<=.25]
    left.scatter([r["error"] for r in sub],[r["LP"] for r in sub],color=color,s=17)
left.set(xlabel="Mean error at the two poles",ylabel="Largest probability on the balanced input",
         title="Continuous curves and grid optima",ylim=(-.04,1.06))
left.legend(fontsize=8,loc="lower right")
x = np.array([r["q"] for r in effects[:4]])
for i,(key,lab,col) in enumerate(zip(["P_north","P_target","P_south"],
              ["North","Balanced","South"],[orange,blue,green])):
    right.bar(x+(i-1)*.064,[r[key] for r in effects[:4]],.062,label=lab,color=col)
right.set(xticks=[0,.25,.75,1],xlabel="Meter fraction",ylabel="Probability",
          title="A meter reaching the limit at 5% error",ylim=(0,1))
right.legend(fontsize=8,loc="upper center")
finish(fig,name)
