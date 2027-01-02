"""A conditional upper bound on mixing of the original source, one use."""
from common import np,save,figure,finish,green,orange,blue,gray
from scipy.linalg import expm
from scipy.special import polygamma,xlogy
from scipy.stats import binom
from scipy.optimize import brentq
name="mixedlimit"
rng=np.random.default_rng(8316)
settings=(.1,.25,.5,2/3)


def g(t):
    return xlogy(1+t,1+t)-xlogy(t,t)


def entropy(p):
    return -np.sum(xlogy(p,p))


def constants(x):
    beta=-np.log(x)
    ratio=x*beta/(np.log(2-x)-x*beta)
    cost=-2*np.log(2*np.sqrt(x)*(1-x)+x*x)
    return beta,ratio,cost


def bound(x,eps,u=0,v=0,w=0,z=0,ht=0):
    beta,k,cost=constants(x)
    theta=2*np.arcsin(np.sqrt(np.minimum(1,(1+x)*eps)/2))
    h=(x/(1-x)+ht)/np.cos(theta/2)**2
    f=6*theta*np.arccosh(((1+2*h)**2*polygamma(1,h+1))**(1/3))
    return (beta*((1+4*k)*u+v)+2*k*(w+z)+2*(1+k)*f)/cost


def maxeig(x):
    h=x/(1-x)+.001
    target=g(x/(1-x))-.005
    def deficit(q):
        return entropy([q,1-q])+(1-q)*g(h/(1-q)-1)-target
    return brentq(deficit,1/(1+h),1-1.e-12)


def upper(x,n):
    return bound(x,-np.expm1(np.log(.01)/n)/.90,.001,.001,.005,.005,.001)


def orth(x,c):
    c=c/np.linalg.norm(c)
    p=np.linalg.svd(c,compute_uv=False)**2
    lev=np.arange(len(p))
    energy=(abs(c)**2*(lev[:,None]+lev)).sum()
    floor=2*(lev@p)+p[0]-p[1]
    beta,k,d=constants(x)
    val=beta*energy-2*entropy(p)-2*np.log1p(-x)
    if abs(c[0,0])==0:
        assert energy>=floor-1e-8 and val>=d-1e-8
    return dict(dim=len(p),vacuum=abs(c[0,0])**2,energy=energy,floor=floor,
                penalty=val,limit=d,surplus=val-d)


def rand(d):
    return rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))


def channel(x,d):
    # Finite isometry A -> B F. Renormalize each column after cutting
    # total output F at d, retaining input levels up to floor(d/3).
    m=d//3+1
    j=np.arange(m)
    p=x**j
    p/=sum(p)
    k=np.arange(d+1)
    coeff=np.sqrt(.5*binom.pmf(j,k[:,None],.5))
    coeff/=np.linalg.norm(coeff,axis=0)
    assert max(abs(np.sum(coeff**2,axis=0)-1))<1e-10
    q=np.zeros(d+1)
    silent=np.zeros(2)
    direct=np.zeros(2)
    a=x/(1+x)
    for n in k:
        u=np.arange(n+1)
        fired=u[u<m]
        t=np.zeros(n+1)
        t[fired]=np.sqrt(p[fired])*coeff[n,fired]
        q[n-u]+=t**2
        sub=np.sqrt(np.arange(1,n+1)*np.arange(n,0,-1))
        R=np.diag(sub,-1)
        V=expm(np.arctan(np.sqrt(x))*(R.T-R))
        amp=np.column_stack((t,t*(-1.)**u))
        silent+=(V@amp)[0]**2
        direct+=(np.sqrt(binom.pmf(u,n,a))@amp)**2
    assert abs(sum(q)-1)<1e-9 and max(abs(silent-direct))<1e-8
    results=[]
    r=x/(1-x)
    for mix in (0,1e-6,.03,.5):
        probs=np.array([1-mix,mix])
        eps=max(0,1-silent@probs)
        expected=mix*(1-(1-x)/2/(1-(1+x)/2*(1-2*a)**2))
        source=np.sqrt(p[:,None]*p[None,:])*(1-mix+mix*(-1.)**(j[:,None]+j))
        imp=1-np.linalg.eigvalsh(source)[-1]
        cross=(1-np.sqrt(1-4*mix*(1-mix)*(1-(p@((-1.)**j))**2)))/2
        h=j@p
        excess=bound(x,eps,h-r,h-r,g(r)-entropy(p),g(r+1)-entropy(q),max(h,x*k@q)-r)
        assert abs(imp-cross)<1e-9 and imp<=excess+1e-8
        results.append(dict(x=x,last=d,flipped=mix,lambda_deficit=imp,nonvacuum=eps,
                    infinite=expected,convergence=eps-expected,
                    check=max(abs(silent-direct)),upper_raw=excess))
    return results


def loss(z,x):
    d=len(z)
    out=np.zeros_like(z)
    for n in range(d):
        k=np.arange(n,d)
        op=np.zeros_like(z)
        op[k-n,k]=np.sqrt(binom.pmf(n,k,1-x))
        out+=op@z@op.conj().T
    return out


def tangent(x,z):
    z=z/np.trace(z)
    out=loss(z,x)
    assert abs(np.trace(out)-1)<1.e-10
    a,b=[entropy(np.maximum(0,np.linalg.eigvalsh(t))) for t in (z,out)]
    beta,k,_=constants(x)
    lower=g(x/(1-x))+k/(1+k)*(a-g(1/(1-x)))
    assert b>=lower-1.e-8
    return dict(x=x,levels=len(z),S_in=a,S_out=b,tangent=lower,slack=b-lower)


