"""41Z. Exact inertia versus direct receiver calculations near ratio two."""
from fractions import Fraction as Q
from math import sqrt,pi,log,exp,ceil
import numpy as np
from scipy.special import roots_legendre,eval_legendre
from numpy.polynomial.legendre import legvander
from common import save


def exact(c,w2,family):
    # Remaining determinant sign after the indefinite pivot in the note.
    c=Q(str(c))
    s=Q(39,77)*w2
    if family=="sum":
        A,K=4*c,2*(1+c)
        eta=K/9
        return 2*(2*A-2*eta*K-8*s)-(K-3*eta)**2
    t=4*(c+1)/9
    return 8*(t-1)*(c-t)-t*t-s


def basis(x):
    return legvander(x,8)*np.sqrt(.5+np.arange(9))


def source(c,w2,family,alter="none",n=40):
    # Work in scaled coordinates. Rank and trace are unchanged by dilation.
    w=sqrt(w2)
    y,weight=roots_legendre(n)
    h=eval_legendre(4,y)
    if alter=="even_error":
        h+=.15
    if alter=="odd_error":
        h+=.2*y
    s=(weight*h*h)@(w*y)**2/(weight@(h*h))
    u=w*y[:,None]
    v=w*y
    d=u-v
    if family=="sum":
        B=(u+v)**2+1j*(2*(1+c)/9)*d-4*s
    else:
        B=u*v-1j*(4*(1+c)/9)*d-s
    R=(weight*h)[:,None]*basis(y)
    C=R.T@((2-1j*d)*(2*c-1j*d)*B)@R
    assert abs(np.trace(C))<1.e-11
    val,V=np.linalg.eigh((C+C.conj().T)/2)
    order=np.argsort(abs(val))[::-1]
    eig=val[order[:4]]
    U=V[:,order[:4]]
    p=eig>0
    num=(eig>1.e-10*max(abs(eig))).sum()
    neg=(eig< -1.e-10*max(abs(eig))).sum()
    if alter=="none":
        want=3 if exact(c,w2,family)>0 else 2
        if num+neg==4:
            assert num==want
    mass=sum(eig[p])
    A=U[:,p]*np.sqrt(eig[p]/mass)
    D=U[:,~p]*np.sqrt(-eig[~p]/mass)
    assert max(abs(np.linalg.norm(X)**2-1) for X in (A,D))<1.e-8
    assert np.linalg.norm(A.conj().T@D)<1.e-10
    return (A,D,w),dict(pos=int(num),neg=int(neg),ratio=min(abs(eig))/max(abs(eig)),
                         omitted=abs(val[order[4]])/max(abs(eig)),s=s)


def response(pair,a,b,n=88,scale=1.):
    # The inputs are recovered eigenmodes. No polynomial factorization is used.
    plus,minus,w=pair
    t,W=roots_legendre(n)
    V=basis(t)
    k=(W*sqrt(w*scale*b/pi)/(scale*(2+w*t)-np.asarray(a)[...,None]+1j*b))@V
    return tuple(np.sum(abs(k@X)**2,axis=-1) for X in (plus,minus))


def gap(pair,grid,b,n=88):
    y,z=response(pair,grid,b,n)
    return np.max(abs(y-z))


def tv(pair,n):
    plus,minus,w=pair
    t,W=roots_legendre(n)
    V=basis(t)
    f,g=[np.sum(abs(V@X)**2,axis=-1) for X in (plus,minus)]
    return W@abs(f-g)/2


