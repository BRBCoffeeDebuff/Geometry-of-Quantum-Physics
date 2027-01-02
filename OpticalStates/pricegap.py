"""A full-port constraint and constructive upper prices via real probes."""
import numpy as np
from scipy.optimize import linprog
from scipy.linalg import helmert
from common import save
from pricegap_exact import proof


def candidate(m,r,j):
    # Repeated from scratch when checking the optimized instrument.
    v = np.full(m,np.sqrt(j/(m*(m-j))))
    v[:j] = -np.sqrt((m-j)/(m*j))
    return np.sqrt((1-r)/m)+np.sqrt(r)*v


def direct(v):
    m = len(v)
    x = v*v
    r = np.sum((helmert(m)@v)**2)
    w = sum(x[j]*np.sum((helmert(m-1)@np.delete(v,j))**2) for j in range(m))
    return np.array([r,w,x@x-1/m])


def pool(m,n,D):
    T,k = (m-1)/m,(m-2)/(m-1)
    r = np.unique(np.r_[np.linspace(0,1,n+1),D])
    out = []
    for j in range(1,1+m//2):
        a = (m-2*j)/np.sqrt(m*j*(m-j))
        h = r*a
        u = h-2*np.sqrt(r*(1-r)/m)
        out.append(np.column_stack([r,k*r-u*h/T,u*u,np.full(len(r),j)]))
        for i in (0,len(r)//2,-1):
            assert max(abs(direct(candidate(m,r[i],j))-out[-1][i,:3]))<1.e-10
    # A hidden report can be a mixed state with uniform diagonal.
    out.append(np.array([[1.,k,0.,0.]]))
    return np.vstack(out)


def solve(m,c,t,n,devices):
    T,k = (m-1)/m,(m-2)/(m-1)
    D = T*(1-c)
    W = D*k*(1-t)
    a,b = np.sqrt((1+(m-1)*t)/m),np.sqrt((1-t)/m)
    old = D*(a-b)**2
    optR = T*(a+b)**2
    f = D*(1-D)/m
    new = (np.sqrt(f+T*(k*D-W))-np.sqrt(f))**2
    if D>optR+1.e-8 and t>0:
        assert new>old+1.e-12
    # Add the exact candidate of 59I. The optimizer must still normalize.
    P = np.vstack([pool(m,n,D),[optR,k*optR*(1-t),T*t*t,1.]])
    r,w,q,j = P.T
    res = linprog(q,A_ub=w[None,:],b_ub=[W],A_eq=np.stack([r,np.ones_like(r)]),
                  b_eq=[D,1],method="highs",options={"primal_feasibility_tolerance":1.e-10,
                                                    "dual_feasibility_tolerance":1.e-10})
    assert res.success
    mean = np.zeros(3)
    for i in np.flatnonzero(res.x>1.e-12):
        value = direct(candidate(m,r[i],int(j[i]))) if j[i] else np.array([1.,k,0.])
        if i==len(r)-1:
            value = direct(np.r_[-a,np.full(m-1,b)])
        mean += res.x[i]*value
        if n==4096:
            devices.append(dict(m=m,C=c,t=t,R=r[i],minority=j[i],signed_row=int(i==len(r)-1),weight=res.x[i],
                                W=value[1],Q=value[2]))
    err = max(abs(mean[0]-D),mean[1]-W,abs(mean[2]-res.fun),abs(sum(res.x)-1))
    assert err<1.e-9 and res.fun>max(new,old)-1.e-9,(m,c,t,n,err,res.fun,new,old)
    if D<=optR+1.e-12:
        assert abs(res.fun-old)<1.e-9
    return dict(m=m,C=c,D=D,t=t,W=W,n=n,old=old,additional=new,lower=max(new,old),
                upper=res.fun,width=res.fun-max(new,old),err=err)


proof()
rows, probes = [],[]
for m in (3,5,8,12):
    for c in (0.,.3):
        for t in np.arange(0,21)/20:
            old = 1.
            for n in (64,512,4096):
                r = solve(m,c,t,n,probes)
                assert r["upper"]<=old+1.e-9
                old = r["upper"]
                rows.append(r)
        # Check all positive equality-block predictions.
        D = (1-c)*(m-1)/m
        for j in range(1,1+m//2):
            a = (m-2*j)/np.sqrt(m*j*(m-j))
            u = D*a-2*np.sqrt(D*(1-D)/m)
            if u>1.e-8:
                R,W,Q = direct(candidate(m,D,j))
                g = D*(1-D)/m
                assert abs((np.sqrt(g+(m-1)/m*((m-2)*D/(m-1)-W))-np.sqrt(g))**2-Q)<1.e-10
save("pricegap-data",rows)
save("pricegap-probes",probes)
print(len(rows),len(probes),max(r["err"] for r in rows))
print([r for r in rows if r["m"]==8 and r["C"]==0 and r["t"]==.2 and r["n"]==4096])
for m in [5,8,12]:
    print(m,max(r["width"] for r in rows if r["n"]==4096 and r["m"]==m))
