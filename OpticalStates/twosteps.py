"""Two finite action intervals and a separate continuous-meter construction."""
import numpy as np
from scipy.optimize import brentq, minimize_scalar
from common import save


def close(x,y):
    assert np.max(np.abs(np.asarray(x)-y))<1e-8,(x,y)


def angle(z):
    return 2/np.pi*np.arccos(np.clip(abs(z),0.,1.))


def kernel(z):
    if z>=1:
        return 1.
    return np.arccos(z)/np.sqrt(1-z*z)


def optimal(a,b):
    # r is the chance that the largest input leads.
    f=lambda r:angle(r)**2/a+angle(1-r)**2/b
    df=lambda r:kernel(1-r)/b-kernel(r)/a
    r=0. if df(0.)>=0 else 1. if df(1.)<=0 else brentq(df,0.,1.)
    alt=minimize_scalar(f,bounds=(0.,1.),method="bounded",options={"xatol":1e-13})
    close(f(r),min(f(0.),f(1.),alt.fun))
    return r,f(r)


def coherent(t,w):
    # Two sectors share a classical label. The square roots purify this mixture.
    return np.column_stack((np.sqrt(1-w)*np.cos(t[:,0]),np.sqrt(1-w)*np.sin(t[:,0]),
                            np.sqrt(w)*np.cos(t[:,1]),np.sqrt(w)*np.sin(t[:,1])))


def measure(Y):
    A,B=Y[:-1],Y[1:]
    # Real relative phase in these examples.
    p=(abs(A+B)**2).sum(axis=1)/4
    m=(abs(A-B)**2).sum(axis=1)/4
    close(p+m,1)
    z=p-m
    close(z,(A*B).sum(axis=1))
    return np.clip(z,-1,1)


def sample(case,x,r,n=1):
    x=np.asarray(x)
    a,b=np.diff(x)
    if a==0:
        assert r==1
    if b==0:
        assert r==0
    # Sector zero lights the smallest, sector one the largest. Only interpolate
    # where the input control changes. Coincident inputs share the same setting.
    z=np.unique(np.r_[np.linspace(x[0],x[1],n+1),np.linspace(x[1],x[2],n+1)])
    t=np.zeros((len(z),2))
    if a>0:
        t[:,0]=np.clip((x[1]-z)/a,0,1)*np.pi/2
    if b>0:
        t[:,1]=np.clip((z-x[1])/b,0,1)*np.pi/2
    ix=np.searchsorted(z,x)
    q=np.sin(t[ix])**2
    lit=np.zeros(3)
    for j,w in enumerate([1-r,r]):
        for i in range(3):
            lit[i]+=w*q[i,j]*np.prod(np.delete(1-q[:,j],i))
    close(lit,[1-r,0,r])
    Y=coherent(t,r)
    V=measure(Y[ix])
    close(V,[r,1-r])
    dist=angle(V)
    K=sum(u*u/d for u,d in zip(dist,[a,b]) if d>0)
    Kgrid=np.sum(angle(measure(Y))**2/np.diff(z))
    exact=((1-r)/a if a>0 else 0)+(r/b if b>0 else 0)
    assert K+1e-8>=1/(a+b) and K-1e-8<=Kgrid<=exact+1e-8
    lo=max(0.,1./K)
    guarantee=lo*np.cos(np.pi/2*min(1.,np.sqrt(max(0.,K*(1-lo)))))
    assert lit@x>=guarantee-1e-8
    blind=angle(Y[0]@Y[-1])**2/(a+b)
    return dict(case=case,steps=n,small=x[0],middle=x[1],large=x[2],largest_prob=r,
                left=V[0],right=V[1],length=dist.sum(),price=K,refined=Kgrid,
                continuous=exact,coarsened=blind,amount=lit@x,floor=guarantee)


def main():
    rows=[]
    for bfrac in np.linspace(.02,.98,97):
        # x_min=0, interval lengths in a prescribed ratio
        a=(1-bfrac)/(2-bfrac)
        b=bfrac/(2-bfrac)
        r,K=optimal(a,b)
        d=sample("best",[0,a,a+b],r)
        close(d["price"],K)
        rows.append(d)
    for v in [1.,.9,.75,.5,.2]:
        l=(1-v)/3
        rows.append(sample("tied",[l,l,l+v],1.))
    rows.append(sample("empty",[0,.5,.5],0.))
    for n in [1,2,4,8,16,32,64,128,256]:
        d=sample("mesh",[0,1/3,2/3],.5,n)
        close(d["price"],8./3)
        close(d["continuous"],3.)
        if n>1:
            assert prev<d["refined"]
        prev=d["refined"]
        rows.append(d)
    assert 0<3-prev<1e-5
    # Broken control: the middle amount alone lights. Endpoints coincide.
    X=np.array([0.,1/3,2/3])
    t=np.array([0.,np.pi/2,0.])
    Y=np.column_stack((np.cos(t),np.sin(t)))
    K=(angle(measure(Y))**2/np.diff(X)).sum()
    close(K,6.)
    close(angle(Y[0]@Y[-1]),0.)
    save("twosteps-data",rows)
    print(len(rows),d,"middle only",K)


if __name__=="__main__":
    main()
