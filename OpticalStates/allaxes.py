"""50Y. A continuum of questions for one measured photon."""
from math import pi,sqrt,cos,sin,exp,lgamma
from itertools import product
import numpy as np
from scipy.integrate import quad
from common import save
from signspace import axes,solve


def meanabs(D):
    return exp(lgamma(D/2)-lgamma((D+1)/2))/sqrt(pi)


def integral(D):
    if D==1:
        return 1.
    norm=quad(lambda x:sin(x)**(D-2),0,pi/2,epsabs=1.e-13)[0]
    return quad(lambda x:cos(x)*sin(x)**(D-2),0,pi/2,epsabs=1.e-13)[0]/norm


def simulate(d,c,rng,N=20000):
    D=d*(1+c)
    # Fix a general unit signal. In a random basis its coordinates are uniform.
    u=rng.normal(size=d)+1j*c*rng.normal(size=d)
    u=u/np.linalg.norm(u)
    g=rng.normal(size=(N,d,d))+1j*c*rng.normal(size=(N,d,d))
    Q,R=np.linalg.qr(g)
    diag=R.diagonal(axis1=1,axis2=2)
    Q*=np.where(diag.real>0,1.,-1.)[:,None,:]
    a=Q@u
    rec=np.sign(a.real)
    plus=(1/sqrt(d)+a)/2
    minus=(1/sqrt(d)-a)/2
    assert np.max(abs((abs(plus)**2+abs(minus)**2).sum(axis=1)-1))<1.e-10
    scores=np.where(rec==1,abs(plus)**2,abs(minus)**2).sum(axis=1)
    broken=np.where(rec==1,abs(minus)**2,abs(plus)**2).sum(axis=1)
    lost=((scores+broken)/2).mean()
    assert abs(lost-.5)<1.e-10
    exact=.5+.5*sqrt(d)*meanabs(D)
    err=abs(scores.mean()-exact)
    se=scores.std(ddof=1)/sqrt(N)
    assert err<=6*se+1.e-9
    return dict(d=d,complex=c,N=N,theory=exact,sim=scores.mean(),se=se,
                z=err/se if se>1.e-14 else 0.,lost=lost)


def main():
    rows=[]
    for d in list(range(1,33))+[64,128]:
        for c in [0,1]:
            D=(1+c)*d
            exact=.5+.5*sqrt(d)*meanabs(D)
            numeric=.5+.5*sqrt(d)*integral(D)
            assert abs(exact-numeric)<1.e-9
            rows.append(dict(d=d,complex=c,theory=exact,integral=numeric,
                             error=abs(exact-numeric),limit=.5+.5*sqrt(2/((1+c)*pi))))
    save("allaxes-data",rows)
    planar=[]
    for m in range(2,13):
        U=axes(m)
        S=np.array(list(product([-1.,1.],repeat=m)))
        vec=U@S.T/m
        r=np.linalg.norm(vec,axis=0)
        D=vec[:,abs(r-r.max())<1.e-10]
        H=D@D.T/D.shape[1]
        bysign=.5+.5*np.sqrt(np.linalg.eigvalsh(H)).sum()
        exact=.5+.5*sqrt(2)/(m*sin(pi/(2*m)))
        assert abs(exact-bysign)<1.e-9
        numerical=""
        if m<=6:
            numerical=solve(U,np.full(m,1/m))[0]["score"]
            assert abs(exact-numerical)<1.e-7
        planar.append(dict(m=m,formula=exact,by_sign=bysign,optimal=numerical,circle=.5+sqrt(2)/pi))
    save("allaxes-planar",planar)
    rng=np.random.default_rng(5032)
    tests=[simulate(d,c,rng) for d in [1,2,3,5,8] for c in [0,1]]
    save("allaxes-checks",tests)
    print(max(z["z"] for z in tests),max(z["error"] for z in rows))


if __name__=="__main__":
    main()
