"""89Y. Coherent subspace tests from strings and an independent conditional count."""
from common import np, save, figure, finish, blue, green, orange, gray
from itertools import product, combinations
from math import comb
name = "overlapclock"
rng = np.random.default_rng(89025)
tol = 1e-9
rec,table,controls,trials,budget = [],[],[],[],[]


def law(n,d):
    p = np.ones(1)
    for _ in range(n):
        p = np.convolve(p,np.ones(d)/d)
    return p


def count_test(n,d,s):
    p = law(n-2,d)
    labels = np.arange(max(0,s-(n-1)*(d-1)),min(d-1,s)+1)
    a = s-labels[:,None]-labels
    mass = np.where((a>=0)&(a<len(p)),p[np.clip(a,0,len(p)-1)],0.)
    t = mass.sum(axis=1)
    K = mass/t[:,None]
    mat = mass/np.sqrt(np.outer(t,t))
    spec = np.linalg.eigvalsh(mat)[:-1]
    assert abs((K@labels-(s-labels)/(n-1))).max()<tol
    if len(spec):
        cdf = np.cumsum(K,axis=1)
        delta = np.diff(cdf,axis=0)
        assert np.min(delta)>-tol and np.max(abs(delta.sum(axis=1)-1/(n-1)))<tol
        assert abs(max(abs(spec))-1/(n-1))<tol
        # Standard one-coordinate correlation reduction.
        other = max((1+(n-1)*spec.max())/n,(1-spec.min())/n)
    else:
        other = 0.
    assert other<=2/n+tol
    rec.append(dict(N=n,d=d,total=s,nontrivial=len(spec),
              maximum_abs=max(abs(spec),default=0.),predicted_projector=other,
              binary_candidate=1/(n-1),violates_binary=int(other>1/(n-1)+tol)))
    return other


def projection(w,keep):
    key = w[:,keep]
    equal = (key[:,None,:]==key[None,:,:]).all(axis=2)
    return equal/equal.sum(axis=1,keepdims=True)


def direct(n,d,s,w,pred):
    m = len(w)
    if m==1:
        return
    target = np.ones((m,m))/m
    Q = [projection(w,[j]) for j in range(n)]
    average = sum(Q)/n
    pair = np.zeros_like(average)
    for i,j in combinations(range(n),2):
        pair += projection(w,[a for a in range(n) if a not in (i,j)])/comb(n,2)
    def top(A):
        return np.linalg.eigvalsh(A-target)[-1]
    avg_top = top(average)
    two_top = top((Q[0]+Q[1])/2)
    pair_gap = 1-top(pair)
    assert abs(avg_top-pred)<tol and abs(two_top-n/(2*(n-1)))<tol
    assert pair_gap>=1/comb(n,2)-tol
    table.append(dict(N=n,d=d,total=s,strings=m,average=avg_top,from_counts=pred,
                      two=two_top,pair_gap=pair_gap,proved_gap=1/comb(n,2)))
    def flag(A,u):
        return max(0.,1-np.vdot(u,A@u).real)
    violation = 0
    for _ in range(7):
        u = rng.normal(size=m)+1j*rng.normal(size=m)
        u = u/np.linalg.norm(u)
        leakage = flag(target,u)
        residuals = [leakage-n*flag(average,u)/(n-2),
            leakage-(n-1)*(flag(Q[0],u)+flag(Q[1],u))/(n-2),leakage-comb(n,2)*flag(pair,u)]
        violation = max(violation,*residuals)
    assert violation<tol
    v = w[:,0]-w[:,0].mean()
    v /= np.linalg.norm(v)
    assert flag(Q[0],v)<tol and abs(flag(target,v)-1)<tol
    trials.append(dict(N=n,d=d,s=s,random_states=7,max_violation=violation,
                       lone_flag=flag(Q[0],v),lone_leakage=flag(target,v)))


for n,d in ((3,2),(4,2),(3,3),(4,3),(5,3),(6,3),(7,3),(3,4),(4,4),(5,7),(17,13)):
    rows = np.array(list(product(range(d),repeat=n))) if d**n<=20000 else None
    for s in range(n*(d-1)+1):
        a = count_test(n,d,s)
        if rows is not None:
            w = rows[rows.sum(axis=1)==s]
            if len(w)<=410:
                direct(n,d,s,w,a)
    u = law(n,d)
    # Incoherent independent uniform frequencies have the perfect count law.
    controls.append(dict(N=n,d=d,total_error=0,dephased_distance=1-len(u)/d**n,
                         pair_reject=1-(2*d-1)/d**2,
                         omit_reject=1-((n-1)*(d-1)+1)/d**(n-1)))
# If the receiver omits frequency 2, then (1,1,1) cannot move to a
# permutation of (3,0,0) by any split of one pair.
w = np.array([v for v in product((0,1,3),repeat=3) if sum(v)==3])
u = np.array([float(min(v)==1) for v in w])
z = np.ones(len(w))/np.sqrt(len(w))
flags = [1-u@projection(w,[j])@u for j in range(3)]
assert max(abs(np.array(flags)))<tol and abs(abs(z@u)**2-.25)<tol
save(name+"-hole",[dict(available="0 1 3",N=3,total=3,strings=len(w),failure=max(flags),
                       squared_overlap=abs(z@u)**2,trace=np.sqrt(1-abs(z@u)**2))])
alpha = .01/3
for m in (10000,100000,1000000):
    n,d = 7,3
    p = law(n,d)
    c = np.floor(p*m).astype(int)
    c[np.argsort(-(p*m-c),kind="stable")[:m-c.sum()]] += 1
    v = sum(abs(p-c/m))/2
    hist = v+np.sqrt((len(p)*np.log(2)-np.log(alpha))/(2*m))+.0002
    cap = -np.expm1(np.log(alpha)/m)+.0002
    budget.append(dict(n_each=m,empirical_TV=v,TV_limit=hist,zero_flags=cap,
                  overlap_limit=hist+np.sqrt(n/(n-2)*cap),
                  pair_limit=hist+np.sqrt(comb(n,2)*cap)))
for tag,items in (("data",table),("kernel",rec),("trials",trials),("controls",controls),("budget",budget)):
    save(name+"-"+tag,items)
fig,(a,b) = figure(name,"Which checks rule out hidden frequency records?",(10.75,3.9))
for d,col in ((2,blue),(3,orange),(4,green)):
    points = [x for x in rec if x["N"]==4 and x["d"]==d and x["nontrivial"]]
    a.plot([x["total"]/(4*(d-1)) for x in points],[x["predicted_projector"] for x in points],
           color=col,marker="o",label=str(d)+" lines",ms=5)
a.axhline(.5,ls=":",color=gray,label="General ceiling")
a.set(xlabel="Total index / maximum",ylabel="Largest false pass probability",title="Omit one of four photons at random",ylim=(.31,.53))
a.legend(loc="upper right",fontsize=8,ncol=2)
x = np.arange(3)
for dx,col,key,lab in ((-.18,green,"overlap_limit","Six-photon test"),(.18,blue,"pair_limit","Pair test")):
    b.bar(x+dx,[r[key] for r in budget],.35,color=col,label=lab)
b.axhline(.10,color=orange,ls=":",label="Distance 0.10")
b.set(xticks=x,xticklabels=["10,000","100,000","1,000,000"],xlabel="Blocks per setting",ylabel="Trace-distance upper limit",title="Seven photons, three lines and zero flags")
b.legend(fontsize=8)
finish(fig,name)
