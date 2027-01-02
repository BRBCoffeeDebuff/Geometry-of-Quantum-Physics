"""A private phase perturbation at B. Sharp arc law, exhaustive finite circles, physical gate simulation."""
from common import np,save,figure,finish,blue,orange,green,gray
from itertools import combinations
from scipy.integrate import quad
from scipy.stats import binom,beta
name='shakethehand'
def floor(a,b,r,kind='flat'):
    q=abs(1-a-b)/2
    m=min(a,b,1-a,1-b)
    def tail(x):
        if r==0:return 0.
        k=2 if kind=='flat' else 3
        return max(0.,r-x)**k/(k*r**(k-1))
    return max(0.,a+b-1)+tail(q)-tail(q+m)
def intersect(z,a,b):
    return sum(max(0.,min(a/2,.5+b/2-z+j)-max(-a/2,.5-b/2-z+j)) for j in [-1,0,1])
def exact(a,b,r,kind):
    if r==0:return intersect(0.,a,b)
    def part(z):
        y=1/(2*r) if kind=='flat' else (1-abs(z)/r)/r
        return intersect(z,a,b)*y
    pts=np.unique(np.clip([0]+[i*(1+j*a+k*b)/2 for i in [-1,1] for j in [-1,1] for k in [-1,1]],-r,r))
    return quad(part,-r,r,points=pts,epsabs=1.e-11)[0]
def brute(n,x,y,L):
    diff=(np.arange(n)[:,None]-np.arange(n)[None,:])%n
    W=(np.minimum(diff,n-diff)<=L).astype(int)
    assert (W.sum(1)==2*L+1).all()
    def opt(h):return np.sort(W[list(h)].sum(0))[:y].sum()
    vals=[opt(h) for h in combinations(range(n),x)]
    best=min(vals)
    assert opt(range(x))==best
    scale=n*(2*L+1)
    r=(L+.5)/n
    target=floor(x/n,y/n,r)
    assert abs(best/scale-target)<=.75/n+1.e-10
    return dict(n=n,acceptA=x,acceptB=y,halfSteps=L,sets=len(vals),min_double=best/scale,flat_continuum=target)
def dist(x):return abs((x+.5)%1-.5)
def bounds(lo,hi,N):
    q=.01/3
    v=beta.ppf(q,np.maximum(1,lo),N-lo+1)
    a,b=np.maximum(0,np.minimum(.50,np.where(lo==0,0,v)-.001))
    upper=min(1.,beta.isf(q,hi+1,N-hi)+.001) if hi<N else 1.
    return dict(Alo=a,Blo=b,lower=max(0.,floor(a,b,.10)-.002),upper=upper)
def run():
    data=[];trials=[];check=[];sims=[]
    for eta,p in [(1,.5),(.95,.5),(.75,.5),(.95,.7),(.8,.935),(1.25,.5)]:
        a=eta*p;b=eta*(1-p)
        for r in [0,.025,.05,.1,.125,.2,.3,.5]:
            for kind in ['flat','tent']:
                v=floor(a,b,r,kind);s=exact(a,b,r,kind)
                assert abs(v-s)<1.e-9
                if kind=='flat' and r==.5:assert abs(v-a*b)<1.e-10
                data.append(dict(a=a,b=b,r=r,kernel=kind,lower=v,intersection=s,error=abs(v-s)))
    save(name+'-data',data)
    for n in [7,8,12,15,18]:
        for x,y in [(n//2,n//2),(n//3,n//2),(n//2,n//2+1)]:
            for L in [1,n//4]:
                check.append(brute(n,x,y,L))
    save(name+'-grids',check)
    rng=np.random.default_rng(8618)
    N=50000
    for mode in ['photon','flat','tent','digital','bypass','independent','digit_flat']:
        u=rng.uniform(size=N);z=rng.uniform(-.10,.10,N)
        if mode=='photon':
            count=1+(rng.random(N)<.001)
            A,B=rng.random((2,N))<.0001
            for i in range(2):
                x=rng.random(N)
                A|=(x<.475)&(count>i)
                B|=(x>=.525)&(count>i)
        else:
            if mode=='tent':z=rng.triangular(-.1,0,.1,size=N)
            if mode=='digital':z=rng.integers(-50,51,N)/500
            if mode=='bypass':z*=0
            if mode=='independent':z=rng.uniform(-.5,.5,N)
            m=500 if mode in ('digital','digit_flat') else 1
            A=dist(m*u)<.475/2
            B=dist(m*(u+z)-.5)<.475/2
        cells=np.bincount(A.astype(int)+2*B,minlength=4)
        if mode=='photon':
            s=bounds(np.array([A.sum(),B.sum()]),cells[3],N)
        if mode in ['digital','bypass']:assert cells[3]==0
        target={'flat':.028125,'tent':.075**3/.03,'digital':0.,'bypass':0.,
                'independent':.475**2,'digit_flat':.475**2}
        if mode in target:assert abs(cells[3]/N-target[mode])<np.sqrt(np.log(12/.01)/(2*N))
        sims.append(dict(method=mode,N=N,neither=cells[0],Aonly=cells[1],Bonly=cells[2],both=cells[3],
                          observed=cells[3]/N,expected=target.get(mode,'see trials')))
    save(name+'-gates',sims)
    empty=lambda x:.999*(1-x)+.001*(1-x)**2
    a=1-.9999*empty(.475);c=2*a-1+.9999**2*empty(.95)
    for M in [500,1000,2000,5000,10000,N]:
        low=binom.ppf(.01/3,M,a-.001)
        high=binom.ppf(1-.01/3,M,c+.001)
        w=bounds(np.array([low,low]),high,M)
        trials.append(dict(N=M,kind='power',trueA=a,trueC=c,**w))
    trials.append(dict(N=N,kind='simulated',trueA=a,trueC=c,**s))
    save(name+'-trials',trials)
    fig,(l,r)=figure(name,'When phase is the only shared input',(10.6,4.15))
    z=np.linspace(0,.5,501)
    for eta,col in [(1.,orange),(.95,blue),(.75,green)]:
        l.plot(z,[floor(eta/2,eta/2,v) for v in z],color=col,label=f'{eta:.0%} efficient')
    l.set(title='Best double rate at a balanced split',xlabel='Uniform shift half-width (turns)',ylabel='Double probability')
    l.legend(fontsize=9)
    for i,(lab,color) in enumerate([('photon',gray),('flat',blue),('digital',orange),('digit_flat',green)]):
        v=next(x['observed'] for x in sims if x['method']==lab)
        r.barh(i,v,height=.57,color=color)
        r.text(v+.005,i,f'{v:.3%}',va='center',fontsize=9)
    r.set(yticks=range(4),yticklabels=['Photon benchmark','One arc, continuous','500 arcs, digital','500 arcs, continuous'],
          title='A grid of shifts can miss the response',xlabel='Double fraction in 50,000 gates',xlim=(0,.31))
    r.invert_yaxis()
    finish(fig,name)
if __name__=='__main__':run()
