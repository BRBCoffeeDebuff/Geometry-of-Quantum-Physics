"""43X. Match the measured phase cost with radial minimization and independent chord tests."""
from math import pi,sqrt
import numpy as np
from scipy.linalg import solveh_banded
from scipy.stats import binom
from common import save
from raycost import nodes,scan


def impedance(l,r,clamp=False):
    """Piecewise linear FEM. r starts at one and runs toward either end."""
    x,y = r[:-1],r[1:]
    h = abs(x-y)
    k = (x*x+x*y+y*y)/(3*h)
    m = l*(l+1)*h/6
    diag = np.r_[k+2*m,0.]+np.r_[0.,k+2*m]
    off = -k+m
    end = len(r)-1 if clamp else len(r)
    band = np.stack([diag[1:end],np.r_[off[1:end-1],0.]])
    rhs = np.zeros(end-1)
    rhs[0] = -off[0]
    u = np.r_[1.,solveh_banded(band,rhs,lower=True)]
    if clamp:
        u = np.r_[u,0.]
    # Integrate squared slope and angular term directly to avoid energy cancellation.
    return k@np.diff(u)**2 + 2*m@(u[:-1]**2+u[:-1]*u[1:]+u[1:]**2)


def radial(l,n,j,clamp):
    t = np.arange(n*j+1)/n
    inside = impedance(l,np.exp2(-np.arange(n*12+1)/n))
    outside = impedance(l,np.exp2(t),clamp)
    trace = outside/(inside+outside) if l else 1.
    result = inside*trace**2+outside*(trace-1)**2
    exact = l*(l+1)/(2*l+1)
    return dict(l=l,n=n,R=2**j,edge="fixed" if clamp else "free",inside=inside,
                outside=outside,trace=trace,cost=result,exact=exact,error=abs(result-exact),
                relative=abs(result-exact)/exact if l else 0.)


def chord(law,v,r,n,m):
    # One azimuth sets the meridian and the other sets the bearing of the chord.
    z,w = nodes(n)
    z = z[:,None]
    x = np.sqrt(1-z*z)
    bearing = np.exp(2j*pi*np.arange(m)/m)
    a = 1-r*r/2
    b = r*sqrt(1-r*r/4)
    z2 = a*z-b*x*bearing.real
    xy2 = a*x+b*(z*bearing.real+1j*bearing.imag)
    if law=="twist":
        d2 = (z2-z)**2+abs(xy2*np.exp(1j*v*(z2-z))-x)**2
    else:
        # Normalized determinant of the two filtered Jones columns.
        h = (v**2+1+(v**2-1)*z)/2
        h2 = (v**2+1+(v**2-1)*z2)/2
        d2 = v*v*r*r/(h*h2)
    return w@d2.mean(axis=1)


def integral(law,v,lo,s,n,m):
    t,w = nodes(s)
    r = lo+(1+t)*(2-lo)/2
    d = np.array([chord(law,v,q,n,m) for q in r])
    value = (2-lo)*(w@((r**-2+.25)*d))/4
    mass = 2/lo-lo/2 if lo else np.inf
    return value,value/mass if lo else 0.


def thresholds(p0,p1):
    rules=[]
    for frac in [0,.05,.1,.2]:
        b = frac*abs(p1-p0)
        for n in range(100,200001,100):
            # count the event with higher probability under the alternative
            q0,q1 = (p0,p1) if p1>p0 else (1-p0,1-p1)
            k = int(binom.ppf(.99,n,q0+b))+1
            size,miss = binom.sf(k-1,n,q0+b),binom.cdf(k-1,n,q1-b)
            if max(size,miss)<=.01:
                rules.append(dict(rigid=p0,twist=p1,bias=b,n=n,k=k,
                                  count="minus" if p1>p0 else "complement",size=size,miss=miss))
                break
    assert len(rules)==4
    return rules


def main():
    mesh,outer=[],[]
    for l in [0,1,2,3,7]:
        for n in [4,8,16,32,64,128,256,512]:
            mesh.append(radial(l,n,12,True))
        print(mesh[-1])
        assert mesh[-1]["relative"]<1e-4
        for j in [1,2,3,4,5,6,8,10,12]:
            for clamp in (True,False):
                outer.append(radial(l,512,j,clamp))
    save("twosides-mesh",mesh)
    save("twosides-outer",outer)
    tests,cut,pairs=[],[],[]
    for law,v in [("twist",0.),("twist",pi),("squeeze",4.)]:
        ref = scan(law,v,48,128,.31)
        for s,n,m in [(4,64,128),(8,64,128),(16,64,128),(32,64,128),
                      (64,4,128),(64,8,128),(64,16,128),(64,32,128),
                      (64,64,4),(64,64,8),(64,64,16),(64,64,32),(64,64,64),(64,64,128)]:
            val,_ = integral(law,v,0.,s,n,m)
            tests.append(dict(law=law,v=v,s=s,n=n,m=m,phase=ref,chords=val,error=abs(val-ref)))
        print(tests[-1])
        assert tests[-1]["error"]<1e-6
        for lo in [1.,.5,.25,.125,.0625,.03125,.015625]:
            val,p = integral(law,v,lo,64,64,128)
            if lo==1.: pairs.append(p)
            cut.append(dict(law=law,v=v,lo=lo,short=ref-val,long=val,full=ref,pminus=p,
                            mass=2/lo-lo/2))
        assert abs(pairs[0]-19/72)<1e-11
    save("twosides-data",cut)
    save("twosides-chord",tests)
    rules = thresholds(*pairs[:2])
    print(rules[2])
    save("twosides-sampling",rules)


if __name__=="__main__":
    main()
