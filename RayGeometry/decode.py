"""Compare fixed, finite-space and full coherent recovery of an unknown state."""
from math import sqrt,log,exp,ceil
import numpy as np
from scipy.linalg import expm,svdvals
from scipy.optimize import linprog
from common import save


def storage(M):
    # Independent one-excitation exchange with M initially empty sites.
    A=np.zeros((M+1,M+1))
    A[0,1:]=A[1:,0]=1/sqrt(M)
    v=expm(-.5j*np.pi*A)[:,0]
    assert abs(v[0])<1e-12
    return 1j*v[1:]


def records(z):
    # Markers for distinct sites occupy orthogonal subspaces.
    m=len(z)
    V=np.zeros((2,m,2*m),complex)
    V[0,:,:m]=np.eye(m)
    V[1,:,:m]=np.diag(z)
    V[1,:,m:]=np.diag(np.sqrt(np.maximum(0.,1-abs(z)**2)))
    return V


def conduct(x,V,R,d):
    # The two alternatives have orthogonal spectator states.
    # Actual unitaries exchange occupied sites with clean output slots.
    m=len(x[0])
    success=[]
    prob=[]
    for j in range(2):
        a=R[j]
        assert a.shape==(d,m)
        assert np.linalg.norm(a@a.conj().T-np.eye(d))<1e-10
        U=np.block([[np.eye(m)-a.conj().T@a,a.conj().T],[a,np.zeros((d,d))]])
        assert np.linalg.norm(U.conj().T@U-np.eye(m+d))<1e-10
        total=U[:,:m]@(x[j,:,None]*V[j])
        assert abs(np.linalg.norm(total)**2-1)<1e-10
        s=total[m:]
        success.append(s)
        prob.append(np.linalg.norm(s)**2)
    z0,z1=success
    return dict(transfer=(prob[0]+prob[1])/2,low=prob[0],high=prob[1],
                match=np.linalg.norm(z0+z1)**2/4,opposite=np.linalg.norm(z0-z1)**2/4)


def finite(M,z,weights,d):
    z=np.array(z,complex)
    V=records(z)
    x=np.tile(np.sqrt(weights),(2,1)).astype(complex)
    rank=weights*(1+abs(z))/2
    pick=np.argsort(-rank,kind="stable")[:d]
    a=np.eye(M)[pick]
    b=a*np.exp(-1j*np.angle(z))[None,:]
    out=conduct(x,V,[a,b],d)
    raw=conduct(x,V,[a,a],d)
    # Relax to independent occupied fractions and optimize by linear programming.
    lp=linprog(-rank,A_ub=np.ones((1,M)),b_ub=[d],bounds=(0.,1.),method="highs")
    assert lp.success and abs(out["match"]+lp.fun)<1e-9
    return dict(d=d,bound=-lp.fun,uncorrected=raw["match"],**out)


def general():
    # Test the matrix upper limit with different modes and nonorthogonal marks.
    seed=340231
    rng=np.random.default_rng(seed)
    rows=[]
    for j in range(30):
        m=8
        X=rng.normal(size=(2,m,6))+1j*rng.normal(size=(2,m,6))
        X/=np.linalg.norm(X,axis=(1,2))[:,None,None]
        x=np.linalg.norm(X,axis=2)
        V=X/x[:,:,None]
        C=X[0]@X[1].conj().T
        for d in (1,2,4,8):
            top=[sum(svdvals(y)[:d]**2) for y in X]
            bound=(sum(top)+2*sum(svdvals(C)[:d]))/4
            u,_,vh=np.linalg.svd(C)
            out=conduct(x,V,[u.conj().T[:d],vh[:d]],d)
            assert out["match"]<=bound+1e-10
            if d==m:
                assert abs(out["match"]-bound)<1e-10
            rows.append(dict(seed=seed,j=j,d=d,bound=bound,achieved=out["match"]))
    save("decode-random",rows)


def main():
    m=8
    weights=abs(storage(m))**2
    rows=[]
    cases={"site":np.ones(m),"color":np.zeros(m),"half":np.full(m,.5),
           "phase":np.exp(2j*np.pi*np.arange(m)/m),
           "mixed":np.array([1,.9,.5,.2,0.,.3,.7,.1])}
    for name,z in cases.items():
        for d in range(1,m+1):
            p=finite(m,z,weights,d)
            rows.append(dict(kind=name,**p))
    save("decode-data",rows)
    biased=np.array([.65]+[.35/7]*7)
    save("decode-bias",[dict(kind=k,**finite(m,z,biased,d))
              for k,z in cases.items() for d in (1,4,8)])
    # Different spatial profiles for the two tones.
    tests=[]
    for name,p,q in (("equal",weights,weights),("unequal",weights,biased),
                     ("disjoint",np.r_[np.ones(4)/4,np.zeros(4)],np.r_[np.zeros(4),np.ones(4)/4])):
        V=records(np.ones(m))
        for d in (1,4,8):
            a=np.eye(m)[np.lexsort((-np.arange(m),-np.round(p,12)))[:d]]
            b=np.eye(m)[np.lexsort((-np.arange(m),-np.round(q,12)))[:d]]
            mismatched=conduct(np.sqrt(np.array([p,q])),V,[a,b],d)
            # Use the same site order in both arms, even at numerical near ties.
            order=np.argsort(-(np.sqrt(p)+np.sqrt(q)),kind="stable")[:d]
            R=np.eye(m)[order]
            out=conduct(np.sqrt(np.array([p,q])),V,[R,R],d)
            exact=(1+np.sum(np.sqrt(p*q)))/2
            if d==8:
                assert abs(exact-out["match"])<1e-10
            tests.append(dict(kind=name,d=d,full_optimum=exact,separate_sort=mismatched["match"],**out))
    save("decode-spatial",tests)
    # An empty input has an orthogonal blank record and one output flag.
    vac=[]
    for d in range(1,9):
        z0=np.zeros((d,9)); z0[0,-1]=1
        z1=np.eye(d,9)/sqrt(8)
        f=np.linalg.norm(z0+z1)**2/4
        assert abs(f-(1+d/8)/4)<1e-12
        vac.append(dict(d=d,match=f,transferred=d/8))
    save("decode-vacuum",vac)
    margin=.25-.01
    n=ceil(log(100)/(2*margin**2))
    save("decode-test",[dict(site=1.,color=.5,bias=.01,cut=.75,n=n,
                            risk=exp(-2*n*margin**2),entropy_bits=3.,work_over_kT=log(8))])
    general()


if __name__=="__main__":
    main()
