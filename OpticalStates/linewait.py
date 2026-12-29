"""41J. Conversion of a Lorentzian pair by lossless finite filters, tau=1."""
from math import pi,sqrt,exp,ceil,log
import numpy as np
from scipy.integrate import simpson
from common import save


def upper(d):
    if d==0.:
        return .25,.5
    a=2/d
    eta=(1+(a+exp(-pi*a/2))/(1+a*a))/2
    return eta*eta,eta*eta+(1-eta)**2


def kernel(n):
    # autocorrelation of the triangular coefficients of a squared Dirichlet sum
    m=2*(n-1)
    ramp=n-abs(np.arange(1-n,n))
    c=np.convolve(ramp,ramp).astype(float)
    k=np.arange(-m,m+1)
    f=np.zeros(len(k),complex)
    f[m]=.5
    odd=k%2!=0
    f[odd]=-1j*c[odd]/(pi*k[odd]*c[m])
    return k,f


def samples(k,p,size):
    a=np.zeros(size,complex)
    a[k%size]=p
    return np.fft.ifft(a)*size


def build(k,f,size):
    # Spectral factor of 2f(1-f) from the positive Fourier part of its log.
    m=max(k)
    y=samples(k,f,size).real
    power=2*y*(1-y)
    assert power.min()>0.
    c=np.fft.fft(np.log(power))/size
    c[0]*=.5
    c[size//2:]=0
    q=np.fft.fft(np.exp(np.fft.ifft(c)*size))/size
    tail=np.linalg.norm(q[2*m+1:])
    q=q[:2*m+1]
    u=(q+q[::-1].conj())/2
    v=(q-q[::-1].conj())/(2j)
    a=f+1j*u
    b=-f+1j*v
    b[m]+=1.
    return a,b,tail


def projection(k,a,b,step,offset=0.,width=1.):
    # Input tau=1, target width and offset from center delay in the same units.
    return abs((a@(2*sqrt(width)/(1+width-1j*(k*step-offset))))*
               (b.conj()@(2*sqrt(width)/(1+width-1j*(k*step-offset)))))**2


def quadrature(k,a,b,step,size):
    # Evaluate the periodic transfer on the circle. Integrate all frequency
    # periods on the positive half-line via a geometric series.
    u=samples(k,a,size)
    v=samples(k,b,size)
    err=max(abs(abs(u)**2+abs(v)**2-1))
    x=np.linspace(0,2*pi,size+1)
    w=(2/step)*np.exp(-2*x/step)/(-np.expm1(-4*pi/step))
    A=simpson(w*u[np.arange(size+1)%size],x=x)
    B=simpson(w*v[(-np.arange(size+1))%size].conj(),x=x)
    return abs(A*B)**2,err


def run():
    rows,grids,mismatch=[],[],[]
    for n in 2**np.arange(1,11):
        n=int(n)
        k,f=kernel(n)
        m=max(k)
        step=1/sqrt(n)
        d=2*m*step
        cap,all_neutral=upper(d)
        avg=f@(2/(2-1j*k*step))
        low=avg.real**4
        for scale in [8,32,128]:
            size=scale*n
            a,b,tail=build(k,f,size)
            rate=projection(k,a,b,step)
            numeric,err=quadrature(k,a,b,step,64*n)
            grids.append(dict(n=n,refine="factor",factor=size,quad=64*n,unitarity=err,
                               tail=tail,overlap=rate,integration_error=abs(numeric-rate)))
        for quad in [8*n,64*n,256*n]:
            numeric,err=quadrature(k,a,b,step,quad)
            grids.append(dict(n=n,refine="integral",factor=size,quad=quad,unitarity=err,
                               tail=tail,overlap=rate,integration_error=abs(numeric-rate)))
        assert max(abs(rate-numeric),err,low-rate,rate-cap,tail)<1.e-7
        rows.append(dict(n=n,degree=m,taps=2*m+1,step=step,span=d,lower=low,
            filter=rate,quad=numeric,upper=cap,neutral_cap=all_neutral,
            span_best_deficit=d*(1-cap),span_design_deficit=d*(1-low)))
        for offset,width in [(0.,.5),(0.,2.),(.5,1.),(1.,1.),(0.,1.)]:
            mismatch.append(dict(n=n,offset=offset,width=width,p=projection(k,a,b,step,offset,width),
                     ideal_step=abs(2*sqrt(width)/(1+width+1j*offset))**4))
    save("linewait-data",rows)
    save("linewait-grid",grids)
    save("linewait-shape",mismatch)
    sweep=[]
    for d in sorted([*np.arange(0,16.01,.1),4*(sqrt(2)-1)]):
        x=d/4
        exact=((1+x)/(sqrt(2)*(1+x*x)))**4
        # Direct and delayed path coefficients after removing the center time
        a=np.array([1+1j,1-1j])/(2*sqrt(2))
        y=projection(np.array([-1,1]),a,a.conj(),d/2)
        assert abs(y-exact)<1.e-10
        sweep.append(dict(span=d,two_path=y,upper=upper(d)[0],neutral_cap=upper(d)[1]))
    save("linewait-curve",sweep)
    lo,hi=upper(4)[0],rows[-1]["lower"]
    mid=(lo+hi)/2
    g=(hi-lo)/2-.02
    assert g>0
    N=ceil(log(100)/(2*g*g))
    save("linewait-test",[dict(short=lo,long=hi,mid=mid,n=N,cut=int(N*mid)+1,
               risk=exp(-2*N*g*g),previous=exp(-2*(N-1)*g*g))])


if __name__=="__main__":
    run()
