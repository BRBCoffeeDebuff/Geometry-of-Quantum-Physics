"""39L. Optical completion with a last time, in unit time and power."""
from math import asinh,log,pi,sqrt,exp
import numpy as np
from scipy.integrate import quad
from scipy.linalg import solve
from scipy.special import hyp2f1
from common import save


def integral(fun,lo,hi):
    return quad(fun,lo,hi,epsabs=2e-12,epsrel=2e-12,limit=300)[0]


def start_end(a,D,side):
    if a==0:
        return 0.
    if side=="end" and a/D<.01:
        return 2*a**1.5/(3*sqrt(D))*hyp2f1(.5,1.5,2.5,-a/D)
    return sqrt(a*(a+D))+(1 if side=="start" else -1)*D*asinh(sqrt(a/D))


def coefficients(v,D,side):
    return np.diff([start_end(a,D,side) for a in range(len(v)+1)])@v


def history(v,D=np.inf):
    # Age a is positive into the past. Compute the ordinary half-integral
    # cost after mapping the window to a half-line, including the Jacobian.
    def square(z):
        def f(x):
            if x<=0:
                return 0.
            if D==np.inf:
                return 2*sqrt(x)
            h=D+z
            return sqrt(x*(h+x)/h)+sqrt(h)*asinh(sqrt(x/h))
        return sum(c*(f(i+1-z)-f(i-z)) for i,c in enumerate(v))**2/pi
    return sum(integral(square,i,i+1) for i in range(len(v)))


def extension(v,D):
    # Integrate the variation from infinite deadline, z=1/time.
    def derivative(z):
        if z==0:
            return (sum(c*2*((i+1)**1.5-i**1.5)/3 for i,c in enumerate(v)))**2/pi
        return coefficients(v,1/z,"end")**2/(z*pi)
    return history(v)+integral(derivative,0,1/D)


def finite(v,D,n):
    # No optimized tail or action bound supplied. Piecewise constant
    # past, full logarithmic interaction, zero total area constraint.
    edges=np.r_[np.arange(-len(v),0),np.linspace(0,D,n+1)]
    z=edges.astype(np.longdouble)
    d=abs(z[:,None]-z[None,:])
    d[d==0]=1
    F=d*d*(np.log(d)/2-.75)/np.longdouble(pi)
    np.fill_diagonal(F,0)
    K=np.asarray(np.diff(np.diff(F,axis=0),axis=1),dtype=float)
    w=np.diff(edges)
    block=K[-n:,-n:]
    L=np.block([[block,w[-n:,None]],[w[None,-n:],np.zeros((1,1))]])
    past=np.asarray(v)[::-1]
    r=solve(L,-np.r_[K[-n:,:-n]@past,sum(v)],assume_a="sym")[:-1]
    y=np.r_[past,r]
    assert abs(y@w)<1e-10 and np.ptp((K@y)[-n:]/w[-n:])<1e-8
    uniform=np.r_[past,np.full(n,-sum(v)/D)]
    gain=(uniform-y)@K@(uniform-y)
    assert abs(gain-(uniform@K@uniform-y@K@y))<1e-9
    return dict(action=y@K@y,uniform=uniform@K@uniform,saving=gain,
                energy=(w*y)@y,peak=max(abs(r)),x0=r[0],x1=r[-1]),edges,y,uniform


def bandwidth(edges,y,N):
    # Positive angular frequencies only. Sum cell transforms before squaring.
    z,w=np.polynomial.legendre.leggauss(12)
    h=np.diff(edges)
    t=edges[:-1]+h/2
    res=0.
    for first in range(0,N,64):
        omega=((np.arange(first,min(first+64,N))+.5)[:,None]+z/2).ravel()
        a=omega[:,None]*h/2
        field=(np.exp(-1j*omega[:,None]*t)*np.sinc(a/pi))@(h*y)
        res+=np.sum((abs(field)**2/omega).reshape(-1,len(z))@w)/(2*pi)
    return res


def main():
    d=1.
    one=np.ones(3)
    g=np.diff([start_end(i,d,"start") for i in range(4)])
    h=np.diff([start_end(i,d,"end") for i in range(4)])
    cross=np.cross(g,h)
    histories={"box":np.ones(1),"bipolar":np.array([-1.,1.]),
               "start_only":np.array([g[1]/g[0],-1.]),
               "end_only":np.array([h[1]/h[0],-1.]),
               "both":cross/max(abs(cross))}
    data,grid,pulses,bands,tests,profile=[],[],[],[],[],[]
    for name,v in histories.items():
        for D in ([.25,1.,4.,16.] if name=="box" else [1.]):
            val=history(v,D)
            other=extension(v,D)
            a,h=coefficients(v,D,"start"),coefficients(v,D,"end")
            assert abs(val-other)<1e-8
            assert (abs(a)<1e-10)==(name in ("start_only","both"))
            assert (abs(h)<1e-10)==(name in ("end_only","both"))
            data.append(dict(case=name,D=D,ages=" ".join(format(x,".15g") for x in v),
                             infimum=val,variation=other,error=abs(val-other),infinite=history(v),
                             entry=a,exit=h,slope=-h*h/(pi*D),log_energy=(a*a+h*h)/(pi*pi*D)))
            for n in [8,16,32,64,128,256,512,1024]:
                row,edges,y,flat=finite(v,D,n)
                grid.append(dict(case=name,D=D,cells=n,**row,gap=row["action"]-val,
                                 relative=row["action"]/val-1))
                assert row["action"]>=val-1e-9
                if name=="box" and D==1 and n==64:
                    for lo,hi,x,u in zip(edges,edges[1:],y,flat):
                        pulses.append(dict(start=lo,end=hi,optimal=x,uniform=u))
                    for case,wave,true in [("grid",y,row["action"]),("flat",flat,row["uniform"])]:
                        E=(np.diff(edges)*wave)@wave
                        for limit in [8,32,128,512,2048]:
                            partial=bandwidth(edges,wave,limit)
                            assert -1e-9<=true-partial<=E/limit+1e-9
                            bands.append(dict(case=case,omega=limit,observed=partial,missing=true-partial,
                                              tail_bound=E/limit,total=true))
                    tests.append(dict(cells=n,uniform=row["uniform"],grid=row["action"],
                                      saving=row["saving"],floor=row["saving"]-.01,goal=.03,
                                      blank_grid=exp(-row["action"]),blank_flat=exp(-row["uniform"])))
    for D in np.geomspace(.0625,64,121):
        profile.append(dict(D=D,infimum=history([1.],D),grid=finite([1.],D,64)[0]["action"],
                            infinity=history([1.])))
    for tag,rows in [("data",data),("grid",grid),("pulse",pulses),("band",bands),
                     ("test",tests),("profile",profile)]:
        save("ending-"+tag,rows)


if __name__=="__main__":
    main()
