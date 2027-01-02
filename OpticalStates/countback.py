"""51G. A clipped source monitor and an all-launch sign test."""
from math import sqrt,pi,log,floor,fsum
from itertools import product
import numpy as np
from scipy.stats import binom
from scipy.optimize import linprog
from common import save

M=4096
N=50000
L=2000000
eps=.001+pi/(4*M)
c=sqrt(22)/(6*pi)
d=sqrt(2)/pi-c
eta0=.900
cap=1.010
radius=3*sqrt(log(1/.005)/(2*L))
monitor=floor(L*(eta0*cap-radius))
p0=.5+(c+eps)*cap+d*.8
k=int(binom.isf(.04,N,p0))+1


def tails(n,p,l):
    # For upper tail near its transition use ratios of adjacent masses.
    a=int((n+1)*p)
    terms=[(a,1.)]
    for step in [1,-1]:
        i=a
        v=1.
        while v>1.e-45 and 0<=i+step<=n:
            v*=(n-i)*p/((i+1)*(1-p)) if step>0 else i*(1-p)/((n-i+1)*p)
            i+=step
            terms.append((i,v))
    return fsum(q for i,q in terms if i>=l)/fsum(q for i,q in terms)


def meter():
    s=np.array(list(product([-1,1],repeat=2)))
    a=pi*np.arange(2*M)/M
    x=np.cos(a[:,None])*s[:,0]+np.sin(a[:,None])*s[:,1]
    # Adjacent signs select complementary endpoints. Break ties using the declared axis.
    pred=x[:M]>=0
    good=np.vstack((pred,~pred))
    prob=(1+x)**2/8
    assert np.max(abs(prob.sum(axis=1)-1))<1.e-10
    exact=(prob*good).sum()/len(a)
    assert abs(exact-(.5+sqrt(2)/pi))<pi/(4*M)
    return exact


def main():
    out=[]
    power=.5+.96*sqrt(2)/pi-eps-4*.00025-.001
    for tag,n,p,q in [("null",N,p0,k),("forecast",N,power,k),
                      ("monitor_fail",L,.901,monitor+1),("wrong_phase",N,.5,k)]:
        tail=binom.sf(q-1,n,p)
        check=tails(n,p,q)
        assert abs(tail-check)<1.e-8
        out.append(dict(case=tag,size=n,prob=p,threshold=q,upper_tail=tail,check=check))
    assert out[0]["upper_tail"]<=.04<binom.sf(k-2,N,p0)
    joint=out[1]["upper_tail"]*(1-out[2]["upper_tail"])
    save("countback-data",out)
    # Test the affine bound on all mixtures of a finite truncation.
    J=np.arange(51)
    gain=np.array([0.,sqrt(2)/pi,2*c]+[.5]*48)
    rows=[]
    for w in np.linspace(0.,1.,11):
        maxscore=linprog(-gain,A_ub=[np.minimum(J,3)],b_ub=[cap],A_eq=[J*0+1,J==1],b_eq=[1,w],method="highs")
        assert maxscore.success and -maxscore.fun<=c*cap+d*w+1.e-10
        rows.append(dict(single=w,ceiling=.5+c*cap+d*w,lp=.5-maxscore.fun,
                         grid_ceiling=.5+(c+eps)*cap+d*w))
    save("countback-mixtures",rows)
    scan=[]
    for efficiency in np.linspace(.80,1.,101):
        prob=.5+efficiency*sqrt(2)/pi-eps-.002
        scan.append(dict(efficiency=efficiency,correct=prob,joint=binom.sf(k-1,N,prob)*(1-out[2]["upper_tail"])))
    save("countback-power",scan)
    checks=[]
    for j in [0,1,2,3,4,8,20,1000,1000000]:
        mass=binom.pmf(np.arange(3),j,eta0)
        mean=3-mass@np.arange(3,0,-1)
        assert mean>=eta0*min(j,3)-1.e-10
        if j>=2:
            assert mass[1]<=.18+1.e-10
        checks.append(dict(incoming=j,detected_clip=mean,lower=eta0*min(j,3),detected_one=mass[1]))
    save("countback-monitor",checks)
    print(meter(),p0,k,monitor,power,joint,(.901-.18)/.82,out[:3])


if __name__=="__main__":
    main()
