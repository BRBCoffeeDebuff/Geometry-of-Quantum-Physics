"""45H. Level averages for a shared pair of cancellation paths."""
from itertools import combinations
from math import sqrt,log,ceil,comb
import numpy as np
from scipy.stats import binom
from common import save


def network(n,k):
    b=1+2*k/n
    x=1/sqrt(1+b*b)
    powers=np.array([(b+1)*x*x/n]*n+[b*x*x*k/n]*2)
    V=np.array([[x/n,x/n]]*n+[[-k*x/n,0.]]*2).T
    U=V/np.sqrt(powers)
    assert abs(powers.sum()-1)<1e-10
    eig=np.linalg.eigvalsh(U@U.T)
    assert abs(eig[-1]-1)<1e-8
    return np.sqrt(powers),U,x


def factors(n,k):
    return n*(n-1)/(k*(k-1)),(n-k)/(k-1),(n-1)*(n-k)/k


def c(p,r,d=.002,e=.8):
    # Independent on/off detectors after either 1 or 2 incident photons.
    def q(t):
        return (1-r)*(1-e*t)+r*(1-e*t)**2
    return 1-(1-d)*2*q(p)+(1-d)**2*q(2*p)


def test():
    n,k=64,2
    _,_,x=network(n,k)
    a,b,h=factors(n,k)
    table=[]
    for r in (0.,.1,1.):
        full=c(x*x,r)
        pair=c((x*k/n)**2,r)
        one=c((x/n)**2,r)
        blank=c(0.,r)
        exact=a*pair-b*n*one+h*blank
        table.append(dict(f=r,full=full,small=pair,single=one,blank=blank,
                          grade2=exact,upper=a*pair+h*blank,gap=full-a*pair-h*blank))
    assert abs(table[0]["grade2"]-table[0]["full"])<1e-8
    assert table[1]["gap"]>.005
    save("manyshutters-pred",table)
    p,q=[v["full"] for v in table[:2]]
    cut=.5*(p+q)
    counts=[]
    for m in (250,500,1000,2000):
        thresh=int(m*cut)
        counts.append(dict(n=m,cut=cut,count=1+thresh,
                  false=binom.sf(thresh,m,p+.001),miss=binom.cdf(thresh,m,q-.001)))
    save("manyshutters-test",counts)
    gap=table[1]["gap"]
    coeff=np.array([1,a,h])
    # Per-rate biases of at most 1e-7 for the rare-event test.
    margin=gap/2-1.e-7*sum(coeff)
    per=ceil(sum(coeff**2)*log(100)/(2*margin**2))
    rare=[]
    for key,n,lim,crit,sign in (("full",200000,.026,.028,1),
                                ("small",200000000,7e-6,6.3e-6,-1),
                                ("blank",400000000,5e-6,4.5e-6,-1)):
        barrier=round(n*crit)
        null=lim+sign*1e-7
        other=table[1][key]-sign*1e-7
        size=binom.sf(barrier,n,null) if sign==1 else binom.cdf(barrier,n,null)
        miss=binom.cdf(barrier,n,other) if sign==1 else binom.sf(barrier,n,other)
        rare.append(dict(group=key,n=n,limit=lim,boundary=barrier,false=size,miss=miss))
    assert max(v["false"] for v in rare)<.01 and sum(v["miss"] for v in rare)<.01
    save("manyshutters-rare",rare)
    save("manyshutters-cost",[dict(bias=1e-7,cut=gap/2,margin=margin,per=per,
                          total=3*per,ideal_zero=ceil(log(.01)/log(1-.01/a)))])


def main():
    data=[]
    for n in list(range(3,65))+[96,128,192,256,512,1024]:
        for k in sorted(set([2,max(2,n//8),max(2,n//4)])):
            v,U,x=network(n,k)
            a,b,h=factors(n,k)
            bright=abs(U[:,:n]@v[:n])**2
            assert max(abs(bright-x*x))<1e-8
            data.append(dict(n=n,k=k,total=sum(bright),coefficient=a,
                             masks=comb(n,k),two=2*np.prod(bright)))
    save("manyshutters-data",data)
    table=[]
    for n in (3,4,8,16,32,64,256):
        for k in (2,min(3,n)):
            v,U,x=network(n,k)
            mat=U*v
            a,b,h=factors(n,k)
            rng=np.random.default_rng(4508+n+k)
            arr=rng.normal(size=(n,2))+1j*rng.normal(size=(n,2))
            arr/=np.linalg.norm(arr,axis=1).sum()
            # Arbitrary nonidentical quadratic mask function.
            def value(z):
                return np.sum(abs(z)**2,axis=-1)*.8+.01
            full=value(arr.sum(axis=0))
            singles=value(arr).sum()
            if comb(n,k)<=40000:
                idx=np.array(list(combinations(range(n),k)))
                mode="all"
            else:
                idx=rng.random((16000,n)).argpartition(k,axis=1)[:,:k]
                mode="random"
            vals=value(arr[idx].sum(axis=1))
            recovered=a*np.mean(vals)-b*singles+h*.01
            if mode=="all":
                assert abs(full-recovered)<1e-8
            arm=mat[:,:n].T[idx].sum(axis=1)
            clean=max(abs(arm[:,0]+mat[0,n])**2)
            broken=max(abs(arm[:,0]+mat[0,n]*np.exp(.05j))**2)
            assert clean<1e-8
            table.append(dict(n=n,k=k,mode=mode,samples=len(idx),recovery=abs(full-recovered),
                              se=a*vals.std()/sqrt(len(idx)) if mode=="random" else 0.,
                              dark=clean,phase_error=broken))
    save("manyshutters-check",table)
    test()


if __name__=="__main__":
    main()
