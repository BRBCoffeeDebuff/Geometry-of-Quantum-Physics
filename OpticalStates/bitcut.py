"""50D. A fixed binary early measurement has a deficient setting."""
from math import pi,sqrt
from itertools import product
from scipy.optimize import differential_evolution,linprog
import numpy as np
from sixrays import effective,vectors
from allcuts import analytic
from common import save


def capacity(E):
    a=E[:,0]
    x,y=abs(E[:,1]),abs(E[:,2])
    h=a-y
    mask=x>h
    h[mask]=(a[mask]**2-x[mask]**2-y[mask]**2)/(2*(a[mask]-x[mask]))
    return np.maximum(0,h)


def decoder(E):
    h=capacity(E)
    k=np.clip(E[:,1],-h,h)
    sub=np.stack([h,k,np.zeros_like(k)],axis=1)
    low=min(E[:,0]-h-np.hypot(E[:,1]-k,E[:,2]))
    assert low>=-1.e-10 and abs(sum(k))<1.e-10
    return sum(h),low


def lp(E,m):
    # x,y projections on m sides. Inscribed and circumscribed tests.
    def calc(scale):
        v=vectors(np.arange(m)*2*pi/m)*scale
        pts=np.column_stack([np.ones(m),v])
        M=np.column_stack([np.ones(m),v[:,0]])
        A=np.kron(np.eye(8),M)
        b=(E[:,:3]@pts.T).ravel()
        eq=np.tile([0.,1.],8)[None,:]
        block=np.vstack([A,np.kron(np.eye(8),[[-1.,1.],[-1.,-1.]])])
        ans=linprog(-np.tile([1.,0.],8),A_ub=block,b_ub=np.r_[b,np.zeros(16)],A_eq=eq,b_eq=[0.],
                    bounds=[(0,None),(None,None)]*8,method="highs")
        return -ans.fun if ans.success else np.nan
    return calc(1/np.cos(pi/m)),calc(1.)


def main():
    X=np.array([0.,0.,pi/2])
    rng=np.random.default_rng(5004)
    rows=[]
    for i,t in enumerate([X,np.zeros(3),*[X+a for a in np.linspace(0,pi/2,91)],*rng.uniform(-pi,pi,(96,3))]):
        E=effective(t)
        p,low=decoder(E)
        err=abs(E-analytic(t)).max()
        assert err<1.e-10
        rows.append(dict(case=i,a=t[0],b=t[1],c=t[2],capacity=p,low=low,error=err))
    assert abs(rows[0]["capacity"]-15/256)<1.e-10
    save("bitcut-data",rows)
    ans=differential_evolution(lambda x:sum(capacity(analytic(x))),[(0,pi)]*3,seed=5004,tol=1.e-12)
    samples=[]
    for i,t in enumerate([X,ans.x]):
        E=effective(t)
        for m in [64,128,256,512]:
            lo,hi=lp(E,m)
            p,_=decoder(E)
            assert lo-1.e-9<=p<=hi+1.e-9 and hi<1/16
            samples.append(dict(case=i,a=t[0],b=t[1],c=t[2],sides=m,lower=lo,capacity=p,upper=hi))
    save("bitcut-lp",samples)
    # A shared random axis is an additional stored variable.
    a=vectors(np.arange(3)*2*pi/3)
    hidden=np.mean([np.outer(u,u) for u in a],axis=0)
    assert abs(hidden-np.eye(2)/2).max()<1.e-10
    print(ans.fun,len(rows))


if __name__=="__main__":
    main()
