"""50F. Fixed rotations and a nonsignalling trine comparison."""
from itertools import product
from math import pi,cos,sin,sqrt
import numpy as np
from scipy.optimize import linprog
from common import save
from twodials import S
from sixrays import effective
from phaseprice import maps,out
from twodials import quantum

AX=2*pi*np.arange(3)/3
D=(0,1,2)
K=2*(1-cos(pi/12))
P=(16-sqrt(237))/128
V=-15+2j*sqrt(3)
BOX=list(product(range(3),repeat=3))


def arrangements(i):
    j,k=(i+1)%3,(i+2)%3
    t=list(D);t[i],t[j]=t[j],t[i]
    a=list(D);a[i]=j
    return tuple(t),tuple(a),k


def ix(setting,mask):
    x=np.zeros((27,8))
    x[BOX.index(setting)]=mask
    return x.ravel()


def constraints(ns):
    M=[ix(x,1) for x in BOX];b=[1]*27
    if ns:
        for x,i in product(BOX,range(3)):
            if x[i]==0:
                continue
            y=list(x);y[i]=0
            for p,q in product([-1,1],repeat=2):
                mask=(S[:,(i+1)%3]==p)&(S[:,(i+2)%3]==q)
                M.append(ix(x,mask)-ix(tuple(y),mask));b.append(0)
    return np.asarray(M),np.asarray(b)


def maximize(f,matrix):
    A,b=matrix
    r=linprog(-f,A_eq=A,b_eq=b,bounds=(0,None),method="highs")
    assert r.success
    return -r.fun


def box_checks():
    rows=[]
    for ns in [True,False]:
        matrix=constraints(ns)
        for i,s in product(range(3),[1,-1]):
            t,m,k=arrangements(i)
            same=(S==s).all(axis=1)
            cost=ix(t,(S[:,i]!=s)&(S[:,k]==s))
            base=ix(D,same)-ix(m,same)
            gap=maximize(base-cost,matrix)
            missing=maximize(base,matrix)
            assert abs(gap-(0 if ns else 1))<1.e-10
            assert abs(missing-1)<1.e-10
            rows.append(dict(reader=i,sign=s,nonsignalling=int(ns),
                             violation=gap,omit_transposition=missing))
    save("turncut-boxes",rows)


def rates(a):
    # For each tested sign compute its dark input from the planned geometry.
    triples=[("base",D,1.,0,0)]
    for i in range(3):
        t,m,k=arrangements(i)
        triples.extend([("swap",t,2/3,i,k),("mixed",m,1/3,i,k)])
    rows=[]
    for name,t,w,i,k in triples:
        theta=a+AX[list(t)]
        E=effective(theta)
        for n,s in enumerate(S):
            if name=="base" and min(s)==max(s):
                continue
            if name=="swap" and s[i]==s[k]:
                continue
            if name=="mixed" and min(s)!=max(s):
                continue
            if name=="mixed":
                b=V*s[0]*np.exp(1j*(a+AX[i]))/128
                z=1/8
            else:
                B=s@np.exp(1j*theta)
                b=5/32*B/abs(B)
                z=5/32
            u=np.angle(-b)
            p=quantum(out(maps()["pair"],u),theta)[n]
            err=max(abs(p-(P if name=="mixed" else 0)),max(abs(E[n]-[z,b.real,b.imag,0])))
            assert err<1.e-10
            rows.append(dict(origin=a,kind=name,sites="".join(str(j+1) for j in t),
                             signs="".join("+" if x==1 else "-" for x in s),
                             phase=u,weight=w,rate=p,error=err))
    return rows


def main():
    box_checks()
    data=rates(0.)+rates(pi/6)
    assert len(data)==48
    save("turncut-rates",data)
    for a in np.random.default_rng(5006).uniform(-pi,pi,12):
        rates(a)
    x=np.linspace(0,pi/3,3601)
    y=np.array([1-np.max(np.cos(x[:,None]-a-np.arange(6)*pi/3),axis=1) for a in (0.,pi/6)])
    cap=np.minimum(K,y).sum(axis=0)
    assert abs(y[0].min())<1.e-10 and abs(cap.min()-K)<1.e-10
    save("turncut-coverage",[dict(degrees=x[i]*180/pi,one=y[0,i],two=y[1,i],
                                   capped=cap[i],floor=K) for i in range(0,len(x),10)])
    score=sum(v["weight"]*v["rate"]/(1 if v["kind"]=="mixed" else K) for v in data)
    assert abs(score-4*P)<1.e-10 and score<1/16
    print("ideal, tolerance, maximum error",score,(1/16-score)/(4+28/K),max(v["error"] for v in data))


if __name__=="__main__":
    main()
