"""31Z. Attainable silence pairs under mixed classical intensities."""
from itertools import product
import numpy as np
from scipy.stats import binom
from scipy.optimize import brentq
from common import save


def uniform(x,d,z):
    return (z+(1-z)*np.power(x,1/(d*(1-z))))**d


def contact(d,z):
    q=1-z
    if d*q <= 1:
        return 0.
    y=brentq(lambda y:(1-y)*(z+q*y)**(d-1)-z**(d-1),
             (d*q-1)/(d*q),1.,xtol=1e-15)
    return y**(d*q)


def lower(x,d,z):
    c=contact(d,z)
    if not c:
        return uniform(x,d,z)
    return np.where(x>=c,uniform(x,d,z),z**d+x*(uniform(c,d,z)-z**d)/c)


def upper(x,z):
    return z+(1-z)*x


def hull(x,y):
    # Monotone chain on intensities. Uses neither contact equation nor slopes from the proof.
    stack=[]
    for i in range(len(x)):
        while len(stack)>1:
            j,k=stack[-2:]
            if (y[k]-y[j])*(x[i]-x[k]) < (y[i]-y[k])*(x[k]-x[j]):
                break
            stack.pop()
        stack.append(i)
    return np.array(stack)


def numeric(d,z,points,targets):
    # Enumerate number of open slots at constant brightness per slot.
    x=np.linspace(0.,1.,points)
    def direct(scale):
        return sum(binom.pmf(j,scale,1-z)*x**(j/(scale*(1-z)))
                   for j in range(scale+1))
    y=direct(d)
    u=direct(1)
    indices=hull(x,y)
    top=hull(x,-u)
    low=np.interp(targets,x[indices],y[indices])
    high=np.interp(targets,x[top],u[top])
    return np.max(np.abs(low-lower(targets,d,z))),np.max(np.abs(high-upper(targets,z)))


def check():
    rng=np.random.default_rng(3126000)
    rows,points,curves=[],[],[]
    xs=np.r_[np.linspace(.0003,.9997,701),.84,.82656]
    for d in (1,2,4,8,5):
        patterns=np.array(list(product((0.,1.),repeat=d)))
        k=patterns.sum(axis=1)
        for z in (.25,.5,.75,.8,.9,.42):
            q=1-z
            lam=rng.lognormal(0,2,(400,d))
            lam[:4]=np.array([0.,.2,1.,100.])[:,None]
            lam[4:20,1:]=0.
            y=np.exp(-lam@patterns.T)@(q**k*z**(d-k))
            x=np.exp(-q*lam.sum(axis=1))
            err=np.max(abs(y-np.prod(z+q*np.exp(-lam),axis=1)))
            assert err<1e-9
            assert min(y-uniform(x,d,z))>=-1e-9
            assert max(y-uniform(x,1,z))<=1e-9
            if d==1:
                assert max(abs((y-z)/q-x**(1/q)))<1e-9
            weights=rng.dirichlet(np.ones(5),80)
            mx=(weights*x.reshape(-1,5)).sum(axis=1)
            my=(weights*y.reshape(-1,5)).sum(axis=1)
            assert min(my-lower(mx,d,z))>=-1e-9 and max(my-upper(mx,z))<=1e-9
            if d==4 and z in (.5,.8):
                for v,w in zip(mx,my):
                    points.append(dict(d=d,z=z,dim=v,mask=w))
                for v in np.linspace(0,1,1001):
                    curves.append(dict(d=d,z=z,dim=v,low=lower(v,d,z),
                                       flat=uniform(v,d,z),high=upper(v,z)))
            c=contact(d,z)
            small,_=numeric(d,z,2001,xs)
            large,top=numeric(d,z,20001,xs)
            assert max(large,top)<1e-5
            rows.append(dict(d=d,z=z,hold=int(d==5 or z==.42),contact=c,
                             enum_error=err,hull2k=small,hull20k=large,top_error=top,
                             minimum=lower(.84,d,z),maximum=upper(.84,z)))
    save("region-data",rows)
    save("region-points",points)
    save("region-curve",curves)


def compare():
    d,z,eta=4,.8,.8
    q=1-z
    x0=.84
    y0=uniform(x0,d,z)
    slope=(z+q*x0**(1/(d*q)))**(d-1)*x0**(1/(d*q)-1)
    assert abs((uniform(x0+1e-6,d,z)-uniform(x0-1e-6,d,z))/2e-6-slope)<1e-9
    c=y0-slope*x0
    n=1048576
    rng=np.random.default_rng(3126001)
    trials,results,alts=[],[],[]
    for label,pair in (("single",0.),("together",.1),("apart",.1),("flat",None)):
        if label=="flat":
            x,y=x0,y0
        else:
            x=(1-pair)*x0+pair*x0**2
            y=(1-pair)*x0+pair*(z+q*(1-eta)**2 if label=="together" else x0**2)
        observations=[]
        for setting,prob in (("dim",x),("mask",y)):
            if label=="flat":
                # Explicit Poisson counts given the number of slots open.
                lit=rng.binomial(d,q,n) if setting=="mask" else np.full(n,d*q)
                quiet=np.sum(rng.poisson(-np.log(x0)*lit/(d*q))==0)
            else:
                second=rng.random(n)<pair
                a=rng.random(n)<q
                b=a if setting=="mask" and label=="together" else rng.random(n)<q
                clicks=(a & (rng.random(n)<eta)) | (b & second & (rng.random(n)<eta))
                quiet=np.sum(~clicks)
            low,high=binom.interval(1-.01/8,n,prob)
            assert low<=quiet<=high
            trials.append(dict(source=label,setting=setting,n=n,expected=prob,quiet=quiet,
                               other=n-quiet,low=int(low),high=int(high)))
            observations.append(quiet/n)
        obs=c+slope*observations[0]-observations[1]
        margin=c+slope*x-y
        miss=np.exp(-2*n*max(margin-.005,0)**2/(1+slope**2))
        if label=="single":
            assert miss<.05
        results.append(dict(source=label,dim=x,mask=y,lower=lower(x,d,z),slope=slope,
                            intercept=c,margin=margin,observed=obs,miss_bound=miss,
                            reject=int(obs>.004) if label=="single" else ""))
        # A continuous integrated exposure, zero or E, with a uniform random threshold.
        weight=(1-y)/q
        energy=(1-x)/(q*weight)
        assert 0<=weight<=1 and energy>=1-1e-12 and q*energy<=1
        dim=1-weight*min(q*energy,1.)
        mask=1-weight*q*min(energy,1.)
        assert max(abs(dim-x),abs(mask-y))<1e-9
        alts.append(dict(source=label,weight=weight,exposure=energy,dim=dim,mask=mask))
    size=np.exp(-2*n*.003**2/(1+slope**2))
    assert size<.01
    save("region-design",[dict(seed=3126001,n=n,alpha=size,
                                allowance=.001,cut=.004,margin99=np.sqrt((1+slope**2)*np.log(100)/2/n))])
    save("region-test",trials)
    save("region-line",results)
    save("region-threshold",alts)
    bad=[]
    for bright in (1.,2.,4.,8.,16.,64.,256.,2048.):
        x=(np.exp(-.5*bright)+.25)/2
        y=(uniform(np.exp(-.5*bright),4,.5)+uniform(.25,4,.5))/2
        bad.append(dict(bright=bright,dim=x,mask=y,wrong=uniform(x,4,.5),
                        right=lower(x,4,.5),false_alarm=uniform(x,4,.5)-y))
    assert bad[-1]["false_alarm"]>1e-3
    save("region-failure",bad)


if __name__=="__main__":
    check()
    compare()
