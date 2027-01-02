"""90B. Number-state optics, separate graph calculation, and a test-vector LP."""
from math import sqrt
from scipy.stats import beta
from scipy.optimize import linprog
from common import np, save, figure, finish, blue, orange, green, gray

name = "shiftflags"
rng = np.random.default_rng(90002)
tol = 1e-9
tables, optics, controls, precision, trials, sims = [],[],[],[],[],[]


def schedule(d):
    w = np.r_[1.5,1/np.arange(1,d-1),0.]
    return w/(2*w.sum()-w[0])


def graph(n,p):
    i = np.arange(n)
    W = p[abs(i[:,None]+i-(n-1))]
    return (np.diag(W.sum(axis=1))-W)/2


def sector(d,s):
    return [a*d+(s-a) for a in range(d) if 0<=s-a<d]


def optical(d,r,wrap=False):
    # Propagate two bosonic creation operators. Each row is an unordered
    # Fock configuration of the two output modes (port, absolute line).
    modes = {}
    for a in range(d):
        for j in range(d):
            b = (j+r)%d if wrap else j+r
            for portA in (0,1):
                for portB in (0,1):
                    pair = tuple(sorted([(portA,a),(portB,b)]))
                    if pair not in modes:
                        modes[pair] = np.zeros(d*d)
                    modes[pair][a*d+j] += (-1)**portB*(sqrt(2) if pair[0]==pair[1] else 1)/2
    M = np.array(list(modes.values()))
    assert np.linalg.norm(M.T@M-np.eye(d*d),ord=2)<tol
    valid = set(range(d)) if wrap else set(range(d)) & set(range(r,d+r))
    different = np.array([p!=q for (p,a),(q,b) in modes])
    flag = np.array([p!=q and a in valid and b in valid for (p,a),(q,b) in modes])
    return M[flag].T@M[flag], M[different].T@M[different]


def test_bound(d):
    # Evaluate the Rayleigh quotient on n=2 antisymmetry and on centered
    # quadratics. Only an upper bound: other input states can be worse.
    c = np.zeros((d-1,d-1))
    c[0,0] = 1
    r = np.arange(1,d-1,dtype=float)
    for n in range(3,d+1):
        k = np.maximum(n-r,0)
        c[n-2,1:] = 30*r*r*k*(k*k-1)/(n*(n*n-1)*(n*n-4))
    dual = (1/np.arange(6,d+4))@c[1:,1:]
    if d>2:
        assert np.max(dual-1.5*r/(r+1))<tol
    cost = np.r_[1.,np.full(d-2,2.)]
    ans = linprog(cost,A_ub=-c,b_ub=-np.ones(d-1),bounds=(0,None),method="highs")
    assert ans.success
    return 1/ans.fun


for d in (2,3,4,5,6,7,9,12,16,24,32,48,64,96,128):
    p = schedule(d)
    u = np.r_[np.ones(d-1)/(2*d-3),0.]
    bound = test_bound(d)
    upper = 1/(1+4/3*sum(1/np.arange(6,d+4)))
    assert p[0]<=bound+1e-7 and bound<=upper+1e-7
    actual,uniform = 1.,1.
    for n in range(2,d+1):
        A = graph(n,p)
        w = np.linalg.eigvalsh(A)
        assert abs(w[0])<tol and abs(w[1]-p[0])<tol
        actual = min(actual,w[1])
        uniform = min(uniform,np.linalg.eigvalsh(graph(n,u))[1])
        if n>=3:
            x = (np.arange(n)-(n-1)/2)**2
            x -= x.mean()
            assert np.linalg.norm(A@x-p[0]*x)/np.linalg.norm(x)<tol
        if d in (5,9,128):
            trials.append(dict(d=d,n=n,gap=w[1],target=p[0],largest=w[-1]))
    assert abs(uniform-1/(2*d-3))<tol
    tables.append(dict(lines=d,uniform=uniform,harmonic=actual,
                finite_upper=bound,analytic_upper=upper))
best5 = np.array([5,4,2,0,0])/17
assert abs(min(np.linalg.eigvalsh(graph(n,best5))[1] for n in range(2,6))-5/17)<tol

