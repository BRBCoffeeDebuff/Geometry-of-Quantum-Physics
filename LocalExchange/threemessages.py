"""Three local messages. Exact product contractions, grouped strings and thermal statistics."""
from common import np,figure,finish,save,green,blue,orange,gray
from scipy.stats import binom
from itertools import product
name='threemessages'
eta=.6
def model(mu,r):
    # Single-site active report rates with an empty or occupied incident mode.
    d=1+mu
    b0=1/d;b1=mu/d**2
    p0=(1-eta/d)/d
    p1=(mu*(1-eta/d)+eta/d)/d**2
    z=np.exp(-r)*(r*b0+b1)
    z1=np.exp(-r)*(r*p0+p1)
    w=eta*r*np.exp(-2*r)/d**4
    return z,z1,w
def verify(n,mu,r):
    # Coarse-grain signal occupations >=2 into one state, which always gives zero.
    d=1+mu
    vac=np.array([1/d,mu/d**2])
    one=np.array([1/d-eta/d**2,mu/d**2+eta*(1-mu)/d**3])
    P=np.diag(np.r_[vac,1-sum(vac)])
    Q=np.diag(np.r_[one,1-sum(one)])
    T=np.zeros((3,3))
    T[1,0]=np.sqrt(eta)/d**2
    def tensor(l):
        a=1.
        for u in l:a=np.kron(a,u)
        return a
    sig=np.zeros((3**n,3**n))
    mix=sig.copy()
    for i,j in product(range(n),repeat=2):
        op=tensor([Q if k==i==j else T if k==i else T.T if k==j else P for k in range(n)])/n
        sig+=op
        if i==j:mix+=op
    assert abs(np.trace(sig)-1)<1e-10
    def effects(phi):
        out={}
        for x in (-1,1):
            v=np.exp(-r/2)*np.array([np.sqrt(r)*np.exp(-1j*phi),x,0])/np.sqrt(2)
            out[x]=np.outer(v,v.conj())
        out[0]=np.eye(3)-out[-1]-out[1]
        return out
    def prob(state,ef):return np.einsum('ij,ji->',state,ef).real
    z,z1,w=model(mu,r)
    err=0.;tv=0.;mass=0.
    E=effects(0.)
    U=effects(.71)
    for x in product([-1,0,1],repeat=n):
        m=sum(i*i for i in x)
        a=tensor([E[i] for i in x])
        b=tensor([U[i] for i in x])
        c=tensor([np.diag(np.diag(E[i])) for i in x])
        ps=prob(sig,a);pd=prob(mix,a)
        mass+=ps
        diag=(m*z1*(z/2)**max(m-1,0)*(1-z)**(n-m)/2+
             (n-m)*(1-z1)*(z/2)**m*(1-z)**max(n-m-1,0))/n
        diff=w*(sum(x)**2-m)/n*(z/2)**max(m-2,0)*(1-z)**(n-m)/4
        err=max(err,abs(ps-pd-diff),abs(pd-diag),abs(ps-prob(sig,b)),abs(pd-prob(sig,c)))
        tv+=abs(ps-pd)/2
    assert err<1e-9 and abs(mass-1)<1e-9
    return tv,err
def f(m):
    # Second finite difference of binomial tails.
    k=np.floor((m+np.sqrt(m))/2).astype(int)+1
    h=np.maximum(m-2,0)
    return m*(m-1)/2*(binom.pmf(k-2,h,.5)-binom.pmf(k-1,h,.5))
