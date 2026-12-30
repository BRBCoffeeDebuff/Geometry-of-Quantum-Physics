"""51K. How costly is replacing approximate darkness by perfect darkness?"""
from math import pi,sqrt,log1p,log,ceil
import numpy as np
from scipy.optimize import brentq,minimize_scalar
from scipy.integrate import quad
from common import save
from hexloop import motion


def fixed(t):
    return 9/8*max(0.,1-sqrt(3)*t)**2


def certificate(e):
    if e==0.:
        return 9/8,0.
    if e>=1/6:
        return 0.,1/sqrt(3)
    def loss(t):
        return fixed(t)+max(0.,t*t-2*e)**2/(4*pi*pi*e)
    def slope(t):
        return -9*sqrt(3)/4*(1-sqrt(3)*t)+t*(t*t-2*e)/(pi*pi*e)
    t=brentq(slope,sqrt(2*e),1/sqrt(3),xtol=1.e-15)
    alt=minimize_scalar(loss,bounds=(0.,1/sqrt(3)),method="bounded",options={"xatol":1.e-14})
    assert abs(alt.fun-loss(t))<1.e-8
    return loss(t),t


def ignore(e):
    if not e:
        return 9/8
    return brentq(lambda v:v-fixed(sqrt(2*e+2*pi*sqrt(e*v))),0.,9/8,xtol=1.e-15)


def noisy(e):
    a=2*e
    def ratio(x):
        s,c=np.sin(x)**2,np.cos(x)**2
        return (1-a)**2*s*c*(1/((1-a)*s+a/3)+1/((1-a)*c+a/3))
    return 9/(4*pi)*quad(
        ratio,0,pi/2,epsabs=1.e-13,points=[sqrt(a),pi/2-sqrt(a)],limit=300)[0]


def narrow(width):
    T=72000
    t=2*pi*(np.arange(T)+.5)/T
    x,dx=motion(t,1,.4)
    w=(t+pi/2)%pi-pi/2
    mix=.25*np.exp(-(w/width)**2)
    deriv=-2*w/width**2*mix
    # Square-root mixing via a perturbation with a common uniform background.
    p=(1-mix[:,None])*x**2+mix[:,None]/3
    dp=(1-mix[:,None])*2*x*dx+deriv[:,None]*(1/3-x**2)
    err=.5*np.minimum(p,np.roll(p,T//2,axis=0)).sum(axis=1)
    speed=(dp**2/(4*np.maximum(p,1.e-250))).sum()/T
    bound,_=certificate(err.mean())
    assert speed>=bound-1.e-8
    return dict(width=width,mean=err.mean(),peak=err.max(),speed=speed,lower=bound)


def main():
    data=[]
    for e in np.geomspace(1.e-10,.25,161):
        v,t=certificate(e)
        weak=ignore(e)
        uniform=fixed(sqrt(2*e))
        actual=noisy(e) if e>=1.e-6 else ""
        assert v>=weak-1.e-9 and uniform>=v-1.e-9
        if actual!="":
            assert actual>=uniform-1.e-8
        data.append(dict(mean=e,worst_bound=uniform,mean_bound=v,threshold=t,weak=weak,example=actual))
    assert max(np.diff([q["mean_bound"] for q in data]))<1.e-10
    save("softloop-data",data)
    trials=[]
    for label,fun in [("discarded",ignore),("retained",lambda e:certificate(e)[0]),
                      ("per_axis",lambda e:fixed(sqrt(2*e)))]:
        crit=brentq(lambda e:fun(e)-1,1.e-14,.1,xtol=1.e-18)
        n=ceil(log(.05)/log1p(-crit)) if label!="per_axis" else ""
        trials.append(dict(method=label,critical=crit,zero_error_trials=n))
    save("softloop-trials",trials)
    save("softloop-narrow",[narrow(w) for w in [.4,.1,.02,.005]])
    print(trials)


if __name__=="__main__":
    main()
