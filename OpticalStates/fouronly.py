"""Tetrahedral four-mode rotations. Partial law and ideal amplitude controls."""
import itertools
import numpy as np
from common import save

rng=np.random.default_rng(55802)
rows=[]
n=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])/np.sqrt(3)
U=np.array([[np.sqrt((1+z)/2),(x-1j*y)/np.sqrt(2*(1+z))] for x,y,z in n])/np.sqrt(2)
assert np.max(abs(U.conj().T@U-np.eye(2)))<1e-12


def turn(i,j,theta):
    e=np.vdot(U[j],U[i])
    phase=e/abs(e)
    V=U.copy()
    c,s=np.cos(theta),np.sin(theta)
    V[i]=c*U[i]+phase*s*U[j]
    V[j]=c*U[j]-phase.conjugate()*s*U[i]
    assert abs(np.sum(abs(V[i])**2)-.5*(1+np.sin(2*theta)/np.sqrt(3)))<1e-11
    return V


def second(V,t):
    P=V@V.conj().T
    p=P.diagonal().real
    # Symmetrized covariance from the bilinear calculation, plus mean products.
    return p,(1-t)*np.diag(p)+(1-t)*np.outer(p,p)+(3*t-1)*abs(P)**2


def ideal(V):
    probs=[]; amounts=[]
    for i,j in itertools.combinations(range(4),2):
        probs.append(abs(np.linalg.det(V[[i,j]]))**2)
        amounts.append(np.isin(np.arange(4),[i,j]).astype(float))
    return np.array(probs),np.array(amounts)


def limited(i,j,theta,t):
    # Only real, phase-matched turns of one original pair are covered.
    d=np.sin(2*theta)/np.sqrt(3)
    mu=.5+.75*(1-t)*d
    h=3*t*abs(d)*(1-abs(d))
    z=np.array([1-mu-h/2,h,mu-h/2])
    a,b=sorted(set(range(4))-{i,j})
    probs=[]; amounts=[]
    def add(x,y,s,r,weight):
        X=np.zeros(4)
        X[[i,j,a,b]]=x,y,s,r
        amounts.append(X)
        probs.append(weight)
    add(0,0,1,1,1/6)
    add(2,0,0,0,max(t*d/2,0))
    add(0,2,0,0,max(-t*d/2,0))
    add(1,1,0,0,1/6-t*abs(d)/2)
    for x,u in zip([0.,.5,1.],z):
        for bit in [0.,1.]:
            add(x,1-x,bit,1-bit,u/3)
    p,X=np.array(probs),np.array(amounts)
    assert min(p)>=-1e-12 and abs(sum(p)-1)<1e-12 and np.all(X.sum(axis=1)==2)
    for r,s in itertools.product([0,1],repeat=2):
        assert abs(p[(X[:,a]==r)&(X[:,b]==s)].sum()-(1/6 if r==s else 1/3)) < 1e-10
    return p,X


def test(i,j,theta,t,k):
    V=turn(i,j,theta)
    P,X=limited(i,j,theta,t)
    m,G=second(V,t)
    error=max(np.max(abs(P@X-m)),np.max(abs((X.T*P)@X-G)))
    q,Y=ideal(V)
    error=max(error,np.max(abs((Y.T*q)@Y-second(V,0)[1])))
    high=P[X[:,i]==2].sum()
    low=P[X[:,j]==2].sum()
    d=np.sin(2*theta)/np.sqrt(3)
    error=max(error,abs(high-low-t*d/2))
    if abs(theta-np.pi/4)<1e-11:
        # Independently recover the principal ray and full mean from matrix spectra.
        l,W=np.linalg.eigh(U[[i,j]].conj().T@U[[i,j]])
        error=max(error,abs(abs(np.dot(V[i],W[:,-1]))**2-max(l)),abs(high-t/(2*np.sqrt(3))))
    assert error<1e-9,(theta,t,error)
    rows.append(dict(pair=f'{i+1}{j+1}',index=k,theta=theta,t=t,weight=m[i],
                     double_i=high,double_j=low,half=P[X[:,i]==.5].sum(),
                     fourth=P@(X[:,i]**2*(1-X[:,i])**2),
                     ideal_double=q[Y[:,i]==2].sum(),error=error))


for i,j in itertools.combinations(range(4),2):
    for t in [0.,.01,.1,.25]:
        for k,theta in enumerate(np.r_[np.linspace(-np.pi/4,np.pi/4,49),
                                       rng.uniform(-np.pi/4,np.pi/4,8)]):
            test(i,j,theta,t,k)
save('fouronly-data',rows)
print(len(rows),'rows',max(r['error'] for r in rows))