def stats(n,mu,B):
    r=min(1,B/n)
    z,z1,w=model(mu,r)
    m=np.arange(n+1)
    P=binom.pmf(m,n,z)
    Pd=binom.pmf(m,n-1,z)*(1-z1)+binom.pmf(m-1,n-1,z)*z1
    rule=2*binom.sf(np.floor((m+np.sqrt(m))/2),m,.5)
    tv=w/(n*z*z)*float(P@f(m)) if z>0 else 0.
    coin=w*f(np.array([n]))[0]/n
    base=P@rule;deph=Pd@rule
    cap=eta*min(1.,B/(1+mu),B/(n*mu) if mu>0 else 1.)
    low=(n-1)*w/(2*np.e*(1+n*z))
    assert max(abs(sum(P)-1),abs(sum(Pd)-1),tv-cap,coin-tv,low-tv)<1e-9
    return dict(n=n,mu=mu,B=B,r=r,z=z,z1=z1,blank=base,deph=deph,wave=deph+tv,
                tv=tv,randomize_zeros=coin,lower=low,upper=cap)
checks=[]
for n in (2,3,4):
    for mu in (0.,.25,1.3):
        for B in (0.,.4,1.,n):
            v,e=verify(n,mu,B/n)
            err=abs(v-stats(n,mu,B)['tv'])
            assert err<1e-9
            checks.append(dict(n=n,mu=mu,B=B,direct=v,err=e,tv_error=err))
save(name+'-checks',checks)
data=[]
for i in range(1,14):
    n=2**i
    for tag,mu in [('warm',.25),('vacuum',0.),('one',1/n),('bright',1.3)]:
        for kind,B in [('fixed',1.),('adapt',min(n,1+n*mu)),('full',n)]:
            data.append(dict(case=tag,budget=kind,**stats(n,mu,B)))
save(name+'-data',data)
rng=np.random.default_rng(8509)
trials=[]
for n,mu,B in [(4,.25,1.),(64,.25,17.),(64,1/64,1.),(64,0.,1.),(128,1.3,128.)]:
    q=stats(n,mu,B)
    r=B/n;z,z1,w=model(mu,r)
    N=120000
    # Sample the active sites, then independently enumerate the sign count law,
    # without using f(m) or the reduced alarm prediction.
    for mode in ('blank','deph','wave'):
        M=rng.binomial(n-1,z,N)+(rng.random(N)<(z if mode=='blank' else z1))
        hit=0
        for m,c in zip(*np.unique(M,return_counts=True)):
            j=np.arange(m+1)
            p=binom.pmf(j,m,.5)
            if mode=='wave':
                ratio=(m*z1/z+(n-m)*(1-z1)/(1-z))/n
                p*=1+w*((2*j-m)**2-m)/(n*z*z*ratio)
            assert min(p)>-1e-10 and abs(sum(p)-1)<1e-9
            samples=rng.choice(j,c,p=np.maximum(0,p)/np.maximum(0,p).sum())
            hit+=np.sum((2*samples-m)**2>m)
        se=np.sqrt(q[mode]*(1-q[mode])/N)
        assert abs(hit/N-q[mode])<6*se+1e-12
        trials.append(dict(n=n,mu=mu,B=B,mode=mode,N=N,observed=hit/N,expected=q[mode],se=se))
save(name+'-trials',trials)
fig,(a,b)=figure(name,'Finite reference beams and three messages per site',(11,4.15))
for case,kind,label,col in [('warm','adapt','Warm, budget 1 + n/4',blue),
                         ('warm','fixed','Warm, budget 1',orange),
                         ('one','fixed','One thermal photon total, budget 1',green)]:
    d=[row for row in data if row['case']==case and row['budget']==kind]
    a.loglog([r['n'] for r in d],[r['tv'] for r in d],'o-',color=col,ms=4,label=label)
n=[r['n'] for r in d]
b.loglog(n,[r['tv'] for r in d],'o-',color=green,label='Keep zero reports',ms=4)
b.loglog(n,[r['randomize_zeros'] for r in d],'o-',color=orange,label='Replace zeros by fair signs',ms=4)
for ax in [a,b]:
    ax.set(xlabel='Sites',ylabel='Wave versus random-site contrast')
    ax.legend(fontsize=8)
a.set_title('Budget in mean reference photons')
b.set_title('One reference and one background photon on average')
finish(fig,name)
print(stats(64,.25,17))
