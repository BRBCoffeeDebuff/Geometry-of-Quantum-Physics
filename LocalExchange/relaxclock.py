"""Stopped uniaxial relaxation. Durations in units of 1/gamma."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.optimize import linear_sum_assignment,brentq,minimize_scalar
from scipy.integrate import solve_ivp,quad
from scipy.special import betaincinv
from scipy.stats import binom
rng=np.random.default_rng(80022)
name='relaxclock'
pi=np.pi
def F(t):
    return 2/pi*(np.arcsin(t)+t*np.sqrt(1-t*t))
def f(t):
    return 4/pi*np.sqrt(1-t*t)
def ell(t):
    return np.log(t)-.5*np.log1p(-t*t)
def advance(t,d):
    return t/np.hypot(t,np.exp(-d)*np.sqrt(1-t*t))
def duration(t):
    # Avoid cancellation in the upper tail of the target CDF.
    a=np.arccos(t)
    tail=2/pi*(a-np.cos(a)*np.sin(a))
    return .5*(np.log(F(t))-np.log(tail))-ell(t)
def integral(k):
    return quad(lambda t:f(t)*duration(t)**k,0,1,epsabs=2e-10,limit=180)[0]
mu,mu2=integral(1),integral(2)
assert abs(mu-1)<1e-8
# Direct ODE in rescaled time, including independent upward-crossing events.
odes=[]
for t in [.001,.02,.25,.6,.94,.999]:
    target=np.sqrt(F(t))
    def hit(u,y):
        return y[0]-target
    hit.terminal=True
    for step in [.4,.1,.025]:
        out=solve_ivp(lambda u,y:y*(1-y*y),(0.,8.),[t],events=hit,
                      max_step=step,rtol=1e-7,atol=1e-11)
        stop=out.t_events[0][0]
        err=abs(advance(t,stop)-target)
        odes.append(dict(initial=t,step=step,stop_ode=stop,exact=duration(t),
                         stop_error=abs(stop-duration(t)),height_error=err))
        if step==.025:
            assert err<1e-7 and abs(stop-duration(t))<1e-6
grid=[]
for n in [32,128,512,1024]:
    p=(np.arange(n)+.5)/n
    t=np.sqrt(betaincinv(.5,1.5,p))
    v=np.sqrt(rng.permutation(p))
    A=(ell(v)[None,:]-ell(t)[:,None])
    # Permit backward changes to cost zero for a relaxed lower bound.
    B=np.maximum(0,A)**2
    i,j=linear_sum_assignment(B)
    opt=B[i,j].mean()
    sorted_cost=np.mean((ell(np.sqrt(p))-ell(t))**2)
    assert abs(opt-sorted_cost)<1e-9
    grid.append(dict(n=n,second=opt,quantiles=sorted_cost,limit=mu2,error=opt-mu2))
# Generate initial arrows by lifting a uniform disk perpendicular to the preparation.
n=360000
rad=np.sqrt(rng.random(n))
t=abs(rad*np.cos(rng.random(n)*2*pi))
d=duration(t)
assert abs(d.mean()-1)<.01 and min(d)>0
v=advance(t,d)
assert max(abs(v*v-F(t)))<1e-12
phi=rng.uniform(0,2*pi,n)
trials=[]
for model,time in [('rank',d),('shuffled',rng.permutation(d)),('constant',np.ones(n)),
                   ('deadline_1',np.minimum(d,1)),('deadline_2',np.minimum(d,2))]:
    z=advance(t,time)
    for a in [.12,.37,.8,1.23]:
        # Orient all outputs along the reported pole before testing.
        record=(z*np.cos(a)+np.sqrt(1-z*z)*np.cos(phi)*np.sin(a))<0
        target=np.sin(a/2)**2
        if model=='rank':
            assert abs(record.mean()-target)<.005
        trials.append(dict(model=model,angle=a,n=n,negative=record.mean(),target=target,
                           mean_time=time.mean(),second=np.mean(time**2),mean_height=z.mean(),
                           inside_tenth=np.mean(z<.1)))
# A family of CDF cuts. Invert two tails of the rank duration directly.
minimum=minimize_scalar(duration,bounds=(.02,.98),method='bounded')
data=[]
for u in [.2,.5,.75,1.,1.5,2.,3.,4.,5.]:
    m=minimize_scalar(lambda t:advance(t,u)**2-F(t),bounds=(0,min(1,2*np.exp(-2*u))),
                      method='bounded',options={'xatol':1e-14})
    if u<=minimum.fun:
        exact=1.
    else:
        low=brentq(lambda t:duration(t)-u,1e-10,minimum.x)
        high=brentq(lambda t:duration(t)-u,minimum.x,1-1e-12)
        exact=F(low)+1-F(high)
    crude=.25*np.exp(-2*u)
    data.append(dict(u=u,analytic=crude,cut=-m.fun,where=m.x,rank=exact,
                     observed=np.mean(d>u),n=n))
    assert crude<=-m.fun+1e-9 and -m.fun<=exact+1e-7
# A prospective clock-only comparison at one independently calibrated time unit.
# All projections with this clock bound vs an example shorter timer, specified separately.
p0=.25*np.exp(-2)-.004
p1=.01+.004
risk=[dict(n=4000,critical=85,null_lower=p0,short_upper=p1,
           false_reject=binom.cdf(85,4000,p0),miss=binom.sf(85,4000,p1))]
for key,vals in [('data',data),('trials',trials),('grid',grid),('ode',odes),('risk',risk)]:
    save(name+'-'+key,vals)
fig,(a,b)=figure(name,'Smooth motion works only if the stopping time adapts',(11.15,4.2))
t=np.linspace(.0001,.9999,900)
a.plot(t,duration(t),color=blue)
a.axhline(1,ls='--',color=gray,label='minimum mean')
a.set(xlabel='Absolute incoming height',ylabel='Time in units of 1/γ',ylim=(0,4))
a.legend(fontsize=8)
for k,label,col in [('rank','rank stop',blue),('cut','height cut',green),
                    ('analytic','simple bound',gray),('observed','simulation',orange)]:
    b.semilogy([r['u'] for r in data],[r[k] for r in data],color=col,label=label,
               marker='o' if k=='observed' else None,linestyle='None' if k=='observed' else '-')
b.set(xlabel='Deadline in units of 1/γ',ylabel='Fraction taking longer')
b.legend(fontsize=8)
finish(fig,name)
print(mu,mu2,minimum.fun,minimum.x,risk)
