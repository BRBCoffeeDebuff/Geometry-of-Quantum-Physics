"""Remove the receiver's unobserved tail by a count bound, independently of source energy."""
from fractions import Fraction as F
from math import log,sqrt
import numpy as np
from common import save
from ramp import law,profile,conservative
from ratepurity import bound


def cantelli(mu):
    if mu<=1:
        return 1
    return mu/(mu+(mu-1)**2)


def certificate():
    N=384
    d=profile(512)
    D=F(1,1000)
    a,b=law(d[:N],F(0))
    table=sorted([(n,b[n],max(d[j-1]*a[n-j]/j for j in range(61,n+1))) for n in range(61,N+1)],
                 key=lambda row:-row[1])
    rows=conservative(table,D)
    threshold=rows[-1][1]
    assert rows[0][0]==169 and len(rows)==78
    steps=[]
    mu=F(0)
    for j,p in enumerate(d,1):
        mu+=p/j
        low=mu-D
        high=cantelli(low)
        passed=high<threshold
        if j==N:
            assert passed
        if j>=128:
            steps.append(dict(last=j,lower_mean=float(low),high_grade_cap=float(high),
                              last_used=float(threshold),passes=int(passed)))
    save("finiteband-data",steps)
    i,h,u=bound(rows,F(82,100),True)
    floor=(F(9,10)*F(82,100))**2*(1-u)/2
    assert floor>F(9685,100000)
    save("finiteband-certificate",[dict(N=N,mu=steps[N-128]["lower_mean"],
           high_cap=steps[N-128]["high_grade_cap"],last_used=float(threshold),
           allocated_grades=len(rows),t_exponent=i,H=float(h),U=float(u),pair_floor=float(floor))])


def moments(t):
    # Differentiate the probability recurrence by conditioning on one random cycle.
    a=np.zeros(len(t)+1)
    f=np.zeros_like(a)
    for n in range(1,len(a)):
        a[n]=(a[:n].sum()+t[:n].sum())/n
        f[n]=(f[:n].sum()+2*t[:n]@a[:n][::-1])/n
    return a,f


def challenge(rng):
    N=384
    j=np.arange(1,1537)
    d=np.array(profile(N),float)
    inside=np.r_[d,np.zeros(len(j)-N)]
    a0,b0=law(inside,0.)
    mean,second=moments(inside)
    w=inside/j
    assert np.max(abs(mean[1:]-np.cumsum(w)))<1e-9
    assert np.max(abs(second[1:]-np.r_[0.,np.cumsum(np.convolve(w,w))[:len(j)-1]]))<1e-9
    schemes={"blocked":np.zeros(len(j)-N),"open":np.ones(len(j)-N),
             "irregular":rng.uniform(0,1,len(j)-N)}
    rows=[]
    for scheme,tail in schemes.items():
        t=np.r_[0.,d,tail]
        a,b=law(t[1:],0.)
        for n in (385,512,768,1024,1536):
            reps=65536
            residue=np.full(reps,n)
            count=np.zeros_like(residue)
            while np.any(residue):
                k=rng.integers((residue>0).astype(int),residue+1)
                count+=rng.random(reps)<t[k]
                residue-=k
            rate=np.mean(count==1)
            se=sqrt(b[n]*(1-b[n])/reps)
            var=second[n]+mean[n]-mean[n]**2
            assert b[n]<=a0[n]+b0[n]+1e-10 and a0[n]+b0[n]<=cantelli(mean[n])+1e-10
            rows.append(dict(profile=scheme,grade=n,mean_band=mean[n],variance_band=var,
               band_at_most_one=a0[n]+b0[n],all_zero=a[n],all_one=b[n],binary=1-a[n],
               trials=reps,simulated_one=rate,se=se,z=(rate-b[n])/se))
    save("finiteband-stress",rows)


def calibrate(rng):
    d=np.array(profile(384),float)
    j=np.arange(1,385)
    partial=(d>0)&(d<1)
    n=np.where(partial,1000000,400000)
    error=.001/384
    radius=np.where(partial,np.sqrt(log(2/error)/(2*n)),-np.expm1(log(error)/n))
    hits=rng.binomial(n,d)
    assert np.all(hits[~partial]==n[~partial]*d[~partial])
    estimate=(abs(hits/n-d)/j).sum()
    allowance=(radius/j).sum()
    save("finiteband-calibration",[dict(trials=int(n.sum()),uniform_error=.001,
         radius_extreme=radius[0],radius_partial=radius[60],weighted_allowance=allowance,
         observed_cost=estimate,bound=allowance+estimate,qualified=int(allowance+estimate<=.001))])
    save("finiteband-partial",[dict(harmonic=i+1,transmission=d[i],probes=int(n[i]),
        hits=int(hits[i]),weighted_error=abs(hits[i]/n[i]-d[i])/(i+1)) for i in np.where(partial)[0]])


def main():
    certificate()
    rng=np.random.default_rng(3226000)
    challenge(rng)
    calibrate(rng)
    q=1e-8
    save("finiteband-outlier",[dict(launches=524288,ordinary=169,exceptional=10**k,
                frequency=q,mean=169*(1-q)+10**k*q,no_outlier=np.exp(524288*np.log1p(-q)))
                for k in (8,10,12,14,16)])


if __name__=="__main__":
    main()
