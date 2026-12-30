"""45Q. A sharp arc for product probes and entangled receiving stations."""
from math import sqrt
import numpy as np
from scipy.optimize import brentq,differential_evolution,minimize_scalar
from common import save
from halfway import point
from quantumready_certificate import run as proof


def contact(a):
    u=(2-a)/(1-a*a)
    k=a*u
    D=a*a*(1+2*a-2*a*a)/(1-a*a)**2
    v=a*a-a+1
    t=(4*a**3-2*a*a-a+2)/(4*a*v)
    c=(1-a*a)**2/(4*a*a*v)
    b=.75+.5/a
    p=(t+sqrt(t*t-4*c))/2
    return dict(a=a,u=u,D=D,k=k,limit=b,p=p,q=c/p,bright=b+k*c,both=c)


def classical(s,k):
    opt=minimize_scalar(lambda c:k*c-point(c,s)[2],bounds=(0,s*s),
                        method="bounded",options={"xatol":1.e-13})
    return max(2-s,2-k*s*s,-opt.fun)


def arc():
    A=brentq(lambda a:contact(a)["bright"]-1.6,.76,.79)
    K=brentq(lambda a:contact(a)["k"]-2.4,.76,.79)
    rows=[]
    for a in sorted([A,K,*np.linspace(.76,.79,31)]):
        r=contact(a)
        g=classical(.75,r["k"])
        half=np.array([1.,0.])
        full=np.array([sqrt(.75),.5])
        m,n=(np.array([sqrt(x),sqrt(1-x)]) for x in (r["p"],r["q"]))
        B=(m@full)**2+(n@full)**2
        C=(m@half)**2*(n@half)**2
        assert max(abs(g-r["limit"]),abs(B-r["bright"]),abs(C-r["both"]))<1.e-9
        rows.append(dict(**r,classical=g,direct=B-r["k"]*C))
    save("quantumready-arc",rows)


def blocks(E,s):
    n=len(E)//2
    H=np.eye(2*n)[:,:n]
    F=sqrt(s)*H+sqrt(1-s)*np.eye(2*n)[:,n:]
    return F.conj().T@E@F,H.conj().T@E@H


def effect(v):
    x,y,r=v
    W=np.array([[np.cos(r),-np.sin(r)],[np.sin(r),np.cos(r)]])
    Z=np.hstack([np.diag(np.sqrt([x,y])),np.diag(np.sqrt([1-x,1-y]))@W])
    return Z.T@Z


def game(E,F,s,k,details=False):
    A,P=blocks(E,s)
    B,Q=blocks(F,s)
    H=np.kron(A,np.eye(len(B)))+np.kron(np.eye(len(A)),B)
    G=np.kron(P,Q)
    ev,vec=np.linalg.eigh(H-k*G)
    if not details:
        return ev[-1]
    psi=vec[:,-1]
    full=np.vdot(psi,H@psi).real
    coin=np.vdot(psi,G@psi).real
    assert abs(full-k*coin-ev[-1])<1.e-10
    return ev[-1],full,coin


def variational():
    out=[]
    for s,k in [(.75,2.4),(.75,3),(.75,2),(.75,1.6),(.75,2.2),
                (.95,2.4),(.5,2.4),(.9,1.35),(.6,1.7)]:
        def objective(v):
            E=effect(v)
            return -game(E,E,s,k)
        ans=differential_evolution(objective,[(0,1),(0,1),(-1.57,1.57)],
                                   seed=12,tol=1.e-12)
        E=effect(ans.x)
        value,S,C=game(E,E,s,k,True)
        best=classical(s,k)
        out.append(dict(s=s,k=k,classical=best,found=value,gap=best-value,
                        bright=S,both=C,p=ans.x[0],q=ans.x[1],rotation=ans.x[2]))
    save("quantumready-search",out)


def g(x,l,s):
    return (1+l)*(1-s+s*x/(x+l))


def controls():
    gen=np.random.default_rng(4517)
    def matrix(n,rank):
        shape=(2*n,rank)
        U=np.linalg.qr(gen.normal(size=shape)+1j*gen.normal(size=shape))[0]
        return U@U.conj().T
    out=[]
    for s,k in [(0.,2.4),(1.,2.4),(.75,2.4),(.75,2.3122389687847),(.75,6.),(.31,1.2)]:
        best=classical(s,k)
        for n,m in [(2,2),(3,4),(6,7)]:
            largest=op=-np.inf
            for j in range(100):
                E=matrix(n,gen.integers(1,2*n))
                F=matrix(m,gen.integers(1,2*m))
                largest=max(largest,game(E,F,s,k))
                A,P=blocks(E,s)
                x,Z=np.linalg.eigh(P)
                l=10**gen.uniform(-2,1)
                op=max(op,np.linalg.eigvalsh(A-(Z*g(x,l,s))@Z.conj().T)[-1])
            assert op<1.e-9
            if s in (0,1) or (s==.75 and k<=2.4):
                assert largest<=best+1.e-9
            out.append(dict(s=s,k=k,left=n,right=m,draws=100,largest=largest,
                            benchmark=best,worst_operator_residual=op))
    save("quantumready-random",out)
    # A bound that is too loose away from the arc. Not a realizable strategy.
    k=6.
    u=1+sqrt(k*k-k+1)
    a=k/u
    D=u*u-2*(u+a)/(1+a)
    x=.18
    loose=2*g(x,u*x/(1+D*x),.75)-k*x*x
    assert loose>classical(.75,k)+.008
    save("quantumready-limits",[
        dict(case="envelope_only",s=.75,k=k,benchmark=classical(.75,k),score=loose),
        dict(case="setting_leak",s=.75,k=2.4,benchmark=classical(.75,2.4),score=2.),
        dict(case="ordinary_photon",s="different_input",k=2.4,benchmark="",score=1.6)])


if __name__=="__main__":
    save("quantumready-cells",proof())
    arc()
    controls()
    variational()
