"""True optical delays. Compare zero phase with an extra phase choice."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.special import comb
pi=np.pi
j=np.arange(11)
weights=comb(10,j)/512
mix=np.array([weights*(j%2==s) for s in (0,1)])
car=j+1
def first(d):
    return (1+np.sinc(d/(4*pi))*(mix@np.cos(car*d)))/2
def solve(d):
    z=np.exp(1j*d)
    a=z*((1+z)/2)**10
    b=z*((1-z)/2)**10
    return (1+np.sinc(d/(4*pi))*np.array([(a+b).real,(a-b).real]))/2
def timecalc(d,L,step):
    # Direct product mixtures evaluated in time, no conditioning.
    t=np.arange(-L,L,step)+step/2
    y=np.sinc(t/(4*pi))/np.sqrt(4*pi)
    x=np.sinc((t-d)/(4*pi))/np.sqrt(4*pi)
    arr=np.zeros((2,2,len(t)))
    for k,c in enumerate(car):
        for a,s in enumerate([1,-1]):
            arr[k%2,a]+=weights[k]*abs(y+s*np.exp(-1j*c*d)*x)**2/4
    return dict(d=d,L=L,step=step,rate0=arr[0,0].sum()*step,rate1=arr[1,0].sum()*step,
                TV=abs(arr[0]-arr[1]).sum()*step/2,missing=1-arr[0].sum()*step,
                error=abs(arr[:,0].sum(axis=-1)*step-first(d)).max())

def periodic(d):
    def bump(x):
        y=(x+pi)%(2*pi)-pi
        return np.where(abs(y)<pi/6,np.cos(3*y)**8,0.)
    return bump(d-pi)-(bump(d-pi/2)+bump(d+pi/2))/2
def synthesis(K,N=8192):
    a=np.fft.rfft(periodic(2*pi*np.arange(N)/N)).real[1:K+1]*2/N
    p=np.maximum(a,0)
    q=np.maximum(-a,0)
    x=np.linspace(0,pi/3,501)
    d=(p/p.sum()-q/q.sum())@np.exp(1j*np.arange(1,K+1)[:,None]*x)
    return dict(K=K,points=N,positive=p.sum(),negative=q.sum(),real=abs(d.real).max(),
                imag=abs(d.imag).max(),positive_mean_carrier=p@np.arange(1,K+1)/p.sum())

def recover(carriers):
    # Arbitrary entangled finite spectrum. Use no factorization.
    rng=np.random.default_rng(6316)
    N=21
    t=np.arange(N)*2*pi/N
    Y=rng.normal(size=(len(carriers),)*2)+1j*rng.normal(size=(len(carriers),)*2)
    Y/=np.linalg.norm(Y)
    V=np.exp(1j*t[:,None]*np.array(carriers))
    y=V@Y@V.T
    def field(d,e):return np.roll(y,(d,e),axis=(0,1))
    m=np.exp(-1j*(t[:,None]-t)) # q=(1,-1)
    real=np.zeros((N,N),complex)
    desired=real.copy()
    for d,e in np.ndindex(real.shape):
        u,v,w=field(d,0),field(0,e),field(d,e)
        for s,r in ((1,1),(1,-1),(-1,1),(-1,-1)):
            real[d,e]+=s*r*(m*abs(y+s*u+r*v+s*r*w)**2).mean()/16
        desired[d,e]=(m*y*w.conj()).mean()
    f=np.fft.fft2(real)
    crop=np.zeros_like(f)
    crop[1:11,1:11]=4*f[1:11,1:11]
    return abs(np.fft.ifft2(crop)-desired).max()
good=recover([1,3,4,5])
bad=recover([-2,-1,1,2])
assert good<1.e-8 and bad>.01
curve=[]
for d in np.linspace(0,pi,601):
    a,b=first(d)
    v=abs(np.sin(d/2))**10
    assert np.max(abs(solve(d)-first(d)))<1.e-8 and abs(a-b)<=v+1.e-12
    curve.append(dict(delay=d,even=a,odd=b,port_gap=abs(a-b),full_bound=v))
save('quadrature-data',curve)
series=[synthesis(k,n) for n in (2048,8192) for k in (6,12,24,48,96,192)]
assert series[-1]['real']<1.e-8
save('quadrature-series',series)
times=[timecalc(d,L,h) for d in (pi/3,pi) for L,h in
       [(32,.5),(128,.5),(512,.5),(2048,.5),(4096,.5),(4096,.25),(4096,.125)]]
for r in times:
    if r['L']==4096:
        assert max(r['missing'],r['error'])<1.e-3
        assert r['TV']<=abs(np.sin(r['d']/2))**10+1.e-8
save('quadrature-steps',times)
save('quadrature-recovery',[dict(positive=good,two_sided=bad)])
fig,(A,B)=figure('quadrature','A finite delay can make different light look identical',size=(10.1,3.8))
for ax in [A,B]:
    ax.axvspan(0,1/3,alpha=.10,color=green)
    ax.set(xlabel='Delay / π',xlim=(0,1.01))
x=np.linspace(0,1,601)
A.plot(x,[r['even'] for r in curve],color=blue,label='Even index')
A.plot(x,[r['odd'] for r in curve],ls='--',color=orange,label='Odd index')
A.set(ylabel='First-port probability')
A.legend(fontsize=8)
B.plot(x,periodic(x*pi),color=blue,label='Real signal difference, scaled')
B.set(ylabel='Difference of carrier cosines',ylim=(-.65,1.15))
A.set_title('Eleven narrow bands',fontsize=10)
B.set_title('Unlimited series, exact equality in shaded range',fontsize=10)
finish(fig,'quadrature')
print(curve[200],curve[-1],good,bad,series[-1])
