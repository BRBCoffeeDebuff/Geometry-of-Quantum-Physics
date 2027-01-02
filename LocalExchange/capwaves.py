"""92N. Distinguish a detector-law test from a claim about continuous action."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.integrate import quad
from scipy.stats import beta
name='capwaves'
rng=np.random.default_rng(92014)
q=1.e-5
eta=.1
t64=.97*.98*.999**6
prior=np.array([.005,.994,.001])
lo=2*.994/.999-1


def qhit(t):
    return 1-prior@((1-t)**np.arange(3))


def avg(fun,B=np.inf,points=()):
    def integral(f,a,b):
        cuts=[a]+sorted(set(x for x in points if a<x<b))+[b]
        return sum(quad(f,j,k,epsabs=1e-12,epsrel=1e-12)[0] for j,k in zip(cuts,cuts[1:]))
    z=.999*integral(fun,lo,1)/(1-lo)
    z+=.002*integral(lambda w:fun(w)/w**3,1,B)
    if np.isfinite(B):
        z+=.001*integral(fun,B,3*B)/(2*B**3)
    return z


def sample(N,B):
    # Inverse probability, separate from quadrature. Redistribute the top tail.
    u=rng.random(N)
    x=lo+(1-lo)*u/.999
    rare=u>=.999
    x[rare]=np.sqrt(.001/(1-u[rare]))
    high=x>B
    if np.isfinite(B):
        x[high]=rng.uniform(B,3*B,size=high.sum())
    return x


def cap(t,B=np.inf):
    if t==0: return 0.
    return avg(lambda w:min(1,t*w),B,[1/t])


rows=[]
for t in np.unique(np.r_[np.linspace(0,1,201),eta,t64,.97*.98*.999,.023]):
    exact=qhit(t)
    A=cap(t)
    limited=cap(t,10)
    assert abs(A-exact)<1e-8 and (t<.1 or abs(limited-exact)<1e-8)
    rows.append(dict(t=t,number=exact,cap=A,bounded=limited,difference=limited-exact,
                     cap_if_fixed=min(1,.996*t),poisson_if_fixed=1-np.exp(-.996*t)))
assert abs(avg(lambda w:w)-.996)<1e-9 and abs(avg(lambda w:w,10)-.996)<1e-9
save(name+'-data',rows)
areas=[]
for n in [2,3,5,12,30]:
    for t in np.linspace(0,1,21):
        a=quad(lambda r:n*(n-1)*r*(1-r)**(n-2)*min(1,t/r),0,1,points=[t])[0]
        assert abs(a-(1-(1-t)**n))<1e-8
        areas.append(dict(n=n,t=t,integral=a,binomial=1-(1-t)**n))
save(name+'-integrals',areas)
def direct_check(B):
    count=600000
    w=sample(count,B)
    out=[]
    for t in [eta,.23,.49,.61,t64,.95,1]:
        p=qhit(t)
        f=(rng.random(count)<t*w).mean()
        se=np.sqrt(p*(1-p)/count)
        assert abs(f-p)<6*se+1.e-5
        out.append(dict(cut=B if np.isfinite(B) else 'unbounded',t=t,N=count,expected=p,frequency=f,se=se))
    return out
save(name+'-draws',direct_check(np.inf)+direct_check(10))


def ceiling(M,c):
    v=np.maximum(0,1-c)**10
    return ((np.sqrt(1+(M-1)*v)+(M-1)*np.sqrt(1-v))/M)**2


def accuracy(M,t):
    g=qhit(t)
    return g*(-np.expm1(M*np.log1p(-q))/(M*q))+(1-g)/M


C=1-(1-q)*(1-qhit(.1))
P=accuracy(64,t64)
save(name+'-laser',[dict(M=M,click=C,ceiling=ceiling(M,C),accuracy=accuracy(M,.97*.98*.999**k))
                     for k in [1,2,3,4,5,6,8] for M in [2**k]])
def split():
    t=.49
    hit=lambda w:1-(1-q)*max(0,1-t*w)
    a=1-(1-q)*(1-qhit(t))
    c=1-2*(1-a)+(1-q)**2*(1-qhit(2*t))
    z=avg(lambda w:hit(w)**2,points=[1/t])
    z2=avg(lambda w:hit(w)**2,10,[1/t])
    assert abs(z-z2)<1e-8 and z>=a*a
    return [dict(model=key,marginal=a,both=b,sole_A=a-b,sole_B=a-b,empty=1-2*a+b,
                 covariance=b-a*a) for key,b in [('quantum',c),('independent_cap',z)]]
tab=split()
save(name+'-split',tab)


def lower(k,N,risk): return np.where(k>0,beta.ppf(risk,k,1+N-k),0.)
def upper(k,N,risk): return np.where(k<N,beta.ppf(1-risk,k+1,N-k),1.)


def trials(missing):
    N=10000
    n=2000
    reps=8000
    a=rng.binomial(N,P*(1-missing),reps)
    b=rng.binomial(N,1-(1-C)*(1-missing),reps)
    gap=lower(a,N,.0025)-.001-ceiling(64,upper(b,N,.0025)+.001)
    x=tab[0]
    w=np.array([x[k] for k in ['both','sole_A','sole_B','empty']])
    f,g,h,e,miss=rng.multinomial(n,np.r_[(1-missing)*w,missing],size=reps).T
    prod=np.maximum(0,lower(f+g,n,.005/3)-.002)*np.maximum(0,lower(f+h,n,.005/3)-.002)
    other=prod-upper(f+miss,n,.005/3)-.002
    return dict(missing=missing,P=P,C=C,PPM_gap=gap.mean(),PPM_power=(gap>0).mean(),
                joint_gap=other.mean(),joint_power=(other>0).mean())


save(name+'-power',[trials(m) for m in [0,.01,.02,.03,.05,.075,.1,.125,.15]])
fig,(ax,bx)=figure(name,'One live input hides the difference. A split reveals it.',(10.2,3.8))
for k,col,ls,lab in [('number',blue,'-','Quantum'),('bounded',orange,'--','Continuous, bounded'),
                     ('poisson_if_fixed',green,'-.','Coherent, same mean')]:
    ax.plot([v['t'] for v in rows],[v[k] for v in rows],color=col,ls=ls,label=lab,lw=2.5)
ax.set(xlabel='Net transmission',ylabel='Hit probability before dark events')
ax.legend(fontsize=8)
for r,shift,col,lab in zip(tab,[-.18,.18],[blue,orange],['Quantum','Independent thresholds']):
    bx.bar(np.arange(4)+shift,[r[k] for k in ['empty','sole_A','sole_B','both']],.36,color=col,label=lab)
bx.set_xticks(np.arange(4),['Empty','A','B','Both'])
bx.set(ylabel='Probability per launch',ylim=(0,.62))
bx.legend(fontsize=8,ncol=2)
finish(fig,name)
