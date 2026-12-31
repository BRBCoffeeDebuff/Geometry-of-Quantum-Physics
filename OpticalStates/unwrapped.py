"""38Z. A periodic exchange on the line: one photon, no momentum postselection."""
from math import pi,log,ceil,exp,sqrt
from functools import lru_cache
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.integrate import solve_ivp,quad
from scipy.special import roots_legendre
from common import save


def evolve(q,g,L=16,scale=1.):
    k=np.arange(-L,2)
    n=1-k
    D=k*k+(2*q-1)*k
    c=-g*scale*np.sqrt(n[:-1])
    w,V=eigh_tridiagonal(D,c)
    z=V@(V[L]*np.exp(-1j*w*pi/(2*g)))
    p=abs(z)**2
    work=p@D
    residual=work+2*np.real(z[1:].conj()@(c*z[:-1]))
    assert abs(p.sum()-1)<1e-10 and abs(residual)<1e-9
    return z,work,residual


def pair(u):
    return np.sin(.5*pi*np.sqrt(1+u*u))**2/(1+u*u)


@lru_cache(None)
def nodes(M):
    return roots_legendre(M)


def integrate(g,kind,M=128,L=16):
    s,w=nodes(M)
    width={'scaled':g/4,'narrow':g**1.5}.get(kind,None)
    limit=.25 if width is None else min(.25,12*width)
    q=s*limit
    base=np.pi*2*q
    f=2*np.cos(base)
    deriv=-4*pi*np.sin(base)
    if kind=='uniform':
        f=np.full_like(q,sqrt(2))
    if width is not None:
        h=np.exp(-.25*(q/width)**2)
        deriv=h*(deriv-q*f/(2*width**2))
        f=f*h
    den=w@(f*f)
    a=w*f*f/den
    sigma=np.sqrt((w@(deriv**2))/den)
    wave=[evolve(x,g,L) for x in q]
    P=np.array([abs(z[-1])**2 for z,_,_ in wave])
    W=np.array([y for _,y,_ in wave])
    H=a@P
    u=q/g
    ideal=a@pair(u)
    E=a@(u**2/(1+u*u))
    R=sigma*g
    visible=kind!='uniform'
    return dict(density=kind,g=g,mesh=M,cut=L,probability=H,pair=ideal,
                phase_rms=sigma if visible else '',R=R if visible else '',
                normalized=H/g,work=a@W,
                concentration=E,lower=1/(sqrt(R*R+3)+R)**2 if visible else '',
                resource_error=R*sqrt(max(0,1-H)) if visible else '',
                work_check=max(abs(r) for _,_,r in wave))


def asymptote():
    # Change variables to remove the square-root singularity up to x=2.
    out=[]
    for tol in [1e-7,1e-10,1e-12]:
        near,e=quad(lambda t:(1-np.cos(pi*np.cosh(t)))/np.cosh(t),0,np.arccosh(2.),
                    epsabs=tol,epsrel=tol)
        far,d=quad(lambda x:1/(x*np.sqrt(x*x-1)),2,np.inf,weight='cos',wvar=pi,
                   epsabs=tol,limlst=100)
        out.append(dict(tolerance=tol,integral=near+pi/6-far,reported_error=e+d))
    save('unwrapped-limit',out)
    return out[-1]['integral']


def ode(q,g,L,tol):
    # Full tensor (integer shift times photon number). Known free rotation removed.
    k=np.arange(-L,2)
    N=np.arange(L+2)
    y=np.zeros((len(k),len(N)),complex)
    y[L,1]=1
    E=(q+k[:,None])**2+N
    diff=E[1:,:-1]-E[:-1,1:]
    def rhs(t,z):
        a=z.reshape(y.shape)
        v=np.exp(1j*t*diff)*np.sqrt(N[1:])
        b=np.zeros_like(a)
        b[1:,:-1]=v*a[:-1,1:]
        b[:-1,1:]+=v.conj()*a[1:,:-1]
        return 1j*g*b.ravel()
    T=pi/(2*g)
    sol=solve_ivp(rhs,(0,T),y.ravel(),method='DOP853',rtol=tol,atol=tol/20)
    u=sol.y[:,-1].reshape(y.shape)*np.exp(-1j*T*(E-1-q*q))
    assert sol.success
    return len(sol.t)-1,u[np.arange(len(k)),1-k]


