"""A test of the action available for two nearby marks, per launch."""
import math
from functools import lru_cache
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import sici, roots_legendre
from join import save

PI=np.pi
EPS=1e-4
CAP=500.
COST=.5
GATE=4.
DEAD=.001
N=300_000
RNG=np.random.default_rng(270800)


def flux(t):
    return np.sinc(t)**2


def cumulative(t):
    # Antiderivative written to avoid subtracting nearly equal cosines.
    return .5+sici(2*PI*t)[0]/PI-t*flux(t)


def full_gap(d):
    a=2*PI*d
    if abs(a)<.1:
        return 8*(1/6-a*a/120+a**4/5040-a**6/362880+a**8/39916800)
    return 8*(a-np.sin(a))/a**3


def floor_integral(cap=CAP,eps=EPS,dead=DEAD):
    # Integrate a polynomial lower envelope, keeping a simple upper bound for
    # the quadratic correction. Use a separate high precision quadrature check.
    top=.5
    h=4*eps
    edge=np.clip(1/cap-h,dead,top)
    mass=cap*(edge-dead)+math.log((top+h)/(edge+h))
    tail=4/(3*PI**4*(GATE-top)**3)
    return COST*((4/3-tail)*mass-(4*PI**2/15)*top**2/2)


def margins(cap=CAP,eps=EPS,dead=DEAD,leak=.00001):
    maxscore=COST*cap
    null=(math.sqrt(2.01)+math.sqrt(cap*leak))**2+.001*maxscore
    alt=.999*.92**2*floor_integral(cap,eps,dead)-.001*maxscore
    return float(null),float(alt)


def kl(x,y):
    return x*math.log(x/y)+(1-x)*math.log((1-x)/(1-y))


def design():
    a,b=margins()
    m=COST*CAP
    assert 0<a<b<m
    crit=brentq(lambda t:N*kl(t/m,a/m)-math.log(100),a,m-.01)
    need=lambda t,p,prob:math.log(1/prob)/kl(t/m,p/m)
    cross=brentq(lambda t:need(t,a,.01)-need(t,b,.05),a+1e-4,b-1e-4)
    n=math.ceil(max(need(cross,a,.01),need(cross,b,.05)))
    print("upper, lower, n, cutoff",a,b,n,crit)
    save("gaps-design",[dict(store=1.5,cap=CAP,max_score=m,null=a,quantum=b,
                              n=N,critical=crit,sufficient=n,cut_at_sufficient=cross)])
    rows=[]
    for cap in (100.,200.,500.,1000.,2000.):
        for eps,dead,leak in [(EPS,DEAD,.00001),(.001,.01,.00001),(EPS,DEAD,.001)]:
            u,v=margins(cap,eps,dead,leak)
            rows.append(dict(cap=cap,time_error=eps,recovery=dead,outside=leak,
                             upper=u,lower=v,separation=v-u))
    save("gaps-sensitivity",rows)
    return crit


@lru_cache(None)
def nodes(m):
    return roots_legendre(m)


def integral(fun,l,r,m):
    z,w=nodes(m)
    return float(w@fun(.5*(r-l)*z+.5*(r+l)))*.5*(r-l)


def gated_gap(d,m):
    return 2*integral(lambda t:flux(t)*flux(t+d),-GATE,GATE-d,4*m)


def jitter_mean(d,m):
    w=2*EPS
    # Difference of independent uniform errors has a triangular density.
    edges=sorted(set([-w,0.,w,float(np.clip(1/CAP-d-w,-w,w))]))
    return sum(integral(lambda e:(w-abs(e))/w**2*COST*np.minimum(CAP,1/(d+w+e)),l,r,m)
               for l,r in zip(edges,edges[1:]))


def quadrature():
    rows=[]
    for d in (.001,.013,.17,.48,1.,2.,5.):
        # Compare Fourier answer with independent integration on a large domain.
        g=2*quad(lambda t:flux(t)*flux(t+d),-120,120,points=np.arange(-119,120),
                 epsabs=1e-11,limit=1000)[0]
        bound=4/(3*PI**4*(120-d)**3)
        assert abs(g-full_gap(d))<=bound+1e-11<1.e-8
        rows.append(dict(gap=d,full=full_gap(d),numerical=g,tail_bound=bound,
                         gate=gated_gap(d,32)))
    save('gaps-density',rows)
    # Exactly two excitations, independent efficiency, no dark counts.
    edges=[DEAD,1/CAP-4*EPS,1/CAP-2*EPS,1/CAP,.004,.01,.03,.1,.3,.5,1.,2.,4.,6.,8.]
    prev=0.
    rows=[]
    for m in (8,16,32,48):
        q=0.
        for l,r in zip(edges,edges[1:]):
            q+=integral(lambda ds:np.array([gated_gap(d,m)*jitter_mean(d,m) for d in ds]),l,r,m)
        diff=abs(q-prev)
        rows.append(dict(order=m,gated_pair_integral=q,ideal_source_score=q*.94**2,
                         change=diff if prev else 0.))
        prev=q
    assert diff<1.e-8 and q>floor_integral()
    print("gated, efficiency",q,q*.94**2)
    save('gaps-quad',rows)


