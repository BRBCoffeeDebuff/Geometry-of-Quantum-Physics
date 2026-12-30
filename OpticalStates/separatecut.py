"""50E. Nonsignalling transfer of a disagreement and the dark step size."""
from itertools import product,permutations
from math import pi,sin,cos
import numpy as np
from scipy.optimize import linprog
from common import save
from sixrays import PHI,labels
from phaseprice import maps,out
from twodials import quantum,S

SIG=np.array([1,-1,1])
CHOICES=list(product([0,1],repeat=3))
# Conditional response with the middle sign reversed.
ACTIONS=[(np.array(x),s) for x in CHOICES for s in S]


def indicator(settings,results):
    return np.array([int(all(a[i]==b for i,b in settings.items()) and
                         all(s[i]==b for i,b in results.items())) for a,s in ACTIONS])


def constraints(nonsignal,perfect=True):
    A=[];B=[]
    for u in CHOICES:
        A.append(indicator(dict(enumerate(u)),{}));B.append(1)
    if nonsignal:
        # All two-party marginals independent of the third reader's setting.
        for i in range(3):
            j,k=(i+1)%3,(i+2)%3
            for x,y,s,t in product([0,1],[0,1],[-1,1],[-1,1]):
                A.append(indicator({j:x,k:y,i:0},{j:s,k:t})-indicator({j:x,k:y,i:1},{j:s,k:t}))
                B.append(0)
    bounds=[]
    for a,s in ACTIONS:
        bad=perfect and min(a)==max(a) and min(s)!=max(s)
        bounds.append((0,0 if bad else 1))
    return np.array(A),np.array(B),bounds


def solve(f,data):
    A,B,bounds=data
    ans=linprog(-f,A_eq=A,b_eq=B,bounds=bounds,method="highs")
    assert ans.success
    return -ans.fun


def event(i,s):
    # One reader at node 1, the other two at 0. The paired event
    # interchanges node labels and reverses every answer.
    a=np.zeros(3,int);a[i]=1
    y=s*(2*a-1)
    return (indicator(dict(enumerate(a)),dict(enumerate(y))),
            indicator(dict(enumerate(1-a)),dict(enumerate(-y))))


def ns_test():
    rows=[]
    for ns,perfect in [(True,True),(True,False),(False,True)]:
        data=constraints(ns,perfect)
        for i,s in product(range(3),[-1,1]):
            a,b=event(i,s)
            mismatch=max(solve(a-b,data),solve(b-a,data))
            assert abs(mismatch-(0 if ns and perfect else 1))<1.e-10
            rows.append(dict(nonsignalling=int(ns),agreement=int(perfect),reader=i,
                             sign=s,possible_difference=mismatch))
    save("separatecut-boxes",rows)


def paired(i,s,t,delta):
    moving=np.zeros(3,int);moving[i]=1
    signs=s*(2*moving-1)*SIG
    k=np.flatnonzero((S==signs).all(axis=1))[0]
    a=labels()[k]
    assert a<6
    # Opposite phases for complementary answers, with a relative offset delta.
    u=t+pi+a*pi/3
    v=u+pi+delta
    a1=quantum(out(maps()["pair"],u),PHI+t+moving*delta)[k]
    a2=quantum(out(maps()["pair"],v),PHI+t+(1-moving)*delta)[7-k]
    return a1,a2


def step(N):
    delta=pi/N
    return N*(1-cos(delta))/(32*(1-sin(delta/2)))


def main():
    ns_test()
    data=[]
    rng=np.random.default_rng(5005)
    for N in [2,3,4,6,9,18,36,72,180,720,2880]:
        d=pi/N
        err=0.
        for t in rng.uniform(-pi,pi,3):
            for i,s in product(range(3),[-1,1]):
                a,b=paired(i,s,t,d)
                err=max(err,abs(a-(1-cos(d))/64),abs(a-b))
        assert err<1.e-10
        data.append(dict(steps=N,radians=d,dark=(1-cos(d))/64,early=step(N),
                         lower=1-step(N),scaled=N*step(N),error=err))
    save("separatecut-data",data)
    print(data[-1])


if __name__=="__main__":
    main()
