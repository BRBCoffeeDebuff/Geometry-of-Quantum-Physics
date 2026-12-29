"""40B. One simultaneous displacement with two conserved probe momenta."""
from math import pi,sqrt,exp,log,e,lgamma
import numpy as np
from scipy.special import roots_legendre, hyp2f1,eval_genlaguerre
from scipy.linalg import eigh_tridiagonal
from scipy.stats import binom
from common import read,save


def case(d,a=.5):
    z=next(row for row in read("budgetline-data") if float(row["d"])==d and float(row["a"])==a)
    return tuple(float(z[k]) for k in ("rho","plus","minus","cost"))


def setup(label,z,q):
    # bra times ket is mass times a gamma radial law in radius squared
    if label=="gauss":
        return 1.5,.5/z**2,sqrt(pi)/2,2*z*z
    if label=="exact":
        return 1.5,.5,1.,3.
    if label=="annulus":
        return z,z*(1+q)/(1-q),1.,(1-q)/(1+q)
    raise ValueError(label)


def coefficients(label,z,q,m):
    n=1+np.arange(m)
    t=(1-q)/(1+q)
    if label=="ideal":
        return (n==1).astype(float)
    if label=="off":
        return np.zeros(m)
    if label=="circle":
        return sqrt(t)*exp(-t/2)*eval_genlaguerre(n-1,1,t)/np.sqrt(n)
    l,b,mass,_=setup(label,z,q)
    c=mass*exp(lgamma(l+.5)-lgamma(l)+l*log(b)-(l+.5)*log(b+.5))
    if b==.5 and l==1.5:
        return c*(n==1)
    return c*np.sqrt(n)*hyp2f1(1-n,l+.5,2,1/(b+.5))


def analytic(label,z,c,reverse=False):
    q,u,v,E=c
    t=(1-q)/(1+q)
    gain=1/t
    coef=coefficients(label,z,q,28)
    n=np.arange(1,29)
    j=n-1 if reverse else n
    vac=(1-q)*q**j
    up=(1-q)**2*j*q**np.maximum(0,j-1)
    low=(1-q)**2*(j+1)*q**j
    photon=u*up+v*low+(1-u-v)*vac
    d=vac@(coef**2)
    p=photon@(coef**2)
    if label in ("ideal","off"):
        amp=(1-q)**2 if label=="ideal" else 0
        power=0.
    elif label=="circle":
        power=t
        amp=sqrt(t)*exp(-.5)
    else:
        l,b,mass,power=setup(label,z,q)
        amp=mass*exp(lgamma(l+.5)-lgamma(l)+l*log(b)-(l+.5)*log(b+gain*.5))
    J=amp**2*(v*q if reverse else u)/(1-q)
    assert abs(J-(1-q)**3*(v*q if reverse else u)*(np.sqrt(n)*q**(n-1)@coef)**2)<2e-12
    assert J<=p+1.e-12 and max(abs(coef))<=1+1e-12
    if label=="exact":
        assert abs(coef[0]**2-1/(2*pi))<1.e-13
    if label=="gauss" and z==1:
        assert abs(coef[0]**2-.125)<1.e-13
    if label=="circle":
        assert abs(J-u/(e*(1+q)))<1.e-12
    return dict(mode="whole" if q==0 else "gate",q=q,kind=label,z=z,sign=-1 if reverse else 1,
        c1=coef[0]**2,c2=coef[1]**2,c3=coef[2]**2,dark=d,hit=p,joint=J,
        conditional=min(1.,J/p) if p else "",left=max(0,p-J),miss=1-p,
        extra_number=gain*power if label!="ideal" else "",
        line_energy=E*power/(1-q) if label!="ideal" else "",
        any_phase_bound=(sqrt(u)+sqrt(q*v))**2/(e*(1+q)) if label!="ideal" else "")


