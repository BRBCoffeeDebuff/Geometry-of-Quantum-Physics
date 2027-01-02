"""Energy of a smeared Maxwell vacuum with common scale fluctuations."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.special import roots_legendre,roots_hermitenorm
from scipy.integrate import quad
from scipy.stats import binom

name="vacuumzero"
def split(e,n,negative=False):
    u,w=roots_legendre(n)
    u=(1+u)/2
    v=1-u
    gap=(u-v)**2 if negative else 1.
    return 3*np.dot(w/2,(u*v)**3/(gap+e**2*(u*u+v*v))**4)

def cartesian(e,n):
    x,w=roots_legendre(n)
    x=5*(x+1)
    r=5*w*x**3*np.exp(-(e*x)**2)
    return r@np.exp(-(x[None,:]+x[:,None])**2)@r

def adaptive_difference(e):
    # Separate check after a change of variable near the narrow central peak.
    def f(y):
        t=e*y
        return 3*((1-t*t)/4)**3/(t*t+e*e*(1+t*t)/2)**4*e
    return quad(f,0,1/e,epsabs=1e-12,epsrel=1e-12)[0]

rows=[]
for e in [2.,1.,.5,.25,.125,.0625,0.]:
    for n in [8,96]:
        v=split(e,n)
        b=cartesian(e,n)
        if n==96:
            assert abs(b-v)<1e-9
            if e==0:
                assert abs(b-3/140)<1e-10
        rows.append(dict(eps=e,n=n,split=v,separate=b,error=abs(v-b)))
save(name+'-integrals',rows)
rows=[]
base=1/(560*np.pi**4)
for e in [2.,1.,.5,.25,.125,.0625]:
    mean=1/(4*np.pi**2*e**4)
    variance=cartesian(e,96)/(12*np.pi**4)
    assert 0<variance<=base
    d=adaptive_difference(e)
    assert abs(split(e,768,True)/d-1)<1e-9
    classical=(variance+d/(12*np.pi**4))/2
    rows.append(dict(eps=e,mean=mean,fixed=variance,limit=base,
                     common_zero=1.04*variance+.04*mean**2,sector_zero=1.04*variance,
                     normalized_fixed=variance/mean**2,normalized_bound=e**8/35,
                     classical_fixed=classical))
save(name+'-data',rows)

mode=[]
for n in [5,12]:
    a=np.diag(np.sqrt(np.arange(1,n)),1)
    num=a.T@a
    unit=np.eye(n)
    for freq in [1.,2.35]:
        for v in [.8,1.2]:
            q=np.sqrt(v)*(a+a.T)
            p=1j*np.sqrt(v)*(a.T-a)
            energy=freq*((q@q+p@p)/4-v*unit/2)
            error=np.linalg.norm((energy-v*freq*num)[:n-1,:n-1])
            assert error<1e-10
            t,w=roots_hermitenorm(120)
            avg=np.zeros((n,n),complex)
            for s,weight in zip(t,w):
                field=np.sqrt(v)*(a*np.exp(-1j*freq*s)+a.T*np.exp(1j*freq*s))
                avg+=weight*(field@field)/np.sqrt(2*np.pi)
            raw=np.linalg.norm((avg-unit)[:,0])**2
            centered=np.linalg.norm((avg-v*unit)[:,0])**2
            assert abs(raw-centered-(v-1)**2)<1e-10
            assert abs(centered-2*v*v*np.exp(-4*freq**2))<1e-10
            mode.append(dict(n=n,freq=freq,v=v,common_error2=raw,sector_error2=centered,
                             energy_error=error,edge_error=abs(energy[-1,-1]-v*freq*(n-1))))
save(name+'-modes',mode)

tests=[]
for label,v in [('fixed',1.),('mixed',1.2)]:
    # For either sector the wrong classification requires fluctuation >= .09.
    error=v*v*.5**8/(35*.09**2)+.01
    bound=np.exp(-2*20*(.5-error)**2)
    p=error if label=='fixed' else 1-error
    exact=binom.sf(10,20,p) if label=='fixed' else binom.cdf(10,20,p)
    assert exact<bound<.001
    tests.append(dict(case=label,p_extreme=p,binomial_bound=exact,hoeffding_bound=bound))
save(name+'-trials',tests)

fig,(a,b)=figure(name,'What changes when the vacuum baseline follows the scale?',(11,4.3))
xs=1/np.array([r['eps'] for r in rows])
for key,lab,color in [('common_zero','one scalar zero',orange),('sector_zero','zero follows the scale',blue),
                      ('classical_fixed','classical, fixed scale',gray)]:
    a.loglog(xs,[r[key] for r in rows],'o-',label=lab,color=color)
a.axhline(base,color=green,ls=':')
a.set(xlabel='Time width divided by spatial width',ylabel='Energy density variance',title='Same two-point normalization')
a.legend(fontsize=8)
fixed=np.array([r['normalized_fixed'] for r in rows])
b.loglog(xs,fixed,'o-',color=blue,label='fixed scale')
b.loglog(xs,.04+1.04*fixed,'o-',color=orange,label='shared scale 0.8 or 1.2')
b.axhline(.04,color=gray,ls=':',label='variance of the hidden scale')
b.set(xlabel='Time width divided by spatial width',ylabel='Variance divided by squared mean',title='Before subtracting a scalar baseline')
b.legend(fontsize=8)
finish(fig,name)
