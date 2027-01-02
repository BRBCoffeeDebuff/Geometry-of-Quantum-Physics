"""52D. Passive optics for all photon patterns at six phase labels."""
from math import sqrt,pi
import numpy as np
from scipy.optimize import minimize
from common import save

phi=np.arange(3)*2*pi/3
theta=np.arange(6)*pi/3
ideal=.5-sqrt(6)/6
cap=ideal+(sqrt(6)/6)*2/(9*(2+sqrt(2))**2)


def sorter(n,delta):
    return np.array([np.ones(n),np.exp(-1j*(delta+np.arange(n)*2*pi/n))]).T/sqrt(n)


def measurement(U,alpha=0.,merge=None):
    x,y=U.T
    a,b=np.triu_indices(len(U))
    amp=np.array([x[a]*x[b],(x[a]*y[b]+y[a]*x[b])/sqrt(2),y[a]*y[b]]).T
    amp*=np.sqrt(2.-(a==b))[:,None]
    assert abs(amp.conj().T@amp-np.eye(3)).max()<1.e-10
    inp=np.exp(1j*theta[:,None]*np.arange(3))*np.array([3.,sqrt(6)*np.exp(1j*alpha),1.])/4
    prob=abs(inp@amp.T)**2
    if merge is not None:
        mg=np.asarray(merge)
        codes=np.minimum(mg[a],mg[b])*len(U)+np.maximum(mg[a],mg[b])
        prob=np.stack([prob[:,codes==c].sum(axis=1) for c in sorted(set(codes))],axis=1)
        split=np.mean([p[mg[a]!=mg[b]].sum() for p in abs(inp@amp.T)**2])
    else:
        split=np.mean(prob[:,a!=b].sum(axis=1))
    assert np.max(abs(prob.sum(axis=1)-1))<1.e-10
    loss=(np.cos(theta[:,None]-phi)<0).astype(float)
    risk=np.min(prob.T@loss/6,axis=1).sum()
    v=np.abs(amp)
    affinity=v.T@v
    lower=.5-sqrt(6)*(3*affinity[0,1]+affinity[1,2])/24
    assert risk+1.e-10>=lower>=cap-1.e-10
    # Against the two independent draws prescription, even when it fails.
    p=abs(sqrt(.75)*x+.5*np.exp(1j*theta[:,None])*y)**2
    q=p[:,a]*p[:,b]*(2.-(a==b))
    diff=abs(abs(inp@amp.T)**2-q).max()
    if alpha==0.:
        assert diff<1.e-9
        assert split+1.e-10>=3*(.5-risk)/8
    return dict(error=risk,split=split,affinity_floor=lower,iid_residual=diff)


def fast(w):
    W=w.reshape(-1,4)
    x,y=np.linalg.qr(W[:,:2]+1j*W[:,2:])[0].T
    p=.75*abs(x)**2+.25*abs(y)**2
    h=sqrt(.75)*x*y.conj()
    g=np.outer(p,h)+np.outer(h,p)
    return .5-(g[...,None]*np.exp(-1j*phi)).real.max(axis=2).sum()/3


def collective():
    # Coupled three-level Fourier measurement, then route physically.
    A=np.exp(1j*theta[:,None]*np.arange(3))*np.array([3.,sqrt(6),1.])/4
    B=np.exp(-1j*phi[:,None]*np.arange(3))/sqrt(3)
    P=abs(A@B.T)**2
    e=(P*(np.cos(theta[:,None]-phi)<0)).sum()/6
    assert abs(e-ideal)<1.e-10
    rows=[]
    for name,exits in [("whole",[(0,0),(1,1),(2,2)]),("separate",[(0,1),(1,2),(0,2)])]:
        # Extend the three Fourier columns to a two-photon output isometry.
        pairs=[(a,b) for a in range(3) for b in range(a,3)]
        U=np.zeros((6,3),complex)
        U[[pairs.index(p) for p in exits]]=B
        assert abs(U.conj().T@U-np.eye(3)).max()<1.e-10
        prob=abs(A@U.T)**2
        split=prob[:,[x!=y for x,y in pairs]].sum()/6
        assert abs(prob[:,[pairs.index(p) for p in exits]]-P).max()<1.e-10
        rows.append(dict(process=name,risk=e,split=split))
    return rows


def main():
    rows=[]
    for alpha in [0.,pi/8,pi/4,pi/2,pi]:
        for d in np.linspace(0,pi/3,61):
            rows.append(dict(middle=alpha,rotation=d,**measurement(sorter(3,d),alpha)))
    save("pairmixer-data",rows)
    rng=np.random.default_rng(5204)
    search=[]
    for n in [2,3,4,5,6,9]:
        for i in range(80):
            w=rng.normal(size=(n,4))
            U=np.linalg.qr(w[:,:2]+1j*w[:,2:])[0]
            for alpha in [0.,rng.uniform(0,pi)]:
                result=measurement(U,alpha)
                if alpha==0.:
                    assert abs(fast(w)-result["error"])<1.e-9
                search.append(dict(n=n,case="random",trial=i,middle=alpha,**result))
        for rep in range(6):
            res=minimize(fast,rng.normal(size=4*n),method="BFGS",options=dict(gtol=1.e-6,maxiter=120))
            mat=res.x.reshape(n,4)
            U=np.linalg.qr(mat[:,:2]+1j*mat[:,2:])[0]
            r=measurement(U)
            assert abs(res.fun-r["error"])<1.e-9
            search.append(dict(n=n,case="local" if res.success else "unfinished",trial=rep,
                               middle=0.,**r))
    save("pairmixer-search",search)
    U=sorter(3,pi/6)
    ctl=[dict(case=label,**measurement(U,0.,m)) for label,m in [
        ("trine",None),("two_groups",[0,0,1]),("one_group",[0,0,0])]]
    ctl.append(dict(case="phase",**measurement(U,pi/2)))
    ctl.append(dict(case="bypass",**measurement(np.eye(2))))
    assert abs(ctl[0]["error"]-1/6)<1.e-9
    save("pairmixer-controls",ctl)
    save("pairmixer-collective",collective())
    print(cap,min(s["error"] for s in search),ctl[:1])

if __name__=="__main__":
    main()
