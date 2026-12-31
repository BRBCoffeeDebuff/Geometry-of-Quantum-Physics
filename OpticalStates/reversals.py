"""45M. Entropy, mean reversals and worst-case reversals of common instructions."""
from math import log2,ceil,log
from itertools import combinations,product
from functools import lru_cache
import numpy as np
from scipy.stats import binom
from scipy.special import xlogy
from common import save


def entropy(p):
    return -np.sum(xlogy(p,p))/log(2)


def grid(m):
    # Columns are bits returned by each deterministic instruction.
    return np.arange(m+1)[:,None]>=np.arange(1,m+1)


def compose(m,k,A,p):
    # k-1 ordinary unary comparisons followed by a repeated small ramp.
    t=len(A)-1
    widths=np.array([(m-t+i)//(k-1) for i in range(k-1)])
    assert sum(widths)==m-t and min(widths)>0 and max(widths)<=t
    j=np.arange(m+1)
    offsets=np.r_[0,np.cumsum(widths)]
    rank=np.searchsorted(offsets,j,side="right")-1
    U=j[:,None]>=offsets[1:]
    B=np.column_stack((U,A[j-offsets[rank]]))
    return B,np.r_[widths/m,(t/m)*p]


def build(m,radices):
    if not radices:
        return grid(m),np.ones(m)/m
    k=radices[0]
    return compose(m,k,*build(ceil(m/k),radices[1:]))


def measure(m,A,p):
    assert max(abs(A@p-np.arange(m+1)/m))<1.e-10
    strings,first,inverse=np.unique(A.T,axis=0,return_inverse=True,return_index=True)
    weights=np.bincount(inverse,weights=p)
    down=np.sum(strings[:,:-1]&~strings[:,1:],axis=1)
    b=1+2*(down@weights)
    # Check each layer inequality, including boundaries with tied weights.
    for u,v in combinations([0.,*np.unique(weights),1.1],2):
        heavy=weights>=v
        band=(weights>=u)&(weights<v)
        light=weights<u
        J=np.any(strings[heavy,:-1]!=strings[heavy,1:],axis=0).sum()
        assert J<=b/v+1.e-8
        assert down[band]@weights[band]>=weights[heavy].sum()-J*(1/m+weights[light].sum())-1.e-8
    limit=(log2(m)-log2(1+2*max(down))-1/log(2))/(1+max(down))
    assert entropy(weights)>=limit-1.e-8
    return dict(states=len(weights),bits=entropy(weights),before_merge=entropy(p),
                avg=down@weights,max=max(down))


@lru_cache(None)
def policy(s,k):
    if not k or s<2:
        return s,0,()
    best=(s,0,())
    for r in range(1,s):
        cost,d,rest=policy(s-r,k-1)
        row=(r+cost*2.**(-r),(1-2.**(-r))*(1-2.**(r-s))+d,(2**r,)+rest)
        if row<best:
            best=row
    return best


def trials():
    table=[]
    for s in (3,4,5,6,8,10):
        m=2**s
        for k in range(4):
            H,D,R=policy(s,k)
            d=measure(m,*build(m,R))
            assert abs(H-d["before_merge"])<1.e-8 and abs(D-d["avg"])<1.e-8
            assert d["avg"]<=k+1.e-8
            table.append(dict(m=m,budget=k,groups=" ".join(map(str,R)),**d))
    for m,k in ((13,3),(17,4),(81,5),(257,7),(1023,8)):
        d=measure(m,*build(m,[k]))
        assert d["max"]<=k-1
        table.append(dict(m=m,budget=1,groups=str(k),**d))
    save("reversals-data",table)
    rows=[]
    for s in (2,3,4,5,6,8,10,12,16,24,32,48,64,96,128,192,256,384,512):
        for k in range(4):
            H,D,R=policy(s,k)
            rows.append(dict(log_steps=s,budget=k,bits=H,avg=D,groups=" ".join(map(str,R))))
    save("reversals-scales",rows)


def enumeration():
    out=[]
    for m in range(2,6):
        strings=np.array([[0,*x,1] for x in product((0,1),repeat=m-1)])
        falls=(strings[:,:-1]*(1-strings[:,1:])).sum(axis=1)
        P=strings[:,1:].T.astype(float)
        target=np.arange(1,m+1)/m
        vals=[]
        for extra in (0,1):
            V=np.vstack((P,falls)) if extra else P
            J=np.array(list(combinations(range(len(strings)),m+extra)),int)
            if not J.size:
                continue
            A=V[:,J].transpose(1,0,2)
            keep=abs(np.linalg.det(A))>1.e-8
            A,J=A[keep],J[keep]
            if not len(A):
                continue
            for b in ([.25,.5,.75,1.,2.] if extra else [0]):
                v=np.r_[target,b] if extra else target
                q=np.linalg.solve(A,np.broadcast_to(v,(len(A),len(v)))[...,None])[:,:,0]
                ok=q.min(axis=1)>=-1.e-9
                q=np.maximum(q[ok],0)
                cents=-(xlogy(q,q)).sum(axis=1)/log(2)
                avg=(q*falls[J[ok]]).sum(axis=1)
                vals.extend(zip(cents,avg))
        for cap in (0,.25,.5,.75,1.,2.):
            h,d=min((h,d) for h,d in vals if d<=cap+1.e-8)
            if cap==0:
                assert abs(h-log2(m))<1.e-8
            if cap<1:
                assert h>=(1-cap)*log2(m)-3/log(2)
            out.append(dict(m=m,allowed=cap,bits=h,avg=d))
    save("reversals-small",out)


def comparator():
    rows=[]
    for n in (1,2,3,4,7,8,15,16):
        theta=np.linspace(0,np.pi,2049)
        x=np.sin(theta/2)**2
        paths=abs((1-np.exp(1j*theta)**n)/2)**2
        assert max(abs(paths-np.sin(n*theta/2)**2))<1.e-8
        bit=paths>.5
        switches=np.count_nonzero(np.diff(bit))
        assert switches==n
        # Identical pass at one frequency, but a nonlinear readout.
        z=np.cos(n*np.arccos(np.clip(1-2*x,-1,1)))
        assert max(abs(z-(1-2*paths)))<1.e-8
        rows.append(dict(passes=n,switches=switches,nonlinear_after_one_pass=np.count_nonzero(np.diff(z<0))))
    save("reversals-wave",rows)
    # Kernel K(x,y)=sinc(x-y). The bandwidth is fixed on the same unit interval.
    import mpmath as mp
    mp.mp.dps=90
    out=[]
    for m in (2,4,6,8,10,12):
        a=[mp.mpf(j)/m for j in range(m+1)]
        b=mp.matrix([(-1)**i for i in range(m+1)])
        K=mp.matrix([[mp.sinc(mp.pi*(s-t)) for t in a] for s in a])
        c=mp.lu_solve(K,b)
        E=(b.T*c)[0]
        err=mp.norm(K*c-b,mp.inf)
        assert err<mp.mpf("1e-30")
        out.append(dict(flips=m,energy=float(E),unit_energy_margin=float(1/mp.sqrt(E)),error=float(err)))
    save("reversals-band",out)


def instrument():
    # Digit simulation with four samples and a final duplicate lowest weight.
    w=np.array([8,4,2,1,1])
    def response(i):
        mask=[]
        for k in w:
            mask.append(i>=k)
            if mask[-1]:
                i-=k
        return np.array(mask)
    strikes=[sum(w[response(i)&~response(i+1)])/16 for i in range(16)]
    assert max(strikes)==strikes[7]==7/16
    lo=.002+.005
    hi=strikes[7]-.002-.005
    save("reversals-test",[dict(n=n,cut=int(n*(lo+hi)/2)+1,false=binom.sf(int(n*(lo+hi)/2),n,lo),
                                 miss=binom.cdf(int(n*(lo+hi)/2),n,hi))
                            for n in (10,20,30,40,60)])


if __name__=="__main__":
    trials()
    enumeration()
    comparator()
    instrument()
