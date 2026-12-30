"""47R. Stress-test the joint classifier and wave bound, including the half-line sign."""
import numpy as np
from scipy.integrate import simpson
from scipy.linalg import eigh_tridiagonal,solve_banded
from scipy.special import ndtr
from common import save,read


def unit(x,s):
    return np.exp(-.5*(x/s)**2)/(s*np.sqrt(2*np.pi))


def h(x,d,s):
    return (ndtr((x+d/2)/s)-ndtr((x-d/2)/s))/d


def penalty(q,d,s,edges):
    # Starting in class minus at the far left, alternate every time an edge is crossed.
    def plus(x):
        return sum((-1)**j*ndtr((x-t)/s) for j,t in enumerate(edges))
    return .5*(1-plus(q+d/2)+plus(q-d/2))


def spectrum(d,s,k,R,N,edges):
    x=np.arange(1-N,N)*R/N
    diag=x*x+k*penalty(x,d,s,edges)+2*(N/R)**2
    off=-np.ones(len(x)-1)*(N/R)**2
    return eigh_tridiagonal(diag,off,select='i',select_range=(0,0),eigvals_only=True)[0]


def sign(d,s,k,E,x,z,R,N):
    # Independent half-line Dirichlet solve at fixed centered energy.
    step=R/N
    t=np.arange(N+1)*step
    def half(z):
        v=(x+t)**2+k*(.5-d*h(z+t,d,s)/2)-E
        bands=np.stack([-np.ones(N-1),2+step**2*v[1:-1],-np.ones(N-1)])
        b=np.zeros(N-1)
        b[0]=1.
        u=np.r_[1.,solve_banded((1,1),bands,b),0.]
        slope=(25-48*u[1]+36*u[2]-16*u[3]+3*u[4])/(12*step)
        return slope,u
    dz=.00025
    B,u=half(z)
    derivative=(half(z+dz)[0]-half(z-dz)[0])/(2*dz)
    eta=k*d/2
    integrand=(unit(t+z+d/2,s)-unit(t+z-d/2,s))/d
    integral=-eta*simpson(u*u*integrand,x=t)
    return dict(B=B,deriv=derivative,integral=integral,slack=eta*h(z,d,s)-integral,
                mismatch=abs(derivative-integral),peak=u.max())


def fixed():
    d=2.
    v=.0625
    s=np.sqrt(.2**2+v)
    x=np.linspace(-6,6,24001)
    def density(q):
        return (unit(q-2,s)+unit(q+2,s))/2
    p,m=density(x-1),density(x+1)
    acc=simpson(np.minimum(p,m),x=x)/2
    trap=simpson(p*(x<0)+m*(x>=0),x=x)/2
    er=np.mean([penalty(z,2.,s,[-2.,0.,2.]) for z in [-2.,2.]])
    save("oneline-pair",[dict(reading=q,plus=a,minus=b)
                         for q,a,b in zip(x[::50],p[::50],m[::50])])
    save("oneline-fixed",[dict(n=(4+v+1/(4*v)-1)/2,at0=trap,best=acc,three=er,
                                onebound=.25)])
    assert acc<=er+1.e-7 and er<.002 and trap>.49


def main():
    rows=[]
    sig=[]
    for r in read("softmeter-data"):
        j=int(r["case"])
        if j not in (0,3,4):
            continue
        d,s,n,k,opt=[float(r[a]) for a in ("d","sd","budget","k","opt")]
        E=1+2*n+k*opt
        configs={"center":[0.],"moved":[.2*d],"reversed":[-d,0.,d],
                 "comb":np.arange(-4,5)*d,"island":[-.9*d,-.5*d,0.],
                 "fine":np.arange(-8,9)*d*.2}
        for R,N in ((4,4096),(6,6144),(8,2048),(8,8192),(8,32768)):
            exact=spectrum(d,s,k,R,N,[0.])
            for name,e in configs.items():
                M=spectrum(d,s,k,R,N,e)
                gap=M-exact
                rows.append(dict(case=j,R=R,N=N,rule=name,energy=M,center=exact,
                                 gap=gap,reference=E,excessbound=(M-E)/k))
                assert gap>=-1.e-6
        assert abs(exact-E)<1.e-6
        for x in (0.,.4,1.5):
            for z in (-1.25,-.5,0.,.5,1.25,2.):
                for N in (2048,8192,32768):
                    a=sign(d,s,k,E,x,z,8.,N)
                    sig.append(dict(case=j,x=x,z=z,N=N,**a))
                assert a["slack"]>=-1.e-6 and a["mismatch"]<.0001*(1+abs(a["integral"]))
    save("oneline-data",rows)
    save("oneline-sign",sig)
    fixed()


if __name__=="__main__":
    main()
