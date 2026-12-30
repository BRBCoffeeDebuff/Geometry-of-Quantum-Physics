"""44T. Phase reference with feedback versus intensities of passive responses."""
from math import pi, sqrt, exp
import numpy as np
from numpy.polynomial import Polynomial as Poly
from scipy.signal import hilbert
from common import save
from freerim import grid


def network(z,c,m):
    # One output and m returning fields, with the last field fed into the mixer.
    s=sqrt(1-c*c)
    delay=np.eye(m,k=-1)
    delay[0,m-1]=-c
    rhs=np.zeros(m)
    rhs[0]=s
    u=np.linalg.solve(np.eye(m)-z*delay,rhs)
    return z*(c+s*z*u[-1]),1+np.linalg.norm(u)**2


def reference(z,c,m):
    return z*(c+z**m)/(1+c*z**m)


def analytic_check():
    rows=[]
    for m in [1,2,6]:
        for L in [1.01,1.1,1.5,2.5]:
            eta=L-1
            c=(m-eta)/(m+eta)
            for r,t,label in [(1.,0.,"match"),(1.,pi/6,"held"),(.5,0.,"attenuated"),(.89,.823,"complex")]:
                z=r*np.exp(1j*t)
                actual,work=network(z,c,m)
                y=reference(z,c,m)
                assert abs(y-actual)<1e-8
                if label=="match":
                    assert abs(L-work)<1e-8
                rows.append(dict(m=m,L=L,c=c,mode=label,real=actual.real,imag=actual.imag,
                                 work=work,p=.5*(1+actual.real),error=abs(y-actual)))
    save("passdial-loop",rows)


def filter_pair(b):
    # Real spectral factor of 1-b*x*(1-x)^2*(1+x), x=cos(t).
    x=Poly([0,1])
    h=1-b*x*(1-x)**2*(1+x)
    num=Poly([1,0,1])
    den=Poly([0,2])
    roots=sum(v*num**j*den**(4-j) for j,v in enumerate(h.coef)).roots()
    factor=Poly.fromroots([z for z in roots if abs(z)>1])
    factor=Poly(factor.coef.real)
    factor=factor/factor(1)
    p=Poly([.5,.5])*factor
    assert len(p.coef)==6
    return np.column_stack((p.coef,p.coef*(-1.)**np.arange(6)))


def decompose(h):
    # Remove one causal delay in the leading direction per step.
    projectors=[]
    while len(h)>1:
        u=h[-1]/np.linalg.norm(h[-1])
        p=np.outer(u,u)
        assert np.linalg.norm(p@h[0])<1e-8
        h=h[:-1]@(np.eye(2)-p)+h[1:]@p
        projectors.append(p)
    assert abs(np.linalg.norm(h[0])-1)<1e-8
    return h[0],projectors[::-1]


def controls():
    b=.8
    pair=filter_pair(b)
    v,ps=decompose(pair)
    save("passdial-filter",[dict(k=k,a=a,b=b) for k,(a,b) in enumerate(pair)])
    n=4096
    t=2*pi*np.arange(n)/n
    z=np.exp(1j*t)
    amp=np.tile(v,(n,1)).astype(complex)
    for p in ps:
        amp+=(z[:,None]-1)*(amp@p)
    assert abs(amp-np.polynomial.polynomial.polyval(z,pair).T).max()<1e-8
    assert abs(np.linalg.norm(amp,axis=1)-1).max()<1e-8
    c=abs(amp[:,0])**2-abs(amp[:,1])**2
    assert max(abs(c-np.cos(t)*(1-b*np.sin(t)**4)))<1e-8
    rows=[]
    for n in (384,768,1536,3072,6144,12288):
        x=grid(n,pi/12)[0]
        completion=hilbert(x)
        rows.append(dict(n=n,peak=max(abs(completion)),energy=np.mean(abs(completion)**2),
                         peak_pair=max(abs(hilbert(c)))))
    save("passdial-completion",rows)


def average():
    rows=[]
    for m,L in [(1,1.5),(2,1.5),(2,1.1),(6,1.01)]:
        eta=L-1
        c=(m-eta)/(m+eta)
        for n in [96,768,6144,49152,393216]:
            t=2*pi*np.arange(n)/n
            z=np.exp(1j*t)
            y=reference(z,c,m)
            diff=.5*(y.real-z.real)
            sq=(diff**2).mean()
            bound=eta/(2*(m+eta))
            if n==393216:
                assert abs(sq-bound)<1e-8
            rho=.5
            atten=np.mean((1-rho*rho)/abs(1-rho*z)**2*y.real)
            rows.append(dict(m=m,L=L,n=n,mean_square=sq,bound=bound,difference=sq-bound,
                        first=(y*z.conj()).real.mean(),held_error=diff[n//12],
                        attenuation=atten,att_error=abs(atten-reference(rho,c,m))))
    save("passdial-grid",rows)


def main():
    analytic_check()
    controls()
    average()
    rows=[]
    for t in np.linspace(0,pi,1441):
        z=np.exp(1j*t)
        c=(6-.01)/(6+.01)
        rows.append(dict(deg=t*180/pi,ideal=(1+z.real)/2,extreme=(1+reference(z,.6,2).real)/2,
                     narrow=(1+reference(z,c,6).real)/2,
                     causal=(1+z.real*(1-.8*z.imag**4))/2))
    save("passdial-data",rows)
    p=.5*(1+reference(.5,.6,2))
    gap=(.75-p)/2-.005
    save("passdial-test",[dict(n=n,p=p,threshold=(p+.75)/2,gap=gap,
                            tail=exp(-2*n*gap**2)) for n in [1000,3000,5000]])


if __name__=="__main__":
    main()
