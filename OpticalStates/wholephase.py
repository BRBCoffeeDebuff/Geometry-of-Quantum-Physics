"""49D. A common phase law for every output. Finite channel and circle tests."""
from math import pi,cos,sqrt,comb,ceil,exp,log
from itertools import product
import numpy as np
from scipy.optimize import linprog
from common import save


def limit(n):
    return .5/cos(pi/(n+2))


def sine(n):
    return np.sin((np.arange(n+1)+1)*pi/(n+2))


def mix(n):
    alpha=pi+(2*np.arange(n+2)+1)*pi/(n+2)
    w=(1+2*limit(n)*np.cos(alpha))/(n+2)
    assert min(w)>-1.e-12
    return alpha,w.clip(0)


def channel(n):
    s=sine(n)
    r=limit(n)
    b=np.array([comb(n,k)/2**n for k in range(n+1)])
    p=r*np.r_[s[1:],0.]/s
    assert min(p)>=-1.e-10 and max(p)<=1+1.e-10
    # p[0] is one analytically. Use a reflected copy for the second factor.
    left=np.sqrt(2*b[:-1]*p[:-1])
    right=left[::-1]
    K=np.zeros((n,n+1,2))
    j=np.arange(n)
    K[j,j,0]=left
    K[j,j+1,1]=right
    assert np.max(abs(np.einsum('kij,kil->jl',K,K)-np.eye(2)))<1.e-10
    return K


def equator(t):
    return np.array([1,np.exp(1j*t)])/sqrt(2)


def kron(xs):
    v=np.array([1.])
    for x in xs:v=np.kron(v,x)
    return v


def compare(n,rng):
    a,w=mix(n)
    K=channel(n)
    m=2**n
    V=np.zeros((m,n+1))
    for j in range(m):
        k=j.bit_count()
        V[j,k]=1/sqrt(comb(n,k))
    F=0.;P=0.;mass=0.
    for t in [0.,.245,2.104,5.198]:
        psi=(K@equator(t))@V.T
        R=psi.T@psi.conj()
        A=np.array([kron([equator(t+z)]*n) for z in a])
        S=(A.T*w)@A.conj()
        F=max(F,np.max(abs(R-S)))
        for settings in [[.713]*n,rng.uniform(0,2*pi,n)]:
            unit=kron([np.array([equator(p),equator(p+pi)]).conj() for p in settings])
            quantum=np.sum(abs(unit@psi.T)**2,axis=1)
            arrow=np.zeros(m)
            for z,c in zip(a,w):
                proj=np.cos(t+z-np.array(settings))
                arrow+=c*kron([np.array([1+x,1-x])/2 for x in proj])
            P=max(P,max(abs(quantum-arrow)))
            mass=max(mass,abs(sum(quantum)-1))
    assert max(F,P,mass)<1.e-8
    return dict(n=n,dimension=m,full_error=F,sign_error=P,mass_error=mass)


def circle(n,steps,shift):
    a=pi+2*pi*(np.arange(steps)+shift)/steps
    x=a[None,:]*np.arange(2,n+1)[:,None]
    M=np.vstack([np.ones(steps),np.cos(x),np.sin(x)])
    res=linprog(-np.cos(a),A_eq=M,b_eq=np.r_[1.,np.zeros(2*(n-1))],
                options={'primal_feasibility_tolerance':1.e-10,
                         'dual_feasibility_tolerance':1.e-10},method="highs")
    assert res.success,res.message
    return -res.fun


def spectrum(n):
    # Direct loss Laplacian for a wave of n+1 occupied times and zero ends.
    A=np.eye(n+1,k=1)+np.eye(n+1,k=-1)
    val,vec=np.linalg.eigh(.5*np.eye(n+1)-A/4)
    s=sine(n)/np.linalg.norm(sine(n))
    dot=abs(vec[:,0]@s)
    r=limit(n)
    assert max(abs(1-dot),abs(.5/(1-2*val[0])-r))<1.e-9
    low=np.linalg.eigvalsh(np.eye(n+1)+r*A)[0]
    wrong=np.linalg.eigvalsh(np.eye(n+1)+(r+.001)*A)[0]
    assert abs(low)<1.e-9 and wrong<-.0009
    a,w=mix(n)
    target=np.r_[1,r,np.zeros(n-1)]
    err=np.max(abs(np.exp(1j*np.outer(np.arange(n+1),a))@w-target))
    K=channel(n)
    f=K@equator(.643)
    q=f.T@f.conj()
    g=np.sqrt(np.arange(1,n+1)*np.arange(n,0,-1))
    one=2*np.real(np.sum(np.diag(q,-1)*g)*np.exp(-.643j))/n
    assert max(abs(one-r),err)<1.e-8
    free=(n+1)/(2*n) if n%2 else sqrt(n*(n+2))/(2*n)
    return dict(n=n,wave_loss=val[0],overlap=dot,arrow=r,matched=one,
                unrestricted=free,excess=r-.5,wrong_min=wrong,min_eig=low,mom_error=err)


