"""41L. Approximation by free states and by the matched family on the open line."""
from math import sqrt,exp,ceil,log
import numpy as np
from scipy.integrate import quad
from scipy.optimize import minimize
from scipy.special import roots_laguerre,eval_genlaguerre
from common import save


def hankel(c):
    n=len(c)
    j=np.add.outer(np.arange(n),np.arange(n))
    return np.r_[c/np.sqrt(np.arange(1,n+1)),np.zeros(n)][j]


def spectrum(c,points,shift):
    x,w=roots_laguerre(points)
    s=x[:,None]+x
    H=sum(a*eval_genlaguerre(j,1,s)/sqrt(j+1) for j,a in enumerate(c) if a!=0)
    K=np.sqrt(w[:,None]*w)*np.exp(.5j*shift*s)*H
    return np.linalg.svd(K,compute_uv=False)[0]**2


def fit(c,grid=12):
    # Directly maximize the matched overlap, independent of the top orbital.
    a=c*np.sqrt(np.arange(1,len(c)+1))
    def value(z):
        return (1-abs(z)**2)**2*abs(np.polynomial.polynomial.polyval(z,a))**2
    def obj(pt):
        z=pt[0]+1j*pt[1]
        return -value(z) if abs(z)<1 else 0.
    z=np.arange(grid)[:,None]*np.exp(2j*np.pi*np.arange(2*grid)/(2*grid))/grid
    v=value(z)
    top=np.argsort(v.ravel())[-4:]
    def refine(a):
        result=minimize(obj,[a.real,a.imag],method="Nelder-Mead",
                 options=dict(xatol=1.e-12,fatol=1.e-14,maxiter=700))
        return -result.fun,complex(*result.x)
    peak,x=max([refine(z.ravel()[j]) for j in top],key=lambda t:t[0])
    return v.max(),peak,x


def spectral_overlap(c,z):
    # Template w.r.t. the Laguerre clock with unit width and center zero.
    lam=(1+z)/(1-z)
    def integrand(k):
        g=sum(a*eval_genlaguerre(j,1,2*k)/sqrt(j+1) for j,a in enumerate(c) if a!=0)
        return 4*lam.real*k*np.exp(-(1+lam)*k)*g
    value=quad(integrand,0,np.inf,epsabs=1.e-12,epsrel=1.e-12,complex_func=True)[0]
    return abs(value)**2


def family():
    rows=[]
    for d in [1.e-7,1.e-6,1.e-5,.0001,.001,.005,.01,.02,.05,.08,.10,.12,.15,.20,.25,.35,.50]:
        a,b=sqrt(1-d),sqrt(d/3)
        for phase in [0.,np.pi,.851]:
            c=np.array([a,0.,sqrt(d)*np.exp(1j*phase)])
            peak=((a+3*b)**2/(12*b))**2 if 3*b>a else a*a
            best=((a+sqrt(a*a+4*b*b))/2)**2
            sv=np.linalg.svd(hankel(c),compute_uv=False)[0]**2
            _,num,z=fit(c)
            sampled=spectrum(c,12,1.317)
            check=spectral_overlap(c,z)
            err=max(abs(sv-best),abs(num-peak),abs(check-peak),abs(sampled-best))
            assert err<1.e-8
            if best>=.96:
                assert 1-peak<=3*(1-best)+1.e-10
            rows.append(dict(weight=d,phase=phase,free=best,template=peak,integral=check,
                   faulty_width=check/((1+z)/(1-z)).real,max_error=err,ratio=(1-peak)/(1-best),proved=int(best>=.96)))
    save("nearshape-data",rows)


def other():
    rng=np.random.default_rng(4112)
    rows,grids=[],[]
    for n in [3,5,8,12]:
        for d in [.002,.025,.1,.4]:
            t=rng.normal(size=n-1)+1j*rng.normal(size=n-1)
            c=np.r_[sqrt(1-d),sqrt(d)*t/np.linalg.norm(t)]
            H=hankel(c)
            U,S,_=np.linalg.svd(H)
            free=S[0]**2 # equals optimum above one half
            assert free>.5
            f=U[:,0]
            aa=np.convolve(f,f)
            I=np.sum(abs(aa)**2/np.arange(1,len(aa)+1))
            assert I+1.e-10>=free
            _,opt,z=fit(c,37)
            integral=spectral_overlap(c,z)
            assert abs(integral-opt)<1.e-8
            if free>=.96:
                assert 1-opt<=3*(1-free)+1.e-9
            rows.append(dict(n=n,weight=d,free=free,template=opt,integral=integral,
                 fourth=I,ratio=(1-opt)/(1-free),x=z.real,y=z.imag))
            for count in [2,4,8,16,32]:
                raw,refined,_=fit(c,count)
                val=spectrum(c,count,-.47)
                if count>=n:
                    assert abs(val-free)<1.e-8
                grids.append(dict(n=n,weight=d,grid=count,quad=val,quad_error=abs(val-free),
                           raw=raw,raw_error=abs(raw-opt),refined=refined,fit_error=abs(refined-opt)))
    save("nearshape-other",rows)
    save("nearshape-grid",grids)


def failures():
    rows=[]
    for w,t in [(1,0),(.1,0),(10,0),(100,0),(1,3),(1,30)]:
        rows.append(dict(case="clock",width=w,delay=t,second_stream=0,
             free=1.,fixed=(4*w/((1+w)**2+t*t))**2,aligned=1.))
    for p in [.001,.02,.05,.2]:
        rows.append(dict(case="streams",width=1.,delay=0.,second_stream=p,
             free=1-p,fixed=p,aligned=1-p))
    save("nearshape-clock",rows)
    rows=[]
    for W in [.0001,.001,.01,.03,.1,.3,1.,2.,4.,8.]:
        def area(i,j):
            return quad(lambda k:4*k*exp(-2*k)*eval_genlaguerre(i-1,1,2*k)*
                        eval_genlaguerre(j-1,1,2*k)/sqrt(i*j),0,W,epsabs=1.e-18)[0]
        p,q,a=area(1,1),area(3,3),area(1,3)
        rows.append(dict(cutoff=W,mass1=p,mass3=q,conditional=a*a/(p*q),
                   subnormalized=a*a,full=0.,free3=1/3,template3=3/16))
    save("nearshape-band",rows)
    lo=1-.12/3
    hi=.99
    gap=(hi-lo)/2-.005
    n=ceil(log(100)/(2*gap*gap))
    save("nearshape-test",[dict(low=lo,high=hi,bias=.005,mid=(lo+hi)/2,n=n,
              cut=int(n*(lo+hi)/2)+1,risk=exp(-2*n*gap*gap),previous=exp(-2*(n-1)*gap*gap))])


if __name__=="__main__":
    family()
    other()
    failures()