def power(pair):
    A,D,w=pair
    low=np.linalg.norm(A.conj().T@D)**2
    high=np.linalg.norm(D.conj().T@D)**2
    assert D.shape[1]==1 and abs(high-1)<1.e-10 and low<1.e-12
    bias=.01
    n=ceil(log(100)/(2*(.5-bias)**2))
    cut=n//2+1
    rng=np.random.default_rng(4134)
    rows=[]
    for name,p in [("mixture",bias),("pure",1-bias)]:
        hits=rng.binomial(n,p,100000)
        err=np.mean(hits>=cut) if name=="mixture" else np.mean(hits<cut)
        rows.append(dict(case=name,ideal=0. if name=="mixture" else 1.,
             adverse=p,n=n,cut=cut,risk=exp(-2*n*(.5-bias)**2),synthetic=err))
    save("tworates-test",rows)


def run():
    rows=[]
    fine=[]
    broken=[]
    drift=[]
    curve=[]
    for c in (1.1,1.5,1.9,1.99,1.9999,2.,2.0001,2.01,2.1,3.,4.,8.):
        w2=min(Q(1),abs(Q(str(c))-2))/100 if c!=2 else Q(1,100)
        for family in ("sum","product"):
            pair,info=source(c,w2,family)
            x=np.linspace(.01,6,501)
            sign=exact(c,w2,family)
            p=gap(pair,x,1.)
            q=gap(pair,x,c)
            g=gap(pair,x,.7)
            assert max(p,q)<1.e-8
            r,s=response(pair,2.4,.7)
            u,v=response(pair,2.4*3,.7*3,scale=3.)
            assert max(abs(u-r),abs(v-s))<1.e-10
            rows.append(dict(c=c,family=family,w=sqrt(w2),exact=str(sign),wanted=3 if sign>0 else 2,
                 **info,first=p,second=q,third=g,spectral_tv=tv(pair,1024),
                 scale_error=max(abs(u-r),abs(v-s))))
            if sign<0:
                continue
            for n in [6,10,24,48,96,192]:
                fine.append(dict(c=c,n=n,pitches=len(x),first=gap(pair,x,1.,n),
                  third=gap(pair,x,.7,n),spectral_tv=tv(pair,n)))
            for points in (27,91,361,1441):
                grid=np.linspace(.01,6,points)
                fine.append(dict(c=c,n=88,pitches=points,first=gap(pair,grid,1.),
                  third=gap(pair,grid,.7),spectral_tv=tv(pair,88)))
            for d in [-.02,-.01,-.001,0.,.001,.01,.02]:
                drift.append(dict(c=c,d=d,mismatch=gap(pair,x,c+d)))
            for change in ("even_error","odd_error"):
                wrong,_=source(c,w2,family,change)
                broken.append(dict(c=c,change=change,first=gap(wrong,x,1.),second=gap(wrong,x,c)))
            if c==1.5:
                power(pair)
                plus,minus,w=pair
                t=np.linspace(-1.,1.,501)
                V=basis(t)
                l,s=[np.sum(abs(V@X)**2,axis=-1)/w for X in (plus,minus)]
                save("tworates-spectra",[dict(x=2+w*z,mixed=p,pure=q)
                                          for z,p,q in zip(t,l,s)])
                # Move the band center to the spectral edge, then remove the
                # negative half and normalize the remaining preparations.
                t,W=roots_legendre(128)
                t,W=(1+t)/2,W/2
                E=basis(t)
                R=(W*sqrt(w)/(w*t-x[:,None]+1j))@E
                rates=[]
                for X in (plus,minus):
                    normalization=W@np.sum(abs(E@X)**2,axis=-1)
                    rates.append(np.sum(abs(R@X)**2,axis=-1)/(pi*normalization))
                broken.append(dict(c=c,change="cut_band",first=max(abs(rates[0]-rates[1])),
                                   second=""))
                for b in (1.,1.5,.7):
                    one,two=response(pair,x,b)
                    for pitch,l,r in zip(x,one,two):
                        curve.append(dict(a=pitch,b=b,mixed=l,pure=r,gap=l-r))
    save("tworates-data",rows)
    save("tworates-fine",fine)
    save("tworates-broken",broken)
    save("tworates-drift",drift)
    save("tworates-scan",curve)


if __name__=="__main__":
    run()
