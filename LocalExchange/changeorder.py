"""Commuting a path mixer past two identical devices. Classical fields and quantum moments."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.stats import gamma,binom
from scipy.special import gammaln

name='changeorder'
rng=np.random.default_rng(77004)
pi=np.pi
d=2
h=np.array([[1,1],[1,-1]])/np.sqrt(2)
def power(x):
    return (abs(x)**2).sum(axis=-1)
def full(x):
    return power(x).sum(-1)
def mix(x):
    return h@x
def field(n,tilted=False):
    x=(rng.normal(size=(n,2,d))+1j*rng.normal(size=(n,2,d)))/np.sqrt(2)
    if tilted:
        C=rng.gamma(2*d+1,size=n)
        x*=np.sqrt(C/full(x))[:,None,None]
    return x
def device(x,model,k=.5):
    if model=='unitary':
        return (x@h)*np.array([1,1j])
    if model=='conjugate':
        return x.conj()
    if model=='collapse':
        y=np.zeros_like(x)
        y[...,0]=np.sqrt(power(x))*np.exp(1j*np.angle(x[...,0]))
        return y
    if model=='coupled':
        r=k*power(x)
        c=2*k*(x[...,0].conj()*x[...,1]).real
        return (np.cos(r)[...,None]*x-1j*np.sin(r)[...,None]*x[...,::-1])*np.exp(-1j*c)[...,None]
    if model=='periodic':
        s=np.log2(np.maximum(1e-30,power(x)))
        return x*np.exp(1j*np.sin(2*pi*s))[...,None]
    if model=='rare':
        return x*np.exp(1j*pi*(power(x)>12))[...,None]
    assert model=='one mode'
    y=x.copy()
    y[...,0]*=np.exp(-1j*k*abs(x[...,0])**2)
    return y
def compare(x,tag,k=.5):
    first=device(mix(x),tag,k)
    last=mix(device(x,tag,k))
    assert np.max(abs(full(first)-full(last)))<1e-9
    return full(first-last)/4
def estimate(x,tag):
    y=device(x,tag)
    T=y.T@x.conj()@np.linalg.inv(x.T@x.conj())
    L,s,R=np.linalg.svd(T)
    return T,L@R,max(s)
def residual(x,y,M):
    return np.mean(power(y-x@M.T))/d
# Counterexample with a blank input. Also a linear phase drift across order branches.
x=field(2**18)
xt=field(2**18,True)
train=field(2**18)[:,0]
C=full(xt)
blank=x[:8192].copy()
blank[:,1]=0
rows=[]
for tag in ['unitary','one mode','coupled','periodic','rare','collapse','conjugate']:
    T,U,smax=estimate(train,tag)
    dark=compare(x,tag)
    tilted=compare(xt,tag)/C
    empty=np.mean(compare(blank,tag)/full(blank))
    y=device(x[:,0],tag)
    for n in [4096,32768,len(x)]:
        R=residual(x[:n,0],y[:n],T)
        B=residual(x[:n,0],y[:n],U)
        D=2*np.mean(dark[:n])/d
        mu=tilted[:n].mean()
        rows.append(dict(case=tag,n=n,R=R,B=B,D=D,dark=mu,stderr=tilted[:n].std()/np.sqrt(n),
                         max_singular=smax,blank=empty))
    assert abs(D/4-mu)<.01
    if tag in ('unitary','one mode','coupled','periodic','rare'):
        assert R-.01<=D<=2*R+.01 and R-.01<=B<=2*R+.01
    if tag=='collapse':
        assert smax>1.25 and B>2*D+.1
    if tag=='conjugate':
        assert D<1e-12 and B>1.9
    if tag=='periodic':
        assert empty<1e-12 and D>.1
    if tag=='one mode':
        assert abs(B-.2)<.01 and abs(R-.18)<.01
save(name+'-data',rows)

# Kerr comparison. Compute the mean quantum dark fraction from full conditional
# output energies and cross coherence. Evaluate one-field averages independently in Fock space.
def quantum_mean(v,k):
    z=v.copy()
    z[...,0]*=np.exp(abs(v[...,0])**2*np.expm1(-1j*k))
    return z
def quant_fraction(v,k):
    a=quantum_mean(mix(v),k)
    b=mix(quantum_mean(v,k))
    cross=(a.conj()*b).sum(axis=(1,2)).real
    return .5-cross/(2*full(v))
def fock(z,k,m):
    j=np.arange(m)
    f=np.exp(-.5*abs(z)**2+j*np.log(z)-.5*gammaln(j+1)-.5j*k*j*(j-1))
    return np.sum(np.sqrt(j[1:])*f[1:]*f[:-1].conj())
checks=[]
for m in [16,32,64,96]:
    delta=max(abs(fock(z,.5,m)-quantum_mean(np.array([z,0j]),.5)[0])
              for z in [.03+.2j,1+.5j,2.-2j,3.+1j])
    checks.append(dict(levels=m,max_error=delta))
assert delta<1e-10
save(name+'-checks',checks)
def wave(k):
    return (1-(1+k*k/2)**-2)/(2*d)
def quant(k):
    return (1-(1+3*(1-np.cos(k)))**-2)/(2*d)
cases=[]
for k in [0,.1,.25,.5,1.,2.,pi,2*pi]:
    c=compare(xt,'one mode',k)/C
    q=quant_fraction(xt,k)
    assert abs(np.mean(q)-quant(k))<.01 and abs(np.mean(c)-wave(k))<.01
    assert np.min(q)>-1e-10 and np.max(q)<=1+1e-10
    cases.append(dict(k=k,wave=wave(k),wave_MC=np.mean(c),quantum=quant(k),
                 quantum_MC=np.mean(q),one_photon=0))
save(name+'-kerr',cases)
shots=2000
bias=.002
first=int(binom.isf(.001,shots,bias))+1
assert binom.sf(first-1,shots,bias)<=.001<binom.sf(first-2,shots,bias)
trials=[]
for tag,p in [('unitary',bias),('one mode',wave(.5)-bias)]:
    batches=rng.binomial(shots,p,size=100000)
    trials.append(dict(case=tag,worst_p=p,shots=shots,minimum=first,
        exact_pass=binom.sf(first-1,shots,p),exact_miss=binom.cdf(first-1,shots,p),
        simulation=np.mean(batches>=first),
        range_miss=gamma.cdf(.2,2*d+1)+gamma.sf(16,2*d+1)))
assert trials[1]['exact_pass']>.95
save(name+'-trials',trials)
fig,(a,b)=figure(name,'Mix the waves before or after the device?',(11,4.35))
chosen=[r for r in rows if r['n']==len(x) and r['case'] in ['unitary','one mode','coupled','periodic']]
y=np.arange(len(chosen))
a.barh(y+.18,[100*r['blank'] for r in chosen],height=.32,color=orange,label='One blank input')
a.barh(y-.18,[100*r['dark'] for r in chosen],height=.32,color=blue,label='Two random inputs')
a.set_yticks(y,['Linear','One Kerr mode','Coupled','Repeating phase'])
a.set(xlabel='Mean difference fraction (%)',title='A blank can hide the phase',ylim=(-.65,4.4))
a.legend(fontsize=8,ncol=2,loc='upper center')
t=np.linspace(0,2*pi,401)
b.plot(t,100*quant(t),color=green,label='Quantized Kerr, coherent pulses')
b.plot(t,100*wave(t),color=blue,label='Classical phase')
b.axhline(0,color=orange,ls='--',label='One excitation')
b.scatter(.5,100*wave(.5),color=blue,zorder=3)
b.scatter(.5,100*quant(.5),color=green,zorder=3)
b.set(xlabel='Interaction coefficient (calibrated units)',ylabel='Mean difference fraction (%)',
      title='Same amplitudes, different laws',ylim=(-2,37))
b.legend(fontsize=8,loc='upper center')
finish(fig,name)
