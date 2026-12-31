"""49Z. A constructive parent at every point of the scalar boundary."""
from math import pi,sqrt
from itertools import product
import numpy as np
from scipy.optimize import brentq
from mpmath import iv
from common import save
from partialsigns import V,threshold,rates,label,outcomes
from splitvote import critical

C=1/sqrt(2)


def g(t):
    return np.where(t<=C,1-np.sqrt(1-t*t),1+t-sqrt(2))


def gap(e,v):
    return rates(e)@g(V*v)-(1-C)


FLOOR=brentq(lambda e:gap(e,1),.66,.67,xtol=1.e-15)


def limit(e):
    if e<=FLOOR:return 1.
    return brentq(lambda v:gap(e,v),.9,1.,xtol=1.e-15)


def take(cap,h):
    return np.minimum(cap,np.maximum(0.,h-np.r_[0.,np.cumsum(cap[:-1])]))


def blocks(e):
    v=limit(e)
    r=rates(e)
    h,p=r[:2]
    j=[4,3,2]
    cap=np.r_[r[j],2*(h+p)-1]
    gain=np.r_[np.sqrt(1-(v*V[j])**2),C]
    best=take(cap,h)
    worst=take(cap[::-1],h)[::-1]
    span=(best-worst)@gain
    f=(v*V[0]*h-worst@gain)/span if span>1.e-14 else 0.
    assert -1.e-9<=f<=1+1.e-9
    given=worst+np.clip(f,0,1)*(best-worst)
    use=np.stack([given,cap-given])
    m=np.zeros((5,5))
    m[:2,j]=use[:,:3]
    m[j,:2]=m[:2,j].T
    m[:2,:2]=np.outer(use[:,-1],use[:,-1])/cap[-1]
    z=m.copy()
    z[:2,:2]*=C
    z[:2,j]*=gain[:3]
    z[j,:2]*=(v*V[j])[:,None]
    assert max(abs(z.sum(1)-r*v*V))<1.e-10
    assert max(abs(m.sum(1)-r))<1.e-10
    assert np.min(m-np.hypot(z,z.T))>=-1.e-10
    return m,z


PATTERNS=list(product([1,-1,0],repeat=3))


def lift(e,v):
    # Form all 27 by 27 parent effects for the two hypothetical choices.
    d=max(FLOOR,e)
    m,z=blocks(d)
    r=rates(d)
    probs=np.array([a["mass"] for a in outcomes(d,0.)])
    idx,b=map(np.array,zip(*(label(k) for k in PATTERNS)))
    q=np.divide(probs,r[idx],out=np.zeros(27),where=r[idx]>0)
    pp=np.outer(q,q)
    y=z[np.ix_(idx,idx)]*b[:,None]*v/limit(d)
    J=np.stack([pp*m[np.ix_(idx,idx)],pp*y,pp*y.T])
    if e<d:
        # Thin actual signs on each axis independently.
        pat=np.array(PATTERNS)
        a=pat[:,None,:]
        b=pat[None,:,:]
        t=e/d
        M=np.prod(np.where(b==0,a==0,np.where(a==b,t,np.where(a==0,1-t,0.))),axis=2)
        assert max(abs(M.sum(axis=0)-1))<1.e-10
        J=M@J@M.T
    return J


def test(e,v):
    J=lift(e,v)
    low=np.min(J[0]-np.hypot(J[1],J[2]))
    error=max(abs(J.sum(axis=(1,2))-[1,0,0]))
    for j in range(2):
        ref=np.zeros((3,27))
        for k,f in enumerate(outcomes(e,j*pi/2)):
            ref[0,k]=f["mass"]
            ref[j+1,k]=f["mass"]*f["sign"]*v*V[f["flag"]]
        error=max(error,np.max(abs(J.sum(axis=2-j)-ref)))
    assert error<1.e-10 and low>-1.e-10
    return dict(eff=e,visibility=v,threshold=limit(e),gap=gap(e,v),minimum=low,error=error)


def brackets():
    # Enclose the few signs used to locate the curve, without the numerical root.
    iv.dps=30
    def f(eta,vis):
        e=iv.mpf(eta);v=iv.mpf(vis)
        d=1-e
        t=[v*39/40,v*5/6,v*5/8,v/8]
        p=[5*e**3/8,9*e**2*d/4,3*e*d*d,3*e**3/8]
        h=iv.sqrt(2)
        assert t[1]>1/h and t[2]<1/h
        return sum(r*(1+u-h if j<2 else 1-iv.sqrt(1-u*u))
                   for j,(r,u) in enumerate(zip(p,t)))-1+1/h
    assert f(".66","1")<0 and f(".67","1")>0
    assert f(".6655393306","1")<0 and f(".6655393307","1")>0
    assert f(".76",".965")>iv.mpf(".001")
    assert f("1",".9")<iv.mpf("-.0009")


def main():
    brackets()
    assert abs(limit(1)-critical())<1.e-12
    assert .6655393<FLOOR<.6655394
    assert gap(.76,.965)>.001 and gap(1,.9)<-.0009
    rng=np.random.default_rng(4926)
    rows=[]
    for e in [0.,FLOOR,.66,.67,.76,.87,1.,*rng.uniform(0,1,80)]:
        rows.extend([test(e,limit(e)),test(e,rng.random()*limit(e))])
    save("onebound-data",rows)
    compare=[]
    for e in np.linspace(0,1,51):
        v=limit(e)
        lo,hi,_=threshold(rates(e),96)
        assert lo-1.e-9<=v<=hi+1.e-9
        compare.append(dict(eff=e,threshold=v,inner=lo,outer=hi))
    save("onebound-compare",compare)
    print(FLOOR,limit(.8),limit(.9),limit(.98),max(k["error"] for k in rows))
    # Generalization fails for two different positive contrasts.
    assert np.dot([.1,.9],g(np.array([1.,.65])))<1-C
    assert .9*.65>.8*C


if __name__=="__main__":
    main()