def random_times(n):
    # Cauchy proposal with density 1/(1+pi^2 t^2). Mean acceptance 1/2.
    out=[]
    left=n
    while left:
        t=RNG.standard_cauchy(2*left+64)/PI
        chosen=t[2*RNG.random(len(t))<flux(t)+np.sin(PI*t)**2][:left]
        out.append(chosen)
        left-=len(chosen)
    return np.concatenate(out)


def inv_gate(u):
    # Monotone bisection for the independent inverse CDF implementation.
    lo=np.full(len(u),-GATE)
    hi=-lo
    for _ in range(42):
        mid=(lo+hi)*.5
        mask=cumulative(mid)<u
        lo=np.where(mask,mid,lo)
        hi=np.where(mask,hi,mid)
    y=(hi+lo)*.5
    assert np.max(np.abs(cumulative(y)-np.clip(u,cumulative(-GATE),cumulative(GATE))))<1e-10
    return np.where((u>=cumulative(-GATE))&(u<=cumulative(GATE)),y,np.inf)


def arrivals(n,model):
    x=np.full((len(n),3),np.inf)
    if model=='quantum':
        x[:]=random_times(x.size).reshape(x.shape)
        x[abs(x)>GATE]=np.inf
    elif model=='wheel':
        start=RNG.random(len(n))
        for j in range(3):
            mask=n>j
            x[mask,j]=inv_gate((j+1-start[mask])/n[mask])
    elif model=='large':
        for j in range(3):
            mask=n>j
            x[mask,j]=inv_gate(RNG.random(mask.sum()))
    else:
        raise ValueError(model)
    x[n[:,None]<=np.arange(3)]=np.inf
    return x


def electronic(x):
    x[RNG.random(x.shape)>=.94]=np.inf
    dark=RNG.poisson(.0002,len(x))
    d=RNG.uniform(-GATE,GATE,(len(x),max(dark.max(),1)))
    d[dark[:,None]<=np.arange(d.shape[1])]=np.inf
    x=np.sort(np.column_stack((x,d)),axis=1)
    last=np.full(len(x),-np.inf)
    count=np.zeros(len(x),int)
    marks=np.zeros((len(x),2))
    for time in x.T:
        good=np.isfinite(time)&(time>=last+DEAD)
        last[good]=time[good]
        for j in (0,1):
            take=good&(count==j)
            marks[take,j]=time[take]+RNG.uniform(-EPS,EPS,take.sum())
        count[good]+=1
    gap=np.where(count==2,marks[:,1]-marks[:,0],np.inf)
    assert (gap>=DEAD-2*EPS-1e-12).all()
    return count,gap


def rare_pulses():
    # Extra deterministic stress test. Large pulses with an exact in-band spectrum.
    rows=[]
    for d in (.1,.05,.02,.01,.005,.003,.002):
        share=integral(flux,-d/2,d/2,32)
        assert abs(share-(cumulative(d/2)-cumulative(-d/2)))<1e-12
        action=COST/share
        chance=2.01/action
        # Adverse clock errors decrease the reported separation by 2 EPS.
        score=COST*min(CAP,1/d)
        assert chance*score<=2.01+1e-12 and chance<=1
        rows.append(dict(gap=d,central_fraction=share,pulse_action=action,
                         probability=chance,mean_score=chance*score))
    save("gaps-rare",rows)


def simulate(crit):
    tests, detail, parts=[],[],[]
    edges=np.array([0.,.002,.005,.01,.02,.05,.1,.2,.5,1.,2.,4.,8.001])
    for model in ('quantum','wheel','large'):
        n=RNG.choice(4,size=N,p=[.0002,.0003,.999,.0005])
        count,gap=electronic(arrivals(n,model))
        z=COST*np.minimum(CAP,1/(gap+2*EPS))
        assert np.max(z)<=COST*CAP
        for k in range(4):
            for j in range(count.max()+1):
                h=(n==k)&(count==j)
                detail.append(dict(model=model,input=k,recorded=j,trials=h.sum(),
                                   sum_score=z[h].sum(),sum_squares=(z[h]**2).sum()))
        for l,r in zip(edges,edges[1:]):
            h=(l<=gap)&(gap<r)
            parts.append(dict(model=model,low=l,high=r,count=h.sum(),
                              contribution=z[h].sum()/N))
        for m in (3000,30000,N):
            s=z[:m]
            c=count[:m]
            tests.append(dict(model=model,launches=m,zero=(c==0).sum(),one=(c==1).sum(),
                              two=(c==2).sum(),more=(c>2).sum(),mean=s.mean(),
                              se=s.std(ddof=1)/math.sqrt(m),reject=int(s.mean()>crit) if m==N else ''))
        print(tests[-1])
    save('gaps-test',tests)
    save('gaps-counts',detail)
    save('gaps-parts',parts)


if __name__=='__main__':
    quadrature()
    rare_pulses()
    simulate(design())
