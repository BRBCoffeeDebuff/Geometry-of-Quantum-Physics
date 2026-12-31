"""Note 67U. Individual energy audits and late optical phases."""
from itertools import product
from math import sqrt,log,exp,lgamma,log1p,factorial,ceil,comb
from scipy.optimize import minimize_scalar
from scipy.stats import binom
from scipy.linalg import hadamard
from common import np,save,figure,finish,blue,green,orange,gray
rng=np.random.default_rng(67021)
phase=np.array([1,1j,-1,-1j])
d,n,b,A=32,10,.91,1.02
B=n*A

def wave(d,B,A,b,s=1.):
    r=d*b/(s*B)
    if r<=1:
        return 1.
    return min(1.,d*exp(-B/A*(r-1-log(r))))

def repeat(d,n,e):
    return 1-sum(binom.pmf(m,n,e)*np.prod(1-np.arange(m)/d) for m in range(n+1))

rows=[]
for s in (1,1.01):
    for a in np.unique(np.r_[np.linspace(A,B,61),np.linspace(A,3.5,81)]):
        p=wave(d,B,a,b,s)
        # Optimize directly over the exponential tilt, in units of its pole
        def logbound(h):
            return log(d)-h*d*b/(s*a)-(B/a)*log1p(-h)
        res=minimize_scalar(logbound,method='bounded',bounds=(0,1),
                            options={'xatol':1e-12})
        assert abs(min(1.,exp(res.fun))-p)<1e-8
        rows.append(dict(peak=a,s=s,upper=p,rejection=binom.sf(11,96,p)))
save('metered-data',rows)
moments=[]
for size in (2,4,8):
    a=np.ones(size)/sqrt(size)
    z=np.array(list(product(phase,repeat=size)))
    q=abs((z@a)/sqrt(size))**2
    for beta in (.1,.5,.9):
        actual=np.exp(q*size*beta).mean()
        bound=1/(1-beta)
        assert actual<bound+1e-9
        moments.append(dict(d=size,beta=beta,mgf=actual,upper=bound))
save('metered-moments',moments)
H=hadamard(d)/sqrt(d)
a=rng.normal(size=d)+1j*rng.normal(size=d)
a/=np.linalg.norm(a)
N=20000

def run(e,impure):
    successes=0
    audited=0
    for _ in range(N//250):
        z=rng.choice(phase,(250,n,d))
        probs=abs((z*a)@H.T)**2
        assert np.max(abs(probs.sum(axis=2)-1))<1e-9
        sent=np.ones((250,n),int)
        if impure:
            sent=rng.choice(3,size=sent.shape,p=[.001,.998,.001])
        accepted=(sent<=1).all(axis=1)
        audited+=accepted.sum()
        hits=(rng.random(sent.shape)<e)&(sent>0)
        ports=(rng.random((250,n,1))>probs.cumsum(axis=2)).sum(axis=2)
        heat=np.zeros((250,d))
        i,j=np.nonzero(hits)
        np.add.at(heat,(i,ports[i,j]),.96)
        successes+=(accepted&(heat.max(axis=1)>1+b)).sum()
    exact=repeat(d,n,e)
    if impure:
        # No pairs in a passing block. Vacuum gates cannot heat.
        exact=.999**n*repeat(d,n,e*.998/.999)
    observed=successes/N
    se=sqrt(exact*(1-exact)/N)
    assert abs(observed-exact)<5*se
    return dict(eta=e,pairs=impure,blocks=N,audited=audited,expected=exact,
                observed=observed,se=se,lower=repeat(d,n,e)*(.998**n if impure else 1))

trials=[run(e,i) for e,i in [(.5,False),(.5,True),(.25,False)]]
save('metered-trials',trials)
p=wave(d,B,A,b)
false=binom.sf(11,96,p)
miss=binom.cdf(11,96,trials[1]['lower'])
save('metered-check',[dict(wave=p,photon=trials[0]['lower'],impure=trials[1]['lower'],
                           false_upper=false,miss_upper=miss,
                           wave_101=wave(d,B,A,b,1.01),
                           risk_101=binom.sf(11,96,wave(d,B,A,b,1.01)),
                           miss_25=binom.cdf(11,96,trials[2]['lower']))])
assert false<.001 and miss<.05
# Adaptive input follows the hottest output from the preceding launch.
# An overbright last launch kills selected blocks. No resampling failed blocks.
ctrl=[]
for mode in ('adaptive','selective failure','leaked'):
    total=np.zeros((N,d))
    dropped=np.zeros(N,bool)
    winner=np.zeros(N,int)
    for j in range(n):
        z=rng.choice(phase,(N,d))
        field=H[winner].astype(complex)
        amount=np.where(total.max(axis=1)>.20,A,.92)
        if mode=='selective failure' and j==n-1:
            amount=np.where(total.max(axis=1)>.53,A,3.)
        if mode=='leaked':
            field*=z.conj()
        dropped|=amount>A
        output=abs((field*z)@H.T)**2
        total+=output*amount[:,None]
        winner=np.argmax(total,axis=1)
    # Give every receiver all its initial reserve in the heat tally.
    good=total.max(axis=1)>b
    count=(good&~dropped).sum()
    ctrl.append(dict(model=mode,blocks=N,passed=(~dropped).sum(),
        all_rate=count/N,selected=count/max(1,(~dropped).sum())))
save('metered-controls',ctrl)

# First power of two satisfying a conservative sufficient condition.
scales=[]
for K in range(1,5):
    r=K+1
    for e in [.5,.1]:
        for j in range(4,42):
            m=2**j
            h=.96*r-K-.01
            count=int(.4*m*h/A)
            if count<r:
                continue
            logmu=(log(m)+sum(log((count-i)*e/m) for i in range(r))
                   -log(factorial(r))+(count-r)*log1p(-e/m))
            q=wave(m,count*A,A,h)
            if logmu>=log(9) and q<.01:
                scales.append(dict(K=K,eta=e,d=m,n=count,tally=h+K,
                                   log10_wave=(log(m)-count*(m*h/(count*A)-1-log(m*h/(count*A))))/log(10),
                                   photon=1/(1+exp(-logmu))))
                break
        else:
            raise AssertionError('dimension search exhausted')
save('metered-scale',scales)
fig,(x,y)=figure("metered","Ten launches and 32 outputs")
for s,col in ((1,blue),(1.01,green)):
    a=[r for r in rows if r['s']==s]
    x.plot([r['peak'] for r in a],[r['upper'] for r in a],color=col,
           label='Flat mixer' if s==1 else '1% excess allowed')
x.axhline(trials[1]['lower'],ls='--',color=orange,label='Photon lower bound')
x.set(xlabel='Maximum energy allowed in any launch',ylabel='Block success probability',
      title='Keep total energy at most 10.2',xlim=(1,3.5))
x.legend(fontsize=8.5)
z=np.arange(0,46)
for prob,col,label in [(p,blue,'Wave at bound'),(trials[1]['lower'],orange,'Photon at floor')]:
    y.plot(z,binom.pmf(z,96,prob),'.-',color=col,label=label)
y.axvline(12,ls='--',color=gray,label='Reject at 12')
y.set(xlabel='Successful blocks out of 96',ylabel='Probability',
      title='Reference distributions')
y.legend(fontsize=8.5)
finish(fig,'metered')
