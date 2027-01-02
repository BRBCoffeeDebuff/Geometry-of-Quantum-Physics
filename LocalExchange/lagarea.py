"""91D. Post-trigger energy from randomized cuts and a rate limit."""
from common import np, save, figure, finish, blue, green, gray, orange
from scipy.optimize import linprog
from scipy.sparse import csr_matrix

name='lagarea'
rng=np.random.default_rng(91004)
def amount(h,g):
    return g*h*(1-h/2)
def area(h,g):
    return g*h*h*(.5-h/3)


meshes=[]
for n in [12,24,48,96]:
    s,t=np.tril_indices(n,-1)
    D=(s-t)/n
    mat=csr_matrix((np.full(len(s),1/n),(s,np.arange(len(s)))),shape=(n,len(s)))
    for a,g in [(0,1),(.5,1),(.35,.8)]:
        for scale in [.05,.32,.65,.87]:
            h=scale*min(1,(1-a)/g)
            q=amount(h,g)
            fit=linprog(D/n**2,A_ub=mat,b_ub=np.full(n,1-a),
                        A_eq=np.ones((1,len(s)))/n**2,b_eq=[q],bounds=(0,g))
            if not fit.success:
                meshes.append(dict(n=n,a=a,g=g,h=h,total=q,feasible=0,lp='',exact=area(h,g),bias=''))
                continue
            # Independent discrete check by saturating lags in increasing order.
            mass=np.minimum(np.arange(n-1,0,-1)*g/n**2,
                            np.maximum(0,(1-a)-g*np.arange(n-1)/n)*np.arange(n-1,0,-1)/n)
            fill=np.minimum(mass,np.maximum(0,q-np.cumsum(mass)+mass))
            ref=fill@(np.arange(1,n)/n)
            assert abs(ref-fit.fun)<1e-8 and fit.fun>=area(h,g)-1e-8
            meshes.append(dict(n=n,a=a,g=g,h=h,total=q,feasible=1,lp=fit.fun,exact=area(h,g),bias=fit.fun-area(h,g)))
save(name+'-mesh',meshes)

def wave(t,h,g,x):
    return (t<=x)*(1-g*np.minimum(t,h)+g*np.minimum(h,x-t))


cases=[]
for a,g in [(0,1),(.5,1),(.35,.8)]:
    for h in [0,.03,.065,.1,.2,.5]:
        n=300000
        t=rng.random(n)
        x=rng.random(n)
        full=wave(t,h,g,1)
        short=wave(t,h,g,x)
        first=(t<=x)*full
        t2=rng.random(n)
        x2=rng.random(n)
        independent=first-wave(t2,h,g,x2)
        tagged=(full-1)*(t<=x)
        cases.append(dict(a=a,g=g,h=h,total=amount(h,g),exact=area(h,g),
                          same_draw=(first-short).mean(),calibrated=tagged.mean(),
                          calibrated_se=tagged.std()/np.sqrt(n),two_groups=independent.mean(),
                          two_group_se=independent.std()/np.sqrt(n)))
save(name+'-data',cases)
controls=[]
for eps in [.1,.05,.02,.01,.005,.001]:
    t=(np.arange(100000)+.5)/100000
    jump=1-np.clip(t-eps,0,.5)
    release=np.minimum(t,.5)
    assert np.all(jump+release<=1+eps+1e-10)
    err=max(abs(((t<=x)*jump+(t+eps<=x)*release).mean()-x) for x in np.linspace(0,1,51))
    assert err<1e-8
    d=np.mean(release*(t+eps<=1))
    controls.append(dict(delay=eps,mean_error=err,late=d,area=d*eps,wrong_bound=np.sqrt(2*d*eps),
                         early_tag_late=.2,early_tag_area=.2**2/2))
save(name+'-control',controls)

N=5000000
bias=.0002
pad=bias+1.5*np.sqrt(np.log(200)/(2*N))
limit=area(1-np.sqrt(1-2*.1/1.5),1)
power=[]
from scipy.stats import norm
for h in [0,.025,.04,.045,.05,.06,.1]:
    n=500000
    t=rng.random(n)
    z=(wave(t,h,1,1)-1)*(t<=rng.random(n))
    sd=z.std()/np.sqrt(N)
    expectation=area(h,1)
    power.append(dict(h=h,mean=expectation,late=amount(h,1),nominal_se=sd,limit=limit,pad=pad,
                      normal_power=norm.cdf((limit-pad-expectation)/sd) if sd>0 else 1.))
save(name+'-power',power)
fig,(ax,bx)=figure(name,'Measure the final load on launches already marked',(10.7,3.95))
t=np.linspace(0,1,501)
ax.fill_between(t,t,np.minimum(t+.18,1),color=blue,alpha=.65)
ax.plot(t,t,color=gray,ls='--')
ax.plot(t,np.minimum(t+.18,1),color=blue)
ax.annotate('Earliest available strip',xy=(.52,.61),xytext=(.12,.87),
            arrowprops={'arrowstyle':'->','color':gray},fontsize=9)
ax.set(xlabel='First mark at input fraction t',ylabel='Additional heat at later fraction s',xlim=(0,1),ylim=(0,1))
h=np.linspace(0,.5,500)
bx.plot(area(h,1),amount(h,1),label='Uniform marks',color=blue)
bx.plot(area(h,1),np.sqrt(2*area(h,1)),ls='--',label='Unknown mark times',color=orange)
bx.scatter([r['area'] for r in controls],[r['late'] for r in controls],marker='x',color=green,
           label='Stored heat released in a jump')
bx.set(xlabel='Measured timing area',ylabel='Mean energy added after marking',ylim=(-.01,.46))
bx.legend(fontsize=8,loc='lower right')
finish(fig,name)
