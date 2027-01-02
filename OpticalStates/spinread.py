"""52R. Exact spin readout on a relative rotation, with no period imposed on the center."""
import numpy as np
from scipy.linalg import expm
from scipy.stats import binom
from scipy.special import roots_legendre,eval_jacobi
from common import save


def rotation(N,t):
    k=np.arange(1,N+1)
    A=np.diag(np.sqrt(k*(N+1-k)),1)
    return expm((A-A.T)*np.arccos(np.sqrt(t)))


def average(N,order,count,mode):
    m=N-2*np.arange(N+1)
    u=2*np.pi*np.arange(count)/count
    ph=np.exp(1j*np.outer(u,m+(2 if mode=="reverse" else -2)))
    x,w=roots_legendre(order)
    mat=np.zeros((N+1,N+1),complex)
    # Linear operations let us integrate the two phase grids separately.
    for t,d in zip((1+x)/2,w/2):
        R=rotation(N,t)
        B=(R[:,:,None]*ph.T[None,:,:]).mean(axis=2)
        B=(ph[:,:,None]*B[None,:,:]).mean(axis=0)
        mat+=d*(1 if mode=="flat" else 2*t)*B
    return (mat+mat.conj().T)/2


def run():
    rng=np.random.default_rng(5218)
    rows=[]
    for N in [*range(13),23,34]:
        y=rng.normal(size=N+1)+1j*rng.normal(size=N+1)
        y/=np.linalg.norm(y)
        for mode in ["weighted","flat","reverse"]:
            H=average(N,22,41,mode)
            target=np.zeros_like(H)
            if N==2:
                target[-1 if mode=="reverse" else 0,-1 if mode=="reverse" else 0]=2/3
            err=np.linalg.norm(H-target,ord=2)
            if mode!="flat":
                assert err<1e-9
            rows.append(dict(N=N,mode=mode,low=float(np.linalg.eigvalsh(H)[0]),
                             high=float(np.linalg.eigvalsh(H)[-1]),error=float(err),
                             first=float(H[0,0].real),state=float(np.vdot(y,H@y).real)))
    save("spinread-data",rows)
    checks=[]
    for n,a,c in [(4,3,4),(8,3,41),(12,3,41),(12,22,4),(34,22,41),(34,34,73)]:
        checks.append(dict(N=n,radial=a,phase=c,error=float(np.linalg.norm(average(n,a,c,"weighted"),2))))
    save("spinread-grid",checks)
    samples=[]
    for k in [0,1,2,6]:
        # Magnetic weight one in spin k+1. First draw a splitter, then a bit.
        m=60000
        t=np.sqrt(rng.random(m))
        P=(1+t*eval_jacobi(k,0,2,2*t-1))/2
        bits=rng.random(m)<P
        p=5/6 if k==0 else .5
        z=(bits.mean()-p)/np.sqrt(p*(1-p)/m)
        samples.append(dict(spin=k+1,n=m,bright=int(bits.sum()),rate=bits.mean(),predicted=p,z=z))
    save("spinread-sample",samples)
    M=6000
    null=.8+.003
    alt=5/6-.003
    cut=int(binom.isf(.025,M,null))+1
    power=dict(launches=M,threshold=cut,null=null,size=binom.sf(cut-1,M,null),
               alternative=alt,power=binom.sf(cut-1,M,alt))
    save("spinread-power",[power])
    print(max(r["error"] for r in rows if r["mode"]!="flat"),power)
    print(checks,max(abs(r["z"]) for r in samples))


if __name__=="__main__":
    run()
