"""Balanced addition of two real quadrature vectors. No photon algebra in the meter."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.stats import poisson
from scipy.special import roots_laguerre

name='threescores'
rng=np.random.default_rng(77006)
s=np.log(2.)
grid=np.arange(1,4)
# The weight of each jump type in the first log score is 1/4.
r=np.array([.1,.9])
rates=.25/(1-r)
sizes=-np.log2(r)
def strength(z):
    return abs(z)**2/2
def transform(tag,z,u):
    t=strength(z)
    if tag=='drift':
        return np.exp(-t*u)
    if tag=='gamma':
        return (1+u)**(-t)
    if tag=='two':
        return np.exp(t*np.sum(rates[:,None]*np.expm1(-sizes[:,None]*u),axis=0))
    if tag=='axes':
        return np.exp(z.real**2/2*np.expm1(-u)+z.imag**2/2*np.expm1(-2*u))
    assert tag=='fixed'
    return np.exp(t*np.expm1(-u))
def read(tag,z,n):
    t=strength(z)
    if tag=='drift':
        return np.full(n,t)
    if tag=='gamma':
        return rng.gamma(t,1,n)
    if tag=='two':
        return rng.poisson(t*rates,(n,2))@sizes
    if tag=='axes':
        return rng.poisson(z.real**2/2,n)+2*rng.poisson(z.imag**2/2,n)
    return rng.poisson(t,n)
def summarize(L):
    delta=np.diff(np.r_[0.,-np.log(L)])
    a,b,c=delta
    return b/a,c/a-(b/a)**2,c-b+.25*a
rows,samples=[],[]
for tag in ['fixed','two','drift','gamma','axes']:
    L=transform(tag,1.,s*grid)*transform(tag,1j,s*grid)
    r0,var,score=summarize(L)
    rows.append(dict(case=tag,L1=L[0],L2=L[1],L3=L[2],ratio=r0,variance=var,W=score))
    assert var>=-1e-12
    if tag=='two':
        assert np.max(abs(L[:2]-np.exp([-.5,-.75])))<1e-12 and abs(score-.08)<1e-12
    for j,(x,y) in enumerate([(1.,1j),(1.+.25j,.55+1j),(1.,0.),(0.,0.)]):
        truth=transform(tag,x,s*grid)*transform(tag,y,s*grid)
        for side,(u,v) in enumerate([(x,y),((x+y)/np.sqrt(2),(x-y)/np.sqrt(2))]):
            assert max(abs(transform(tag,u,s*grid)*transform(tag,v,s*grid)-truth))<1e-12
            amounts=read(tag,u,2**18)+read(tag,v,2**18)
            for n in [4096,32768,len(amounts)]:
                obs=np.exp2(-amounts[:n,None]*grid)
                deviation=max(abs(obs.mean(axis=0)-truth))
                samples.append(dict(case=tag,pair=j,side=side,n=n,max_abs_error=deviation,
                                     max_standard_error=max(obs.std(axis=0))/np.sqrt(n)))
            assert deviation<.005
save(name+'-data',rows)
save(name+'-samples',samples)

# Discrete event sums, separate integration for gamma with shape 1.
checks=[]
for cutoff in [4,8,16,32,64]:
    i=np.arange(cutoff+1)
    mass=poisson.pmf(i[:,None],rates[0])*poisson.pmf(i[None,:],rates[1])
    values=sizes[0]*i[:,None]+sizes[1]*i[None,:]
    exact=transform('two',np.sqrt(2),s*grid)
    mg=np.array([np.sum(mass*np.exp2(-j*values)) for j in grid])
    x,w=roots_laguerre(cutoff)
    lag=np.exp2(-grid[:,None]*x)@w
    checks.append(dict(cutoff=cutoff,two_jump_error=max(abs(mg-exact)),
                     gamma_error=max(abs(lag-1/(1+s*grid))),missing_mass=1-mass.sum()))
assert max(checks[-1]['two_jump_error'],checks[-1]['gamma_error'])<1e-10
save(name+'-checks',checks)
def fake(t):
    if t==0:
        return np.array([1.]),np.array([1.])
    a,b,c=np.exp(t*(2.**(-grid)-1))
    v=b-a*a
    J=np.array([[a,np.sqrt(v)],[np.sqrt(v),(c-2*a*b+a**3)/v]])
    x,V=np.linalg.eigh(J)
    return x,V[0]**2
def moments(t,k):
    x,p=fake(t)
    return p@(x**k)
controls=[]
for t in [.0625,.125,.25,.5,1.,2.,4.]:
    x,p=fake(t)
    assert np.all((x>0)&(x<1))
    m=np.array([moments(t,k) for k in grid])
    assert max(abs(m-np.exp(t*(2.**(-grid)-1))))<1e-12
    gap=moments(t,4)-moments(t/2,4)**2
    controls.append(dict(t=t,low=-np.log2(x[1]),p_low=p[1],high=-np.log2(x[0]),p_high=p[0],
                         F4_defect=gap))
assert abs(controls[4]['F4_defect'])>1e-5
save(name+'-controls',controls)
# Infinitely many small deposits and deterministic output compared with finite jumps.
sub=[]
for tag in ['fixed','two','drift','gamma']:
    for n in 2**np.arange(0,17):
        L=transform(tag,np.sqrt(2/n),s*grid)
        a,b,c=n*(-np.diff(np.r_[1.,L]))
        sub.append(dict(case=tag,pieces=n,mass=a,center=b/a,variance=c/a-(b/a)**2))
save(name+'-weak',sub)
# Common hidden multiplier. The sum law is preserved when read jointly, but
# measured single-port transform products do not reproduce the joint law.
def joint(x,y):
    return np.mean([np.exp((strength(x)+strength(y))*np.expm1(-s*k)) for k in [.5,1.5]])
assert abs(joint(1,0)-joint(1/np.sqrt(2),1/np.sqrt(2)))<1e-12
assert abs(joint(1,0)-joint(1/np.sqrt(2),0)**2)>.001

N=30000
cut=rows[0]['L3']-.002-np.sqrt(np.log(1000)/(2*N))
trials=[]
for tag,bias in [('fixed',-.002),('two',.002)]:
    mean=next(row['L3'] for row in rows if row['case']==tag)
    bound=np.exp(-2*N*(mean+bias-cut)**2)
    # Independent randomized rounding makes the binomial score law exact.
    reject=rng.binomial(N,mean+bias,50000)/N<cut
    trials.append(dict(case=tag,score=mean,bias=bias,cut=cut,N=N,
                       tail_bound=bound,reject_simulation=np.mean(reject)))
assert trials[1]['tail_bound']<.05 and trials[1]['score']+.002<cut
save(name+'-trials',trials)
fig,(a,b)=figure(name,'What three averages can tell us about a meter',(11.1,4.05))
for i,(lab,c) in enumerate([('One size',blue),('Two sizes',orange)]):
    values=[rows[i]['L'+str(k)] for k in grid]
    a.bar(grid+(2*i-1)*.17,values,.33,color=c,label=lab)
    for k,val in zip(grid,values):
        a.text(k+(2*i-1)*.17,val+.013,f'{val:.3f}',ha='center',fontsize=9)
a.set(xticks=grid,xlabel='Power of the score',ylabel='Average',ylim=(0,.77),title='The first two averages agree')
a.legend(ncol=2,fontsize=9)
t=np.linspace(.03,3,301)
v=np.array([-np.log2(fake(ti)[0]) for ti in t])
for j in range(4):
    b.axhline(j,c=gray,alpha=.55,ls='--',label='Fixed unit' if j==0 else None)
b.plot(t,v[:,0],c=orange,label='Two possible readings')
b.plot(t,v[:,1],c=orange)
b.set(xlabel='Input strength',ylabel='Reported amount (reference units)',ylim=(-.12,4.22),
      title='An imitation that passes all three')
b.legend(loc='upper left',fontsize=9)
finish(fig,name)
