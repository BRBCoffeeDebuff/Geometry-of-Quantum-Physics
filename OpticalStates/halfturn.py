"""51Y. Half-turn covariance and two competing chords."""
from math import sqrt,pi,acos,sin,cos
import numpy as np
from scipy.optimize import brentq,differential_evolution
from scipy.special import roots_legendre
from common import save


def mass(u):
    w=(2*u-1)*(1+u)
    return (1+sqrt(1+2*w/(1+w)))/4


def angular(u,a):
    return sqrt((1-u)/(1+u))-sqrt(max(0,1-.25/(a*a)))*(2*u-1)


def exact(a=None):
    u=brentq(lambda s:angular(s,mass(s) if a is None else a),.5,1.,xtol=1.e-14)
    if a is None:
        a=mass(u)
    return a,u,sqrt((1-a)*(1+u)*(a+sqrt((a*a-.25)*(1-u*u)))/2)


def vectors(a,p,q):
    x,y,z=sqrt((a+.5)/2),sqrt(1-a),sqrt((a-.5)/2)
    u=np.array([1.,np.exp(1j*p),np.exp(1j*q)])
    dif=(u[[0,0,1]]-u[[1,2,2]])/2
    W=np.column_stack([x*dif,z*dif.conj()])
    return x,y,z,W


def brute(A,seed):
    # Independent choice of two arbitrary endpoints and a rank-one
    # projective measurement of even parity, with no angle ansatz.
    def cost(v):
        a,p,q,r,h=v
        x,y,z,W=vectors(a,p,q)
        e=np.array([cos(r),sin(r)*np.exp(1j*h)])
        f=np.array([-sin(r)*np.exp(-1j*h),cos(r)])
        return -y*sqrt(abs(np.vdot(e,W[0]))**2+abs(np.vdot(f,W[1]))**2)
    bounds=[(.5,1) if A is None else (A,A),(0,2*pi),(0,2*pi),(0,pi/2),(0,2*pi)]
    b=differential_evolution(cost,bounds,rng=np.random.default_rng(seed),popsize=12,
                             tol=1.e-11,maxiter=500,polish=True)
    return -b.fun


def all_edges(A,seed):
    # Optimize the unconstrained triangle and all three odd weights.
    # Use the matrix singular values directly, without the scalar reduction.
    def cost(v):
        a,p,q,b,h=v
        x,y,z,W=vectors(a,p,q)
        weights=np.array([b,(1-b)*h,(1-b)*(1-h)])
        return -y*sum(np.linalg.svd(np.sqrt(weights[:,None])*W,compute_uv=False))
    bounds=[(.5,1.) if A is None else (A,A),(0,2*pi),(0,2*pi),(0,1),(0,1)]
    res=differential_evolution(cost,bounds,rng=np.random.default_rng(seed),
                                 popsize=15,tol=1.e-11,maxiter=600,polish=True)
    return -res.fun


def regular(a):
    return sqrt(.75*(1-a)*(a+sqrt(a*a-.25)))


def build(A):
    a,u,gain=exact(A)
    phi=acos(-u)
    x,y,z,W=vectors(a,phi,-phi)
    S=np.einsum("ij,ik->ijk",W,W.conj())
    v,U=np.linalg.eigh(S[0]-S[1])
    E=(U*(v>0))@U.conj().T
    D=S[1]+(U*np.maximum(0,v))@U.conj().T
    assert np.linalg.eigvalsh(D-S).min()>-1.e-9
    F=np.trace(D).real
    assert abs(gain-y*sqrt(F))<1.e-10
    M=np.zeros((3,3,3),complex)
    flip=np.diag([1,1,-1])
    for j,P in enumerate([E,np.eye(2)-E]):
        cross=P@W[j]/sqrt(F)
        b=(W[j].conj()@cross).real/sqrt(F)
        plus=np.block([[P,cross[:,None]],[cross[None,:].conj(),np.array([[b]])]])/2
        minus=flip@plus@flip
        assert np.linalg.eigvalsh(plus).min()>-1.e-10
        M[0]+=plus
        M[j+1]+=minus
    assert abs(M.sum(axis=0)-np.eye(3)).max()<1.e-10
    h=y*(x*M[:,0,2]+z*M[:,2,1])
    assert abs(sum(abs(h))-gain)<1.e-9
    centers=-np.angle(h)
    edges=np.sort(np.r_[0.,2*pi,(centers+pi/2)%(2*pi),(centers-pi/2)%(2*pi)])
    checks=[]
    for n in [4,8,16,32]:
        w,r=roots_legendre(n)
        theta=((edges[1:,None]+edges[:-1,None]+np.diff(edges)[:,None]*w)/2).ravel()
        psi=np.exp(1j*np.outer(theta,[0,2,1]))*np.array([x,z,y])
        probs=np.einsum("ij,kjl,il->ik",psi.conj(),M,psi).real
        risk=np.sum(probs*(np.cos(theta[:,None]-centers)<0),axis=1)
        measured=np.diff(edges)@risk.reshape(-1,n)@r/(4*pi)
        checks.append(dict(even=a,n=n,error=measured,diff=measured-(.5-2*gain/pi)))
    assert abs(checks[-1]["diff"])<1.e-8
    return dict(even=a,x=x,y=y,z=z,u=u,angle=phi,gain=gain,error=.5-2*gain/pi),checks


def main():
    results=[]
    tests=[]
    for A in [None,.625,.5]:
        out,grid=build(A)
        if A!=.5:
            for seed in [232,349]:
                value=brute(A,seed)
                assert abs(value-out["gain"])<1.e-8
                out["search"+str(seed)]=value
        results.append(out)
        tests+=grid
    save("halfturn-data",results)
    save("halfturn-grid",tests)
    complete=[]
    for A in [None,.625,.95]:
        best=max(exact(A)[2],regular(.625 if A is None else A))
        for seed in [401,733]:
            check=all_edges(A,seed)
            complete.append(dict(mass=A,seed=seed,analytic=best,full_search=check,
                      pair=exact(A)[2],regular=regular(.625 if A is None else A)))
            assert abs(check-best)<1.e-8,(A,seed,check,best)
    save("halfturn-all",complete)
    scan=[]
    for a in np.linspace(.5,.97,151):
        _,u,G=exact(a)
        scan.append(dict(even=a,u=u,half=.5-2*max(G,regular(a))/pi,pair=.5-2*G/pi,
            regular=.5-2*regular(a)/pi,
            direct=.5-2*sqrt(1-a)*(sqrt((a+.5)/2)+sqrt((a-.5)/2))/pi,
            square=.5-2*sqrt(1-a)*(sqrt((a+.5)/2)+sqrt((a-.5)/2))*(2+sqrt(2))/(4*pi)))
    save("halfturn-curve",scan)
    print(results)


if __name__=="__main__":
    main()