sets,checks,rows,tests,trials=[],[],[],[],[]
for x in settings:
    beta,k,d=constants(x)
    for dim in (2,5,12,32,96):
        t=x**(np.arange(dim,dtype=float))
        t[:2]=np.sqrt(x)
        A=np.diag(np.sqrt(t))
        A[[0,1]]=A[[1,0]]
        opt=orth(x,A)
        ref=-2*np.log(1-x)-2*np.log(t.sum())
        assert abs(opt['penalty']-ref)<1e-8
        sets.append(dict(x=x,kind='swapped',**opt))
        if dim<40:
            A=np.diag(x**(np.arange(dim)/2))
            sets.append(dict(x=x,kind='allowed_vacuum',**orth(x,A)))
            for _ in range(6):
                A=rand(dim)
                A[0,0]=0
                sets.append(dict(x=x,kind='random',**orth(x,A)))
                tests.append(dict(kind='random',**tangent(x,A@A.conj().T)))
        for y in (.2,1,2):
            b=y/(1-x)
            tests.append(dict(kind='thermal',**tangent(x,np.diag((b/(1+b))**np.arange(dim)) )))
    for n in (18,48,128,204):
        result=channel(x,n)
        checks.extend(result)
        if n==204:
            assert max(abs(t["convergence"]) for t in result)<1e-8
    for eps in (0,1e-12,1e-10,1e-8,1e-6,1e-4):
        rows.append(dict(x=x,lit=eps,penalty=d,K=k,ideal=bound(x,eps),
                         margins=bound(x,eps,.001,.001,.005,.005,.001)))
    for n in (100000,1000000,10000000,100000000):
        lim=-np.expm1(np.log(.01)/n)/.90
        q=upper(x,n)
        trials.append(dict(x=x,n=n,threshold=lim,ideal=bound(x,lim),upper_raw=q,
                     largest_source_lower=max(0.,1-q),largest_R_upper=maxeig(x),
                     pass_at_1e_7_eta90=(1-.90e-7)**n,per_trial_dark_for_99pct_pass=1-(.99)**(1/n)))

assert upper(.1,1000000)<.1 and 1-upper(.1,1000000)>maxeig(.1)
save(name+'-data',rows)
save(name+'-trials',trials)
save(name+'-split',checks)
save(name+'-gap',sets)
save(name+'-tangent',tests)
# A conservative, sufficient calibration by individual matrix elements.
# Costs cover statistical precision only. Bias and energy tails are separate.
cal=[]
for label,h,d,e in [('R',1/9,6,.001),('A',1/9,6,.001),('B',10/9,18,.01)]:
    t=h/(1+h)
    p=(1-t)*t**np.arange(d)
    mu=np.arange(d)@p
    slack=e*.3
    n_avg=int(np.ceil((d-1)**2*np.log(2/.001)/(2*slack**2)))
    count=n_elem=0
    delta=0.
    short=0.
    if label!='A':
        count=d*d
        delta=.00005/d**1.5
        # Each component has outcome range at most one.
        n_elem=int(np.ceil(np.log(2*count/.001)/(2*delta**2)))
        err=.0001+np.sqrt(2)*delta*d**1.5
        lower=p.sum()-err
        tv=err/lower
        short=g(h)-lower*(entropy(p/p.sum())-tv*np.log(d-1)-entropy([tv,1-tv]))
        assert short<.005
    assert h-mu<slack
    cal.append(dict(mode=label,levels=d,tail_cap=slack,target_tail=h-mu,
                    mean_error=slack,mean_trials=n_avg,observables=count,
                    element_error=delta,per_observable=n_elem,entropy_shortfall=short,
                    total=n_avg+count*n_elem))
save(name+'-calibration',cal)
fig,(a,b)=figure(name,'What can a quiet detector certify about the original pair?',(10.9,4.2))
eps=np.geomspace(1e-13,1e-3,400)
n=np.geomspace(1e3,1.e9,400)
for x,c,label in zip(settings,[blue,green,orange,gray],['0.10','0.25','0.50','0.67']):
    a.loglog(eps,bound(x,eps),c=c,label=label)
a.axhline(1,color=gray,ls=':')
a.set(title='With exact marginal calibration',xlabel='Nonvacuum probability at the quiet port',
      ylabel='Upper bound on weight outside main state',ylim=(1e-5,3.0))
a.legend(title='Ratio x',fontsize=8,ncol=2)
b.semilogx(n,np.maximum(0,1-upper(.1,n)),c=blue,label='With calibration margins')
b.semilogx(n,np.maximum(0,1-bound(.1,-np.expm1(np.log(.01)/n)/.90)),c=green,label='Exact marginals')
b.axhline(maxeig(.1),color=orange,ls='--',label='Separable ceiling with margins')
b.plot(1e6,1-upper(.1,1e6),'o',c=blue)
b.set(title='One faint reference, no observed hits',xlabel='Independent launches at 90% efficiency or better',
      ylabel='Lower bound on largest source weight',ylim=(.52,1.02))
b.legend(fontsize=8,loc='lower right')
for ax in a,b:
    ax.grid(alpha=.18)
finish(fig,name)
