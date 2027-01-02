"""A signed confirmation of the lamp selected by a noisy pilot. Note 67N."""
from math import sqrt,exp,pi
from itertools import product
from functools import lru_cache
from scipy.integrate import quad, simpson
from scipy.special import ndtr
from common import np,save,figure,finish,blue,green,orange,gray

n,B,p,K,c = 192,4000,1/3,.5,1.5
rng = np.random.default_rng(67014)
lam = (3+sqrt(5))/6
cut,bias=.013,.003

@lru_cache(None)
def select(h,k,s,N):
    def density(z):
        return np.exp(-z*z/2)/sqrt(2*pi)*ndtr(z+(h-k)/s)
    lo=(.5-h)/s
    if N==0:
        return quad(density,lo,np.inf,epsabs=2e-13,epsrel=2e-13)[0]
    z=np.linspace(lo,12,N+1)
    return simpson(density(z),x=z)

def forecast(e,s,N=0):
    rate=checked=bright=0.
    for count,wt in enumerate([.001,.998,.001]):
        for f in product(range(3), repeat=count):
            h,k=f.count(1),f.count(2)
            for direct,share,prob in [(True,p,.5),(False,1-p,.998)]:
                w=wt*share*(1-e)**(count-h-k)*(e*prob)**h*(e*(1-prob))**k
                if direct:
                    a,b=select(h,k,s,N),select(k,h,s,N)
                    rate += w*(a+b)
                    checked += w*(a*min(c,h)+b*min(c,k))
                    if not N:
                        neither=ndtr((.5-h)/s)*ndtr((.5-k)/s)
                        assert abs(a+b+neither-1)<1e-10
                else:
                    bright += w*min(c,h)
    runs=(n*rate+1-(1-rate)**n)/2
    score=checked+bright-K*(runs+1)/n-lam
    return score,rate,checked,bright

def count_changes(labels):
    last=np.zeros(B,int)
    runs=np.zeros(B,int)
    for name in labels.T:
        runs += (name>0)&(name!=last)
        last=np.where(name>0,name,last)
    return runs

def score(label,names,check,budget,target):
    run=count_changes(names)
    z=(check.sum(axis=1)-K*(run+1)-lam*budget.sum(axis=1))/n
    se=z.std(ddof=1)/sqrt(B)
    assert abs(z.mean()-target)<5*se+1e-10
    trials.append(dict(case=label,mean=z.mean(),se=se,expectation=target,
                       runs=run.mean(),reject=int(z.mean()>cut)))

def photon(e,s):
    size=(B,n)
    d=rng.random(size)<p
    sent=rng.choice(3,size=size,p=[.001,.998,.001])
    gotten=rng.binomial(sent,e)
    left=rng.binomial(gotten,np.where(d,.5,.998))
    right=gotten-left
    x=left+rng.normal(0,s,size)
    y=right+rng.normal(0,s,size)
    names=np.where(d&(np.maximum(x,y)>.5),1+(y>x),0)
    take=np.where((names==1)|~d,left,right)
    recorded=np.minimum(c,take+rng.uniform(-.5,.5,size))
    valid=(names!=0)|~d
    exact=forecast(e,s)
    score(f'e={e} s={s}',names,recorded*valid,left+right+(sent-gotten),exact[0])
    for N in (32,128,512,2048):
        vals=forecast(e,s,N)
        error=max(abs(a-b) for a,b in zip(exact,vals))
        convergence.append(dict(e=e,s=s,steps=N,max_error=error,excess=vals[0]))
    assert error<1e-8
    return exact[0]

def balanced(rho):
    size=(B,n)
    d=rng.random(size)<p
    names=d*rng.integers(1,3,size)
    same=(rng.random(size)<rho)|(rng.random(size)<.5)
    val=np.where(d,same.astype(float),1.)
    score(f'shared {rho}',names,val,np.ones(size),rounding(rho))

def rounding(rho):
    return (1-p)+p*(.5+.5*rho)-K*(p/2+(1-(1-p)**n)/(2*n)+1/n)-lam

def vacuum(floor):
    size=(B,n)
    mixed=rng.random(size)>=p
    y=rng.uniform(-.5,.5,size)
    if floor:
        y=np.maximum(y,0)
    score('vacuum floor '+str(floor),np.zeros(size,int),y*mixed,
          np.zeros(size),(1-p)*floor/8-K/n)

def demand_test():
    # Fractional direct spending including arbitrary skips and clipped or noisy checks.
    z=[]
    for i in range(300):
        r=rng.uniform(0,3,(32,2))
        r[r<.45]=0.
        names=rng.integers(0,3,32)
        fills=np.full(2,K)
        bill=0.
        real=signed=error=0.
        last=runs=0
        for pair,name in zip(r,names):
            need=np.minimum(c,pair)
            extra=max(0,max(need-fills))
            bill+=extra
            fills=np.minimum(K,fills+extra-need)
            if name:
                runs+=last!=name
                last=name
                h=pair[name-1]
                eta=rng.uniform(-.5,.5)
                signed+=min(h+eta,c)
                real+=min(h,c)
                error+=eta*(h<c)
        assert signed<=real+error+1e-9 and real-K*runs<=bill+1e-9
        z.append(dict(case=i,runs=runs,charged=signed-K*runs,
                      corrected=real-K*runs,upper_noise=error,bill=bill))
    save('tworeaders-demands',z)

trials,convergence=[],[]
mu=photon(.99,.2)
photon(.99,.35)
photon(.95,.2)
for rho in (0,.5,1):
    balanced(rho)
vacuum(0)
vacuum(1)
demand_test()
save('tworeaders-trials',trials)
save('tworeaders-grid',convergence)
false=exp(-2*n*B*(cut-bias)**2/((c+K)**2+1))
miss=exp(-2*n*B*((mu-cut-bias)/(c+.5+2*K+2*lam))**2)
save('tworeaders-check',[dict(mean=mu,false_upper=false,miss_upper=miss,
    shared_to_cross=(cut-rounding(0))*2/p,allowed_if_only_bias=2*bias/p)])
assert mu>cut+bias and miss<.05 and false<.001
rows=[]
for a in np.linspace(0,1,101):
    s=.1+.5*a
    rows.append(dict(sigma=s,photon=forecast(.99,s)[0],
        lower_efficiency=forecast(.95,s)[0],shared=a,wave=rounding(a)))
save("tworeaders-data",rows)
fig,(x,y)=figure('tworeaders','One reading chooses. Another checks.')
x.plot([r['sigma'] for r in rows],[r['photon'] for r in rows],color=blue,label='99% absorption')
x.plot([r['sigma'] for r in rows],[r['lower_efficiency'] for r in rows],color=green,label='95% absorption')
x.set(xlabel='Pilot noise, standard deviation',ylabel='Excess energy per launch',title='Missed signals reduce the effect')
y.plot([r['shared'] for r in rows],[r['wave'] for r in rows],color=blue,label='Balanced waves')
y.set(xlabel='Probability of copying the first meter',title='Shared readout errors can fake it')
for ax in x,y:
    ax.axhline(cut,color=orange,ls='--',label='Cutoff')
    ax.axhline(0,color=gray,lw=.7)
    ax.legend(loc='lower right' if ax is y else 'lower left',fontsize=9)
finish(fig,'tworeaders')
