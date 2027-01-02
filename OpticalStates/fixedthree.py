"""Balanced source test with no number cutoff and no mandatory phase control."""
from math import comb, sqrt, isqrt, log
from functools import lru_cache
from itertools import product
import numpy as np
from scipy.linalg import expm
from scipy.stats import binom
from onecurve import propagate, close, g
from common import save

rng=np.random.default_rng(55613)
rows=[]


def put(tag,n,a,b="",c="",d="",v="",r="",w=""):
    rows.append(dict(case=tag,n=n,score=a,compare=b,bright=c,dark=d,fidelity=v,
                     mixed_bound=r,coherent_bound=w))


def low(n):
    # Exact grid minimum in units of 1/(16*3**n).
    m=1+n//2
    A=[3*comb(n,i)*2**(n-i) for i in range(n+1)]
    B=[[6*comb(n,i)*comb(n-i,j) for j in range(n+1)] for i in range(n+1)]
    D=16*3**n
    def price(x):
        v=D-4*sum(A[i]*x[i] for i in range(m))
        v+=sum(B[i][j]*x[i]*x[j] for i in range(m) for j in range(m))
        return v+4*sum(min(0,2*sum(B[i][j]*x[j] for j in range(m))-4*A[i])
                       for i in range(m,n+1))
    best=min(map(price,product(range(5),repeat=m)))
    num=4*best-sum(B[i][i] for i in range(m))
    assert 6*num>4*D
    put("grid",n,best/D,num/(4*D))


def shifted(n):
    # Outward rounding by replacing sqrt(2n) by a smaller denominator.
    K=10**6
    R=isqrt(2*n*K*K)
    a=b=0
    v=2**n
    for i in range(n+1):
        x=5*(3*i-n)*K
        a+=v*abs(x-2*R)
        b+=v*abs(x+2*R)
        v=v*(n-i)//(2*(i+1))
    den=5*R*3**n
    assert 10*max(a,b)<=9*den
    put("shift",n,a/den,b/den)


@lru_cache(None)
def amplitudes(n):
    # Successive equal creations. Enumerate components (i,j,k).
    V={(0,0,0):1.}
    for t in range(1,n+1):
        out={}
        for q,v in V.items():
            for z in range(3):
                w=list(q)
                w[z]+=1
                c=tuple(w)
                out[c]=out.get(c,0)+v*sqrt(w[z]/(3*t))
        V=out
    X=np.array(list(V))
    p=np.array(list(V.values()))**2
    close(p.sum(),1.)
    i=np.arange(n+1)
    P=binom.pmf(i,n,1/3)[:,None]*binom.pmf(i[None,:],n-i[:,None],.5)
    close(P[X[:,0],X[:,1]],p)
    return X,p,P


def rate(f,n):
    X,p,P=amplitudes(n)
    a,b,c=f[X].T
    e=p@((1-a)*(1-b)*(1-c)+a*b*(1-c)+a*c*(1-b)+b*c*(1-a)+4*a*b*c)
    x=f[:n+1]
    close(e,1-3*P.sum(axis=0)@x+6*x@P@x)
    if n!=1:
        assert e>=1/6-1e-8
    return e


def bounds(e,b,d):
    assert e<1/6
    t=6*e
    z=1-b+d
    return np.maximum(0.,[1-z/(g*(1-t)),1-(sqrt(max(0,z))+sqrt(2*t))**2/(g*(1-t))])


def optical():
    I=np.eye(9,6)
    f=np.eye(18)[1]
    for j in range(64):
        v=rng.normal(size=(9,9))+1j*rng.normal(size=(9,9))
        V=expm((v-v.conj().T)*[.004,.08,.5,.001][j%4])@I
        p=rng.dirichlet(np.ones(6))*10**rng.uniform(-5,-2)
        p[1]+=1-p.sum()
        h=rng.random(18)
        h[0]=1e-5
        h[1]=.9999
        src=np.sqrt(p)*np.exp(1j*rng.uniform(0,2*np.pi,6))
        e=sum(w*rate(h,n) for n,w in enumerate(p))
        b,d=propagate(src,V,h)
        u,w=sum(t*propagate(x,V,h) for t,x in zip(p,np.eye(6)))
        F=abs(V[0,0]+V[1,1])**2/4
        m=bounds(e,u,w)[0]
        a=bounds(e,b,d)[1]
        assert max(m,a)<=F+1e-8
        put("optics",j,e,p[1],b,d,F,m,a)
    V=I.copy()
    V[1,1]=-1.
    close(propagate(np.eye(6)[1],V,f),[0,1])
    put("reversal",1,0,1,0,1,0,0,0)
    for j in range(41):
        e=10**(-5+j/10)
        # A scale comparison holding the measured difference fixed.
        put("precision",j,e,"",.995,0,"",*bounds(e,.995,0))
    for m in [100000,10000000]:
        r=sqrt(log(300)/(2*m))
        e=.001+4*r+.0005
        s=.995-2*r-.0005
        put("design",m,e,s,"","","",*bounds(e,s,0))


def main():
    for n in range(2,7):
        low(n)
    for n in range(7,1024):
        shifted(n)
    for n in [2,3,4,5,6,7,9,12,25,52,109,137]:
        i=np.arange(n+1)
        for tag,h in [("ordinary",1-.01**i),("parity",i%2),
                      ("threshold",(i>n/3+.4*sqrt(2*n/9))*1.),
                      ("exception",np.eye(n+1)[1])]:
            put(tag,n,rate(h,n))
        for _ in range(15):
            rate(rng.random(n+1),n)
    for n in [6,15,35,60,100]:
        # First port gets 50%, the others 25%. Fixed common threshold.
        i=np.arange(n+1)
        P=binom.pmf(i,n,.5)[:,None]*binom.pmf(i[None,:],n-i[:,None],.5)
        x=(i>3*n/8)*1.
        a=np.add.outer(x,x)
        z=n-np.add.outer(i,i)
        e=(P*(a+x[z.clip(min=0)]-1)**2).sum()
        put("unequal",n,e,rate(x,n))
        put("one_reader",n,(2/3)**n)
    assert e<1/6
    optical()
    save("fixedthree-data",rows)
    print(len(rows),rows[-2:])


if __name__=="__main__":
    main()
