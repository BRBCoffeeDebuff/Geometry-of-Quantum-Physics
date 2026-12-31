"""Reciprocal thermal line for an independent angular label and mechanical energy."""
from math import pi,log,cos,sin,exp,sqrt
import numpy as np
from scipy.stats import binom
from common import save

beta0=log(4)


def device(theta,delta=0.,phase=0.):
    energy=np.array([0.,.5,1.,1.5+delta])
    clock=np.diag([0.,0.,1.,1.])
    T=np.zeros((4,4),complex)
    T[2:,:2]=np.array([[cos(theta),-sin(theta)*np.exp(1j*phase)],
                         [sin(theta)*np.exp(-1j*phase),cos(theta)]])
    assert np.max(abs(clock@T-T@clock-T))<1e-11
    return energy,T


def pair(energy,T,beta,d=1.,path_phase=0.,visibility=1.,wrong=False):
    # Make the full bipartite state. Columns of the right copy use the same basis.
    rho=np.diag(np.exp(-beta*energy))
    rho/=np.trace(rho)
    psi=np.sqrt(rho).ravel()
    b=exp(-beta*d/2)
    l=np.kron(T,np.eye(len(T)))@psi
    r=np.kron(np.eye(len(T)),T.conj().T if wrong else T.T)@psi
    a=np.vdot(l,l).real
    e=np.vdot(r,r).real
    dark=bright=0.
    # Random pi flips on the right path give the requested visibility.
    for sign in (1,-1):
        weight=(1+sign*visibility)/2
        x=sign*np.exp(1j*path_phase)*r
        u,v=(b*l-x)/sqrt(2*(1+b*b)),(b*l+x)/sqrt(2*(1+b*b))
        dark+=weight*np.vdot(u,u).real
        bright+=weight*np.vdot(v,v).real
    fail=(b*b*(1-a)+(1-e))/(1+b*b)
    assert abs(dark+bright+fail-1)<1e-11
    return a,e,dark,bright,fail


def paths(energy,T,beta,d=1.):
    z=sum(exp(-beta*u) for u in energy)
    a=e=dark=heat=wrong=inner=0.
    for j in range(len(T)):
        for i in range(len(T)):
            weight=abs(T[j,i])**2
            if weight<1e-25:
                continue
            up=weight*exp(-beta*energy[i])/z
            down=weight*exp(-beta*energy[j])/z
            gap=energy[j]-energy[i]
            a+=up
            e+=down
            inner+=sqrt(up*down)
            dark+=(exp(-beta*d/2)*sqrt(up)-sqrt(down))**2/(2*(1+exp(-beta*d)))
            heat+=gap*up
            if abs(gap-d)>1e-8:
                wrong+=up
    return a,e,dark,heat/a,wrong/a,inner/sqrt(a*e)


def checks():
    rows=[]
    cases=[("straight",0.,0.,0.),("cross",pi/2,0.,0.),
           ("mix",pi/4,0.,0.),("complex",.61,0.,1.23),("raised",0.,.07,0.)]
    for name,theta,delta,phase in cases:
        energy,T=device(theta,delta,phase)
        for beta in (.2,1.,beta0,4.,2.7):
            a,e,d,b,f=pair(energy,T,beta)
            a1,e1,d1,h,w,c=paths(energy,T,beta)
            err=max(abs(a-a1),abs(e-e1),abs(d-d1))
            assert err<1e-11
            if not delta:
                assert abs(e/a-exp(-beta))<1e-11
                assert abs(d-2*e*(1-c)/(2*(1+exp(-beta))))<1e-11
            if name=="cross":
                assert abs(h-1-.5*np.tanh(beta/4))<1e-11
            rows.append(dict(case=name,beta=beta,absorb=a,emit=e,ratio=e/a,goal=exp(-beta),
                    mean_heat=h,wrong_absorb=w,affinity=c,dark=d,bright=b,failed=f,
                    discrepancy=err))
    save("mirror-check",rows)
    scan=[]
    for beta in np.linspace(.01,5,201):
        a,e,d,b,f=pair(*device(pi/2),beta)
        _,_,d0,_,_=pair(*device(0.),beta)
        _,_,_,h,_,_=paths(*device(pi/2),beta)
        scan.append(dict(beta=beta,absorb=a,emit=e,ratio=e/a,dark_cross=d,dark_straight=d0,heat_cross=h))
    save("mirror-data",scan)


def risk():
    groups=65536
    rng=np.random.default_rng(3303001)
    cutoff=int(.004*groups)
    cases=[("straight",0.,0.,1.,False),("cross",pi/2,0.,1.,False),
           ("mix",pi/4,0.,1.,False),("phase_error",0.,.3,1.,False),
           ("lost_fringe",0.,0.,.95,False),("complex",.61,0.,1.,False),
           ("wrong_gate",.61,0.,1.,True)]
    rows=[]
    for name,theta,phase,vis,wrong in cases:
        a,e,d,b,f=pair(*device(theta,phase=1.23),beta0,path_phase=phase,visibility=vis,wrong=wrong)
        dark,bright,failed=rng.multinomial(groups,[d,b,f])
        rows.append(dict(case=name,groups=groups,dark=d,bright=b,failure=f,observed_dark=dark,
                     observed_bright=bright,observed_fail=failed,minimum_rejection=cutoff+1,
                     reject=dark>cutoff,max_false_alarm=binom.sf(cutoff,groups,.001),
                     max_miss=binom.cdf(cutoff,groups,max(0.,d-.001))))
    save("mirror-test",rows)


if __name__=="__main__":
    checks()
    risk()
