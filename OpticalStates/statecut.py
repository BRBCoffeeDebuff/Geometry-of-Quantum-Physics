"""50M. A countable four-setting check of a single output state."""
from math import sqrt,pi
import numpy as np
from scipy.stats import binom
from scipy.optimize import brentq
from common import save
from phaseprice import X,Z,kron,I
from twodials import S
from zeropair import best,projections

D=np.array([1.,2.,44.,128.])
SET=[np.zeros(3),*[np.where(np.arange(3)==i,0.,pi/2) for i in range(3)]]
N=250000
LEVEL=.04
SYS=.0005
BOUND=47/223


def score(k):
    if k==0:
        return D[(S<0).sum(axis=1)]
    i=k-1
    return np.where(S[:,i]>0,6.,-48.)*S[:,(i+1)%3]*S[:,(i+2)%3]


def observable(k,errors):
    t=SET[k]+errors
    axes=[np.cos(u)*Z+np.sin(u)*X for u in t]
    return sum(w*kron(*[(I+b*h)/2 for b,h in zip(s,axes)]) for s,w in zip(S,score(k)))


def operator(shift):
    return observable(0,shift[0])+sum(observable(i,shift[i]) for i in range(1,4))/3


def projected(a,R):
    rows=[]
    for k,t in enumerate(SET):
        p=np.array([(1+R*projections(t+pi*(s<0),a)[0])/8 for s in S])
        assert abs(sum(p)-1)<1.e-10 and min(p)>=-1.e-10
        for s,q,w in zip(S,p,score(k)):
            rows.append(dict(setting=k,s="".join("+" if v>0 else "-" for v in s),
                             rate=q,value=w,contribution=q*w/(1 if k==0 else 3)))
    return rows


def main():
    A=operator(np.zeros((4,3)))
    assert abs(A-A.round()).max()<1.e-9
    assert max(abs(np.linalg.eigvalsh(A)-[0,0,0,0,13,60,60,134]))<1.e-9
    v=np.eye(8)[1]-np.eye(8)[2];v/=np.linalg.norm(v)
    assert abs(A@v).max()<1.e-9
    # Evaluate all 32 signed paths without imposing a matrix completion.
    data=projected(1/3,3/sqrt(40))
    save("statecut-events",data)
    R=best()
    witness=[]
    for name,d,r in [("right_angle",1/3,3/sqrt(40)),("optimum",R[1],R[2])]:
        rows=projected(d,r)
        value=sum(x["contribution"] for x in rows)
        assert abs(value-((267+(-3-6+132+384)*(-r)+(-3+18-396+384)*r*d)/8-27*r*d))<1.e-9
        assert value<0
        witness.append(dict(label=name,value=value,mark=(47+value)/223))
    save("statecut-data",witness)
    cut=int(binom.ppf(LEVEL,N,BOUND-SYS))-1
    assert binom.cdf(cut,N,BOUND-SYS)<=LEVEL<binom.cdf(cut+1,N,BOUND-SYS)
    p=witness[0]["mark"]
    runs=[]
    def add(name,q):
        runs.append(dict(label=name,launches=N,critical=cut,rate=q,
                         expected=N*q,reject=binom.cdf(cut,N,q)))
    add("null",BOUND)
    add("corrected",BOUND-SYS)
    add("right_angle",p)
    add("optimum",witness[1]["mark"])
    for m in np.arange(0.,.0061,.0002):
        add("miss_"+str(round(m*1.e6)),p+(1-p)*m)
    save("statecut-power",runs)
    miss=brentq(lambda x:binom.cdf(cut,N,p+(1-p)*x)-.9,0,.01)
    rng=np.random.default_rng(5013)
    shifts=[]
    for h in [0.,.0001,.0003,.001,.01,.1]:
        # Fixed local offsets of each X device differ from the Z offsets.
        delta=np.array([[0.,0.,0.],*[np.where(np.arange(3)==i,0,h) for i in range(3)]])
        worst=np.linalg.eigvalsh(operator(delta))[0]
        errors=rng.uniform(-h,h,(3,2))
        per=np.array([np.where(a==0,errors[:,0],errors[:,1]) for a in SET])
        alt=np.linalg.eigvalsh(operator(per))[0]
        assert min(alt,worst)/223>=-3*np.sin(h/2)-1.e-9
        shifts.append(dict(radians=h,common_X_min=worst,local_min=alt,mark_floor=(47+min(alt,worst))/223,
                           budget=3*np.sin(h/2)))
    save("statecut-angles",shifts)
    print(witness,cut,miss,runs[:4])


if __name__=="__main__":
    main()
