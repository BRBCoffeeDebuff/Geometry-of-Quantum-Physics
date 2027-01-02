"""Exact moments of a weak monitored pair and the diffusion comparison."""
import numpy as np
from scipy.special import roots_hermitenorm, roots_legendre
from common import save


def sech(x):
    a=np.exp(-abs(x))
    return 2*a/(1+a*a)


def limit(lam,order):
    x,w=roots_hermitenorm(order)
    t,b=roots_legendre(128)
    t=(1+t)/2
    return np.sqrt(lam/2)*np.dot(b*np.exp(-lam*t),sech(np.sqrt(2*lam*t[:,None])*x)@w)/(
        2*np.sqrt(2*np.pi))


def direct(lam,n):
    # Probability of each number of plus signs at each endpoint.
    c=np.sqrt(-np.expm1(-2*lam/n))
    a,b=(1-c)/2,(1+c)/2
    L=R=np.array([.5])
    cost=contrast=0.
    for t in range(n):
        up=a*L+b*R
        down=b*L+a*R
        z=R/(L+R)
        cost+=abs(b*R-z*up).sum()+abs(a*R-z*down).sum()
        contrast+=(2*np.sqrt(L*R)).sum()
        L=np.convolve(L,[b,a])
        R=np.convolve(R,[a,b])
    return cost,contrast/n


def fair(lam,n):
    c=np.sqrt(-np.expm1(-2*lam/n))
    gamma=np.exp(-lam/n)
    gain=np.arctanh(c)
    prob=np.array([1.])
    variation=0.
    for t in range(n):
        signs=np.arange(-t,t+1,2)
        variation+=gamma**t*np.dot(prob,sech(gain*signs))
        prob=np.convolve(prob,[.5,.5])
    # Joint masses at the end from the unresolved/settled rule. With no
    # settlement all signs were fair. If settled, the action is 0 or 1.
    signs=np.arange(-n,n+1,2)
    neutral=(1-c)**n*prob
    z=.5*(1+np.tanh(signs*gain))
    # Avoid overflowing cosh for extreme but negligible tails.
    mix=prob*np.exp(-lam+np.logaddexp(signs*gain,-signs*gain)-np.log(2))
    if n<=128:
        end=(neutral*abs(z-.5)+(mix*(1-z)-.5*neutral)*z+
             (mix*z-.5*neutral)*(1-z)).sum()
        restored=np.dot(mix,sech(signs*gain))
        assert abs(restored-np.exp(-lam))<1.e-10
    else:
        end=""
    avg=-np.expm1(-lam)/(-n*np.expm1(-lam/n))
    lower=n*c*avg**2/2
    return dict(steps=n,attenuation=lam,strength=c,correlation=c*c,mean_contrast=avg,
                move_floor=lower,posterior=c*variation/2,jump=.5*(1-(1-c)**n),
                restore_extra=end,final_fringe=gamma**n)


rows=[]
for lam in (.25,1.,2.):
    L=limit(lam,1024)
    assert abs(L-limit(lam,2048))<1.e-8
    for j in range(13):
        n=2**j
        r=fair(lam,n)
        if n<=128:
            cost,V=direct(lam,n)
            err=max(abs(cost-r["posterior"]),abs(V-r["mean_contrast"]))
            assert err<1.e-8
        else:
            err=""
        assert r["posterior"]+1.e-10>=r["move_floor"]
        r.update(check_error=err,scaled=r["posterior"]/np.sqrt(n),limit=L)
        rows.append(r)
save("weakcurrent-data",rows)
print(max(r["check_error"] for r in rows if r["check_error"]!=""))
for r in rows:
    if r["steps"]==4096 or (r["steps"]==64 and r["attenuation"]==1):
        print(r["steps"],r["attenuation"],r["mean_contrast"],r["move_floor"],
              r["posterior"],r["scaled"],r["limit"],r["restore_extra"])
