"""Two coherent calibrations, exact finite histograms and one unseen level."""
import math
import numpy as np
from scipy.special import ndtr
from scipy.optimize import brentq,minimize
from join import save
import four
from paired_design import (A,DA,BIAS,N,LIMIT,geometry,infer,witness,target,moments,
                           design,reproduce)

LAMBDA=5.1
RNG=np.random.default_rng(271500)


def calibrate(edges,a,xi):
    d=2*a*math.sqrt(xi)
    # Positive and negative halves of a N(d,1) reading after sign correction.
    p=-np.diff(ndtr(d-edges))
    q=-np.diff(ndtr(-d-edges))
    return p,q


def box(p,q,a):
    c,t2=geometry(a)
    lower=(np.sqrt(p)-np.sqrt(q))**2/(1-c)
    upper=(np.sqrt(p)+np.sqrt(q))**2/(1-c)
    if lower.sum()>1+1.e-10 or upper.sum()<1-1.e-10:
        raise ValueError("probes incompatible with a common measurement")
    return lower,upper,math.sqrt(t2)


def extreme(p,q,a,h):
    """Minimize the third input's mean including atoms and inactive bins."""
    low,high,t=box(p,q,a)
    r=low.copy()
    left=max(0.,1-r.sum())
    for i in np.argsort(h,kind='stable'):
        move=min(left,high[i]-r[i])
        r[i]+=move
        left-=move
        if left<=0: break
    assert abs(r.sum()-1)<1.e-10
    u=h-h.min()
    at=np.flatnonzero(u==0)
    m=r[at].sum()
    if m>=t*t:
        z=np.zeros_like(r)
        z[at]=r[at]/m
    else:
        # Limit at multiplier zero if no r-mass in the cheapest bin.
        def tilted(l):
            x=np.divide(np.sqrt(r),u+l,out=np.zeros_like(r),where=u+l!=0.)
            return x/np.linalg.norm(x)
        def eq(l):
            return np.sqrt(r)@tilted(l)-t
        if m==0. and eq(0.)>=0.:
            z=tilted(0.)**2*(t/(eq(0)+t))**2
            z[at[0]]+=1-z.sum()
        else:
            b=1.
            while eq(b)<0: b*=2
            root=brentq(lambda l: eq(l) if l>0 else math.sqrt(m)-t,0.,b,xtol=1.e-14)
            z=tilted(root)**2
    return r,z


def construct(p,q,a,r,z):
    # Two signed effects per magnitude bin in the orthonormal basis
    # (even cat, odd cat, remaining orthogonal component of one excitation).
    c,t2=geometry(a)
    t=math.sqrt(t2)
    av,bv=math.sqrt((1+c)/2),math.sqrt((1-c)/2)
    e=(p+q-bv*bv*r)/(av*av)
    d=(p-q)/(2*av*bv)
    cross=np.sqrt(r*z)
    assert cross.sum()>=t-1.e-10
    cross*=t/cross.sum()
    f=d*np.divide(cross,r,out=np.zeros_like(d),where=r!=0.)
    gram=np.array([[e,d,f],[d,r,cross],[f,cross,z]]).transpose(2,0,1)/2
    s=np.array([[1.,0,0],[0,1.,t],[0,0,math.sqrt(1-t2)]])
    inv=np.linalg.inv(s)
    plus=inv.T@gram@inv
    flip=np.diag([1.,-1.,-1.])
    minus=flip@plus@flip
    effects=np.stack((plus,minus))
    source=np.array([[av,bv,0.],[av,-bv,0.],s[:,2]])
    prob=np.einsum('xi,sbij,xj->xsb',source,effects,source)
    err=np.max(abs(prob-np.array([[p,q],[q,p],[z/2,z/2]])))
    unity=abs(effects.sum(axis=(0,1))-np.eye(3)).max()
    least=np.linalg.eigvalsh(effects).min()
    assert max(err,unity,-least)<1.e-8,(a,err,unity,least)
    return least,unity,err


def numeric(p,q,a,h):
    # Independent nonlinear solver using square-root coordinates and no
    # tilted distribution or ordering. A feasible initial pair is r=z.
    lo,hi,t=box(p,q,a)
    m=len(p)
    r=lo+(1-lo.sum())*(hi-lo)/(hi-lo).sum()
    init=np.tile(np.sqrt(r),2)
    res=minimize(lambda x:(x[m:]**2)@h,init,method='SLSQP',
          jac=lambda x:np.r_[np.zeros(m),2*h*x[m:]],
          bounds=list(zip(np.sqrt(lo),np.sqrt(np.minimum(hi,1.))))+[(0.,1.)]*m,
          constraints=[dict(type='eq',fun=lambda x:x[:m]@x[:m]-1,
              jac=lambda x:np.r_[2*x[:m],np.zeros(m)]),
             dict(type='eq',fun=lambda x:x[m:]@x[m:]-1,
              jac=lambda x:np.r_[np.zeros(m),2*x[m:]]),
             dict(type='ineq',fun=lambda x:x[:m]@x[m:]-t,
              jac=lambda x:np.r_[x[m:],x[:m]])],
          options=dict(ftol=1.e-13,maxiter=2500))
    assert res.success,res.message
    return res.fun


