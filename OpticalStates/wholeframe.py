"""Can four behaving output rays force the rest? Direct event tests with a spare blank."""
import numpy as np
from itertools import combinations, combinations_with_replacement
from common import save
rng = np.random.default_rng(55801)
rows = []


def frame(k):
    n = np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])*np.sqrt(k)
    U = np.array([[np.sqrt((1+z)/2), (x-1j*y)/np.sqrt(2*(1+z))] for x,y,z in n])/np.sqrt(2)
    return np.vstack([U, np.zeros((1,2))])


def events(U,kind,state,eps):
    n=len(U)
    assert np.max(abs(U.conj().T@U-np.eye(2)))<1e-11
    p=np.sum(abs(U)**2, axis=1)
    probs=[]
    X=[]
    for i,j in combinations(range(n),2):
        X.append(np.isin(np.arange(n), [i,j]).astype(float))
        probs.append((1-eps)*abs(np.linalg.det(U[[i,j]]))**2)
    if kind in ['wave','steady']:
        probs.append(eps)
        X.append(2*abs(U@state)**2 if kind=='wave' else p)
    if kind=='independent':
        for i,j in np.ndindex(n,n):
            probs.append(eps*abs(U[i,0]*U[j,1])**2)
            X.append(np.bincount([i,j],minlength=n))
    if kind=='bosons':
        for i,j in combinations_with_replacement(range(n),2):
            # Normalized symmetric two-particle expansion.
            probs.append(eps*abs(U[i,0]*U[j,1]+U[j,0]*U[i,1])**2/(1+(i==j)))
            X.append(np.bincount([i,j],minlength=n))
    if kind=='dilute':
        probs=np.array(probs)/(1-eps)
        X=(1-eps)*np.array(X)+eps*p
    X=np.array(X)
    q=np.array(probs)
    assert abs(q.sum()-1)<1e-10 and np.max(abs(X.sum(1)-2))<1e-11 and X.min()>=-1e-11
    return X,q


def trial(name,U,kind,state,eps,k):
    def get(W):
        return events(W,kind,state,eps)
    X,q=get(U)
    m=q@X
    G=(X.T*q)@X
    T=np.einsum('i,ij,ik,il->jkl',q,X,X,X)
    R=sum(T[t] for t in combinations(range(4),3))
    eta=q@np.sum(X*(X-1)**2,axis=1)
    overshoot=q@np.sum(X**2*np.maximum(0,X-1),axis=1)
    d=2*eta+18*R+2*overshoot
    ideal=np.array([np.isin(np.arange(5), ij).astype(int) for ij in combinations(range(4),2)])
    # Exact binary patterns up to measurement arithmetic only.
    bad=sum(w for row,w in zip(X,q) if np.min(np.max(abs(ideal-row),axis=1))>1e-10)
    err=0.
    loss=0.
    pair=0.
    worst=0.
    for i in range(4):
        # Physically redistribute one output into the fifth, originally empty mode.
        W=U.copy()
        W[i] /= np.sqrt(2)
        W[4] = W[i]
        Z,h=get(W)
        r=h@(Z[:,i]*Z[:,4])
        pair+=r
        rem=[j for j in range(4) if j!=i]
        Ri=sum(T[i,j,l] for j,l in combinations(rem,2))
        lhs=h@(Z[:,i]*Z[:,4]*Z[:,rem].sum(axis=1))
        if name=='tetra':
            assert lhs<=Ri+1e-10
        worst=max(worst,lhs-Ri)
        a=U[i]/np.linalg.norm(U[i])
        A=np.vstack([a,[-a[1].conjugate(),a[0].conjugate()],np.zeros((3,2))])
        Y,g=get(A)
        loss+=g@(Y[:,0]-1)**2
        err=max(err,abs(g@(Y[:,0]**2)-2*G[i,i]-8*r),
                abs(h@((Z[:,i]+Z[:,4])**2)-G[i,i]))
    if name=='tetra':
        assert loss<=d+1e-9
        assert d<=21*bad+1e-9
    O=np.linalg.qr(rng.normal(size=(5,5))+1j*rng.normal(size=(5,5)))[0][:,:2]
    Z,h=get(O)
    P=O@O.conj().T
    goal=np.real(np.outer(P.diagonal(),P.diagonal())-abs(P)**2)+np.diag(P.diagonal().real)
    mismatch=np.max(abs((Z.T*h)@Z-goal))
    other_loss=np.max(h@np.minimum(Z**2,(Z-1)**2))
    if name=='tetra':
        assert other_loss<=(8/3)*d+1e-9
    if bad<1e-10:
        assert max(mismatch,loss,pair)<1e-9
    assert err<1e-9
    rows.append(dict(analyzer=name,source=kind,index=k,contamination=eps,bad=bad,
                     triple=R,departure=eta,above=overshoot,split_product=pair,
                     calibration_loss=loss,guarantee=d if name=='tetra' else '',
                     excess_over_regular_bound=worst,unseen_error=mismatch,unseen_loss=other_loss,identity_error=err))


for label,k2 in [('tetra',[1/3]*3),('deformed',[1/6,1/3,1/2])]:
    U=frame(k2)
    for k in range(12):
        z=rng.normal(size=2)+1j*rng.normal(size=2)
        z/=np.linalg.norm(z)
        for kind in ['wave','steady','independent','bosons','dilute']:
            for eps in [0.,1e-5,.01,.2,.95] + ([1.] if kind!='dilute' else []):
                trial(label,U,kind,z,eps,k)
save('wholeframe-data',rows)
print(len(rows),'rows',max(r['identity_error'] for r in rows))
for p in ['tetra','deformed']:
    print(p, max(r['excess_over_regular_bound'] for r in rows if r['analyzer']==p))
