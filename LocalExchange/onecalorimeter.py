"""Calorimeter sums for independently reset shots and negative controls."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.special import roots_genlaguerre,roots_laguerre
from scipy.stats import poisson
from scipy.integrate import quad
rng=np.random.default_rng(71021)
name='onecalorimeter'
ref=.2
v=np.array([.1,1.9])
power=np.full(2,.6)
bg=np.full(2,.01)
fixed=np.ones(2)
mono=[(1.,1.)]
# Columns are action, energy, mean background, spectral energy fractions, delivered double dose.
cases={
    'constant':(fixed,power,bg,mono,2.),
    'variable':(v,power,bg,mono,2.),
    'background':(v,power,np.array([.02,.06]),mono,2.),
    'drift':(fixed,np.array([.2,1.]),bg,mono,2.),
    'one_exponential':(v,v/(-np.expm1(-v/ref)),bg,mono,2.),
    'broadband':(v,power,bg,[(.4,.3),(1.7,.7)],2.),
    'overdrive':(fixed,power,bg,mono,2.45),
    'shared_block':(v,power,bg,mono,2.)}

def integrand(x,case):
    a,d,b,lines,two=cases[case]
    y=np.asarray(x)[...,None]/ref
    psi=sum(d*p*(-np.expm1(-y*a*w))/(a*w) for w,p in lines)
    base=1/(1+b*y)
    ell=np.exp(-psi)
    if case=='shared_block':
        # All four slots share v. Independent noise and counts conditional on v.
        return np.mean(base**2*(np.exp(-two*psi)-ell**2),axis=-1)
    return base.mean(axis=-1)*(base*np.exp(-two*psi)).mean(axis=-1)-(base*ell).mean(axis=-1)**2

def sample(n,case):
    a,d,b,lines,two=cases[case]
    u=rng.integers(2,size=(4,n))
    if case=='shared_block':
        u[:]=u[0]
    doses=np.array([0.,two,1.,1.])[:,None]
    measured=rng.exponential(b[u])
    for w,p in lines:
        jumps=a[u]*w
        counts=rng.poisson(doses*d[u]*p/jumps)
        measured+=jumps*counts
    p02=measured[0]+measured[1]
    p11=measured[2]+measured[3]
    return 1/(1+p02/ref)-1/(1+p11/ref)

# Independent integration of two exponential backgrounds after summing discrete occupations.
def direct(n,weights=48):
    t,z=roots_genlaguerre(weights,1.)
    k=np.arange(n)
    single=poisson.pmf(k[None,:],(.6/v)[:,None])
    double=poisson.pmf(k[None,:],(1.2/v)[:,None])
    x=v[:,None]*k
    def score(y):
        return np.sum(z/(1+(y[...,None]+.01*t)/ref),axis=-1)
    a=.5*np.sum(double*score(x))
    b=0.
    for i in range(2):
        for j in range(2):
            b+=.25*single[i]@score(x[i,:,None]+x[j,None,:])@single[j]
    return a-b

data=[]
trials=[]
for case in cases:
    expected=quad(lambda x:np.exp(-x)*integrand(x,case),0,60,epsabs=1e-12,epsrel=1e-12)[0]
    for n in [8,64,320]:
        x,w=roots_laguerre(n)
        y=w@integrand(x,case)
        if n==320:
            assert abs(y-expected)<1e-8
        data.append(dict(case=case,n=n,expected=expected,laguerre=y,error=abs(y-expected),
                         single_exponential=integrand(1.,case)))
    if case=='one_exponential':
        assert abs(integrand(1.,case))<1e-12 and expected>0
    if case=='overdrive':
        assert expected<0
    for n in (6000,60000):
        scores=sample(n,case)
        se=scores.std(ddof=1)/np.sqrt(n)
        assert abs(scores.mean()-expected)<=5*se+1e-10
        margin=abs(expected-.025)-.004
        risk=np.exp(-n*max(margin,0)**2/2)
        if n==60000 and case in ('constant','variable'):
            assert risk<.001 and (case=='constant' or expected>.025)
        trials.append(dict(case=case,n=n,prediction=expected,sample=scores.mean(),se=se,
                           primary_risk=risk if case in ('constant','variable') else None))
save(name+'-data',data)
save(name+'-trials',trials)
check=[]
target=next(r['expected'] for r in data if r['case']=='variable')
for n in (12,32,80):
    d=direct(n)
    check.append(dict(occupations=n,estimate=d,prediction=target,error=abs(d-target)))
assert abs(d-target)<1e-8
save(name+'-counts',check)
fig,(a,b)=figure(name,'One energy meter, four fresh launches',(11.5,4.3))
x=np.linspace(0,3,350)
for key,col,lab in [('variable',blue,'changing action'),('one_exponential',orange,'masked at one score')]:
    a.plot(x,integrand(x,key),color=col,label=lab)
a.axvline(1.,ls=':',color=gray)
a.set(xlabel='Dimensionless Laplace argument',ylabel='Difference of exponential scores',
      title='One test frequency can miss a change')
a.legend(fontsize=8)
rr=trials[1::2]
y=np.arange(len(rr))
vals=[r['prediction'] for r in rr]
b.barh(y,vals,color=[blue if i<2 else gray for i in range(len(rr))],alpha=.78)
b.errorbar([r['sample'] for r in rr],y,xerr=[2*r['se'] for r in rr],color=orange,
           capsize=2,fmt='.',label='simulated ± 2 SE')
b.axvline(.025,ls=':',color=orange)
b.set(yticks=y,yticklabels=['fixed','variable','background','drifting dose','masked','two colors',
                            'overdrive','shared block'],xlabel='Difference of reciprocal scores',
      title='The four-launch comparison')
b.tick_params(axis='y',labelsize=8)
b.invert_yaxis()
finish(fig,name)
