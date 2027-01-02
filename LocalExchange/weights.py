"""Worst-case analyzer weights and matched-source counterexamples."""
from math import comb
from functools import lru_cache
from scipy.linalg import expm
from scipy.stats import binom
from common import np,save,figure,finish,blue,orange,green
rng=np.random.default_rng(311206)
rows,tests=[],[]

def weight(k):
    return (comb(k*k,(k*k-k)//2)/2**(k*k))**2

@lru_cache(None)
def effect(n,a):
    j=np.arange(n+1)
    J=np.diag(np.sqrt(j[1:]*(n+1-j[1:])),1)
    U=expm((J-J.T)*np.pi/4)
    return U.T@(((1-a)**j)[:,None]*U)

def thin(n,i,j,a):
    out=0.
    for u in range(min(i,j)+1):
        for v in range(n-max(i,j)+1):
            m=n-u-v
            coef=np.sqrt(comb(i,u)*comb(j,u)*comb(n-i,v)*comb(n-j,v))
            out+=coef*(1-a)**(u+v)*a**m*effect(m,1.)[i-u,j-u]
    return out

for k in range(1,11):
    for n in range(k,141):
        z=binom.pmf(np.arange(n+1),n,.5)
        value=(z[:-k]*z[k:]).max()
        rows.append(dict(order=k,number=n,maximum=value,bound=weight(k),ratio=value/weight(k)))
        assert value<=weight(k)+1e-12
        if n in (k*k,k*k-2):
            assert abs(value-weight(k))<1.e-12
for n in [1,2,5,9,14,21]:
    for a in [0.,.17,.68,1.]:
        E=effect(n,a)
        err=max(abs(thin(n,i,j,a)-E[i,j]) for j in range(n+1) for i in range(j))
        assert err<1.e-9
        for k in range(1,n+1):
            assert abs(E.diagonal(k)).max()**2<=weight(k)+1.e-10
        tests.append(dict(test="loss",number=n,eff=a,grid=0,estimate=err,limit=1.e-9))

def pair(n,i,j,s):
    psi=np.zeros(n+1)
    psi[i],psi[j]=1/np.sqrt(2),s/np.sqrt(2)
    return np.outer(psi,psi)

def read(rho,a,b,m):
    n=len(rho)-1
    V=np.exp(2j*np.pi*np.outer(np.arange(m)/m,np.arange(n+1)))
    M=rho*effect(n,a)*effect(n,b)
    return np.sum((V@M)*V.conj(),axis=1).real

def bound(trace):
    m=len(trace)
    f=abs(np.fft.fft(trace))/m
    return sum(f[k]/weight(k)/(2 if 2*k==m else 1) for k in range(1,m//2+1))

for n in (2,5,8,12):
    for a,b in [(1.,1.),(.46,.92)]:
        for m in (2,3,5,6,11,16,29):
            vals=[]
            for _ in range(11):
                M=rng.normal(size=(n+1,3))+1j*rng.normal(size=(n+1,3))
                R=M@M.conj().T
                R/=np.trace(R)
                actual=np.triu(abs(R),1).sum()
                estimate=bound(read(R,a,b,m))
                assert estimate<=actual+1e-9
                vals.append(estimate/actual)
            tests.append(dict(test="ratio",number=n,eff=a,grid=m,estimate=max(vals),limit=1.))

for k in (1,2,3,5,7,10,12):
    n=k*k
    i=(n-k)//2
    R=pair(n,i,i+k,1)
    for m in (2*k,2*k+1,2*k+6):
        z=bound(read(R,1.,1.,m))
        assert abs(z-.5)<1e-9
        tests.append(dict(test="extreme",number=n,eff=1.,grid=m,estimate=z,limit=.5))

R=.5*(pair(2,0,1,1)+pair(2,1,2,-1))
gap=np.triu(abs(R),1).sum()
err=abs(read(R,1.,1.,128)-read(np.diag(R.diagonal()),1.,1.,128)).max()
assert err<1.e-12 and abs(gap-.5)<1.e-12
tests.append(dict(test="cancellation",number=2,eff=1.,grid=128,estimate=err,limit=1.e-12))
save("weights-data",rows)
save("weights-tests",tests)
fig,(a,b)=figure("weights","Which photon total gives the strongest response?")
for k,col in [(2,blue),(4,orange),(7,green)]:
    data=[s for s in rows if s["order"]==k and s["number"]<=90]
    a.plot([s["number"] for s in data],[s["ratio"] for s in data],color=col,lw=1,label=f"Order {k}")
    a.plot(k*k,1.,"o",color=col,ms=5)
a.set_ylabel("Fraction of best response")
a.set_xlabel("Photons on each side")
a.legend(fontsize=8,loc="lower right")
k=np.arange(1,21)
b.plot(k,[weight(int(j))*j*j for j in k],"o-",ms=4,color=blue,label="Exact")
b.axhline(2/(np.pi*np.e),ls="--",color=orange,label="Large-order limit")
b.set_ylabel("Peak weight × order squared")
b.set_xticks([1,5,10,15,20])
b.set_xlabel("Order")
b.legend(fontsize=8)
finish(fig,"weights")
