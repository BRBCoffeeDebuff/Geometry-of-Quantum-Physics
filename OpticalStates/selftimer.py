"""Autonomous absorbing two-level clock. All times and frequencies use L=1."""
import numpy as np
from scipy.linalg import expm
from common import save


def sample(n,res,kind,gamma):
    beta={"missing":0,"reversed":-1}.get(kind,1)
    nu=.75*gamma if kind!="zero" else 0.
    a=.5 if kind=="hot" else 1/np.sqrt(n)
    c=np.sqrt(1-a*a)
    chi=np.array([c,a])
    u=2*np.pi*n
    K=n*res
    t=np.arange(K+1)/K
    waves=[]
    densities=[]
    err=cons=0.
    for s in (1,-1):
        D=np.array([[gamma,s*nu],[s*nu,gamma]])
        H=np.array([[0,-.5j*s*beta*nu],[.5j*s*beta*nu,u]])+nu/2*np.eye(2)
        assert min(np.linalg.eigvalsh(D))>=0 and min(np.linalg.eigvalsh(H))>=0
        M=D/2+1j*H
        z,V=np.linalg.eig(M)
        y=V@(np.linalg.solve(V,chi)[:,None]*np.exp(-np.outer(z,t)))
        for j in (1,K//3,K):
            err=max(err,np.max(abs(y[:,j]-expm(-M*t[j])@chi)))
        if beta==1:
            U=-np.expm1(-1j*u*t)/(1j*u)
            exact=np.exp(-(.5*gamma+.5j*nu)*t)*np.array([c-s*nu*a*U,a*np.exp(-1j*u*t)])
            err=max(err,np.max(abs(y-exact)))
        waves.append(y)
        g=np.sum(y.conj()*(D@y),axis=0).real
        densities.append(g)
        cons=max(cons,abs(np.trapezoid(g,t)+np.linalg.norm(y[:,-1])**2-1))
    miss=np.trapezoid(np.sum(abs(waves[0]-waves[1])**2,axis=0),t)/4
    g=densities[0]-densities[1]
    tv=np.trapezoid(abs(g),t)/4
    survived=np.array([np.linalg.norm(w[:,-1])**2 for w in waves])
    score=np.trapezoid(np.cos(u*t)*g,t)/2
    M0=nu/2+u*a*a+gamma/2
    # Test the launch-state estimate directly at every time.
    for y in waves:
        assert np.max(np.sum(abs(y-chi[:,None])**2,axis=0)-4.5*M0*t)<1.e-9
    assert err<1.e-9 and tv <= 3*(16*M0)**(1/3)*miss**(1/6)+1.e-9
    return dict(n=n,res=res,kind=kind,gamma=gamma,launch=M0,miss=miss,TV=tv,
                score=score,announced=1-np.mean(survived),balance=abs(np.diff(survived)[0]),
                scaled_miss=miss*u**2/a**2,scaled_TV=tv/(a*c),
                limit_miss=2*nu**2*(-np.expm1(-gamma))/gamma,
                limit_TV=2/np.pi*nu*(-np.expm1(-gamma))/gamma,
                error=err,completion=cons)


rows=[sample(n,r,k,g) for g in (.6,1.,1.8) for n in (4,8,16,32,64,128,256)
      for r in (32,128,512) for k in ("directed","missing","reversed","hot","zero")]
save("selftimer-data",rows)
print(len(rows),max(r["error"] for r in rows))
for res in (32,128,512):
    print(res,max(r["completion"] for r in rows if r["res"]==res))
print(next(r for r in rows if r["gamma"]==1 and r["n"]==16 and r["res"]==512
           and r["kind"]=="directed"))
# No Hamiltonian and a divergent initial hazard. Compare analytic crossing and quadrature.
early=[]
for k in (10,100,1000,10000,100000):
    for res in (128,512,2048):
        t=np.linspace(0,40,res*40+1)
        x,y=np.exp(-t),np.exp(-2*t)
        tv=np.trapezoid(abs(x-2*y),t)/4
        miss=np.trapezoid((np.sqrt(x)-np.sqrt(y))**2,t)/(4*k)
        val=(.5-np.exp(-k)+np.exp(-2*k))/4
        early.append(dict(rate=k,res=res,TV=val,TV_grid=tv,miss=miss,
                          scaled_limit=1/24,tail_bound=np.exp(-min(40,k))))
save("selftimer-early",early)
