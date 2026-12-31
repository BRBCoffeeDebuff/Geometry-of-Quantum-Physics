"""Eight active sites. Integer certification of the pair bound and direct score tests."""
import numpy as np
from math import comb
from scipy.stats import beta,binom
from common import save


def certify(n):
    # k=k likelihood ratio = comb(n-k,k)*6^(n-2k)*8^n / [comb(n,k)*7^(2n-2k)].
    # Recurrences keep these integers exact. No floating arithmetic in checks.
    count=8**n
    mass=7**n
    u=6**n*count
    v=49**n
    omitted=count
    lo,hi=n,-1
    for k in range(n//2+1):
        if 5*u>=v:
            omitted-=mass
            lo=min(lo,k)
            hi=k
        v=v*(n-k)//(49*(k+1))
        mass=mass*(n-k)//(7*(k+1))
        u=u*(n-2*k)*(n-2*k-1)//(36*(k+1)*(n-k))
    assert 0<=20*omitted<=count,(n,omitted/count)
    if n<=20 or n%50==0:
        # Direct verification of the probability ratio on short rows.
        inside=[i for i in range(n//2+1) if 5*comb(n-i,i)*6**(n-2*i)*count>=comb(n,i)*7**(2*n-2*i)]
        assert inside==list(range(lo,hi+1))
        assert count-omitted==sum(comb(n,i)*7**(n-i) for i in inside)
    return dict(n=n,case="central_set",first=lo,last=hi,excluded=omitted/count)


def check(a,b):
    assert abs(a-b)<1.e-9,(a,b)


def scores(n,rule,m=32,eta=1.,dark=0.,enabled=0):
    # Direct pair and marginal law via binomial conditioning, m arbitrary sites.
    k=np.arange(n+1)
    base=binom.pmf(k,n,1/8)
    pair=base[:,None]*binom.pmf(k[None,:],(n-k)[:,None],1/7)
    rng=np.random.default_rng(55003+1000*m+n)
    e=np.broadcast_to(1-(1-dark)*(1-eta)**k,(m,n+1)).copy()
    if rule=="random":
        e=rng.integers(0,2,size=(m,n+1)).astype(float)
    if rule=="few":
        e[enabled:]=0
    if rule=="majority":
        e[:]=k>n/2
    if rule=="preset":
        e[:enabled]=1
        e[enabled:]=0
    if rule=="leaked":
        m=8
        e=e[:m]
        e[1:]=0
    marginal=e@base
    cross=e@pair@e.T
    mean=8*marginal.mean()
    coinc=28*(cross.sum()-np.trace(cross))/(m*(m-1))
    if rule=="threshold":
        f=(1-dark)*(1-eta/8)**n
        h=(1-dark)**2*(1-eta/4)**n
        check(mean,8*(1-f))
        check(coinc,28*(1-2*f+h))
    if rule=="preset":
        check(mean,8*enabled/m)
        check(coinc,28*enabled*(enabled-1)/(m*(m-1)))
    if rule=="majority":
        check(coinc,0.)
    if rule=="leaked":
        check(mean,1-(7/8)**n)
        check(coinc,0.)
    penalty=24 if m<=32 else 36
    score=mean-penalty*coinc
    ceiling=.4+7.6/m
    if rule!="leaked" and n!=1:
        assert score<=ceiling+1e-9
    return dict(n=n,case=rule,sites=m,eta=eta,dark=dark,enabled=enabled,mean=mean,
                pairs=coinc,penalty=penalty,score=score,null_limit=ceiling)


def design(trials):
    # Markov recursion on distinct sites fired, with ordinary independent darks.
    r=np.arange(9)
    dist=binom.pmf(r,8,1e-5)
    q=[dist]
    for j in range(2):
        move=q[-1]*.82*(1-r/8)
        q.append(q[-1]-move+np.roll(move,1))
    result=[]
    for a,b,c in [(0,1,0),(.01,.985,.005),(.01,.9899,.0001)]:
        z=a*q[0]+b*q[1]+c*q[2]
        score=z@(r-12*r*(r-1))
        check(score,sum(u*scores(i,"threshold",eta=.82,dark=1.e-5)["score"]
                        for i,u in enumerate((a,b,c))))
        s=round(trials*z[1])
        mult=round(trials*z[2:].sum())
        l=beta.ppf(.005,s,trials-s+1)
        h=beta.ppf(.995,mult+1,trials-mult)
        h0=.6375+.3625*.10+.005
        logs=np.log1p((r-12*r*(r-1)-h0)/700)
        mu=trials*(z@logs)
        var=trials*z@((logs-z@logs)**2)
        power=0. if mu<=np.log(100) else 1-var/(var+(mu-np.log(100))**2)
        result.append(dict(log_mean=mu,log_variance=var,power_floor=power,n=-1,case="design",sites=32,eta=.82,dark=1e-5,score=score,
                           p1=b,p2=c,trials=trials,singles=s,multiple=mult,
                           cert=max(0.,(l-664*h-.005-.6375)/.3625)))
    return result


def main():
    data=[certify(n) for n in range(2,1600)]
    print(max(data,key=lambda z:z["excluded"]))
    for m in (32,48):
        for n in (0,1,2,3,4,6,8,11,17,40,100,300):
            data.extend([scores(n,"threshold",m,eta,1.e-5) for eta in (.82,.997)])
            data.extend([scores(n,rule,m) for rule in ("random","majority","leaked")])
            for t in (1,2,4,9):
                data.extend([scores(n,rule,m,enabled=t) for rule in ("few","preset")])
    data.extend(design(200000))
    keys=dict.fromkeys((k for d in data for k in d),"")
    save("manymeters-data",[keys|d for d in data])
    print(data[-3:])


if __name__=="__main__":
    main()
