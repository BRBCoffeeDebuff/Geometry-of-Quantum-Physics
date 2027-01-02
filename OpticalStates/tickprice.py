"""Mean generator of a scalar silent contraction, using angular units and L=1."""
import numpy as np
from scipy.integrate import quad
from common import save

P=2*np.pi


def rule(N,r,phi):
    # Boundary phase of z^N (z-a)/(1-conjugate(a) z), anchored at z=1.
    def F(x):
        return x+2*np.arctan2(r*np.sin(x),1-r*np.cos(x))
    target=P*np.arange(1,N+1)
    lo=np.zeros(N)
    hi=np.full(N,P)
    for _ in range(57):
        x=(lo+hi)/2
        left=N*x+F(x-phi)-F(-phi)<target
        lo=np.where(left,x,lo)
        hi=np.where(left,hi,x)
    x=np.r_[0.,(hi+lo)/2]
    w=1/(1+N*((1-r)**2+4*r*np.sin((x-phi)/2)**2)/(1-r*r))
    return x,w


def direct(N,a):
    b=np.sqrt(1-abs(a)**2)
    eta=(1-a)/(1-np.conj(a)) if a!=1 else 1.
    U=np.zeros((N+1,N+1),complex)
    U[0,0],U[1,0],U[0,N],U[1,N]=a,b,eta*b,-eta*np.conj(a)
    U[2:,1:N]=np.eye(N-1)
    v=np.eye(N+1)[0]
    err=np.linalg.norm(U.conj().T@U-np.eye(N+1))
    for k in range(1,N+1):
        v=U@v
        law=np.r_[abs(a)**(2*k),b*b*abs(a)**(2*np.arange(k-1,-1,-1)),np.zeros(N-k)]
        err=max(err,abs(v[0]-a**k),np.max(abs(abs(v)**2-law)))
    recurrence=abs((U@v)[0]-a**(N+1))
    e,V=np.linalg.eig(U)
    y=(-np.angle(e))%P
    y[abs(e-1)<1.e-10]=0.
    return y@(abs(V[0])**2),err,recurrence


def run(N,gamma,mode):
    r=np.exp(-gamma/(2*N))
    phi=0. if mode=="fixed" else np.arccos(r)
    a=r*np.exp(-1j*phi)
    x,w=rule(N,r,phi)
    err=max(abs(w@np.exp(-1j*k*x)-a**k) for k in set([0,1,2,N//2,N-1,N]))
    inf=np.pi-2*np.arctan2(r*np.sin(phi),1-r*np.cos(phi))
    assert err<1.e-9 and w@x<=inf+1.e-9
    return dict(N=N,gamma=gamma,phase=mode,phi=phi,finite=w@x,infinite=inf,
                mean=N*(w@x),leading=2*np.sqrt(gamma*N),ratio=(w@x)/inf,moment=err)


def check(N,gamma,phase):
    r=np.exp(-gamma/(2*N))
    phi=phase*np.arccos(r)
    a=r*np.exp(-1j*phi)
    x,w=rule(N,r,phi)
    cost,err,after=direct(N,a)
    def density(t):
        return t*(1-r*r)/(P*((1-r)**2+4*r*np.sin((t-phi)/2)**2))
    val=quad(density,0,P,points=[phi],epsabs=1.e-12,epsrel=1.e-12)[0]
    integral=np.pi-2*np.arctan2(r*np.sin(phi),1-r*np.cos(phi))
    moments=max(abs(w@np.exp(-1j*k*x)-a**k) for k in range(N+1))
    assert max(abs(cost-w@x),err,moments,abs(val-integral))<1.e-9
    return dict(N=N,gamma=gamma,phase_multiple=phase,finite=w@x,direct_cost=cost,
                identity=err,moments=moments,after=after,integral_error=abs(val-integral))


rows=[run(2**k,g,m) for k in range(2,15) for g in (.25,1.,3.) for m in ("fixed","free")]
tests=[check(N,g,p) for N in (4,9,16,32,64) for g in (.25,1.,3.) for p in (0,.5,1,1.5)]
assert max(direct(16,1.))<1.e-12
save("tickprice-data",rows)
save("tickprice-checks",tests)
print(len(rows),len(tests),max(t["moment"] for t in rows))
print({k:max(abs(t[k]) for t in tests) for k in ("identity","moments","integral_error")})
print(max(abs(t["direct_cost"]-t["finite"]) for t in tests))
print(rows[-3])
