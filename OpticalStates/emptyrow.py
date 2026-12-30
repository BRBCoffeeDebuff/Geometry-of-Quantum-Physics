"""46B. Single-probe impostor and two-copy optical checks."""
from math import exp,sqrt,pi,factorial,comb
import numpy as np
from scipy.stats import poisson
from scipy.integrate import quad
from scipy.optimize import brentq
from common import save


def scan():
    a,b,c=2/3,sqrt(2)/3,1/3
    H=np.array([[0.,0.,b],[0.,a,0.],[b,0.,c]])
    def fake(t,ang):
        z=sqrt(t)*np.exp(1j*ang)
        v=np.array([1,z,z*z/sqrt(2)])*exp(-t/2)
        return np.vdot(v,H@v).real
    t0=brentq(lambda t:fake(t,0.)+exp(-t)-1,.2,1.4,xtol=1.e-14)
    mass=quad(lambda t:.5*(fake(t,0)+fake(t,pi/2)),0,np.inf,epsabs=1.e-13,epsrel=1.e-13)[0]
    assert abs(mass-1)<1.e-10 and abs(np.trace(H@H)-1)<1.e-12
    save("emptyrow-root",[dict(t=t0,blank=exp(-t0),success=1-exp(-t0),norm=np.trace(H@H),
             integral=mass,min_eigenvalue=np.linalg.eigvalsh(H)[0],first=fake(t0,0.))])
    rows=[]
    for u in (0.,.2,t0,1.7,4.2):
        for ang in np.linspace(0,2*pi,129):
            x=exp(-u)*(a*u+sqrt(2)*b*u*np.cos(2*ang)+.5*c*u*u)
            assert abs(fake(u,ang)-x)<1.e-10
            good=exp(-u-t0)*abs(np.expm1(sqrt(u*t0)*np.exp(1j*ang)))**2/(1-exp(-t0))
            rows.append(dict(u=u,angle=ang,fake=x,occupied=good,
                             diagonal=exp(-u)*(a*u+.5*c*u*u)))
    save("emptyrow-data",rows)
    return H,t0


def send(n,amp,phase=0.):
    # Propagate creation operators into n different slots. Keep histories
    # that may finish with one count per slot. Inputs before the beam network
    # contain amp copies of mode A and n-amp copies of B.
    A=np.ones(n)/sqrt(n)
    B=-np.exp(1j*(2*pi*np.arange(n)/n+phase))/sqrt(n)
    slots={0:1.}
    for j in range(n):
        new={}
        for mask,f in slots.items():
            for k,h in enumerate(A if j<amp else B):
                if mask & (1<<k):
                    continue
                key=mask | (1<<k)
                new[key]=new.get(key,0.)+f*h
        slots=new
    return slots[(1<<n)-1]/sqrt(factorial(amp)*factorial(n-amp))


def multi():
    rng=np.random.default_rng(4602)
    rows=[]
    for n in (2,3,4,5,7,8,10):
        for phase in (0.,.17,pi/n):
            amp=np.array([send(n,j,phase) for j in range(n+1)])
            eps=2*factorial(n)/n**n
            target=np.zeros(n+1,complex)
            target[n]=sqrt(eps/2)
            target[0]=-target[n]*np.exp(1j*n*phase)
            err=np.max(abs(amp-target))
            worst=0.
            for _ in range(40):
                X=rng.normal(size=(n+1,n+1))+1j*rng.normal(size=(n+1,n+1))
                H=(X+X.conj().T)/np.linalg.norm(X)
                prob=amp@(H*H[::-1,::-1])@amp.conj()
                formula=eps*(H[0,0]*H[n,n]-np.cos(n*phase)*abs(H[0,n])**2)
                worst=max(worst,abs(prob-formula))
            assert max(err,worst)<1.e-9
            rows.append(dict(n=n,phase=phase,yield_factor=eps,mixed_leak=max(abs(amp[1:-1])),
                             error=err,prob_error=worst))
    save("emptyrow-network",rows)


def splitter(m,n):
    # All normalized output amplitudes of a balanced two-port network.
    N=m+n
    return np.array([sqrt(factorial(k)*factorial(N-k)/factorial(m)/factorial(n)/2**N)*
             sum(comb(m,j)*comb(n,k-j)*(-1)**(n-k+j)
             for j in range(max(0,k-n),min(k,m)+1)) for k in range(N+1)])


def rate(H,eta,threshold=False,B=None):
    if B is None:
        B=H
    res=0.
    for n in range(2,2*len(H)-1):
        indices=range(max(0,n-len(H)+1),min(n,len(H)-1)+1)
        W=np.stack([splitter(j,n-j) for j in indices],axis=1)
        block=np.array([[H[j,k]*B[n-j,n-k] for k in indices] for j in indices])
        probs=np.diag(W@block@W.T).real
        def one(k):
            if k==0:
                return 0.
            if threshold:
                return 1-(1-eta)**k
            return k*eta*(1-eta)**(k-1)
        res+=sum(one(k)*one(n-k)*p for k,p in enumerate(probs))
    return res


def controls(H):
    x=np.array([1.,0.,1.])/sqrt(2)
    y=np.array([1.,0.,-1.])/sqrt(2)
    sig=np.outer(x,x)
    neg=np.outer(y,y)
    mix=np.diag(np.diag(sig))
    rows=[]
    for eta in (1.,.95,.9,.7,.45):
        for name,Z,B in [("formal",H,H),("formal_diagonal",np.diag(np.diag(H)),np.diag(np.diag(H))),
                         ("superposition",sig,sig),("mixture",mix,mix),("opposite",sig,neg)]:
            prob=rate(Z,eta,B=B)
            if name in ("superposition","mixture","opposite"):
                expected=eta**2/4*((1-eta)**2+dict(superposition=0,mixture=1,opposite=2)[name])
                assert abs(prob-expected)<1.e-10
            if eta==1.:
                assert abs(prob-(Z[0,0]*B[2,2]+Z[2,2]*B[0,0]-2*Z[0,2]*B[2,0])/2)<1.e-10
            rows.append(dict(case=name,eta=eta,one_each=prob,threshold=rate(Z,eta,True,B)))
    save("emptyrow-controls",rows)
    # One prospective comparison of known physical models with all paired trials.
    low=.9**2/4-.01
    high=.25*(.1**2+1-np.cos(.06))+.01
    cut=.102
    save("emptyrow-test",[dict(n=n,low=low,high=high,cut=cut,false=exp(-2*n*(low-cut)**2),
                  miss=exp(-2*n*(cut-high)**2)) for n in (230,260,280,300,350)])


def truncation(t0):
    rows=[]
    for t in (.1,t0,1.,3.,8.):
        for n in (1,2,3,4,6,8,10,12,16,24,32):
            p=exp(-t)
            r=sqrt(2*p*poisson.sf(n,t))/(1-p)
            rows.append(dict(t=t,order=n,tail=poisson.sf(n,t),r=r,
                 distance=2*r/sqrt(1+r*r),yield_factor=1 if n==1 else 2*factorial(n)/n**n))
    save("emptyrow-tail",rows)


if __name__=="__main__":
    H,t=scan()
    multi()
    controls(H)
    truncation(t)
