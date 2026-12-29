"""38T. Phase control of a free rotor. No input-dependent choice of angles."""
from math import pi, log, exp, ceil
import numpy as np
from numpy.polynomial import polynomial as poly
from scipy.linalg import eigh_tridiagonal
from scipy.integrate import solve_ivp
from common import save


def design(M,stable=True):
    """Complete U_{M-1}/M and peel off equatorial rotations."""
    assert M >= 2 and M % 2 == 0
    a,b=np.array([0.]),np.array([1.])
    for _ in range(1,M):
        a,b=b,poly.polysub(np.r_[0,2*b],a)
    P=b/M
    F,rem=poly.polydiv(poly.polysub([1],poly.polymul(P,P)[::2]),[1,-1])
    assert max(abs(rem))<1e-7
    if stable:
        # Use Chebyshev nodes in X instead of the ill-conditioned powers of X.
        from numpy.polynomial import chebyshev as cheb
        def values(t):
            x=np.sqrt((1+t)/2)
            u=np.sin(M*np.arccos(x))/(M*np.sqrt(1-x*x))
            return (1-u*u)/(1-x*x)
        z=(1+cheb.chebroots(cheb.chebinterpolate(values,M-2)))/2
    else:
        z=poly.polyroots(F)
    roots=z[z.imag>0]
    assert 2*len(roots)==M-2
    if stable:
        # Strip leading coefficients by orthogonality on interior nodes.
        t=np.arange(.5,M)*pi/M
        x=np.cos(t)
        a=np.sin(M*t)/(M*np.sin(t))
        b=np.sqrt(F[-1])*np.prod(x[:,None]**2-roots,axis=1)
        angles=[]
        for d in range(M-1,0,-1):
            r=(np.cos((d-1)*t)@b)/(np.cos(d*t)@a)
            u=np.exp(1j*np.angle(r))
            angles.append(np.angle(r))
            a,b=x*a+(1-x*x)*u.conjugate()*b,x*b-u*a
        return np.array(angles[::-1])
    Q=np.zeros(M-1,complex)
    Q[::2]=poly.polyfromroots(roots)*np.sqrt(F[-1])
    angles=[]
    for d in range(M-1,0,-1):
        phi=np.angle(Q[-1]/P[-1])
        angles.append(phi)
        u=np.exp(1j*phi)
        P,Q=(np.r_[0,P]+u.conjugate()*(np.r_[Q,0,0]-np.r_[0,0,Q]))[:d],(np.r_[0,Q]-u*P)[:d-1]
    return np.array(angles[::-1])


def pair(M,n,angles):
    c,s=np.cos(pi*n/M),1j*np.sin(pi*n/M)
    a,b=1,0
    for phi in angles:
        u=np.exp(1j*phi)
        a,b=c*a+s*u.conjugate()*b,c*b+s*u*a
    return a,b


def target(M,n):
    return np.exp(1j*np.pi*n*np.arange(1-M,M,2)/M).mean()


def ladder(M,n,g,angles,L=40,v=1.,gain=1.):
    k=np.arange(-L,L+2)
    lam=n*g*gain
    tau=pi/(g*M)
    w,U=eigh_tridiagonal(k*k-v*k,-lam*np.ones(len(k)-1))
    A=(U*np.exp(-1j*tau*w))@U.T
    a=np.zeros(len(k),complex)
    a[L]=1
    switches=0.
    for phi in angles:
        # Count both turning on and turning off at each phase jump.
        f=np.exp(1j*k*phi)
        def potential(b):
            return -2*lam*(np.exp(1j*phi)*np.vdot(b[1:],b[:-1])).real
        switches+=potential(a)
        a=f*(A@(f.conj()*a))
        switches-=potential(a)
    a*=np.exp(-1j*len(angles)*tau*k*v)
    p=abs(a)**2
    P,K=p@k,p@(k*k)
    drift=K-v*P-switches
    assert abs(p.sum()-1)<1e-10 and abs(drift)<1e-9
    return dict(blank=p[L],plus=p[L+1],minus=p[L-1],outside=p[:L].sum()+p[L+2:].sum(),
                mean=P,kinetic=K,switches=switches,work_error=drift,
                phase_plus=np.angle(a[L+1]) if p[L+1]>1e-12 else ''),a


