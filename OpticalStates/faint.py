"""40D. Energetic cost of recovering a clean outgoing line."""
from math import pi,exp,sqrt,ceil,log
from fractions import Fraction as F
import numpy as np
from scipy.optimize import brentq
from scipy.special import roots_legendre,eval_genlaguerre
from scipy.linalg import eigh_tridiagonal
from scipy.stats import binom
from budgetline import Gate,const,profile,hyper
from budgetline_cert import integral
from drive import analytic
from common import save

caps=[10.**(-i) for i in (2,4,6,8,16,24,32)]
designs=["compact","bounded","gauss"]


def envelope(g,d,E):
    x=min(1.,E/pi)
    m=x*exp(-x)
    return m if d>=m else m*g.upper(d/m)


def choose(g,d,E,design):
    c=3 if design=="bounded" else 1

    def strength(v):
        return min(1.,E*(1+v["rho"])/(c*v["cost"]))

    def constraint(x):
        t=exp(x)
        return t*strength(g.eval(t,.5))/d-1

    # Fixed rule, no claim of optimality at these budgets.
    t=.2
    if constraint(log(d))>=0:
        t=d
    elif constraint(log(.2))>0:
        t=exp(brentq(constraint,log(d),log(.2),xtol=1.e-13))
    v=g.eval(t,.5)
    return t,v,min(strength(v),d/t)*(1-1.e-7)


def law(n):
    x,w=roots_legendre(n)
    return 1+x/2,w*(15/16)*(1-x*x)**2


def rates(v,T,design):
    q,u,b,C=(v[k] for k in ("rho","plus","minus","cost"))
    s=T*(1-q)/(1+q)
    if design=="gauss":
        r=analytic("gauss",sqrt(s/2),(q,u,b,C))
        assert abs(r["joint"]/(T*u/(1+q)*(1+T/2)**-4)-1)<1.e-10
        return r["dark"],r["hit"],r["joint"]
    y,w=law(40)
    n=np.arange(1,41)
    co=sqrt(s)*(eval_genlaguerre(n[:,None]-1,1,s*y)@(w*y*np.exp(-s*y/2)))/np.sqrt(n)
    assert np.all(co**2<=n*s*(1+1.e-11))
    vac=(1-q)*q**n
    excited=(1-q)**2*(u*n*q**(n-1)+b*(n+1)*q**n)+(1-u-b)*vac
    J=u*T/(1+q)*(w@(y*np.exp(-T*y/2)))**2
    assert abs(J/((1-q)**3*u*(np.sqrt(n)*q**(n-1)@co)**2)-1)<1.e-11
    return vac@co**2,excited@co**2,J


def propagated(v,T,design,size,nodes,cut):
    # Exponentiate the oscillator generator. The odd part alone contributes
    # to the first angular harmonic. Sine avoids subtracting nearly equal
    # numbers in the weak-coupling limit.
    q,u,b=(v[k] for k in ("rho","plus","minus"))
    if design=="gauss":
        x,w=roots_legendre(nodes)
        r=(np.arange(12)[:,None]+(x+1)/2).ravel()
        y=r*r
        w=np.tile(w,12)*r*np.exp(-y)
    else:
        y,w=law(nodes)
    r=np.sqrt(y*T*(1-q)/(1+q))
    a,U=eigh_tridiagonal(np.zeros(size),np.sqrt(np.arange(1,size)))
    h=np.sin(np.outer(a,r))@(w*np.sqrt(y))
    # Phase conventions give one common sign to all first superdiagonal entries.
    K=np.diag(np.diag((U*h)@U.T,k=1),k=1)[:cut,:cut]
    B=np.zeros((cut,cut,2))
    P=B.copy()
    j=np.arange(cut)
    B[j,j,0]=sqrt(1-q)*sqrt(q)**j
    j=j[:-1]
    P[j+1,j,0]=sqrt((1-q)*u)*np.sqrt(j+1)*B[j,j,0]
    P[j,j+1,0]=sqrt((1-q)*b)*np.sqrt(j+1)*B[j,j,0]
    P[:,:,1]=sqrt(1-u-b)*B[:,:,0]
    a=np.einsum("ij,jkl->ikl",K,B)
    h=np.einsum("ij,jkl->ikl",K,P)
    return np.vdot(a,a),np.vdot(h,h),np.vdot(B,h)**2


