"""38P. Repeated resonant probes, exact cutoff costs and adaptive-record test."""
from fractions import Fraction as Q
from math import pi, sqrt, exp, ceil, log, comb, factorial, isqrt
import numpy as np
from scipy.linalg import expm
from scipy.integrate import quad
from scipy.special import roots_legendre
from scipy.stats import poisson
from common import save


def necessary(k):
    take=np.ones(k+1,dtype=bool)
    take[0]=False
    for i in range(3,isqrt(k)+1,2):
        take[i*i::i*i]=False
    return np.flatnonzero(take)


def cover(k):
    # Independent exhaustive set cover. A relevant shot must zero at least one n.
    # No single area larger than the cost of the naive schedule is needed.
    limit=sum(pi/(2*sqrt(n)) for n in range(1,k+1))
    subsets={}
    for n in range(1,k+1):
        for odd in range(1,int(2*limit*sqrt(n)/pi)+1,2):
            area=odd*pi/(2*sqrt(n))
            mask=0
            for j in range(1,k+1):
                val=odd*odd*j
                u=isqrt(val//n)
                if u%2 and n*u*u==val:
                    mask |= 1<<(j-1)
            subsets[mask]=min(area,subsets.get(mask,np.inf))
    count={0:0}
    cost={0:0.}
    for mask,area in subsets.items():
        for m in list(count):
            dest=m|mask
            count[dest]=min(count.get(dest,np.inf),count[m]+1)
            cost[dest]=min(cost.get(dest,np.inf),cost[m]+area)
    return count[(1<<k)-1],cost[(1<<k)-1]


def blocks(angles,n):
    """Independent no-hit branch with a matrix exponential in each excitation block."""
    out=np.zeros(n+1)
    defect=0.
    for j in range(n+1):
        H=np.array([[0.,sqrt(j)],[sqrt(j),0.]])
        amp=1.+0j
        hits=0.
        for a in angles:
            g,e=expm(-1j*a*H)@np.array([amp,0j])
            hits+=abs(e)**2
            amp=g
        out[j]=abs(amp)**2
        defect=max(defect,abs(hits+out[j]-1))
    return out,defect


def product(angles,n):
    return np.prod(np.cos(np.outer(angles,np.sqrt(np.arange(n+1))))**2,axis=0)


def schedules():
    rows,counts,probes,check,trace,poisson_rows=[],[],[],[],[],[]
    for k in [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,25,64,100,1000,10000,100000]:
        need=necessary(k)
        angles=pi/(2*np.sqrt(need))
        cost=angles.sum()
        count=len(angles)
        bc,ba='',''
        if k<=16:
            bc,ba=cover(k)
            assert bc==count and abs(ba-cost)<1e-11
        counts.append(dict(cutoff=k,probes=count,width=cost,brute_count=bc,brute_area=ba,
              fraction=count/k,ratio=cost/sqrt(k)))
        if k not in [4,9,16,25,64,100]:
            continue
        for j,(s,a) in enumerate(zip(need,angles)):
            probes.append(dict(cutoff=k,probe=j+1,tuned_to=int(s),area=a))
        for name,aa in [('minimum',angles),('reverse',angles[::-1]),
                        ('identical',np.full(count,pi/2)),('gain_1.01',angles*1.01)]:
            approx=product(aa,k+1)
            state,defect=blocks(aa,k+1)
            err=max(abs(state-approx))
            assert err<1e-10 and defect<1e-10
            if name in ('minimum','reverse'):
                assert max(state[1:k+1])<1e-24
            if name=='identical':
                assert abs(state[4]-1)<1e-10
            rows.append(dict(cutoff=k,control=name,probes=count,width=aa.sum(),
                   vacuum=state[0],largest_miss=max(state[1:k+1]),miss_at_four=state[4],
                   beyond=state[k+1],integration_error=err,conservation=defect))
            for lam in (1.,8.):
                for n in (12,24,48,96,160):
                    b=product(aa,n)
                    w=poisson.pmf(np.arange(n+1),lam)
                    value=b@w
                    excess=b[1:]@w[1:]
                    tail=poisson.sf(n,lam)
                    poisson_rows.append(dict(cutoff=k,control=name,mean=lam,nmax=n,
                        blank=value,extra=excess,tail_bound=tail,ideal=exp(-lam)))
                    if n==160 and name=='minimum':
                        assert excess<=poisson.sf(k,lam)+1e-14
        if k==16:
            # One atom per step, count only when its energy goes up.
            for lam in (1.,8.):
                w=poisson.pmf(np.arange(161),lam)
                for name,aa in [('minimum',angles),('reverse',angles[::-1]),
                        ('identical',np.full(count,pi/2))]:
                    rem=w.copy()
                    used=0.
                    for j,a in enumerate(aa):
                        used+=a*sum(rem)
                        hit=rem*np.sin(a*np.sqrt(np.arange(161)))**2
                        rem-=hit
                        trace.append(dict(mean=lam,control=name,probe=j+1,hit=hit.sum(),
                             remaining=rem.sum(),excess=rem[1:].sum(),mean_area=used))
            # Compare the full photon-number filter with repeated equal pulses.
            for n,(u,v) in enumerate(zip(product(angles,32),
                                          product(np.full(count,pi/2),32))):
                check.append(dict(number=n,designed=u,repeat=v))
    save('stopping-data',rows)
    save('stopping-cost',counts)
    save('stopping-recipe',probes)
    save('stopping-grid',poisson_rows)
    save('stopping-trace',trace)
    save('stopping-number',check)


def test():
    # Certify the Gaussian contrast by the odd Taylor lower sum and rational moments.
    n=25
    a=Q(3,20)
    moments=[Q(81,50)**j for j in range(2*n+1)]
    for _ in range(4):
        moments=[sum(comb(j,k)*moments[j-k]*a**k/(k+1)
                   for k in range(0,j+1,2)) for j in range(2*n+1)]
    val=sum((-1)**j*moments[2*j]/factorial(j) for j in range(n+1))
    c=Q(5641,10000)
    assert c*c*Q(355,113)<1
    lower=3*a*c*val
    assert lower>Q(2073,100000)
    a=float(a)
    M=64.
    p=lambda m:3*a/(2*pi)*np.sinc(a*m/pi)**4
    mass=2*quad(p,0,M,epsabs=1e-13,epsrel=1e-13)[0]
    omitted=1/(pi*(M*a)**3)
    hi=omitted/(1-omitted)
    lo=(.02073-omitted)/(1-omitted)
    mid=(hi+lo)/2
    margin=(lo-hi)/2-.001
    trials=ceil(9*log(100)/(2*margin**2))
    assert mass>=1-omitted and margin>0
    save('stopping-test',[dict(floor=float(lower),excluded=1-mass,tail_bound=omitted,
          capped_max=hi,ideal_min=lo,late_min=lo-hi,midpoint=mid,bias=.001,
          launches=trials,risk=exp(-2*trials*margin**2/9))])
    rows=[]
    # Average conditional rotations over a coherent input X~N(m,1).
    # Stop at W=.6 for one outcome, extend to .9 or 1.8 for its complement.
    c=lambda x,w:np.cos(w*x)*exp(-.5*w*w)
    low=lambda x:.5*(1+c(x,.6))
    def two(x,w):
        return low(x)+.25*(1-c(x,.6)+c(x,w)-.5*(c(x,w+.6)+c(x,w-.6)))
    follow=lambda x:two(x,.3)
    long=lambda x:two(x,1.2)
    for case,blank,late in [('ideal',lambda x:np.exp(-x*x/4),lambda x:0.),
                  ('noisy',lambda x:np.exp(-x*x/4)/sqrt(2),lambda x:0.),
                  ('feedback',follow,lambda x:0.),('late',long,lambda x:long(x)-low(x)),
                  ('random',lambda x:.5*low(x)+.25*(1+c(x,1.62)),
                       lambda x:.25*(1+c(x,1.62)))]:
        def score(x):
            return blank(x)*np.cos(1.62*x)-late(x)
        ref=2*quad(lambda x:p(x)*score(x),0,M,epsabs=1e-13,epsrel=1e-13,limit=200)[0]/mass
        for n in (32,64,128,256,512):
            y,w=roots_legendre(n)
            x=M/2*(1+y)
            integrate=lambda f:M*(w@(p(x)*f(x)))/mass
            est=integrate(score)
            rows.append(dict(case=case,order=n,contrast=integrate(lambda z:
              blank(z)*np.cos(1.62*z)),late=integrate(late),score=est,
              adaptive_reference=ref,error=abs(ref-est)))
        assert abs(ref-est)<1e-9
        if case not in ('ideal','noisy'):
            assert est<hi
    save('stopping-scores',rows)


if __name__=='__main__':
    schedules()
    test()
