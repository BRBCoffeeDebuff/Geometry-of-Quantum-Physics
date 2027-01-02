"""Two nonnegative products for a fixed, bounded, calibrated deposit."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.stats import qmc,binom
from math import comb
from fractions import Fraction as F
from manymeters import propagate,speed
name='onefraction'
c=.042
alpha=.01
def logpath(q,rad,missing=False):
    def series(y):
        h=np.maximum(0,abs(1-c-2*y)-2*rad)/(1-c)
        if missing:h[:,6]=0
        with np.errstate(divide='ignore'):
            return np.cumsum(2*np.log(h),axis=1)
    return np.minimum(series(q),series(1-q))/np.log(10)
def run():
    assert speed(np.array([.6,.3,.1]))*8<6.05
    # exact check of simplified three-port coefficient, using cos(x)>=1-x^2/2
    k=F(605,100)
    assert 3*F(1414,1000)*(1-F(1,4)/k**2)**3/(16*k)>F(42,1000)
    r=F(1042,958)**2
    b=1
    while r**b<100:b+=1
    assert b==28 and r**(b-1)<100
    p=np.array([.6,.3,.1])
    points=qmc.Sobol(2,scramble=True,seed=85030).random_base2(10)
    x=np.diff(np.sort(points,axis=1),axis=1,prepend=0.,append=1.)
    actual=propagate(x,p,8,np.ones(3),144)[:,1]
    prob=actual.mean()
    rng=np.random.default_rng(85025)
    rows=[];trials=[];paths={}
    N=8192;n=128
    for case in ['wave','exclusive','zero','drift','missing']:
        if case=='wave':q=rng.choice(actual,(N,n))
        elif case=='zero':q=np.zeros((N,n))
        elif case=='drift':
            q=np.where(rng.random((N,1))<.8,(np.arange(n)[None,:]+rng.integers(0,2,(N,1)))%2,.5)
        else:q=(rng.random((N,n))<prob).astype(float)
        for rad in [0.,.001,.005,.02]:
            score=logpath(q,rad,case=='missing')
            reject=score>=2
            if case=='exclusive' and rad==0:
                assert (reject[:,-1]==((q.sum(1)>=b)&(q.sum(1)<=n-b))).all()
            if case in ('missing','zero'):assert not reject.any()
            if case in ('wave','exclusive') and rad in (0.,.005):
                paths[(case,rad)]=score[0]
            hits=reject.any(1)
            rows.append(dict(case=case,radius=rad,N=N,n=n,prob=prob,by_end=hits.mean(),
                         final=reject[:,-1].mean(),SE=hits.std(ddof=1)/np.sqrt(N),
                         min_trials=int((np.where(hits,reject.argmax(1)+1,n+1)).min())))
    for n in [56,64,80,96,128]:
        v=sum(comb(n,i)*prob**i*(1-prob)**(n-i) for i in range(b,n-b+1))
        check=binom.cdf(n-b,n,prob)-binom.cdf(b-1,n,prob)
        assert abs(v-check)<1.e-12
        trials.append(dict(n=n,min_per_side=b,exact=v,cdf=check))
    save(name+'-data',rows);save(name+'-trials',trials)
    fig,(a,l)=figure(name,'A fixed meter can challenge the sweep',(10.5,3.8))
    x=np.linspace(0,1,600)
    for z,txt,col in [(x,'First product',blue),(1-x,'Second product',orange)]:
        a.plot(x,(1-2*z/(1-c))**2,label=txt,color=col)
    a.set(xlabel='Fraction received in port one',ylabel='Multiplier',title='Each launch updates both products')
    a.axhline(1,color=gray,ls=':',lw=1)
    a.legend(fontsize=8,loc='lower left')
    for (case,rad),p in paths.items():
        l.plot(np.arange(1,len(p)+1),np.maximum(-3,p),color=blue if case=='wave' else orange,
               ls='--' if rad else '-',label=('Sweep' if case=='wave' else 'Exclusive')+(' ± .005' if rad else ''))
    l.axhline(2,color=green,lw=1.4,ls=':')
    l.text(2,2.15,'Reject at 100',fontsize=8,color=green)
    l.set(xlabel='Independent launches',ylabel='Smaller product, log base 10',title='One example per source, clipped below −3')
    l.legend(fontsize=8,ncol=2,loc='center right',bbox_to_anchor=(1,.235))
    finish(fig,name)
if __name__=='__main__':run()
