"""32A. Two uniformly routed halves, arbitrary classical receiver tables."""
from itertools import product, permutations
import numpy as np
from scipy.optimize import linprog
from scipy.stats import binom
from common import save


def cost(m,z,c):
    return max([0.]+[1-m*(c/j+z/(m-1-j)) for j in range(1,m-1)])


def limit(m):
    return 2*(m//2)*(m-m//2)/(m*(m-1))


def optical(probs,eta=.8,r=.0001):
    # Survival for the pair together, and for a specified single station.
    f=lambda x:sum(p*x**k for k,p in enumerate(probs))
    z=(1-r)**2*f(1-eta)
    v=(1-r)*f(1-eta/2)
    return np.array([z,v-z,v-z,1-2*v+z])


def enumerate_tables(m):
    i,j=np.array(list(permutations(range(m),2))).T
    # Directly evaluate every table and every ordered route.
    a=np.array(list(product((0,1),repeat=2*m))).reshape(-1,2,m)
    event=2*a[:,0,i]+a[:,1,j]
    z=(event==0).mean(axis=1)
    c=(event==3).mean(axis=1)
    e=(a[:,0]!=a[:,1]).mean(axis=1)
    assert abs((1-z-c)[e==0].max()-limit(m))<1e-9
    assert all(cost(m,s,t)<=u+1e-9 for s,t,u in zip(z,c,e))
    return np.unique(np.stack([z,c,e],axis=1),axis=0)


def check():
    out=[]
    for m in (2,3,4,6,5):
        triples=enumerate_tables(m)
        Z,C,E=triples.T
        tests=[(s/12,t/12) for s in range(13) for t in range(13-s)]
        tests.append(tuple(optical([.02,.97,.01])[[0,3]]))
        for z,c in tests:
            sol=linprog(E,A_eq=[np.ones_like(E),Z,C],b_eq=[1,z,c],method="highs")
            assert sol.success and abs(sol.fun-cost(m,z,c))<1e-7
            out.append(dict(m=m,hold=int(m==5),tables=4**m,triples=len(E),
                            zero=z,double=c,formula=cost(m,z,c),lp=sol.fun,
                            difference=sol.fun-cost(m,z,c)))
    save("pair-data",out)


def predictions():
    a=optical([.02,.97,.01])
    survival=(1-.0001)*np.exp(-.99*.8/2)
    coh=np.array([survival**2,survival*(1-survival),survival*(1-survival),(1-survival)**2])
    return {"source":a,"coherent":coh,"unlabelled":np.array([1,2,2,1])/6,
            "labelled":a}


def examples():
    a=predictions()
    rows,curves=[],[]
    for key,u in list(a.items())+[("vacuum",optical([1.])),("one",optical([0.,1.])),
                                  ("two",optical([0.,0.,1.])),("perfect",optical([0.,1.],1.,0.))]:
        z,_,_,c=u
        score=u[1]+u[2]
        for m in (2,3,4,5,6,8,16,32,100,1024):
            w=limit(m)
            weak=0 if m==2 else max(0.,(score-w)/(1-w))
            strong=cost(m,z,c)
            assert strong>=weak-1e-9
            # Thinly relabelled reproduction via an auxiliary unlabelled table.
            if 1-strong>1e-9:
                z0,c0=z/(1-strong),c/(1-strong)
                k=m*(1+c0-z0)/2
                j=min(m-1,int(np.floor(k+1e-10)))
                low=(2*j*k-j*(j+1))/(m*(m-1))
                assert low-1e-9<=c0<=k/m+1e-9
            rows.append(dict(model=key,m=m,zero=z,first=u[2],second=u[1],both=c,
                             exactly_one=score,ceiling=w,using_score=weak,using_both=strong,
                             infinite=max(0.,1-(np.sqrt(z)+np.sqrt(c))**2)))
    save("pair-models",rows)
    for m in (3,4,5,8,16):
        for j in range(m+1):
            curves.append(dict(m=m,lit=j,zero=(m-j)*(m-j-1)/(m*(m-1)),
                               double=j*(j-1)/(m*(m-1)),one=2*j*(m-j)/(m*(m-1))))
    save("pair-curves",curves)
    # Two independently thresholded halves versus one shared threshold on total dose.
    test=[]
    for x in (.125,.5,.8,1.,1.2,2.):
        for m in (1,2,4,8,64):
            u=(1-min(1.,x/m))**m
            test.append(dict(exposure=x,parts=m,independent=u,shared=max(0.,1-x),
                             exponential=np.exp(-x),product_exp=np.exp(-x/m)**m))
    save("pair-split",test)


def trials():
    n,m,eta,dark=16384,4,.8,.0001
    rng=np.random.default_rng(3201001)
    models=predictions()
    a=models["source"]
    # For m=4, two and one lit stations form the active lower segment.
    e=cost(m,a[0],a[3])
    prob2=6*a[3]/(1-e)
    assert abs((1-e)*((1-prob2)*.5+prob2/6)-a[0])<1e-9 and 0<=prob2<=1
    rows,local,route=[],[],[]
    for which,truth in models.items():
        left=rng.integers(0,m,n)
        right=rng.integers(0,m-1,n)
        right+=(right>=left)
        if which=="source":
            photons=rng.choice(3,n,p=[.02,.97,.01])
            send=rng.binomial(photons,.5)
            l=rng.binomial(send,eta)>0
            r=rng.binomial(photons-send,eta)>0
        elif which=="coherent":
            first=rng.poisson(.99,n)
            send=rng.binomial(first,.5)
            l=rng.binomial(send,eta)>0
            r=rng.binomial(first-send,eta)>0
        else:
            labelled=which=="labelled"
            tag=rng.random(n)<(e if labelled else 0.)
            k=1+(rng.random(n)<(prob2 if labelled else 1.))
            rank=rng.random((n,m)).argsort(axis=1)
            coin=rng.random(n)<.5
            l=np.where(tag,coin,rank[np.arange(n),left]<k)
            r=np.where(tag,~coin,rank[np.arange(n),right]<k)
        if which in ("source","coherent"):
            l|=rng.random(n)<dark
            r|=rng.random(n)<dark
        raw=2*l+r
        counts=np.bincount(raw,minlength=4)
        # 4 preparations x (4 outcomes + 2 roles x 12 local rates).
        low,high=binom.interval(1-.01/112,n,truth)
        assert np.all((counts>=low)&(counts<=high))
        score=(counts[1]+counts[2])/n
        for j,state in enumerate(("neither","right","left","both")):
            rows.append(dict(source=which,event=state,expected=truth[j],n=n,
                             measured=int(counts[j]),low=int(low[j]),high=int(high[j]),
                             exactly_one=score,reject=int(score>.70) if which=="source" else ""))
        for i,j in permutations(range(m),2):
            mask=(left==i)&(right==j)
            size=mask.sum()
            vals=np.bincount(raw[mask],minlength=4)
            route.append(dict(source=which,left=i,right=j,n=size,neither=vals[0],
                              left_only=vals[2],right_only=vals[1],both=vals[3]))
            for side,hit,u,v in (("left",l,i,j),("right",r,j,i)):
                p=truth[1]+truth[3]
                lo,hi=binom.interval(1-.01/112,size,p)
                detected=hit[mask].sum()
                assert lo<=detected<=hi
                local.append(dict(source=which,station=u,role=side,partner=v,total=size,
                                  detected=detected,miss=size-detected,prob=p,
                                  rate=detected/size,low=int(lo),high=int(hi)))
    save("pair-test",rows)
    save("pair-local",local)
    save("pair-routes",route)
    size=np.exp(-2*n*(.70-.01-limit(m))**2)
    miss=np.exp(-2*n*(a[1]+a[2]-.70-.01)**2)
    assert size<.01 and miss<.05
    save("pair-design",[dict(n=n,seed=3201001,size=size,miss=miss,target=a[1]+a[2],
                             labelled=e,two_given_equal=prob2)])


if __name__=="__main__":
    check()
    examples()
    trials()
