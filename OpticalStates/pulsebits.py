"""50S. A sign selected after measurement of a four-phase coherent pulse."""
from math import pi,sin,cos,sinh,cosh,exp,sqrt,erf
import numpy as np
from scipy.optimize import brentq
from common import save

THRESH=brentq(lambda a:sinh(a)**2-sin(a),.1,1.)
k=np.arange(4)
U=(1j)**k


def weights(n,signed=None):
    m=n if signed is None else signed
    E,O=(1+exp(-2*n))/2,-np.expm1(-2*n)/2
    return np.array([E+exp(-n)*cos(m),O+exp(-n)*sin(m),
                     E-exp(-n)*cos(m),O-exp(-n)*sin(m)])/2


def optimum(p):
    # p are masses of the four mutually orthogonal characters.
    b=np.sqrt(np.maximum(p,0))
    E,O=p[0]+p[2],p[1]+p[3]
    w=2*b[0]*b[2]
    t=np.clip((p[1]-p[3])*E/(O*w),-1.,1.) if O*w>1.e-16 else 0.
    S=b[1]*sqrt(max(0,E+w*t))+b[3]*sqrt(max(0,E-w*t))
    return .5+S/sqrt(2),float(t)


def normalize(x):
    return x/np.linalg.norm(x) if np.linalg.norm(x)>1.e-13 else np.array([1.,0.])


def measurement(p):
    b=np.sqrt(np.maximum(p,0))
    _,t=optimum(p)
    a=np.array([1.,0.])
    c=np.array([t,sqrt(1-t*t)])
    vec=np.array([a,normalize(b[0]*a+b[2]*c),c,normalize(b[2]*c-b[0]*a)])
    phase=np.exp(1j*pi*k/4)
    seed=(vec@vec.T)*np.outer(phase,phase.conj())
    return np.array([seed*np.outer(U**j,U.conj()**j)/4 for j in k])


def coherent(n,N):
    m=np.arange(N)
    a=np.empty(N)
    a[0]=exp(-n/2)
    a[1:]=a[0]*np.cumprod(np.sqrt(n/m[1:]))
    return np.array([a*(1j**int(j))**m for j in k])


def project(seq):
    return np.array([np.outer(v,v.conj()) for v in seq])


def check(n,N):
    # Compress direct Fock vectors by their four discrete Fourier components.
    states=coherent(n,N)
    q=np.fft.fft(states,axis=0)/4
    masses=np.sum(abs(q)**2,axis=1)
    q=q/np.sqrt(masses[:,None])
    w=states@q.conj().T
    prob=weights(n)
    M=measurement(prob)
    rho=project(w)
    pay=(rho+np.roll(rho,-1,axis=0))/4
    Y=sum(A@B for A,B in zip(pay,M))
    success=np.trace(Y).real
    herm=np.max(abs(Y-Y.conj().T))
    Y=(Y+Y.conj().T)/2
    slack=min(np.linalg.eigvalsh(Y-A).min() for A in pay)
    assert np.linalg.eigvalsh(M).min()>-1.e-10 and np.max(abs(sum(M)-np.eye(4)))<1.e-10
    # The square-root measurement is the Fourier basis on this orbit.
    sr=project([U**j/2 for j in k])
    ref=sum(np.trace(A@B).real for A,B in zip(pay,sr))
    return dict(n=n,cutoff=N,success=success,tail=1-masses.sum(),srm=ref,
                optimum=optimum(prob)[0],dual_min=slack,hermiticity=herm,
                err=abs(success-optimum(prob)[0]))


def early(n):
    return (1+sqrt(-np.expm1(-4*n)))/2


def main():
    checks=[]
    for n in [.001,.02,.13,.25,.55,THRESH,.88,1.,1.7,3.5,6.,12.]:
        for N in [16,32,64,96]:
            row=check(n,N)
            checks.append(row)
            if N>=64:
                assert max(row["err"],-row["dual_min"],row["hermiticity"])<1.e-9
                assert row["srm"]<=row["optimum"]+1.e-9
    save("pulsebits-checks",checks)
    rows=[]
    for n in np.r_[np.linspace(0,1.4,281),[2,4,8]]:
        p,t=optimum(weights(n))
        e=early(n)
        assert p<=e+1.e-9 and (n<THRESH or abs(p-e)<1.e-9)
        rows.append(dict(n=n,optimal=p,early=e,gap=e-p,cosine=t,heterodyne=(1+erf(sqrt(n)))/2))
    save("pulsebits-data",rows)
    save("pulsebits-summary",[dict(crossing=THRESH,at_crossing=early(THRESH),
                                    worst_grid_gap=max(q["gap"] for q in rows),
                                    srm_gap=max(q["optimum"]-q["srm"] for q in checks if q["cutoff"]==96))])
    print(THRESH,early(THRESH),max(q["gap"] for q in rows),check(.25,96))


if __name__=="__main__":
    main()