for d in (2,3,4,5,7,9):
    for label,weights in ([("harmonic",schedule(d)),("five",best5)] if d==5
                          else [("harmonic",schedule(d))]):
        E,A,W,H = [np.zeros((d*d,d*d)) for _ in range(4)]
        for r in range(2-d,d-1):
            pair,all_coinc = optical(d,r)
            wrapped,_ = optical(d,r,wrap=True)
            E += weights[abs(r)]*pair
            A += weights[abs(r)]*all_coinc
            W += weights[abs(r)]*wrapped
        for s in range(2*d-1):
            ix = sector(d,s)
            H[np.ix_(ix,ix)] = graph(len(ix),weights)
        err = np.linalg.norm(H-E,2)
        phase = 1.26
        z = np.exp(1j*phase*np.arange(d))/sqrt(d)
        v = np.kron(z,z)
        def score(Q):
            return np.vdot(v,Q@v).real
        # A fully distinguishable partner deletes exchange interference.
        dist = sum(weights[abs(r)]*((d-abs(r))/d)**2/2 for r in range(2-d,d-1))
        broken = np.kron(z,z)
        broken[0] *= -1
        singleton = np.vdot(broken,E@broken).real
        assert abs(singleton)<tol
        broken = v.copy()
        broken[1] *= -1
        phase_score = np.vdot(broken,E@broken).real
        assert abs(score(E))<tol and err<tol and phase_score>tol
        assert abs(np.linalg.eigvalsh(E)[2*d-1]-weights[0])<tol
        optics.append(dict(d=d,law=label,literal_gap=np.linalg.eigvalsh(E)[2*d-1],
             matrix_residual=err,aligned=score(E),fully_dephased=E.trace()/d**2,
             reversed_component=phase_score,singleton_flip=singleton))
        if d>=3:
            v2 = np.zeros(d*d)
            v2[sector(d,2)] = [1,-2,1]
            v2 /= np.linalg.norm(v2)
            zero = optical(d,0)[0]
            assert abs(v2@zero@v2)<tol and score(A)>tol and score(W)>tol
            controls.append(dict(d=d,law=label,no_shift_missed=v2@zero@v2,
                with_shifts=v2@E@v2,unfiltered_false=score(A),
                wrapped_false=score(W),distinguishable_false=dist))
        if d==3:
            for state,q in [("aligned",0.),("dephased",E.trace()/d**2)]:
                m = 100000
                tags = (rng.random((m,2))<.7).sum(axis=1)
                flags = (tags==2)&(rng.random(m)<q)
                sims.append(dict(state=state,attempts=m,zero=sum(tags==0),
                    one=sum(tags==1),two_other=sum(tags==2)-sum(flags),flags=sum(flags),
                    expected_flags=m*.49*q,standard_deviation=sqrt(m*.49*q*(1-.49*q))))
# Independent histogram plus flag measurement. Use a one-sided exact upper
# limit on all recorded flags; false positive flags only increase this bound.
N = 7
m = 100000
law = np.ones(1,dtype=int)
for _ in range(N):
    law = np.convolve(law,np.ones(3,dtype=int))
p = law/3**N
seen = np.floor(p*m).astype(int)
seen[np.argsort(-(m*p-seen),kind="stable")[:m-seen.sum()]] += 1
V = sum(abs(seen/m-p))/2+sqrt((len(p)*np.log(2)-np.log(.005))/(2*m))+.0002
for k in (0,1,3,5,10,20,50):
    obs = beta.ppf(.995,k+1,m-k)
    e = (obs+.00002)/(.49*schedule(3)[0])
    bound = V+sqrt(3*N*(N-1)*e/(2*(N+1)))
    precision.append(dict(flags=k,measured_limit=obs,pair_leakage=e,
                          histogram=V,event_error=bound,exclude_tenth=int(bound<.10)))
for suffix,rows in (("data",tables),("optics",optics),("controls",controls),
                   ("budget",precision),("trials",trials),("records",sims)):
    save(name+"-"+suffix,rows)

fig,(a,b) = figure(name,"Two output ports can reveal a phase error",(10.8,3.95))
for key,color,lab in (("finite_upper",gray,"Upper bound for any schedule"),
                      ("harmonic",blue,"Inverse-distance shifts"),("uniform",orange,"Uniform shifts")):
    a.plot([r["lines"] for r in tables],[r[key] for r in tables],color=color,marker=".",label=lab)
a.set(xlabel="Number of frequencies per photon",ylabel="Worst flag probability",xscale="log",
      yscale="log",title="A pair orthogonal to its target",xticks=[2,4,8,16,32,64,128],
      xticklabels=[2,4,8,16,32,64,128])
a.legend(loc="lower left",fontsize=8)
b.plot([r["flags"] for r in precision],[r["event_error"] for r in precision],
       color=green,marker="o")
b.axhline(.10,color=orange,ls="--",label="Difference of 0.10")
b.set(xlabel="Flags in 100,000 triggered trials",ylabel="Event probability error ceiling",
      title="Seven arms and three frequencies")
b.legend(loc="lower right",fontsize=8)
finish(fig,name)
