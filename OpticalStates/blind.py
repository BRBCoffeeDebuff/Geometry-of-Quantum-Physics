"""41V. Two intensity histograms and one phase projection."""
from math import factorial, gamma, pi, atan, sqrt, ceil, exp, log
import numpy as np
from scipy.special import roots_legendre, gammaincc, eval_genlaguerre
from scipy.integrate import quad_vec
from common import save

B=np.array([[1,sqrt(2),sqrt(3)],[0,-1/sqrt(2),-sqrt(3)],[0,0,1/(2*sqrt(3))]])
# Columns of B expand the real orthonormal modes in ascending powers.
EDGES=[0.,1.,2.,4.,7.,np.inf]
GATES=[-np.inf,-.25,0.,.25,np.inf]
U=np.linalg.solve(B,np.array([10,-20/3,1])/sqrt(20))
V=np.linalg.solve(B,np.array([-1,2/3,0]))
I=np.eye(3)
M=np.array([[0.,0,1],[0,-2,0],[1,0,0]])
J=np.arange(3)


def proj(a):
    return np.outer(a,a.conj())


def pair(phase=pi/2):
    return (U+np.exp(1j*phase)*V)/sqrt(2)


def times(t):
    return (np.array([gamma(j+1.5) for j in J])/
            (.5+1j*np.asarray(t)[...,None])**(J+1.5))@B/sqrt(2*pi)


def shapes(x):
    x=np.asarray(x)[...,None]
    return np.sqrt(x/(1+J))*np.exp(-x/2)*eval_genlaguerre(J,1,x)


def spectrum():
    m=J[:,None]+J[None,:]+2
    fac=np.array([[factorial(y-1) for y in row] for row in m])
    return [B.T@(fac*(gammaincc(m,a)-gammaincc(m,b)))@B for a,b in zip(EDGES,EDGES[1:])]


def timebins():
    def integrand(phi):
        return proj(times(.5*np.tan(phi)).conj())*(.5/np.cos(phi)**2)
    return [quad_vec(integrand,atan(2*a),atan(2*b),epsabs=1.e-13,epsrel=1.e-13)[0]
            for a,b in zip(GATES,GATES[1:])]


def basis():
    e=[proj(a) for a in I]
    for z in [1.,1j]:
        for i,j in [(0,1),(0,2),(1,2)]:
            a=z*np.outer(I[i],I[j])
            e.append((a+a.conj().T)/sqrt(2))
    return np.array(e)


def matrix(effects):
    return np.einsum("kij,mji->km",effects,basis()).real


def observe(effects,rho):
    return np.einsum("kij,ji->k",effects,rho).real


def grid(a,b,n):
    x,w=roots_legendre(n)
    return a+(x+1)*(b-a)/2,w*(b-a)/2


def quadrature():
    ref=timebins()
    rows=[]
    for upper,n in [(16,256),(32,256),(64,256),(96,32),(96,64),(96,128),(96,256)]:
        x,w=grid(0,sqrt(upper),n)
        w=w*2*x
        x=x*x
        modes=shapes(x)
        error=0.
        for a,b in zip([-2.,-.25,0.,.25],[-.25,0.,.25,2.]):
            s,v=grid(a,b,120)
            D=np.exp(-1j*s[:,None]*x)@(w[:,None]*modes)/sqrt(2*pi)
            error=max(error,np.max(abs(D-times(s))))
        raw=np.max(abs(modes.T@(w[:,None]*modes)-I))
        rows.append(dict(band=upper,order=n,amplitude=error,orthogonality=raw))
    assert max(error,raw)<1.e-7
    save("blind-grid",rows)
    rows=[]
    for n in (4,8,16,32,64):
        errors=[]
        for a,b,e in zip(EDGES,EDGES[1:],spectrum()):
            x,w=grid(a,min(b,80.),n)
            A=shapes(x)
            errors.append(np.max(abs(A.T@(w[:,None]*A)-e)))
        dif=[]
        for a,b,e in zip(GATES,GATES[1:],ref):
            t,w=grid(atan(2*a),atan(2*b),n)
            F=times(.5*np.tan(t))
            dif.append(np.max(abs(F.conj().T@((w*.5/np.cos(t)**2)[:,None]*F)-e)))
        rows.append(dict(order=n,spectral=max(errors),clock=max(dif)))
    assert max(errors+dif)<1.e-7
    save("blind-bins",rows)


