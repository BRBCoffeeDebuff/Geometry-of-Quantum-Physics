"""Joint assignment by two positive-intensity settings. No Monte Carlo fits."""
from fractions import Fraction
from math import ceil,log
from itertools import product
import numpy as np
from scipy.stats import poisson
from common import save


def configurations():
    lam=np.array([.5,.5])
    rows=[]
    for t1,t2 in [(1/2,3/8),(1/2,1/3),(1/2,1/4),(1/2,1/2)]:
        t=np.array([t1,t2])
        Z=np.exp(lam@(t-1))
        V=np.exp(lam@(t*t-1))
        analytic=V+np.exp(lam@(t[::-1]**2-1))-2*np.exp(lam@(t*t[::-1]-1))
        for L in [3,6,12,24]:
            n=np.array(list(product(range(L),repeat=2)))
            p=np.prod(poisson.pmf(n,lam),axis=1)
            q=np.prod(poisson.pmf(n,lam*t),axis=1)
            target=np.prod(t**n,axis=1)
            for name in ["correct","swapped","fraction","mimic","common jump","collision","miss","near"]:
                y=n.astype(float)
                miss=0.
                one=(n[:,0]==1)&(n[:,1]==0)
                if name=="swapped":
                    y=y[:,::-1]
                elif name=="fraction":
                    y[one]=[.5,.5]
                elif name=="mimic":
                    y[one]=[0.,np.log(t1)/np.log(t2)]
                elif name=="common jump":
                    # Both displays increase together on one percent of shots.
                    y=y+1
                elif name=="collision":
                    y[(n[:,0]==0)&(n[:,1]==1)]=[2.,0.]
                elif name=="miss":
                    miss=.01
                elif name=="near":
                    y[one]=[.9,.1]
                rounded=np.rint(y)
                dist=np.max(abs(rounded-y),axis=1)
                raw=np.prod(t**y,axis=1)
                score=np.where(dist<=.2,np.prod(t**rounded,axis=1),-1.)
                weight=.01 if name=="common jump" else 1.
                u=(1-miss)*(weight*score+(1-weight)*target)-miss
                square=(1-miss)*(weight*score**2+(1-weight)*target**2)+miss
                obs=p@square-2*Z*q@u+V
                actual=p@((1-miss)*weight*(score-target)**2+miss*(1+target)**2)
                first=p@((1-miss)*weight*(raw-target)**2+miss*(1+target)**2)
                extra=p@((1-miss)*weight*dist**2)
                rows.append(dict(t1=t1,t2=t2,cutoff=L,rule=name,initial=p@square,
                                 dim=q@u,measured=obs,conditional=actual,
                                 continuous_scalar=first,continuous_both=first+extra,
                                 analytic=analytic if name=="swapped" else "",
                                 discrepancy=abs(obs-actual)))
                if L==24:
                    assert abs(obs-actual)<1e-9
                    if name=="swapped":
                        assert abs(analytic-obs)<1e-9
                    if name=="mimic":
                        assert first<1e-13 and (extra>1e-4 if t1!=t2 else extra==0)
    save("ports-data",rows)


def designs():
    t=np.array([.5,.375])
    lam=np.array([.5,.5])
    Z=np.exp(lam@(t-1))
    V=np.exp(lam@(t*t-1))
    gap=2*(V-np.exp(lam@(t*t[::-1]-1)))
    p,q=np.exp(-sum(lam*t))*lam*t
    rows=[]
    for name,a,b,cost,settings in [("two settings",0.,gap,1+16*Z**2,2),
                                    ("first only on dim",p,q,1.,1)]:
        margin=abs(a-b)/2-.0005
        assert margin>0
        n=ceil(log(100)*cost/(2*margin**2))
        rows.append(dict(test=name,correct=a,swapped=b,gap=abs(a-b),
                         midpoint=(a+b)/2,bias=.0005,directional=.01,
                         per_setting=n,total=n*settings))
    save("ports-test",rows)


def sector():
    rows=[]
    q=.7
    t1,t2=.5,.375
    p=.5*np.exp(-1.)
    d=t1*t1
    distance=min(t1-t2,t2-d)
    for theta in [0.,.002,.02,.1,.25,np.pi/2]:
        c,s=np.cos(theta),np.sin(theta)
        R=np.array([[c,s],[-s,c]])
        # Only rotate the two one-excitation measurement vectors.
        E=(R[0,:,None]@R[0,None,:])
        D=2*p*s**2*distance**2
        limit=min(1.,np.sqrt(D/p)/distance)
        for phase in [0.,np.pi/2,np.pi]:
            x=np.array([np.sqrt(q),np.exp(1j*phase)*np.sqrt(1-q)])
            first=(x.conj()@E@x).real
            second=abs((R@x)[1])**2
            assert abs(first+second-1)<1e-13 and abs(first-q)<=limit+1e-12
            rows.append(dict(angle=theta,phase=phase,correct=q,first=first,second=second,
                             error=abs(first-q),score=D,bound=limit))
    save("ports-sector",rows)


def spacing():
    rows=[]
    for d in [2,3,4,8,16,32]:
        # Equal means summing to one maximize the smallest single-row weight.
        t=np.array([(2*d-j)/(4*d) for j in range(d)])
        gap=min(min(-np.diff(t)),min(t)-max(t)**2,1-max(t))
        p=np.exp(-1.)/d
        assert abs(gap-1/(4*d))<1e-13
        rows.append(dict(ports=d,minimum_single=min(t),maximum_single=max(t),
                         separation=gap,single_weight=p,
                         score_for_one_percent=p*gap**2*.01**2))
    save("ports-scale",rows)
    grid=[]
    for t1,t2 in [(Fraction(1,2),Fraction(3,8)),(Fraction(1,2),Fraction(1,3)),
                  (Fraction(1,2),Fraction(1,4))]:
        for L in [1,2,3,5,8,12,20]:
            z=sorted((t1**n*t2**k,n,k) for n in range(L+1) for k in range(L+1-n))
            gap,i=min((z[i+1][0]-z[i][0],i) for i in range(len(z)-1))
            grid.append(dict(t1=float(t1),t2=float(t2),limit=L,patterns=len(z),
                             inside_gap=float(gap),a1=z[i][1],a2=z[i][2],
                             b1=z[i+1][1],b2=z[i+1][2]))
    save("ports-tail",grid)


if __name__=="__main__":
    configurations()
    designs()
    sector()
    spacing()
