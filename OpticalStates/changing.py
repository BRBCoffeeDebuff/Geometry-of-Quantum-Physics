"""44F. Stopped binary samples and a positive fractional law with compensated mean."""
from math import ceil,comb,floor,log
import numpy as np
from scipy.stats import binom
from common import save


def tree(p):
    # Stop after one success with a fair coin, otherwise take two more observations.
    # After a first failure take exactly one more.
    q = 1-p
    rows = [(1,0,p/2),(0,2,q*q),(1,1,p*q)]
    rows += [(1+j,2-j,p/2*comb(2,j)*p**j*q**(2-j)) for j in range(3)]
    return rows


def aggregate(rows,p):
    a = np.array(rows)
    x,y,w = a.T
    return np.array([w.sum(),w@x,w@(x+y),w@(x-p*(x+y))**2,w@(x+y)**2])


def terms(nmax,alpha):
    n = np.arange(1,nmax+1,dtype=float)
    c = alpha*np.cumprod(np.r_[1.,(n[:-1]-alpha)/n[1:]])
    d = alpha*np.cumsum(c)/c
    return n,c,d


def enumerate_atoms(p,k,alpha,m):
    q = 1-p
    rows = [(k+alpha,0,p**(k+alpha))]

    def extend(x,y,weight,extra):
        lo = floor(extra)
        for j,b in [(lo,1+lo-extra),(lo+1,extra-lo)]:
            rows.extend((x+i,y+j-i,weight*b*comb(j,i)*p**i*q**(j-i)) for i in range(j+1))

    for j in range(k):
        for last in (0,1):
            count = comb(k-1,j)
            x = j+last
            if x==k: continue
            extend(x,k-x,count*p**x*q**(k-x),alpha if j<k-1 else 0.)
    for n,c,d in zip(*terms(m,alpha)):
        extend(k,int(n),p**k*c*q**n,d)
    return rows


def moments(p,k,alpha,m,correct=True):
    # Sum over first k original flips. Account for the added flips by their moments.
    q = 1-p
    out = np.zeros(5)

    def add(w,x,y,extra):
        s = x+y+extra
        frac = extra-np.floor(extra)
        # Extension has conditional imbalance mean zero and variance extra*p*q.
        out[:] += np.array([np.sum(w*v) for v in (1.,x+p*extra,s,
                    (q*x-p*y)**2+p*q*extra,s*s+frac*(1-frac))])

    for j in range(k):
        for last in (0,1):
            x = j+last
            if x==k: continue
            prob = comb(k-1,j)*p**x*q**(k-x)
            add(prob,x,k-x,alpha if correct and j<k-1 else 0.)
    add(p**(k+alpha),k+alpha,0.,0.)
    n,c,d = terms(m,alpha)
    add(c*p**k*q**n,k,n,d if correct else np.zeros_like(n))
    return out


def main():
    a = .5
    data,tail,direct,curve = [],[],[],[]
    for p in [0.,.01,.1,.5,.7,.9,1.]:
        tr = tree(p)
        m = aggregate(tr,p)
        assert np.max(abs(m[:4]-np.array([1,2*p,2,2*p*(1-p)])))<1e-12
        for x,y,w in tr:
            data.append(dict(p=p,x=x,y=y,w=w,total=x+y))
        for k in (2,4):
            for limit in [1,4,8,15]:
                enum = aggregate(enumerate_atoms(p,k,a,limit),p)
                err = np.max(abs(enum-moments(p,k,a,limit)))
                direct.append(dict(p=p,k=k,m=limit,error=err))
                assert err<1e-10
            for correct in [True,False]:
                for cutoff in [8,32,128,512,2048,8192]:
                    mass,mx,mu,v,sq = moments(p,k,a,cutoff,correct)
                    expected = k+a if correct else k+a*p**(k+a-1)
                    err = max(abs(mass-1),abs(mx-p*expected),abs(mu-expected),
                              abs(v-expected*p*(1-p)))
                    tail.append(dict(p=p,k=k,correct=int(correct),m=cutoff,mass=mass,mx=mx,
                                  mu=mu,v=v,second=sq,fractional=p**(k+a),error=err))
                assert err<1e-7
    for p in np.arange(101)/100:
        tr = tree(p)
        law = [sum(w for x,y,w in tr if x+y==i) for i in (1,2,3)]
        mu = moments(p,2,a,8192)[2]
        other = moments(p,2,a,8192,False)[2]
        curve.append(dict(p=p,s1=law[0],s2=law[1],s3=law[2],mean=mu,
                          uncorrected=other,fraction=p**(2+a)))
    save("changing-data",data)
    save("changing-tail",tail)
    save("changing-direct",direct)
    save("changing-curve",curve)
    # One directional contrast with independent records, Hoeffding for two proportions.
    gap = .4-4*.02
    n = ceil(4*log(100)/gap**2)
    threshold = floor(.20*n)+1
    i = np.arange(n+1)
    miss = binom.pmf(i,n,.07) @ binom.cdf(i+threshold-1,n,.43)
    limit = np.exp(-n*(gap/2)**2)
    save("changing-test",[dict(n=n,k=threshold,limit=limit,miss=miss)])
    print(n,threshold,limit,miss)


if __name__=="__main__":
    main()
