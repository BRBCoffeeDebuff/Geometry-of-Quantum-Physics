"""53U. Drives at definite energy, common unknown time origin, fixed train length."""
from math import sqrt
from itertools import product
import numpy as np
from scipy.optimize import brentq
from common import read,save


def target():
    w=[int(t["side"])**2+int(t["straight"])**2 for t in read("gateclock-target")]
    return w,np.array(w,dtype=float)/sum(w)


def transitions(p,J,H):
    k=np.arange(-H,J+1)
    r=len(p)//2
    return np.pad(p,(len(k),len(k)))[len(k)+r+k[None,:]-k[:,None]]


def forward(p,J,H,ns):
    # Energy paid in shifts. Track paths that have already failed separately
    # so very small return probabilities are not subtraction errors.
    r=len(p)//2
    s=np.zeros(J+H+1)
    s[H]=1.
    out=np.zeros_like(s)
    for i in range(1,max(ns)+1):
        ext=np.convolve(s,p)
        s=ext[r:r+len(s)].copy()
        ext[r:r+len(s)]=0
        out=np.convolve(out,p)
        a=(i-1)*r
        out[a:a+len(ext)]+=ext
        if i in ns:
            b=out[i*r:i*r+len(s)]
            yield i,s.copy(),b.copy()


def trace(a,b,q):
    # All sectors without good support contribute their full ideal trace.
    return .5*(max(0.,1-sum(a)-sum(b))+np.hypot(q-a+b,2*np.sqrt(a*b)).sum())


def best(a,b):
    # b has already exited at some prefix. It can land on a legal final tone.
    S=a.sum()
    assert S>0
    if (a*b).sum()==0:
        return a/S
    root=np.sqrt(a*b)
    def q(t):
        return np.maximum(0,a-b+t*root)
    upper=(max(0.,1-S)+sum(b))/root.sum()+1.
    if q(0).sum()>=1:
        assert S>1-1e-11
        return a/S
    t=brentq(lambda t: q(t).sum()-1,0,upper,xtol=1e-14)
    x=q(t)
    return x/x.sum()


def count(w,J,H,m):
    # Exact integer recurrence for every admissible prefix, including zero shifts.
    h=len(w)//2
    a=[int(i==0) for i in range(-H,J+1)]
    for _ in range(m):
        a=[sum(a[i+j-h]*v for j,v in enumerate(w) if 0<=i+j-h<len(a))
           for i in range(len(a))]
    Z=sum(w)**m
    return np.array([x/Z for x in a])


def rows():
    w,p=target()
    times=[1,2,3,4,8,16,32,64,128,256,512,1024,2048,4096]
    data=[]
    sectors=[]
    for J,H in [(2,2),(4,4),(8,8),(16,16),(3,7)]:
        K=transitions(p,J,H)
        L=K/K.sum(axis=1)[:,None]
        assert np.all(L>=K-1e-12) and np.max(abs(L.sum(axis=1)-1))<1e-12
        for m,a,b in forward(p,J,H,times):
            check=np.linalg.matrix_power(K,m)[H]
            err=max(abs(check-a))
            if m<=256:
                err=max(err,max(abs(a-count(w,J,H,m))))
            assert err<1e-10
            S=a.sum()
            q=best(a,b)
            D=trace(a,b,q)
            proj=trace(a,b,a/S)
            assert 1-S-1e-10<=D<=proj+1e-10 and proj<=sqrt(max(0.,1-S))+1e-9
            # Fixed local normalization. Sector overlaps are sums over common paths.
            R=np.linalg.matrix_power(L,m)[H]
            inner=np.linalg.matrix_power(np.sqrt(L*K),m)[H]
            same=(inner.sum())**2
            fixed=.5*(max(0.,1-S-sum(b))+np.sqrt(np.maximum(0,(a+b+R)**2-4*inner**2)).sum())
            assert same<=S+1e-10 and fixed>=D-1e-7
            data.append(dict(J=J,H=H,m=m,survival=S,exit=max(0.,1-S),
                             end_only=max(0.,1-S-sum(b)),reentry=sum(b),
                             optimal_trace=D,projected_trace=proj,improvement=max(0.,proj-D),
                             fidelity_for_trace=(np.sqrt(q*a).sum())**2,fixed_F=same,fixed_D=fixed,error=err))
            if (J,H,m) in [(4,4,64),(8,8,256),(3,7,64)]:
                for i in range(len(a)):
                    sectors.append(dict(J=J,H=H,m=m,k=i-H,legal=a[i],returned=b[i],
                                        projected=a[i]/S,optimal=q[i]))
    save("energywalk-data",data)
    save("energywalk-sectors",sectors)


def check(p,J,H,m,name):
    # Collapse each known direction within a tone to a single optical basis state.
    # Build an isometry step by step and diagonalize the whole train state.
    r=len(p)//2
    a,b=next(forward(p,J,H,[m]))[1:]
    q=best(a,b)
    K=transitions(p,J,H)
    h=[np.divide(q,a,out=np.zeros_like(q),where=a>0)]
    for _ in range(m):
        h.append(K@h[-1])
    assert abs(h[-1][H]-1)<1e-10
    X=np.zeros((1,len(a)))
    X[0,H]=1.
    for step in range(m,0,-1):
        W=np.zeros((len(a),len(p),len(a)))
        for i in range(len(a)):
            if h[step][i]==0:
                W[i,r,i]=1.
                continue
            for j in range(len(p)):
                k=i+j-r
                if 0<=k<len(a):
                    W[i,j,k]=sqrt(p[j]*h[step-1][k]/h[step][i])
        flat=W.reshape(len(a),-1)
        assert np.max(abs(flat@flat.T-np.eye(len(a))))<1e-10
        X=(X@flat).reshape(-1,len(a))
    paths=np.array(list(product(range(len(p)),repeat=m)))
    steps=np.cumsum(paths-r,axis=1)
    totals=steps[:,-1]
    legal=np.all((steps>=-H)&(steps<=J),axis=1)
    amp=np.sqrt(np.prod(p[paths],axis=1))
    T=np.outer(amp,amp)*(totals[:,None]==totals)
    R=X@X.T
    D=.5*sum(abs(np.linalg.eigvalsh(T-R)))
    F=sum(np.linalg.svd(X.T@(amp[:,None]*(totals[:,None]==np.unique(totals))),compute_uv=False))**2
    proj=T*legal[:,None]*legal
    proj/=np.trace(proj)
    err=max(abs(D-trace(a,b,q)),abs(np.trace(R)-1),abs(np.trace(T)-1),
            abs(amp[legal]@amp[legal]-sum(a)),abs(F-np.sqrt(q*a).sum()**2),
            abs(.5*sum(abs(np.linalg.eigvalsh(T-proj)))-trace(a,b,a/a.sum())))
    assert err<1e-9
    return dict(name=name,m=m,J=J,H=H,exit=1-sum(a),returned=sum(b),
                best=D,projected=trace(a,b,a/a.sum()),fidelity=F,error=err)


if __name__=="__main__":
    rows()
    data=[check(np.array(w,dtype=float)/sum(w),J,H,m,name) for name,w,J,H,m in [
        ("one returning excursion",[1,2,1],0,1,2),
        ("nearest",[1,0,1],1,1,5),
        ("drift",[1,2,4],1,2,5),
        ("skipped steps",[1,0,3,0,1],2,2,3),
        ("constant",[0,1,0],0,0,4),
        ("nine tones",target()[0],3,7,3)]]
    save("energywalk-small",data)
    print(data[0],max(t["error"] for t in data))
