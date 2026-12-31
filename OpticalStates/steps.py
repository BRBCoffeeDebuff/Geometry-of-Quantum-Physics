"""Calorimeter readings along a harmonic filling, in fixed action units."""
from math import log,ceil
from itertools import product
import numpy as np
from scipy.stats import poisson,binom
from common import save


def model(means,freq,tag):
    m,v=means@freq,means@(freq**2)
    value,variance,scale=m,v,1.
    if tag=="round":
        variance+=(1-np.exp(-2*means[0]))/2
    elif tag=="continuous":
        variance+=m/3
    elif tag=="loss":
        value,variance,scale=.8*m,.8*v,.8
    elif tag=="corrected":
        variance+=v*.25
    elif tag=="other scale":
        value=m+means[1]*freq[1]
        variance=v+3*means[1]*freq[1]**2
        scale=1+means[1]*freq[1]**2/v
    slope=-2*scale*v
    return value,variance,slope


def enumerate_law(means,w,tag,L):
    n=np.array(list(product(range(L),repeat=len(w))))
    p=np.prod(poisson.pmf(n,means),axis=1)
    k=n@w
    y=k.copy()
    var=np.zeros_like(y)
    if tag=="round":
        var=n[:,0]%2
    if tag=="continuous":
        # Sum of n independent uniform payouts on [0,2] at unit frequency.
        var=k/3
    if tag in ("loss","corrected"):
        var=.8*.2*(n@(w**2))
        y=.8*k
        if tag=="corrected":
            y/=.8
            var/=.8**2
    if tag=="other scale":
        y+=n[:,1]*w[1]
    m=p@y
    return p.sum(),m,p@(y*y+var)-m*m,-2*p@((k-means@w)*y),p@((y-k)**2+var)


def run():
    rows=[]
    depth=[]
    for tag in ("ideal","round","continuous","loss","corrected","two colors","other scale"):
        lam=np.array([.7,.4]) if tag in ("two colors","other scale") else np.array([2.])
        w=np.arange(1.,len(lam)+1.)
        mu,v=lam@w,lam@(w*w)
        mean,var,slope=model(lam,w,tag)
        delta=(mean-mu)**2+var+v+slope
        for L in [5,10,15,25,40]:
            mass,m,y,d,D=enumerate_law(lam,w,tag,L)
            err=max(abs(m-mean),abs(y-var),abs(d-slope),abs(D-delta))
            rows.append(dict(rule=tag,levels=L,missing=max(0.,1-mass),mean=m,
                             variance=y,slope=d,measured_gap=D,formula=delta,error=err))
        assert err<1e-9
        for h in [.2,.1,.05,.01,.001,.0001,1e-5,1e-6,2e-7]:
            mh=enumerate_law(lam*np.exp(-2*w*h),w,tag,40)[1]
            deriv=(mh-mean)/h
            naive=(mean-mu)**2+var+v+deriv
            r=np.expm1(-2*w*h)
            norm=np.expm1(lam@(r*r))/(4*h*h)
            resid=np.sqrt(max(0.,v+norm+lam@(r*w)/h))
            plug=np.sqrt(max(0.,(mean-mu)**2+var+norm+deriv))
            lower,upper=max(0.,plug-resid)**2,(plug+resid)**2
            depth.append(dict(rule=tag,h=h,derivative=deriv,error=abs(deriv-slope),
                              naive=naive,lower=lower,actual=delta,upper=upper))
            assert lower-1e-8<=delta<=upper+1e-8
        assert abs(deriv-slope)<1e-5
    save("steps-data",rows)
    save("steps-depth",depth)


def parity():
    table=[]
    for t in [1.,.8]:
        for name in ["ideal","round","corrected"]:
            q=0.
            for n in range(30):
                k=np.arange(n+1)
                y=k/.8 if name=="corrected" and t==.8 else k
                hit=np.abs(y%2-1)<.2
                if name=="round":
                    hit[:]=False
                q+=poisson.pmf(n,2.)*(binom.pmf(k,n,t)@hit)
            table.append(dict(rule=name,transmission=t,odd_window=q))
    save("steps-loss",table)
    p=(1-np.exp(-4))/2
    assert abs(table[0]["odd_window"]-p)<1e-12
    n=ceil(log(100)/(2*(p/2-.005)**2))
    save("steps-test",[dict(sharp=p,rounded=0.,midpoint=p/2,bias=.005,risk=.01,launches=n)])


def dark():
    # Restrict total occupation one, where the hidden direction is explicit.
    plus=np.array([1.,1.])/np.sqrt(2)
    minus=np.array([1.,-1.])/np.sqrt(2)
    P=np.outer(minus,minus)
    data=[]
    for N in [4,8,32,128]:
        phase=2*np.pi*np.arange(N)/N
        for tag,rel in [("shared",phase*0),("independent",phase),("opposed",phase*0+np.pi)]:
            vectors=np.exp(1j*phase[:,None])*np.stack((np.ones(N),np.exp(1j*rel)),axis=1)/np.sqrt(2)
            rho=vectors.T@vectors.conj()/N
            prob=(np.trace(P@rho)).real
            gap=2*np.exp(-2)*prob
            data.append(dict(phases=N,rule=tag,conditional=prob,missed_weight=gap,
                             occupation_one=2*np.exp(-2)))
    assert abs(plus@P@plus)<1e-13
    assert abs(data[-2]["missed_weight"]-np.exp(-2))<1e-13
    save("steps-dark",data)
    tail=[]
    for n in range(1,21):
        p=poisson.pmf(n,2.)
        pmin=min(p,np.exp(-2))
        tail.append(dict(level=n,probability=p,one_step_error=p,smallest=pmin,
                         gap_for_tv_01=pmin*.2**2*.01**2))
    save("steps-tail",tail)


if __name__=="__main__":
    run()
    parity()
    dark()
