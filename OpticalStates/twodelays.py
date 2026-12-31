"""44U. Two endpoint group delays and a weighted full-band error."""
from math import pi, sqrt, exp
import numpy as np
from common import save
from passdial import filter_pair, network


def pair(q):
    return np.stack(((1+q)/2,(1-q)/2),axis=-1)


def column(mode,z):
    if mode=="five":
        return np.polynomial.polynomial.polyval(z,filter_pair(.8)).T
    if mode=="unequal":
        return pair((z-.5)/(1-.5*z))
    if mode=="leak":
        return pair(.99*z+.01)
    if mode=="extra":
        return np.concatenate([pair(z)*((1+z**2)/2)[...,None],
                               ((1-z**2)/2)[...,None]],axis=-1)
    if mode=="loss":
        return pair(z)*((1+z**2)/2)[...,None]
    if mode=="tilt":
        return np.stack((.8+0*z,.6*z),axis=-1)
    if mode=="resonant":
        c=(6-.01)/(6+.01)
        return pair(z*(c+z**6)/(1+c*z**6))
    if mode=="common":
        return pair(z)*z[...,None]
    if mode=="advance":
        return pair(z)/z[...,None]
    return pair(z**(3 if mode=="triple" else 1))


def delays(mode,h):
    ds=[]
    for s in (1.,-1.):
        u=column(mode,np.asarray(s))
        def f(t):
            return column(mode,np.asarray(s*np.exp(1j*t)))
        v=(f(-2*h)-8*f(-h)+8*f(h)-f(2*h))/(12*h)
        ds.append(np.vdot(u,v).imag)
    return ds


def calculation(mode,n):
    t=(np.arange(n)+.5)*(2*pi/n)
    z=np.exp(1j*t)
    h=column(mode,z)
    u,v=column(mode,np.array([1.,-1.]))
    p=np.abs(h[:,0])**2
    h0=.5*((1+z[:,None])*u+(1-z[:,None])*v)
    delta=(np.abs(h-h0)**2).sum(axis=1)
    leak=1-(np.abs(h)**2).sum(axis=1)
    d=delays(mode,1.e-4)
    base=np.linalg.norm(u-v)**2/2
    w=np.sin(t)**2
    part=(delta/w).mean()
    loss=(leak/w).mean()
    score=np.mean((2*p-1)*np.cos(t))
    diff=sum(d)-base-part-loss
    if n==393216 and mode!="advance":
        assert abs(diff)<1e-8,(mode,diff)
    return dict(mode=mode,n=n,plus=d[0],minus=d[1],sum=sum(d),base=base,
                signal=part,loss=loss,residual=diff,score=score,
                held=abs(column(mode,np.asarray(np.exp(1j*pi/6)))[0])**2)


def impulse(mode,n):
    # Discrete impulse responses from uniformly sampled complex transmission.
    z=np.exp(2j*pi*np.arange(n)/n)
    h=column(mode,z)
    hs=np.fft.fft(h,axis=0)/n
    plus=hs[:0:-1].cumsum(axis=0)
    minus=(hs[:0:-1]*((-1.)**np.arange(n-1,0,-1))[:,None]).cumsum(axis=0)
    minus*=((-1.)**np.arange(n-1,0,-1))[:,None]
    dp=np.vdot(plus,plus).real
    dm=np.vdot(minus,minus).real
    return dict(mode=mode,n=n,plus=dp,minus=dm,residual=np.linalg.norm(plus-minus)**2,
                pulse_mean=np.arange(n)@(np.abs(hs)**2).sum(axis=1))


def main():
    modes=["single","triple","five","unequal","tilt","extra","loss","common","advance","resonant"]
    grids=[]
    pulse=[]
    derivatives=[]
    for mode in modes:
        for step in [.02,.005,.001,.0001]:
            a,b=delays(mode,step)
            derivatives.append(dict(mode=mode,h=step,plus=a,minus=b,total=a+b))
        for n in (96,768,6144,49152,393216):
            grids.append(calculation(mode,n))
            if mode not in ("loss","advance"):
                out=impulse(mode,n)
                pulse.append(out)
                if n==393216:
                    assert abs(out["plus"]-grids[-1]["plus"])<1e-8
                    assert abs(out["minus"]-grids[-1]["minus"])<1e-8
                    assert abs(out["residual"]-grids[-1]["signal"])<1e-8
    save("twodelays-grid",grids)
    save("twodelays-step",derivatives)
    save("twodelays-pulse",pulse)
    c=(6-.01)/(6+.01)
    for s in (1.,-1.):
        q,storage=network(s,c,6)
        assert abs(q-s)<1e-8 and abs(storage/2-.505)<1e-8
    t=np.linspace(0,pi,721)
    z=np.exp(1j*t)
    rows=[dict(deg=x*180/pi) for x in t]
    for mode in modes:
        for row,v in zip(rows,column(mode,z)):
            row[mode]=abs(v[0])**2
    save("twodelays-data",rows)
    e=.0001
    delta=.01+2*sqrt(e)+e
    lower=.5-sqrt(delta/2)-sqrt(2)*sqrt(2-2*sqrt(1-e))-.01
    assert lower>.35
    save("twodelays-test",[dict(n=n,leak=e,lower=lower,threshold=.18,margin=.17,
                           tail=exp(-n*.17**2/2)) for n in [100,300,500]])


if __name__=="__main__":
    main()
