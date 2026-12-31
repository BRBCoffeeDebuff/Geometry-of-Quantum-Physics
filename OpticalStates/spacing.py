"""38Q. Finite tests of a single shared phase pointer."""
from math import pi,sqrt,sin,cos,log,ceil,exp
import numpy as np
from scipy.linalg import expm
from scipy.special import roots_legendre
from scipy.stats import binom
from scipy.optimize import nnls
from common import save

S=sqrt(2.)


def weights(K,s=S):
    assert 1<s<2
    j=np.arange(1,K+1)
    a=2*s*sin(pi*s)*(-1.)**j/(pi*(s*s-j*j))
    c=np.sinc(s)
    tail=abs(cos(pi*s)-c-a@((-1.)**j))
    z=1+abs(a).sum()
    return np.r_[j,s],np.r_[abs(a),1]/z,c,tail,(max(0.,abs(c)-tail)/z)**2


def solve(K,m,s):
    # Nearest point to the origin of the convex hull of the sampled cosines.
    q,p,c,tail,floor=weights(K,s)
    x=np.linspace(0,pi,m+1)
    A=np.sqrt(p)[:,None]*np.cos(q[:,None]*x)
    u=nnls(np.vstack([A,np.ones(m+1)]),np.r_[np.zeros(len(p)),1.])[0]
    u/=u.sum()
    y=A@u
    err=(abs(y)@(np.sqrt(p)*q*q))*(pi/m)**2/4
    lower=2*min(y@A)-y@y-err
    upper=y@y
    assert lower<=upper+1e-12 and floor<=upper+1e-11
    return dict(s=s,degree=K,intervals=m,constant=c,tail=tail,analytic=floor,
           lower=max(0.,lower),upper=upper,mesh_cost=err,unif=p@(np.sinc(q)**2)),x,u


def design():
    rows=[]
    for K in [1,2,3,4,6,8,12,16,24]:
        for m in [32,128,512,2048,4096]:
            r,x,u=solve(K,m,S)
            rows.append(r)
            if K==12 and m==4096:
                save('spacing-fit',[dict(angle=a,pair_mass=w) for a,w in zip(x,u) if w>0])
                q,p,*_=weights(12)
                save('spacing-weights',[dict(input=f,weight=b,uniform=np.sinc(f)**2,
                    optimized=(np.cos(f*x)@u)**2) for f,b in zip(q,p)])
    for m in [32,128,512,2048,4096]:
        rows.append(solve(12,m,1.5)[0])
    save('spacing-data',rows)
    # A conservative analytic floor rounded down before sampling.
    assert weights(12)[-1]>.0031
    floor=.0031
    bias=.0003
    h=floor/2
    def kl(u,v):
        return u*log(u/v)+(1-u)*log((1-u)/(1-v))
    divergence=min(kl(h,bias),kl(h,floor-bias))
    n=ceil(log(100)/divergence)
    save('spacing-test',[dict(floor=floor,bias=bias,midpoint=h,launches=n,
        first_above=int(n*h)+1,bound=exp(-n*divergence),
        exact_upper=binom.sf(int(n*h),n,bias),
        exact_lower=binom.cdf(ceil(n*h)-1,n,floor-bias))])


def evolution():
    grid=[]
    points=np.array([0.,1.,2.,S,1.5,12.,13.,np.sqrt(3),S+1])
    for n in [4,8,16,32,64,128]:
        t,w=roots_legendre(n)
        unif=w@np.exp(-1j*pi*np.outer(t,points))/2
        finite=(np.arange(n)-(n-1)/2)*2*pi/n
        # Phase eigenbasis and a direct exponential in a rotated basis.
        transform=np.fft.fft(np.eye(n),axis=0)/sqrt(n)
        B=(transform*finite)@transform.conj().T
        ready=np.eye(n)[:,0]
        calc=np.array([expm(-1j*z*B)@ready for z in points])
        rotated=(transform@np.exp(-1j*np.outer(finite,points))/sqrt(n)).T
        err=np.max(abs(calc-rotated))
        assert err<1e-10 and abs((expm(-1j*n*B)@ready)[0])**2>1-1e-10
        grid.append(dict(order=n,integral=max(abs(unif-np.sinc(points))),
                 finite_vs_uniform=max(abs(calc[:,0]-np.sinc(points))),
                 unitary_error=err,return_at_n=abs((expm(-1j*n*B)@ready)[0])**2))
    assert grid[-1]['integral']<1e-10
    save('spacing-grid',grid)
    # The unbounded law of Boixo et al., example 2. Split the oscillatory tail.
    a=.25
    def ref(x):
        return 3*a*(np.sinc(a*x/pi)**4)/(2*pi)
    checks=[]
    for h in [8.,4.,2.]:
        for order in (8,16,32):
            t,w=roots_legendre(order)
            x=(np.arange(0,5000.,h)[:,None]+h*(t+1)/2)
            for z in [0.,.5,1.,S,1.+S,2.,1.5]:
                val=h*np.sum(ref(x)*np.cos(z*x)*w)
                u=2+z/(2*a)
                expected=0. if z>=1 else (u**3-4*(u-1)**3+6*max(0.,u-2)**3)/4
                tail=1/(pi*(5000*a)**3)
                if order==32:
                    assert abs(val-expected)<tail+1e-11
                checks.append(dict(value=z,cell=h,order=order,unbounded_integral=val,
                          exact=expected,tail_bound=tail,span2pi=np.sinc(z)**2,
                          span4pi=np.sinc(2*z)**2))
    save('spacing-control',checks)
    x=np.linspace(0,14,701)
    A=np.arange(13)*2*pi/13
    r=abs(np.exp(-1j*np.outer(x,A)).mean(axis=1))**2
    save('spacing-curve',[dict(value=a,uniform=np.sinc(a)**2,clock13=b)
                        for a,b in zip(x,r)])


def lines():
    rows=[]
    for name,s in [('common',2.),('half',1.5),('irrational',S)]:
        for K in (5,10,20,40,80):
            # Exact representation, no tests for approximate equality of real sums.
            sums=set()
            for j in range(K+1):
                for k in range(K+1-j):
                    if j+k:
                        key=(j,k) if name=='irrational' else (2*j+round(2*s)*k,0)
                        sums.add(key)
            q=np.array([(j+s*k) if name=='irrational' else j/2 for j,k in sums])
            R=K*s
            bound=2*pi/R*np.log(R/q).sum()
            rows.append(dict(family=name,copies=K,values=len(q),radius=R,
                            width_lower=bound,misclass_at_2pi=max(np.sinc(q)**2)))
    save('spacing-sums',rows)


if __name__=='__main__':
    design()
    evolution()
    lines()
