"""89H. Interferometric work scans, direct endpoint measurements and phase controls."""
from math import ceil, log
from common import np, save, figure, finish, blue, orange, green

name = "delaywork"
pi = np.pi
results, hist, scans, tests, trials = [], [], [], [], []


def state(p,s):
    return np.sqrt(p)*np.exp(1j*np.arange(len(p))*s)


def converter(p,phases,offset):
    # Isometric coordinates from a complete QR basis. Include all d outputs.
    d = len(p)
    q,_ = np.linalg.qr(np.array([state(p,s) for s in phases]).T,mode="complete")
    u = q.conj().T
    ein = d-1-np.arange(d)
    eout = d-1+offset*(np.arange(d)>=len(phases))
    assert np.linalg.norm(u.conj().T@u-np.eye(d))<1e-11
    return u,ein,eout


def read(ops,v,t):
    # Recombine the two delayed paths directly in two reference quadratures.
    s,hi,hf = ops
    left = np.exp(-1j*np.outer(t,hf))*(s@v)
    right = (np.exp(-1j*np.outer(t,hi))*v)@s.T
    minus = np.sum(abs((left-right)/2)**2,axis=1)
    rotated = np.sum(abs((left+1j*right)/2)**2,axis=1)
    return (1-2*minus)+1j*(1-2*rotated)


def energy(ops,p,digits=None):
    # Measure the input first, then propagate that eigenstate and read the output.
    s,hi,hf = ops
    probs = {}
    for i,v in enumerate(np.eye(len(p))):
        post = s@v
        for j,w in enumerate(abs(post)**2):
            delta = hf[j]-hi[i]
            if digits is not None:
                delta = round(delta,digits)
            probs[delta] = probs.get(delta,0.)+w*p[i]
    assert abs(sum(probs.values())-1)<1e-11 and min(probs)>=0
    return probs


def missed(h):
    return sum(v for y,v in h.items() if abs(y-round(y))>1e-9)


def characteristic(h,t):
    return np.exp(1j*np.outer(t,list(h)))@np.array(list(h.values()))


delays = np.linspace(0,4*pi,257)
for tag,p in [("two",np.ones(2)/2),("three",np.ones(3)/3),("seven",np.ones(7)/7),
              ("uneven",np.array([.53,.22,.16,.09]))]:
    d = len(p)
    starts = 2*pi*np.arange(d)/d
    ideal = np.exp(1j*np.outer(delays,np.arange(d)))@p
    for r in range(1,d+1):
        for eta in (.5,.21):
            ops = converter(p,starts[:r],eta)
            h = energy(ops,p)
            direct = np.array([read(ops,state(p,s),delays) for s in starts])
            x = np.stack([state(p,s) for s in starts[:r]],axis=1)
            proj = x@np.linalg.pinv(x)
            pred = 1-p@np.diag(proj).real
            err = np.max(abs(direct[:r]-ideal))
            dep = np.max(abs(direct.mean(axis=0)-characteristic(h,delays)))
            assert max(err,dep,abs(missed(h)-pred))<1e-11
            if tag!="uneven":
                assert abs(pred-(1-r/d))<1e-11
            turn = (1-direct[:,128].real)/2
            assert abs(turn.mean()-np.sin(pi*eta)**2*missed(h))<1e-11
            results.append(dict(case=tag,settings=r,offset=eta,missed=missed(h),
                                sharp=pred,scan_error=err,dephasing_error=dep,
                                withheld=turn[r] if r<d else "",averaged=turn.mean()))
            if r==1 and eta==.5:
                for w,q in h.items():
                    hist.append(dict(case=tag,work=w,sequential=q,
                                     inferred=p[int(w)] if int(w)==w and int(w)<d else 0.))
                if d==3:
                    for i,t in enumerate(delays):
                        scans.append(dict(delay_turns=t/(2*pi),whole=ideal[i].real,
                                          observed=direct[0,i].real,observed_y=direct[0,i].imag,
                                          dephased=direct[:,i].mean().real,
                                          sequential=characteristic(h,[t])[0].real))

