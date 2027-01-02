"""52A. Measure all six phase labels in each conserved block."""
from math import pi,sqrt,cos
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import brentq
from common import save

weights=np.array([3.,sqrt(6),1.])/4
angles=np.arange(6)*pi/3
centers=np.arange(3)*2*pi/3
pairs=[(i,j) for i in range(3) for j in range(3) if i!=j]
arrows=np.angle([np.exp(1j*centers[i])-np.exp(1j*centers[j]) for i,j in pairs])
goal=sqrt(3)/2


def direct(sigma,levels):
    # The reference basis can have gaps or repeated energies.
    ix=np.arange(3)
    wrong=(np.cos(angles[:,None]-centers)<0).astype(float)
    amp=weights*np.exp(1j*np.outer(angles,ix))
    W=amp[:,:,None]*amp[:,None,:].conj()
    risk=np.zeros(2)
    norm=np.zeros((2,6))
    for total in np.unique(np.add.outer(ix,levels)):
        a,l=np.where(np.add.outer(ix,levels)==total)
        env=np.zeros((len(a),len(a)),complex)
        old=None
        used=0
        for i in np.unique(a):
            rows=np.where(a==i)[0]
            V=np.zeros((len(a),len(rows)),complex)
            if old is not None and a[old[0]]+1==i:
                B=sigma[np.ix_(l[rows],l[old])]
                left,_,right=np.linalg.svd(B,full_matrices=False)
                V=env[:,old]@(left@right).conj().T
            val,U=np.linalg.eigh(np.eye(len(rows))-V.conj().T@V)
            assert min(val)>-1.e-10
            V[used:used+len(rows)]=np.diag(np.sqrt(np.maximum(val,0.)))@U.conj().T
            env[:,rows]=V
            old=rows
            used+=len(rows)
        block=W[:,a,:][:,:,a]*sigma[np.ix_(l,l)]
        for p,phi in enumerate([centers,arrows]):
            effects=(env.conj().T@env)*np.exp(1j*phi[:,None,None]*(a[:,None]-a))/len(phi)
            assert np.linalg.eigvalsh(effects).min()>-1.e-9
            assert abs(effects.sum(axis=0)-np.eye(len(a))).max()<1.e-9
            prob=np.einsum("bij,cji->bc",block,effects).real
            norm[p]+=prob.sum(axis=1)
            loss=wrong if p==0 else np.stack([(wrong[:,i]+1-wrong[:,j])/2 for i,j in pairs],axis=1)
            risk[p]+=np.sum(prob*loss)/6
    assert np.max(abs(norm-1))<1.e-9
    return risk


def evaluate(label,sigma,levels):
    e=direct(sigma,levels)
    V=sum(np.linalg.svd(sigma[np.ix_(levels==k+1,levels==k)],compute_uv=False).sum()
          for k in np.unique(levels))
    err=np.max(abs(e-(.5-V*np.array([sqrt(6)/6,sqrt(2)/4]))))
    assert err<1.e-8
    return dict(case=label,levels=len(levels),mean=levels@np.diag(sigma).real,
                visibility=V,switched=e[0],common=e[1],max_error=err)


def minim(n,t):
    c=np.arange(n,dtype=float)
    d=np.full(n-1,-t/2)
    v,U=eigh_tridiagonal(c,d,select="i",select_range=(0,0))
    r=U[:,0]
    return v[0],r[:-1]@r[1:],c@(r*r),r


def budget(n):
    t=brentq(lambda t:minim(n,t)[1]-goal-1.e-10,.1,30.,xtol=2.e-13)
    trial,v,R,r=minim(n,t)
    # A Schur lower estimate using the entire omitted half-line.
    cap=n-t-trial
    assert cap>0
    c=np.arange(n,dtype=float)
    c[-1]-=t*t/(4*cap)
    lo=eigh_tridiagonal(c,np.full(n-1,-t/2),select="i",select_range=(0,0),
                       eigvals_only=True)[0]+t*goal
    assert v>goal and lo<=R+1.e-10
    # In the tail the square-summable recurrence has the Bessel solution.
    from scipy.special import jv
    b=jv(np.arange(n)-trial,t)
    b/=np.linalg.norm(b)
    return dict(n=n,t=t,lower=lo,upper=R,v=v,recurrence=max(abs(abs(b)-abs(r))),
                boundary=abs(jv(-trial-1,t)))


def main():
    rows=[]
    for n in [*range(1,11),17]:
        j=np.arange(n)
        r=np.sqrt(2/(n+1))*np.sin(pi*(j+1)/(n+1))*np.exp(.49j*j*j)
        row=evaluate("sine",np.outer(r,r.conj()),j)
        assert abs(row["visibility"]-cos(pi/(n+1)))<1.e-9
        rows.append(row)
        rows.append(evaluate("flat",np.ones((n,n))/n,j))
    save("clockfuel-data",rows)
    rng=np.random.default_rng(5201)
    refs=[]
    for levels in [np.array([0,2,4]),np.array([0,0,1,2,2,2,3]),
                   np.repeat(np.arange(5),2),np.array([0,1,2,4,5,8])]:
        for rank in [1,3,7]:
            A=rng.normal(size=(len(levels),rank))+1j*rng.normal(size=(len(levels),rank))
            S=A@A.conj().T
            S/=np.trace(S)
            refs.append(evaluate("rank"+str(rank),S,levels))
            refs.append(evaluate("scrambled",S*(levels[:,None]==levels),levels))
    # Drop conservation and use a driven Fourier measurement on the signal only.
    A=weights*np.exp(1j*np.outer(angles,np.arange(3)))
    loss=(np.cos(angles[:,None]-centers)<0).astype(float)
    def driven(phi,cost):
        mixer=np.exp(-1j*np.outer(np.arange(3),phi))/np.sqrt(len(phi))
        return np.mean(np.sum(abs(A@mixer)**2*cost,axis=1))
    s=driven(centers,loss)
    c=driven(arrows,np.stack([(loss[:,i]+1-loss[:,j])/2 for i,j in pairs],axis=1))
    error=max(abs(s-.5+sqrt(6)/6),abs(c-.5+sqrt(2)/4))
    assert error<1.e-10 and s<.10
    refs.append(dict(case="external_drive",levels=1,mean=0.,visibility=0.,
                     switched=s,common=c,max_error=error))
    save("clockfuel-controls",refs)
    bounds=[budget(n) for n in [16,20,24,32,48,64,128]]
    assert bounds[-1]["upper"]-bounds[-1]["lower"]<1.e-8
    save("clockfuel-mean",bounds)
    print(bounds[-1],max(r["max_error"] for r in rows+refs))


if __name__=="__main__":
    main()
