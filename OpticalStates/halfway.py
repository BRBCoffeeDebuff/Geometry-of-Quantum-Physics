"""45P. Optimal coincidence floor at fixed binary overlap."""
from math import sqrt,exp,pi,acos
import numpy as np
from scipy.optimize import brentq,linprog,minimize_scalar
from common import save

DIST=(1-1/sqrt(2))**2


def ceiling(p,s):
    if p>=s:
        return 1.
    return (sqrt(s*p)+sqrt((1-s)*(1-p)))**2


def tangent(t,c,s):
    r=sqrt(c*(1-t+c))
    g=sqrt(t-t*t+2*c+2*r)
    k=sqrt(s*(1-s))
    F=2*(1-s)+(2*s-1)*t+2*k*g
    dt=2*s-1+k*(1-2*t-c/r)/g
    dc=k*(2+(1-t+2*c)/r)/g
    return F,dt,dc,F-t*dt-c*dc


def point(c,s):
    if c<=0:
        return s,0.,2-s
    if c>=s*s:
        return s,s,2.
    if s==1:
        return 1.,c,1+c
    lo=2*sqrt(c)
    hi=s+c/s
    deriv=lambda t:tangent(t,c,s)[1]
    if deriv(lo)<=0 or hi-lo<1.e-12:
        u=sqrt(c)
        return u,u,2*ceiling(u,s)
    t=brentq(deriv,lo,hi,xtol=1.e-14)
    p=(t+sqrt(max(0,t*t-4*c)))/2
    return p,c/p,tangent(t,c,s)[0]


def floor(z,s):
    if z<=2-s:
        return 0.
    if s==1:
        return z-1
    return brentq(lambda c:point(c,s)[2]-z,0,s*s,xtol=1.e-14)


def run():
    rows=[]
    controls=[]
    for s in (0.,.5,.75,1.,exp(-DIST),exp(-3*DIST),exp(-10*DIST)):
        for z in (1.,1.25,1.4,1.5,1.6,1.7,1.8,1.9,2.):
            c=floor(z,s)
            if c==0:
                p,q,A,B=s,0.,1.,1-s
            else:
                p,q,found=point(c,s)
                A,B=ceiling(p,s),ceiling(q,s)
                assert abs(found-z)<1.e-8
            assert abs(A+B-max(z,2-s))<1.e-8
            rows.append(dict(s=s,bright=z,minimum=c,p=p,q=q,first=A,second=B))
        for frac in (.001,.1,.3,.5,.75,.95):
            if s==0:
                continue
            c=s*s*frac
            p,q,top=point(c,s)
            # Search an angular family of rank-one binary effects on two pure states.
            state=np.array([sqrt(s),sqrt(1-s)])
            def prob(u):
                v=np.array([sqrt(u),sqrt(1-u)])
                return (v@state)**2
            f=lambda u:prob(u)+prob(c/u)
            opt=minimize_scalar(lambda u:-f(u),bounds=(sqrt(c),s),method="bounded",
                                options=dict(xatol=1.e-14))
            numeric=max(f(sqrt(c)),f(s),-opt.fun)
            assert abs(numeric-top)<1.e-8
            controls.append(dict(s=s,coincidence=c,bright=top,projection=numeric,
                                 check=abs(numeric-top),larger=p,smaller=q))
    save("halfway-data",rows)
    save("halfway-angle",controls)
    F,u,v,b=tangent(.74,.08,.75)
    assert u<0 and b<1.4 and v<2.4
    save("halfway-line",[dict(F=F,slope_t=u,slope_c=v,intercept=b)])


def mixtures():
    out=[]
    for s in (.5,.75,exp(-3*DIST)):
        for n in (8,16,32,64,128):
            p=np.linspace(0.,s,n+1)
            A=np.array([ceiling(x,s) for x in p])
            high=np.add.outer(A,A).ravel()
            both=np.outer(p,p).ravel()
            for total in (1.6,1.8):
                ans=linprog(both,A_ub=-high[None,:],b_ub=[-total],
                            A_eq=np.ones((1,len(high))),b_eq=[1],bounds=(0,None),method="highs")
                assert ans.success
                cost=floor(total,s)
                assert ans.fun>=cost-1.e-8
                out.append(dict(s=s,n=n,bright=total,grid=ans.fun,answer=cost,
                                difference=ans.fun-cost))
    save("halfway-lp",out)


def experiment():
    rows=[]
    scores=[]
    d=.0002
    for case in ("one","pairs","laser1","laser3","coins","local","threshold"):
        S=[]
        for j,x in enumerate([1.,0.,.5]):
            y=1-x
            if case in ("coins","threshold","local"):
                if x==.5 and case=="local":
                    p,q,_=point(floor(1.6,.75),.75)
                    l=r=(p+q)/2
                    c=p*q
                else:
                    l,r=.8*x,.8*y
                    c=0. if case=="threshold" else l*r
                v=[1-l-r+c,l-c,r-c,c]
            else:
                def blank(t):
                    if case.startswith("laser"):
                        return exp(-.8*int(case[-1])*t)
                    return (1-.8*t)*(1-(.008 if case=="pairs" else 0)*t)
                L,R=(1-d)*blank(x),(1-d)*blank(y)
                b=(1-d)**2*blank(1.)
                v=[b,R-b,L-b,1-L-R+b]
            assert min(v)>-1.e-10 and abs(sum(v)-1)<1.e-10
            if j==0:
                S.append(v[1]+v[3])
            elif j==1:
                S.append(v[2]+v[3])
            else:
                S.append(v[3])
            rows.append(dict(case=case,x=x,blank=v[0],left=v[1],right=v[2],both=v[3]))
        scores.append(dict(case=case,bright=S[0]+S[1],both=S[2],score=sum(S[:2])-2.4*S[2]-1.4))
    save("halfway-record",rows)
    save("halfway-score",scores)
    cut=min(r["score"] for r in scores[:2])/2
    bias=.002*(2+2.4)
    save("halfway-test",[dict(n=n,total=3*n,cut=cut,bias=bias,
                              risk=exp(-2*n*(cut-bias)**2/(2+2.4**2)))
                          for n in (1000,1500,2000,2500,3000)])


if __name__=="__main__":
    run()
    mixtures()
    experiment()
