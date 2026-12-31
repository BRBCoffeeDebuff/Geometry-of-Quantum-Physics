"""Forced local oscillator and a three-setting circular statistic of final energy."""
import math
import numpy as np
from scipy.integrate import solve_ivp, quad
from scipy.special import eval_genlaguerre, gammaln
from join import save

PI=np.pi
T0=4*PI
F0=math.sqrt(8)/T0
BASE=(T0,F0,0.)
CASES={'base':BASE, 'zero':(T0,0.,0.),'half':(T0,F0/2,0.),
       'double':(T0,2*F0,0.),'long':(2*T0,F0,0.),'slow':(2*T0,F0/2,0.),
       'hold':(5.3*PI,F0,.73)}
N=12000
SIGMA=.06
OFFSET=.137
RNG=np.random.default_rng(271000)


def force(t, case):
    dur,amp,phase=case
    return amp*math.sin(PI*t/dur)**2*math.cos(t+phase)


def reference(case):
    # Integration independent of both state solvers.
    f=lambda t:force(t,case)*1j*np.exp(1j*t)/np.sqrt(2)
    return quad(f,0,case[0],complex_func=True,epsabs=1e-13,epsrel=1e-13)[0]


def mechanical(z,s,case,tol=1e-12):
    # Lab-frame canonical equations in q,p, in units scaled by sqrt(2).
    def deriv(t,y):
        q,p=np.split(y,2)
        return np.r_[p,-q+s*force(t,case)/np.sqrt(2)]
    y=np.array(z,dtype=complex,ndmin=1)
    sol=solve_ivp(deriv,(0,case[0]),np.r_[y.real,y.imag],method='DOP853',
                  rtol=tol,atol=tol*.05)
    assert sol.success
    r,i=np.split(sol.y[:,-1],2)
    return (r+1j*i)*np.exp(1j*case[0])


def quantum(case,s,dim,cols,tol):
    # Full time-dependent force, in the free interaction picture, no rotating wave drop.
    edges=np.sqrt(.5*np.arange(1,dim))[:,None]
    def deriv(t,y):
        a=y.reshape(dim,cols)
        u=np.exp(1j*t)
        f=np.zeros_like(a)
        f[1:]+=u*edges*a[:-1]
        f[:-1]+=u.conjugate()*edges*a[1:]
        return (1j*s*force(t,case)*f).ravel()
    sol=solve_ivp(deriv,(0,case[0]),np.eye(dim,cols,dtype=complex).ravel(),
                  method='DOP853',rtol=tol,atol=tol*.02)
    assert sol.success
    return abs(sol.y[:,-1].reshape(dim,cols))**2


def analytic(n,dim,mu):
    if mu==0:
        return np.eye(dim)[n]
    m=np.arange(dim)
    j=np.minimum(n,m)
    d=abs(m-n)
    return (np.exp(-mu+d*np.log(mu)+gammaln(j+1)-gammaln(j+d+1))
            *eval_genlaguerre(j,d,mu)**2)


def ceiling(mu):
    return np.sqrt((1+abs(np.cos(2*PI*mu)))/2)


def mechanics():
    refine=[]
    scan=[]
    states=[]
    for key,case in CASES.items():
        d=reference(case)
        mu=abs(d)**2
        if key!='hold':
            assert abs(mu-(case[0]*case[1])**2/32)<1e-12
        z=np.array([0.,.28+.37j,-.25j,1.8-1.4j])
        for dim,tol in [(10,2e-12),(16,2e-12),(36,2e-7),(36,2e-10),(36,2e-12)]:
            pm=quantum(case,1,dim,3,tol)
            errs=[]
            for n in (0,2):
                pr=analytic(n,dim,mu)
                errs.append(abs(pr-pm[:,n]).sum()+max(0.,1-pr.sum()))
            f=mechanical(z,1,case,tol)
            err=max(abs(f-z-d))
            refine.append(dict(case=key,size=dim,tolerance=tol,classical=err,
                               prob0_l1=errs[0],prob2_l1=errs[1],
                               normalization=max(abs(pm.sum(axis=0)-1))))
        assert max(err,*errs)<1e-8
        g=mechanical(z,-1,case)
        q=quantum(case,-1,dim,3,tol)
        assert np.max(abs(pm-q))<1e-10
        defect=np.max(abs(abs(f)**2+abs(g)**2-2*abs(z)**2-2*mu))
        assert defect<1e-8
        scan.append(dict(case=key,duration=case[0],peak_scale=case[1],phase=case[2],
                         dreal=d.real,dimag=d.imag,mu=mu,classical=abs(f[0])**2,
                         mean_work0=np.arange(dim)@pm[:,0],mean_work2=(np.arange(dim)-2)@pm[:,2],
                         second_difference_error=defect,ceiling=ceiling(mu)))
        for n in (0,2):
            for m,p in enumerate(pm[:,n]):
                states.append(dict(case=key,initial=n,final=m,energy_change=m-n,
                                   chance=p,formula=analytic(n,dim,mu)[m]))
    save('resonance-refine',refine)
    save('resonance-force',scan)
    save('resonance-energy',states)
    print('Maximum balance error',max(r['second_difference_error'] for r in scan))


