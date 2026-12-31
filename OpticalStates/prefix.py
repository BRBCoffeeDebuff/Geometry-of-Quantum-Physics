"""39J. Causal tests on compact time histories, in units of one period and E*."""
from math import ceil, floor, log, sqrt
from itertools import product
import numpy as np
from scipy.optimize import minimize, LinearConstraint
from common import save

b=np.ones(2)/sqrt(2)


def required(t):
    d=np.linalg.norm(t*b-np.round(t*b))
    return t+d*d/(1-t)


def bound(t,E):
    r=floor(sqrt(E))
    return max((t*b@w+sqrt(t*(1-t)*(E-i*i-j*j)),i,j)
               for i,j in product(range(-r,r+1), repeat=2) if i*i+j*j<=E
               for w in [np.array([i,j])])


def steering(n,k):
    # Fix all k early samples and impose both endpoint constraints. Solve a
    # separate equality-constrained least squares problem for each destination.
    constraint=np.kron(np.ones((1,n-k)),np.eye(2))/n
    values=[]
    for w in product(range(-2,3),repeat=2):
        rhs=np.array(w)-k*b/n
        rest=np.linalg.lstsq(constraint,rhs,rcond=None)[0]
        assert np.max(abs(constraint@rest-rhs))<1e-10
        y=np.vstack([np.tile(b,(k,1)),rest.reshape(-1,2)])
        values.append((np.sum(y*y)/n,*w))
    return min(values)


def maxearly(n,k,E):
    # Optimize the full finite-bin waveform with integrated endpoint constraints.
    A=np.kron(np.ones((1,n)),np.eye(2))/n
    c=np.r_[np.tile(b,k),np.zeros(2*(n-k))]/n
    answers=[]
    for w in product(range(-2,3),repeat=2):
        x=np.tile(np.array(w,dtype=float),n)
        if x@x>n*E+1e-10:
            continue
        if abs(x@x-n*E)<1e-10:
            # Saturated mean: the entire affine ball is a singleton.
            answers.append(c@x)
            continue
        opt=minimize(lambda y:-c@y,x,jac=lambda y:-c,method="SLSQP",
                     constraints=[LinearConstraint(A,w,w),dict(type="ineq",fun=lambda y:E-y@y/n,
                                  jac=lambda y:-2*y/n)],
                     options=dict(ftol=2e-10,maxiter=800))
        assert opt.success and abs(opt.x@opt.x/n-E)<1e-9,(n,k,E,w,opt.message,opt.x@opt.x/n-E)
        assert max(abs(A@opt.x-w))<1e-10
        answers.append(-opt.fun)
    return max(answers)


def main():
    data=[]
    for A in [1/3,1,2,3,9]:
        t=A/(1+A)
        peak,i,j=bound(t,1)
        data.append(dict(A=A,t=t,required=required(t),target=t,ceiling=peak,
                         x=i,y=j,gap=t-peak,delay=max(0.,t-.5)))
    save("prefix-data",data)
    grid=[]
    for n in [12,24,48,96]:
        for u in [.25,.5,2/3,.75,.9]:
            k=round(u*n)
            t=k/n
            energy,i,j=steering(n,k)
            peak=maxearly(n,k,1.)
            assert abs(energy-required(t))<1e-8 and abs(peak-bound(t,1)[0])<1e-8
            grid.append(dict(n=n,k=k,wanted=u,t=t,energy=energy,x=i,y=j,
                             optimal=required(t),time_error=energy-required(u),
                             projection=peak,projection_error=peak-bound(t,1.)[0]))
    save("prefix-grid",grid)
    leak=[]
    for E in [1,1.001,1.01,1.05,1.1,1.25,1.5,2,2.5,3]:
        peak,i,j=bound(.75,E)
        direct=maxearly(24,18,E)
        assert abs(peak-direct)<1e-8
        leak.append(dict(E=E,ceiling=peak,x=i,y=j,direct=direct))
    save("prefix-power",leak)
    # Fixed grids with exact breakpoints. Input families and deliberate failures.
    n=120
    samples=np.arange(n)
    unit=np.tile(b,(n,1))
    tests=[]
    profiles=[]
    for label,tail in [("return",-3.),("steady",1.)]:
        amp=np.where(samples<90,1.,tail)
        linear=amp[:,None]*b
        wave=linear-amp.mean()*b+amp.mean()*np.array([1.,0.])
        fold=unit.copy()
        fold[60:]*=-1
        repair=unit.copy()
        repair[90:]=4*(np.ones(2)-.75*b)
        outputs={"linear":linear,"offline":wave,
                 "delayed":linear if label=="return" else fold,
                 "powered":linear if label=="return" else repair,
                 "one_axis":amp[:,None]*np.array([1.,0.]),
                 "wrong_sign":linear*np.array([1.,-1.])}
        for name,y in outputs.items():
            w=y.mean(axis=0)
            tests.append(dict(pulse=label,model=name,projection=np.sum(y[:90]@b)/n,
                              x=w[0],y=w[1],energy=np.sum(y*y)/n,
                              closure=max(abs(w-np.round(w))),
                              mismatch=np.linalg.norm((y-linear)[:90])/sqrt(n)))
    save("prefix-controls",tests)
    for t in np.linspace(.01,.98,195):
        profiles.append(dict(t=t,linear=t,ceiling=bound(t,1.)[0],energy=required(t),
                             repeat=1.,zero=sqrt(t*(1-t)),single=t/sqrt(2)))
    save("prefix-profile",profiles)
    cut=(.75+bound(.75,1)[0])/2
    d=.75-cut-.02
    N=ceil(log(200)/(2*d*d))
    save("prefix-test",[dict(bias=.02,cut=cut,margin=d,N=N,risk=2*np.exp(-2*N*d*d))])


if __name__=="__main__":
    main()
