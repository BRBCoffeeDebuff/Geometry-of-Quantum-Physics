"""Joint energy laws with identical rows, columns and totals but different recipients."""
from math import exp,log,ceil
import numpy as np
from scipy.stats import poisson,binom
from common import save

a,b,delta=1.4,.6,.02
S=np.array([[0,1,-1],[-1,0,1],[1,-1,0]])
N=32
n=np.arange(N)
i,j=n[:,None],n[None,:]
p=np.outer(poisson.pmf(n,a),poisson.pmf(n,b))
q=p.copy()
q[:3,:3]+=delta*S
assert q.min()>=0


def law(x,y,alt):
    return exp(a*(x-1)+b*(y-1))+delta*(y-x)*(1-x)*(1-y)*alt


def cells():
    rows=[]
    for r in range(3):
        for s in range(3):
            rows.append(dict(first=r,second=s,product=p[r,s],other=q[r,s],score=int(S[r,s]),
                          change=q[r,s]-p[r,s]))
    save("ports-data",rows)
    rows=[]
    for m in (3,5,8,12,16,24,32):
        u,v=p[:m,:m],q[:m,:m]
        total=max(abs((u-v)[(i+j)[:m,:m]==k].sum()) for k in range(2*m-1))
        err=max(np.max(abs((u-v).sum(axis=0))),np.max(abs((u-v).sum(axis=1))),total)
        gf=max(abs(np.sum(v*x**i[:m]*y**j[:,:m])-law(x,y,True))
               for x,y in [(1,1),(.25,.8),(.8,.8),(.9,.1)])
        tail=poisson.sf(m-1,a)+poisson.sf(m-1,b)
        rows.append(dict(N=m,line_error=err,tail=tail,pgf=gf,
                   first_one=p[1,0]/(p[1,0]+p[0,1]),changed_one=q[1,0]/(q[1,0]+q[0,1])))
    assert max(err,gf,tail)<1e-10
    save("ports-cutoff",rows)


def slopes():
    rows=[]
    for u,v in [(t,t) for t in (0.,.05,.15,.25,.5,.75,1.,1.25,1.5,2.)]+[
            (t,0.) for t in (.25,.5,1.)]+[(0.,t) for t in (.25,.5,1.)]+[(.5,.75),(.75,.5)]:
        x,y=exp(-2*u),exp(-2*v)
        r=q*x**i*y**j
        Z=r.sum()
        assert abs(Z-law(x,y,True))<1e-10
        r/=Z
        m=(i*r).sum()
        l=(j*r).sum()
        V=lambda k:np.sum(r*(k-np.sum(r*k))**2)
        rows.append(dict(u=u,v=v,norm=Z,first=m,second=l,c1=a*x,c2=b*y,
                         var1=V(i),var2=V(j),total=V(i+j),cap=a*x+b*y,
                         excess1=V(i)-a*x,excess2=V(j)-b*y))
        if u==v:
            assert abs(l-b*y-delta*x*(1-x)**2/Z)<1e-10
            assert abs(V(i+j)-(a+b)*x)<1e-10
    assert max(r["excess2"] for r in rows)>.001
    save("ports-filter",rows)


def response(eta,dark):
    # Infinite output tail isn't needed. The score uses 0,1,2 and clicks only use 0.
    T=np.zeros((3,N))
    for k in range(3):
        for h in range(k+1):
            T[k]+=binom.pmf(h,n,eta)*poisson.pmf(k-h,dark)
    return T


def readings():
    rows=[]
    for eta1,eta2,dark in [(1.,1.,0.),(.8,.8,-log(.99999)),(.8,.6,-log(.99999))]:
        t,r=response(eta1,dark),response(eta2,dark)
        scores=[]
        for alt,P in enumerate((p,q)):
            out=t@P@r.T
            # Independent expression using Poisson thinning plus the small signed block.
            k=np.arange(3)
            check=np.outer(poisson.pmf(k,eta1*a+dark),poisson.pmf(k,eta2*b+dark))
            check+=alt*delta*t[:,:3]@S@r[:,:3].T
            assert np.max(abs(out-check))<1e-10
            score=(out*S).sum()
            scores.append(score)
            off1=(t[0]@P).sum()
            off2=(P@r[0]).sum()
            z=out[0,0]
            assert abs(z-law(1-eta1,1-eta2,alt)*exp(-2*dark))<1e-10
            rows.append(dict(eta1=eta1,eta2=eta2,dark=dark,alternative=alt,score=score,
                         neither=z,only1=off2-z,only2=off1-z,both=1-off1-off2+z))
        if eta1==eta2==.8:
            gap=scores[1]-scores[0]
            tol=gap/2-.005
            assert tol>0
            size=ceil(2*log(100)/tol**2)
            save("ports-test",[dict(gap=gap,cut=sum(scores)/2,bias=.005,tol=tol,
                                   launches=size,risk=exp(-size*tol**2/2))])
    save("ports-record",rows)


if __name__=="__main__":
    cells()
    slopes()
    readings()
