"""52X. Pair surface selection in all dimensions. Exact and sampled checks."""
from itertools import product
from math import comb, sqrt
from fractions import Fraction as F
from collections import Counter
import numpy as np
from scipy.stats import binom
from common import save


def weights(p,q):
    # Three rows, interlacing after the central shift to sum two.
    r,s=divmod(2-p-2*q,3)
    if s:
        return Counter()
    C=Counter()
    for u in range(q+r,p+q+r+1):
        for v in range(r,q+r+1):
            for k in range(v,u+1):
                C[k,u+v-k,2-u-v]+=1
    assert C.total()==(p+1)*(q+1)*(p+q+2)//2
    assert max(C.values())<=1+min(p,q)
    return C


def enumerate_three():
    rows=[]
    for p,q in product(range(19),repeat=2):
        w=weights(p,q)
        if not w[2,0,0]:
            continue
        E=[]
        for shift in [0,-1,-2]:
            E.append(F(sum(c*sum(abs(y+shift) for y in a) for a,c in w.items()),w.total()))
        close=3*w[1,1,0]
        assert 2*close<=w.total()
        assert min(E)>=2 and (min(E)==2)==((p,q)==(2,0))
        rows.append(dict(p=p,q=q,dim=w.total(),input=w[2,0,0],near=close,
                         at_zero=str(E[0]),at_minus_one=str(E[1]),at_minus_two=str(E[2])))
    return rows


def costs(m,f):
    # Haar average on symmetric pairs and the explicit output pattern costs.
    same=abs(2+f)+(m-1)*abs(f)
    diff=2*abs(1+f)+(m-2)*abs(f)
    return (2*same+(m-1)*diff)/(m+1),same,diff


def sampled(m,rng,M=18000):
    z=rng.normal(size=(M,m,2))+1j*rng.normal(size=(M,m,2))
    V=np.linalg.qr(z,mode="reduced")[0]
    p=abs(V[:,:,0])**2
    q=abs(V[:,:,1])**2
    same=(p*p).sum(axis=1)
    assert np.max(abs(p.sum(axis=1)-1))<1e-9
    rows=[]
    for f in [0.,-.25,-1.,-2.,.43]:
        H,a,b=costs(m,f)
        # Pair in column 1. Add a fundamental and conjugate in column 2
        # for a different orbit with precisely the same relative input.
        pair=p*p*abs(2+f)+2*p*(1-p)*abs(1+f)+(1-p)**2*abs(f)
        y=pair.sum(axis=1)
        assert np.max(abs(y-(same*a+(1-same)*b)))<1e-9
        y2=np.zeros_like(p)
        for i,P in enumerate([(1-p)**2,2*p*(1-p),p*p]):
            for u,B in enumerate([1-q,q]):
                for v,D in [(0,1-q),(1,q)]:
                    # One forward factor and one backward factor in path two.
                    y2+=P*B*D*abs(i+u-v+f)
        se=y.std(ddof=1)/sqrt(M)
        rows.append(dict(m=m,shift=f,n=M,haar=H,observed=y.mean(),se=se,
                         z=(y.mean()-H)/se if se>1e-13 else 0,
                         signed=y2.sum(axis=1).mean(),signed_se=y2.sum(axis=1).std(ddof=1)/sqrt(M),
                         identity=a,balanced=a/m+b*(1-1/m)))
    return rows


def main():
    rng=np.random.default_rng(5224)
    checks=enumerate_three()
    save("fourpaths-weights",checks)
    r=[i for m in [2,3,4,5,7,11] for i in sampled(m,rng)]
    save("fourpaths-checks",r)
    data=[]
    for m in [2,3,4,5,7,11]:
        for k in range(-70,21):
            f=k/50
            H,s,d=costs(m,f)
            data.append(dict(m=m,shift=f,energy=H,identity=s,balanced=s/m+d*(1-1/m)))
    save("fourpaths-data",data)
    read=[]
    for m in [2,3,4,5,7,11]:
        for f in [0.,-.25,-1.]:
            # Compensate the ordinary total at a common angle pi/m.
            amp=np.exp(1j*((2+m*f)*np.pi/m-2*np.pi/m))
            read.append(dict(m=m,shift=f,total=2+m*f,bright=float(abs((1+amp)/2)**2)))
    save("fourpaths-read",read)
    print(len(checks),max(abs(i["z"]) for i in r),binom.cdf(10,20,.99))
    print([(i["m"],i["haar"],round(i["observed"],6),round(i["signed"],6)) for i in r if i["shift"]==-1])


if __name__=="__main__":
    main()
