"""Four single-reader tests of a jointly encoded history and qubit."""
import numpy as np
from scipy.linalg import block_diag
from common import save
from tworeadings import extra

Z=np.diag([1.,-1.])
X=np.array([[0.,1.],[1.,0.]])
I=np.eye(2)


def axis(t):
    return Z*np.cos(t)+X*np.sin(t)


def s(h,b,j):
    M=axis(np.pi*(-1/12+j/2))
    return X@M@X if h*b else M


def lift(M):
    l,v=np.linalg.eigh(M)
    assert max(abs(l))<1+1e-10
    C=(v*np.sqrt(np.maximum(0,1-l**2)))@v.conj().T
    U=np.block([[M,C],[C,-M]])
    assert np.max(abs(U@U-np.eye(len(U))))<1e-10
    return U


def send(K,rho):
    return sum(A@rho@A.conj().T for A in K)


def inspect(channels,obs,store=False):
    d=len(obs[0])
    avg=[send(K,I/2) for K in channels]
    D=np.abs(np.linalg.eigvalsh(avg[0]-avg[1])).sum()/2
    W=np.eye(2*d)
    for i in (0,1,3,2):
        W=W@lift(obs[i])
    mark=np.trace(W[:d,:d]@(avg[0]-avg[1])).real/2
    rows=[]
    loss=[]
    for h,K in enumerate(channels):
        assert np.max(abs(sum(A.conj().T@A for A in K)-I))<1e-11
        for i,O in enumerate(obs):
            b,j=divmod(i,2)
            S=s(h,b,j)
            adj=sum(A.conj().T@O@A for A in K)
            overlap=np.trace(adj@S).real/2
            sample=[]
            for t in range(0,12,3):
                R=axis(t*np.pi/6)
                rho=send(K,(I+R)/2)
                pred=np.trace(S@R).real/2
                actual=np.trace(O@rho).real
                sample.append(2*pred*actual)
                if store:
                    initial=(t-h)%12
                    final=(-3*j-b)%12
                    check=extra((initial,h,b,0,0,0,0,0,0,final))
                    assert abs(actual-pred)<1e-10 and abs(actual-check)<1e-10
                    rows.append(dict(input_tick=t,h=h,initial=initial,first=h,second=b,final=final,expected=pred,observed=actual))
            assert abs(overlap-np.mean(sample))<1e-10
            loss.append(1-overlap)
    if store:
        save("turnprogram-settings",rows)
    eps=max(0,np.mean(loss))
    assert 1-16*eps<=mark+1e-9 and abs(mark)<=D+1e-9
    return dict(score=1-eps,lower=max(0,1-16*eps),product=mark,distance=D)


def make(tag):
    return [[np.kron(np.array([np.cos(t),np.sin(t)])[:,None],I)] for t in (tag,np.pi/2-tag)]


def readout():
    return [block_diag(s(0,b,j),s(1,b,j)) for b in (0,1) for j in (0,1)]


def main():
    rng=np.random.default_rng(54005)
    ideal=inspect(make(0),readout(),True)
    assert abs(ideal["lower"]-1)<1e-10
    curve=[]
    for r in np.linspace(0,np.pi/4,201):
        row=inspect(make(r),readout())
        assert abs(row["distance"]-np.cos(2*r))<1e-10
        assert abs(row["score"]-(1-.5*np.sin(r)**2))<1e-10
        curve.append(dict(angle=r,**row))
    save("turnprogram-data",curve)
    # Include the unmarked comparator and private environmental noise.
    tests=[]
    for p in (0.,.001,.01,.1,.5,1.):
        flag=make(0)
        naive=[[flag[0][0]] for _ in range(2)]
        tests.append(dict(type="no mark",p=p,dim=4,**inspect(naive,[v*(1-p) for v in readout()])))
        for d in (4,5,9):
            embed=np.linalg.qr(rng.normal(size=(d,4))+1j*rng.normal(size=(d,4)))[0]
            base=[embed@q[0] for q in flag]
            for kind in ("unsharp","private","both"):
                E=0 if kind=="unsharp" else p
                O=0 if kind=="private" else p
                K=[]
                for h in range(2):
                    V=np.linalg.qr(rng.normal(size=(3*d,2))+1j*rng.normal(size=(3*d,2)))[0]
                    K.append([base[h]*np.sqrt(1-E),*list(np.sqrt(E)*V.reshape(3,d,2))])
                obs=[(1-O)*embed@T@embed.conj().T for T in readout()]
                tests.append(dict(type=kind,p=p,dim=d,**inspect(K,obs)))
    save("turnprogram-noise",tests)
    # An untrusted source sends a four-valued label. The two vertical states
    # are shared. A purely classical six-symbol output suffices.
    rows=[]
    mu=np.zeros((2,6))
    for h in range(2):
        for k in range(4):
            label=k//2 if k%2 else 2+2*h+k//2
            mu[h,label]+=.25
            for b in (0,1):
                for j in (0,1):
                    R=axis(k*np.pi/2)
                    x=(-1)**(label%2)
                    response=x*(s(0,b,j)[0,1] if label<2 else s((label-2)//2,b,j)[0,0])
                    assert abs(response-np.trace(s(h,b,j)@R)/2)<1e-10
        rows.append(dict(h=h,**{f"symbol_{k}":v for k,v in enumerate(mu[h])}))
    assert np.abs(mu[0]-mu[1]).sum()/2==.5
    save("turnprogram-labels",rows)
    h=np.sqrt(8*np.log(100)/2**24)+.0005
    print("ideal",ideal,"radius",h,"protected D",1-32*h)


if __name__=="__main__":
    main()
