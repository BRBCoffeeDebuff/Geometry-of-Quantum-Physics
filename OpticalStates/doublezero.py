"""45G. A two-output cancellation experiment with three shutter groups."""
import numpy as np
from math import sqrt
from itertools import product
from scipy.optimize import minimize_scalar
from scipy.stats import binom
from common import save


def device(r,dphi=0):
    # r = target left power. Saturate the passive bound in this family.
    x,y=sqrt(r),sqrt(max(0.,1-9*r))
    p=np.array([3*r+y*y,3*r,3*r])
    T=np.array([[x,-x,-x],[y,0.,0.]])/np.sqrt(p)
    G=np.eye(2)-T@T.T
    w,v=np.linalg.eigh(G)
    assert w[0]>-1e-10
    T=np.column_stack((T,v*np.sqrt(np.maximum(w,0))))
    assert np.max(abs(T@T.T-np.eye(2)))<1e-8
    masks=np.array(list(product((0,1),repeat=3)))
    cols=masks*np.sqrt(p)*np.exp(1j*np.array([0,dphi,0]))
    fields=cols@T[:,:3].T
    powers=abs(fields)**2
    assert max(powers.sum(axis=1)-abs(cols**2).sum(axis=1))<1e-8
    return masks,powers


def records(p,eta,dark,fraction):
    # Enumerate independent loss, single-input bosonic occupations and dark flags.
    out=np.zeros(4)
    for N,w in ((1,1-fraction),(2,fraction)):
        probs=[1-eta*sum(p),eta*p[0],eta*p[1]]
        for photons in product(range(3),repeat=N):
            for i,j in product((0,1),repeat=2):
                flags=(2*int(i or 1 in photons)+int(j or 2 in photons))
                out[flags]+=w*np.prod([probs[h] for h in photons])*dark**(i+j)*(1-dark)**(2-i-j)
    assert abs(sum(out)-1)<1e-10 and min(out)>-1e-10
    return out


def experiment():
    rows=[]
    checks=[]
    for phase in (0.,.03,.1):
        masks,power=device(1/18,phase)
        for eta,dark in ((1.,0.),(.8,.002)):
            for f in (0.,.1,1.):
                bits=np.array([records(p,eta,dark,f) for p in power])
                for m,p,h in zip(masks,power,bits):
                    rows.append(dict(offset=phase,eta=eta,d=dark,two=f,
                        mask="".join(map(str,m)),left=p[0],right=p[1],
                        none=h[0],right_only=h[1],left_only=h[2],both=h[3]))
                c=bits[:,3]
                I=(-1.)**(3-masks.sum(axis=1))@c
                if eta==1 and phase==0:
                    assert abs(c[4]-f/18)<1e-8 and abs(I-f/9)<1e-8
                if f==0:
                    assert abs(I)<1e-8
                checks.append(dict(offset=phase,eta=eta,d=dark,two=f,I3=I,
                     target=c[4],all_on=c[7],positive_bound=abs(I)+c[0]+c[3]+c[5]+c[6]))
    save("doublezero-masks",rows)
    save("doublezero-check",checks)
    p,q=[r["target"] for r in checks if r["offset"]==0 and r["eta"]==.8 and r["two"]<1]
    cut=(p+q)/2
    rows=[]
    for n in (3000,5000,8000,10000,15000,25000):
        lower=int(n*cut)
        rows.append(dict(n=n,p=p,q=q,cut=cut,count=lower+1,
                   false=binom.sf(lower,n,p+.0002),miss=binom.cdf(lower,n,q-.0002)))
    save("doublezero-test",rows)


def optimum():
    data=[]
    for r in np.linspace(0,1/9,451):
        data.append(dict(left=r,right=1-9*r,both=2*r*(1-9*r)))
    save("doublezero-data",data)
    rows=[]
    for y in (.1,.25,.5,1.,2.,3.,4.,8.,12.):
        # For nominal target (1,y), optimize input weight in X numerically.
        def capacity(p):
            H=np.array([[1/sqrt(p),-sqrt(2/(1-p)),-sqrt(2/(1-p))],[y/sqrt(p),0.,0.]])
            return 1/np.linalg.norm(H,ord=2)**2
        fit=minimize_scalar(lambda s:-capacity(s),bounds=(1e-7,1-1e-7),method="bounded",
                            options=dict(xatol=1e-13))
        assert fit.success and abs(-fit.fun-1/(9+y*y))<1e-8
        rows.append(dict(ratio=y,input=fit.x,rmax=-fit.fun,prediction=1/(9+y*y)))
    save("doublezero-opt",rows)


def alternatives():
    rows=[]
    masks,power=device(1/18)
    signs=(-1.)**(3-masks.sum(axis=1))
    for tag in ("exclusive","independent","nested"):
        a,b=power.T
        both={"exclusive":0*a,"independent":a*b,"nested":np.minimum(a,b)}[tag]
        for m,l,r,c in zip(masks,a,b,both):
            rows.append(dict(case=tag,mask="".join(map(str,m)),left=l,right=r,
                       neither=1-l-r+c,both=c,third=signs@both))
    save("doublezero-other",rows)


if __name__=="__main__":
    experiment()
    optimum()
    alternatives()
