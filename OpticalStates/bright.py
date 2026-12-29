"""39E. Is the initial wave bright enough to pass the classical barrier?"""
import numpy as np
from math import sqrt,ceil,log,exp,pi
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from common import save,read
from chirp import F

G=1/128
T=F/G**2


def necessary(g=G,q=0.,d=.25):
    L=.5-2*q
    h=d*(L-d)/(2*g)
    return d if h<=sqrt(d) else .25*(h+d/h)**2


def check(g,q,d):
    # Largest possible fall in the real field quadrature between the two levels
    target=d*(.5-2*q-d)
    def f(a):
        return 2*g*(sqrt(a)+sqrt(a-d))-target
    if f(d)>=0:
        return d
    return brentq(f,d,1.e5,xtol=1.e-13)


def solve(actions,phases,tol,lab=False):
    r=np.sqrt(actions)
    x,y=r*np.cos(phases),r*np.sin(phases)
    if lab:
        def rhs(t,u):
            X,Y,P,theta=u.reshape(4,-1)
            arg=theta-.5*t*(t/T-1)
            c,s=np.cos(arg),np.sin(arg)
            return np.concatenate((Y+G*s,-X+G*c,-2*G*(X*s+Y*c),2*P))
        u0=np.concatenate((x,y,np.zeros_like(x),np.zeros_like(x)))
    else:
        def rhs(t,u):
            X,Y,k=u.reshape(3,-1)
            f=2*k-.5-t/T
            return np.concatenate((-f*Y,f*X+G,-2*G*Y))
        u0=np.concatenate((x,y,np.zeros_like(x)))
    s=solve_ivp(rhs,(0,T),u0,method="DOP853",rtol=tol,atol=tol/40,t_eval=[T])
    assert s.success
    X,Y,P=s.y[:,-1].reshape(4 if lab else 3,-1)[:3]
    return P,abs(P+X*X+Y*Y-actions)


def run():
    limit=necessary()
    intervals=[]
    for q in [0.,.01,.025,.05,.125,.25]:
        for g in [G,.95*G,1.05*G,1/64,1/256]:
            for d in [.125,.2,.25,.3,.375]:
                a=necessary(g,q,d)
                b=check(g,q,d)
                assert abs(a-b)<1.e-9
                intervals.append(dict(q=q,g=g,d=d,required=a,root=b,difference=abs(a-b),
                                      mean_ceiling=min(1.,1/a),monitor_valid=int(a>2.5)))
    save('bright-cut',intervals)
    phases=2*pi*np.arange(32)/32
    A=np.array([0.,1.,2.5,4.,limit,4.25,4.5,5.,6.,8.,16.])
    J=np.repeat(A,len(phases))
    angles=np.tile(phases,len(A))
    z,e=solve(J,angles,1.e-11)
    print('initial',z.reshape(len(A),-1).max(axis=1),flush=True)
    assert max(z[J<=limit-1.e-10])<.25
    rows,grid,sub=[],[],[]
    for a in A:
        v=z[J==a]
        rows.append(dict(action=a,minimum=v.min(),maximum=v.max(),sample_hit=np.mean(v>=.5),
              sampled_possible=int(max(v)>=.5),rare_rate=(1/a if a>=1 and max(v)>=.5 else 0.),
              allowed_cost=int(a>=limit),flag=int(a>2.5)))
        for m in [4,8,16,32]:
            u=v[::32//m]
            grid.append(dict(action=a,m=m,maximum=max(u),fraction=np.mean(u>=.5)))
        sub.append(np.flatnonzero(J==a)[np.argmax(v)])
    save('bright-data',rows)
    save('bright-grid',grid)
    save('bright-scan',[dict(action=a,phase=b,k=c,balance=d) for a,b,c,d in zip(J,angles,z,e)])
    checks=[]
    for lab,tol in [(False,1.e-8),(False,1.e-12),(True,1.e-11),(True,1.e-13)]:
        u,err=solve(J[sub],angles[sub],tol,lab)
        for i,k in enumerate(sub):
            checks.append(dict(action=J[k],phase=angles[k],lab=int(lab),tol=tol,k=u[i],
                      k_error=abs(u[i]-z[k]),balance=err[i],
                      same_class=int((u[i]>=.5)==(z[k]>=.5))))
    assert all(r['same_class'] for r in checks)
    assert max(r['k_error'] for r in checks if r['tol']==1.e-13)<1e-9
    save('bright-check',checks)
    ref=next(v for v in read('chirp-data') if v['pulse']=='matched' and float(v['g'])==G)
    p=float(ref['center'])
    b=.04
    margin=min(.25,p-.25)-b
    n=ceil(log(200)/margin**2)
    save('bright-test',[dict(Jmin=limit,mean_bound=1/limit,p=p,threshold=.25,bias=b,
                       per_arm=n,risk=2*exp(-n*margin**2))])
    alt=[]
    for m in (100,1000,100000):
        eps=.01/m
        big=1+9/eps
        alt.append(dict(n=m,rare=eps,large=big,mean=(1-eps)+eps*big,
                    prob_all_usual=exp(m*np.log1p(-eps)),population_flag=eps))
    save('bright-tail',alt)


if __name__=='__main__':
    run()
