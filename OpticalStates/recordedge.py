"""Boundary action for an unbiased bin record of a monitored share."""
import numpy as np
from common import save


def B(x):
    a=np.abs(np.asarray(x,dtype=float))
    return a*a*(.5*np.log(np.where(a>0,a,1))-.75)


def unit(n):
    # A translated change of one, followed by a slow reset outside the record.
    times=np.array([0,.5,1,n,2*n])
    jumps=np.array([3.,-4.,1.,-1./n,1./n])
    return jumps@B(times[:,None]-times)@jumps/np.pi


def curve(n,lam):
    # Conditional variance by a fair random walk
    c=np.sqrt(-np.expm1(-2*lam/n))
    u=np.arctanh(c)
    v=np.zeros(n)
    prob=np.array([1.])
    for t in range(n):
        e=np.exp(-u*abs(np.arange(-t,t+1,2)))
        v[t]=(1-np.exp(-lam*t/n)*(prob@(2*e/(1+e*e))))/4
        prob=np.convolve(prob,[.5,.5])
    assert np.min(np.diff(v))>=-1.e-12
    return v


def scores(v,eps):
    n=len(v)
    r=np.arange(1,n)
    prefix=np.r_[0,np.cumsum(v)]
    terms=(prefix[n]-prefix[r]-prefix[n-r])/((r+1)**2*np.pi)
    L=np.cumsum(terms[::-1])[::-1]
    robust=np.maximum(np.sqrt(L)-np.sqrt(2*n*eps/(np.pi*r)),0.)**2
    return L[0],robust.max()


def exact(n,lam):
    # Enumerate all prefixes. Use the log kernel averaged over pairs
    # of half-bin cells of the actual derivative, without increment orthogonality.
    c=np.sqrt(-np.expm1(-2*lam/n))
    x=np.arange(6*n)*.5
    d=x[:,None]-x
    G=-(B(d+.5)+B(d-.5)-2*B(d))/np.pi
    cost=lb=total=0.
    for code in range(2**(n-1)):
        w=np.array([.5,.5])
        p=[.5]
        for j in range(n-1):
            s=2*((code>>j)&1)-1
            w*=np.array([1-c*s,1+c*s])/2
            p.append(w[1]/w.sum())
        u=np.zeros(len(x))
        for j,h in enumerate(np.diff(p),1):
            u[2*j:2*j+2]+=h*np.array([3.,-1.])
            u[2*(j+n):2*(j+2*n)]-=h/n
        primitive=np.r_[0.,np.cumsum(.5*u)]
        bins=.25*(primitive[:2*n:2]+2*primitive[1:2*n:2]+primitive[2:2*n+1:2])
        assert abs(primitive[-1])<1.e-12 and max(abs(bins-(np.array(p)-.5)))<1.e-12
        i,j=np.triu_indices(n,k=1)
        lb+=w.sum()*np.sum(((bins[i]-bins[j])/(j-i+1))**2)/np.pi
        cost+=w.sum()*u@G@u
        total+=w.sum()
    assert abs(total-1)<1.e-12
    return cost,lb


rows=[]
for lam in [.25,1.,2.]:
    for j in range(1,14):
        n=2**j
        v=curve(n,lam)
        floor,robust=scores(v,.001)
        upper=v[-1]*unit(n)
        assert 0<=robust<=floor+1.e-12 and floor<=upper
        if n<=8:
            cost,L=exact(n,lam)
            err=max(abs(cost-upper),abs(L-floor))
            assert err<1.e-8
        else:
            err=""
        rows.append(dict(lam=lam,bins=n,terminal_variance=v[-1],lower=floor,upper=upper,
                         error001=robust,leading=v[-1]*np.log(n)/np.pi,
                         energy_floor=n*v[-1],energy_upper=(5*n+1)*v[-1],direct_error=err))
save("recordedge-data",rows)
# Point constraints only. Verify the shrinking cost of a trial extension.
for h in [.1,1.,2.]:
    bound=np.pi*h*h/np.array([2.,4.,8.,16.])
    assert np.allclose(bound[1:],bound[:-1]/2)
print(max(r["direct_error"] for r in rows if r["direct_error"]!=""))
for r in rows:
    if r["lam"]==1 and r["bins"] in (64,8192):
        print(r)
