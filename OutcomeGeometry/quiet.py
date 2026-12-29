"""Compute the joint splitter table from wave creation amplitudes, keeping both outputs."""
from math import ceil,log,exp
import numpy as np
from scipy.stats import poisson
from scipy.special import gammaln
from weak import packets
from common import save


def beam(t,n):
    # rows count retained quanta, columns rejected
    z = np.array([[np.sqrt(1-t)],[np.sqrt(t)]])
    a = np.zeros((n,n))
    for k in range(n):
        w = abs(packets(z,k)[:,0])**2
        i = np.arange(k+1)
        a[i,k-i] = w
    return a


def convolve2d(p,r):
    out = np.zeros((len(p)+len(r)-1,)*2)
    for i,j in zip(*np.nonzero(r)):
        out[i:i+len(p),j:j+len(p)] += p*r[i,j]
    return out


def joint(a,prior,b=1):
    p = np.zeros_like(a)
    for k,v in enumerate(prior):
        i = np.arange(k+1)
        p[i,k-i] = a[i,k-i]*v
    out = np.zeros(((len(p)-1)*b+1,)*2)
    out[::b,::b] = p
    return out


def stats(name,t,y,z,p,eff=1):
    y,z,p = np.broadcast_arrays(y,z,p)
    assert abs(p.sum()-1)<1e-9
    # Inefficient monitor only for the single-unit model.
    b = np.power(1-eff,z)
    q = (p*b).sum()
    m = (y*p).sum()
    other = (p*z).sum()
    obs = (p*y*b).sum()
    signed = (p*b*(np.exp(-y)-np.exp(t*np.expm1(-1)))).sum()
    return dict(model=name,t=t,retained=m,rejected=other,blank=q,joint=obs,
                conditional=obs/q if q else "",K=obs/(m*q) if m*q else "",
                imbalance=obs-q*m,score=signed,
                fractional=(p*(abs(y-np.rint(y))>1e-9)).sum())


def examples(t,n):
    a = beam(t,n)
    i = np.arange(n)
    w = poisson.pmf(i,1)
    w /= w.sum()
    x = 2.**(-i-1)
    x /= x.sum()
    out = []
    for key,prior in [("vacuum",[1]),("single",[0,1]),("coherent",w),
                      ("thermal",x),("pair",[.5,0,.5]),("one_point",[.4,.2,.4])]:
        p = joint(a,prior)
        y,z = np.indices(p.shape)
        r = stats(key,t,y,z,p)
        m = np.array(prior)
        k = np.arange(len(m))
        assert abs(r["blank"]-m@t**k)<1e-9
        assert abs(r["joint"]-m@(k*t**k))<1e-9
        assert abs(r["retained"]-t*(m@k))<1e-9
        out.append(r)
        if key=="single":
            out.append(stats("monitor80",t,y,z,p,.8))
            out.append(stats("blind",t,y,z,p,0))
    p = joint(a,w)
    for b in (3,6):
        v = poisson.pmf(i,3/b)
        v /= v.sum()
        r = joint(beam(t**3,n),v,b)
        for name,law in [("high",r),("both",convolve2d(p,r))]:
            y,z = np.indices(law.shape)
            d = stats(name+str(b),t,y,z,law)
            out.append(d)
    # Collapse the internal cases to their mean, preserving both void curves.
    y,z = np.indices(p.shape)
    k = y+z
    c = (k>=2)&(k<n)
    retained = y.astype(float)
    center = c&(y>0)&(z>0)
    h = k[center]
    retained[center] = h*(t-t**h)/(1-t**h-(1-t)**h)
    r = stats("collapsed",t,retained,k-retained,p)
    assert abs(r["retained"]-out[4]["retained"])<1e-9
    out.append(r)
    # Nonlinear rate and calibrated attenuation with X = k squared.
    v = np.exp(-2*gammaln(i+1))
    v /= v.sum()
    out.append(stats("quadratic",t,y*k,z*k,joint(a,v)))
    out.append(stats("divisible",t,t,1-t,1.))
    return out


def main():
    rows,errors = [],[]
    for t in [.23,.5,.81]:
        for n in (8,16,32,56):
            r = examples(t,n)
            d = {x["model"]:x for x in r}
            err = {s:max(abs(d[s]["blank"]-q),abs(d[s]["conditional"]-m))
                   for s,q,m in [("coherent",exp(t-1),t),("thermal",1/(2-t),t/(2-t)),
                                 ("both3",exp(t+t**3-2),t+3*t**3),
                                 ("both6",exp(t-1+.5*(t**3-1)),t+3*t**3),
                                 ("quadratic",d["quadratic"]["blank"],t)]}
            errors.append(dict(t=t,cap=n,**err))
            if n==56:
                assert max(err.values())<1e-9
                assert (abs(d["one_point"]["K"]-1)<1e-10)==(t==.5)
                rows.extend(r)
    save("quiet-data",rows)
    save("quiet-steps",errors)
    q = [x["score"] for x in rows if x["model"]=="single" and x["t"]==.5][0]
    assert abs(q-.5*(exp(-1)-exp(.5*np.expm1(-1))))<1e-9
    save("quiet-test",[dict(single=q,coherent=0,boundary=q/2,bias=.003,risk=.01,
                            n=ceil(log(100)/(2*(abs(q)/2-.003)**2)))])
    # Exact analytic curves for the figure, tested at the three transmissions.
    curve = []
    for t in np.linspace(.05,.95,91):
        curve.append(dict(t=t,single=1/t,coherent=1,thermal=1/(2-t),
                          one_point=(.2+.8*t)/(.4+.2*t+.4*t*t),
                          pair=2*t/(1+t*t)))
    for x in rows:
        if x["model"] in curve[0]:
            r = min(curve,key=lambda r:abs(r["t"]-x["t"]))
            assert abs(x["K"]-r[x["model"]])<1e-9
    save("quiet-curve",curve)


if __name__=="__main__":
    main()
