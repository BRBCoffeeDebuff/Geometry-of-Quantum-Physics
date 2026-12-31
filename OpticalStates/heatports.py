"""42Q. Heat currents in calibrated ports and a single-packet contact test."""
from math import sqrt,pi,log,ceil,expm1
import numpy as np
from scipy.integrate import quad
from common import save

H=6.62607015e-34
KB=1.380649e-23
HOT,COLD=.1,.05
UNIT=pi**2*KB**2*(HOT**2-COLD**2)/(6*H)
EFF,DARK,N=.8,.001,2.


def thermal(f,t):
    if not f:
        return KB*t
    return H*f/expm1(H*f/(KB*t))


def heat():
    rows=[]
    for band in (1,5,15,60,30):
        upper=band*1.e9
        ref=quad(lambda u:(thermal(upper*u,HOT)-thermal(upper*u,COLD))*upper/UNIT,
                 0,1,epsabs=1.e-13,epsrel=1.e-13)[0]*UNIT
        for steps in (100,1000,10000,100000):
            df=upper/steps
            energy=H*df*np.arange(1,steps+1)
            # Discrete clockwise ring modes. No zero oscillator.
            total=0.
            for t,sign in ((HOT,1),(COLD,-1)):
                total+=sign*df*np.sum(energy/np.expm1(energy/(KB*t)))
            rows.append(dict(band_GHz=band,modes=steps,spacing_Hz=df,ring_fW=total*1.e15,
                    integral_fW=ref*1.e15,relative_error=total/ref-1,
                    captured=ref/UNIT,one_fW=ref*1.e15,two_fW=ref*2.e15,
                    hidden_fW=ref*1.e15,two_halves_fW=ref*1.e15))
        assert abs(total/ref-1)<.001
    assert abs(next(r for r in rows if r["band_GHz"]==60)["captured"]-1)<1.e-8
    save("heatports-data",rows)


def eigenvalues(c):
    return np.array([1+c,1-c])


def quiet(c):
    return (1-DARK)/np.prod(1+EFF*eigenvalues(c))


def settings():
    rows=[]
    for c in (0.,.2,.4,.6,.8,.9,.99,1.):
        eig=eigenvalues(c)
        rows.append(dict(c=c,mean=eig.sum(),power_per_packet_J=eig.sum()*H*5.e9,
                         variance=np.sum(eig+eig**2),quiet=quiet(c),click=1-quiet(c),
                         eigen1=eig[0],eigen2=eig[1]))
    save("heatports-contacts",rows)
    single,both=quiet(1),quiet(0)
    margin=(single-both)/2-.005
    n=ceil(log(100)/(2*margin**2))
    save("heatports-test",[dict(single=single,independent=both,threshold=(single+both)/2,
              margin=margin,n=n,temperature_K=H*5.e9/(KB*log(1+1/N)),unit_fW=UNIT*1.e15)])
    return n


def simulation(size):
    rng=np.random.default_rng(4212)
    rows=[]
    for reps in (size,300000):
        for case,c in (("one",1.),("same_split",1.),("independent",0.),("missed",0.)):
            k=rng.geometric(1/(1+N),size=(2,reps))-1
            if case=="independent":
                received=rng.binomial(k,.5).sum(axis=0)
            elif case=="same_split":
                left=rng.binomial(k[0],.5)
                right=k[0]-left
                received=left+right
                assert np.array_equal(received,k[0])
            elif case=="one":
                received=k[0]
            else:
                received=rng.binomial(k[0],.5)
            count=rng.binomial(received,EFF)
            ref=(1-DARK)/(1+EFF) if case=="missed" else quiet(c)
            def add(result,method,m):
                p=np.mean((result==0)&(rng.random(reps)>=DARK))
                se=sqrt(ref*(1-ref)/reps)
                rows.append(dict(case=case,method=method,reps=reps,mean_in=m,
                                quiet=p,target=ref,se=se,z=(p-ref)/se))
            add(count,"photons",np.mean(received))
            # Complex Gaussian source amplitudes, then conventional Poisson detection.
            a=rng.normal(size=(2,reps))+1j*rng.normal(size=(2,reps))
            if case=="independent":
                power=.5*np.sum(abs(a)**2,axis=0)
            elif case=="same_split":
                out=np.array([a[0],1j*a[0]])/sqrt(2)
                power=np.sum(abs(out)**2,axis=0)
            elif case=="missed":
                power=.5*abs(a[0])**2
            else:
                power=abs(a[0])**2
            add(rng.poisson(EFF*power),"waves",np.mean(power))
    save("heatports-sampling",rows)


if __name__=="__main__":
    heat()
    simulation(settings())
