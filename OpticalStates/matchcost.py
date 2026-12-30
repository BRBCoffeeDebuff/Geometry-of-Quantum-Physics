"""45V. Calibrate the monitor with the pair distance. No phase randomization."""
from math import sqrt,exp,cos,pi,log
import numpy as np
from scipy.stats import poisson
from scipy.special import rel_entr
from common import save


def cost(p,left=0.,right=0.):
    return 3-2*(sqrt(p)*cos(left)+sqrt(1-p)*cos(right))


def roof(c,m):
    if c+m>=1:
        return 1.
    return (sqrt(c*(1-m))+sqrt(m*(1-c)))**2


def vectors():
    out=[]
    for p,a,b in [(.5,0.,0.),(.5,.05,.05),(.5,.08,.08),(.5,pi,pi),
                  (.7,0.,0.),(.3,0.,0.),(.52,.03,-.01),(1.,0.,0.)]:
        k=cost(p,a,b)
        for mu in (.1,1.,3.8,10.,50.):
            for n in (8,32,64,160):
                def v(x,z):
                    j=np.arange(n+1)
                    return np.sqrt(poisson.pmf(j,x))*np.exp(1j*z*j)
                L,R=v(mu*p,a),v(mu*(1-p),b)
                f=v(mu,0)
                overlap=abs((f@L)*(f@R))**2
                exact=exp(-k*mu)
                out.append(dict(p=p,left=a,right=b,k=k,mu=mu,cutoff=n,inner=overlap,
                                target=exact,error=abs(exact-overlap),tail=poisson.sf(n,mu)))
                if n==160:
                    assert abs(exact-overlap)<1.e-10
    save("matchcost-expansion",out)
    rows=[]
    rng=np.random.default_rng(4519)
    for n in (8,32,128):
        # Random real periodic primitives. Compare frequency action to a disk energy sum
        # from differences of the samples using the exact trigonometric quadrature.
        q=4*n+1
        t=2*pi*np.arange(q)/q
        j=np.arange(1,n+1)
        z=(rng.normal(size=n)+1j*rng.normal(size=n))/j
        def wave(w):
            return 2*np.real(np.exp(1j*t[:,None]*j)@w)
        def energy(x):
            # Integral over boundary pairs of the divided difference.
            d=(x[:,None]-x)**2
            denom=4*np.sin((t[:,None]-t)/2)**2
            np.fill_diagonal(denom,1)
            v=d/denom
            np.fill_diagonal(v,(np.fft.ifft(1j*np.fft.fftfreq(q)*q*np.fft.fft(x)).real)**2)
            return 2*pi*v.mean()
        A=4*pi*sum(j*abs(z)**2)
        for p,a,b in [(.5,0.,0.),(.7,.013,-.021),(.5,.05,.05)]:
            X=z*(1-sqrt(p)*np.exp(1j*a))
            Y=z*(1-sqrt(1-p)*np.exp(1j*b))
            ratio=(energy(wave(X))+energy(wave(Y)))/A
            assert abs(ratio-cost(p,a,b))<1.e-9
            rows.append(dict(modes=n,grid=q,p=p,a=a,b=b,reference=cost(p,a,b),
                             direct=ratio,error=abs(ratio-cost(p,a,b))))
    save("matchcost-rim",rows)


def receivers():
    rng=np.random.default_rng(4520)
    result=[]
    for n,m in [(1,1),(2,2),(4,3),(5,7)]:
        rows=[]
        gap=0
        worst=-1
        for _ in range(400):
            def rand(n,m):
                return rng.normal(size=(n,m))+1j*rng.normal(size=(n,m))
            def proj(n):
                rank=rng.integers(1,2*n)
                Z=np.linalg.qr(rand(2*n,rank))[0].conj().T
                return Z[:,:n],Z[:,n:]
            L,G=proj(n)
            R,H=proj(m)
            psi=rand(n,m)
            psi/=np.linalg.norm(psi)
            # Each trial has a separate preparation label and memory.
            l,h=rng.random(2)
            A=sqrt(l)*L+sqrt(1-l)*G
            B=sqrt(h)*R+sqrt(1-h)*H
            r=(np.linalg.norm(A@psi)**2+np.linalg.norm(psi@B.T)**2)/2
            D=np.linalg.norm(A@psi@B.T)**2
            C=np.linalg.norm(L@psi@R.T)**2
            M=1-l*h
            gap=max(gap,2*r-1-D)
            worst=max(worst,D-roof(C,M))
            rows.append((r,D,C,M))
        r,D,C,M=np.mean(rows,axis=0)
        assert gap<1.e-10 and worst<1.e-10 and D<=roof(C,M)+1.e-10
        result.append(dict(left=n,right=m,n=400,r=r,D=D,C=C,M=M,mixture_bound=roof(C,M),
                           worst=worst,union_error=gap))
    save("matchcost-memory",result)


def instrument():
    from onewatch import trial
    out=[]
    def add(case,r,c,m):
        out.append(dict(case=case,r=r,c=c,m=m,score=r-c-m,excess=2*r-1-roof(c,m)))
    for eta in (.18,.19):
        for p in (0.,.01):
            add(f"photon_{eta}_{p}",*trial(.8,eta,p,.0002))
    for mu in (.1,1.,3.8,10.,50.):
        r=1-.9998*exp(-.8*mu)
        c=(1-.9998*exp(-.8*mu/2))**2
        M=1-.9998*exp(-.18*mu)
        add(f"coherent_{mu}",r,c,M)
    add("both_disabled",0.,0.,0.)
    add("one_always_on",.5,0.,0.)
    add("label_leak",1.,0.,0.)
    add("averages_only",.7,0.,.19)
    x=2.
    # Wrong sign at balance. Project perpendicular to both h and vacuum.
    s=1-exp(-x)-(exp(-.5*(1+sqrt(.5))**2*x)-exp(-.75*x))**2/(1-exp(-x/2))
    add("phase_reversed",s,0.,1-exp(-.18*x))
    assert out[-1]["score"]>.51 and max(v["score"] for v in out[4:9])<.5
    save("matchcost-data",out)
    assert roof(.033,.286)<2*.732-1
    def kl(x,y):
        return rel_entr(x,y)+rel_entr(1-x,1-y)
    risk=[]
    for n in [800,900,950,1000]:
        a=[exp(-n*v) for v in [2*kl(.765,.734),kl(.239,.284),kl(.0155,.031)]]
        b=[exp(-n*v) for v in [2*kl(.765,.79804),kl(.239,.19374),kl(.0155,.00536)]]
        risk.append(dict(n=n,total=4*n,risk=max(a),miss=sum(b),r=a[0],monitor=a[1],both=a[2]))
    save("matchcost-test",risk)


if __name__=="__main__":
    vectors()
    receivers()
    instrument()
