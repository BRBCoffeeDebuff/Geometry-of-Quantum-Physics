"""47C. One returning point charge on a line. Exact apparent time in each view."""
from math import pi,sqrt
from functools import lru_cache
import numpy as np
from numpy.polynomial import Legendre
from scipy.special import roots_legendre
from scipy.linalg import matmul_toeplitz
from common import save
from softrecord import block

c2=.1447875856328
c3=.1048583154754


def motion(kind,speed):
    if kind=='quadratic':
        a=Legendre([0.,0.,sqrt(5)],domain=[0.,1.])
    else:
        w,U=np.linalg.eigh(block(2,20))
        c=np.zeros(41)
        idx=np.arange(2,41,2)
        c[idx]=U[:,-1]*np.sign(U[0,-1])*np.sqrt(2*idx+1)
        a=Legendre(c,domain=[0.,1.])
    v=a.integ(lbnd=0.)
    r=np.r_[0.,1.,np.real([x for x in a.roots() if abs(x.imag)<1.e-10 and 0<=x.real<=1])]
    a=a*(speed/max(abs(v(r))))
    v=a.integ(lbnd=0.)
    X=v.integ(lbnd=0.)
    assert abs(v(1))+abs(X(1))<1.e-10
    return X,v,a


@lru_cache(None)
def matrix(N):
    H=np.zeros((N+1,N+1))
    H[2::2,2::2]=block(2,N//2)/pi
    H[3::2,3::2]=block(3,(N-1)//2)/pi
    return H


def spectrum(traj,order,nsky,ng):
    X,V,A=traj
    t,w=roots_legendre(ng)
    t=(t+1)/2
    w=w/2
    v,a,x=V(t),A(t),X(t)
    B=w@(a*a/(1-v*v)**3)
    normX=w@(x*x)
    mu,z=roots_legendre(nsky)
    z=z*.75*(1-mu**2)
    jac=1-mu[:,None]*v
    u=t-mu[:,None]*x
    mass=w*a/jac**2
    # Evaluate the response moments in source time. No inversion or time bins.
    col=np.zeros((nsky,order+1))
    p=2*u-1
    h=np.ones_like(p)
    col[:,0]=mass.sum(1)
    col[:,1]=np.sum(mass*p,axis=1)*sqrt(3)
    for j in range(2,order+1):
        h,p=p,((2*j-1)*p*(2*u-1)-(j-1)*h)/j
        col[:,j]=np.sum(mass*p,axis=1)*sqrt(2*j+1)
    J=z@np.sum((col@matrix(order))*col,axis=1)
    energy=z@np.sum(mass*a/jac**3,axis=1)
    err=max(np.max(abs(col[:,:2])),np.max(abs(col[:,2]-12*sqrt(5)*(w@x))),
            np.max(abs(col[:,3]+60*sqrt(7)*mu*normX)))
    assert err<1.e-7
    odd=5040*normX**2/B
    frac=z@(col[:,3]**2)/B
    if nsky>=4:
        assert abs(frac-odd)<1.e-8
    return dict(order=order,sky=nsky,gauss=ng,budget=B,ratio=J/B,
                energy_rel=energy/B-1,moment_error=err,residual=1-z@np.sum(col**2,axis=1)/B,
                odd_share=odd,bound=c2-(c2-c3)*odd,
                uniform=c2-(c2-c3)*min(.0625,.0018*B))


def apparent(traj,mu,u):
    X,V,A=traj
    t=np.broadcast_to(u,np.broadcast_shapes(mu.shape,u.shape)).copy()
    lo=t*0
    hi=lo+1.
    for _ in range(12):
        res=t-mu*X(t)-u
        lo=np.where(res<0,t,lo)
        hi=np.where(res>0,t,hi)
        test=t-res/(1-mu*V(t))
        t=np.where((test<lo)|(test>hi),(lo+hi)/2,test)
    assert np.max(abs(t-mu*X(t)-u))<1.e-11
    den=1-mu*V(t)
    return V(t)/den,A(t)/den**3


def cells(traj,n,nsky):
    # Cell averages from exact velocity differences and a log-kernel quadratic form.
    m,z=roots_legendre(nsky)
    u=np.linspace(0,1,n+1)
    t,_=apparent(traj,m[:,None],u)
    D=np.diff(t,axis=1)*np.sqrt(n)
    prim=u*u*(.75-.5*np.log(np.where(u>0,u,1.)))
    c=n*np.r_[2*prim[1],np.diff(prim,2)]/pi
    return (z*.75*(1-m**2))@np.sum(D*matmul_toeplitz(c,D.T).T,axis=1)


def test():
    traj=motion("quadratic",.5)
    x,v,a=traj
    t,w=roots_legendre(256)
    u=(1+t)/2
    w=w/2
    mu=.6
    _,g=apparent(traj,np.array(mu),u)
    e3=sqrt(7)*(5*t**3-3*t)/2
    coeff=(w*e3)@g/sqrt(w@(g*g))
    check=-60*sqrt(7)*mu*(w@x(u)**2)/sqrt(w@(g*g))
    assert abs(coeff-check)<1.e-9
    # A randomized bounded score. Null p=.5, exact p>.5.
    from scipy.stats import binom
    prob=(1-coeff)/2
    for n in range(1,100000):
        k=int(binom.ppf(.99,n,.502))+1
        alpha=binom.sf(k-1,n,.502)
        beta=binom.cdf(k-1,n,prob-.002)
        if max(alpha,beta)<=.01:
            break
    assert max(alpha,beta)<=.01
    save("onesky-test",[dict(mu=mu,peak=.5,odd=coeff,exact=prob,dipole=.5,
                             n=n,cut=k,alpha=alpha,beta=beta)])
    u=np.linspace(0,1,301)
    rows=[]
    for m in (-mu,0.,mu):
        _,g=apparent(traj,np.array(m),u)
        for y,val in zip(u,g):
            rows.append(dict(mu=m,u=y,field=val))
    save("onesky-views",rows)


def main():
    data=[]
    grids=[]
    for name in ('quadratic','mode'):
        for speed in (.02,.20,.50,.70):
            traj=motion(name,speed)
            for order,sky,ng in ((32,24,180),(96,24,300),(192,24,450),(192,24,600),(192,48,600)):
                z=spectrum(traj,order,sky,ng)
                grids.append(dict(shape=name,speed=speed,**z))
            B=z['budget']
            r=z['ratio']
            c1=cells(traj,512,32)/B
            c2_=cells(traj,2048,32)/B
            assert abs(c2_-r)<1.e-4 and abs(z['energy_rel'])<1.e-7
            assert r<=min(z['bound'],z['uniform'])+1.e-9
            data.append(dict(shape=name,speed=speed,**z,grid512=c1,grid2048=c2_))
    save("onesky-data",data)
    save("onesky-refine",grids)
    test()


if __name__=="__main__":
    main()
