"""53J. Three kinds of frames and a localized violation of isolation."""
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.optimize import brentq
from common import save


def integral(k,p,N,L,a,b):
    s,w=leggauss(N)
    s=(1+s)/2
    w=w/2
    t=s[:,None,None]
    v=s[None,:,None]
    phase=np.exp(2j*np.pi*np.arange(L)/L)
    wt=w[:,None,None]*w[None,:,None]/L
    def f(z):
        return a*z+b*z**k
    # Orthonormal triple obtained by rotating the pole and one transverse direction.
    x=abs(np.sqrt(t*p)+np.sqrt((1-t)*(1-p)*v)*phase)**2
    y=abs(-np.sqrt((1-t)*p)+np.sqrt(t*(1-p)*v)*phase)**2
    z=(1-v)*(1-p)
    assert np.max(abs(x+y+z-1))<1e-9
    S0=f(p)+w@(f(s*(1-p))+f((1-s)*(1-p)))
    S1=np.sum(wt*6*t*(1-t)*(f(x)+f(y)+f(z)))
    Sav=3*np.sum(wt*2*(1-t)*f(x))
    estimate=2*S1-S0-Sav+f(p)
    # Independent moment evaluation of the quadratic reconstruction.
    def moment(j):
        return 2/((j+1)*(j+2))
    def Q(j):
        mean=moment(j)
        nxt=moment(j+1)
        return 12*(p*nxt+(1-p)*(mean-nxt)/2)-3*mean
    exact=a*Q(1)+b*Q(k)
    D=abs(b)*(1-3**(1-k))
    assert abs(exact-f(p))<=2*D+1e-9
    return dict(power=k,p=p,linear=a,nonlinear=b,radial=N,angles=L,
                aligned=S0,rotated=S1,random=Sav,value=f(p),fit=exact,range=D,
                error=abs(estimate-exact))


def limit(z):
    return 23*z+np.sqrt(20*z*(1+13*z))


def main():
    out=[]
    pairs=[(n,48) for n in (2,4,8,12,16)]+[(16,j) for j in (1,2,4,8,16,24)]
    for k,a,b in [(1,1.,0.),(2,.8,.2),(4,.999,.001),(19,.8,.15)]:
        for p in (.1,.33,.5,.7,.96):
            for N,L in pairs:
                r=integral(k,p,N,L,a,b)
                if N>=12 and L>=24:
                    assert r["error"]<1e-9
                out.append(r)
    save("almostalone-data",out)
    checks=[]
    for m in (3,4,7):
        for e in (.0000001,.00001,.00005,.001,.01):
            v=np.zeros(m)
            v[:2]=[np.sqrt(1-e),np.sqrt(e)]
            x=np.eye(m)[0]
            G=np.outer(v,v)-np.outer(x,x)
            _,V=np.linalg.eigh(G)
            M=V.T
            M[0]*=np.linalg.det(M)
            assert abs(np.linalg.det(M)-1)<1e-9
            d=sum(abs(abs(M@v)**2-abs(M@x)**2))/2
            assert abs(d-np.sqrt(e))<1e-9
            checks.append(dict(m=m,tilt_probability=e,errors_after_repair=0,
                               summed_drift=2*e,variation=d,bound=min(1,limit(2*e))))
    save("almostalone-tilt",checks)
    # Continuous bump near half intensity under a uniform complex input column.
    rare=[]
    for m in (3,4,7):
        for h in (.01,.001,1e-5,1e-7):
            mass=(.5+h)**(m-1)-(.5-h)**(m-1)
            rare.append(dict(m=m,width=h,affected_mass=mass,mean_drift_cap=2*m*mass,
                             largest_change=.5))
    save("almostalone-rare",rare)
    target=brentq(lambda z:limit(z)-.05,0,.01,xtol=1e-16)
    save("almostalone-precision",[dict(sum_error=z,limit=limit(z)) for z in
                                 (0.,1e-6,1e-5,1e-4,target,.001,.01)])
    print(target,limit(.0001),max(r["error"] for r in out if r["radial"]>=12 and r["angles"]>=24))


if __name__=="__main__":
    main()
