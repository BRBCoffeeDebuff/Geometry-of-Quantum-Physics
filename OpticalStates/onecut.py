"""45L. Common Bernoulli digits, order checks and imperfect data."""
from itertools import combinations,product
from math import log2
import numpy as np
from scipy.stats import binom
from common import save


def entropy(p):
    return -sum(x*log2(x) for x in p if x>0)


def scheme(m):
    weights=[]
    n=m
    while n:
        weights.append((n+1)//2)
        n//=2
    rows=[]
    for j in range(m+1):
        rest=j
        r=[]
        for w in weights:
            use=int(rest>=w)
            r.append(use)
            rest-=w*use
        assert rest==0
        rows.append(r)
    p=np.array(weights)/m
    A=np.array(rows)
    assert max(abs(A@p-np.arange(m+1)/m))<1.e-10
    return p,A


def vertices(m):
    # Every basic solution of the common-law marginal constraints.
    V=np.array([[1,*x] for x in product((0,1),repeat=m-1)],float).T
    target=np.r_[1.,np.arange(1,m)/m]
    values=[]
    opt=set()
    count=0
    for support in combinations(range(V.shape[1]),m):
        W=V[:,support]
        if abs(np.linalg.det(W))<1.e-8:
            continue
        q=np.linalg.solve(W,target)
        if min(q)<-1.e-9:
            continue
        q[abs(q)<1.e-12]=0
        count+=1
        v=entropy(q)
        values.append(v)
        opt.add(tuple((k,round(x,10)) for k,x in zip(support,q) if x>0))
    low=min(values)
    return dict(m=m,feasible_bases=count,vertices=len(opt),
                optima=sum(abs(entropy(x for k,x in z)-low)<1.e-8 for z in opt),
                lowest=low,highest=max(values))


def ideal():
    checks=[]
    info=[]
    masks=[]
    for m in range(2,65):
        p,A=scheme(m)
        fall=A[:-1]*(1-A[1:])
        doubles=fall@p
        if m<=5:
            result=vertices(m)
            assert abs(entropy(p)-result["lowest"])<1.e-8
            checks.append(result)
        if m<=16:
            for j in range(m+1):
                masks.append(dict(m=m,i=j,active="".join(map(str,A[j])),
                                  left=A[j]@p,loss_both=doubles[j] if j<m else ""))
        info.append(dict(m=m,common_bits=entropy(p),ordered=log2(m),
                         states=len(p),weights=" ".join(str(round(w*m)) for w in p),
                         worst_leak=max(doubles),total_leak=sum(doubles)))
    save("onecut-data",info)
    save("onecut-vertices",checks)
    save("onecut-masks",masks)


def order():
    report=[]
    for m in (3,4,5,7,8,16):
        rows=np.array(list(product((0,1),repeat=m-1)))
        violations=rows[:,:-1]*(1-rows[:,1:])
        for skip in range(m-1):
            count=(violations.sum(axis=1)==0) if skip==0 else (
                violations.sum(axis=1)==violations[:,skip-1])
            if not skip:
                assert sum(count)==m
            # Remove one comparison and merge records with identical answers.
            A=(np.arange(m+1)[:,None]>=np.arange(1,m+1)).astype(int)
            if skip:
                A[skip,skip-1]=0
                A[skip,skip+1]=1
            assert np.all(A.sum(axis=1)==np.arange(m+1))
            leaks=np.sum(A[:-1]*(1-A[1:]),axis=1)
            assert sum(leaks)==int(skip>0) and leaks[skip]==int(skip>0)
            _,counts=np.unique(A.T,axis=0,return_counts=True)
            h=entropy(counts/m)
            assert abs(h-log2(m)+2*int(skip>0)/m)<1.e-8
            report.append(dict(m=m,skip=skip,valid=sum(count),constructed_bits=h,
                               leak=leaks[skip]/m))
    save("onecut-order",report)


def probabilities(x,y,eta,d,f):
    def off(x):
        a=1-eta*x
        return a*(1-f+f*a)
    l,r=(1-d)*off(x),(1-d)*off(y)
    z=(1-d)**2*off(x+y)
    return np.array([z,r-z,l-z,1-l-r+z])


def imitate(x,y,c,eta,d):
    # One mark at most per side before loss. Independent detector inefficiency.
    l,r=(1-d)*(1-eta*x),(1-d)*(1-eta*y)
    z=(1-d)**2*(1-eta*(x+y)+eta**2*c)
    return np.array([z,r-z,l-z,1-l-r+z])


def g(p,m):
    t=min(p,1-1/m)
    return entropy([t,1-t])+t*log2(m-1)


def experiment():
    m=8
    d=.00001
    p,A=scheme(m)
    records=[]
    for eta in (.998,.8):
        for loss in (0,1):
            for j in range(1,m-loss):
                x,y=j/m,(m-j-loss)/m
                c=(A[j]*(1-A[j+loss]))@p
                for case,v in (("one",probabilities(x,y,eta,d,0)),
                               ("pairs",probabilities(x,y,eta,d,.0001)),
                               ("digits",imitate(x,y,c,eta,d))):
                    assert abs(sum(v)-1)<1.e-9 and min(v)>-1.e-9
                    if not loss and case=="digits":
                        assert max(abs(v-probabilities(x,y,eta,d,0)))<1.e-9
                    records.append(dict(eta=eta,loss=loss,j=j,case=case,blank=v[0],left=v[1],
                                        right=v[2],both=v[3],equal=v[0]+v[3],L=v[1]+v[3]))
    save("onecut-record",records)
    quick=[]
    for eta in (.998,.8):
        r={v["case"]:v["both"] for v in records if v["eta"]==eta and v["loss"] and v["j"]==3}
        for shots in (10,20,30,40):
            quick.append(dict(eta=eta,n=shots,cut=1,
                         false=binom.sf(0,shots,r["pairs"]+.0001),
                         miss=binom.cdf(0,shots,r["digits"]-.0001)))
    save("onecut-direct",quick)
    # Aggregate error margins on each probability. Two tails per marginal.
    bias=.0001
    alpha=.01/27
    eps,e,o=.008,.004,.001
    cost=3-g(7*eps+6*(e+o),m)-g(7*e,m)
    outputs=[]
    cuts=[]
    for n in (50000,100000,150000,200000,300000,500000,800000):
        upper=lambda q:int(binom.ppf(alpha,n,q-bias))-1
        lower=lambda q:int(binom.isf(alpha,n,q+bias))+1
        hi_e,hi_o=upper(e),upper(o)
        miss=0.
        for j in range(1,m):
            x=j/m
            lo,hi=lower(x-eps),upper(x+eps)
            assert binom.cdf(hi,n,x+eps-bias)<=alpha
            assert binom.sf(lo-1,n,x-eps+bias)<=alpha
            cuts.append(dict(n=n,j=j,single_min=lo,single_max=hi,equal_max=hi_e,
                             adjacent_max=hi_o if j<7 else ""))
            R=[r for r in records if r['eta']==.998 and r['case']!='digits' and r['j']==j]
            full=[r for r in R if not r['loss']]
            miss+=binom.cdf(lo-1,n,min(r["L"] for r in full)-bias)
            miss+=binom.sf(hi,n,max(r["L"] for r in full)+bias)
            miss+=binom.sf(hi_e,n,max(r["equal"] for r in full)+bias)
            if j<7:
                miss+=binom.sf(hi_o,n,max(r["both"] for r in R if r['loss'])+bias)
        outputs.append(dict(n=n,total=13*n,lower_bits=cost,miss=min(1.,miss)))
    save("onecut-test",outputs)
    save("onecut-cuts",cuts)


if __name__=="__main__":
    ideal()
    order()
    experiment()
