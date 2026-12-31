"""64W. Two finite bands. Propagate each energy channel in time by a direct FFT."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.integrate import quad

rng=np.random.default_rng(64023)
pi=np.pi


def pair(s):
    return 10*quad(lambda w:np.exp(-np.log1p(1/w)**2/(8*s*s)),1,1.1,
                   epsabs=1.e-14)[0]


def propagate(s,n,ne,phases=8,delay=0.):
    # Remove one common carrier. The beat lives at frequency grid index 10n.
    bins=np.r_[np.arange(n),10*n+np.arange(n)]
    omega=1+(bins+.5)/float(10*n)
    center=np.log(omega)
    dy=(center.max()-center.min()+18*s)/ne
    length=phases*10*n
    hist=np.zeros(phases)
    for start in range(0,ne,16):
        y=center.min()-9*s+dy*(np.arange(start,min(ne,start+16))+.5)
        gain=np.exp(-.25*((y[:,None]-center)/s)**2)*np.sqrt(dy/(s*np.sqrt(2*pi)))
        u=np.zeros((len(y),length),complex)
        u[:,bins]=gain*np.exp(1j*omega*delay)/np.sqrt(2*n)
        energy=np.sum(abs(np.fft.fft(u,norm='ortho'))**2,axis=0)
        hist+=energy.reshape(-1,phases).sum(axis=0)
    z=hist@np.exp(2j*pi*np.arange(phases)/phases)
    return 2*z,hist


grid,checks,trials=[],[],[]
for s in [.05,.1,.2,.4,.8]:
    target=pair(s)
    for n,ne in [(4,256),(16,256),(64,256),(256,256),(256,16),(256,32),(256,64)]:
        z,p=propagate(s,n,ne)
        checks.append(dict(width=s,spectral=n,energy=ne,mass=p.sum(),
                           visibility=z.real,error=abs(z-target)))
        if (n,ne)==(256,256):
            assert abs(z-target)<1.e-6 and abs(p.sum()-1)<1.e-12
    shifted,_=propagate(s,128,256,delay=2.7)
    assert abs(shifted-target*np.exp(2.7j))<1.e-6
    grid.append(dict(width=s,lower_edge=np.exp(-np.log(2)**2/(8*s*s)),
                     finite_band=target,upper_edge=np.exp(-np.log(2.1/1.1)**2/(8*s*s)),
                     shifted_real=shifted.real,shifted_imag=shifted.imag))
    if s==.2:
        z,h=propagate(s,128,256,phases=64)
        theta=np.arange(len(h))*2*pi/len(h)
        for name,f in [('filter',h/h.sum()),('independent',(1+np.cos(theta))/len(h))]:
            sample=2*np.cos(rng.choice(theta,100000,p=f))
            trials.append(dict(rule=name,score=sample.mean(),se=sample.std(ddof=1)/np.sqrt(len(sample)),
                               limit=target,threshold=target+.08,reject=int(sample.mean()>target+.08)))
assert [t['reject'] for t in trials]==[0,1]
save('paymentclock-data',grid)
save('paymentclock-check',checks)
save('paymentclock-trials',trials)

# Two discrete J values. Even arbitrarily near an exceptional frequency
# pair the energy values are distinct when the report is exact.
def affinity(p1,p2):
    return sum(np.sqrt(x*p2.get(k,0)) for k,x in p1.items())


out=[]
for law in [{1:1},{1:.5,2:.5},{0:1},{0:.25,1:.75}]:
    for ticks in [100,101,110]:
        a={j*ticks:v for j,v in law.items()}
        b={j*(ticks+100):v for j,v in law.items()}
        out.append(dict(zero=law.get(0,0),one=law.get(1,0),two=law.get(2,0),
                        lower=ticks/100,overlap=affinity(a,b)))
save('paymentclock-atoms',out)
fig,(a,b)=figure('paymentclock','How much timing survives an energy reading?')
x=np.linspace(-.8,1.5,601)
for j,v,color in [(1,1.05,blue),(2,2.05,orange)]:
    p=np.exp(-.5*((x-np.log(v))/.2)**2)/(.2*np.sqrt(2*pi))
    a.plot(x,p,lw=2,label=f'Frequency {v}',color=color)
    if j==1:
        first=p
a.fill_between(x,np.sqrt(p*first),color=green,alpha=.25,label='Geometric mean')
a.set(xlabel="Log energy in reference units",ylabel="Probability density")
a.legend(fontsize=8)
s=np.linspace(.01,1.,151)
b.plot(s,[pair(t) for t in s],lw=2,color=blue,label="Joint filter")
b.scatter([row['width'] for row in checks if row['energy']==256 and row['spectral']==256],
          [row['visibility'] for row in checks if row['energy']==256 and row['spectral']==256],
          color=green,label='Fourier propagation',zorder=5)
b.axhline(1,color=orange,ls='--',label="Independent draws")
b.set(xlabel="Standard deviation of log action",ylabel="Beat contrast",ylim=(-.04,1.08))
b.legend(fontsize=8,loc='lower right')
finish(fig,'paymentclock')
