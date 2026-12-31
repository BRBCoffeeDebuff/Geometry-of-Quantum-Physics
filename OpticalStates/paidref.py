"""50V. The common phase is random. The transmitted reference is a resource."""
from math import exp,sqrt,factorial
import numpy as np
from scipy.stats import poisson
from common import save
from pulsebits import weights,optimum,measurement,early,project


def sector(k,r,h):
    if not k:
        return np.array([1.,0.,0.,0.])
    if k==1:
        return np.array([1-r,r*(1+h)/2,0.,r*(1-h)/2])
    a=(1-r+1j*h*r)**k
    b=(1-2*r)**k
    p=np.array([1+b+2*a.real,1-b+2*a.imag,1+b-2*a.real,1-b-2*a.imag])/4
    assert p.min()>-1.e-13
    return np.maximum(0,p)


def score(k,r,h):
    p=sector(k,r,h)
    return .5+sqrt((p[0]+p[2])*(p[1]+p[3])),optimum(p)[0]


def forecast(n,L,h,eps=1.e-14):
    B=n+L
    r=n/B if B else 0.
    K=int(poisson.isf(eps,B))
    # At tiny tail masses a rounded quantile can undershoot by one.
    while poisson.sf(K,B)>eps:
        K+=1
    tail=poisson.sf(K,B)
    assert tail<=eps
    ks=np.arange(K+1)
    mass=poisson.pmf(ks,B)
    a,b=mass@np.array([score(int(k),r,h) for k in ks])+.5*tail
    one=exp(-B)*sqrt(n*L)*(1-(sqrt(1+h)+sqrt(1-h))/2)
    fidelity=exp(2*(np.hypot(L,h*n)-B))
    assert a-b>=one-1.e-10 and abs(mass.sum()+tail-1)<1.e-10
    if n==L:
        assert abs(a-b-one)<1.e-10
    if h==0:
        assert abs(a-b)<1.e-10
    return dict(n=n,L=L,hand=h,cutoff=K,tail=tail,early=a,late=b,gap=a-b,
                one=one,neighbor_fidelity=fidelity,external=optimum(weights(n,n*h))[0])


def check(k,r,h):
    # Fock occupations for the reference and two oppositely phased modes.
    columns=[]
    residue=[]
    for i in range(k+1):
        for j in range(k-i+1):
            l=k-i-j
            v=factorial(k)/(factorial(i)*factorial(j)*factorial(l))
            b=sqrt(v*(1-r)**l*(r*(1+h)/2)**i*(r*(1-h)/2)**j)
            columns.append(b*(1j)**(np.arange(4)*(i-j)))
            residue.append((i-j)%4)
    V=np.array(columns).T
    Q=np.zeros((4,V.shape[1]))
    for g in range(4):
        Q[g]=V[0].real*(np.array(residue)==g)
    p=(Q**2).sum(axis=1)
    Q=Q/np.where(p>0,np.sqrt(p),1)[:,None]
    A=project(V@Q.T)
    pay=(A+np.roll(A,-1,axis=0))/4
    E=measurement(p)
    Y=sum(x@y for x,y in zip(pay,E))
    a,b=score(k,r,h)
    e=.5+abs(np.linalg.eigvalsh(A[0]-A[2])).sum()/4
    slack=np.linalg.eigvalsh((Y+Y.conj().T)/2-pay).min()
    err=max(abs(Y-Y.conj().T).max(),-slack,abs(Y.trace()-b),abs(a-e),abs(p-sector(k,r,h)).max())
    assert err<1.e-8
    return dict(k=k,r=r,hand=h,early=e,late=Y.trace().real,slack=slack,error=err)


def main():
    tests=[check(k,r,h) for r in [0.,.13,.5,.77,1.] for h in [-1.,-.34,0.,.34,1.] for k in range(11)]
    save("paidref-sectors",tests)
    rows=[forecast(n,L,h) for n in [0.,.1,.75,1.,3.] for L in [0.,.1,1.,3.,10.,100.,1000.] for h in [0.,.34,1.]]
    for row in rows:
        z=forecast(row["n"],row["L"],row["hand"],1.e-7)
        row["coarse_difference"]=abs(row["late"]-z["late"])
        assert row["coarse_difference"]<=z["tail"]+1.e-10
    save("paidref-data",rows)
    sweep=[forecast(n,n,1.) for n in np.linspace(0.,4.,201)]
    save("paidref-equal",sweep)
    print(sweep[50],max(x["error"] for x in tests))


if __name__=="__main__":
    main()
