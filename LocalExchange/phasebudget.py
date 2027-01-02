"""91K. Phase-limited temporal codes with independent controls."""
from common import np, save, figure, finish, blue, orange, green, gray
from scipy.optimize import linprog
from scipy.linalg import hadamard
from scipy.integrate import quad
from scipy.stats import binom
name='phasebudget'
rng=np.random.default_rng(91011)


def code(m,A):
    patterns=hadamard(m).T
    # Start each plateau at recorded phases. Only relative rates cost.
    old=np.zeros(m)
    phases=[old]
    for first,second in zip(patterns,patterns[1:]):
        old=old+.5*(first!=second)
        phases.append(old)
    phases=np.array(phases)
    peak=np.ptp(np.diff(phases,axis=0)/.5,axis=1).max()
    z=np.exp(2j*np.pi*phases)
    assert np.max(abs(z-patterns))<1e-8
    # Exact moments from actual plateau durations, independent of all
    # dark times. Verify unitary decoding in temporal modes as well.
    widths=np.full(m,A/m)
    gram=z.conj().T@(widths[:,None]*z)/A
    prob=abs(patterns.T@z/m)**2
    assert np.max(abs(prob-np.eye(m)))<1e-8 and peak<=1
    return phases,peak,np.linalg.norm(gram-np.eye(m))


studies=[]
for m in [2,4,8,16]:
    for A in [.01,.25,.6,1.,1.5]:
        z,r,e=code(m,A)
        base=m-1
        harmonic=max(A,(base*(m-1)+A)/m)
        studies.append(dict(m=m,A=A,speed=r,gram_error=e,lower=(m-1)/2,
                            independent=A+(m-1)/2,harmonic=harmonic,
                            saving=harmonic-A-(m-1)/2,
                            wrong_harmonic_speed=m-1))
save(name+'-data',studies)


def kernel(t):
    return np.cos(np.pi*np.minimum(abs(t),.5))**2


def leak(x):
    if x>=.5:
        return 0.
    return .25*kernel(x)-quad(kernel,x,.5)[0]


grid=[]
for T in [.5,.73,1.,1.5,1.8,2.5,3.5]:
    for n in [20,60,120,240]:
        t=np.linspace(0,T,n+1)
        K=kernel(t[:,None]-t[None,:])
        # Minimize the maximum predicted response over all exposures.
        opt=linprog(np.r_[np.zeros(n+1),1.],
                    A_ub=np.c_[K,-np.ones(n+1)],b_ub=np.zeros(n+1),
                    A_eq=np.r_[np.ones(n+1),0][None,:],b_eq=[1],
                    options={'primal_feasibility_tolerance':1e-10,'dual_feasibility_tolerance':1e-10})
        assert opt.success
        bound=1/(2*T+1)
        v=K@opt.x[:-1]
        assert max(v)<=opt.fun+1e-8 and opt.fun+np.pi*T/(2*n)>=bound-1e-8
        if abs(round(2*T)-2*T)<1e-8 and n%round(2*T)==0:
            assert abs(opt.fun-bound)<1.e-8
        grid.append(dict(duration=T,n=n,lp=opt.fun,lower=bound,
                         grid_allowance=np.pi*T/(2*n),gap=opt.fun-bound))
save(name+'-mesh',grid)

checks=[]
for T in [.28,.5,.73,1.,1.5,2.05]:
    for s in np.linspace(0,T,19):
        y=.25*(kernel(s)+kernel(T-s))+quad(lambda t:kernel(t-s),0,T,
                points=[u for u in [s-.5,s+.5] if 0<u<T])[0]
        assert abs(y-.5-leak(s)-leak(T-s))<1e-8 and y>=.5-1e-8
        checks.append(dict(T=T,s=s,total=y,excess=y-.5))
save(name+'-ends',checks)

# Reference times approximate a uniform integral plus two endpoint atoms.
# Held-out random controls use arbitrary signs of angular velocity.
paths=[]
for m in [3,4,5,8]:
    for T in [.7,1.37,2.]:
        for n in [50,200]:
            vals=[]
            for _ in range(25):
                w=rng.random((n,m))
                w-=w.min(axis=1)[:,None]
                w/=w.max(axis=1)[:,None]
                q=np.exp(2j*np.pi*np.cumsum(np.vstack([np.zeros(m),w*T/n]),axis=0))/np.sqrt(m)
                p=rng.exponential(size=n+1)
                p/=p.sum()
                C=q.conj().T@(q*p[:,None])
                val=np.real(np.sum((q@C)*q.conj(),axis=1))
                dt=T/n
                pred=(np.trapezoid(val,dx=dt)+.25*(val[0]+val[-1]))/(T+.5)
                vals.append(pred)
            assert min(vals)+2*np.pi*T/n>1/(2*T+1)
            paths.append(dict(labels=m,T=T,n=n,paths=len(vals),lowest=min(vals),
                              lower=1/(2*T+1),mean=np.mean(vals)))
save(name+'-random',paths)

N=20000
limit=1/3-.02-np.sqrt(np.log(200)/(2*N))
crit=int(np.ceil(limit*N))-1
power=[]
for label,h in [('orthogonal_reset',.25),('limit',1/3),('same',1)]:
    for eta in [1,.98,.95,.9]:
        # Favor return on every ambiguous event. Include no-clicks.
        d=.0001
        clean=.99*eta*(1-d)**4
        p=1-clean*(1-h)
        trial=rng.binomial(N,p,size=30000)<=crit
        power.append(dict(law=label,eta=eta,ideal=h,scored=p,threshold=limit,
                          probability=binom.cdf(crit,N,p),mc=trial.mean(),
                          se=trial.std()/np.sqrt(len(trial))))
save(name+'-power',power)
fig,(ax,bx)=figure(name,'Four phase programs sharing the same speed limit',(10.8,4.05))
z,_,_=code(4,.6)
t=np.ravel([[j*.65,j*.65+.15] for j in range(4)])
for k,c in enumerate([blue,orange,green,gray]):
    ax.plot(t,z[:,k].repeat(2),color=c,marker='.',lw=1.8,label=f'Signal {k+1}')
for a in t[::2]:
    ax.axvspan(a,a+.15,color=blue,alpha=.09)
ax.set(xlabel='Time in cycles at maximum relative speed',ylabel='Unwrapped phase (cycles)')
ax.legend(fontsize=8,loc='upper left')
x=np.linspace(0,1.5,501)
bx.plot(x,np.full_like(x,1.5),ls='--',color=gray,label='Universal lower bound')
bx.plot(x,1.5+x,color=green,label='Four sign patterns')
bx.plot(x,(9+x)/4,color=orange,label='Best harmonic clock')
bx.scatter([.6,.6],[2.1,2.4],color=[green,orange],s=27)
bx.set(xlabel='Minimum time to deliver the pulse',ylabel='Total duration (cycles)',ylim=(1.36,3.4))
bx.legend(fontsize=8,loc='upper left')
finish(fig,name)
