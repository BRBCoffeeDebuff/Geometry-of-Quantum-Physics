"""Spectral allocation, convex cross-check, and a causal two-port realization."""
from math import pi,exp,sqrt,ceil,log
import numpy as np
from scipy.optimize import brentq,minimize
from scipy.integrate import quad_vec
from common import save

STEP=.25
END=24.
SIZE=65536


def grid(n=SIZE):
    w=(np.arange(n)+.5)*END/n
    p=4*w*np.exp(-2*w)*END/n
    return w,p


def value(w):
    return np.divide(4*np.sin(w/2)**2,w,out=np.zeros_like(w),where=w>0)


def best(w,mu):
    return np.maximum(0.,np.sqrt(value(w)/mu)-1)


def optimum(w,p,R):
    mu=brentq(lambda L:np.sum(best(w,L)*w*p)-R,1e-8,2.,xtol=1e-14)
    r=best(w,mu)
    return mu,r


def metrics(w,p,r,t=1.,h=0.):
    # Signal advances by t, reference by h. The optics stay fixed.
    frac=r/(1+r)
    d=frac*4*np.sin((t-h)*w/2)**2
    action=np.sum(p*d)
    energy=np.sum(w*p*d)
    return dict(t=t,h=h,R=np.sum(r*w*p),number=np.sum(r*p),action=action,
                energy=energy,accept=exp(-action))


def ideal():
    rows=[]
    step=[]
    check=[]
    for R in (.25,1.,4.,16.):
        for n in (512,1024,4096,16384,65536,131072):
            w,p=grid(n)
            mu,r=optimum(w,p,R)
            d=metrics(w,p,r)
            step.append(dict(R0=R,n=n,mu=mu,**d))
        # Break at every contact with the nonnegative constraint.
        nodes=np.linspace(.000001,END,5001)
        breaks=[brentq(lambda x:float(value(np.array([x]))[0])-mu,a,b)
                for a,b in zip(nodes[:-1],nodes[1:]) if
                (4*np.sin(a/2)**2/a-mu)*(4*np.sin(b/2)**2/b-mu)<0]
        def integrand(x):
            z=max(0.,sqrt(4*np.sin(x/2)**2/(x*mu))-1)
            D=4*np.sin(x/2)**2*z/(1+z)
            return 4*x*exp(-2*x)*np.array([z*x,z,D,D*x])
        a,err=quad_vec(integrand,0,END,points=breaks,epsabs=1e-12,epsrel=1e-12)
        delta=max(abs(a-np.array([d[k] for k in ("R","number","action","energy")])))
        assert delta<1e-6
        check.append(dict(R=R,mu=mu,switches=len(breaks),first=breaks[0],
                          resolved_last=breaks[-1],estimate=err,diff=delta))
        for name,v in (("copy",np.full_like(w,R)),("optimum",r)):
            for t in (0.,1.,2.):
                d=metrics(w,p,v,t)
                rows.append(dict(kind=name,budget=R,mu=mu if name=="optimum" else 0.,**d))
                if name=="copy" and t==1.:
                    assert abs(d["accept"]-exp(-1.04*R/(1+R)))<1e-6
    save("shape-data",rows)
    save("shape-grid",step)
    save("shape-check",check)


def numerical():
    rows=[]
    for n in (8,16,32,64):
        w=(np.arange(n)+.5)*7/n
        p=4*w*np.exp(-2*w)*7/n
        m,r=optimum(w,p,1.)
        e=p*w
        a=p*4*np.sin(w/2)**2
        # Optimize independent nonnegative energy fractions with sum <= 1.
        res=minimize(lambda x:-np.sum(a*x/(e+x)),np.ones(n)/n,
               jac=lambda x:-a*e/(e+x)**2,method="SLSQP",
               constraints=dict(type="ineq",fun=lambda x:1-sum(x),jac=lambda x:-np.ones(n)),
               bounds=[(0.,1.)]*n,options=dict(ftol=1e-13,maxiter=1200))
        ref=np.sum(a*r/(1+r))
        assert res.success and abs(res.fun+ref)<1e-8
        rows.append(dict(n=n,numeric=-res.fun,dual=ref,diff=abs(res.fun+ref),
                         energy=sum(res.x),max_bin_error=np.max(abs(res.x-e*r))))
    save("shape-sqp",rows)


