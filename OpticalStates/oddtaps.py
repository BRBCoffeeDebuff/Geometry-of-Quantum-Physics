"""46D. Equal weak taps, Fourier tails and a false dark zero."""
from math import exp,comb
import mpmath as mp
from scipy.special import hyp1f1
from scipy.integrate import quad
from scipy.stats import binom
from common import save


def radial(g,r):
    if not r:
        return mp.gamma(2*g+1)/(4**g*mp.gamma(g+1)**2)
    return ((1+r)/2)**(2*g)*mp.hyp2f1(-g,-g,1,((1-r)/(1+r))**2)


def sign(g,m,R,digits):
    with mp.workdps(digits):
        a=mp.mpf(g)
        h=mp.mpf(R)/m
        return mp.fsum((-1)**(m-j)*comb(m,j)*radial(a,j*h) for j in range(m+1))


def allocate(n,m,R):
    # Difference output 2j on two copies of number state n.
    # Independently propagate the number of occupied detector bins.
    prob=0.
    for j in range(n+1):
        p=comb(2*j,j)*comb(2*(n-j),n-j)/4**n
        mass=[1.]+[0.]*m
        for _ in range(2*j):
            mass=[R*(mass[i]*i/m+(mass[i-1]*(m-i+1)/m if i else 0)) for i in range(m+1)]
        prob+=p*mass[m]
    return prob


def differences():
    rows=[]
    for g in (0.,1.,1.5,2.,2.5,3.,3.5):
        for m in (1,2,3,4,5,7,15,31):
            v=sign(g,m,1/16,50)
            w=sign(g,m,1/16,100)
            diff=float(abs(v-w))
            assert diff<1.e-35
            if g.is_integer():
                ans=allocate(int(g),m,1/16)
                assert abs(float(w)-ans)<1.e-12
                if m>2*g:
                    w=mp.mpf(0)
            else:
                ans=""
                assert v*w>0 and abs(float(w))>1.e-32
            rows.append(dict(power=g,m=m,event=float(w),dps_error=diff,allocation=ans))
    save("oddtaps-data",rows)


def spectrum():
    out=[]
    for g in (0.,1.,1.5,2.,3.5):
        for r in (0.,1/64,1/16,.43):
            target=float(radial(mp.mpf(g),mp.mpf(r)))
            for tol in (1.e-7,1.e-12):
                def integrand(x):
                    phi=hyp1f1(g+1,1,-x/2)
                    return phi*phi*exp(-r*x/(1-r))/(1-r)
                ans,err=quad(integrand,0.,float("inf"),epsabs=tol,epsrel=tol,limit=350)
                if tol<1.e-10:
                    assert abs(target-ans)<1.e-9
                out.append(dict(power=g,r=r,tol=tol,fourier=ans,formula=target,
                                error=abs(target-ans),estimated=err))
    save("oddtaps-integral",out)
    R=1/16
    rows=[]
    with mp.workdps(85):
        for m in (1,2,3,4,5,7,15,31):
            for x in (0.,m,4*m,16*m,64*m,128*m):
                def fn(u):
                    return mp.exp(-x*u/(1-u))/(1-u)
                d=mp.diff(fn,mp.mpf(1)/20,m)/mp.factorial(m)
                a=mp.mpf(19)/20
                want=mp.exp(-mp.mpf(x)/19)*mp.laguerre(m,0,mp.mpf(x)/a)/a**(m+1)
                rel=float(abs(want-d)/(1+abs(d)))
                assert rel<1.e-30
                raw=mp.fsum((-1)**(m-j)*comb(m,j)*fn(mp.mpf(R)*j/m) for j in range(m+1))
                if x>=64*m and m%2:
                    assert float(raw)<-tailbase(R)**m
                rows.append(dict(order=m,x=x,difference=float(raw),derivative_error=rel))
    save("oddtaps-kernel",rows)


def tailbase(R):
    return (1-4/64)*(1-R)*(1-exp(-64*R/(1-R)))


def limits():
    R=1/16
    B=tailbase(R)
    A=2*R*exp(4/3)
    rows=[]
    for m in (3,7,15,31,63,127,255,511):
        rows.append(dict(order=m,start=64*m,low_base=A,high_base=B,
            bound=min(1.,(A/B)**m/(.5-R)),gain=B**(-m),
            allowed=A**m,native=mp.nstr(mp.mpf(R)**m,13)))
    save("oddtaps-bound",rows)
    # Rival ordinary number sources. Probability of zero main and three detected taps.
    tests=[]
    for R in (.06,1/16,.065):
        for eff in (.9,.95,1.):
            event=0.
            for j,p in [(0,3/8),(2,1/4),(4,3/8)]:
                event+=p*sum((-1)**(3-i)*comb(3,i)*(1-eff+eff*R*i/3)**j for i in range(4))
            assert abs(event-(.375*(4*(1-eff)*(2/9)*(R*eff)**3+4/9*(R*eff)**4)))<1.e-14
            tests.append(dict(tap=R,eta=eff,event=event,all_four=.375*4/9*(R*eff)**4))
    save("oddtaps-rates",tests)
    q0=4.e-8
    q1=.35*(4/9)*(.06*.9)**4*(1-1.e-8)
    save("oddtaps-test",[dict(n=n,null=q0,reference=q1,minimum=3,
                     false=binom.sf(2,n,q0),miss=binom.cdf(2,n,q1))
             for n in (5000000,6000000,6500000,7000000,7500000)])


if __name__=="__main__":
    mp.mp.dps=40
    limits()
    spectrum()
    differences()
