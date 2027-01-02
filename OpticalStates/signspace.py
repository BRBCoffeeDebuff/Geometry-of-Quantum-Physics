"""50X. Nearest sign correlations versus the best pre-recorded answers."""
from itertools import product
import numpy as np
from scipy.optimize import minimize,linprog
from common import save


def axes(N):
    t=np.arange(N)*np.pi/N
    return np.array([np.cos(t),np.sin(t)])


def solve(U,p):
    m=U.shape[1]
    assert p.min()>0 and abs(p.sum()-1)<1.e-11
    assert np.max(abs(np.linalg.norm(U,axis=0)-1))<1.e-12
    _,s,V=np.linalg.svd(U,full_matrices=False)
    U=np.diag(s[s>1.e-12])@V[:(s>1.e-12).sum()]
    d=len(U)
    S=np.array(list(product([-1.,1.],repeat=m)))[:2**(m-1)]
    G=U.conj().T@U
    feats=(S[:,:,None]*S[:,None,:]).reshape(len(S),-1)
    lp=linprog(np.zeros(len(S)),A_eq=feats.T,b_eq=G.real.ravel(),method="highs")
    possible=lp.success and np.max(abs(G.imag))<1.e-10
    D=(U*p)@S.T
    # Concave trace objective. Its gradient supplies an optimality gap.
    def objective(x,details=False):
        Q=(D*x)@D.conj().T
        w,V=np.linalg.eigh(Q)
        r=np.sqrt(np.maximum(w,1.e-18))
        H=(V*r)@V.conj().T
        inv=(V/r)@V.conj().T
        bounds=(D.conj()*(inv@D)).sum(axis=0).real
        if details:
            return r.sum(),bounds,H,inv
        return -r.sum(),-bounds/2
    q=np.full(len(S),1/len(S))
    opt=minimize(objective,q,jac=True,method="SLSQP",bounds=[(0,1)]*len(q),
                 constraints=dict(type="eq",fun=lambda x:x.sum()-1,jac=lambda x:np.ones_like(x)),
                 options={"maxiter":800,"ftol":1.e-14})
    q=np.maximum(0,opt.x)
    q/=q.sum()
    t,b,H,inv=objective(q,True)
    # Conditional gradient improvement if the primal-dual difference is visible.
    for step in range(500):
        if b.max()-t<2.e-8:
            break
        target=np.eye(len(q))[b.argmax()]
        for a in 2.**(-np.arange(1,45)):
            trial=(1-a)*q+a*target
            if -objective(trial)[0]>=t+a*(b.max()-t)/8:
                q=trial
                break
        t,b,H,inv=objective(q,True)
    # Independent direct test. Use every sign and its opposite, including zero weights.
    R=np.eye(d+1)[:,0]
    M=np.block([[np.ones((1,1)),np.zeros((1,d))],[np.zeros((d,1)),U@np.diag(p)@U.conj().T]])
    Y=(M+np.block([[b.max()*np.ones((1,1)),np.zeros((1,d))],[np.zeros((d,1)),H]]))/4
    F=np.zeros_like(Y,dtype=complex)
    P=0.
    worst=0.
    for j,sig in enumerate(S):
        for flip in [1,-1]:
            v=np.r_[1.,flip*inv@D[:,j]]
            effect=q[j]*np.outer(v,v.conj())/2
            F+=effect
            states=(R[:,None]+np.vstack([np.zeros(m),U])*(flip*sig))/np.sqrt(2)
            payoff=((states*p)@states.conj().T)/2
            worst=min(worst,np.linalg.eigvalsh(Y-payoff)[0])
            P+=np.trace(effect@payoff).real
    # Bures factor fidelity via singular values of rectangular factors.
    factor=(U*np.sqrt(p))@(S*np.sqrt(p)*np.sqrt(q[:,None])).T
    fid=np.linalg.svd(factor,compute_uv=False).sum()
    upper=Y.trace().real
    defect=max(abs(F-np.eye(d+1)).max(),abs(P-(1+fid)/2),abs(P-upper),-worst)
    if defect>=1.e-7:
        raise ValueError((defect,opt.message,b.max()-t,step))
    assert possible==(P>1-1.e-8)
    return dict(d=d,m=m,score=P,ceiling=upper,root_fidelity=fid,error=1-P,
                feasible=int(possible),real_only_feasible=int(lp.success),slack=worst,
                defect=defect,steps=step),S,q


def main():
    rng=np.random.default_rng(5031)
    cases=[("axes",np.eye(3),[1,1,1]),("repeated",np.array([[1.,-1.,1.]]),[1,2,3]),
           ("trine",axes(3),[1,1,1]),("biased",axes(3),[1,3,6]),
           ("quadratures",np.array([[1.,1j]]),[1,1]),("complex",np.array([[1.,.6j],[0.,.8]]),[4,1])]
    for m in [4,5,6]:
        for t in ["real","complex"]:
            U=rng.normal(size=(3,m))
            if t=="complex":
                U=U+1j*rng.normal(size=U.shape)
            cases.append((t+str(m),U/np.linalg.norm(U,axis=0),rng.uniform(.25,1.,m)))
    rows=[]
    law=[]
    for name,U,p in cases:
        row,S,q=solve(U,np.array(p)/sum(p))
        rows.append(dict(case=name,**row))
        for sig,r in zip(S,q):
            law.append(dict(case=name,pair="".join("+" if a>0 else "-" for a in sig),mass=r))
    save("signspace-data",rows)
    save("signspace-laws",law)
    assert abs(rows[4]["score"]-(1+1/np.sqrt(2))/2)<1.e-7
    assert abs(rows[2]["score"]-(1+np.sqrt(8)/3)/2)<1.e-7
    print(rows[2],max(r["defect"] for r in rows))


if __name__=="__main__":
    main()