def analytic():
    rows=[]
    bins=[]
    independent=[]
    for a in (A,.1,.5,.8):
        for xi in (1.,.95,.9,.5):
            for step in (.5,.1,.02,.005,.001):
                edges=np.r_[np.linspace(0.,6.,round(6/step)+1),np.inf]
                p,q=calibrate(edges,a,xi)
                lo,hi,t=box(p,q,a)
                v=four.score(edges)
                low=np.minimum(v[:-1],v[1:])
                high=np.maximum(v[:-1],v[1:])
                assert 1.5 in edges
                r0,z0=extreme(p,q,a,low)
                r1,z1=extreme(p,q,a,-high)
                diagnostics=np.array([construct(p,q,a,r0,z0),construct(p,q,a,r1,z1)])
                minimum=z0@low
                maximum=z1@high
                assert minimum<=four.response(xi)+1.e-9 and maximum>=four.response(xi)-1.e-9
                rows.append(dict(a=a,xi=xi,step=step,mass_forced=lo.sum(),
                  lower=minimum,upper=maximum,usual=four.response(xi),
                  least_eigenvalue=diagnostics[:,0].min(),norm_error=diagnostics[:,1].max(),
                  calibration_error=diagnostics[:,2].max()))
                if a==A and step==.02 and xi in (1.,.95):
                    # Compare two operators for exactly the same mid-bin score.
                    h=four.score((edges[1:]+edges[:-1])*.5)
                    rs,zs=extreme(p,q,a,h)
                    rt,zt=extreme(p,q,a,-h)
                    construct(p,q,a,rs,zs)
                    construct(p,q,a,rt,zt)
                    for j in range(len(h)):
                        bins.append(dict(xi=xi,left=edges[j],right=edges[j+1],
                              plus=p[j],minus=q[j],score=h[j],cat_low=rs[j],cat_high=rt[j],
                              target_low=zs[j],target_high=zt[j]))
            if xi in (.95,.5,1.) and a in (A,.5):
                p,q=calibrate(np.array([0,.6,1.2,1.8,2.4,np.inf]),a,xi)
                for direction in (1,-1):
                    h=direction*np.array([.2,.6,1.,.85,0.])
                    r,z=extreme(p,q,a,h)
                    val=numeric(p,q,a,h)
                    assert abs(val-z@h)<1.e-8,(val,z@h)
                    independent.append(dict(a=a,xi=xi,side=direction,formula=direction*z@h,
                                             constrained=direction*val,err=abs(val-z@h)))
    save("paired-envelope",rows)
    save("paired-bins",bins)
    save("paired-optimizer",independent)



def tests():
    # An atom at the zero-score label, and an empty label whose probability
    # for the third state need not vanish.
    for p,q in [(np.array([.5,0]),np.array([.5,0])),(np.array([0,.5]),np.array([0,.5]))]:
        r,z=extreme(p,q,A,np.array([0.,1.]))
        construct(p,q,A,r,z)
    try:
        box(np.array([1.]),np.array([0.]),A)
    except ValueError:
        pass
    else:
        raise AssertionError('an intermediate-strength pair cannot be distinguished exactly')


def simulation():
    reproduce()
    l,mu,v,low,high=design()
    assert l==LAMBDA and v<.006
    B=max(low*low,high*high)
    R=high-low
    def allowance(n,x,v):
        return math.sqrt(2*v*x/n)+2*R*x/(3*n)
    def width(n,x):
        return math.sqrt(x/(2*n))
    x,y=math.log(200),math.log(40)
    def surplus(n):
        variance=.006+B*(width(n,x)+width(n,y))
        return mu-2*BIAS-target(l)-allowance(n,y,.006)-allowance(n,x,variance)
    needed=math.ceil(brentq(surplus,2,1.e10))
    assert surplus(needed)>0 and surplus(needed-1)<=0
    save("paired-power",[dict(power_n=needed,minimum=target(l),margin_n=surplus(N),
                range_only=R*width(N,math.log(100)),reference_second=v)])
    rows=[]
    hist=[]
    for name,xi in [('ideal',1.),('loss95',.95),('loss90',.90),('half',.5),('label_leak',1.)]:
        # Gaussian classical arrows and the ordinary quantum meter give the
        # same calibration law. The sign is an independent fair choice.
        sign=RNG.choice([-1.,1.],N)
        raw=2*A*math.sqrt(xi)*sign+RNG.normal(size=N)
        yval=sign*raw
        z=witness(yval,l)
        first=z.mean()
        second=np.mean(z*z)
        err=allowance(N,x,second+B*width(N,x))
        m=first-err-BIAS
        lb=infer(m,l)
        assert (lb>LIMIT)==(m>target(l)) and lb<=1.
        # No secondary test is used for the synthetic primary decision.
        # The broken control recognizes a different preparation and returns zero.
        target_value=0. if name=='label_leak' else four.response(xi)
        assert name=='label_leak' or target_value>lb
        rows.append(dict(case=name,xi=xi,n=N,npositive=np.sum(sign>0),missed=0,
                   first=first,second=second,expectation=moments(l,xi)[0],
                   se=z.std(ddof=1)/math.sqrt(N),sampling=err,mean_low=m,
                   bound=lb,exceeds=int(lb>LIMIT),true_score=target_value,
                   range_only_bound=infer(first-R*width(N,math.log(100))-BIAS,l)))
        edges=np.r_[-np.inf,np.linspace(-6,6,241),np.inf]
        count=np.histogram(yval,bins=edges)[0]
        assert count.sum()==N
        for lo,hi,n in zip(edges,edges[1:],count):
            hist.append(dict(case=name,left=lo,right=hi,n=n))
    save('paired-test',rows)
    save('paired-data',hist)


if __name__=='__main__':
    tests()
    analytic()
    simulation()
