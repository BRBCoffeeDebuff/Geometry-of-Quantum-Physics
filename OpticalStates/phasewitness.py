"""46Z. One coherent clock and two profiles on moving energy."""
from math import pi,sqrt,sin,cos
import numpy as np
from scipy.linalg import expm
from common import save
from arcaddress import arc
from shortmask import device,optical,C,d
from windowclock import power

q=pi/2
k=1-1/sqrt(3)


def floor(u):
    return .5*sin(q*max(0.,u)/2)**2


def gap(n):
    return 1-cos(q/(n-1))


def switch(Y,X,v,lam,U,j,reverse=False):
    angles=[]
    misses=[]
    L=1.
    errs=[]
    h=np.array([.17,.33,.5])
    perm=list(range(3))
    if reverse:
        perm=perm[::-1]
    for i in perm:
        L-=h[i]*(Y[:,j]@(Y@(X[i]@abs(U[i].conj().T@v)**2)))
    for c in Y:
        a=q*c[j]
        state=np.kron([1.,1.],v)/sqrt(2)
        z=v.copy()
        for i in perm:
            phase=q*lam*h[i]*(c@X[i])
            H=(U[i]*phase)@U[i].conj().T
            # Explicit evolution of both clock components and projection.
            state=expm(1j*np.kron(np.diag([0.,1.]),H))@state
            z=U[i]@(np.exp(1j*phase)*(U[i].conj().T@z))
        miss=np.linalg.norm(np.kron([1.,-np.exp(-1j*a)],np.eye(len(v)))@state)**2/2
        overlap=np.vdot(v,z)
        errs.append(abs(miss-(1-(np.exp(-1j*a)*overlap).real)/2))
        misses.append(miss)
        angles.append(np.arccos(np.clip((np.exp(1j*a)*overlap).real,-1,1)))
    bound=q*sqrt(max(0,(1+lam)**2-2*lam*L))
    assert max(errs)<1.e-9 and np.linalg.norm(angles)<=bound+1.e-9
    assert np.mean(misses)>=floor(1-lam+k*lam*L)-1.e-9
    return dict(miss=np.mean(misses),loss=L,angle=np.linalg.norm(angles),
                arc_bound=bound,minimum=floor(1-lam+k*lam*L),error=max(errs))


def ordered():
    rng=np.random.default_rng(4626)
    data=[]
    for n in (2,3,7):
        Y=arc(n)
        for kind in ('ideal','moving','spill'):
            for lam in (0.,.1,.95,1.,1.15,sqrt(3),2.5,10.,630.):
                U=[np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
                   if kind!='ideal' else np.eye(n) for _ in range(3)]
                X=[rng.dirichlet(np.ones(n+1),size=n).T[:-1] if kind=='spill' else np.eye(n)
                   for _ in range(3)]
                for j,v in enumerate(np.eye(n,dtype=complex)):
                    a=switch(Y,X,v,lam,U,j)
                    rev=switch(Y,X,v,lam,U,j,True)
                    assert abs(a['loss']-rev['loss'])<1.e-9
                    data.append(dict(paths=n,case=kind,lam=lam,label=j,**a,
                                     reversed=rev['miss'],difference=abs(a['miss']-rev['miss'])))
    save('phasewitness-moving',data)


def stationary():
    X,v,W,_=device(q)
    rows=[]
    for c in C:
        shift=q*(X@c-c[:,None])
        expected=np.sum(v**2*np.sin(shift/2)**2,axis=1)
        control=[]
        for a,e,h in zip(q*c,X,v):
            u=expm(1j*np.kron(np.diag([0.,1.]),q*np.diag(e@c)))
            state=u@np.kron([1.,1.],h)/sqrt(2)
            control.append(np.linalg.norm(np.kron([1.,-np.exp(-1j*a)],np.eye(2))@state)**2/2)
        assert np.max(abs(control-expected))<1.e-9
        rows.append(dict(paths=d,row=len(rows)+1,external=optical(X,v,W,q,c)[0],
                         dark=np.mean(control),low=min(control),high=max(control),
                         marked=.5))
    save("phasewitness-fault",rows)
    return np.mean([r["dark"] for r in rows])


def resolution():
    rows=[]
    for n in (2,3,4,5,7,9,17,33,49,65,129,257):
        Y=arc(n)
        X=np.eye(n)
        if n==2:
            X=.8*X+.2*X[::-1]
        else:
            r=.2*n/(n-2)
            for i in range(1,n-1):
                X[i,i-1:i+2]=[r/2,1-r,r/2]
        shift=q*(Y@X.T-Y)
        fail=np.mean(np.sin(shift/2)**2)
        missing=1-np.trace(X)/n
        lower=floor(k*gap(n)*missing)
        assert abs(missing-.2)<1.e-9 and lower<=fail+1.e-15
        rows.append(dict(paths=n,gamma=gap(n),misplaced=missing,miss=fail,
                         guaranteed=lower,ratio=fail/lower))
    save("phasewitness-data",rows)


def main():
    ordered()
    resolution()
    tests=[]
    for kind,f in [('49-path substitute',stationary()),('amount',floor(.095)),
                   ('location',floor(.20*k))]:
        tests.append(dict(alternative=kind,floor=f,limit=f/2,**power(f,.0002,.01/3)))
    save('phasewitness-test',tests)
    rows=[]
    for x in (0.,.001,.01,.03,.1,pi/2,pi):
        for mark in (0.,.0004,.1,1.):
            rows.append(dict(drift=x,mark_probability=mark,ideal=(1-(1-mark)*cos(x))/2))
    save('phasewitness-control',rows)


if __name__=="__main__":
    main()
