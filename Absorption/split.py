"""30F. Refine one occupied site, verify the continuum certificate and challenge the proposed test."""
from math import pi,cos,log,exp,sqrt,ceil
import numpy as np
from scipy.stats import binom
from common import save
from span import atoms
from split_cert import N,certificate,fixed,witness

SEED=3000601
TOL=1.e-9


def bracket():
    p,_=witness()
    c,b,t,err=atoms(np.linspace(0,.75,N+1),np.asarray(p)/sum(p))
    for sub in (1,4,16,64,256):
        l,h,e,r=certificate(sub)
        assert abs(c-float(l))<TOL and b<TOL
        yield dict(levels=N+1,subdivision=sub,lower=fixed(l),upper=fixed(h,True),
                   gap_ceiling=fixed(h-l,True),curvature_bound=float(r),phase_bound=float(e),
                   direct=c,wrong=b,blank=t,check=err)


def split_trial(a,p,j,step):
    new=np.insert(a,j+1,a[j]+step)
    new[j]-=step
    q=np.insert(p,j+1,p[j]/2)
    q[j]/=2
    assert np.all(np.diff(new)>0)
    before=atoms(a,p)[0]
    after=atoms(new,q)[0]
    def deficit(left,v):
        return abs(left)+abs(left+v)-2*abs(left+v/2)
    v=p*np.exp(2j*pi*a)
    slope=deficit(v[:j].sum(),v[j])+deficit(v[j+1:].sum(),v[j])
    return before,after,slope


def trials():
    rng=np.random.default_rng(SEED)
    for W in (.51,.60,.75,.57,.90,.5,1.):
        for i in range(11):
            if not i:
                a=np.array([0.,W/2,W])
                q=1/(2*(1-cos(pi*W))) if .5<W<1 else 1/3
                p=np.array([q,1-2*q,q])
                j=1
            else:
                a=W*np.r_[0.,np.sort(rng.uniform(.05,.95,i)),1.]
                p=rng.dirichlet(np.ones(len(a)))
                j=1 if a[1]<.5 else len(a)-2
            gap=min(a[j]-a[j-1],a[j+1]-a[j])
            for h in (1/4,1/32,1/256,1/2048,1/16384):
                d=gap*h
                b,c,s=split_trial(a,p,j,d)
                yield dict(W=W,trial=i,levels=len(a),position=a[j],step=d,before=b,after=c,
                           improvement=c-b,slope=(c-b)/d,limit=s,flipped=c<b-TOL)
    # A discrete five-site competitor for the exceptional W=1 case.
    assert abs(atoms(np.arange(5)/4,np.array([3,1,3,1,3])/11)[0]-
               (1-(4+sqrt(10))/22))<TOL


def slack():
    for W in (.25,.50,.60,.75,.90):
        a=np.array([0.,W/2,W])
        p=np.ones(3)/3
        c=atoms(a,p)[0]
        for d in (.01,.03,.07):
            x=np.r_[a,a+d]
            idx=np.argsort(x)
            gain=atoms(x[idx],np.tile(p/2,2)[idx])[0]-c
            assert gain>0
            yield dict(initial_span=W,shift=d,initial=c,improvement=gain)


def design():
    # Every score counts, with independent per-trial classification uncertainty.

    n=25000
    k=ceil(.535*n)
    assert k==13375
    c=1-.75/(1-cos(.75*pi))
    rng=np.random.default_rng(SEED+1)
    for bias in (0.,.00005):
        cap=(sqrt(.5)+sqrt(.0003))**2+bias
        size=max((1-.0003+bias)**n,binom.sf(k-1,n,cap))
        # Allow a wrong report with probability bias and reduce correct by bias.
        # This simultaneous worst case is realized by relabelling a correct answer.
        p=c-bias
        power=(1-bias)**n*binom.sf(k-1,n,p/(1-bias))
        sims=rng.multinomial(n,[p,bias,1-c],size=50000)
        hit=(sims[:,0]>=k)&(sims[:,1]==0)
        yield dict(n=n,min_correct=k,allowed_wrong=0,misclassification=bias,size_upper=size,
                   adverse_power=power,passes=bool(size<=.01 and power>=.95),
                   necessary_ceiling=1-.95**(1/n),replications=len(hit),sim_power=hit.mean())


if __name__=="__main__":
    save("split-data",list(bracket()))
    save("split-check",list(trials()))
    save("split-slack",list(slack()))
    save("split-cost",list(design()))
