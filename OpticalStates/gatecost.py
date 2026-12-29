"""39Q. Information in a raw field gate around a step reversal."""
import numpy as np
from math import pi,log,sqrt,asinh,ceil
from scipy.integrate import quad
from scipy.special import roots_legendre,ndtr
from common import read,save
from pilot_cert import table
from gatecost_cert import check,enclose

ln=log(2)
exact=1/(2*ln)
half=(4-3*sqrt(2)+asinh(1))/ln


def weight(x):
    return x/np.pi*np.arccosh(1/np.where(x==0,1,np.abs(x)))


def ramp(n,grid):
    t=np.linspace(0,1,n//2+1)
    a={"uniform":t,"end":1-(1-t)**2,"cubic":1-(1-t)**3,
       "both":t*t*(3-2*t)}[grid]
    x=np.r_[-a[:0:-1],a]
    u=(x+1)/2
    w=weight(x)
    if grid=="both" and n==64:
        w=np.rint(w*1e8)/1e8
        save("gatecost-filter",[dict(j=int(round(s*65536)),height=int(round(v*1e8)))
                                for s,v in zip(u,w)])
    slopes=np.diff(w)/np.diff(u)
    mat=u[:,None]-u[None,:]
    f=mat**2*(.5*np.log(np.where(mat==0,1,np.abs(mat)))-.75)/pi
    g=f[1:,1:]+f[:-1,:-1]-f[1:,:-1]-f[:-1,1:]
    var=slopes@g@slopes
    m=np.diff(u)@((w[:-1]+w[1:])*np.sign(x[1:]+x[:-1]))/2
    assert var>0
    return dict(grid=grid,pieces=n,mean=m,variance=var,information=pi*m*m/(var*ln),
                max_slope=max(abs(slopes)),effective=15*pi*m*m/(var*ln))


def filters():
    rows=[ramp(n,g) for g in ("uniform","end","cubic","both")
          for n in (16,24,32,48,64,80,96,128,256)]
    save("gatecost-ramp",rows)
    check()
    z=next(r for r in rows if r["grid"]=="both" and r["pieces"]==64)
    assert abs(z["variance"]*pi-float(read("gatecost-bounds")[0]["pi_variance"]))<1e-10
    t=np.linspace(0,1,4001)
    p=np.diff(ndtr((np.r_[-np.inf,np.arange(-15,16)*.07,np.inf][None,:]-t[:,None])
                   *np.sqrt(4*10.8)),axis=1)
    risk=np.sum(p*(t[:,None]-np.asarray(table)/1000)**2,axis=1)
    assert max(abs(risk[::2]-[float(r["risk"]) for r in read("gatecost-risk")]))<1e-8


def angular(a,b,k):
    L=1+a+b
    j=np.arange(1,k+1)
    def integrated(t):
        z=np.arccos(np.clip((2*t-1+a-b)/L,-1,1))
        return L/4*(np.where(j==1,z,np.sin((j-1)*z)/np.maximum(1,j-1))
                    -np.sin((j+1)*z)/(j+1))
    score=2*integrated(.5)-integrated(0)-integrated(1)
    return 2*np.sum(score*score/j)/ln


def green(a,b,n):
    # Subtract the free logarithm analytically, resolving both corner roots.
    z,w=roots_legendre(n)
    y=(1+z)/2
    t=np.r_[.5*y*y,1-.5*y*y]
    f=np.r_[-y*w/2,y*w/2]
    u=np.sqrt(t+a)
    v=np.sqrt(1+b-t)
    p=u[:,None]*v
    return 1+2*f@np.log(p+p.T)@f/ln


def centered(L):
    z=sqrt(1-1/L**2)
    return (log(1+z)+.5/(L*(1+z))**2)/ln


def derivative(a,b):
    L=1+a+b
    x=(a+np.array([0.,.5,1.]))/L
    v=np.array([1.,-2.,1.])*L
    u=v@np.arcsin(np.sqrt(x))
    r=v@np.sqrt(x*(1-x))
    return (u+r)**2/(L*ln),(u-r)**2/(L*ln)


def endpoint(a,b):
    short=min(a,b)
    def f(x):
        g=derivative(short+x*(a-short),short+x*(b-short))
        return (a-short)*g[0]+(b-short)*g[1]
    return centered(1+2*short)+quad(f,0,1,epsabs=1.e-12,epsrel=1.e-12)[0]


def test():
    # One sign chosen randomly, amplitude magnitude one half, one preparation.
    w=next(r for r in read("gatecost-ramp") if r["grid"]=="both" and r["pieces"]=="64")
    rate=ndtr(sqrt(float(w["information"])))
    whole=ndtr(1.)
    sep=(whole-rate)/2-.003
    n=ceil(log(200)/(2*sep**2))
    save("gatecost-test",[dict(local=rate,optimal_local_quadrature=ndtr(sqrt(exact)),
          whole=whole,threshold=.5*(whole+rate),margin=sep,per_sign=n,
          probability_bound=np.exp(-2*n*sep**2))])


def main():
    filters()
    test()
    rows=[]
    grid=[]
    for a,b in [(0,0),(.5,0),(0,.5),(1,0),(0,1),(2,0),(4,0),(8,0),(.1,.1),
                (.25,.25),(.5,.5),(1,1),(1.5,1.5),(.25,.75),(.75,.25)]:
        f=endpoint(a,b)
        for n in [16,32,64,128,256]:
            z=green(a,b,n)
            ang=angular(a,b,2*n*n)
            grid.append(dict(before=a,after=b,per_half=n,green=z,modes=2*n*n,
                  angular=ang,kernel_error=abs(z-f),angular_error=abs(ang-f),
                  truncation_bound=4*(1+a+b)**2/(ln*(2*n*n)**2)))
        assert max(abs(z-f),abs(ang-f),abs(angular(b,a,131072)-f))<1e-7
        lo,hi,left,right=enclose(a,b)
        assert lo<=f<=hi
        rows.append(dict(before=a,after=b,fraction=f,noise_ratio=1/f,lower_fraction=lo,
                         upper_fraction=hi,lower_count=left,upper_count=right))
    save("gatecost-data",rows)
    save("gatecost-grid",grid)
    curves=[]
    for h in np.linspace(0,4,201):
        g=endpoint(h,0)
        sym=centered(1+h)
        assert g<=sym+1e-12 and g<half
        curves.append(dict(extra=h,balanced=sym,early=g,late=endpoint(0,h),limit=half))
    save("gatecost-curve",curves)
    # Shape from the closed expression checked against the angular basis.
    a=np.linspace(0,pi,321)
    x=np.cos(a)
    k=np.arange(1,16001)
    value=np.zeros_like(a)
    for group in np.array_split(k,64):
        value+=2/pi*np.sin(2*a[:,None]*group)@((-1.)**(group-1)/(4*group*group-1))
    assert max(abs(weight(x)-value))<1e-7
    save("gatecost-shape",[dict(t=(1+c)/2,ideal=v,angular=y)
          for c,v,y in zip(x[::-1],weight(x)[::-1],value[::-1])])


if __name__=="__main__":
    main()
