"""53T. A bounded independent reference against a common random phase."""
from math import pi
import numpy as np
from scipy.optimize import minimize
from common import read,save


def convolve(p,m):
    z=np.ones(1)
    for _ in range(m):
        z=np.convolve(z,p)
    return z


def optimize(P,d):
    # A[s,j] = probability of total signal energy s-j.
    A=np.stack([np.pad(P,(j,d-1-j)) for j in range(d)],axis=1)
    A=A[(A>0).sum(axis=1)>1]
    def calc(b):
        Q=A*b
        lo=np.zeros(len(A))
        hi=Q.sum(axis=1)
        for _ in range(58):
            mid=(lo+hi)*.5
            up=(Q/(Q+mid[:,None])).sum(axis=1)>1
            lo=np.where(up,mid,lo)
            hi=np.where(up,hi,mid)
        lam=(lo+hi)*.5
        # Differentiate after rescaling each row by its root.
        r=Q/lam[:,None]
        h=1/(1+r)**2
        grad=np.sum(A*h/(r*h).sum(axis=1)[:,None],axis=0)
        return lam.sum(),grad
    flat=np.ones(d)/d
    sine=2*np.sin(pi*np.arange(1,d+1)/(d+1))**2/(d+1)
    if len(A)==0:
        return flat,0.,0.,0.,0.
    def objective(w):
        y,g=calc(w)
        return -y,-g
    res=minimize(objective,flat,method="SLSQP",jac=True,
                 constraints=[dict(type="eq",fun=lambda w: w.sum()-1,jac=lambda w: np.ones(d))],
                 bounds=[(1e-7,1.)]*d,options=dict(ftol=1e-14,maxiter=100))
    b=res.x/res.x.sum()
    v,g=calc(b)
    assert res.success and abs(g@b-v)<1e-10 and v<=1-1/d+1e-10
    assert g.max()-v<2e-6
    return b,v,calc(flat)[0],calc(sine)[0],max(0.,g.max()-v)


def direct(p,m,b,M):
    # Work on each of the individual pulse spaces instead of combining
    # equivalent configurations at a given total energy.
    n,d=len(p),len(b)
    x=np.ones(1)
    energy=np.zeros(1)
    for _ in range(m):
        x=np.kron(x,np.sqrt(p))
        energy=np.add.outer(energy,np.arange(n)).ravel()
    assert M>energy.max()+d-1
    phase=np.exp(-2j*pi*np.outer(np.arange(M),energy)/M)
    wave=phase*x
    common=wave.T@wave.conj()/M
    rho=np.outer(x,x)
    diff=rho-common
    def average(z):
        # Average over common shifts on signal AND clock.
        h=np.add.outer(energy,np.arange(d)).ravel()
        k=np.exp(-2j*pi*np.arange(M)*(1/M))
        delta=(h[:,None]-h).astype(int)
        return z*np.mean(k[:,None]**np.arange(-int(max(h)),int(max(h))+1),axis=0)[delta+int(max(h))]
    pure=np.sqrt(b)
    op=average(np.kron(diff,np.outer(pure,pure)))
    value=np.sum(abs(np.linalg.eigvalsh(op)))/2
    assert np.linalg.norm(average(np.kron(diff,np.diag(b))))<1e-10
    hdist=.5*sum(abs(np.linalg.eigvalsh(common-np.diag(x*x))))
    return value,hdist


def run():
    p=np.array([int(t["straight"])**2+int(t["side"])**2 for t in read("gateclock-target")],dtype=float)
    p/=p.sum()
    data=[]
    checks=[]
    weights=[]
    for name,w in [("nine tones",p),("even only",np.array([.5,0.,.5]))]:
        for m in (1,2,4,8,16,32,64,128,256,512):
            P=convolve(w,m)
            removed=sum(P[P<1e-25])
            P[P<1e-25]=0
            P/=sum(P)
            assert removed<1e-20
            for d in (1,2,3,5):
                b,v,flat,sine,gap=optimize(P,d)
                if d==2:
                    assert abs(v-.5*np.sqrt(P[1:]*P[:-1]).sum())<1e-10
                k=d if name=="nine tones" else (d+1)//2
                assert v<=1-1/k+1e-10
                data.append(dict(name=name,m=m,d=d,optimum=v,flat=flat,sine=sine,
                                 ceiling=1-1/k,success=.5+.5*v,gradient_gap=gap,tail=removed))
                weights.append(dict(name=name,m=m,d=d,weights=" ".join(f"{x:.12g}" for x in b)))
                if m<=2:
                    for M in (32,64):
                        other,h=direct(w,m,b,M)
                        assert abs(v-other)<1e-9
                        checks.append(dict(name=name,m=m,d=d,M=M,error=abs(v-other),fresh_vs_shared=h))
    print(max(r["gradient_gap"] for r in data),max(r["error"] for r in checks))
    save("morepulses-data",data)
    save("morepulses-grid",checks)
    save("morepulses-clocks",weights)


if __name__=="__main__":
    run()
