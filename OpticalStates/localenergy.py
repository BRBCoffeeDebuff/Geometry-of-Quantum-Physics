"""42I. Uniform connected-interval data, sign changes and boundary action."""
from math import log,ceil,pi,exp,sqrt
import numpy as np
from scipy.special import zeta,sici
from spread import gl
from common import save


def signs(m):
    return (-1.)**np.arange(2*m)


def kernel(v):
    # Exact bin integral of -log|x-y|/pi. The arbitrary log scale drops out.
    n=len(v)
    assert abs(sum(v))<1.e-10
    d=np.arange(n+1)/n
    L=d*d*(.5*np.log(np.where(d>0,d,1))-.75)
    a=abs(np.arange(n)[:,None]-np.arange(n)[None,:])
    return -(v@(L[a+1]+L[abs(a-1)]-2*L[a])@v)/pi


def spectral(m,n):
    # Fold the high-frequency tail onto one period of the jump polynomial.
    x,w=gl(n)
    u=(x+1)/2
    y=2*pi*u
    mag=4*np.sin(m*y)**2*np.tan(y/2)**2
    return w@(mag*zeta(3,u))/(2*pi*(2*m*2*pi)**2)


def midpoint(v,n):
    x=(np.arange(n)+.5)/n
    y=v[np.floor(x*len(v)).astype(int)]
    primitive=np.cumsum(y)/n-.5*y/n
    return np.linalg.norm(primitive)/sqrt(n)


def uncut():
    vals=[]
    grids=[]
    for m in (1,2,4,8,16,32,64):
        v=signs(m)
        a=kernel(v)
        for n in (12,64,256,1024):
            y=spectral(m,n)
            grids.append(dict(m=m,n=n,frequency=y,error=abs(a-y),
                              primitive=midpoint(v,n),primitive_error=abs(midpoint(v,n)-1/(m*sqrt(12)))))
        assert abs(a-y)<1.e-7 and a<=1/(sqrt(12)*m)
        vals.append(dict(m=m,energy=v@v/len(v),action=a,upper=1/(sqrt(12)*m),
                         factor=kernel(signs(1))/a,whole=pi/3))
    assert abs(vals[0]["action"]-log(2)/pi)<1.e-12
    save("localenergy-data",vals)
    save("localenergy-grid",grids)


def projection(m,periods,q):
    # Cut at a common Fourier zero. Derivative of the transform in a
    # centered clock gives the missing time-weighted energy by Plancherel.
    x,w=gl(q)
    omega=pi*(2*np.arange(periods)[:,None]+1+x)
    a=omega/(4*m)
    h=2*np.sin(omega/2)
    r=np.tan(a)/omega
    z=h*r
    dz=np.cos(omega/2)*r+h*(1/(4*m*np.cos(a)**2)-r)/omega
    mass=(z*z@w).sum()
    action=(z*z/omega@w).sum()/mass
    var=(dz*dz@w).sum()
    assert 0<mass<1 and 0<var<1/12
    c=sqrt(mass)
    bound=4*pi*sqrt(1/12-var+(1/c-1)**2*var)
    return c,action,bound


def cutwave(m,R,t):
    a=np.arange(2*m+1)/(2*m)
    jumps=np.diff(np.r_[0.,signs(m),0.])
    return sum(g*sici(R*(t-u))[0] for g,u in zip(jumps,a))/pi


def sampled(c1,c4,p,k):
    # Numerical probes of the interval integrals in the original time units.
    n=k*p
    a=np.arange(-n,2*n+1)/n
    u=(a[1:]+a[:-1])/2
    y=(cutwave(1,2*pi*p,u)/c1)**2-(cutwave(4,2*pi*p,u)/c4)**2
    C=np.column_stack([np.r_[0.,np.cumsum(y*u**j)] for j in range(3)])/n
    j=np.arange(0,len(a),n//8)
    i,l=np.triu_indices(len(j),1)
    A,B=a[j[i]],a[j[l]]
    w=C[j[l]]-C[j[i]]
    d=2*pi*((A+B)*w[:,1]-w[:,2]-A*B*w[:,0])/(B-A)
    return max(abs(d))


def cutoff():
    data=[]
    conv=[]
    for p in [16,64,256,1024,4096]:
        R=2*pi*p
        for q in [8,24,48]:
            c1,a1,b1=projection(1,p,q)
            c4,a4,b4=projection(4,p,q)
            conv.append(dict(periods=p,order=q,slow=a1,fast=a4,bound=b1+b4))
        coarse=sampled(c1,c4,p,4)
        fine=sampled(c1,c4,p,16)
        assert fine<b1+b4 and abs(a4-conv[-2]["fast"])<1.e-7
        data.append(dict(periods=p,cutoff=R,energy_at_unit_cutoff=1/R,slow=a1,fast=a4,
                        gap=a1-a4,upper=b1+b4,sampled=coarse,refined=fine))
    save("localenergy-cut",data)
    save("localenergy-orders",conv)


def test():
    a=kernel(signs(1))
    ref=np.repeat(signs(1),4)
    rec=[]
    for m in [1,4]:
        u=np.repeat(signs(m),4//m)
        e=np.mean((u-ref)**2)/2
        mean=max(0.,kernel((u-ref)/sqrt(2))/a)
        p=1-.999*exp(-.70*mean)
        rec.append(dict(m=m,contrast=np.mean(u*ref),energy=e,mean=mean,click=p))
    save("localenergy-control",rec)
    d=[]
    for name,key in [("energy","energy"),("click","click")]:
        x,y=[v[key] for v in rec]
        margin=(y-x)/2-.01
        span=2. if key=="energy" else 1.
        n=ceil(log(100)*span**2/(2*margin**2))
        d.append(dict(statistic=name,low=x,high=y,threshold=(x+y)/2,bias=.01,
                      n=n,span=span,risk=exp(-2*n*margin**2/span**2)))
    save("localenergy-test",d)


if __name__=="__main__":
    uncut()
    cutoff()
    test()
