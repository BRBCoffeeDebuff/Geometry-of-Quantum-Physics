"""44R. One-sided dependence. All launches retained, local and joint checks."""
import math
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from common import save


def avg(f):
    return quad(f,0,1,epsabs=1e-11,epsrel=1e-11)[0]


def cost(gamma):
    cap=2*gamma
    if gamma<1:
        b=brentq(lambda b:avg(lambda z:math.hypot(b,cap*z))-1,0,1)
        def entropy(z):
            f=math.hypot(b,cap*z)+cap*z
            u=b*b/f
            return (f*math.log2(f)+u*math.log2(u))/2
        lower=avg(entropy)-1
    else:
        lower=1-.5/math.log(2)
    upper=max(0,2*gamma-1)*(1-.5/math.log(2))
    certified=max(0.,(gamma-.687)/.313)*(1-.5/math.log(2))
    return dict(visibility=gamma,floor=max(0,lower),unclipped=lower,
                mixed=upper,using_local_theorem=certified)


def average_sign(c,biased):
    s=math.sqrt(max(0.,1-c*c))
    if s<1e-13:
        return c
    def phi(z):
        arg=c*z/(s*math.sqrt(1-z*z))
        return 2*math.asin(max(-1.,min(1.,arg)))/math.pi
    def weight(z):
        return 2*z if biased else 1.
    return quad(lambda z:weight(z)*phi(z),0,s,epsabs=2e-11,epsrel=2e-11)[0]+(
        math.copysign(1.,c)*(1-(s*s if biased else s)))


def run(rng,size):
    # Reuse the latent draws across questions in one diagnostic run.
    u=rng.random(size)
    az=2*math.pi*rng.random(size)
    sgn=rng.choice([-1.,1.],size=size)
    coin=rng.random(size)
    tilt=rng.random(size)
    records=[]
    settings=[("match",0.,0.),("opposite",math.pi,0.),("sixty",math.pi/3,0.),
              ("oblique",.853,1.762),("right",math.pi/2,.2),
              ("00",math.pi/4,0.),("01",math.pi/4,math.pi),
              ("10",math.pi/4,0.),("11",3*math.pi/4,0.)]
    for mode in ("biased","uniform","noisy","reverse","leak"):
        # In noisy mode use the ideal branch with probability .9, and the
        # visibility-1/2 local protocol with probability .1.
        use=tilt<(.9 if mode=="noisy" else float(mode!="uniform"))
        z=sgn*np.where(use,np.sqrt(u),u)
        ax=np.where(use,sgn,np.where(coin<(1+z)/2,1.,-1.))
        if mode=="uniform":
            ax=sgn
        for name,theta,phi in settings:
            c=math.cos(theta)
            v=z*c+np.sqrt(1-z*z)*math.sin(theta)*np.cos(az-phi)
            by=np.where(v>0,-1.,1.)
            if mode=="reverse":
                by=-by
            if mode=="leak":
                # Alice uses Bob's setting. Flipping both signs preserves AB.
                flip=np.where((ax<0)&(c>.9),-1.,1.)
            else:
                flip=1.
            a,b=ax*flip,by*flip
            target=-c*(.95 if mode=="noisy" else 1.)
            corr=(a*b).mean()
            row=dict(mode=mode,n=size,pair=name,theta=theta,theory=target,corr=corr,
                     mean_a=a.mean(),mean_b=b.mean(),se_mean=1/math.sqrt(size))
            err=0.
            for x,y,key in [(1,1,"pp"),(1,-1,"pm"),(-1,1,"mp"),(-1,-1,"mm")]:
                p=((a==x)&(b==y)).mean()
                q=(1+x*y*target)/4
                row[key]=p
                err=max(err,abs(p-q)-6*math.sqrt(q*(1-q)/size)-.001)
            row["passes"]=bool(err<=0)
            if mode in ("biased","noisy"):
                assert row["passes"] and max(abs(a.mean()),abs(b.mean()))<6/math.sqrt(size)+.001
            records.append(row)
    return records


def main():
    analytic=[]
    for i in range(181):
        c=math.cos(math.radians(i))
        w=average_sign(c,True)
        u=average_sign(c,False)
        assert max(abs(w-c),abs(u-(1-i/90)))<1e-7
        analytic.append(dict(deg=i,quantum=-c,biased=-w,uniform=-u,error=abs(w-c)))
    save("oneside-data",analytic)
    save("oneside-cost",[cost(i/200) for i in range(201)])
    rng=np.random.default_rng(4418)
    runs=[]
    info=[]
    for n in [5000,50000,500000]:
        runs.extend(run(rng,n))
        v=np.log2(2*np.sqrt(rng.random(n)))
        info.append(dict(n=n,estimate=v.mean(),se=v.std(ddof=1)/math.sqrt(n),
                         check=avg(lambda z:2*z*math.log2(2*z))))
    save("oneside-runs",runs)
    save("oneside-info",info)
    margin=.008
    save("oneside-test",[dict(n=n,threshold=1.756,margin=margin,
                       tail=math.exp(-n*margin**2/(2*(55*4.6/4+55*margin/3)))) for n in (5000000,11000000)])


if __name__=="__main__":
    main()
