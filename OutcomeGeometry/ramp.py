"""Turn up a source and measure energy. Compare direct mode dynamics and record speeds."""
from math import ceil,exp,log,sin,sqrt
import numpy as np
from scipy.linalg import expm
from scipy.stats import poisson
from common import save


def drive(r,n):
    # Integrate the optical displacement through a truncated antisymmetric generator.
    c = np.diag(np.sqrt(np.arange(1,n)),k=-1)
    v = expm(r*(c-c.T))[:,0]
    return v*v


def interval(R,eps,s):
    target = exp(s*s-R*R)
    cost = sqrt(eps*log(R/s))
    return target-cost,target*exp(2*eps*log(R/s))+cost


def stats(name,x,p):
    x,p = np.array(x),np.array(p)
    assert abs(sum(p)-1)<1e-11 and min(p)>=0
    return dict(source=name,mean=x@p,variance=(x*x)@p-(x@p)**2,one=p[x==1].sum(),
                any_signal=p[x>0].sum(),exponential=p@(2.**(-x)))


def joint(r,even,cap=56):
    n = np.arange(cap)
    t = np.zeros((cap,cap))
    for i,p in enumerate(drive(r,cap)):
        w = np.zeros(cap)
        w[0] = 1
        for _ in range(i):
            w = .5*(w+np.roll(w,1))
        if even and i==3:
            w = np.zeros(cap)
            for a in (0,1):
                for b in (0,1):
                    w[a+b+(a^b)] += .25
        t[i] = p*w
    assert abs(t.sum()-1)<1e-11 and np.max(abs(t.sum(axis=1)-drive(r,cap)))<1e-10
    return t


def main():
    rates = [.5,1.,1.25,1.5,2.]
    rows = []
    for n in (8,16,32,64):
        for r in rates:
            x = np.arange(n)
            p = drive(r,n)
            ref = poisson.pmf(x,r*r)
            d = .5*(sum(abs(p-ref))+poisson.sf(n-1,r*r))
            s = stats("drive",x,p)
            rows.append(dict(cutoff=n,r=r,total_variation=d,**s))
            if n==64:
                assert max(d,abs(s["mean"]-r*r),abs(s["variance"]-r*r),
                           abs(s["exponential"]-exp(-r*r/2)))<1e-9
    save("ramp-data",rows)
    tests = []
    for r in rates:
        for h in (.1,.05,.01,.005,.001,.0001,.00001):
            dist = np.linalg.norm(np.sqrt(drive(r+h,64))-np.sqrt(drive(r-h,64)))
            speed = dist/(2*h)
            assert abs(speed-sqrt(-np.expm1(-2*h*h)/(2*h*h)))<1e-9
            tests.append(dict(r=r,h=h,speed=speed,error=1-speed))
    save("ramp-steps",tests)
    x = np.arange(64)
    p = drive(1.,64)
    tests = [stats("drive",x,p),stats("sure single",[1],[1]),
             stats("angle only",[0,1],[1-sin(1)**2,sin(1)**2]),
             stats("rare high",[0,100],[.99,.01]),
             stats("endpoint only",[0,1,100],[.01,1-1/99,1/(100*99)]),
             stats("rescaled",.9999*x,p)]
    save("ramp-controls",tests)
    near = []
    for eps in (1.e-1,1.e-2,1.e-3,1.e-4,1.e-5,1.e-6):
        a,b = interval(1.,eps,1/sqrt(2))
        z = stats("rescaled",(1-eps)*x,p)
        assert a<=z["exponential"]<=b and z["one"]==0
        near.append(dict(epsilon=eps,lower=a,upper=b,**z))
    save("ramp-near",near)
    records = []
    for r in rates:
        for flag in (False,True):
            v = joint(r,flag)
            h = 1e-4
            slope = np.linalg.norm(np.sqrt(joint(r+h,flag))-np.sqrt(joint(r-h,flag)))/(2*h)
            y = np.arange(v.shape[1])
            marg = v.sum(axis=0)
            assert abs(y@marg-r*r/2)<1e-9 and abs((y*y)@marg-(y@marg)**2-r*r/2)<1e-9
            assert abs(slope-sqrt(-np.expm1(-2*h*h)/(2*h*h)))<1e-9
            records.append(dict(r=r,changed=flag,speed=slope,mean_right=y@marg,
                                variance_right=(y*y)@marg-(y@marg)**2,odd_on_three=v[3,1]+v[3,3],
                                all_three=v[3].sum()))
    save("ramp-joint",records)
    lower,upper = interval(1.,1e-4,1/sqrt(2))
    save("ramp-test",[dict(lower=lower,upper=upper,single=.5,threshold=(.5+lower)/2,bias=.003,
                           risk=.01,trials=ceil(log(100)/(2*((lower-.5)/2-.003)**2)))])
    save("ramp-curve",[dict(r=r,positive=1-q[0],single=q[1],angle=sin(min(r,np.pi/2))**2,
                            attenuated=r*r if r<=1 else "")
                       for r in np.linspace(0,2,201) for q in (drive(r,64),)])


if __name__=="__main__":
    main()
