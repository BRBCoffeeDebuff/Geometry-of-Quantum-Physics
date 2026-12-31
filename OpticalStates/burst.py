"""41H. Occupation tails from one more annihilator, with no input grade ceiling."""
from math import sqrt,pi,exp,log,ceil,factorial
import numpy as np
from scipy.optimize import brentq
from scipy.stats import binom
from common import save
from resolved import moments,determinant
from fewpairs import bound


def sector(mu,r,h,l):
    A=np.zeros((l+2,l+1))
    for k in range(l+1):
        A[k,k]=sqrt(mu)+2*k/sqrt(h)
        A[k+1,k]=sqrt((k+1)*mu)
        if k:
            A[k-1,k]=sqrt(k*(mu+r))
    return np.linalg.norm(A,2)**2


def moment_floor(p,r,h,phase=None):
    if phase is not None:
        return bound(p-phase,r,h)
    if p*p<=r/(r+1)/h:
        return 0.
    f=lambda x: x*x-bound(p*p-x,r,h)
    return brentq(f,0.,1.,xtol=1.e-15)**2


def probability(p,r,h=1,cut=1.1,phase=None):
    B=moment_floor(p,r,h,phase)
    c1=sector(cut,r,h,1)
    c2=sector(cut,r,h,2)
    small=B/((c2+1)*(c2+2))
    large=(cut-1)**2/(cut*(1+c1))
    return dict(r=r,h=h,p=p,split=cut,phase="free" if phase is None else phase,
                pair=B,c1=c1,c2=c2,small=small,large=large,multiple=min(small,large))


def checks():
    rows,stability=[],[]
    for d in [1,2,3,4]:
        for h in [1,2,3]:
            for deg,phi in [(45.,0.),(23.,.817),(41.,1.2)]:
                t=deg*pi/180
                mats=moments(d,d+1,t,phi,h)
                values=np.zeros(4)
                values[:min(4,len(mats))]=mats[:4]
                low=moments(d,d,t,phi,h)
                err0=max(abs(mats-low))
                errors=[]
                for radius in [.6,1.,1.8]:
                    z=determinant(d,t,phi,h,radius)[:4]
                    other=np.zeros(4)
                    other[:len(z)]=z*np.array([factorial(j)**2 for j in range(len(z))])
                    err=abs(values-other)
                    errors.append(max(err/(1.e-9+1.e-8*abs(values))))
                    stability.append(dict(d=d,h=h,angle=deg,phase=phi,radius=radius,
                               depth_error=err0,max_error=max(err),scaled=errors[-1]))
                assert err0<1.e-10 and errors[1]<1
                for copies in [1,2]:
                    _,x,y,z=values
                    m,a,b=(x,y,z) if copies==1 else (2*x,2*y+2*x*x,2*z+6*x*y)
                    P=sector(m,copies,h,1)*m
                    U=sector(m,copies,h,2)*a
                    assert max(a-P,b-U)<1.e-9
                    rows.append(dict(shift=d,h=h,angle=deg,phase=phi,copies=copies,
                             mean=m,second=a,third=b,second_cap=P,third_cap=U))
    save("burst-data",rows)
    save("burst-accuracy",stability)


def stress():
    curve=[]
    for r in [1,2,3,4,8,16,32,128]:
        for h in [1,2]:
            p=(1+sqrt(r/(r+1)/h))/2
            curve.append(probability(p,r,h))
            for j in range(81,101):
                curve.append(probability(j/100,r,h))
    save("burst-curve",curve)
    rows=[]
    for r in [1,2,4,8]:
        for h in [1,2]:
            for mu in [1.1,1.2,2.,5.,10.,100.,1000.]:
                x=sector(mu,r,h,1)
                high=(mu-1)**2/(mu*(1+x))
                assert high>=probability(.9,r,h)["large"]-1.e-13
                rows.append(dict(r=r,h=h,mu=mu,c1=x,c2=sector(mu,r,h,2),large=high))
    save("burst-stress",rows)
    examples=[]
    for K in [2,4,10,100,1000,1000000]:
        q=.1/(K*(K-1))
        mu=.9+K*q
        cap=sector(mu,2,1,2)
        examples.append(dict(K=K,p=.9,multiple=q,mean=mu,pair=.1,third=.1*(K-2),
                             ratio=K-2,limit=cap,violates=bool(K-2>cap)))
    save("burst-broken",examples)
    pois=[]
    for x in [.0001,.01,.1,1.,10.,100.]:
        q=1-(1+x)*exp(-x)
        c=sector(x,1,1,2)
        assert x<=c and q>=x*x/(c+2)/(c+1)-1.e-13
        pois.append(dict(mu=x,one=x*exp(-x),multi=q,second=x*x,third=x**3,limit=c))
    save("burst-coherent",pois)


def design():
    rows=[]
    for phase in [None,.01]:
        comparison=probability(.90,2,phase=phase)
        w=.9*comparison["multiple"]
        for false in [.0002,1.e-6,1.e-7,0.]:
            t=(w+false)/2
            info=dict(**comparison,reported=w,false=false,threshold=t)
            if false>=w:
                rows.append(dict(**info,passes=False,n="",singles="",at_most="",risk="",miss="",calibration=""))
                continue
            # Try multiples of 1e5, without adapting to observed data.
            n=np.arange(1,1001,dtype='int64')*100000
            hit=(94*n+99)//100
            multi=np.floor(t*n).astype(int)
            risk=np.maximum(binom.sf(hit-1,n,.91),binom.cdf(multi,n,w))
            miss=binom.cdf(hit-1,n,.97)+binom.sf(multi,n,false)
            good=np.flatnonzero((risk<=.01)&(miss<=.01))
            assert len(good)>0
            i=good[0]
            rows.append(dict(**info,passes=True,n=n[i],singles=hit[i],at_most=multi[i],
                             risk=risk[i],miss=miss[i],
                             calibration=ceil(log(.01)/np.log1p(-false)) if false else "ideal"))
    save("burst-test",rows)


if __name__=="__main__":
    checks()
    stress()
    design()
