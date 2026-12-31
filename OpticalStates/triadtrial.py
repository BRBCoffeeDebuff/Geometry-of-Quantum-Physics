"""50G. Cost of the two-trine test with a calibrated qubit input."""
from math import sin,cos,pi,log,log1p,ceil
import numpy as np
from scipy.stats import binom
from scipy.optimize import brentq
import mpmath as mp
from twodials import S,quantum
from phaseprice import maps,out
from common import save
from turncut import rates,AX,P,K

ANGLE=pi/180
N=250000
LEVEL=.04


def weights(delta):
    return 2*(1-cos(pi/12-delta)),1-2*sin(delta/2)


def pay(v,k):
    return v["weight"]/(1. if v["kind"]=="mixed" else k)


def prob(data,k,delta):
    samples=[]
    for row in data:
        ix=[int(s)-1 for s in row["sites"]]
        mask=np.array([1 if s=="+" else -1 for s in row["signs"]])
        i=np.flatnonzero((S==mask).all(axis=1))[0]
        p=quantum(out(maps()["pair"],row["phase"]+delta),row["origin"]+AX[ix])[i]
        samples.append(p*pay(row,k))
    return sum(samples)/sum(pay(v,k) for v in data)


def independent(n,p,k):
    with mp.workdps(50):
        q=mp.mpf(float(p))
        v=(1-q)**n
        total=v
        for j in range(k):
            v*=(n-j)*q/((j+1)*(1-q))
            total+=v
        return float(total)


def main():
    k,eta=weights(ANGLE)
    B=4+28/k
    null=eta/(16*B)
    cut=int(binom.ppf(LEVEL,N,null))-1
    assert binom.cdf(cut,N,null)<=LEVEL<binom.cdf(cut+1,N,null)
    assert abs(independent(N,null,cut)-binom.cdf(cut,N,null))<1.e-10
    data=rates(0.)+rates(pi/6)
    assert abs(sum(pay(v,k) for v in data)-B)<1.e-10
    ids=sorted({round(v["phase"]%(2*pi),9) for v in data})
    count=ceil(log(.01/len(ids))/log1p(-sin(ANGLE/2)**2))
    nominal=prob(data,k,0.)
    assert abs(nominal-4*P/B)<1.e-10
    assert 1/(16*(4+28/K))-sin(ANGLE/2)<0
    rows=[]
    rng=np.random.default_rng(5007)
    def add(name,p):
        exact=binom.cdf(cut,N,p)
        est=np.mean(rng.binomial(N,p,size=50000)<=cut)
        assert abs(exact-est)<.012
        rows.append(dict(model=name,launches=N,critical=cut,rate=p,
                         mean=N*p,reject=exact,replay=est))
    add("null_boundary",null)
    add("ideal",nominal)
    add("fair_signs",.125)
    for d in [-1,-.5,.5,1,2]:
        add("degree_"+str(d),prob(data,k,d*ANGLE))
    for miss in [1,5,10,20,30,40,50,60,80,100,200]:
        add("miss_ppm_"+str(miss),nominal+(1-nominal)*miss*1.e-6)
    save("triadtrial-data",rows)
    q=brentq(lambda x:binom.cdf(cut,N,nominal+(1-nominal)*x)-.9,0.,.001,xtol=1.e-15)
    save("triadtrial-design",[dict(K=k,eta=eta,B=B,phases=len(ids),per_phase=count,
                                   total=count*len(ids),max_miss=q,critical=cut,
                                   at_next=binom.cdf(cut+1,N,null))])
    save("triadtrial-draw",[dict(sites=v["sites"],origin=v["origin"],phase=v["phase"],
                                 sign=v["signs"],probability=pay(v,k)/B) for v in data])
    print("Null, cutoff, power, 90% miss rate",null,cut,rows[1]["reject"],q)
    print("Audit",len(ids),count,len(ids)*count)


if __name__=="__main__":
    main()