def build(g):
    out=[]
    for d in caps:
        unlimited=g.upper(d)
        strong=g.eval(d,.5)
        control=2*strong["cost"]/(1-strong["rho"])
        for tag,E in zip(["low","base","high","sqrt","equal","square"],[.1,1.,10.,sqrt(d),d,d*d]):
            bound=envelope(g,d,E)
            assert bound<=envelope(g,d,pi)*(1+1e-10)
            L=log(min(E,1.)/d)
            for design in designs:
                t,v,T=choose(g,d,E,design)
                q=v["rho"]
                D,p,J=rates(v,T,design)
                mean=T*v["cost"]/(1+q)
                peak=3*mean if design!="gauss" else ""
                assert mean<=E and (design!="bounded" or peak<=E)
                assert 0<D<=T*t*(1+1.e-10) and D<=d
                assert 0<J<=p*(1+1.e-10) and J<=bound*(1+1.e-10)
                out.append(dict(d=d,tag=tag,E=E,design=design,t=t,q=q,T=T,
                    dark=D,hit=p,joint=J,conditional=J/p,cost=v["cost"],mean=mean,
                    peak_bound=peak,per_success=mean/J,control=control,upper=bound,
                    interval=unlimited,share=J/unlimited,
                    scaled=J/(const*d*L**8) if L>0 else ""))
    save("faint-data",out)
    assert envelope(g,.0001,0)==0
    return out


def grid(rows):
    out=[]
    for width,order,end,size,nodes,cut in [(8.,6,104,24,7,10),(4.,30,160,64,42,26)]:
        g=Gate(width,order,end,True)
        for r in rows:
            d,E,design=r["d"],r["E"],r["design"]
            t,v,T=choose(g,d,E,design)
            y=propagated(v,T,design,size,nodes,cut)
            a=np.array([r[k] for k in ("dark","hit","joint")])
            err=max(abs(y/a-1))
            shape=max(abs(t/r["t"]-1),abs(T/r["T"]-1),abs(v["cost"]/r["cost"]-1))
            ceiling=abs(envelope(g,d,E)/r["upper"]-1)
            if order==30:
                assert max(err,shape,ceiling)<1.e-8,(r,err,shape,ceiling)
            out.append(dict(d=d,E=E,tag=r["tag"],design=design,width=width,order=order,end=end,
                  size=size,nodes=nodes,cut=cut,prob_rel=err,setting_rel=shape,upper_rel=ceiling))
    save("faint-grid",out)


def time_test(g):
    out=[]
    for design in designs[:2]:
        t,v,T=choose(g,.0001,1.,design)
        L,z,A=v["L"],v["alpha"],v["A"]
        for step,m in [(.08,2048),(.04,4096),(.02,8192),(.01,16384)]:
            k=np.fft.fftfreq(m,d=1/(step*m))
            s=np.fft.fftfreq(m,d=step/(2*pi))
            h=hyper(k)*(profile(2*pi*k,L,.5)-z*profile(-2*pi*k,L,.5))
            deriv=np.fft.fft(-1j*k*h)*step/(2*pi)
            for end in (10,16,22,26):
                take=abs(s)<end
                w=72/A*4*pi*(1+np.cosh(s[take]))*2*pi/(step*m)
                mean=w@abs(deriv[take])**2
                spread=abs(w@(deriv[take]**2))
                assert spread<=mean
                out.append(dict(design=design,step=step,m=m,end=end,frequency=mean,
                     relative=abs(mean/v["cost"]-1),peak=1.5*T*(mean+spread)/(1+v["rho"])))
        assert out[-1]["relative"]<1.e-8
    save("faint-time",out)


def test():
    lam=1094
    x=F(100000,314159)
    m=x/(1+x+x*x/2+x**3/6+x**4/24+x**5/120)
    top,tail,h=integral(lam)
    bound=ceil((m+F(lam,10000))*top*10**9)/1.e9
    assert bound<.084
    save("faint-bound",[dict(d=.0001,E=1,lam=lam,m=float(m),step=float(h),tail=float(tail),upper=bound)])
    n,l=200000,2000000
    bx,by=.001,.000005
    x,y,z=.094+bx,.008-bx,.0001-by
    a=.05/3
    low=int(binom.isf(a,n,x))+1
    high=int(binom.ppf(a,n,y))-1
    blank=int(binom.ppf(a,l,z))-1
    size=binom.sf(low-1,n,x)+binom.cdf(high,n,y)+binom.cdf(blank,l,z)
    miss=binom.cdf(low-1,n,.10-bx)+binom.sf(high,n,.002+bx)+binom.sf(blank,l,.00006+by)
    assert size<=.05
    save("faint-test",[dict(n=n,blanks=l,photon_bias=bx,blank_bias=by,
        min_hit=low,max_joint=high,max_blank=blank,size=size,miss=miss)])


if __name__=="__main__":
    g=Gate()
    rows=build(g)
    grid(rows)
    time_test(g)
    test()