def direct(label,z,c,size,nodes,angles,reverse=False,exact_grid=False):
    # Discretize the actual skew generator, integrate its exponential over
    # radial pointer momenta, then Fourier select the angular pointer outcome.
    q,u,v,E=c
    h,b,mass,power=setup(label,z,q)
    x,w=roots_legendre(nodes)
    r=(np.arange(16)[:,None]+.5*(x+1)).ravel()
    weights=np.tile(w/2,16)*mass*2*np.exp((2*h-1)*np.log(r)+h*log(b)-lgamma(h)-b*r*r)
    vals,vec=eigh_tridiagonal(np.zeros(size),np.sqrt(np.arange(1,size)))
    moment=np.exp(-1j*np.outer(vals,r))@weights
    ph=(1j)**np.arange(size)
    V=ph[:,None]*vec
    D=((V*moment)@V.conj().T)[:16,:16]
    i=np.arange(16)
    indices=i[:,None]-i[None,:]+(-1 if reverse else 1)
    phase=np.exp(2j*pi*indices[:,:,None]*np.arange(angles)/angles).mean(axis=2)
    if exact_grid:
        # Exact average over roots of unity. Retain all aliases of this grid.
        phase=(indices % angles == 0).astype(float)
    K=D*phase
    # Independently apply K to a thermal purification, its two excitations
    # and an orthogonal one-photon spectator.
    B=np.zeros((16,16,2),complex)
    P=B.copy()
    B[i,i,0]=sqrt(1-q)*sqrt(q)**i
    l=i[:-1]
    P[l+1,l,0]=sqrt((1-q)*u)*np.sqrt(l+1)*B[l,l,0]
    P[l,l+1,0]=sqrt((1-q)*v)*np.sqrt(l+1)*B[l,l,0]
    P[i,i,1]=sqrt(1-u-v)*B[i,i,0]
    def apply(phi):
        return np.einsum('ij,jkl->ikl',K,phi)
    a=apply(B)
    y=apply(P)
    d=np.vdot(a,a).real
    p=np.vdot(y,y).real
    J=abs(np.vdot(B,y))**2
    coef=coefficients(label,z,q,15)
    ref=np.diag(coef,-1) if reverse else -np.diag(coef,1)
    return dict(dark=d,hit=p,joint=J,operator_error=abs(ref[:13,:13]-K[:13,:13]).max(),
            radial_error=abs(weights.sum()-mass),input_norm=abs(1-np.vdot(P,P).real))


def run():
    samples=[]
    grid=[]
    for d,c in [(1e-4,case(1e-4)),(1e-2,case(1e-2)),(0.,(0.,1.,0.,48*pi/35))]:
        for label,z in [("ideal",0),("off",0),("gauss",.2),("gauss",.5),("gauss",.8),("gauss",1.),
                ("exact",0),("annulus",4),("annulus",16),("annulus",64),("circle",0)]:
            for rev in [False,True] if label not in ("ideal","off","circle") else [False]:
                v=analytic(label,z,c,rev)
                samples.append(dict(budget=d,**v))
                if label in ("ideal","off","circle"):
                    continue
                for levels,num,nphi in [(24,8,8),(24,24,40),(48,24,40),(88,42,64)]:
                    r=direct(label,z,c,levels,num,nphi,rev)
                    diff=max(abs(r[k]-v[k]) for k in ["hit","dark","joint"])
                    rel=max([abs(r[k]/v[k]-1) for k in ["hit","dark","joint"] if v[k]>1.e-16]+[0.])
                    grid.append(dict(budget=d,kind=label,z=z,sign=v["sign"],levels=levels,
                       radial=num,angles=nphi,absdiff=diff,relative=rel,**r))
                assert max(diff,r["operator_error"],r["radial_error"])<1e-9 and rel<1.e-7,(v,grid[-1])
    save("drive-data",samples)
    save("drive-grid",grid)
    c=case(1.e-4)
    save("drive-levels",[dict(kind=kind,z=z,n=j+1,probability=y*y) for kind,z in
                        [("gauss",.5),("gauss",1.),("exact",0),("annulus",16),("circle",0)]
                        for j,y in enumerate(coefficients(kind,z,c[0],12))])
    save("drive-curve",[analytic("annulus",l,c) for l in range(2,101)])
    a=analytic("exact",0,c)
    b=analytic("annulus",16,c)
    n=2500
    bias=.002
    cut=int(n*(a["hit"]+b["hit"])/2)
    save("drive-test",[dict(n=n,bias=bias,cut=cut,low=a["hit"],high=b["hit"],
        above=binom.sf(cut,n,a["hit"]+bias),below=binom.cdf(cut,n,b["hit"]-bias))])


if __name__=="__main__":
    run()