# With gain errors, test clustering and attain the budget on an orthogonal menu.
for d in (3,7):
    p = np.ones(d)/d
    full = 2*pi*np.arange(d)/d
    ops = converter(p,[0.],.5)
    for case,angles in (("cluster",.001*np.arange(d)),("spread",full)):
        base = np.stack([state(p,s) for s in angles])
        warn = np.array([(1-read(ops,v,[2*pi])[0].real)/2 for v in base])
        tests.append(dict(case=case,d=d,probed=d,max_warning=max(warn),
                          mean_warning=warn.mean(),fractional=missed(energy(ops,p)),
                          min_singular=np.linalg.svd(base,compute_uv=False)[-1]))
    for r in (1,2,d):
        eta = .25
        budget = .012
        v = np.stack([state(p,s) for s in full]).T
        lam = np.ones(d)
        lam[:r] = budget/np.sin(pi*eta)**2
        s = np.vstack((np.sqrt(1-lam)[:,None]*v.conj().T,np.sqrt(lam)[:,None]*v.conj().T))
        ops = (s,d-1-np.arange(d),d-1+np.repeat([0.,eta],d))
        assert np.linalg.norm(s.conj().T@s-np.eye(d))<1e-11
        warn = np.array([(1-read(ops,col,[2*pi])[0].real)/2 for col in v[:,:r].T])
        f = missed(energy(ops,p))
        assert max(abs(warn-budget))<1e-11 and abs(f-lam.mean())<1e-11
        tests.append(dict(case="budget",d=d,probed=r,max_warning=max(warn),
                          mean_warning=warn.mean(),fractional=f,min_singular=1.))

# Random unitary targets also test a signed and a coherent initial phase.
diagnostics = []
rng = np.random.default_rng(8908)
for d in (2,3,7):
    for j in range(10):
        u,_ = np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))
        hi = d-1-np.arange(d)
        hf = d-1+rng.uniform(0,2,d)
        p = rng.dirichlet(np.ones(d))
        ops = u,hi,hf
        direct = np.mean([read(ops,state(p,2*pi*k/d),delays) for k in range(d)],axis=0)
        clean = max(abs(direct-characteristic(energy(ops,p),delays)))
        rounded = max(abs(direct-characteristic(energy(ops,p,9),delays)))
        diagnostics.append(dict(d=d,trial=j,rounded_error=rounded,retained_error=clean))
        assert clean<1e-11
assert max(row["rounded_error"] for row in diagnostics)>1e-11
save(name+"-precision",diagnostics)

for bias in (.0,.02,.10):
    trials.append(dict(d=3,bias=bias,threshold=1/3,
                       n=ceil(log(20)/(2*(1/3-bias)**2)),
                       n_zero_for_one_percent=ceil(log(.05)/log(.995))))
for tag,tab in (("data",results),("histogram",hist),("scan",scans),
                ("controls",tests),("trials",trials)):
    save(name+"-"+tag,tab)

fig,(a,b) = figure(name,"The same phase scan can hide fractional energy changes",(11,4.25))
a.plot(delays/(2*pi),[s["whole"] for s in scans],lw=3.2,color=blue,label="Whole steps")
a.plot(delays[::12]/(2*pi),[s["observed"] for s in scans[::12]],"o",ms=4,
       color=orange,label="Coherent scan")
a.plot(delays/(2*pi),[s["dephased"] for s in scans],ls="--",color=green,
       label="Randomized start")
a.set(xlabel="Delay in turns",ylabel="Real part of the overlap",xlim=(0,2),
      title="One starting phase conceals the change",ylim=(-.55,1.44))
a.legend(loc="upper center",fontsize=9,ncol=2)
v = [h for h in hist if h["case"]=="three"]
x = np.array([h["work"] for h in v])
b.bar(x-.09,[h["inferred"] for h in v],width=.18,color=blue,label="From the coherent scan")
b.bar(x+.09,[h["sequential"] for h in v],width=.18,color=orange,label="Two energy measurements")
b.set(xlabel="Energy increase in calibrated units",ylabel="Probability",xticks=x,
      title="Two thirds land halfway between steps",ylim=(0,.445))
b.legend(fontsize=9,loc="upper center")
finish(fig,name)
