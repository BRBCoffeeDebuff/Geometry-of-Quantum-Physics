"""46T. Sectorwise angular budgets and a counterexample with drive work."""
from math import pi,atan,cos,sin,sqrt
from fractions import Fraction as F
from math import factorial
import numpy as np
from scipy.linalg import expm
from scipy.integrate import solve_ivp
from common import save
from averageclock import choose

q=pi/2
b=q-1
g=atan(b)
a=q-g
R=sqrt(1+b*b)


def witness(z,w):
    return 1-z.real+b*z.imag+b*(1-w.real)-w.imag


def hull(t,m):
    def cap(x):
        return cos(min(pi,sqrt(max(x,0.))))
    A=1-R*cap(g*g+t*(t+2*g)*m)
    B=b-R*cap(a*a+max(0.,t*(t-2*a))*(1-m))
    return A+B


def support(t,m):
    x,y=2.5,1.5
    return q+R*(-cos(x)-cos(y)+sin(x)/(2*x)*(g*g+t*(t+2*g)*m-x*x)
                +sin(y)/(2*y)*(a*a+t*(t-2*a)*(1-m)-y*y))


def certificate():
    # Rational, directed estimates. Products include terms of either sign.
    def trig(x,j):
        return sum((-1)**n*x**(2*n+j)/factorial(2*n+j) for n in range(11))
    def arctan(x,n):
        return sum((-1)**i*x**(2*i+1)/(2*i+1) for i in range(n+1))
    # Machin formula. Alternating series give explicit bounds.
    lo=16*arctan(F(1,5),11)-4*arctan(F(1,239),4)
    hi=16*arctan(F(1,5),12)-4*arctan(F(1,239),5)
    assert F('3.14159')<lo<hi<F('3.14160')
    assert F('.518')<arctan(lo/2-1,13)<arctan(hi/2-1,14)<F('.519')
    assert F('1.151')**2<1+(lo/2-1)**2<1+(hi/2-1)**2<F('1.152')**2
    rows=[]
    for t in (F('2.1'),F('3.9')):
        for m in (0,1):
            A=F('.519')**2+(t*t+2*t*F('.519'))*m
            B=max(x*x+(t*t-2*t*x)*(1-m) for x in (F('1.051'),F('1.053')))
            k=F(0)
            for value,r in ((A,F('2.5')),(B,F('1.5'))):
                assert r**22/factorial(22)<F('0.000000001')
                u=F('0.000000001')
                coeff=(value-r*r)/(2*r)
                k+=-trig(r,0)+u+coeff*trig(r,1)+abs(coeff)*u
            upper=hi/2+max(F('1.151')*k,F('1.152')*k)-t
            assert upper<F('-.04')
            rows.append(dict(t=float(t),m=m,gap=float(t)-support(float(t),m),
                             proof_min_gap=float(-upper)))
    save('movingmean-corners',rows)


def random_tests():
    rng=np.random.default_rng(4620)
    rows=[]
    for d in (2,3,5):
        for mode in ('projectors','spill'):
            for budget in (.4,q,2.1,2.9,3.7,4.,9.,30.):
                gaps=[]
                diff=[]
                for n in range(36):
                    v=np.eye(d,dtype=complex)[:,0]
                    U=np.array([v,v])
                    V=U.copy()
                    m=0.
                    for h in rng.dirichlet(np.ones(4)):
                        W=np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))[0]
                        shares=np.eye(d)[:2] if mode=='projectors' else rng.dirichlet(
                            np.ones(3),size=d).T[:2]
                        m+=h*(shares[0]@abs(W.conj().T@v)**2)
                        for k,c in enumerate(shares):
                            P=(W*c)@W.conj().T
                            U[k]=expm(1j*h*budget*P)@U[k]
                            V[k]=W@(np.exp(1j*h*budget*c)*(W.conj().T@V[k]))
                    diff.append(np.linalg.norm(U-V))
                    cost=witness(v.conj()@U[0],v.conj()@U[1])
                    gaps.append(budget-cost)
                    assert cost<=hull(budget,m)+1.e-9 and cost<=budget+1.e-9
                    assert budget-cost>=.005*budget*(1-m)-1.e-9
                assert max(diff)<1.e-9
                rows.append(dict(d=d,mode=mode,t=budget,draws=len(diff),
                                 least_gap=min(gaps),integration_error=max(diff)))
    save('movingmean-random',rows)


def broken():
    # D(u) K D(u)^* is positive but does not preserve one common energy.
    rows=[]
    for f in (.5,.1,.01):
        x=q*f
        y=2*q-x
        c=sqrt((2*pi)**2-(x-q)**2)
        z=c*c/x
        w=z-y
        K=np.array([[x,c],[c,z]])
        assert np.linalg.eigvalsh(K)[0]>-1.e-9
        end=np.diag([1,np.exp(1j*w)])@expm(1j*(K-np.diag([0,w])))
        def ode(t,v):
            D=np.diag([1,np.exp(1j*w*t)])
            return 1j*D@K@D.conj().T@v
        sol=solve_ivp(ode,(0.,1.),np.array([1.,0.],complex),method="DOP853",
                      rtol=1.e-13,atol=1.e-14)
        err=np.linalg.norm(sol.y[:,-1]-[1j,0.])
        assert sol.success and np.linalg.norm(end[:,0]-[1j,0.])<1.e-9 and err<1.e-9
        rows.append(dict(occupied_mean=f,top_level=(x+z)/q,drive=w,
                         actual_error=err,wrong=1-f))
    save('movingmean-drive',rows)


def trials():
    rows=[]
    for case,h in [('stationary',0.),('visit',.25),('half',.5)]:
        # 10% blank, 80% ideal, 10% double-energy with an exchange.
        x=np.array([0.,1.,2.])
        weights=np.array([.1,.8,.1])
        a=x*np.array([1.,1.,1-h])
        b1=x-a
        amp=(np.exp(1j*q*(a-1))+np.exp(1j*q*b1))/2
        f=1-weights@abs(amp)**2
        alt=.05+.1*sin(q*(1-4*h)/2)**2
        assert abs(f-alt)<1.e-9
        rows.append(dict(case=case,duty=h,miss=f,bias=.0002,**choose(f)))
    save('movingmean-test',rows)


def main():
    certificate()
    random_tests()
    broken()
    trials()
    rows=[]
    for t in np.r_[np.linspace(0,4.5,361),q,2*a]:
        best=max(hull(t,m) for m in np.linspace(0,1,501))
        assert best<=t+1.e-9
        separate=hull(t,1)+hull(t,0)-1+R*cos(g)-b+R*cos(a)
        rows.append(dict(t=t,shared=best,separate=separate,
                         all_active=witness(np.exp(1j*t),1.+0j)))
    save('movingmean-data',rows)


if __name__=="__main__":
    main()
