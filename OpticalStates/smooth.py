"""39D. Same swept Hamiltonian, continuous action variables. No click model."""
from math import pi,exp,log,ceil,sqrt
import numpy as np
from scipy.integrate import solve_ivp
from common import read,save
from chirp import F,W


def run_wave(q,g,phases,mode='ramp',tol=1e-11,points=257):
    """Complex wave in the instantaneous rotor frame. Integrate the work independently."""
    T=1/g if mode=='follow' else F/g**2
    gain=0. if mode=='off' else g
    def pitch(t):
        if mode=='follow':
            return q-.5+1-(1-g*t)**2
        return W*(t/T-.5)
    def rhs(t,u):
        x,y,w=u.reshape(3,-1)
        k=1-x*x-y*y
        f=2*(q+k)-1-2*pitch(t)
        return np.concatenate((-f*y,f*x+gain,-4*gain*pitch(t)*y))
    u0=np.array([np.cos(phases),np.sin(phases),np.zeros_like(phases)])
    times=np.linspace(0,T,points)
    sol=solve_ivp(rhs,(0,T),u0.ravel(),rtol=tol,atol=tol/30,t_eval=times,method='DOP853')
    assert sol.success
    x,y,w=sol.y.reshape(3,-1,points)
    k=1-x*x-y*y
    work=w+2*gain*(x-u0[0,:,None])
    err=k*(k+2*q-1)-work
    return times,k,work,max(abs(err).ravel())


def bare(q,g,phase,tol):
    """Independent laboratory quadratures, angle, momentum and optical action balance."""
    T=F/g**2
    def rhs(t,y):
        x,z,theta,P=y
        phi=W*t*(t/T-1)
        a=theta-phi
        c,s=np.cos(a),np.sin(a)
        return [z+g*s,-x+g*c,2*P,-2*g*(x*s+z*c)]
    sol=solve_ivp(rhs,(0,T),[np.cos(phase),np.sin(phase),0.,q],rtol=tol,atol=tol/40,method='DOP853')
    assert sol.success
    x,y,theta,P=sol.y
    return len(sol.t)-1,P[-1]-q,max(abs(P+x*x+y*y-1-q))


def run():
    stats,samples,refine,controls,trace,tests,averages=[],[],[],[],[],[],[]
    qdata=read('chirp-data')
    n=128
    phases=2*pi*np.arange(n)/n
    for inv in (16,32,64,128):
        print(inv,flush=True)
        g=1/inv
        ref=next(v for v in qdata if v['pulse']=='matched' and float(v['g'])==g)
        d=2*sqrt(g)
        upper=d+2*g*(1+sqrt(1-d))/d
        averages.append(dict(g=g,d=d,classical_bound=min(1.,upper),quantum_mean=float(ref['mean'])))
        for q in [-.25,0.,.125,.25]:
            # Resolve the sampled motion more finely on long sweeps.
            T=F/g**2
            tol=1e-13 if inv==128 and q==0 else 1e-11
            t,k,w,err=run_wave(q,g,phases,tol=tol,points=1+int(ceil(5*T)))
            final=k[:,-1]
            assert err<2e-8,(inv,q,err)
            stats.append(dict(g=g,q=q,t=T,max_motion=max(abs(k).ravel()),min_final=min(final),
                max_final=max(final),fraction=np.mean(final>=.5),work_check=err,
                quantum={-.25:ref['left'],0.:ref['center'],.25:ref['right']}.get(q,'')))
            for j,phase in enumerate(phases):
                samples.append(dict(g=g,q=q,angle=phase,final=final[j],work=w[j,-1],
                            min_path=min(k[j]),max_path=max(k[j])))
            for size in (8,16,32,64,128):
                u=final[::n//size]
                refine.append(dict(g=g,q=q,count=size,mean=u.mean(),min=min(u),max=max(u),
                                  hits=np.mean(u>=.5)))
            if inv==128 and q==0:
                assert max(abs(k).ravel())<1/8
                for j in range(0,len(t),5):
                    trace.append(dict(time=t[j],fraction=t[j]/T,low=min(k[:,j]),
                                      high=max(k[:,j]),one=k[0,j]))
                for tol in [1e-8,1e-11,1e-12]:
                    u=run_wave(q,g,phases,tol=tol,points=2)[1][:,-1]
                    tests.append(dict(method='rotating',tol=tol,phase='',steps='',error=max(abs(u-final)),
                                     balance=''))
                assert tests[-1]['error']<1e-9,tests[-1]
                for j in [0,32,80]:
                    for tol in [1e-8,1e-11,1e-13]:
                        steps,z,b=bare(q,g,phases[j],tol)
                        tests.append(dict(method='bare',tol=tol,phase=phases[j],steps=steps,
                                          error=abs(z-final[j]),balance=b))
                    assert tests[-1]['error']<1e-9,tests[-1]
    g=1/128
    for mode in ['off','follow']:
        errors=np.array([0.,.01,-.01,.1,-.1,1.,pi])
        t,k,w,err=run_wave(0.,g,-pi/2+errors,mode,tol=1e-12,points=513)
        for j,e in enumerate(errors):
            controls.append(dict(mode=mode,error=e,T=t[-1],final=k[j,-1],max_path=max(k[j]),
                       work=w[j,-1],work_check=err))
        if mode=='off':
            assert max(abs(k).ravel())<1e-9
        else:
            assert max(abs(k[0]-1+(1-g*t)**2))<1e-9
            save('smooth-follow',[dict(t=x,target=1-(1-g*x)**2,exact_start=k[0,i],
                 wrong=k[4,i],opposite=k[-1,i]) for i,x in enumerate(t)])
    primary=next(v for v in stats if v['g']==g and v['q']==0.)
    p=float(primary['quantum'])
    d=1/8
    bound=d+2*g*(1+sqrt(1+d))/d
    assert bound<.5
    b=.02
    c=.25
    m=min(c,p-c)-b
    N=ceil(log(200)/(2*m*m))
    save('smooth-test',[dict(g=g,d=d,required_L0=bound,allowed_abs_q=(.5-bound)/2,
               quantum=p,threshold=c,bias=b,N=N,risk=2*exp(-2*N*m*m))])
    for name,rows in [('data',stats),('sample',samples),('grid',refine),('control',controls),
                       ('trace',trace),('rk',tests),('average',averages)]:
        save('smooth-'+name,rows)


if __name__=='__main__':
    run()
