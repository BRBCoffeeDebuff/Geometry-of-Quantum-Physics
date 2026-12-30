"""47F. Paid correlations, beam-splitter realizations and sign control."""
from math import sqrt,atanh,exp
import numpy as np
from scipy.optimize import brentq
from scipy.special import xlogy
from scipy.stats import binom
from common import save


def entropy(x):
    a=(x-1)/2
    return xlogy(a+1,a+1)-xlogy(a,a)


def pieces(n,r,d,x):
    y=d/x
    v=(n*x-y)/(n-1)
    p=n*r*x*np.arctanh(1/x)/2
    w=n*entropy(x)-entropy(y)-(n-1)*entropy(v)
    return p,w


def derivative(x,n,r,d):
    y=d/x
    v=(n*x-y)/(n-1)
    return (n*r/2*(atanh(1/x)-x/(x*x-1))+
            n*(atanh(1/x)-atanh(1/v))+y/x*(atanh(1/y)-atanh(1/v)))


def settings():
    opts=[]
    mesh=[]
    path=[]
    for n,r,d in [(2,1,2),(3,.1,1.3),(6,1,2),(32,.05,5),(64,1,2)]:
        x=brentq(derivative,sqrt(d),d-1.e-14,args=(n,r,d),xtol=1.e-14)
        y=d/x
        v=(n*x-y)/(n-1)
        p,w=pieces(n,r,d,x)
        # Orthogonal mixer sends first mode to uniform direction.
        e=np.ones(n)/sqrt(n)
        a=e.copy()
        a[0]-=1
        M=np.eye(n)-2*np.outer(a,a)/(a@a)
        local=M@np.diag([y]+[v]*(n-1))@M.T
        sig=e*sqrt(r*x*n)
        rev=sig.copy()
        rev[1::2]*=-1
        assert max(abs(np.diag(local)-x))<1.e-10
        assert abs(sig@local@sig-n*r*d)<1.e-10
        free=n*entropy(x)-sum(entropy(np.linalg.eigvalsh(local)))
        assert abs(w-free)<1.e-10
        ind=pieces(n,r,d,sqrt(d))[0]
        assert ind>p+w
        opts.append(dict(n=n,r=r,d=d,x=x,plus=y,other=v,scaled=atanh(1/x),
                         rho=local[0,1]/x,product=ind,signal=p,prep=w,
                         paid=p+w,saved=ind-p-w,D=n*r*d,reverse=rev@local@rev))
        for steps in (100,1000,10000,100000):
            grid=np.linspace(sqrt(d),d,steps+1)
            A,B=pieces(n,r,d,grid)
            j=np.argmin(A+B)
            gap=(A[j]+B[j])-(p+w)
            assert gap>=-1.e-10
            mesh.append(dict(n=n,steps=steps,x=grid[j],cost=A[j]+B[j],gap=gap))
        assert gap<1.e-6
        if n==2:
            for t in np.linspace(sqrt(d),d,601):
                P,F=pieces(n,r,d,t)
                path.append(dict(x=t,signal=P,prep=F,saved=ind-P,net=ind-P-F,
                                 rho=d/t**2-1))
    save('softnoise-data',opts)
    save('softnoise-grid',mesh)
    save('softnoise-path',path)
    a=opts[0]
    p,q=[(1-exp(-a[k]/2))/2 for k in ('D','reverse')]
    def test(n):
        k=int(binom.ppf(.99,n,p+.002))+1
        return k,binom.sf(k-1,n,p+.002),binom.cdf(k-1,n,q-.002)
    for n in range(1000,1000001,100):
        k,al,be=test(n)
        if max(al,be)<=.01:
            break
    assert max(al,be)<=.01
    save("softnoise-test",[dict(plus=p,reverse=q,n=n,cut=k,alpha=al,beta=be,
                                cost_budget=a['saved']/2)])


if __name__=="__main__":
    settings()
