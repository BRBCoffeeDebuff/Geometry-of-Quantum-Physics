"""Finite-energy point optimum, independent constrained search and actual time gates."""
import numpy as np
from scipy.linalg import matmul_toeplitz
from scipy.optimize import minimize,brentq
from scipy.special import digamma,polygamma,roots_legendre,zeta
from common import save

STAR=float(zeta(2)/zeta(3))


def sums(t):
    if t==0:
        return zeta(2),zeta(3),zeta(2)
    g=(digamma(1+t)+np.euler_gamma)/t
    h=polygamma(1,1+t)
    return g,(g-h)/t,h


def solve(B,N=None):
    def raw(t):
        if N is None:
            return sums(t)
        m=np.arange(1,N+1,dtype=float)
        y=1/(m+t)
        return (y/m).sum(),(y*y/m).sum(),(y*y).sum()
    if N and B >= N/np.sum(1/np.arange(1,N+1)):
        return dict(grade=B,t="infinity",cap=np.sum(1/np.arange(1,N+1)),ground=0.,asymptotic="")
    def condition(t):
        _,s,h=raw(t)
        return h/s-B
    t=0.
    if condition(0)<0:
        r=1.
        while condition(r)<0:
            if N and r>1e12:
                raise ValueError("Truncation fails to span requested branch.")
            r*=2
        t=brentq(condition,0.,r,xtol=2e-13)
    g,s,h=raw(t)
    return dict(grade=B,t=t,cap=(t+B)*g,ground=max(0.,1-B*s/h),
                asymptotic=(np.log(B)+np.log(np.log(B))+1+np.euler_gamma if B>1 else ""))


def direct(B,N):
    # Mean grade B. The fundamental contributes one to every launch.
    k=np.arange(1,N+1)
    y=np.sqrt((B-1)/np.sum(1/k))/k
    assert y@y<=1
    f=np.r_[np.sqrt(1-y@y),y]
    assert abs(np.arange(1,N+2)@f**2-B)<1e-11
    return f


def gate(f,a):
    c=np.sinc(a*np.arange(len(f)))
    return f@matmul_toeplitz((c,c),f)


def independent(f,a):
    x,w=roots_legendre(160)
    amps=np.exp(1j*np.pi*a*np.outer(x,np.arange(1,len(f)+1)))@f
    return .5*w@abs(amps)**2


def search(B,N,ground=True):
    # Direct norm and grade balls. Removing the silent state forces unit positive norm.
    m=np.arange(1,N+1)
    direction=1/m
    cons=[dict(type="ineq" if ground else "eq",fun=lambda x:1-(x/m)@x,jac=lambda x:-2*x/m),
          dict(type="ineq",fun=lambda x:B-x@x,jac=lambda x:-2*x)]
    if B==0:
        return 0.
    if not ground and B==1:
        return 1.
    x0=np.zeros(N)
    x0[0]=min(1.,np.sqrt(B))*(.8 if ground else 1.)
    res=minimize(lambda x: -.25*direction@x,x0,method="SLSQP",jac=lambda x:-.25*direction,
                 constraints=cons,options={"ftol":5e-11,"maxiter":1000})
    assert res.success and abs(max(0,(res.x/m)@res.x-1,res.x@res.x-B))<1e-8,(B,res.message)
    return (4*res.fun)**2


def extension():
    from arc import scaled_time
    x,w=roots_legendre(64)
    x=(x+1)/2
    rows=[]
    for L in [2,4,8,16,32,64,128,256]:
        a=np.exp(-L)/(2*np.pi)
        beta=L+1.5-w@((1-x)*np.log(np.sinc(a*x)))
        norm=np.pi**2*(1-a)**2/6
        sum0=(1/a-1)/2
        if L<=4:
            j=np.arange(1,200001)
            y=np.sinc(j*a)**2
            assert abs(y@(1/j)-beta)<2e-7 and abs(y@(1/j**2)-norm)<1e-10
            assert abs(y.sum()-sum0)<=1/(np.pi**2*a*a*len(j))
        upper=scaled_time(a,1024)
        for B in (1.25,2.,4.):
            b=B-1
            alpha=b*norm/beta
            if alpha>1:
                continue
            lead=b*L+2*np.sqrt(b*L)
            lo=(np.sqrt(1-alpha)+np.sqrt(b*beta))**2-lead
            hi=(1+np.sqrt(b*upper))**2-lead
            assert hi>=lo
            rows.append(dict(B=B,L=L,width=a,beta=beta,tail_mass=alpha,
                        lower_centered=lo,upper_estimate_centered=hi,limit=1+1.5*b,
                        variance=b*sum0/beta-b*b))
    save("energygate-extension",rows)


def main():
    extension()
    budgets=(0.,.5,1.,2.,4.,10.,1.7,25.)
    rows=[]
    for B in budgets:
        r=solve(B,48)
        numeric=search(B,48)
        assert abs(numeric-r["cap"])<1e-7
        rows.append(dict(**r,numeric=numeric,positive_only=(search(B,48,False) if B>=1 else ""),
                         infinity=solve(B)["cap"]))
    save("energygate-search",rows)
    save("energygate-data",[solve(float(b)) for b in np.r_[np.linspace(0,5,101),10,25,100,1e3,1e6,1e12,1e30,1e60]])
    gates=[]
    for B in (.5,1.,2.,4.):
        for N in (64,512,4096,32768):
            opt=solve(B,N)
            m=np.arange(1,N+1)
            psi=1/(np.sqrt(m)*(m+opt["t"]))
            psi*=np.sqrt(B/(m@psi**2))
            y=psi/np.sqrt(m)
            assert abs(y.sum()**2-opt["cap"])<1e-8
            for a in (1/32,1/512,1/8192,1/131072):
                g=gate(y,a)
                assert g<=opt["cap"]+1e-10
                check=independent(y,a) if a*N<30 else ""
                if check!="":
                    assert abs(g-check)<1e-8
                gates.append(dict(B=B,depth=N,width=a,ratio=g,peak=opt["cap"],
                           limit=solve(B)["cap"],quadrature=check,second_moment=m**2@psi**2))
    save("energygate-step",gates)
    comp=[]
    for k in range(4,18):
        n=2**k
        a=1/(2*n)
        f=direct(2.,n)
        v=gate(f,a)
        if n<4096:
            assert abs(v-independent(f,a))<1e-10
        L=-np.log(2*np.pi*a)
        comp.append(dict(N=n,width=a,direct_ratio=v,orbital_cap=solve(2.)["cap"],
                         expansion_remainder=v-L-2*np.sqrt(L),
                         direct_variance=np.arange(1,n+2)**2@f**2-4))
    save("energygate-direct",comp)
    t=4096
    p=.9*comp[0]["direct_ratio"]/32
    hit=np.random.default_rng(3219000).binomial(t,p)
    save("energygate-test",[dict(n=t,cap=3/32,threshold=.13,expected=p,events=int(hit),
                       null_risk=np.exp(-2*t*(.13-.01-3/32)**2),
                       miss=np.exp(-2*t*max(0,p-.01-.13)**2))])


if __name__=="__main__":
    main()
