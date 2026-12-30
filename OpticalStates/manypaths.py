"""52V. Phase stability versus an undetermined common charge."""
from math import exp,pi,cos,sqrt
import numpy as np
from scipy.stats import binom
from scipy.integrate import quad
from common import save


def examples(m):
    q=np.zeros(m)
    q[0]=2
    return dict(pair=q,shift=q+.25,character=np.full(m,.25),integer=np.ones(m),
                cancel=1-2*(np.arange(m)%2),drift=q+1/m)


def direct(rng,m,M):
    states=examples(m)
    keys=list(states)
    W=np.array(list(states.values())).T
    rate=2/sqrt(m)
    out=[]
    for _ in range(M//500):
        u=rng.standard_normal((500,m))*rate
        rel=u-u.mean(axis=1,keepdims=True)
        out.append(np.column_stack((np.cos(u@W),np.cos(rel@W),np.max(abs(u),axis=1))))
    X=np.concatenate(out)
    results=[]
    for i,key in enumerate(keys):
        for balanced in [0,1]:
            q=W[:,i]
            if balanced:
                q=q-q.mean()
            y=X[:,i+len(keys)*balanced]
            g=rate*np.linalg.norm(q)
            expected=exp(-.5*g*g)
            val=quad(lambda u:cos(u*g)*exp(-u*u/2)/sqrt(2*pi),-12,12,epsabs=1e-13,
                     epsrel=1e-13)[0]
            assert abs(val-expected)<1e-9
            se=y.std(ddof=1)/sqrt(M)
            results.append(dict(m=m,case=key,balanced=balanced,n=M,maximum=X[:,-1].mean(),
                                score=expected,error=abs(expected-val),observed=y.mean(),
                                se=se,z=(y.mean()-expected)/se if se>1e-13 else 0))
    return results


def main():
    rng=np.random.default_rng(5222)
    tests=[row for m in [2,8,32,127,256,1024] for row in direct(rng,m,20000)]
    save("manypaths-sample",tests)
    rows=[]
    for j in range(1,21):
        m=2**j
        rows.append(dict(m=m,angle=2/sqrt(m),pair=exp(-8/m),character=exp(-.125),
                         shifted=exp(-.125-10/m),integer=exp(-2),
                         faster=exp(-.125/m),changing=exp(-2*(4+5/m)/m)))
    save("manypaths-data",rows)
    designs=[]
    for mode,q,h in [("array",.1*(1-exp(-.125))/2,(1-exp(-8/1024))/2),
                     ("turn",.05,0)]:
        for N in [500,10000,50000]:
            p0=q-.0005
            p1=h+.0005
            k=int(binom.ppf(.025,N,p0))-1
            designs.append(dict(mode=mode,n=N,dark=k,null=p0,alt=p1,size=binom.cdf(k,N,p0),
                                power=binom.cdf(k,N,p1)))
    save("manypaths-power",designs)
    print(max(r["error"] for r in tests),max(abs(r["z"]) for r in tests),designs[1],designs[3])


if __name__=="__main__":
    main()
