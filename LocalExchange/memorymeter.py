"""Observe a single calibrated fraction with a retained prior setting."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.special import roots_legendre
from scipy.stats import binom
from math import comb
pi=np.pi
name='memorymeter'
c=.042
def effective(w):
    if w>=pi/4:return 0.
    return c*(1-np.sin(2*w))/(1+np.sin(2*w))
def factor(x,d):
    return (1-2*x/(1-d))**2
def response(s,sign,angle):
    t0=np.clip(pi/4+sign*.14+6*s*pi/2,0,pi/2)
    t=np.clip(t0+angle,0,pi/2)
    return np.sin(t)**2
def avg(sign,ang,n):
    t,u=roots_legendre(n)
    kk=3*pi
    knots=[-pi/4,pi/4]
    for shift in [0,ang]:
        for end in [0,pi/2]:
            knots.append(np.clip((end-shift-pi/4-sign*.14)/kk,-pi/4,pi/4))
    knots=sorted(set(knots))
    m=v=0.
    for a,b in zip(knots,knots[1:]):
        s=(a+b)/2+t*(b-a)/2
        w=u*(b-a)/2*np.cos(2*s)
        q=response(s,sign,ang)
        m+=w@q;v+=w@(q*(1-q))
    return m,v
def run():
    rng=np.random.default_rng(85026)
    rows=[];trials=[]
    n=128;N=2048
    p=.3492802419711
    for w in [0.,.05,.10,.25,.5,pi/4]:
        d=effective(w)
        k=int(np.ceil(np.log(100)/(4*np.arctanh(d)))) if d else -1
        prob=sum(comb(n,i)*p**i*(1-p)**(n-i) for i in range(max(0,k),n-k+1)) if 0<k<=n//2 else 0.
        check=binom.cdf(n-k,n,p)-binom.cdf(k-1,n,p) if 0<k<=n//2 else 0.
        assert abs(prob-check)<1.e-12
        rows.append(dict(w=w,c=d,min_each=k,exact_by_128=prob,cdf=check))
        for sign in [-1,1]:
            highest=0.;mm=[]
            for h in [-w,w]:
                m,v=avg(sign,h,32)
                assert np.max(abs(np.array(avg(sign,h,16))-[m,v]))<1.e-10
                fixed=m if sign==-1 else 1-m
                assert v>=c*min(m,1-m)-1.e-10
                assert v>=d*fixed-1.e-10
                highest=max(highest,1+4*(d*fixed-v)/(1-d)**2)
                mm.append(m)
            # Feedback from the last measured fraction, independent fresh ray.
            z=np.ones(N);score=np.zeros((2,N));hit=np.zeros(N,bool)
            for step in range(n):
                s=.5*np.arcsin(2*rng.random(N)-1)
                z=response(s,sign,np.where(z>=.5,-w,w))
                with np.errstate(divide='ignore'):
                    score+=np.log(factor(np.array([z,1-z]),d))
                hit|=score.min(0)>=np.log(100)
            trials.append(dict(w=w,side=sign,mean_low=mm[0],mean_high=mm[1],max_factor_mean=highest,
                         rejected=hit.mean(),run_count=N))
    # Alternating constant rays can produce any endpoint order at the critical width.
    a=np.arange(n)%2
    assert np.allclose(np.sin(pi/4+(2*a-1)*pi/4)**2,a)
    assert min(np.prod(factor(q,c)) for q in (a,1-a))>100
    assert min(np.prod(factor(q,0)) for q in (a,1-a))==1
    save(name+'-data',rows);save(name+'-trials',trials)
    fig,(a,b)=figure(name,'Drift weakens a one-meter rejection test',(10.65,3.75))
    x=np.linspace(0,pi/4,401)
    y=np.array([effective(w) for w in x])
    a.plot(x*180/pi,y,color=blue)
    a.set(xlabel='Largest allowed drift from reference (degrees)',ylabel='Usable coefficient',title='What remains of the sensitivity bound',ylim=(0,.046))
    for sign,col in [(-1,blue),(1,orange)]:
        d=[r for r in trials if r['side']==sign]
        x=np.array([r['w'] for r in d])*180/pi
        b.fill_between(x,[r['mean_low'] for r in d],[r['mean_high'] for r in d],alpha=.21,color=col)
        b.plot(x,[r['mean_high'] if sign<0 else r['mean_low'] for r in d],'o-',color=col,label='Reference below half' if sign<0 else 'Reference above half')
    b.axhline(.5,ls=':',color=gray)
    b.set(xlabel='Largest allowed drift from reference (degrees)',ylabel='Conditional mean fraction',title='The previous reading changes the next mean')
    b.legend(loc='upper left',fontsize=8)
    finish(fig,name)
if __name__=='__main__':run()
