"""38A. Fastest early action by time integration, Mellin spectrum and future elimination."""
from math import pi, atanh, sqrt, log, ceil, factorial, prod
import numpy as np
from scipy.linalg import toeplitz, solve
from scipy.integrate import quad
from scipy.special import xlogy
from common import save
from spiral import output

A=4*log(2)/pi
C=(0.,.25,.5,.84,.9,.95,.99,.997,.999)
tol=dict(epsabs=1e-12,epsrel=1e-12)


def first(n,c):
    """v=n*t**(n-1) on [0,1]. The second lobe returns the primitive to zero."""
    p=.5+1j*atanh(c)/pi
    return factorial(n)**2/(2*n*pi*abs(prod(p+j for j in range(n)))**2)


def log_frequency(n,c):
    """Eliminate the future on the two half-lines, integrate both spectral signs."""
    def integrand(x):
        density=factorial(n)**2*np.tanh(pi*x)/(pi*x*prod(j*j+x*x for j in range(1,n+1)))
        return density/(1+(c*c/(1-c*c))/np.cosh(pi*x)**2)
    return quad(integrand,0,12,**tol)[0]+quad(
        lambda t:factorial(n)**2*t**(2*n-1)/(pi*prod(1+(t*j)**2 for j in range(1,n+1))),
        0,1/12,**tol)[0]


def future_intervals(limit,h):
    """Use orthonormal indicators on future time intervals, with no Mellin answer."""
    # J on the positive half-line is antisymmetric and scaling invariant.
    # Compute one column by integrating 1/(t-u) on separated interval pairs.
    edges=np.exp(np.arange(-round(limit/h),round(limit/h)+1)*h)
    length=np.diff(edges)
    num=len(length)
    s,w=np.polynomial.legendre.leggauss(48)
    s=(s+1)/2
    w=w/2
    t=edges[:-1,None]+length[:,None]*s
    # J of the prescribed past, q(1-x)=2 sqrt(1-x)/sqrt(pi), x in [0,1].
    past=4/(pi*sqrt(pi))*(np.sqrt(t+1)*np.arcsinh(1/np.sqrt(t))-1)
    m=np.sqrt(length)*(past@w)
    col=np.zeros(num)
    # First intervals touch at one endpoint. Exact integrated logarithm.
    H=lambda x:xlogy(x,abs(x))
    a,b,d=edges[:3]
    col[1]=(H(d-a)-H(b-a)-H(d-b))/(pi*sqrt(length[0]*length[1]))
    # Far intervals require a cancellation-safe ratio.
    col[2:]=np.sqrt(length[2:]/length[0])*(np.log1p(length[0]/(t[2:]-b))@w)/pi
    return m,toeplitz(col,-col)


def variation(c,m,D):
    # Minimize norm of a complex completion. h = a+ib, x is fixed and real on the past.
    h=solve(np.eye(len(m))+1j*c*D,-1j*c*m,assume_a="pos")
    a,b=h.real,h.imag
    ab=float(a@a)
    bb=float(b@b)
    cross=float(-b@m+a@D@b)
    full=2/pi+ab+bb-2*c*cross
    assert abs(full-(2/pi+c*b@m))<1e-9
    return full,ab,bb,cross


def profile(c):
    eta=atanh(c)/pi
    def rotated(t):
        return output(t,eta)*np.exp(1j*(.27*np.sin(t)+.71*t*t))
    def intensity(t):
        return abs(rotated(t))**2
    now=quad(intensity,0,1,**tol)[0]
    late=quad(intensity,0,.5,**tol)[0]
    advance=now+quad(intensity,1.,1.5,**tol)[0]
    return now,late,advance


def main():
    data,threshold=[],[]
    for c in C:
        now,late,advance=profile(c)
        for n in (1,2):
            direct=first(n,c)
            reduced=log_frequency(n,c)
            data.append(dict(c=c,lobe_power=n,closed=direct,reduced=reduced,
                             difference=direct-reduced,real_future=first(n,0)))
            assert abs(direct-reduced)<1e-9
        assert abs(now-first(1,c))<1e-9 and abs(late-now/4)<1e-9
        assert advance>now
        threshold.append(dict(c=c,maximum=now/A,delayed=late/A,
                              noncausal_advance=advance/A,scalar=first(1,0.)/A))
    save("earliest-data",data)
    save("earliest-time",threshold)
    rows=[]
    for limit,h in ((4.,.25),(8.,.25),(12.,.25),(16.,.25),(16.,.125),(16.,.0625),(16.,.03125)):
        m,D=future_intervals(limit,h)
        for c in (.5,.95,.999):
            val,aa,bb,cross=variation(c,m,D)
            rows.append(dict(c=c,log_extent=limit,step=h,dimension=len(m),
                             upper=val/A,excess=(val-first(1,c))/A,added_real=aa,
                             added_imag=bb,reference_area=cross,actual_comparison=c*cross))
            assert val>=first(1,c)-1e-10 and val<=2/pi+1e-10
    save("earliest-grid",rows)
    t=next(x for x in threshold if x["c"]==.95)
    a,b=t["maximum"],t["delayed"]
    margin=(a-b)/2-.005
    save("earliest-test",[dict(c=.95,maximum=a,delayed=b,midpoint=(a+b)/2,
                              bias=.005,risk=.01,launches=ceil(log(100)/(2*margin*margin)))])
    save("earliest-sensitivity",[dict(c=c,maximum=first(1,c)/A,
                                       change=(first(1,c)-first(1,.95))/A)
                                 for c in (.94,.945,.948,.949,.95,.951,.952,.955,.96)])


if __name__=="__main__":
    main()