def invert():
    p=spectrum()
    t=timebins()
    ref=proj(pair())
    a=proj(pair(0))
    assert max(np.linalg.norm(sum(q)-I) for q in [p,t])<1.e-11
    rows=[]
    for name,effects,want in [("spectrum",p,5),("clock",t,4),("centered",p+[t[1]+t[2]],6),
                           ("both",p+t,8),("real",p+t+[a],8),("complete",p+t+[ref],9)]:
        A=matrix(effects)
        s=np.linalg.svd(A,compute_uv=False)
        r=np.count_nonzero(s>1.e-10)
        assert r==want
        rows.append(dict(case=name,rank=int(r),smallest=s[r-1],condition=s[0]/s[r-1],
                      **{"s"+str(i+1):s[i] if i<len(s) else 0. for i in range(9)}))
    save("blind-rank",rows)
    rows=[]
    for a in np.arange(1,101)/100:
        y=quad_vec(lambda z:proj(times(z).conj()),-a,a,epsabs=1.e-13)[0]
        c=np.linalg.inv(B)
        val=np.trace(y@c@M@c.T).real
        target=.75*a/(.25+a*a)**2.5
        assert abs(val-target)<1.e-9
        rows.append(dict(width=a,numerical=val,sensitivity=target))
    save("blind-width",rows)
    rng=np.random.default_rng(4129)
    rows=[]
    for j in range(200):
        r=j%3+1
        q=rng.normal(size=(3,r))+1j*rng.normal(size=(3,r))
        rho=q@q.conj().T
        rho/=rho.trace()
        def recover(effects):
            y=observe(effects,rho)
            return np.einsum('k,kij->ij',np.linalg.pinv(matrix(effects),rcond=1.e-10)@y,basis())
        short=recover(p+[t[1]+t[2]])
        long=recover(p+t+[ref])
        e=np.linalg.norm(rho-long)
        f=np.linalg.norm(short-rho.real)
        assert max(e,f)<1.e-9
        rows.append(dict(trial=j,rank=r,real=f,total=e,missing=np.linalg.norm(rho-recover(p+t))))
    save("blind-inverse",rows)


def cases():
    A=proj(pair())
    D=proj(pair(-pi/2))
    mixed=(A+D)/2
    assert abs(np.vdot(pair(),pair(-pi/2)))<1.e-12
    p=spectrum()
    t=timebins()
    assert max(abs(observe(p+t,A-D)))<1.e-12
    rows=[]
    for name,rho in [("plus",A),("minus",D),("half",mixed)]:
        rows.append(dict(case=name,purity=np.trace(rho@rho).real,
              **{k:v for k,v in zip(["x1","x2","x3","x4","x5","s1","s2","s3","s4","reference"],
                                     observe(p+t+[A],rho))}))
    save("blind-pair",rows)
    rows=[]
    for phase in np.linspace(0,pi,101):
        F=proj(pair(phase))
        a,b,c=observe([A,D,mixed],F)
        assert abs(a-b-np.sin(phase))<1.e-12
        rows.append(dict(phase=phase,plus=a,minus=b,half=c))
    save("blind-phase",rows)
    bias=.02
    margin=.25-bias
    n=ceil(log(100)/(2*margin**2))
    cut=int(n*.75)+1
    save("blind-test",[dict(n=n,cut=cut,bias=bias,risk=exp(-2*n*margin**2),
                             previous=exp(-2*(n-1)*margin**2))])
    rng=np.random.default_rng(4130)
    rows=[]
    # Multinomial per setting. Unconstrained inversion, including unphysical fits.
    rho=.8*mixed+.2*I/3
    Ainv=np.linalg.pinv(matrix(p+t+[A]))
    for n in (44,440,4400,44000):
        y=np.column_stack([rng.multinomial(n,observe(q,rho),size=2000) for q in [p,t]]
                      +[rng.binomial(n,np.trace(A@rho).real,size=2000)])/n
        fits=np.einsum('jk,kab->jab',y@Ainv.T,basis())
        error=np.linalg.norm(fits-rho,axis=(1,2))
        rows.append(dict(shots_per_setting=n,replicas=len(y),median=np.median(error),
                           q95=np.quantile(error,.95),negative=np.mean(np.linalg.eigvalsh(fits)[:,0]<0)))
    save("blind-sampling",rows)


if __name__=="__main__":
    quadrature()
    invert()
    cases()
