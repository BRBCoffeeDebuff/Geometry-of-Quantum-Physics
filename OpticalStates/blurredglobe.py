"""Information-optimal noisy binary record and its three-label limit."""
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import eval_legendre,roots_legendre
from common import save
rng=np.random.default_rng(55716)
rows=[]
alpha=np.sqrt(3)/2


def put(case,g,k,v,w,y="",se="",n=""):
    rows.append(dict(case=case,gamma=g,index=k,value=v,reference=w,extra=y,se=se,n=n))


def parm(g):
    a=2*g
    def mass(b):
        return .5*(np.hypot(b,a)+b*b/a*np.arcsinh(a/b))
    b=brentq(lambda t:mass(t)-1,1e-14,1,xtol=1e-15)
    return a,b


def series(a,b,k):
    # Expand about the endpoint. Sign is fixed from the first nonzero term.
    d=np.hypot(a,b)
    r2=(a/d)**2
    w=-.5
    for j in range(2,k+1):
        w*=1-1.5/j
    w*=r2**k
    # Average of P_{2k} (1-z^2)^k from leading terms.
    from math import comb
    m=(-1)**k*2**(2*k)/((4*k+1)*comb(4*k,2*k))
    s=w*m
    for j in range(k+1,100000):
        m*=4*j*j/(2*j*(2*j+1)-2*k*(2*k+1))
        w*=r2*(1-1.5/j)
        s+=w*m
        if abs(w*m)<abs(s)*1e-15:
            break
    assert j<99999
    return d*s


def check(g):
    a,b=parm(g)
    def profile(t):
        return np.hypot(b,a*t)+a*t
    x,w=roots_legendre(320)
    f=profile(x)
    assert abs(w@f/2-1)<1e-8
    info=w@(f*np.log2(f))/2
    put("binary",g,b,info,alpha*g,g)
    for k in range(1,9):
        val=quad(lambda t:np.hypot(b,a*t)*eval_legendre(2*k,t),0,1,
                 epsabs=3e-14,epsrel=1e-12)[0]
        u=series(a,b,k)
        assert abs(val-u)<1e-8 and u*(-1)**(k+1)>0
        put("legendre",g,2*k,u,val,abs(u-val))
    print(g,info,series(a,b,8))
    n=160000
    angles=np.arange(3)*2*np.pi/3
    axes=np.c_[np.cos(angles),np.sin(angles),np.zeros(3)]
    for j,theta in enumerate([0.,.4,1.8,np.pi]):
        x=np.array([np.cos(theta),np.sin(theta),0])
        # Uniform sphere proposal, independent of the eventual reader.
        keep=[]
        while sum(map(len,keep))<n:
            u=rng.normal(size=(n,3))
            u/=np.linalg.norm(u,axis=1)[:,None]
            keep.append(u[rng.random(n)*profile(1)<profile(u@x)])
        u=np.vstack(keep)[:n]
        proj=u@axes.T
        i=rng.integers(0,3,n)
        k=(i+1)%3
        order=np.where(proj[np.arange(n),i]>=proj[np.arange(n),k],i,k)
        for case,out,ref in [("binary_test",proj[:,0]>0,(1+g*x[0])/2),
                             ("trine",order==0,(1+alpha*g*x[0])/3),
                             ("nearest",proj.argmax(1)==0,(1+g*x[0])/3)]:
            val=out.mean()
            se=np.sqrt(ref*(1-ref)/n)
            if case!="nearest":
                assert abs(val-ref)<6*se+5/n
            put(case,g,j,val,ref,theta,se,n)


for g in [.1,.5,.9,.99]:
    check(g)
for g in np.linspace(0,1,101):
    put("line",g,0,alpha*g,g)
save("blurredglobe-data",rows)
print(len(rows),"rows")
