"""89Z. Use literal coherent projections and a separate conditional-spectrum test."""
from itertools import combinations, product
from math import comb
from common import np, figure, finish, save, green, orange, blue, gray

name = "cappedpairs"
tol = 1e-9
direct, reduced, tests, budgets, scaling = [], [], [], [], []


def benchmark(n, d):
    return 1/(n-1) if d == 2 else (n+1)/(3*comb(n, 2))


def matrix(words, weights=None):
    n = words.shape[1]
    pairs = list(combinations(range(n), 2))
    if weights is None:
        weights = np.ones(len(pairs))/len(pairs)
    assert abs(sum(weights)-1) < tol
    H = np.eye(len(words))
    for ab, p in zip(pairs, weights):
        if p == 0:
            continue
        unchanged = np.delete(words, ab, axis=1)
        _, group = np.unique(unchanged, axis=0, return_inverse=True)
        group = group.ravel()
        kept = np.equal.outer(group, group)
        H -= p*kept/kept.sum(axis=1)[:,None]
    return H


def triple(d, s):
    L = d-1
    x = np.arange(max(0, s-2*L), min(s,L)+1)
    y = s-x[:,None]-x[None,:]
    allowed = ((y>=0)&(y<=L)).astype(float)
    sizes = allowed.sum(axis=1)
    K = allowed/sizes[:,None]
    w = np.linalg.eigvalsh(allowed/np.sqrt(np.outer(sizes,sizes)))[:-1]
    assert abs(w[0]+.5)<tol and w[-1]<=1/3+tol
    gap = 1-max((1+2*w[-1])/3, (1-w[0])/3)
    # Apply second differences to the images of all unit-curvature hinges.
    hinges = np.maximum(x[:,None]-x[None,1:-1],0)
    B = np.diff(K@hinges,n=2,axis=0)
    middle = x[1:-1]==s-L
    if middle.any():
        assert B[middle].max()<tol and B[middle].min()<0
    if (~middle).any():
        a = B[~middle]
        assert a.min()>-tol and abs(a.sum(axis=1)-1/3).max()<tol
    reduced.append(dict(d=d,total=s,top_centered=w[-1],gap=gap,
                change=int(middle.sum()),switch_sum=B[middle].sum()))
    return gap


triples = {(d,s):triple(d,s) for d in (*range(2,16),32,73)
           for s in range(1,3*(d-1))}
for n,d in [(3,2),(4,2),(5,2),(7,2),(8,2),(3,3),(4,3),(5,3),(6,3),(7,3),
            (3,4),(4,4),(5,4),(3,5),(4,5),(3,8),(3,11),(3,14),(9,5)]:
    if n==9:
        words = np.array([v for v in product(range(4),repeat=n) if sum(v)==3])
        totals = [3]
    else:
        words = np.array(list(product(range(d),repeat=n)))
        totals = range(1,n*(d-1))
    sums = words.sum(axis=1)
    for s in totals:
        w = words[sums==s]
        H = matrix(w)
        assert abs(H.sum(axis=1)).max()<tol and abs(H-H.T).max()<tol
        gap = np.linalg.eigvalsh(H)[1]
        target = benchmark(n,d)
        assert gap >= target-tol
        if n==3:
            assert abs(gap-triples[d,s])<tol
        v = (w**2).sum(axis=1)
        v = v-v.mean()
        resid = None
        t = min(s,n*(d-1)-s)
        if np.linalg.norm(v)>tol:
            v /= np.linalg.norm(v)
            resid = np.linalg.norm(H@v-target*v)
        if 2<=t<d:
            assert resid is not None and resid<tol
        if d==2 or t==1:
            assert abs(gap-1/(n-1))<tol
        direct.append(dict(N=n,d=d,s=s,size=len(w),gap=gap,lower=target,
                           square_residual=resid,equality=int(abs(gap-target)<tol)))


def broken(label, lines, total, weights=None):
    w = np.array([v for v in product(*lines) if sum(v)==total])
    a = np.linalg.eigvalsh(matrix(w,weights))[1]
    tests.append(dict(case=label,N=len(lines),sum=total,size=len(w),gap=a,
                      nominal=benchmark(len(lines),max(map(len,lines)))))
    assert a < tests[-1]["nominal"]-tol


broken("hole", [(0,1,3)]*3, 3)
broken("one_pair", [range(3)]*4, 2, [1,0,0,0,0,0])
broken("unequal_choice", [range(3)]*4, 2, [.995]+[.001]*5)
broken("frozen_arms", [range(3)]*2+[range(1)]*4,2)
broken("unequal_positive_caps", [range(51)]*2+[range(2)]*4,50)
for n in range(3,101):
    scaling.append(dict(N=n,old=comb(n,2),binary=1/benchmark(n,2),
                        any_band=1/benchmark(n,3)))
for n,m,bias in ((7,100000,.0002),(25,200000,.0001)):
    alpha = .01/4
    count = np.ones(1,dtype=np.int64)
    for _ in range(n):
        count = np.convolve(count,np.ones(3,dtype=np.int64))
    p = count/3**n
    obs = np.floor(p*m).astype(int)
    obs[np.argsort(-(m*p-obs),kind="stable")[:m-obs.sum()]] += 1
    v = sum(abs(p-obs/m))/2
    V = v+np.sqrt((len(p)*np.log(2)-np.log(alpha))/(2*m))+bias
    e = -np.expm1(np.log(alpha)/m)+bias
    budgets.append(dict(N=n,n_each=m,bias=bias,empirical=v,TV_limit=V,flag_limit=e,
        old=V+np.sqrt(comb(n,2)*e),new=V+np.sqrt(e/benchmark(n,3))))
for tag,rows in [("data",direct),("triple",reduced),("controls",tests),
                 ("scaling",scaling),("budget",budgets)]:
    save(name+"-"+tag,rows)
fig,(a,b) = figure(name,"How much error can a random pair miss?",(10.8,3.85))
for col,d in ((green,14),(blue,73)):
    pts = [r for r in reduced if r["d"]==d]
    a.plot([r["total"]/(d-1) for r in pts],[r["gap"] for r in pts],
           label=f"{d} frequencies",color=col,marker="o" if d<20 else "",ms=3.5)
a.axhline(4/9,color=orange,ls="--",label="Proved minimum")
a.axvspan(1,2,color=gray,alpha=.08)
a.set(xlabel="Total in units of the highest label",ylabel="Minimum rejection for an orthogonal state",
      title="Three arms, one random pair",ylim=(.41,.511),xticks=[0,1,2,3])
a.legend(fontsize=8,loc="lower center",ncol=3)
for tag,col,lab in [("old",gray,"Previous bound"),("any_band",blue,"Three or more lines"),("binary",green,"Two lines")]:
    b.plot([r["N"] for r in scaling],[r[tag] for r in scaling],color=col,label=lab,lw=2)
b.set(xlabel="Number of arms",ylabel="Multiplier on pair failure probability",
      title="Worst case across all totals",yscale="log")
b.legend(loc="lower right",fontsize=8)
finish(fig,name)