def design():
    clean=float(ceiling(.25-.03))
    upper=clean+.01
    lower=math.exp(-.5*(2*PI*SIGMA)**2)*math.cos(2*PI*.01)-.01
    radius=2*math.sqrt(math.log(4/.01)/N)
    need=math.ceil((2*(math.sqrt(math.log(4/.01))+math.sqrt(math.log(4/.05)))/(lower-upper))**2)
    save('resonance-design',[dict(clean_ceiling=clean,upper=upper,lower=lower,
                                launches=N,radius=radius,cut=upper+radius,sufficient=need)])
    print('Classical upper, quantum lower, cutoff, size',upper,lower,upper+radius,need)
    return upper+radius


def simulations(cut):
    # Initial thermal mixture, no label visible in the final-energy statistic.
    dim=64
    cols=24
    pm=quantum(BASE,1,dim,cols,2.e-12)
    branch=quantum(BASE,-1,dim,cols,2.e-12)
    assert np.max(abs(pm-branch))<1e-10
    assert max(abs(pm.sum(axis=0)-1))<1e-9
    for n in range(cols):
        assert abs(pm[:,n]-analytic(n,dim,.25)).sum()<1e-8
    # Cumulative probabilities are only normalized to undo roundoff of the solver.
    pm=pm/pm.sum(axis=0)
    shifts={s:mechanical(0.,s,BASE)[0] for s in (-1,0,1)}
    summaries=[]
    hist=[]
    phases=[]
    for model in ('thermal_ladder','gaussian','rest','two_axes','rounded','anticipates'):
        s=RNG.choice([-1,0,1],p=[.25,.50,.25],size=N)
        move=np.array([shifts[j] for j in s])
        if model=='thermal_ladder':
            i=RNG.geometric(1/1.4,N)-1
            assert max(i)<cols
            out=i.copy()
            for n in np.unique(i):
                sel=(s!=0)&(i==n)
                out[sel]=RNG.choice(dim,sel.sum(),p=pm[:,n])
            before=i+.5
            raw=out+.5
        else:
            z=np.zeros(N,complex)
            if model in ('gaussian','rounded'):
                z=math.sqrt(.45)*(RNG.normal(size=N)+1j*RNG.normal(size=N))
            if model=='two_axes':
                z=RNG.choice([.2+.35j,-1.6+.4j],N)
            if model=='anticipates':
                z=-move
            raw=np.abs(z+move)**2
            before=abs(z)**2
        work=raw-before
        value=(np.rint(raw-.5)+.5 if model=='rounded' else raw)
        read=value+OFFSET+RNG.normal(scale=SIGMA,size=N)
        # Record all three settings including counts, histograms, score components.
        for j in (-1,0,1):
            u=read[s==j]
            moments=np.exp(2j*PI*u)
            phases.append(dict(model=model,s=j,n=len(u),sum_cos=moments.real.sum(),
                               sum_sin=moments.imag.sum(),mean_reading=u.mean()))
            edges=np.r_[-np.inf,np.arange(-.5,5.501,.025),np.inf]
            counts,_=np.histogram(u,edges)
            assert counts.sum()==len(u)
            for l,h,v in zip(edges,edges[1:],counts):
                hist.append(dict(model=model,s=j,left=l,right=h,count=v))
        c=abs(np.mean(np.exp(2j*PI*read)))
        driven=work[s!=0]
        summaries.append(dict(model=model,n=N,missing=0,mean_work_driven=driven.mean(),
                              variance_work_driven=driven.var(),third_driven=np.mean((driven-driven.mean())**3),
                              ideal=abs(np.mean(np.exp(2j*PI*value))),measured=c,
                              above=int(c>cut)))
        print(model,c)
    save('resonance-readings',hist)
    save('resonance-angles',phases)
    save('resonance-test',summaries)


if __name__=='__main__':
    mechanics()
    simulations(design())
