"""Noise on analog branch readings. Pair-conditioned decoding, exact conservative floor and held-out tests."""
from common import np,save,figure,finish,blue,orange,green,gray
from resolveall import intensity
from fractions import Fraction as F
from scipy.special import ndtr
from scipy.stats import binom
from scipy.integrate import quad
name='noisypair'
def batch(p,x,T,n):
    d=x/(x+p);m=len(p)
    c=np.zeros((len(x),m+1),complex);c[:,0]=1
    def f(t,c):
        g=.4/np.sqrt(m)*np.sin(np.pi*t)**2
        r=np.empty_like(c)
        r[:,0]=(-.2+1.4*t*t*(3-2*t))*c[:,0]+g*c[:,1:].sum(1)
        r[:,1:]=d*c[:,1:]+g*c[:,:1]
        return (-1j*T/n)*r
    for j in range(n):
        a=f(j/n,c);b=f((j+.5)/n,c+a/2);r=f((j+.5)/n,c+b/2);e=f((j+1)/n,c+r)
        c+=(a+2*b+2*r+e)/6
    return abs(c)**2
def budget(m,T,sigma,even):
    # sigma denominator supplied as a positive integer.
    K=F(T**3,25*m)*min(F(256,1000),F(105*T,1000))
    prob=F(1) if even else F(3,5)
    slope=F(m,m-1) if even else F(10,3)
    k=m-1 if even else 2
    a=F(283,1000)*K*slope*sigma
    h=min(1,F(1,2)/a)
    floor=prob*(F(1,2)-a*F(1-(1-h)**(k+1),k+1))
    def f(z):return float(prob)*k*(1-z)**(k-1)*max(0,.5-float(a)*z)
    q=quad(f,0,float(h),epsabs=1.e-14)[0]
    assert abs(q-float(floor))<1.e-12
    return float(K),float(floor)
def test(n=4096):
    rng=np.random.default_rng(8721)
    out=[];trials=[]
    for tag,m,T,width,even in [('primary',3,4,1000,False),('quiet',3,4,10000,False),
             ('short',3,1,1000,False),('binary',2,4,1000,True),('three',3,8,1000,True),
             ('eight',8,4,1000,True)]:
        K,lo=budget(m,T,width,even);s=1/width
        p=np.ones(m)/m if even else np.array([.3,.3,.4])
        x=rng.dirichlet(np.ones(m),n)
        v=batch(p,x,T,64*T);w=batch(p,x,T,32*T)
        e1=np.max(abs(v-w))
        e2=max(np.max(abs(intensity(p,t,T,'plain')[0]-v[i,1:])) for i,t in enumerate(x[:12]))
        assert max(e1,e2)<1.e-7,(tag,e1,e2)
        y=v+rng.normal(size=v.shape)*s
        i=np.arange(n);winner=(x/p).argmin(1)
        if even:
            pair=np.sort(np.argsort(x,axis=1)[:,:2],axis=1);active=np.ones(n,bool)
        else:
            pair=np.broadcast_to([0,1],(n,2));active=winner!=2
        a,b=pair.T
        # Assistant reveals sorted clean means as assigned to the pair with a hypothetical winner a.
        truth=v[i,a+1]-v[i,b+1];expected=np.where(winner==a,truth,-truth)
        guess=np.where((y[i,a+1]-y[i,b+1])*expected>=0,a,b)
        guess=np.where(active,guess,2)
        best=active*ndtr(-abs(truth)/(np.sqrt(2)*s))
        naive=y[:,1:].argmax(1)
        change=x/(x+p)
        assert np.max(abs(truth)-K*abs(change[i,a]-change[i,b]))<1.e-7
        gap=abs(x[i,a]-x[i,b])
        z=gap*(m-1 if even else 1)
        signal=winner.copy()
        cutoff=int(binom.ppf(.05/6,n,lo))-1
        while binom.cdf(cutoff+1,n,lo)<=.05/6:cutoff+=1
        while cutoff>=0 and binom.cdf(cutoff,n,lo)>.05/6:cutoff-=1
        N0=int(np.ceil(np.log(.05/6)/np.log1p(-lo)))
        out.append(dict(tag=tag,m=m,T=T,sigma=s,n=n,analytic=lo,oracle_mean=best.mean(),
                   mean_se=best.std(ddof=1)/np.sqrt(n),oracle_errors=sum(guess!=winner),
                   largest_errors=sum(naive!=winner),extra_errors=sum(signal!=winner),cutoff=cutoff,
                   zero_needed=N0,refine=e1,adaptive=e2,pair_rate=active.mean()))
        for k in range(10):
            take=active&(z>=k/10)&(z<(k+1)/10)
            trials.append(dict(tag=tag,left=k/10,hits=sum(take),predicted_errors=sum(best[take]),
                       observed_errors=sum(guess[take]!=winner[take]),largest_errors=sum(naive[take]!=winner[take])))
    save(name+'-data',out);save(name+'-trials',trials)
    fig,(a,b)=figure(name,'Extra information cannot undo noise in a pair of readings',(11.6,4.55))
    for tag,col in [('primary',blue),('short',orange),('quiet',green)]:
        z=[r for r in trials if r['tag']==tag and r['hits']>0]
        a.plot([r['left']+.05 for r in z],[r['predicted_errors']/r['hits'] for r in z],marker='o',color=col,
               label={'primary':'T = 4','short':'T = 1','quiet':'T = 4, quieter'}[tag])
    a.set(xlabel='Distance between shares 1 and 2',ylabel='Mean assisted error probability',
          title='When one of the two must win',ylim=(-.05,.64));a.legend(fontsize=8,ncol=3,loc='upper center')
    a.set_xlim(-.01,1.01)
    j=np.arange(len(out))
    for col,lab,vals,sym in [(gray,'Guaranteed floor',[r['analytic'] for r in out],'_'),
           (blue,'Assisted',[r['oracle_mean'] for r in out],'o'),
           (orange,'Largest power',[r['largest_errors']/n for r in out],'^')]:
        b.scatter(j,vals,color=col,label=lab,marker=sym,s=62)
    b.set(yscale='log',ylabel='Error probability',title='Six simulated preparations',
          xticks=j,xticklabels=['Primary','Quieter','Short','2 equal','3 equal','8 equal'],ylim=(1.e-5,8.0))
    b.legend(loc='upper center',ncol=3,fontsize=8)
    finish(fig,name)
if __name__=='__main__':test()
