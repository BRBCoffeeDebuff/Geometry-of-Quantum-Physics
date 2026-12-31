"""46U. Positive phase tests for multiple receivers with one mean budget."""
from math import pi,atan2,sin,cos,sqrt,tan
import numpy as np
from scipy.linalg import expm
from scipy.optimize import linprog
from common import save
from arcaddress import arc
from averageclock import choose

q=pi/2


def weights(d):
    w=np.full(d,.2/(d-2))
    w[0]=w[-1]=.4
    return w


def settings(d):
    delta=q/(d-1)
    h=.8*sin(delta)
    if q*h>pi/4:
        return None
    p=(1-sqrt(1-2*sin(q*h)**2))/2
    u=atan2(p,1-p)/q
    if h+u>sin(delta):
        return None
    return delta,h,p,u


def readout(C,details):
    d=C.shape[1]
    Y=settings(d)
    if Y is None:
        return dict(d=d,status='infeasible',uniform='',weighted='',lp='',error='',worst='')
    delta,h,p,u=Y
    g=1-p-1j*p
    env=[]
    total=[]
    opt=[]
    other=[]
    for j,x in enumerate(C.T):
        if j in (0,d-1):
            weights0=np.array([1-p,p])
            shifts=np.array([0.,3.])
        else:
            weights0=np.array([.5,.5])
            shifts=np.array([-h-u,h-u])
        X=[]
        val=0.
        for l,offset in enumerate(shifts):
            y=x+offset
            # Program over all nonnegative local energies given the two delays.
            res=linprog(np.ones(d),A_eq=C,b_eq=y,bounds=(0,None),method='highs')
            assert res.success
            val+=weights0[l]*res.fun
            # Explicit nearest-sector mixture, derived without the solver.
            i=min(d-2,max(0,int(np.floor(atan2(y[1],y[0])/delta))))
            e=np.zeros(d)
            e[i:i+2]=np.linalg.solve(C[:,i:i+2],y)
            assert e.min()>-1.e-9 and abs(sum(e)-res.fun)<1.e-6
            X.append(e)
            details.append(dict(d=d,label=j,slot=l,weight=weights0[l],shift=offset,
                                first=i,energy=e[i],second=i+1,other_energy=e[i+1],
                                intended=e[j],total=sum(e)))
        X=np.array(X)
        total.append(weights0@np.sum(X,axis=1))
        opt.append(val)
        other.append(weights0@(np.sum(X,axis=1)-X[:,j]))
        # One retrieval matrix on each tagged two-dimensional sector.
        v=np.sqrt(weights0)
        f=v*np.exp(1j*q*shifts)
        z=np.vdot(v,f)
        assert abs(z-g)<1.e-9
        r=(f-g*v)/sqrt(1-abs(g)**2)
        W=np.vstack([v,r.conj()])
        assert np.linalg.norm(W.conj().T@W-np.eye(2))<1.e-9
        # Propagate baseline and both local rotations, including ground spill.
        env.append(np.array([W@(np.exp(1j*q*(X@row))*v)/np.exp(1j*q*row[j])
                             for row in np.vstack([np.zeros(d),C])]))
    err=np.max(abs(np.array(env)-np.array(env[0])))
    assert err<1.e-9
    return dict(d=d,status='pass' if np.mean(total)<=1 else 'over budget',
                uniform=np.mean(total),weighted=weights(d)@total,lp=np.mean(opt),
                error=err,worst=max(other))


def cluster(d):
    C=arc(d)
    a=np.linspace(q/2-.055,q/2+.055,d-2)
    C[:,1:-1]=np.stack([np.cos(a),np.sin(a)])
    E=np.zeros((d,d))
    E[[0,-1],:]=(C-.6)%4
    assert E.min()>=0
    dif=np.exp(1j*q*(C@E-C))
    err=abs(dif-np.exp(-.6j*q)).max()
    assert err<1.e-9
    return dict(d=d,uniform=E.sum()/d,weighted=E.sum(axis=0)@weights(d),
                maximum=E.sum(axis=0).max(),error=err)


def triple(d):
    # First the three axes, then fill a directed cycle near them.
    X=np.zeros((3,d))
    Z=np.zeros_like(X)
    if d in (4,5):
        X[:,:3]=np.eye(3)
        for j in range(d-3):
            X[j,3+j]=cos(.04)
            X[1-j,3+j]=sin(.04)
            Z[2,3+j]=1
        Z[1,0]=Z[0,1]=1
        Z[:2,2]=[1.,0.] if d==4 else [.5,.5]
    else:
        for j in range(d):
            i=j%3
            t=.04*(j//3)/(d//3)
            X[i,j]=cos(t)
            X[(i+1)%3,j]=sin(t)
            Z[(i+2)%3,j]=1
    assert abs(X*Z).max()==0 and np.max(abs(Z.sum(axis=0)-1))<1.e-9
    assert np.max(abs(np.sum(X**2,axis=0)-1))<1.e-9
    assert np.max(X.sum(axis=1)/Z.sum(axis=1))<1.6
    return X,Z


def geometry():
    rng=np.random.default_rng(4621)
    rows=[]
    for d in (3,4,5,8,16,17,32):
        X,Z=triple(d)
        C=arc(d)
        for Y,B,w,angle in [(C,np.eye(d)[[-1,0]],weights(d),.25),
                            (X,Z,np.ones(d)/d,.1)]:
            n=len(Y)
            k=.1 if n==2 else .05
            minslack=1.e9
            err=0.
            # Fractions in five internal levels. Switch their joint eigenbasis.
            for t in (.1,angle,1.,2.8,3.,4.,7.):
                for _ in range(6):
                    v=np.eye(5,dtype=complex)[:,0]
                    U=np.tile(v,(n,1))
                    A=U.copy()
                    for step in range(3):
                        R=np.linalg.qr(rng.normal(size=(5,5))+1j*rng.normal(size=(5,5)))[0]
                        probs=rng.dirichlet(np.full(d+1,.12),size=5).T[:-1]
                        for i,r in enumerate(Y@probs):
                            U[i]=expm(1j*t/3*(R*r)@R.conj().T)@U[i]
                            A[i]=R@(np.exp(1j*t*r/3)*(R.conj().T@A[i]))
                    err=max(err,np.linalg.norm(U-A))
                    z=U[:,0]
                    for j,c in enumerate(Y.T):
                        a=angle*c
                        g=np.exp(-1j*a)*z
                        H=k*(1-g.real)-g.imag
                        cost=c@(a-H)+1.6*(B[:,j]@np.maximum(0,H))
                        minslack=min(minslack,t-cost)
            assert minslack>-1.e-9 and err<1.e-9
            rows.append(dict(d=d,patterns=n,max_ratio=max((Y@w)/(B@w)),
                             max_sum=Y.sum(axis=0).max(),slack=minslack,error=err))
    save('anchorpaths-moving',rows)


def main():
    details=[]
    dims=(3,4,5,8,12,15,16,17,20,24,32,48,64)
    rows=[readout(arc(d),details) for d in dims]
    save('anchorpaths-data',rows)
    save('anchorpaths-levels',details)
    save('anchorpaths-cluster',[cluster(d) for d in dims])
    geometry()
    a=[x['intended'] for x in details if x['label']==1 and x['d']==32]
    assert max(a)<.6
    save('anchorpaths-test',[dict(d=32,label=1,threshold=.6,lowest=min(a),highest=max(a),
                                 bias=.002,**choose(1.,.002))])


if __name__=="__main__":
    main()
