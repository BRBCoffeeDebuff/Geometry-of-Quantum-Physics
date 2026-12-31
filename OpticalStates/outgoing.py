"""Destructive instrument and its indistinguishable energy destinations."""
from math import ceil, log
from itertools import product

import numpy as np
from scipy.stats import binom, poisson
from common import save


def monitors():
    rows=[]
    dark=.001
    for eta in [.6,.2,0.]:
        for L in [3,6,12,24]:
            n=np.arange(L)
            p=poisson.pmf(n,.5)
            q=np.outer(p,p)
            for model,f,g in [('captured',0.,0.),('pass',1.,1.),('leak',.1,0.),
                              ('wrong receiver',0.,0.),('blind',0.,1.)]:
                # Conditional thinning, followed by an independent detection stage.
                quiet=[]
                for t,eff in [(f,eta),(g,0. if model=='blind' else eta)]:
                    prob=binom.pmf(n[None,:],n[:,None],t)
                    quiet.append(prob@((1-eff)**n))
                no=np.outer(*quiet)
                raw=np.sum(q*(1-(1-dark)*no))
                expected=1-(1-dark)*np.exp(-.5*eta*(f+(0. if model=='blind' else g)))
                escape=1-np.exp(-.5*(f+g))
                if L==24:
                    assert abs(expected-raw)<1e-9
                rows.append(dict(model=model,efficiency=eta,cutoff=L,
                                 measured=raw,analytic=expected,error=abs(expected-raw),
                                 nonvacuum=escape,mean_out=.5*(f+g)))
    save("outgoing-data",rows)
    a=dark
    b=1-(1-dark)*np.exp(-.5*.1*.6)
    bias=.0015
    n=ceil(log(100)/(2*((b-a)/2-bias)**2))
    save("outgoing-test",[dict(vacuum=a,leak=b,threshold=(a+b)/2,bias=bias,
                               risk=.01,launches=n,
                               corrected_limit_at_dark=((b-a)/2)/(1-dark),
                               nonempty_limit=((b-a)/2)/((1-dark)*.6))])


def trace_norm(a):
    return np.sum(np.abs(np.linalg.eigvalsh(a)))


def blocks():
    # One-excitation two-arm inputs. Reference has Schmidt basis |0>, |1>.
    # The first response prepares cos(u)|vac>+sin(u)|one>, the second is quiet.
    p=.5*np.exp(-1.)
    eff=.6
    gap=.125
    rows=[]
    for angle,u in product([0.,.02,.1],repeat=2):
        c,s=np.cos(angle),np.sin(angle)
        R=np.array([[c,s],[-s,c]])
        vac=np.array([1.,0.])
        rem=[np.array([np.cos(u),np.sin(u)]),vac]
        D=2*p*gap**2*s*s
        L=eff*p*np.sin(u)**2
        cost=(D/gap**2+L/eff)/p
        bound=np.sqrt(2*cost)
        for x in [.7,.5,1.]:
            # Kraus construction with explicit input, field and reference indices
            b=np.sqrt([x,1-x])
            psi=np.diag(b).reshape(-1)
            rho=np.outer(psi,psi)
            actual=np.zeros((8,8))
            ideal=np.zeros_like(actual)
            check=0.
            ID=np.eye(2)
            for j in range(2):
                k=np.kron(np.outer(np.kron(ID[j],rem[j]),R[j]),ID)
                m=np.kron(np.outer(np.kron(ID[j],vac),ID[j]),ID)
                actual+=k@rho@k.T
                ideal+=m@rho@m.T
                # Trace norm of the difference of two subnormalized pure states
                weight=np.sum((R[j]*b)**2)
                overlap=(b[j]**2)*R[j,j]*rem[j][0]
                check+=.5*np.sqrt(max(0.,(weight+b[j]**2)**2-4*overlap**2))
            dist=.5*trace_norm(actual-ideal)
            assert abs(np.trace(actual)-1)<1e-13
            assert abs(dist-check)<1e-9 and dist<=bound+1e-11
            rows.append(dict(angle=angle,remnant_angle=u,schmidt=x,score=D,
                             residual_click=L,trace_distance=dist,analytic=check,
                             bound=min(1.,bound)))
    save("outgoing-reference",rows)


def countermodels():
    # Basis of input blank and one excitation in A or B.
    # Output: classical register, optical field, pad, hidden port.
    # Each has a blank and two labels, register energies are zero.
    energy=np.array([0,1,1])
    states=list(product(range(3),repeat=4))
    H=np.array([energy[f]+energy[k]+energy[h] for r,f,k,h in states])
    a=np.array([0,np.sqrt(.7),1j*np.sqrt(.3)])
    rows=[]
    for rule in ['correct','opposite','hidden','pass','delayed release']:
        for time in [1,2]:
            V=np.zeros((81,3))
            for n in range(3):
                f=k=h=0
                if rule=='pass' or (rule=='delayed release' and time==2):
                    f=n
                elif rule=='opposite':
                    k=3-n if n else 0
                elif rule=='hidden':
                    h=n
                else:
                    k=n
                V[states.index((n,f,k,h)),n]=1
            assert np.linalg.norm(V.T@V-np.eye(3))==0
            assert np.linalg.norm(H[:,None]*V-V*energy[None,:])==0
            p=abs(V@a)**2
            r,f,k,h=np.array(states).T
            rows.append(dict(rule=rule,time=time,first=p@(r==1),second=p@(r==2),
                             field=p@(f>0),pad=p@(k>0),named=p@((k==r)&(r>0)),
                             hidden=p@(h>0),sum=p@H))
    save("outgoing-balance",rows)
    tail=[]
    for n in [1,2,4,8,12]:
        w=poisson.pmf(n,.5)*np.exp(-.5)
        for out in [1,n,1e12]:
            tail.append(dict(input_a=n,input_b=0,output_occupation=out,weight=w,
                             signal_probability=w*(1-.4**out),mean_out=w*out,
                             conditional_nonempty=1))
    save("outgoing-tail",tail)
    # Same marginal phase laws, but a common phase leaves one dark input direction.
    dark=np.array([1.,-1.])/np.sqrt(2)
    p0=.5*np.exp(-1.)
    independent=p0*np.eye(2)
    shared=p0*np.ones((2,2))
    save("outgoing-phase",[dict(phase=name,one_total=np.trace(m),
                                dark_direction=dark@(m@dark),corrected_click=.6*(dark@(m@dark)))
                          for name,m in [('independent',independent),('shared',shared)]])


if __name__=="__main__":
    monitors()
    blocks()
    countermodels()