def evaluate_poly(c,w):
    return np.polynomial.polynomial.polyval(np.exp(1j*STEP*w),c)


def design(order,mu,w,p):
    n=16384
    freq=abs(np.fft.fftfreq(n))*2*pi/STEP
    target=np.sqrt(best(freq,mu))
    spectrum=np.fft.fft(target).real/n
    k=np.arange(-order,order+1)
    P=spectrum[k]*(1-abs(k)/(order+1))
    b=evaluate_poly(P,w)
    power=abs(b)**2
    factor=1/sqrt(np.sum(w*p*power))
    P*=factor
    power*=factor**2
    # Minimum-phase polynomial via the positive Fourier part of log power.
    vals=1+abs(np.fft.fft(P,n))**2
    c=np.fft.ifft(np.log(vals)).real
    c[0]*=.5
    c[n//2:]=0
    Q=np.fft.ifft(np.exp(np.fft.fft(c))).real[:len(P)]
    return P,Q,power


def network():
    rows=[]
    details=[]
    budget=[]
    w,p=grid()
    mu,opt=optimum(w,p,1.)
    for d in (2,4,8,16,32,64,128):
        P,Q,r=design(d,mu,w,p)
        f=evaluate_poly(P,w)
        q=evaluate_poly(Q,w)
        rev=evaluate_poly(P[::-1],w)
        z=np.exp(1j*w*STEP*(2*d))
        orth=np.max(abs(f*z.conj()-np.conj(rev)))
        unit=np.max(abs((abs(f)**2+1)/abs(q)**2-1))
        assert max(unit,orth)<1e-8
        poles=max(abs(np.roots(Q)))
        assert poles<1
        imp=np.fft.ifft(1/np.fft.fft(Q,32768))
        bound=np.sum(abs(imp)**2)
        idx=np.flatnonzero(np.cumsum(abs(imp)**2)>=(1-1e-8)*bound)[0]
        ref=metrics(w,p,r)
        rows.append(dict(degree=2*d,last_tap=STEP*2*d,reciprocal_root=poles,
                         inverse_memory=STEP*idx,unitarity=unit,orth=orth,**ref))
        for j,(v,b) in enumerate(zip(P,Q)):
            details.append(dict(degree=2*d,j=j,delay=STEP*j,P=v,Q=b))
        # Independent branch propagation with the complex two-port transfer.
        for t,h in ((0.,0.),(1.,0.),(2.,0.),(0.,.05),(1.,.05)):
            sig=np.exp(-1j*w*t)
            aux=f*np.exp(-1j*w*h)
            dark=(f*sig-aux)/q
            other=(z*sig+rev*aux)/q
            assert abs(sum(p*w*(abs(dark)**2+abs(other)**2))-2)<1e-6
            I=np.sum(p*abs(dark)**2)
            assert abs(I-metrics(w,p,r,t,h)["action"])<1e-10
            for eta,noise in ((1.,0.),(.99,.001),(.95,.001)):
                budget.append(dict(degree=2*d,t=t,h=h,eta=eta,dark=noise,
                         action=I,accept=(1-noise)*exp(-eta*I)))
    save("shape-filter",rows)
    save("shape-taps",details)
    save("shape-loss",budget)
    j=np.arange(0,len(p)//2,48)
    save("shape-bands",[dict(omega=w[i],signal=w[i]*p[i]*len(p)/END,
               optimum=opt[i],r=r[i],intensity=r[i]*w[i]*p[i]*len(p)/END) for i in j])
    a=exp(-.52)
    b=min(row["accept"] for row in rows)
    margin=(a-b)/2-.0005
    assert margin>0.
    n=ceil(log(100)/(2*margin**2))
    save("shape-test",[dict(copy=a,shaped=b,bias=.0005,cut=(a+b)/2,n=n,
                              risk=exp(-2*n*margin**2))])


if __name__=="__main__":
    ideal()
    numerical()
    network()
