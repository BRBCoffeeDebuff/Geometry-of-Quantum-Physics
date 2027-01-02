"""91C. Joint bound on continued filling and spread."""
from common import np, save, figure, finish, blue, green, gray, orange
from scipy.optimize import linprog, brentq
from scipy.integrate import quad

name='latebudget'
rng=np.random.default_rng(91003)


def group_bound(b,k):
    if k==0:
        return b
    if b>=-np.expm1(-k)/k:
        return 1.
    c=-np.log1p(-k*b)/k
    return c+k*b*(1-c)


def flow(n,b,k,D):
    # Independent time cells. Variables are group size, jump, extra, other extra.
    I=np.eye(n)
    O=np.zeros_like(I)
    H=np.tril(np.full((n,n),k/n),k=-1)
    lhs=np.block([[-I,I,O,O],[-H,O,I,O],[H,O,O,I],[O,I,I,I],[I,-I,-I,-I]])
    rhs=np.r_[np.zeros(2*n),H@np.ones(n),np.ones(n),np.zeros(n)]
    F=np.vstack([lhs,np.r_[np.zeros(2*n),np.ones(2*n)]])
    fit=linprog(-np.r_[np.zeros(n),np.ones(2*n),np.zeros(n)]/n,A_ub=F,b_ub=np.r_[rhs,D*n],
                A_eq=np.r_[np.ones(n),np.zeros(3*n)][None,:],b_eq=[b*n],bounds=(0,1),method='highs')
    active=(1-k/n)**np.arange(n)/n
    take=np.minimum(active,np.maximum(0,b-(np.cumsum(active)-active)))
    envelope=take@(1+k*(n-1-np.arange(n))/n)
    assert fit.success and abs(-fit.fun-min(envelope,b+D))<1e-8
    return -fit.fun


def delta(c,a,g):
    k=g/(1-a)
    return g*quad(lambda u: (1-u)*np.exp(-k*u),0,c)[0]


def bound(D,a,g):
    k=g/(1-a)
    cap=delta(1,a,g)
    c=1. if D>=cap else brentq(lambda x: delta(x,a,g)-D,0,1)
    v=(1-a)*min(D,cap)+g*g*quad(lambda u:(1-u)**2*np.exp(-k*u),0,c)[0]
    return c,v


meshes=[]
for n in [8,16,32,64]:
    for k in [.25,2,.8/.65]:
        for D in [0,.07,.23,.95]:
            for b in [.05,.23,.5,.83]:
                u=flow(n,b,k,D)
                target=min(b+D,group_bound(b,k))
                assert u<=target+1e-8
                meshes.append(dict(grid=n,k=k,group=b,late_cap=D,lp=u,continuum=target,error=target-u))
save(name+'-mesh',meshes)


def simulate(n,c,a,g):
    k=g/(1-a)
    t=rng.random(n)
    hit=rng.random(n)<np.exp(-k*np.minimum(t,c))
    jump=np.where(hit,1,a)
    rate=g*hit*(t<=c)
    return t,jump,rate


rows,curves=[],[]
for a,g in [(0,1),(.5,1),(.35,.8),(.2,.2)]:
    for D in [0,.02,.04,.06,.12,.24,.5]:
        c,v=bound(D,a,g)
        n=200000
        t,jump,rate=simulate(n,c,a,g)
        for x in [.2,.56,.85,1]:
            load=(jump+rate*(x-t))*(t<=x)
            k=g/(1-a)
            theory=quad(lambda u:a+np.exp(-k*min(u,c))*(1-a+g*(x-u)*(u<=c)),0,x,points=[min(x,c)])[0]
            assert abs(theory-x)<1e-8
            curves.append(dict(a=a,g=g,cap=D,x=x,exact=theory,observed=load.mean(),se=load.std()/np.sqrt(n)))
        rows.append(dict(a=a,g=g,cap=D,stop=c,late=delta(c,a,g),observed_late=(rate*(1-t)).mean(),
                         variance=v,observed=((load-1)**2).mean(),crude=(1-a+g)*D,
                         se=((load-1)**2).std()/np.sqrt(n),missed_by_delay=(rate*np.maximum(0,1-t-.08)).mean()))
save(name+'-data',rows)
save(name+'-curves',curves)
n=20000
pad=.005+np.sqrt(np.log(200)/(2*n))
D0=brentq(lambda d:bound(d,.5,1)[1]-.1,0,.25)
power=[]
for D in [0,.02,.04,.05,.055,.06,.08,.15]:
    c,v=bound(D,.5,1)
    means=[]
    for _ in range(50):
        t,jump,rate=simulate((40,n),c,.5,1)
        means.extend((rate*(1-t)).mean(axis=1))
    power.append(dict(cap=D,variance=v,late_limit=D0,pad=pad,certification=np.mean(np.array(means)+pad<D0)))
save(name+'-power',power)
fig,(ax,bx)=figure(name,'A measured limit on continued heating narrows the spread',(10.7,3.9))
x=np.linspace(0,.31,201)
for a,g,color in [(0,1,blue),(.5,1,orange),(.35,.8,green)]:
    ax.plot(x,[bound(d,a,g)[1] for d in x],label=f'Floor {a:g}, rate {g:g}',color=color)
ax.plot(x,1.5*x,ls='--',label='Simple bound at floor 0.5',color=gray)
ax.set(xlabel='Allowed mean heat after the tag',ylabel='Largest final variance')
ax.legend(loc='upper left',fontsize=8)
q=np.linspace(0,1,301)
for d,color in [(.04,blue),(.16,green),(.5,orange)]:
    c,v=bound(d,.5,1)
    z=np.exp(-2*np.minimum(q,c))
    bx.plot(q,z,label=f'Allowed mean {d:g}',color=color)
    bx.scatter([c],[np.exp(-2*c)],color=color,s=26)
bx.set(xlabel='Energy at the tag',ylabel='Chance of a full initial jump',ylim=(0,1.06))
bx.legend(fontsize=8)
finish(fig,name)
