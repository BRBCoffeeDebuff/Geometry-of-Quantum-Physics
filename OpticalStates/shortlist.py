"""Check posterior optimization, diagonal masks and a nested time history."""
from itertools import combinations
from math import comb
import numpy as np
from scipy.optimize import linprog
from common import save


def point(m, C):
    r = 1+(m-1)*C
    k = min(m-1,int(r))
    t = r-k
    return k,t,(1-t)/k+t/(k+1)-1/m


def operator(m, C):
    k,t,want = point(m,C)
    ops = []
    for count,wt in [(k,1-t),(k+1,t)]:
        if wt:
            for subset in combinations(range(m),count):
                row = np.zeros(m)
                row[list(subset)] = np.sqrt(wt/comb(m-1,count-1))
                ops.append(row)
    ops = np.stack(ops)
    gram = ops.T@ops
    target = (1-C)*np.eye(m)+C
    assert abs(gram-target).max() < 1.e-10
    joint = ops**2/m
    weights = joint.sum(axis=1)
    post = joint/weights[:,None]
    var = weights@((post-1/m)**2).sum(axis=1)
    assert abs(var-want)<1.e-10
    return var, post, weights


def simplex(m, n):
    if m==1:
        yield [n]
    else:
        for i in range(n+1):
            for q in simplex(m-1,n-i):
                yield [i]+q


def grid(m,n):
    x = np.array(list(simplex(m,n)),dtype=float)/n
    pairs = list(combinations(range(m),2))
    A = np.stack([*x.T,*[np.sqrt(x[:,i]*x[:,j]) for i,j in pairs]])
    out = []
    for c in (0.,.27,.5,.72,1.):
        target = np.r_[np.ones(m),np.full(len(pairs),c)]/m
        opt = linprog(((x-1/m)**2).sum(axis=1),A_eq=A,b_eq=target,
                      method="highs", options={"primal_feasibility_tolerance":1.e-10,
                                              "dual_feasibility_tolerance":1.e-10})
        if c==1 and n%m:
            assert opt.status==2  # Missing the only feasible uniform state.
            out.append(dict(m=m,subdivisions=n,states=len(x),C=c,grid="infeasible",gap=""))
            continue
        assert opt.success and abs(A@opt.x-target).max()<1.e-9
        gap = opt.fun-point(m,c)[2]
        assert gap >= -1.e-9
        if n%12==0:
            assert abs(gap)<1.e-9
        out.append(dict(m=m,subdivisions=n,states=len(x),C=c,grid=opt.fun,gap=gap))
    return out


def delete(m):
    # Move probability down the subset lattice one deletion at a time.
    w = {tuple(range(m)):1.}
    var = 0.
    for k in range(m,1,-1):
        new = {}
        for S,prob in w.items():
            old = np.zeros(m)
            old[list(S)] = 1/k
            post = np.zeros((k,m))
            for i in range(k):
                child = S[:i]+S[i+1:]
                new[child] = new.get(child,0.)+prob/k
                post[i,list(child)] = 1/(k-1)
            assert abs(post.mean(axis=0)-old).max() < 1.e-12
            var += prob*((post-old)**2).sum()/k
        assert abs(var-1/(k-1)+1/m)<1.e-10
        w = new
    return var


data, opt = [],[]
for m in (2,3,4,8):
    end = delete(m)
    for C in np.unique(np.r_[np.linspace(0,1,81),.27,.72]):
        var, post, weights = operator(m,C)
        k,t,floor = point(m,C)
        # First path left separate, all others combined.
        a = 1/m
        x = post[:,0]
        changed = weights@np.minimum.reduce([x,abs(x-a),abs(x-1)])
        contrast = weights@np.sqrt(x*(1-x))/np.sqrt(a*(1-a))
        jump = (1-1/m)*(1-C)
        assert var <= jump+1.e-10 and contrast>=C-1.e-10
        data.append(dict(m=m,C=C,mean_size=1+(m-1)*C,minimum=floor,
                         direct=var,reveal=jump,group_distance=changed,
                         grouped_contrast=contrast,terminal=end))
    if m<=4:
        for n in (11,12,23,24):
            opt.extend(grid(m,n))
save("shortlist-data",data)
save("shortlist-grid",opt)
print(len(data),len(opt),max(abs(r["minimum"]-r["direct"]) for r in data))
for n in (11,12,23,24):
    print(n,max(abs(r["gap"]) for r in opt if r["subdivisions"]==n and r["gap"]!=""))
print([r for r in data if r["m"]==3 and r["C"]==.5])
