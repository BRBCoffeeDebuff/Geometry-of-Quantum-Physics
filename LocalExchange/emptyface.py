"""Wave-coordinate cost. Direct trajectories and an independent marginal integral."""
from common import np,figure,finish,save,green,blue,orange,gray
from scipy.integrate import quad,solve_ivp
from scipy.special import roots_legendre
name='emptyface'
rng=np.random.default_rng(8425)
def marginal(p,e,turn,k):
    x,w=roots_legendre(k)
    n=len(p)-1
    x=np.exp(.5*(1-x)*np.log(e))
    y=((x[:,None]-p)**2).sum(axis=1)
    if turn:
        y+=4*x*x*(1-x)**2
    return -.125*np.log(e)*np.dot(w,(1-x)**(n-1)*y)
def direct(p,x,e,turn,rtol):
    def vel(z):
        return z-p+(2*z*(np.roll(z,1)-np.roll(z,-1)) if turn else 0.)
    def rhs(t,z):
        v=vel(z)
        # Integral of a single component will be evaluated on dense output.
        return v
    def event(t,z): return min(z)
    event.terminal=True
    sol=solve_ivp(rhs,(0,20),x,method='DOP853',rtol=rtol,atol=rtol*.01,
                    events=event,dense_output=True,max_step=.07)
    assert sol.status==1
    y=sol.y[:,-1]
    T=sol.t[-1]
    from scipy.optimize import brentq
    K=0.
    for i in range(len(p)):
        def f(t):
            z=sol.sol(t)
            return vel(z)[i]**2/(4*z[i])
        # For these small cuts, flow is strictly outward at the cut.
        if x[i]<=e: continue
        t=brentq(lambda r:sol.sol(r)[i]-e,0,T,xtol=1e-14) if y[i]<e else T
        K+=quad(f,0,t,epsabs=rtol*10,epsrel=rtol*10,limit=150)[0]
    return K
def primitive(X,p,e):
    return .25*(np.maximum(e,X)-p*np.log(np.maximum(e,X))).sum(axis=-1)
data=[]
tests=[]
fig,(a,b)=figure(name,'Emptying a balance is easier than emptying a wave',(11.,4.2))
for p,col in [(np.array([.7,.3]),blue),(np.array([.6,.3,.1]),orange),(np.array([.4,.3,.2,.1]),green)]:
    m=len(p)
    N=2**16
    X=rng.dirichlet(np.ones(m),size=N)
    R=np.min(X/p,axis=1)
    Y=(X-R[:,None]*p)/(1-R[:,None])
    for turn in ([False,True] if m==3 else [False]):
        for e in (1e-2,1e-3,1e-4,1e-6,1e-8,1e-10,1e-12):
            z=marginal(p,e,turn,96)
            h=marginal(p,e,turn,48)
            assert abs(z-h)<1e-7
            # Random uniform readings for the transverse contribution.
            extra=0.
            if turn:
                u=2*X*(np.roll(X,1,axis=1)-np.roll(X,-1,axis=1))
                extra=np.sum(np.where(X>e,u*u/(4*X),0),axis=1)/(m-1)
            k=primitive(Y,p,e)-primitive(X,p,e)+extra
            assert abs(k.mean()-z)<6*k.std()/np.sqrt(N)
            data.append(dict(m=m,turn=int(turn),eps=e,coarse=h,target=z,log_slope=p@p/4,
                     calibrated_mean=k.mean(),se=k.std()/np.sqrt(N),N=N))
        for x in X[:8]:
            e=1e-4
            first=direct(p,x,e,turn,2e-9)
            second=direct(p,x,e,turn,2e-12)
            R=min(x/p)
            y=(x-p*R)/(1-R)
            exact=primitive(y,p,e)-primitive(x,p,e)
            assert abs(second-first)<1e-7
            if not turn: assert abs(second-exact)<1e-7
            tests.append(dict(m=m,turn=int(turn),eps=e,first=first,refined=second,err=abs(second-first),
                              analytic_error=abs(second-exact) if not turn else ''))
        g=np.linspace(2.,12.,121)
        a.plot(g,[marginal(p,10.**(-s),turn,64) for s in g],color=col,ls='--' if turn else '-',
               label='3, curved' if turn else f'{m} ports')
save(name+'-data',data)
save(name+'-checks',tests)
N=2**19
trials=[]
for tag in ('complex','real'):
    z=rng.normal(size=(N,2))+(1j*rng.normal(size=(N,2)) if tag=='complex' else 0.)
    z/=np.linalg.norm(z,axis=1,keepdims=True)
    # Minimum over one complete real mode rotation via singular values.
    M=np.stack([z.real,z.imag],axis=2)
    least=np.linalg.svd(M,compute_uv=False)[:,1]**2
    x=np.geomspace(1e-7,.1,13)
    for e in x:
        prob=(2*np.sqrt(e*(1-e)) if tag=='complex' else 1.)
        observed=np.mean(least<=e)
        sd=np.sqrt(prob*(1-prob)/N)
        assert abs(observed-prob)<=6*sd
        trials.append(dict(input=tag,eps=e,N=N,expected=prob,observed=observed,se=sd))
    b.loglog(x,[np.mean(least<=e) for e in x],'o',color=green if tag=='real' else blue,label=tag.capitalize())
b.loglog(x,2*np.sqrt(x*(1-x)),color=blue)
b.axhline(1,color=green)
save(name+'-trials',trials)
a.set(xlabel='Decimal places of intensity cutoff',ylabel='Mean integrated squared speed',title='Cost grows as the cutoff decreases')
a.legend(fontsize=9)
b.set(xlabel='Intensity cutoff',ylabel='Fraction reaching the cutoff',title='Free phase prevents exact emptying',ylim=(.0002,2))
b.legend(fontsize=9,loc='lower right')
finish(fig,name)
print(max(d['err'] for d in tests))
