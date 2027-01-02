"""53I. Ordered ports with exact complement isolation."""
from math import sqrt,ceil,log
import numpy as np
from scipy.stats import binom
from common import save


def phases(m,L):
    # Every allowed phase tuple, one indicator variable per port and phase.
    x=np.indices((L,)*(m-1)).reshape(m-1,-1).T
    x=np.column_stack((x,-x.sum(axis=1)%L))
    Z=np.eye(L)[x].reshape(len(x),m*L)
    rank=int(np.linalg.matrix_rank(Z))
    # Independent Fourier method: restrictions of a one-port frequency to sum zero.
    k=np.vstack((np.eye(m-1,dtype=int),-np.ones((1,m-1),int)))
    rows={tuple((a*r)%L) for a in range(L) for r in k}
    assert rank==len(rows)
    return dict(m=m,L=L,tuples=len(x),dimension=m*L,rank=rank,
                freedom=m*L-rank,constants=m-1)


def su(U):
    U=U.copy()
    U[0]*=np.linalg.det(U).conjugate()
    return U


def mixer(m,rng):
    return su(np.linalg.qr(rng.normal(size=(m,m))+1j*rng.normal(size=(m,m)))[0])


def compare(m,e,alpha,rng):
    # Split the allowance between coherent tilt and constant offset.
    C=2*alpha*e
    c=np.zeros(m)
    c[:2]=C/2
    d=e-C/2
    x=np.eye(m)[0]
    v=mixer(m-1,rng)[:,0]
    y=np.r_[sqrt(1-C-d),sqrt(d)*v]
    T=np.outer(y,y.conj())
    X=np.outer(x,x)
    def reader(U):
        return abs(U@y)**2+c
    cal=np.mean([1-reader(U)[k] for k,U in enumerate((np.eye(m),
            su(np.roll(np.eye(m,dtype=complex),1,axis=0))))])
    assert abs(cal-e)<1e-9
    # Eigenbasis attains the trace distance for the normalized source alone.
    _,B=np.linalg.eigh(T/(1-C)-X)
    U=su(B.conj().T)
    tv=lambda M:.5*sum(abs(reader(M)-abs(M@x)**2))
    V=mixer(m,rng)
    A=np.eye(m,dtype=complex)
    A[1:,1:]=mixer(m-1,rng)
    change=abs(reader(A@V)[0]-reader(V)[0])
    err=max(tv(U),tv(V))
    bound=C+sqrt((1-C)*d)
    assert change<1e-9 and err<=bound+1e-9 and bound<=sqrt(e)+1e-9
    if alpha==0:
        assert abs(tv(U)-sqrt(e))<1e-9
    return dict(m=m,e=e,C=C,d=d,mean_error=cal,variation=tv(U),
                random=tv(V),isolation=change,bound=bound,limit=sqrt(e))


def main():
    rng=np.random.default_rng(5309)
    save("isolatedport-phases",[phases(m,L) for m in (2,3,4,7)
                               for L in ((2,3,5,9) if m<7 else (2,3,4))])
    t=[compare(m,e,a,rng) for m in (3,4,8,7) for e in (.0001,.001,.01,.03,.0625)
       for a in (0.,.2,.5,.9,1.)]
    save("isolatedport-data",t)
    out=[]
    for f in np.linspace(0,1,51):
        y=np.array([sqrt(.7),sqrt(.3),0])
        c,s=sqrt(1-f),sqrt(f)
        V=np.array([[1,0,0],[0,c,-s],[0,s,c]])
        p=(V@y)**2
        z=p*p
        out.append(dict(split=f,ordinary=p[0],fourth=z[0]/z.sum(),
                        unnormalized=z[0],miss=1-z.sum(),bias=.2+.8*p[0]))
    save("isolatedport-controls",out)
    N=5000
    k=ceil(N*(.01+sqrt(log(40)/N)))
    x=np.arange(N+1)
    p=out[0]["fourth"]+.005
    q=out[25]["fourth"]-.005
    miss=float(binom.pmf(x,N,p)@binom.cdf(x+k-1,N,q))
    row=dict(n=N,k=k,first=p,second=q,bound=np.exp(-N*(k/N-.01)**2),miss=miss)
    save("isolatedport-power",[row])
    print(row,max(abs(a["variation"]-a["limit"]) for a in t if not a["C"]))


if __name__=="__main__":
    main()