def lab(M,n,g,angles,L,tol):
    # Free lab interaction picture, with the actual moving potential.
    k=np.arange(-L,L+2)
    tau=pi/(g*M)
    a=np.zeros(len(k),complex)
    a[L]=1
    count=0
    for j,phi in enumerate(angles):
        def rhs(t,a):
            v=np.exp(1j*np.diff(k*k)*t)*np.exp(1j*(phi-t))
            b=np.zeros_like(a)
            b[1:]=v*a[:-1]
            b[:-1]+=v.conj()*a[1:]
            return 1j*g*n*b
        sol=solve_ivp(rhs,(j*tau,(j+1)*tau),a,method="DOP853",rtol=tol,atol=tol/20)
        assert sol.success
        count+=len(sol.t)-1
        a=sol.y[:,-1]
    return count,a*np.exp(-1j*len(angles)*tau*k*k)


def run():
    data,phases,grid=[],[],[]
    for M in [2,4,6,8,12,16]:
        for mode in [False,True]:
            a=design(M,mode)
            err=max(abs(pair(M,x,a)[0]-target(M,x)) for x in np.linspace(0,M,200))
            if mode:
                assert err<1e-9
            for i,angle in enumerate(a,1):
                phases.append(dict(M=M,method="nodes" if mode else "powers",
                                   segment=i,radians=angle,blank_amplitude_error=err))
        for g in sorted(set([1/64,1/128,1/M**3]),reverse=True):
            for n in range(M+2):
                val,vec=ladder(M,n,g,a,64)
                p,b=pair(M,n,a)
                assert abs(abs(p)**2-int(n%M==0))<1e-10
                T=(M-1)*pi/(M*g)
                data.append(dict(M=M,g=g,n=n,duration=T,ideal_plus=abs(b)**2,
                    ideal_phase=np.angle(b*np.exp(-1j*T)) if abs(b)>1e-9 else '',
                    work_bound=n*(2*g*T+4*g*(M-1)),
                    probability_bound=min(1,4*(M-1)**2*(n*g)**2*(1+(pi*n/M)**2)),**val))
                assert val['kinetic']<=data[-1]['work_bound']+1e-9
                assert abs(val['plus']-abs(b)**2)<=data[-1]['probability_bound']+1e-9
                if n in (1,M-1,M,M+1) or M==4:
                    for L in [1,2,4,10,32,96]:
                        u,y=ladder(M,n,g,a,L)
                        grid.append(dict(M=M,n=n,g=g,L=L,plus=u['plus'],kinetic=u['kinetic'],
                                      plus_delta=abs(u['plus']-val['plus']),
                                      kinetic_delta=abs(u['kinetic']-val['kinetic'])))
                        if L==96:
                            assert max(grid[-1]['plus_delta'],grid[-1]['kinetic_delta'])<1e-9
    save('onehit-data',data)
    save('onehit-angles',phases)
    save('onehit-grid',grid)


def checks():
    M,g,n=4,1/64,2
    a=design(M)
    tests=[]
    for name,m,angles,v,scale in [('shaped',4,a,1.,1.),('square',2,[0.],1.,1.),
          ('flat',4,0*a,1.,1.),('reverse',4,-a,-1.,1.),('detuned',4,a,1.01,1.),
          ('high',4,a,1.,1.05),('low',4,a,1.,.95),('off',4,a,1.,0.)]:
        val,_=ladder(m,n,g,angles,64,v,scale)
        tests.append(dict(control=name,duration=len(angles)*pi/(g*m),**val))
    assert abs(tests[3]['minus']-tests[0]['plus'])<1e-10
    save('onehit-controls',tests)
    sweep=[]
    for num in range(6):
        for label,m,angles in [('shaped',4,a),('square',2,[0.]),('flat',4,0*a)]:
            val,vec=ladder(m,num,g,angles,64)
            sweep.append(dict(n=num,profile=label,**val))
    save('onehit-compare',sweep)
    p,q=tests[0]['plus'],tests[1]['plus']
    margin=(p-q)/2-.02
    assert margin>0
    N=ceil(log(100)/(2*margin**2))
    save('onehit-test',[dict(shaped=p,square=q,threshold=(p+q)/2,launches=N,
                             bias=.02,risk=exp(-2*N*margin**2))])
    runs=[]
    for M,n,g in [(4,2,1/64),(6,5,1/64),(8,2,1/64)]:
        a=design(M)
        L=6
        _,x=ladder(M,n,g,a,L)
        for tol in [1e-7,1e-10,1e-12]:
            steps,y=lab(M,n,g,a,L,tol)
            runs.append(dict(M=M,n=n,L=L,tolerance=tol,steps=steps,
                             state_delta=np.linalg.norm(x-y),
                             probability_delta=max(abs(abs(x)**2-abs(y)**2))))
        assert max(runs[-1]['state_delta'],runs[-1]['probability_delta'])<1e-9
    save('onehit-rk',runs)


if __name__=='__main__':
    run()
    checks()
