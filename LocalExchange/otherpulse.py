"""65N. A second growing pulse and a narrow hidden phase change."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.integrate import quad_vec
rng=np.random.default_rng(65014)
pi=np.pi
c=np.log(4)/(2*pi)


def column(z):
    return np.sqrt([.8,.2])*np.exp(1j*np.array([1,-1])*c*np.log(complex(z)))


def allpass(z,d):
    return (z-1-1j*d)/(z-1+1j*d)


def power(u):
    return np.vdot(u,u).real


def ceiling(l,h):
    return np.sqrt(l*h)+np.sqrt((1-l)*(1-h))


def predict(l,h,measured):
    radius=np.sqrt(max(0.,ceiling(l,h)-measured)/8)
    return max(0,np.sqrt(measured)-radius)**2,min(1.,(np.sqrt(measured)+radius)**2)


def safe(l,h,c1,e=.013):
    if abs(l-h)<=2*e:
        b=1.
    else:
        b=ceiling(min(l,h)+e,max(l,h)-e)
    a=max(0,c1-e)
    return max(0.,np.sqrt(a)-np.sqrt(max(b-a,0)/8))**2


def split(n,d,y):
    theta=(np.arange(n)+.5)*2*pi/n-pi
    w=y*np.tan(theta/2)
    h=np.sqrt([.8,.2])[:,None]*np.exp(1j*np.array([1,-1])[:,None]*c*np.log(w.astype(complex)))
    a=np.fft.fft(h*allpass(w,d),axis=1)/n
    s=(abs(a)**2).sum(axis=0)
    return s[0]+s[n//2+1:].sum()+.5*s[n//2]


steps=[]
trials=[]
rows=[]
for d in [0.,.001,.01,.05,.25,1.]:
    first=power(column(1j)*allpass(1j,d))
    held=power(column(2j)*allpass(2j,d))
    lo,hi=predict(.2,.8,first)
    assert lo-1.e-12<=held<=hi+1.e-12
    for n in [256,2048,16384,131072]:
        a,b=split(n,d,1.),split(n,d,2.)
        steps.append(dict(width=d,modes=n,calibration=a,held=b,
                          error_calibration=abs(a-first),error_held=abs(b-held)))
    assert max(abs(a-first),abs(b-held))<.003
    z=1+1j*d if d else 1+.001j
    rows.append(dict(width=d,calibration=first,prediction_low=lo,held=held,prediction_high=hi,
                     narrow_reference=power(column(z)),narrow_device=power(column(z)*allpass(z,d))))
    for swap in ([False,True] if d==0 else [False]):
        # Substitute a transfer having a zero at 2i on the held-out family alone.
        prob=[.2,.8,first,0. if swap else held]
        l,h,a,b=rng.binomial(100000,prob)/100000
        low=safe(l,h,a)
        trials.append(dict(width=d,swap=int(swap),negative=l,positive=h,first=a,held=b,
                           lower=low,reject=int(b+.013<low)))
        assert (b+.013<low)==swap
save('otherpulse-data',rows)
save('otherpulse-mesh',steps)
save('otherpulse-trials',trials)

# Rational inner columns from cascaded unitary mixers and all-pass paths.
# Some small rotations give near-extremal cases with nonconstant group rates.
random=[]
for run in range(128):
    mix=[]
    for k in range(3):
        u=np.linalg.qr(rng.normal(size=(4,4))+1j*rng.normal(size=(4,4)))[0]
        centers=rng.uniform(-2.,2.,4)
        widths=rng.uniform(.2,2.,4)
        if run%2==0:
            widths[1:]=0.
        mix.append((u,centers,widths))
    def col(z):
        out=np.array([1.,0.,0.,0.],complex)
        for u,x,y in mix:
            out=(u@out)*(z-x-1j*y)/(z-x+1j*y)
        return out
    def prob(theta):
        f=col(np.tan(theta/2))
        return np.array([power(f[:2]),power(f[2:])])/pi
    l,el=quad_vec(prob,-pi,0.,epsabs=1.e-10,epsrel=1.e-10)
    h,eh=quad_vec(prob,0.,pi,epsabs=1.e-10,epsrel=1.e-10)
    assert abs(l.sum()-1)+abs(h.sum()-1)<1.e-9
    a=power(col(1j))
    b=power(col(2j))
    lo,hi=predict(l[0],h[0],a)
    assert a<=ceiling(l[0],h[0])+1.e-9 and lo-1.e-9<=b<=hi+1.e-9
    random.append(dict(case=run,negative=l[0],positive=h[0],first=a,held=b,low=lo,high=hi,
                       error_estimate=el+eh))
save('otherpulse-random',random)

fig,(a,b)=figure('otherpulse','One fast reading predicts a second pulse, with a bandwidth limit')
x=np.linspace(.60,.80,300)
low,high=np.array([predict(.2,.8,s) for s in x]).T
a.fill_between(x,low,high,color=blue,alpha=.17,label='Guaranteed interval')
a.plot(x,low,color=blue)
a.plot(x,high,color=blue)
a.scatter([r['calibration'] for r in rows[:4]],[r['held'] for r in rows[:4]],color=green,s=26,label='Causal examples')
a.set(xlabel='Early fraction for the first probe',ylabel='Early fraction at twice the growth rate',xlim=(.60,.805))
a.legend(fontsize=8)
d=np.geomspace(.0001,.1,100)
b.semilogx(d,[power(column(1j)*allpass(1j,u)) for u in d],color=blue,label='First probe')
b.semilogx(d,[power(column(1+1j*u)) for u in d],color=green,label='Narrow, reference')
b.semilogx(d,np.zeros_like(d),color=orange,label='Narrow, hidden zero')
b.set(xlabel='Width of the narrow probe and hidden zero',ylabel='Fraction out by cutoff',ylim=(-.05,1.05))
b.legend(fontsize=8,loc='center right')
finish(fig,'otherpulse')
