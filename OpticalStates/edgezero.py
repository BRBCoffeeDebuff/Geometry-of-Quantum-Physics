"""51B. Angular reversal when every possible zero must be used."""
from itertools import product
from math import sqrt,pi,comb
import numpy as np
from common import save
from howmany import fock,local


def basis(k,kind,eps=.01):
    t=np.arange(2*k)*pi/(2*k)
    p=np.ones(len(t))
    if kind=="unequal":
        t+=.13*np.sin(2*t+.41)
        p+=.6*np.cos(3*t-.13)
    if kind=="near":
        t[1]=eps
    return t,p/p.sum()


def conditioning(t,p):
    k=len(t)//2
    minimum=np.inf
    rev=0.
    residual=0.
    for w in product([0,1],repeat=len(t)):
        z=np.exp(1j*(t+pi*np.array(w)))
        M=np.sqrt(p[:,None]/2)*z[:,None]**np.arange(-k,k+1)
        _,s,V=np.linalg.svd(M)
        minimum=min(minimum,s.min())
        a=V[-1].conj()
        b=np.poly(z)[::-1]
        b=b/np.linalg.norm(b)
        rev=max(rev,abs(abs(a)-abs(a[::-1])).max())
        residual=max(residual,1-abs(np.vdot(a,b)),abs(M@b).max())
    assert max(residual,rev)<1.e-8
    return minimum**2,rev,residual


def direction(x,h):
    return np.array([1,sqrt((1+h)/2)*np.exp(1j*x),
                       sqrt((1-h)/2)*np.exp(-1j*x)])/sqrt(2)


def weights(k,h):
    # Individual occupations and their angular frequencies at phase zero.
    p=np.zeros(2*k+1)
    for i in range(k+1):
        for j in range(k+1-i):
            p[i-j+k]+=comb(k,i)*comb(k-i,j)*(.5**(k-i-j))*((1+h)/4)**i*((1-h)/4)**j
    f=np.sqrt(p*p[::-1]).sum()
    exact=((1+sqrt(1-h*h))/2)**k
    assert abs(exact-f)<1.e-10
    return f


def receiver(t,p,h):
    k=len(t)//2
    V=np.column_stack([direction(z+pi*b,h) for z in t for b in [0,1]])
    L=np.array([[1.,0.,0.],[0.,1.,1j],[0.,1.,-1j]])/np.sqrt(2)
    L[0,0]=1
    out=np.ones((1,V.shape[1]))
    for j in range(k):
        W=local(t[2*j:2*j+2],False)@L.conj().T
        out=np.einsum("aj,bj->abj",out,W@V).reshape(-1,V.shape[1])
    F=np.column_stack([fock(v,k) for v in V.T])
    assert abs(out.conj().T@out-F.conj().T@F).max()<1.e-8
    pr=abs(out)**2
    return .5*np.minimum(pr[:,::2],pr[:,1::2]).sum(axis=0)@p


def main():
    checks=[]
    data=[]
    for k in [1,2,3,4]:
        for kind in ["equal","unequal"]:
            t,p=basis(k,kind)
            lam,rev,err=conditioning(t,p)
            checks.append(dict(k=k,case=kind,lam=lam,reversal=rev,residual=err))
            for h in [-1.,-.6,0.,.001,.01,.1,.25,.6,.9,1.]:
                f=weights(k,h)
                cost=receiver(t,p,h)
                floor=lam*(1-f)/2
                overlap=.5+.25*(sqrt(1+h)+sqrt(1-h))
                upper=1-overlap**(2*k)
                assert floor<=cost+1.e-9 and cost<=upper+1.e-9
                analytic=""
                if k==1 and kind=="equal":
                    analytic=(1-sqrt((1+sqrt(1-h*h))/2))/2
                    assert floor<=analytic+1.e-9 and analytic<=cost+1.e-9
                data.append(dict(k=k,case=kind,h=h,affinity=f,lower=floor,achieved=cost,
                                 upper=upper,one_optimal=analytic))
    extra=[]
    for e in np.geomspace(1.e-4,pi/4,51):
        t,p=basis(2,"near",e)
        lam,rev,err=conditioning(t,p)
        extra.append(dict(epsilon=e,lam=lam,lower=lam*(1-weights(2,.6))/2,reversal=rev))
    save("edgezero-data",data)
    save("edgezero-checks",checks)
    save("edgezero-near",extra)
    print(checks[-1],data[17],extra[0])


if __name__=="__main__":
    main()