def run():
    I=asymptote()
    grid,main,scan,control=[],[],[],[]
    for g in (1/8,1/16,1/32,1/64,1/128,1/256):
        yes,_,_=evolve(0.,g)
        for kind in ['uniform','smooth','scaled','narrow']:
            v=integrate(g,kind,512,16)
            main.append(dict(**v,zero=abs(yes[-1])**2,
                        leading_ratio={'uniform':2*I,'smooth':4*I}.get(kind,'')))
            if kind!='uniform':
                assert v['concentration']>=v['lower']-1e-9
            for count,L in [(32,16),(64,16),(128,16),(256,16),(512,6),(512,24)]:
                b=integrate(g,kind,count,L)
                diff=abs(v['probability']-b['probability'])
                grid.append(dict(g=g,kind=kind,mesh=count,L=L,hit_change=diff,
                                 work_change=abs(v['work']-b['work'])))
                if L==24 or count==256:
                    assert diff<1e-9,grid[-1]
        for q in [0.,g,1/8,-1/8,.25]:
            z,y,r=evolve(q,g)
            control.append(dict(g=g,q=q,hit=abs(z[-1])**2,rest=abs(z[-2])**2,
                               backward=np.sum(abs(z[:-2])**2),work=y,balance=r,
                               projected=pair(q/g)))
        for q in np.linspace(-.25,.25,301):
            z,_,_=evolve(q,g)
            scan.append(dict(g=g,q=q,hit=abs(z[-1])**2,ideal=pair(q/g)))
    save('unwrapped-data',main)
    save('unwrapped-grid',grid)
    save('unwrapped-scan',scan)
    save('unwrapped-control',control)
    tests=[]
    for g in [1/8,1/32,1/128]:
        a=next(v for v in main if v['density']=='uniform' and v['g']==g)
        q,w=nodes(256)
        # Randomized compact offsets and coherent amplitudes on the same mesh.
        M=np.stack([evolve(t/4,g)[0] for t in q])
        c=np.sqrt(w/2)*np.exp(1j*(3*q+4*q**2))
        p=(abs(c[:,None]*M)**2).sum(axis=0)
        mix=(w/2)@(abs(M)**2)
        assert np.max(abs(mix-p))<1e-12
        z=evolve(0.,g,scale=0.)[0]
        tests.append(dict(g=g,zero=a['zero'],fixed=a['probability'],
                          half_atom=(a['zero']+a['probability'])/2,off=abs(z[-1])**2,
                          phase_change=max(abs(p-mix))))
    save('unwrapped-mixture',tests)
    p,q=tests[1]['zero'],tests[1]['fixed']
    m=(p-q)/2-.02
    assert m>0
    N=ceil(log(200)/(2*m*m))
    save('unwrapped-test',[dict(zero=p,uniform=q,threshold=(p+q)/2,
                            bias=.02,launches=N,risk=2*exp(-2*N*m*m))])
    rows=[]
    for q in [0.,-1/32,.19]:
        ref=evolve(q,1/32,5)[0]
        for tol in [1e-7,1e-10,1e-12]:
            count,z=ode(q,1/32,5,tol)
            rows.append(dict(q=q,g=1/32,L=5,rtol=tol,steps=count,
                       state_error=np.linalg.norm(z-ref),probability_error=max(abs(abs(z)**2-abs(ref)**2))))
        assert rows[-1]['state_error']<1e-9
    save('unwrapped-rk',rows)


if __name__=='__main__':
    run()
