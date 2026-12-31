"""45K. Correlation in local pre-existing records, with an independent scaling check."""
from math import log,log2,comb
import numpy as np
from scipy.stats import binom
from scipy.special import rel_entr
from common import save

LN2=log(2)


def target(M,eta):
    p=np.full(M,eta/M)
    p[-1]=1-eta+eta/M
    i=np.arange(1,M+1)
    ok=i[:,None]+i>M
    if eta==1:
        return p,ok,np.fliplr(np.eye(M))/M,log2(M)
    gap=1-eta
    d=p[-1]
    r=d/gap
    f=r**((M+1)/2-i)/np.sqrt(d)
    q=np.outer(p*f,p*f)*ok
    return p,ok,q,(-log(d)-(M-1)*gap*log(r))/LN2


def fit(p,ok):
    # Matrix scaling from a flat legal table. At efficiency one the forbidden
    # region and the two means force the support onto the antidiagonal.
    if np.ptp(p)<1.e-14:
        ok=np.fliplr(np.eye(len(p)))
    a=ok.astype(float)
    for t in range(1,40001):
        a*=p[:,None]/a.sum(axis=1)[:,None]
        a*=p/a.sum(axis=0)
        if np.max(abs(a.sum(axis=1)-p))<1.e-13:
            return a,t
    raise RuntimeError("scaling failed")


def grid():
    rows=[]
    matrices=[]
    for e in (.5,.8,.95,1.):
        for m in (2,4,8,16,32,64):
            p,ok,q,c=target(m,e)
            z,t=fit(p,ok)
            cost=rel_entr(z,np.outer(p,p)).sum()/LN2
            err=abs(z-q).max()
            assert abs(cost-c)<1.e-8 and err<1.e-8
            assert np.max(abs(q.sum(axis=1)-p))<1.e-10
            assert np.all(q[~ok]==0)
            rows.append(dict(M=m,eff=e,bits=c,scaled=cost,error=err,iterations=t,
                             limit=(-log(1-e)-e)/LN2 if e<1 else "inf"))
            if m in (4,16) and e in (.8,1.):
                for (i,j),prob in np.ndenumerate(q):
                    matrices.append(dict(eff=e,M=m,left=i+1,right=j+1,law=prob,
                                         scaled=z[i,j],product=p[i]*p[j]))
    save("quietshare-data",rows)
    save("quietshare-matrix",matrices)


def local():
    rng=np.random.default_rng(451101)
    m=4
    e=.8
    p,ok,q,c=target(m,e)
    # Sample the fitted distribution, never the target probabilities.
    z,_=fit(p,ok)
    n=200000
    ii,jj=np.divmod(rng.choice(m*m,n,p=z.ravel()),m)
    out=[]
    chooser=rng.random(n)
    for i in range(m+1):
        for j in range(m+1-i):
            a,b=e*i/m,e*j/m
            # A controller that knows both fractions sends a categorical label.
            decisions=np.searchsorted([a,a+b],chooser)
            informed_l=decisions==0
            informed_r=decisions==1
            # Last category selects the last interval OR no click at all.
            L=(ii<i)&((ii<m-1)|(rng.random(n)<p[0]/p[-1]))
            R=(jj<j)&((jj<m-1)|(rng.random(n)<p[0]/p[-1]))
            assert not (L&R).any()
            out.append(dict(i=i,j=j,launches=n,neither=int((~L&~R).sum()),
                       left=int(L.sum()),right=int(R.sum()),both=int((L&R).sum()),
                       left_theory=a,right_theory=b,independent=a*b,
                       coherent=(1-np.exp(-a))*(1-np.exp(-b)),
                       informed_L=int(informed_l.sum()),informed_R=int(informed_r.sum()),
                       informed_both=int((informed_l&informed_r).sum())))
    save("quietshare-local",out)


def bound(m,e,delta):
    h=1-e
    d=h+e/m
    r=d/h
    ideal=-log(d)-(m-1)*h*log(r)
    bad=comb(m,2)*delta
    prior=comb(m,2)*(e/m)**2
    v=r**(m-1)/d
    z=bad/((1-bad)*prior)
    assert z<=v
    return (ideal-bad*log(v/z)-log(1+prior*z))/LN2


