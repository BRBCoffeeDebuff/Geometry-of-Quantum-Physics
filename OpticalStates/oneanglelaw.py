"""One angle on an input sphere. All finite polynomial sign checks use integers."""
from math import comb,prod
from fractions import Fraction
import numpy as np
from scipy.special import eval_gegenbauer
from scipy.stats import betabinom
from common import save

rng=np.random.default_rng(55601)


def close(a,b):
    assert np.max(abs(np.asarray(a)-b))<1e-8,(a,b)


def coefficients(k):
    # In the variable d-3 in increasing powers.
    a=[0]*(k+1)
    for j in range(k+1):
        c=(2**(k-1)*(j==0)+(-2)**k*(j==k)-2*(-1)**j*comb(2*k,2*j))
        p=[c*prod(range(1,2*j,2))]
        for i in range(j,k):
            p=[(2*i+2)*x+y for x,y in zip(p+[0],[0]+p)]
        for i,b in enumerate(p):
            a[i]+=b
    assert all(v>=0 for v in a) and a[0]>0
    return a


def tail(k):
    def m(j):
        return Fraction(comb(2*j,j),4**j)
    return m(k)+2*sum(comb(k,j)*m(j) for j in range(k+1))/2**k


def multiplier(l,d):
    a=(d-2)/2
    t=1/np.sqrt(2)
    g=eval_gegenbauer(l,a,1)
    z=1+(eval_gegenbauer(l,a,0)-(3*eval_gegenbauer(l,a,t)+eval_gegenbauer(l,a,-t))/2)/g
    j=np.arange(l+1)
    q=2*j-l
    pm=betabinom.pmf(j,l,a,a)
    f=lambda y: np.cos(q*y)@pm
    close(z,1+f(np.pi/2)-(3*f(np.pi/4)+f(3*np.pi/4))/2)
    if l in (0,2):
        close(z,0.)
    elif l%2:
        assert z>=1-t-1e-8
    else:
        assert z>=.5-1e-8
        if l<=36:
            k=l//2
            b=coefficients(k)
            u=sum(v*(d-3)**i for i,v in enumerate(b))
            close(z,.5+u/(2**k*prod(d-1+2*i for i in range(k))))
    return z


def mixtures(X,Y,rule):
    old=(rule(X)+rule(Y))/2
    new=(rule((X+Y)/np.sqrt(2))+rule((X-Y)/np.sqrt(2)))/2
    return old,new


def main():
    data=[]
    for k in range(2,19):
        p=coefficients(k)
        data.append(dict(case="certificate",dim="",degree=2*k,result=min(p),
                         second=p[0],uncertainty=""))
    assert tail(19)<Fraction(1,2)
    for d in [3,4,6,12,24,60,200]:
        for l in range(49):
            data.append(dict(case="gap",dim=d,degree=l,result=multiplier(l,d),
                             second="",uncertainty=""))
    n=65536
    X,Y=rng.normal(size=(2,n,3))
    X/=np.linalg.norm(X,axis=1,keepdims=True)
    Y-=(X*Y).sum(axis=1,keepdims=True)*X
    Y/=np.linalg.norm(Y,axis=1,keepdims=True)
    close((X*Y).sum(axis=1),0.)
    x=np.array([[1.,0,0]])
    y=np.array([[0.,1.,1.]])/np.sqrt(2)
    for name,rule in [("quadratic",lambda z:z[:,0]**2),
                      ("fourth",lambda z:z[:,0]**4/(z**4).sum(axis=1)),
                      ("sign",lambda z:.5*(1+z[:,0])),
                      ("cap",lambda z:np.clip(200*abs(z[:,0])-199,0,1))]:
        a,b=mixtures(x,y,rule)
        if name=="quadratic":
            close([a[0],b[0]],[.5,.5])
        if name=="fourth":
            close([a[0],b[0]],[.5,2/3])
        data.append(dict(case=name+"_held",dim=3,degree="",result=a[0],second=b[0],
                         uncertainty=""))
        a,b=mixtures(X,Y,rule)
        u=(a-b)**2
        if name=="quadratic":
            close(u,0)
        if name=="sign":
            assert abs(u.mean()-(1-1/np.sqrt(2))/12)<6*u.std()/np.sqrt(n)
        data.append(dict(case=name+"_mc",dim=3,degree="",result=u.mean(),second=n,
                         uncertainty=u.std(ddof=1)/np.sqrt(n)))
    # Two dimensions permit an eighth harmonic under a balanced rotation.
    x=2*np.pi*np.arange(257)/257
    f=lambda t:.5+.5*np.cos(8*t)
    close(f(x)+f(x+np.pi/2),f(x+np.pi/4)+f(x-np.pi/4))
    save("oneanglelaw-data",data)
    print(len(data),tail(19),data[-6:])


if __name__=="__main__":
    main()
