"""Predict full records by sending vacuum and filling its empty records."""
import numpy as np
from common import save


def measure(x,v,rule):
    # Signal rows, shared reference columns. Unitary gates are applied site by site.
    m=len(v)
    A=np.zeros((2**m,2**m),complex)
    for i,a in enumerate(x):
        A[2**i,2**np.arange(m)]=a*v
    if np.linalg.norm(x)==0:
        A[0,2**np.arange(m)]=v
    X=A.reshape((2,)*(2*m))
    for i in range(m):
        t=rule*(-1)**i
        U=np.eye(4)
        U[1:3,1:3]=[[np.cos(t),np.sin(t)],[-np.sin(t),np.cos(t)]]
        ax=(m-1-i,2*m-1-i)
        Y=np.moveaxis(X,ax,(0,1))
        X=np.moveaxis((U@Y.reshape(4,-1)).reshape(Y.shape),(0,1),ax)
    return (abs(X.reshape(A.shape))**2).sum(axis=1)


def records(x,v,mode):
    m=len(v)
    if mode in ("direct","alarm","favored","split","dead"):
        P=np.zeros(2**m)
        signals=np.array([False]*m)
        for j,w in enumerate(abs(x)**2):
            s=signals.copy()
            s[j]=True
            if mode=="dead":
                s[-1]=False
            P[int((2**np.arange(m))@s)]+=w
        if np.linalg.norm(x)==0:
            P[0]=1
        if mode in ("alarm","favored","split"):
            h=np.zeros(2**m)
            if mode=="split":
                h[3]=1
            elif mode=="favored":
                h[1]=1
            else:
                h[2**np.arange(m)]=abs(v)**2
            return .75*P+.25*h
        return P
    if mode=="joint":
        # Forbidden collective reader projects on v, otherwise reports site 1.
        P=np.zeros(2**m)
        if np.linalg.norm(x)==0:
            P[0]=1
        else:
            w=abs(np.vdot(v,x))**2
            P[2**np.arange(m)]=w*abs(v)**2
            P[1]+=1-w
        return P
    return measure(x,v,{"small":.009,"large":np.pi/4,"swap":np.pi/2}[mode])


def main():
    data=[]
    rng=np.random.default_rng(54026)
    for p in ([.5,.5],[1/3]*3,[.6,.3,.1],[.1,.25,.25,.4]):
        p=np.array(p)
        m=len(p)
        a=np.sqrt(p)
        masks=np.arange(2**m)
        n=np.array([int(i).bit_count() for i in masks])
        sig=2**np.arange(m)
        if m>=3:
            u=np.sqrt(p/(1-p))
            mu=np.linalg.eigvalsh(np.eye(m)+np.outer(u,u)-np.diag(u*u))[0]
            k=(2/mu-1)/min(p)
        y=rng.normal(size=m)+1j*rng.normal(size=m)
        for mode in ("direct","alarm","favored","split","dead","small","large","swap","joint"):
            base=records(a,a,mode)
            vac=records(a*0,a,mode)
            eps=base@(n-1)**2
            V=vac@np.maximum(0,n-1)
            for label,x in [("match",a),("last",np.eye(m)[-1]),("phase",a*(-1.)**np.arange(m)),
                            ("random",y/np.linalg.norm(y))]:
                P=records(x,a,mode)
                assert abs(P.sum()-1)<1e-9
                W=vac.copy()
                W[sig]+=W[0]*abs(x)**2
                W[0]=0
                err=np.linalg.norm(P-W,1)/2
                cap=""
                if m>=3 and mode!="joint":
                    cap=min(1.,2*(k*eps+V))
                    assert err<=cap+1e-9
                    if eps<1e-14:
                        assert V<1e-9 and err<1e-9
                if m==2 and mode=="large" and label=="phase":
                    assert eps<1e-9 and err>.45
                if mode=="joint" and label=="last":
                    assert eps<1e-9 and err>.4
                if mode=="dead" and label=="last":
                    assert abs(err-eps/p[-1])<1e-9
                if mode=="alarm" and label=="match":
                    assert np.linalg.norm(base[sig]-p)<1e-9
                data.append(dict(m=m,first_weight=p[0],mode=mode,probe=label,
                                 vacuum_first=vac[1],vacuum_silent=vac[0],vacuum_excess=V,
                                 reference_mse=eps,first_only=P[1],predicted=W[1],
                                 bad=P[n!=1].sum(),tv=err,bound=cap))
    save("vacuumvote-data",data)
    print([(q["mode"],q["first_only"],q["tv"]) for q in data if q["first_weight"]==.6 and q["probe"]=="last"])


if __name__=="__main__":
    main()
