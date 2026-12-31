"""Heralding a weak pulse. Exact ray comparisons versus a physical vacuum filter."""
from math import ceil,exp,expm1,log,sqrt,sinh
import numpy as np
from scipy.special import i0
from scipy.optimize import brentq
from scipy.stats import poisson
from common import save


def mixture_limit(s):
    x=brentq(lambda v:v*np.tanh(v)-s,0.,s+2)
    a=x*x/s
    return a,exp(-a)*sinh(x)**2/s


def phase(t,s,n):
    z=np.sqrt(t*s)*np.exp(2j*np.pi*np.arange(n)/n)
    # Phase-resolved coherent amplitudes after projection off the vacuum.
    return np.exp(-t-s)*np.mean(abs(np.expm1(z))**2)


def physical(t,s,p=.7):
    u=2*sqrt(t*s)
    return exp(-t-s)*(i0(u)-1),exp(-t-s)*(i0(u*p)*i0(u*(1-p))-1)


def series(t,s,n,p=.7):
    # Fock probabilities for the pulse and a coherent test after mode splitting.
    k=np.arange(n+1)
    a=poisson.pmf(k,t)
    b=poisson.pmf(k,s)
    first=poisson.pmf(k,s*p)
    second=poisson.pmf(k,s*(1-p))
    incoming=np.outer(poisson.pmf(k,t*p),poisson.pmf(k,t*(1-p)))
    incoming[0,0]=0.
    return a[1:]@b[1:],first@incoming@second


def fidelity(t,s,eta,f):
    # The flag is positive on every nonvacuum and on fraction f of vacua.
    # Branch loss follows the flag. Null probabilities are joint with success.
    p=-expm1(-t)+f*exp(-t)
    h=exp(-eta*t-s)*i0(2*sqrt(t*s*eta))-(1-f)*exp(-t-s)
    z=exp(-eta*t)-(1-f)*exp(-t)
    m=(exp(s)*h-z)/(s*p)
    q=(sinh(s)/s)**2
    bound=(m-sqrt(max(0,(q-1)*(q-m*m))))/q
    one=eta*t*exp(-eta*t)/p
    assert bound<one+1e-10 and abs(m-exp(-eta*t)*(i0(2*sqrt(t*s*eta))-1)/(s*p))<1e-9
    return dict(flag=p,joint=h,joint_blank=z,score=m,overlap_lower=bound,
                one=one,distance_upper=sqrt(2*(1-bound)),
                attempts=1/p,fail_100=(1-p)**100,
                attempts99=ceil(log(.01)/log(1-p)))


def controls():
    rows,grid,stats=[],[],[]
    for t in [.001,.01,.05,.1,.25,.5,1.]:
        for s in [.05,.25,.5,1.]:
            good,bad=physical(t,s)
            x,limit=mixture_limit(s)
            for n in [2,4,8,16,32,64]:
                v,w=series(t,s,n)
                phase_val=phase(t,s,n)
                # Relative path phase is averaged separately.
                angle=np.arange(n)*2*np.pi/n
                mixed=exp(-t-s)*np.mean(i0(2*sqrt(t*s)*abs(.7+.3*np.exp(1j*angle)))-1)
                grid.append(dict(t=t,s=s,n=n,pure_error=abs(v-good),
                                 mixed_error=abs(w-bad),phase_error=abs(phase_val-good),
                                 dephase_error=abs(mixed-bad)))
                if n==64:
                    assert max(abs(v-good),abs(w-bad),abs(phase_val-good),abs(mixed-bad))<1e-9
            f=fidelity(t,s,1.,0.)
            assert abs(good-f['joint'])<1e-9
            rows.append(dict(t=t,s=s,ideal=good,dephased=bad,
                conditional_ideal=good/f['flag'],conditional_dephased=bad/f['flag'],
                classical_strength=x,classical_max=limit,witness=f['flag']*s*(f['score']-limit),
                **f))
            for eta in [1.,.9,.5,.25,0.]:
                for false in [0.,.001]:
                    stats.append(dict(t=t,s=s,transmission=eta,false_flag=false,
                                      **fidelity(t,s,eta,false)))
    save('herald-data',rows)
    save('herald-grid',grid)
    save('herald-loss',stats)
    a,b=physical(.1,1.)
    save('herald-test',[dict(ideal=a,dephased=b,threshold=(a+b)/2,bias=.001,risk=.01,
        launches=ceil(log(100)/(2*((a-b)/2-.001)**2)))])


def ignored():
    rows=[]
    for t in [.001,.01,.05,.1,.25,.5,1.]:
        p=-expm1(-t)
        for n in [1,2,3,4,6,16,128]:
            phase_angles=np.arange(n)*2*np.pi/n
            strength=1.
            kernel=exp(-t)*np.exp(t*np.exp(1j*phase_angles))
            # Norm of forced projected success vector if no average change
            # against every wave probe, and failure is vacuum.
            forced=(np.mean(abs(kernel)**2)-exp(-2*t))/p**2
            z=sqrt(t*strength)*np.exp(1j*phase_angles)
            unmeasured=exp(-t-strength)*np.mean(np.exp(2*z.real))
            measured=phase(t,strength,n)+exp(-t-strength)
            diff=unmeasured-measured
            assert abs(diff-2*exp(-t-strength)*np.mean(np.expm1(z).real))<1e-9
            rows.append(dict(t=t,phases=n,projected_square=forced,
                ignored_change=diff,per_success=diff/p))
    save('herald-ignored',rows)


def classical():
    rows=[]
    for s in [.05,.25,.5,1.]:
        r,m=mixture_limit(s)
        for n in [41,401,4001,40001]:
            x=np.linspace(0,4,n)
            # Directly scan aligned positive labels and check other angles at
            # the optimum by displacement distances, without a Fock expansion.
            q=np.exp(-x)*(np.cosh(2*np.sqrt(s*x))-1)/(2*s)
            theta=np.arange(1024)*2*np.pi/1024
            z=np.sqrt(r)*np.exp(1j*theta)
            outputs=[np.exp(-abs(z-np.sqrt(s)*1j**i)**2) for i in range(4)]
            y=(exp(s)*np.mean(outputs,axis=0)-exp(-r))/s
            assert abs(y.max()-m)<1e-9
            rows.append(dict(s=s,strength=r,limit=m,grid=n,
                             strength_grid=x[np.argmax(q)],discrepancy=abs(m-q.max()),
                             angular_low=y.min(),angular_high=y.max()))
    save('herald-wave',rows)


if __name__=='__main__':
    controls()
    ignored()
    classical()