def prefix(n,rng):
    # Test the permutation identity on unequal arrows, via explicit subset phases.
    from itertools import permutations,combinations
    z=np.exp(1j*rng.uniform(0,2*pi,n))
    u=np.array([np.r_[1,np.cumprod(z[list(p)])] for p in permutations(range(n))])
    T=u.conj().T@u/len(u)
    err=0.
    for k in range(1,n+1):
        b=np.mean([np.prod(z[list(s)]) for s in combinations(range(n),k)])
        err=max(err,np.max(abs(np.diag(T,k)-b)))
    assert err<1.e-8
    return dict(n=n,orders=len(u),perm_error=err,min_eig=np.linalg.eigvalsh(T)[0])


def probes(n):
    a,w=mix(n)
    rows=[]
    for size in (2,n+1,n+2,2*n+3):
        t=np.arange(size)*2*pi/size
        for source in ["linear","forbidden","two_basis"]:
            if source=="two_basis" and size!=2:continue
            z=np.zeros(n+1,complex)
            for k in range(1,n+1):
                ph=np.arange(2*n+1)*2*pi/(2*n+1)
                if source=="linear":
                    # Measure harmonic k by varying one common dial.
                    f=np.cos(t[:,None,None]+a[None,:,None]-ph[None,None,:])**k
                    prod=(f*w[None,:,None]).sum(1)
                else:
                    # Perfectly reproduce the input when supplied the hidden label.
                    prod=np.cos(t[:,None]-ph[None,:])**k
                z[k]=2**k*np.mean(prod*np.exp(1j*k*(ph[None,:]-t[:,None])))
            assert max(abs(z[2:]))<1.e-8 if source=="linear" else abs(z[-1]-1)<1.e-8
            # A legitimate response cos(t) aliases into order n if size=n+1.
            leak=abs(np.mean(np.exp(-1j*n*t)*np.cos(t)))
            if size==n+1:assert abs(leak-.5)<1.e-8
            if size>=n+2:assert leak<1.e-8
            rows.append(dict(n=n,probes=size,case=source,first=z[1].real,top=z[n].real,
                             linear_alias=leak))
    return rows


def main():
    rng=np.random.default_rng(4904)
    save("wholephase-full",[compare(n,rng) for n in range(1,8)])
    save("wholephase-gram",[prefix(n,rng) for n in range(2,8)])
    save("wholephase-data",[spectrum(n) for n in range(1,65)])
    rows=[]
    for n in [1,2,3,4,5,6,7,11,19,32]:
        for mult in [1,2,4,8]:
            m=mult*(n+2)
            for shift in [0.,.5]:
                r=circle(n,m,shift)
                exact=int((mult/2-shift).is_integer())
                assert r<=limit(n)+1.e-8
                if exact:assert abs(r-limit(n))<1.e-8
                rows.append(dict(n=n,directions=m,shift=shift,exact_nodes=exact,
                                 contrast=r,shortfall=limit(n)-r))
    save("wholephase-grid",rows)
    save("wholephase-probes",[q for n in range(2,8) for q in probes(n)])
    rows=[]
    for model,r in [("all",limit(3)),("pair",5/8)]:
        for alpha in [.01,.005]:
            lo=.9*r
            hi=.9*2/3
            g=(hi-lo)/2-.005
            trials=ceil(2*log(1/alpha)/g**2)
            rows.append(dict(model=model,alpha=alpha,lower=lo,upper=hi,cut=(lo+hi)/2,
                             n=trials,risk=exp(-trials*g**2/2)))
    save("wholephase-test",rows)


if __name__=="__main__":main()
