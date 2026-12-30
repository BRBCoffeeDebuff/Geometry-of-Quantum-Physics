"""53K. An endpoint, a traversing pulse, and the parity of two path queries."""
from math import pi,ceil,sqrt,log
import numpy as np
from scipy.linalg import expm
from scipy.integrate import quad_vec
from scipy.stats import binom
from common import save


def column(t,which):
    x=2*pi*t
    if which=="phase":
        return np.array([np.exp(1j*x),0.*x]).T
    a=dict(idle=0*x,forward=x,backward=-x,uneven=x+.8*np.sin(x))[which]
    return np.array([np.cos(a),np.sin(a)]).T


def pulse(which):
    # Independently integrate the coherence matrix.
    def kernel(t):
        y=column(t,which)
        return np.r_[y[0],y[1],np.outer(y,y.conj()).ravel()]
    ref,_=quad_vec(kernel,0.,1.,epsabs=1e-13,epsrel=1e-13)
    out=[]
    for n in (2,4,8,16,32,64,128):
        f=column(np.arange(n)/n,which)/np.sqrt(n)
        r=f.T@f.conj()
        b=f.sum(axis=0)/np.sqrt(n)
        h=np.fft.fft(f,axis=0,norm="ortho")
        mask=(np.arange(n)<n/4)[:,None]
        z=np.array([1.,0.])[None,:]/np.sqrt(n)
        diff=float(np.sum(abs((f-z)/2)**2))
        err=float(max(abs(np.r_[b,r.ravel()]-ref)))
        cross=max(abs(h[0]-b).max(),abs(h.T@h.conj()-r).max())
        if n>=32:
            assert max(err,cross)<1e-9
        out.append(dict(case=which,bins=n,port2=float(r[1,1].real),
                        timed=float(np.sum(abs((f[:,0]+f[:,1])*mask[:,0])**2)/2),
                        offdiag=float(r[0,1].real),overlap=float(abs(b[0])**2),
                        dark=diff,sidebands=float(np.sum(abs(h[1:])**2)),
                        error=err,parseval=cross))
    return out


def circuit(a):
    I=np.eye(2)
    X=I[::-1]
    K=np.array([[0.,-1.],[1.,0.]])
    U=np.kron(expm(a*K),I)
    C=np.kron(np.diag([1.,0.]),I)+np.kron(np.diag([0.,1.]),X)
    return U.T@C@U@C


def memory(a,rng):
    V=circuit(a)
    if a==0 or a==pi/2:
        P=np.eye(2)
        target=np.kron(P,P if a==0 else P[::-1])
        assert np.max(abs(V-target))<1e-9
    # Passive reference x paths x bit. Read the bit after coherent evolution.
    x=rng.normal(size=(2,2))+1j*rng.normal(size=(2,2))
    x/=np.linalg.norm(x)
    W=np.kron(np.eye(2),V)
    y=W@np.kron(x.ravel(),[1.,0.])
    Y=y.reshape(4,2)
    rho=Y@Y.conj().T
    match=np.vdot(x.ravel(),rho@x.ravel()).real
    p=sum(abs(Y[:,1])**2)
    if a==0 or a==pi/2:
        assert abs(match-1)<1e-9
    # No fresh blank. Feed a flagged bit on the next trial.
    z=(W@np.kron(x.ravel(),[0.,1.])).reshape(4,2)
    return dict(angle=a/pi,flag=p,match=match,reuse=sum(abs(z[:,1])**2),
                normerr=abs(1-float(np.vdot(y,y).real)))


def main():
    rows=[row for t in ("idle","forward","backward","phase","uneven") for row in pulse(t)]
    save("closedmixer-data",rows)
    rng=np.random.default_rng(5311)
    save("closedmixer-memory",[memory(a,rng) for a in [0.,pi/6,pi/4,pi/2]])
    save("closedmixer-time",[dict(t=t,forward=abs(sum(column(t,"forward")))**2/2,
                                  backward=abs(sum(column(t,"backward")))**2/2,
                                  second=abs(column(t,"forward")[1])**2)
                             for t in np.linspace(0.,1.,201)])
    N=1000
    diff=2*sqrt(.0001)+.01
    k=ceil(N*(diff+sqrt(log(40)/N)))
    r=np.arange(N+1)
    row=dict(n=N,difference=diff,threshold=k,bound=np.exp(-N*(k/N-diff)**2),
             miss=binom.pmf(r,N,.005)@binom.cdf(r+k-1,N,.245))
    save("closedmixer-power",[row])
    print(row,max(p["error"] for p in rows if p["bins"]>=32))


if __name__=="__main__":
    main()
