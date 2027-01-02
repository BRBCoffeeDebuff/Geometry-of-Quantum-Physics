"""52W. Compare the actual half-cylinder energies of signed charge orbits."""
import numpy as np
from scipy.integrate import quad
from scipy.linalg import expm
from scipy.special import roots_legendre
from scipy.stats import binom
from common import save


def radial(q):
    if not q:
        return 0.
    return quad(lambda y:2*q*q*np.exp(-2*abs(q)*y),0,np.inf,epsabs=1e-12,epsrel=1e-12)[0]


def orientation(j,M):
    z=np.arange(1,2*j+1)
    K=np.diag(np.sqrt(z*(2*j+1-z)),1)
    x,w=roots_legendre(M)
    P=np.zeros((3,2*j+1))
    for t,d in zip((x+1)/2,w/2):
        v=expm((K-K.T)*np.arccos(np.sqrt(t)))[:,j-1]
        P+=np.outer([d,7*d*t**6,6*d*t*(1-t)],abs(v)**2)
    return P


def main():
    checks=[]
    for j in [*range(1,13),31]:
        p=orientation(j,40)
        m=np.arange(j,-j-1,-1)
        for h in [-2.,-.71,0.,.5,1.,2.31,float(j)]:
            E=np.array([radial(h+l)+radial(h-l) for l in m])
            old=2*np.maximum(abs(h),abs(m)).mean()
            err=abs(p[0]@E-old)
            assert err<1e-9
            checks.append(dict(j=j,half_total=h,theory=old,integrated=p[0]@E,error=err,
                               edge_bias=p[1]@E,middle_bias=p[2]@E,stay=2*max(abs(h),1)))
    save("zerocost-checks",checks)
    curves=[]
    for j in [1,2,3,4]:
        m=np.arange(-j,j+1)
        for h in np.arange(-2,2.01,.025):
            curves.append(dict(spin=j,half_total=h,energy=2*np.maximum(abs(m),abs(h)).mean(),
                               nonnegative=int(h+1.e-10>=j)))
    save("zerocost-data",curves)
    phase=[]
    for h in [0,1,-1,.5,1.25,2]:
        for t in [0,.25,.5,1.]:
            plus=abs((1+np.exp(4j*np.pi*h*t))/2)**2
            assert abs(plus-np.cos(2*np.pi*h*t)**2)<1.e-9
            phase.append(dict(half_total=h,turn=t,bright=plus,opposite_abs2=1))
    save("zerocost-read",phase)
    print(max(r["error"] for r in checks),checks[2:5],binom.sf(9,20,.01),binom.cdf(9,20,.99))


if __name__=="__main__":
    main()
