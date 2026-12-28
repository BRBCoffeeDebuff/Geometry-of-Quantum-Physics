"""Compare finite clock order by fractions and by direct microscopic strings."""
from fractions import Fraction as F
from math import sqrt,log,inf,exp
from decimal import Decimal
import numpy as np
from scipy.stats import binom
from common import save


def relation(m,n,r):
    if n==0:
        return int(m>0)-int(m<0)
    x=m*m-2*n*n if r=="sqrt2" else m-r*n
    if r=="sqrt2" and m*n<0:
        return 1 if m>0 else -1
    if r=="sqrt2" and n<0:
        x=-x
    return int(x>0)-int(x<0)


def number(r):
    return sqrt(2) if r=="sqrt2" else float(r)


def bounds(N,r):
    # Farey grid in the coordinate z=m/(m+n).
    fractions=sorted({F(a,b) for b in range(1,N+1) for a in range(b+1)})
    signs=[relation(z.numerator,z.denominator-z.numerator,r) for z in fractions]
    lo=max(z for z,v in zip(fractions,signs) if v<0)
    hi=min(z for z,v in zip(fractions,signs) if v>0)
    return lo/(1-lo),hi/(1-hi) if hi<1 else inf,0 in signs


def grid():
    rows=[]
    for r in (F(3,2),"sqrt2",F(5,3)):
        for N in range(2,65):
            lo,hi,tie=bounds(N,r)
            # Compare raw integer allocations without reducing rational slopes.
            pairs=[(m,n) for m in range(1,N) for n in range(1,N-m+1)]
            ratios=[F(m,n) for m,n in pairs]
            assert max((a for a in ratios if a<number(r)-1e-13),default=0)==lo
            assert min((a for a in ratios if a>number(r)+1e-13),default=inf)==hi
            rows.append(dict(r=str(r),ratio=number(r),N=N,lo=float(lo),hi=float(hi),tie=tie,
                     min_relative=float(lo)/number(r),max_relative=float(hi)/number(r)))
    save("order-data",rows)


def microscopic(m,n,r,s,beta):
    # Form every labeled string and its probability by tensor products.
    p=np.ones(1)
    k=np.zeros(1)
    for count,freq,step in ((m,1.,1.),(n,number(r),s)):
        e=1/(1+exp(beta*step))
        for _ in range(count):
            p=np.kron(p,[1-e,e])
            k=np.repeat(k,2)+np.tile([0.,freq],len(k))
    assert abs(p.sum()-1)<1e-11
    ix=np.argsort(k)
    p,k=p[ix],k[ix]
    cuts=np.r_[0,np.where(np.diff(k)>1e-11)[0]+1]
    high=np.maximum.reduceat(p,cuts)
    low=np.minimum.reduceat(p,cuts)
    # Higher clock totals must never be more populated than any lower one.
    diff=np.max(high[1:]-np.minimum.accumulate(low)[:-1])
    return max(0.,diff),np.max(high-low)


def direct():
    checks=[]
    for r in (F(3,2),"sqrt2",F(5,3)):
        for s in (1.8,1.5,1.51,number(r),1.3):
            for beta in (log(2),.26):
                for N in range(2,11):
                    best=max_tie=0.
                    for m in range(1,N):
                        gap,tie=microscopic(m,N-m,r,s,beta)
                        best=max(best,gap)
                        max_tie=max(max_tie,tie)
                    l,h,eq=bounds(N,r)
                    passes=float(l)-1e-12<=s<=float(h)+1e-12
                    assert passes==(best<=1e-11)
                    assert (eq and abs(s-number(r))>1e-11)==(max_tie>1e-11)
                    checks.append(dict(r=str(r),s=s,beta=beta,N=N,pass_order=passes,
                              inversion=best,tie_spread=max_tie))
    save("order-check",checks)


def first():
    rows=[]
    for r in (F(3,2),"sqrt2",F(5,3)):
        for shift in (.3,.1,.03,.01,.003,.001,-.01):
            s=number(r)+shift
            delta=F(str(shift))
            m=1
            for N in range(2,5001):
                # Start with the first numerator strictly above the smaller
                # slope in the bounded coordinate m/(m+n). Check signs exactly.
                while m<N and max(relation(m,N-m,r),relation(m-delta*(N-m),N-m,r))<=0:
                    m+=1
                n=N-m
                if n==0 or relation(m,n,r)*relation(m-delta*n,n,r)>=0:
                    continue
                logx=-m*log(3)-n*np.log1p(2**(-s))
                logy=logx+(m-s*n)*log(2)
                rows.append(dict(r=str(r),s=s,shift=shift,m=m,n=n,N=N,
                     chance_X=f"{Decimal(logx).exp():.12E}",chance_Y=f"{Decimal(logy).exp():.12E}",
                     chance_either=f"{Decimal(logx).exp()+Decimal(logy).exp():.12E}",
                     log10_trials_for_one=-np.logaddexp(logx,logy)/log(10)))
                break
            else:
                raise RuntimeError("witness search incomplete")
    save("order-cost",rows)


def design():
    rng=np.random.default_rng(3302001)
    size=.001
    q0=1.01/2
    groups=1000000
    rows=[]
    for case,s,tempB in (("common",1.5,1.),("mismatch",1.8,1.),
                         ("cooler_B",1.5,1.2),("masked",1.8,1.5/1.8)):
        pA=1/3
        pB=1/(1+2**(s*tempB))
        px=pA**5*(1-pB)**3
        py=(1-pA)**5*pB**3
        qlow=.99*px/(.99*px+1.01*py)
        qhi=1.01*px/(1.01*px+.99*py)
        x,y,z=rng.multinomial(groups,[px,py,1-px-py])
        d=x+y
        val=binom.sf(x-1,d,q0) if d else 1.
        ds=np.arange(2000,5001)
        critical=binom.isf(size,ds,q0)+1
        assert np.max(binom.sf(critical-1,ds,q0))<=size+1e-13
        too_few=binom.cdf(1999,groups,.99*(px+py))
        too_many=binom.sf(5000,groups,1.01*(px+py))
        lower=(1-too_few-too_many)*binom.sf(critical-1,ds,qlow).min()
        rows.append(dict(case=case,energy_ratio=s,betaB_over_betaA=tempB,groups=groups,
                   X=px,Y=py,low=qlow,high=qhi,worst_null=q0,min_reject_probability=lower,
                   seen_X=x,seen_Y=y,neither=z,p_value=val,reject=val<=size))
    save("order-test",rows)


if __name__=="__main__":
    grid()
    direct()
    first()
    design()
