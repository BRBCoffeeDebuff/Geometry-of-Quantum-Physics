"""Positive-harmonic time gate. Two Galerkin spaces and a separate analytic cap."""
import numpy as np
from scipy.linalg import matmul_toeplitz, toeplitz
from scipy.sparse.linalg import LinearOperator, eigsh
from scipy.special import roots_legendre
from common import save

COEF=7/12+np.pi**2/36


def leading(column):
    n=len(column)
    def mv(v):
        return matmul_toeplitz((column,column.conj()),v)
    op=LinearOperator((n,n),matvec=mv,dtype=column.dtype)
    value,vec=eigsh(op,k=1,which="LA",tol=2e-14,v0=np.ones(n))
    assert np.linalg.norm(mv(vec[:,0])-value[0]*vec[:,0])<1e-10
    return value[0]


def gate(a,N):
    # The positive-harmonic matrix before the orbital constraint.
    return a*np.sinc(a*np.arange(N))


def spectrum(a,N):
    c=gate(a,N)
    d=1/np.sqrt(np.arange(1,N+1))
    def mv(v):
        return d*matmul_toeplitz((c,c),v*d)
    op=LinearOperator((N,N),matvec=mv,dtype=float)
    values,vec=eigsh(op,k=1,which="LA",tol=3e-14,v0=d)
    v=vec[:,0]
    assert np.linalg.norm(mv(v)-values[0]*v)<1e-11
    energy=np.arange(1,N+1)@(v*v)
    assert energy*values[0]<=1+1e-9
    return dict(lower=values[0],upper=min(1.,values[0]+1/(N+1)),
                P_one=(d*v)@(d*v),mean_grade=energy)


def scaled_time(a,M,real=False):
    # Cell averages of the complex logarithm. Integrate -log|x-y| exactly.
    j=np.arange(M,dtype=float)
    def primitive(x):
        t=np.where(x==0,1.,abs(x))
        return x*x*(.75-.5*np.log(t))
    L=-np.log(2*np.pi*a)
    log_avg=primitive(j-1)-2*primitive(j)+primitive(j+1)+np.log(M)
    smooth=np.zeros(M)
    x,w=roots_legendre(4)
    for s,u in zip(x,w):
        for t,v in zip(x,w):
            smooth-=u*v/4*np.log(np.sinc(a*(j+(s-t)/2)/M))
    col=(L+log_avg+smooth)/M
    if not real:
        col=col-1j*np.pi*(.5*np.sign(j)-a*j/M)/M
    return leading(col)


def readouts(rng):
    rows=[]
    for a in (1/16,.037,.5):
        n=32
        d=1/np.sqrt(np.arange(1,n+1))
        raw=toeplitz(gate(a,n))*np.outer(d,d)
        canonical=np.linalg.eigvalsh(raw)[-1]
        for rank in (1,2,4,8,16,32):
            best=0.
            for _ in range(16):
                b=rng.normal(size=(n,rank))+1j*rng.normal(size=(n,rank))
                b/=np.linalg.norm(b,axis=1,keepdims=True)
                best=max(best,np.linalg.eigvalsh(raw*(b @ b.conj().T))[-1])
            assert best<=canonical+1e-12
            rows.append(dict(width=a,rank=rank,best=best,canonical=canonical))
    save("arc-readout",rows)


def main():
    rows=[]
    for a in (1.,.5,.25,.125,.0625,.037,.015625,.0078125):
        for n in (32,128,512,2048,8192):
            row=spectrum(a,n)
            rows.append(dict(width=a,N=n,**row))
    save("arc-spectrum",rows)
    time_rows=[]
    for row in rows:
        if row["N"]!=8192 or row["width"]==1:
            continue
        a=row["width"]
        for m in (16,64,256,1024):
            approx=a*scaled_time(a,m)
            time_rows.append(dict(width=a,cells=m,value=approx,real_only=a*scaled_time(a,m,True),
                   lower=row["lower"],upper=row["upper"]))
        assert row["lower"]-2e-5<approx<row["upper"]+2e-5
    save("arc-time",time_rows)
    asym=[]
    for L in (2,4,8,16,32,64,128,256,512):
        a=np.exp(-L)/(2*np.pi)
        for m in (64,256,1024):
            z=scaled_time(a,m)
            r=scaled_time(a,m,True)
            asym.append(dict(L=L,width=a,cells=m,scaled=z,
                      second=z-L,third=(z-L-1.5)*L,limit=COEF,
                      third_real=(r-L-1.5)*L,real_limit=COEF-np.pi**2/12))
    save("arc-asymptotic",asym)
    curves=[]
    for a in np.geomspace(1/2048,.5,61):
        z=spectrum(a,4096)
        curves.append(dict(width=a,**z,time=a*scaled_time(a,256),
                           uniform=a,free=leading(gate(a,16))))
    save("arc-data",curves)
    rng=np.random.default_rng(3218000)
    readouts(rng)
    a=1/16
    t=2048
    direct=np.sum(toeplitz(gate(a,16)))/16
    bias=.02
    cap=.194
    threshold=cap+.06
    result=rng.binomial(t,.8*direct)
    save("arc-test",[dict(width=a,n=t,analytic_cap=cap,threshold=threshold,
                         direct=direct,measured=.8*direct,events=int(result),
                         null_risk=np.exp(-2*t*.04**2),
                         miss=np.exp(-2*t*(.8*direct-bias-threshold)**2))])


if __name__=="__main__":
    main()
