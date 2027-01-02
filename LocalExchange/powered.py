"""A physical pulse followed by symmetric competition. No ordering in the ODE."""
from common import np,figure,finish,save,blue,orange,green,gray
from scipy.integrate import solve_ivp,quad
from scipy.linalg import expm
name='powered'
def pulse(p,X):
    m=len(p)
    H=np.diag(np.r_[-.2,X/(X+p)])
    H[0,1:]=H[1:,0]=.4/np.sqrt(m)
    return abs(expm(-1.5j*H)[1:,0])**2
def rhs(t,y,b,g):
    return y*(g-y-b*(y.sum()-y))
def path(w,b,tend=65.,g=1.,rtol=2e-12,method='DOP853'):
    def measure(t,y,b,g):
        a=np.sort(y)
        return a[-2]-.1*a[-1]
    sol=solve_ivp(rhs,(0,tend),w,args=(b,g),rtol=rtol,atol=rtol*.0001,
                  method=method,dense_output=True,events=measure)
    assert sol.success
    return sol
def hit(w,b,eta=.1):
    u=w/w.max()
    r=sorted(u)[-2]
    if r==1: return np.inf,None
    if r<=eta: return 0.,w
    z=np.log((1-eta)*r/(eta*(1-r)))
    def phi(x):
        return 1-u+u*np.exp(-x)
    def kernel(x):
        return np.exp(-x-b/(b-1)*np.log(phi(x)).sum())
    V=quad(kernel,0,z,epsabs=2e-12,epsrel=5e-13)[0]/(w.max()*(b-1))
    y=(1+V)*np.exp(-z)/kernel(z)*w/phi(z)
    return np.log1p(V),y
data=[]
rng=np.random.default_rng(8420)
for p in (np.array([.7,.3]),np.array([.6,.3,.1]),np.array([.4,.25,.2,.15]),np.ones(8)/8):
    m=len(p)
    for i in range(7):
        X=(np.array([.3,.45,.25]) if i==0 and m==3 else rng.dirichlet(np.ones(m)))
        q=pulse(p,X)
        for beta,k in [(2,1.),(2,.01),(2,10.),(1.5,1.),(3.,1.)]:
            w=k*q
            ta,ya=hit(w,beta)
            sol=path(w,beta,200.)
            assert len(sol.t_events[0])==1,(m,i,beta,k,ta)
            t=sol.t_events[0][0]
            coarse=path(w,beta,tend=t+.2,rtol=1e-10,method='RK45')
            err=abs(t-ta)
            diff=np.max(abs(sol.sol(t)-ya))
            assert err<1e-7 and diff<1e-7
            order=np.argsort(w)[::-1]
            assert order[0]==np.argmin(X/p)==np.argmax(sol.sol(t))
            data.append(dict(m=m,case=i,beta=beta,kappa=k,winner=order[0]+1,seed=w.max(),
                       runner=w[order[1]],time=t,time_err=err,activity_err=diff,
                       coarse_err=abs(coarse.t_events[0][0]-ta),at_hit=ya.max(),total_at_hit=ya.sum(),
                       hit_by65=int(t<=65.),at65=sol.sol(65.).max(),runner65=sorted(sol.sol(65.))[-2],total65=sol.sol(65.).sum()))
save(name+'-data',data)
w=pulse(np.array([.6,.3,.1]),np.array([.3,.45,.25]))
print('worked',w,'max err',max(a['time_err'] for a in data),max(a['activity_err'] for a in data))
rows=[]
fig,(a,c)=figure(name,'A powered receiver rewards a small lead',(10.6,4.1))
for j,(tag,v,b,g) in enumerate([
    ('worked',w,2,1.),('tie',np.array([.1,.1,.08]),2,1.),
    ('triple',np.array([.1,.1,.1]),2,1.),('one dark',np.array([.1,.07,0]),2,1.),
    ('all dark',np.zeros(3),2,1.),('pump off',w,2,-1.),('neutral',w,1,1.),
    ('weak',w,.5,1.),('seed bias',w*[.90,1.,1.],2,1.),
    ('rate bias',w,2,np.array([1.,1.02,1.])),('near',np.array([.1,.09999,.08]),2,1.)]):
    t=np.linspace(0,36,361)
    sol=path(v,b,90.,g)
    y=sol.sol(90.)
    if tag in ['tie','triple']:
        assert np.ptp(y[v==.1])<1e-10
        assert abs(max(y)-1/(1+b*((v==.1).sum()-1)))<1e-9
    if tag=='neutral': assert max(abs(y-v/v.sum()))<1e-9
    timer=sol.t_events[0]
    raw=timer[0] if len(timer) and v.max()>0 else 'unreached'
    if tag=='pump off':
        # Direct stepping through tiny activities can invent crossings.
        def lograte(t,x):
            r=np.exp(x)
            return -1-r-b*(sum(r)-r)
        def loghit(t,x):
            top=np.sort(x)
            return top[-2]-top[-1]-np.log(.1)
        z=solve_ivp(lograte,(0.,90.),np.log(v),events=loghit,method='DOP853',
                    rtol=1e-12,atol=1e-14)
        timer=z.t_events[0]
        assert z.success and len(timer)==0
        y=np.exp(z.y[:,-1])
    rows.append(dict(case=tag,direct_unchecked=raw,beta=b,I1=v[0],I2=v[1],I3=v[2],
              contrast_time=timer[0] if len(timer) and v.max()>0 else 'unreached',
              final1=y[0],final2=y[1],final3=y[2],total=y.sum()))
    if tag=='worked':
        for i,color in enumerate([blue,orange,green]):
            a.plot(t,sol.sol(t)[i],color=color,label=f'Port {i+1}')
        a.axvline(timer[0],color=gray,ls=':',label='10 to 1')
    if tag in ['worked','tie','near','neutral']:
        Y=np.sort(sol.sol(t),axis=0)
        label,color={'worked':('Original lead',blue),'tie':('Exact tie',gray),
               'near':('0.01% lead',orange),'neutral':('Equal saturation',green)}[tag]
        c.semilogy(t,Y[-2]/Y[-1],color=color,label=label)
a.set(title='60 / 30 / 10 apparatus',xlabel='Elapsed time × growth rate',ylabel='Activity / saturation',ylim=(-.02,1.06))
a.legend(fontsize=9,loc='center right')
c.set(title='Nearly equal seeds take longer',xlabel='Elapsed time × growth rate',
      ylabel='Runner-up / leader',ylim=(1e-4,1.45))
c.axhline(.1,color=gray,ls=':')
c.legend(fontsize=9,loc='lower left')
finish(fig,name)
save(name+'-trials',rows)
sc=[]
for k in (2,3,4,8):
    for b in (1.5,2.,3.):
        for power in (2,4,6,8,10,12):
            eps=10.**-power
            v=.1*(1-eps*np.arange(k))
            z,y=hit(v,b)
            sc.append(dict(k=k,beta=b,eps=eps,time=z,log_coeff=(1+(k-1)*b)/(b-1),
                        residual=z+(1+(k-1)*b)/(b-1)*np.log(eps),activity=max(y)))
save(name+'-close',sc)
