"""52I. Offset sectors, relative loops and a calibrated blank."""
from math import pi,sin,log,ceil
import numpy as np
from scipy.linalg import expm
from scipy.optimize import linprog
from common import save


def loop(m,f,h,rng):
    # A single defining representation tensored with a determinant character.
    I=np.eye(m)
    P=np.diag([1.]+[0.]*(m-1))
    B=np.diag([0.]*(m-1)+[1.])
    U=np.linalg.qr(rng.normal(size=(m,m))+1j*rng.normal(size=(m,m)))[0]
    Q=P+(f+h)*I
    Z=B+f*I
    phase=expm(2j*pi*Q)
    V=expm(-2j*pi*Z)@phase
    psi=U[:,0]
    e=abs(V@U-U@V).max()
    prob=np.linalg.norm(psi-V@psi)**2/4
    single=np.linalg.norm(psi-phase@psi)**2/4
    ray=1-abs(np.vdot(psi,phase@psi))**2
    # A broken path-dependent scalar shift fails covariance under permutation.
    perm=I[::-1]
    defect=np.linalg.norm(perm@Q@perm-Z,2)
    assert max(abs(prob-sin(pi*h)**2),abs(single-sin(pi*(f+h))**2),
               abs(ray),abs(defect-abs(h)),e)<1.e-9
    return dict(modes=m,blank=f,mismatch=h,relative_dark=prob,
                controlled_dark=single,ray_error=abs(ray),swap_error=defect)


def analytic(d,p,a):
    return p*sin(pi*max(0.,d-a/p))**2


def allocate(d,p,a,n):
    # Among populations at distance d, allocate nonnegative residual on blank.
    x=np.linspace(0,d,n+1)
    x=np.unique(np.r_[x,min(d,a/p)])
    cost=np.sin(pi*(d-x))**2
    fit=linprog(cost,A_ub=x[None],b_ub=[a],A_eq=np.ones((1,len(x))),b_eq=[p],
                bounds=(0,None),method="highs")
    assert fit.success
    return fit.fun


def main():
    rng=np.random.default_rng(5209)
    rows=[]
    for m in [2,3,4,7]:
        for f in [0.,.037,.1,.5,.91]:
            for h in [0.,.02,.11]:
                rows.append(loop(m,f,h,rng))
    save("emptyarm-data",rows)
    offsets=[]
    for w in [.0001,.037,.1,.73,1.]:
        for n in [4,8,16,32]:
            x,p=np.polynomial.legendre.leggauss(n)
            f=w*(x+1)/2
            z=p@np.exp(2j*pi*f)/2
            exact=np.sinc(w)*np.exp(1j*pi*w)
            if n>=16:
                assert abs(z-exact)<1.e-9
            offsets.append(dict(width=w,n=n,blank_mean=w/2,relative_dark=0.,
                           absolute_dark=(1-z.real)/2,ray_return=abs(z)**2,
                           amplitude_error=abs(z-exact)))
    save("emptyarm-bands",offsets)
    checks=[]
    for d in [.037,.1,.19,.25]:
        for p in [.1,.37,.8]:
            for r in [0.,.2,.57,1.,1.2]:
                a=r*p*d
                val=allocate(d,p,a,160)
                e=abs(val-analytic(d,p,a))
                assert e<1.e-9
                checks.append(dict(d=d,bad=p,mean_bound=a,min_dark=val,error=e))
    save("emptyarm-lp",checks)
    tail=[]
    for a in [0.,.001,.002,.006,.01]:
        for p in np.linspace(.01,.5,99):
            tail.append(dict(mean_bound=a,bad=p,d=.1,dark=analytic(.1,p,a)))
    save("emptyarm-tail",tail)
    # Probability of zero flags in two disjoint stationary samples.
    cutoff=analytic(.1,.1,.002)
    monitor=ceil(log(.0125)/log(1-.018))
    test=ceil(log(.0125)/log(1-(cutoff-.001)))
    print(cutoff,monitor,test,.9999**(monitor+test),max(x["error"] for x in checks))


if __name__=="__main__":
    main()
