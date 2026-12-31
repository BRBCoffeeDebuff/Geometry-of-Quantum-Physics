"""39F. Direct sector propagation and mean-free coherent-state bounds for the two arms."""
from math import ceil, exp, log, pi, sqrt
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import gammainc
from common import save
from chirp import local_steps

F=log(2)/(2*pi)


def integrate(g,cut=6,tol=1.e-11,highest=12):
    # Dimensionless rotor momenta k; separate conserved sectors for input photon numbers.
    tmax=F/g**2
    k=np.arange(-cut,cut+1)
    n=np.arange(highest+1)
    psi=np.zeros((len(n),len(k)),complex)
    psi[:,cut]=1.
    links=np.sqrt(np.maximum(n[:,None]-k[:-1],0))
    def rhs(t,x):
        z=x.reshape(psi.shape)
        y=np.zeros_like(z)
        phi=.5*t*(t/tmax-1.)
        up=1j*g*links*np.exp(1j*(2*k[:-1]*t-phi))
        y[:,1:]=up*z[:,:-1]
        y[:,:-1]-=up.conj()*z[:,1:]
        return y.ravel()
    s=solve_ivp(rhs,(0,tmax),psi.ravel(),method='DOP853',t_eval=[tmax],rtol=tol,atol=tol/40)
    assert s.success
    p=abs(s.y[:,-1].reshape(psi.shape))**2
    return dict(hit=p[:,cut+1:].sum(axis=1),two=p[:,cut+2:].sum(axis=1),
                back=p[:,:cut].sum(axis=1),rest=p[:,cut],err=abs(p.sum(axis=1)-1))


def frame(n,g,cut=6):
    # Independent photon-number coordinates, Taylor propagation in the swept frame.
    M=n+cut
    T=F/g**2
    u=np.eye(M+1,dtype=complex)[:,n]
    rate=.5/T
    start=1.-n-.25
    steps=ceil(T*(M*(M-1)/2+2*(abs(start)+1)*M+1)/2.2)
    h=T/steps
    for j in range(0,steps,768):
        v=np.arange(j,min(j+768,steps))
        for m in local_steps(start+rate*h*v,np.full(len(v),h),rate,g,M,26):
            u=m@u
    return steps,np.sum(abs(u[:n])**2),abs(u@u.conj()-1)


def ceiling(a,b):
    u=(b-a+sqrt(a*a+b*b))/b
    return u,exp(-u)*u*(a+.5*b*u)


def bracket(r,x):
    mass=np.exp(-x)
    hit=r[0]*mass
    for n,t in enumerate(r[1:],1):
        mass=mass*x/n
        hit=hit+t*mass
    mon=gammainc(3,x)
    tail=gammainc(len(r),x)
    return hit-mon,hit-mon+tail


def decision(ceiling,photon,bias=.04,arms=2):
    gap=(photon-ceiling)/2-bias
    if gap<=0:
        return dict(threshold=(photon+ceiling)/2,margin=gap,N='',risk='')
    m=ceil(arms*log(200)/(2*gap**2))
    return dict(threshold=(photon+ceiling)/2,margin=gap,N=m,risk=2*exp(-2*m*gap**2/arms))


def run():
    main,grid,checks,sharp,curves,decisions,tests=[],[],[],[],[],[],[]
    for d in [32,64,128]:
        print(d,flush=True)
        g=1/d
        ref=integrate(g)
        for n,h in enumerate(ref['hit']):
            main.append(dict(g=g,n=n,**{k:v[n] for k,v in ref.items()},limit=1-2.**(-n)))
        for cut,tol in [(6,1e-7),(6,1e-9),(4,1.e-11),(7,1.e-11),(6,1e-12)]:
            if d!=128 and (cut,tol) not in [(7,1.e-11),(6,1e-12)]:
                continue
            b=integrate(g,cut,tol)
            err=abs(b['hit']-ref['hit'])
            grid.append(dict(g=g,cut=cut,tol=tol,low=max(err[:4]),worst=max(err),norm=max(b['err'])))
            if cut>=6 and tol<=1.e-11:
                assert max(err)<1e-9
        r=ref['hit']
        if d==128:
            for n in [1,2]:
                count,h,err=frame(n,g)
                checks.append(dict(n=n,g=g,steps=count,frame=h,prob_error=abs(h-r[n]),norm=err))
                assert abs(h-r[n])<1.e-9
        # The uniform mesh bounds on [0,6] use |D''|<=4 for both completions.
        for K in [2,3,5,8,12]:
            for m in [120,1200,12000,120000]:
                x=np.linspace(0,6,m+1)
                lo,hi=bracket(r[:K+1],x)
                j=np.argmax(lo)
                sharp.append(dict(g=g,K=K,intervals=m,arg=x[j],lower=lo[j],
                        upper=max(hi)+.5*(6/m)**2,tail_at_peak=hi[j]-lo[j]))
        for x in np.linspace(0.,4.,201):
            lo,hi=bracket(r,x)
            curves.append(dict(g=g,mean=x,low=lo,high=hi,monitor=gammainc(3,x),
                              infinite=1-exp(-.5*x)-gammainc(3,x),
                              safe=exp(-x)*x*(.5+.425*x)))
        for x in [0.,.5,1.,1.25,1.5,2.,4.,10.,100.]:
            lo,hi=bracket(r,x)
            tests.append(dict(g=g,mean=x,low=lo,high=hi,monitor=gammainc(3,x),
                omit_high=exp(-x)*x*(r[1]+.5*r[2]*x),
                always_bright_mix=.99*lo-.01))
    for name,b,arms in [('two_calibrations',.85,2),('one_calibration',1.,2),('direct',None,1)]:
        u,c=(1.,exp(-1)) if b is None else ceiling(.5,b)
        p=1. if b is None else .48
        decisions.append(dict(design=name,mean=u,ceiling=c,photon_floor=p,bias=.04,
                         arms=arms,**decision(c,p,arms=arms)))
    for name,rows in [('data',main),('grid',grid),('frame',checks),('bounds',sharp),
                      ('profiles',curves),('test',decisions),('control',tests)]:
        save('poisson-'+name,rows)


if __name__=='__main__':
    run()