def records(x,y,f,eta,d):
    def blank(x):
        v=1-eta*x
        return (1-f)*v+f*v*v
    l=(1-d)*blank(x)
    r=(1-d)*blank(y)
    b=(1-d)**2*blank(x+y)
    return b,r-b,l-b,1-l-r+b


def continuous():
    # Product quadrature on two triangles/strips, resolving the sloped boundary.
    from numpy.polynomial.legendre import leggauss
    rows=[]
    for n in (8,16,32,64):
        x,w=leggauss(n)
        def rule(lo,hi):
            return lo+(1+x)*(hi-lo)/2,w*(hi-lo)/2
        for eta in (.5,.8,.95):
            h=1-eta
            mass,info,err=0.,0.,0.
            for lo,hi in ((0,eta),(eta,1)):
                for u,wu in zip(*rule(lo,hi)):
                    margin=0.
                    for v0,v1 in ((max(eta-u,0),eta),(eta,1)):
                        v,wv=rule(v0,v1)
                        density=np.exp((max(eta-u,0)+np.maximum(eta-v,0)-eta)/h)/h
                        margin+=wv@density
                        info+=wu*(wv@(density*np.log2(density)))
                    err=max(err,abs(margin-1))
                    mass+=margin*wu
            diff=abs(info-(-log(h)-eta)/LN2)
            if n>=32:
                assert max(diff,err,abs(mass-1))<1.e-8
            rows.append(dict(nodes=n,eff=eta,total=mass,marginal=err,bits=info,error=diff))
    save("quietshare-limit",rows)


def test():
    # Endpoints in f suffice since each probability is affine.
    rows=[]
    for i in range(1,4):
        for j in range(1,5-i):
            for f in (0.,.01):
                z=records(i/4,j/4,f,.8,.0002)
                rows.append(dict(i=i,j=j,pair=f,blank=z[0],left=z[1],right=z[2],both=z[3]))
    save("quietshare-record",rows)
    risk=.01/12
    budget=.001
    worst=max(r["both"] for r in rows)
    assert worst<.004
    out=[]
    for n in (10000,20000,40000,60000,80000,100000,120000,180000):
        failures=0.
        data={}
        for i in (1,2,3):
            cut=int(binom.isf(risk,n,.76*i/4+budget))+1
            assert binom.sf(cut-1,n,.76*i/4+budget)<=risk
            data["single_"+str(i)]=cut
            failures+=2*binom.cdf(cut-1,n,.8*i/4-budget)
        k=int(binom.ppf(risk,n,.008-budget))-1
        assert binom.cdf(k,n,.008-budget)<=risk
        failures+=6*binom.sf(k,n,worst+budget)
        out.append(dict(n=n,total=6*n,**data,double_max=k,worst=worst,
                    miss_bound=min(1.,failures),bits=bound(4,.76,.008)))
    save("quietshare-test",out)
    # Exploratory shorter design, not an additional test on the six settings.
    quick=[]
    g,t=.37,.01
    p=np.array([1-2*g+t,g-t,g-t,t])
    ref=np.array([(1-g)**2,g*(1-g),g*(1-g),g*g])
    for n in (5000,10000,15000,20000,25000,30000,40000):
        r=.01/3
        cut=int(binom.isf(r,n,g+budget))+1
        k=int(binom.ppf(r,n,t-budget))-1
        miss=2*binom.cdf(cut-1,n,.4-budget)+binom.sf(k,n,worst+budget)
        quick.append(dict(n=n,single_min=cut,double_max=k,bits=rel_entr(p,ref).sum()/LN2,
                          false_bound=2*binom.sf(cut-1,n,g+budget)+binom.cdf(k,n,t-budget),
                          miss_bound=min(1.,miss)))
    save("quietshare-quick",quick)


if __name__=="__main__":
    grid()
    local()
    continuous()
    test()
