"""Unconditional fork scores, a last-sign controller and exact prefix checks."""
import numpy as np
from common import save


def triangle(n,c):
    # Primitive triangles of height c times the previous sign on each bin.
    # Integrate the log kernel against both derivatives by slope jumps.
    j=np.array([2.,-4.,2.])
    t=np.arange(3)/2
    r=np.arange(n-1)
    a=abs(r[:,None,None]+t[:,None]-t[None,:])
    B=a*a*(.5*np.log(np.where(a>0,a,1))-.75)
    K=(j@B@j)/np.pi
    corr=(c*c)**r
    return c*c*((n-1)*K[0]+2*np.dot((n-1-r[1:])*corr[1:],K[1:]))


def closed(n,lam):
    gamma=np.exp(-lam/n)
    c=np.sqrt(-np.expm1(-2*lam/n))
    u=np.arctanh(c)
    # Last-sign Markov chain and the fair walk used only for the reference.
    markov=np.array([[.5],[.5]])
    fair=np.ones(1)
    var=[]
    D=0.
    for t in range(n):
        k=np.arange(-t,t+1,2)
        a=1/np.cosh(u*k)
        b=np.tanh(u*k)
        var.append((1-gamma**t*(fair@a))/4)
        if t:
            D+=(1-gamma**t*(markov.sum(axis=0)@a)-c*((markov[1]-markov[0])@b))/2
        fair=np.convolve(fair,[.5,.5])
        d=c*c if t else 0.
        y=.5*np.array([[1+d,1-d],[1-d,1+d]])@markov
        markov=np.array([np.r_[y[0],0],np.r_[0,y[1]]])
    pref=np.r_[0,np.cumsum(var)]
    r=np.arange(1,n)
    L=np.sum((pref[-1]-pref[r]-pref[n-r])/(r+1)**2)/np.pi
    cap=np.sum((n-r)*np.tanh(u*r/2)**2/(r+1)**2)/np.pi
    return c,D/n,L,cap


def tree(n,lam):
    # Direct complex amplitudes and a mixer orthogonal to the predicted pair.
    gamma=np.exp(-lam/n)
    c=np.sqrt(1-gamma**2)
    response=np.array([[1+c,1-c],[1-c,1+c]])/2
    S=np.array([-1.,1.])
    Q=np.ones((1,2))/np.sqrt(2)
    W=np.ones(1)
    paths=np.zeros((1,0))
    dark=0.
    err=0.
    for t in range(n):
        weight=(Q**2).sum(axis=1)
        target=Q/np.sqrt(weight[:,None])
        paths=np.column_stack([paths,target[:,1]**2])
        x=np.tile(S,len(W)//2)*c if t else np.zeros(1)
        phase=np.arccos(gamma**(t-1)) if t else 0.
        pair=np.column_stack([np.sqrt((1-x)/2),np.sqrt((1+x)/2)*np.exp(1j*phase)])
        split=abs(pair[:,0]+pair[:,1])**2-1
        dark+=W@abs(target[:,0]*pair[:,1]-target[:,1]*pair[:,0])**2
        err=max(err,abs(W@split-gamma**t),abs(weight@(2*target.prod(axis=1))-gamma**t))
        updated=W[:,None]*(1+c*x[:,None]*S)/2
        Q=(Q[:,None,:]*np.sqrt(response)).reshape(-1,2)
        if t:
            goal=response.T@response/2
            for prob in (updated.ravel(),(Q**2).sum(axis=1)):
                err=max(err,abs(prob.reshape(-1,2,2).sum(axis=0)-goal).max())
        W=updated.ravel()
        if t<n-1:
            paths=np.repeat(paths,2,axis=0)
    i,j=np.triu_indices(n,k=1)
    trial=np.sum(((paths[:,i]-paths[:,j])/(j-i+1))**2,axis=1)/np.pi
    return dark/n,weight@trial,err


rows=[]
for lam in [.25,1.,2.]:
    for n in (2,4,8,12,16,32,64,128,256,512,1024):
        c,D,L,cap=closed(n,lam)
        action=triangle(n,c)
        ceiling=2*(n-1)*c*c/np.sqrt(3)
        assert 0<=D<1 and 0<action<ceiling and L<=cap+1.e-10
        if n<=12:
            d,l,e=tree(n,lam)
            err=max(e,abs(d-D),abs(l-L))
            assert err<1.e-8
        else:
            err=""
        lower=max(0,L-cap*np.sqrt(np.log(400)/(2*100000)))
        delta=.0001+np.log(400)/100000
        limit=max(0,np.sqrt(lower)-2*np.sqrt(n/np.pi)*(np.sqrt(delta)+.001))**2
        rows.append(dict(lam=lam,bins=n,adjacent=c*c,two_gap_reference=c*c if n>=3 else "",
                         two_gap_imitation=c**4 if n>=3 else "",dark_controller=D,
                         action_controller=action,action_ceiling=ceiling,
                         reference_score=L,score_cap=cap,finite_example=limit,tree_error=err))
save("edgecheck-data",rows)
print(max(r["tree_error"] for r in rows if r["tree_error"]!=""))
for r in rows:
    if r["bins"] in (64,1024) and r["lam"]==1:
        print(r)
