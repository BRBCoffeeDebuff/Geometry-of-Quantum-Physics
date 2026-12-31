"""66K. Energy left by finite clocks. Independent primal and dual calculations."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.optimize import linprog
rng=np.random.default_rng(66011)


def basis(N,x):
    arg=2*np.pi*np.outer(x,np.arange(1,N))
    return np.column_stack([np.ones(len(x)),np.cos(arg),np.sin(arg)])


def interpolate(N,k):
    # Construct by values and slopes, without evaluating the analytic series.
    x=np.arange(N)/N
    b=(k-.5)/N
    s=2*np.pi*np.arange(1,N)
    r=np.outer(x[1:],s)
    A=np.vstack([basis(N,x),np.column_stack([np.zeros(N-1),-np.sin(r)*s,np.cos(r)*s])])
    return np.linalg.solve(A,np.r_[np.minimum(x,b),(x[1:]<b)])


def opt(N,p,n):
    x=np.arange(n)/n
    G=basis(N,x).T
    F=np.vstack([np.hstack([G,G]),np.r_[np.ones(n),np.zeros(n)]])
    d=np.r_[1.,np.zeros(2*N-2),p]
    o=linprog(np.r_[x,np.zeros(n)],A_eq=F,b_eq=d,method="highs",
              options={"dual_feasibility_tolerance":1.e-10,"primal_feasibility_tolerance":1.e-10})
    assert o.success and max(abs(F@o.x-d))<1.e-8
    # A posteriori between-grid certificate. Compare the LP dual to the
    # ramp and constant separately. Bound interpolation error from curvature.
    coef=o.eqlin.marginals[:-1]
    beta=o.eqlin.marginals[-1]
    knots=np.arange(n+1)/n
    height=basis(N,knots)@coef
    violation=max(0.,height.max(),(height+beta-knots).max())
    curvature=np.hypot(coef[1:N],coef[N:])@(2*np.pi*np.arange(1,N))**2
    return o.fun,coef[0]+p*beta-violation-curvature/(8*n*n)-1.e-9


def certificate(N,p):
    return max([0.]+[(k-.5)*p/N-.5*(k/N)**2 for k in range(1,N+1)])


def teeth(N,p):
    return np.clip(N*p-np.arange(N),0,1)@np.arange(N)/N**2


rows=[]
for N in (2,3,4,5,6,8,10):
    mesh=np.arange(10001)/10000
    M=basis(N,mesh)
    for k in range(1,N+1):
        b=(k-.5)/N
        c=interpolate(N,k)
        err=(M@c-np.minimum(mesh,b)).max()
        assert err<1.e-10
        p=k/N
        assert abs(c[0]-(1-p)*b-certificate(N,p))<1.e-10
        val,low=opt(N,p,N*48)
        assert abs(val-certificate(N,p))<1.e-8
        rows.append(dict(N=N,k=k,activation=p,max_violation=err,formula=certificate(N,p),
                         primal=val,grid_lower=low,lag_sensitivity=np.hypot(c[1:N],c[N:]).sum()))
save('fewturns-check',rows)
mesh=[]
for p in [.5,.6]:
    for n in [50,100,200,400,800,1600]:
        val,low=opt(5,p,n)
        mesh.append(dict(p=p,bins=n,proven=certificate(5,p),comb=teeth(5,p),primal=val,
                         numerical_lower=low,numerical_gap=val-low))
save('fewturns-steps',mesh)
data=[]
for p in np.arange(1,41)/40:
    val,low=opt(5,p,300)
    assert certificate(5,p)<=val+1.e-8 and val<=teeth(5,p)+1.e-8
    data.append(dict(p=p,primal=val,estimate=low,certificate=certificate(5,p),comb=teeth(5,p)))
save('fewturns-data',data)

z=np.sort(np.roots([4,-1.6,-3,.8]))[::-1]
t=np.arccos(z)/(2*np.pi)
w=np.linalg.solve([np.ones(3),z,z*z],[1.,0.,.5])
u=np.r_[max(t)-t,max(t)+t]
a=np.tile(w/2,2)
assert abs(a@basis(5,u)-np.r_[1.,np.zeros(8)]).max()<1.e-12
assert w.min()>0 and w@u[:3]/2<.079
save('fewturns-irregular',[dict(index=i,x=u[i],weight=a[i],raises=int(i<3)) for i in range(6)])
trials=[]
for label in ['five narrow bands','one band']:
    j=rng.integers(5,size=20000)
    if label=='one band':
        x=rng.random(20000)*.2
        first_lag=np.sinc(.2)
    else:
        x=j/5+.02*rng.random(20000)
        first_lag=0.
    y=np.minimum(x,1)*(j<3)
    trials.append(dict(case=label,lag=first_lag,expected=.06 if first_lag else .126,
                       measured=y.mean(),reject=int(y.mean()<.09)))
save('fewturns-trials',trials)
fig,(a,b)=figure('fewturns','Five delay tests give a different energy limit from a complete clock')
p=np.linspace(0,1,501)
a.plot(p,.5*p*p,color=gray,ls='--',label='All integer delays')
a.plot(p,[certificate(5,q) for q in p],color=blue,label='Five delays, proven floor')
a.plot([r['p'] for r in data],[r['primal'] for r in data],'.',color=orange,label='Finite optimization')
a.set(xlabel='Activation probability',ylabel='Energy left on successes per launch',ylim=(-.015,.59))
a.legend(fontsize=8)
b.plot(p,np.minimum(p,.5),color=gray,ls='--',label='Capped cost')
b.plot(p,basis(5,p)@interpolate(5,3),color=blue,label='Lower certificate')
b.scatter(np.arange(5)/5,np.minimum(np.arange(5)/5,.5),c=orange,zorder=3,label='Equality points')
b.set(xlabel='Fractional frequency above the gap',ylabel='Cost in cycles per step',ylim=(-.04,.71))
b.legend(fontsize=8,ncol=2)
finish(fig,'fewturns')
