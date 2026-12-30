"""52O. Interference of the full input and a rotated wave."""
from math import cos,pi,sqrt,exp
import numpy as np
from scipy.linalg import expm
from scipy.stats import binom
from common import save

T=1/sqrt(3)
alpha=pi/2
angle=pi


def direct(n,t,u,phase,blank=0):
    # Two columns of the angular-momentum generator give a number-preserving split.
    total=n+blank
    j=np.arange(1,total+1)
    K=np.diag(np.sqrt(j*(total+1-j)),1)
    x=np.zeros(total+1,complex)
    x[blank]=1
    y=expm((K-K.T)*np.arccos(sqrt(t)))@x
    y*=np.exp(1j*(total-np.arange(total+1))*u)
    plus=(x+y*np.exp(1j*phase))/2
    minus=(x-y*np.exp(1j*phase))/2
    assert abs(np.linalg.norm(plus)**2+np.linalg.norm(minus)**2-1)<1.e-9
    return np.linalg.norm(plus)**2


def expected(n,t,u,phase):
    return (1+t**(n/2)*cos(n*u+phase))/2


def design():
    lo=T-.002
    hi=T+.002
    bad=hi**3
    null=(1+.9*hi+.1*bad)/2+.001
    alt=(1+.995*lo*cos(.009))/2-.001
    rows=[]
    for N in [4000,12000,24000,48000]:
        k=int(binom.isf(.025,N,null))+1
        rows.append(dict(n=N,threshold=k,null=null,size=binom.sf(k-1,N,null),
                         alternative=alt,power=binom.sf(k-1,N,alt)))
    return rows


def main():
    tests=[]
    for n in [*range(31),79]:
        for case,t,u,phase in [("quarter",T,alpha,angle),("invert",T,-alpha,angle),
                               ("edge",1.,alpha,angle),("real",T,0,0),
                               ("tilt",.73,.632,.11)]:
            q=direct(n,t,u,phase)
            err=abs(q-expected(n,t,u,phase))
            assert err<1.e-9
            tests.append(dict(case=case,order=n,probability=q,error=err))
    save("orderbit-data",tests)
    rng=np.random.default_rng(5215)
    mix=[]
    for i in range(25):
        v=rng.normal(size=21)+1j*rng.normal(size=21)
        p=abs(v)**2
        p/=sum(p)
        if i==0:
            p[:]=0
            p[[2,6]]=[.9,.1]
        if i==1:
            p[:]=0
            p[[2,3]]=[.9,.1]
        rate=sum(w*direct(n,T,alpha,angle) for n,w in enumerate(p))
        bound=max(0.,(2*rate-1-T**3)/(T-T**3))
        assert bound<=p[2]+1.e-9
        mix.append(dict(trial=i,pair=p[2],bright=rate,certified=bound))
    save("orderbit-mixtures",mix)
    ctl=[]
    for n,b in [(0,1),(0,2),(1,1),(2,1),(1,3),(2,4),(4,2)]:
        ctl.append(dict(signal=n,blank=b,actual=direct(n,T,alpha,angle,b),
                        assumed=expected(n,T,alpha,angle)))
    save("orderbit-blank",ctl)
    rows=[]
    for n in [2,6,10,14,62,122,242]:
        rows.append(dict(order=n,phase4=expected(n,1.,pi/2,pi),
                         phase5=expected(n,1.,2*pi/5,-4*pi/5),
                         phase6=expected(n,1.,pi/3,-2*pi/3),
                         interior=expected(n,T,alpha,angle)))
    save("orderbit-alias",rows)
    results=design()
    save("orderbit-power",results)
    print(max(r["error"] for r in tests),results[2],ctl[:3])


if __name__=="__main__":
    main()
