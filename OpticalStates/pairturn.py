"""52F. Interaction length on a two-photon sector beyond free linear optics."""
from math import sqrt, acos, pi
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import expm, subspace_angles
from common import save

limit=acos(1/sqrt(3))


def square(U):
    x,y=U.T
    i,j=np.triu_indices(len(U))
    return np.column_stack([x[i]*x[j],(x[i]*y[j]+x[j]*y[i])/sqrt(2),
                            y[i]*y[j]])*np.sqrt(2.-(i==j))[:,None]


def pattern(n,split):
    pairs=list(zip(*np.triu_indices(n)))
    use=[(1,2),(0,2),(0,1)] if split else [(0,0),(1,1),(2,2)]
    return np.eye(len(pairs))[:,[pairs.index(e) for e in use]]


def evaluate(U):
    A=square(U)
    out=[]
    assert abs(A.conj().T@A-np.eye(3)).max()<1.e-10
    for s in [False,True]:
        B=pattern(len(U),s)
        low=np.linalg.svd(B.T@A,compute_uv=False)[-1]
        assert low<=1/sqrt(3)+1.e-10
        out.append(acos(low))
    return out


def build(split):
    omega=np.exp(-2j*pi*np.arange(3)/3)
    U=np.stack([np.ones(3),(-1 if split else 1)*omega],axis=1)/sqrt(3)
    A=square(U)
    P=pattern(3,split)
    B=P@(omega[:,None]**np.arange(3)/sqrt(3))
    overlap=A.conj().T@B
    v=np.diag(overlap).real
    assert abs(overlap-np.diag(v)).max()<1.e-10
    angles=np.arccos(v)
    assert max(abs(np.sort(subspace_angles(A,B))-np.sort(angles)))<1.e-10
    N=(B-A*v)/np.sin(angles)
    D=(N*angles)@A.conj().T
    H=1j*(D-D.conj().T)
    assert abs(np.ptp(np.linalg.eigvalsh(H))/2-limit)<1.e-10
    assert abs(expm(-1j*H)@A-B).max()<1.e-10
    return A,B,P,H


def stats(s,U,P):
    t=np.arange(6)*pi/3
    probe=np.exp(1j*np.outer(t,np.arange(3)))*np.array([3,sqrt(6),1])/4
    prob=abs(probe@U.T)**2
    grouped=prob@P
    correct=(np.cos(t[:,None]-np.arange(3)*2*pi/3)>0)
    success=np.sum(grouped*correct)/6
    split=np.mean(prob[:,[1,2,4]].sum(axis=1))
    worst=np.linalg.svd(P.T@U,compute_uv=False)[-1]**2
    return dict(target="split" if s else "whole",worst=worst,success=success,
                split=split,all_target=grouped.sum()/6)


def main():
    costs=[]
    path=[]
    tests=[]
    for s in [False,True]:
        A,B,P,H=build(s)
        for j,val in enumerate(np.linalg.eigvalsh(H)):
            costs.append(dict(target="split" if s else "whole",j=j,eigenvalue=val))
        for t in np.linspace(-1,2,121):
            U=expm(-1j*H*t)@A
            r=stats(s,U,P)
            if t==1:
                assert abs(r["success"]-.5-sqrt(6)/6)<1.e-10
            if 0<=t<=1:
                assert abs(r["worst"]-np.cos((1-t)*limit)**2)<1.e-10
            path.append(dict(fraction=t,length=abs(t)*limit,**r))
        for step in [.25,.125,.0625,.03125]:
            for sign in [-1,1]:
                sol=solve_ivp(lambda t,A:(-1j*sign*H@A.reshape(6,3)).ravel(),
                            [0,1],A.ravel(),max_step=step,method="DOP853",rtol=1.e-8,atol=1.e-10)
                U=sol.y[:,-1].reshape(6,3)
                err=abs(expm(-1j*sign*H)@A-U).max()
                assert sol.success and err<1.e-8
                tests.append(dict(step=step,sign=sign,difference=err,
                                   gram=abs(U.conj().T@U-np.eye(3)).max(),**stats(s,U,P)))
    save("pairturn-data",path)
    save("pairturn-checks",tests)
    save("pairturn-spectrum",costs)
    rng=np.random.default_rng(5206)
    searches=[]
    for n in [3,4,5,8,12]:
        rows=[evaluate(np.linalg.qr(rng.normal(size=(n,2))+1j*rng.normal(size=(n,2)))[0])
              for _ in range(250)]
        a,b=np.min(rows,axis=0)
        searches.append(dict(case="random",n=n,trials=len(rows),whole=a,split=b))
    for m in [10,30,60,120]:
        rows=[]
        for i in range(m+1):
            for j in range(m-i+1):
                v=np.sqrt([i/m,j/m,(m-i-j)/m])
                U=np.linalg.qr(v[:,None],mode="complete")[0][:,1:]
                rows.append(evaluate(U))
        a,b=np.min(rows,axis=0)
        searches.append(dict(case="grid",n=m,trials=len(rows),whole=a,split=b))
    save("pairturn-search",searches)
    print(limit,searches[-1],max(z["difference"] for z in tests))


if __name__=="__main__":
    main()
