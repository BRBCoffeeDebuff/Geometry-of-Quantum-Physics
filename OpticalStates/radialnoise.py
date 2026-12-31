"""A scale-only pair and one reader for the whole Poisson family."""
import numpy as np
from scipy.stats import poisson, chi2, beta
from common import save

rng=np.random.default_rng(55622)
rows=[]
cap=8


def width(l):
    return -np.log(-np.expm1(-l)) if l<.5 else -np.log1p(-np.exp(-l))


def put(case,b,u,v,rate,i,val,ref="",se="",m=""):
    rows.append(dict(case=case,background=b,u=u,v=v,mean=rate,bin=i,
                     value=val,reference=ref,se=se,trials=m))


def expected(l):
    return np.r_[poisson.pmf(np.arange(cap),l),poisson.sf(cap-1,l)]


def sum_law(step):
    # Distribution of record highs for k independent continuous numbers
    # by inserting the largest element at every possible position.
    q=np.exp(-step)
    kmax=int(np.ceil(32/step))
    h=np.zeros(cap+1)
    h[0]=1
    total=h.copy()
    result=(1-q)*h
    for k in range(1,kmax+1):
        h=np.r_[0.,total[:-1]]/k
        h[-1]+=total[-1]/k
        total+=h
        result+=(1-q)*q**k*h
    return result


def cycle_reader(k):
    # Permutation cycle containing the first symbol has uniform length.
    n=np.zeros(len(k),dtype=int)
    remaining=k.copy()
    while np.any(remaining):
        i=np.flatnonzero(remaining)
        n[i]+=1
        remaining[i]-=rng.integers(1,remaining[i]+1)
    return n


def checksample(case,b,u,v,l,x):
    m=len(x)
    hist=np.bincount(x.clip(max=cap),minlength=cap+1)/m
    for j,r in enumerate(expected(l)):
        se=np.sqrt(r*(1-r)/m)
        put(case,b,u,v,l,j,hist[j],r,se,m)
        assert abs(hist[j]-r)<6*se+5/m


def main():
    for b in [.04,.5,.006]:
        c=width(b)
        for u in np.arange(0,8.01,.05):
            l=b+.8*u
            v=c/width(l)
            # Variance proportional to action, tangent to the ideal curve at blank.
            linear=1+.8*u/(c*np.expm1(b))
            put("curve",b,u,v,l,"",width(c/linear),linear)
        for u in [0.,.125,1.,2.,4.]:
            l=b+.8*u
            v=c/width(l)
            ref=expected(l)
            actual=sum_law(c/v)
            assert max(abs(actual-ref))<1e-8
            q=np.exp(-c/v)
            naive=np.r_[(1-q)*q**np.arange(cap),q**cap]
            if u==1:
                assert abs(naive[1]-ref[1])>.05
            for j,r in enumerate(ref):
                put("sum",b,u,v,l,j,actual[j],r)
                put("no_conversion",b,u,v,l,j,naive[j],r)
            for m in [8000,100000]:
                z=rng.normal(size=(2,m))+np.sqrt(v-1)*rng.normal(size=(2,m))
                k=(np.sum(z*z,axis=0)/(2*c)).astype(int)
                n=cycle_reader(k)
                checksample("cycles",b,u,v,l,n)
                r=.375
                late=rng.binomial(n,r)+rng.poisson((1-r)*b,size=m)
                checksample("late",b,u,v,b+.8*r*u,late)
                # Independent method. One Bernoulli draw per integer mark.
                h=rng.geometric(1-q,size=m)-1
                y=np.zeros(m,dtype=int)
                for j in range(1,1+h.max()):
                    i=np.flatnonzero(h>=j)
                    y[i]+=rng.random(len(i))<1/j
                checksample("bernoulli",b,u,v,l,y)
    m=50000
    b=.04
    l=.84
    x=beta.ppf(.997,1961+1,m-1961)+.0005
    y=beta.ppf(.003,28414,m-28414+1)-.003
    vmin=np.log(x)/np.log(y)
    # Independent monitor uses m fresh samples, known zero mean.
    vmax=2*m*3./chi2.ppf(.002,2*m)+.05
    put("design",b,1,3.,l,"",vmin,vmax,"",m)
    assert vmin>vmax
    save("radialnoise-data",rows)
    print(len(rows),rows[-1],width(b)/width(l),width(b)/width(b+3.2))


if __name__=="__main__":
    main()
