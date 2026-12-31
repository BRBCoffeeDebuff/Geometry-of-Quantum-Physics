"""66M. Stationary photon-lattice equations with a charged crossing."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.special import roots_legendre
rng=np.random.default_rng(66013)
J=.25
gap=2.25


def junction(x,g,shift):
    k=np.arccos(1-2*x)
    v=2*J*np.sin(k)
    h=x-.611-shift
    w=x-.811-shift
    if g==0:
        return np.ones(len(x),complex),k,v
    # Unknown site-zero transmission and two separate side amplitudes.
    M=np.zeros((len(x),3,3),complex)
    M[:,0,0]=1j*v
    M[:,0,1:]=-g
    M[:,1:,0]=-g
    M[:,1,1]=h
    M[:,2,2]=w
    rhs=np.zeros((len(x),3,1),complex)
    rhs[:,0,0]=1j*v
    states=np.linalg.solve(M,rhs)[:,:,0]
    t=states[:,0]
    check=1j*v*h*w/(1j*v*h*w-g*g*(h+w))
    assert abs(t-check).max()<1.e-8
    assert abs(abs(t-1)**2+abs(t)**2-1).max()<1.e-8
    return t,k,v


def run(n,a=.00005,g=.025,shift=0.,mesh=False,fft=False):
    if mesh:
        z=(2*np.arange(n)+1)/n-1
        weight=np.full(n,2/n)
    else:
        z,weight=roots_legendre(n)
    x=np.concatenate([.011+j/5+a*z for j in range(5)])
    mass=np.tile(np.cos(np.pi*z/2)**2*weight/5,5)
    phase=np.exp(2j*np.pi*(x-.20))
    assert abs(sum(mass)-1)<1.e-10 and max(abs(mass@(phase**j)) for j in range(1,5))<1.e-10
    t,k,v=junction(x,g,shift)
    score=[]
    for sign in [0,1,-1]:
        f=np.sqrt(mass)*(1+sign*phase)/np.sqrt(1+abs(sign))
        hits=abs(t*f)**2
        e0=abs((t-1)*f)**2@(x+gap)
        mark=hits.sum()
        remaining=hits@x
        assert abs(abs(f)**2@(x+gap)-e0-mark*gap-remaining)<1.e-9
        score.append(mark)
        if sign==0:
            cost=remaining
            energy=e0
    diff='NA'
    if fft:
        # Common energy grid, one full time period. The common carrier phase
        # cancels in the current. The neighboring sites are kept separate.
        dx=2*a/n
        stride=int(round(.2/dx))
        assert abs(stride*dx-.2)<1.e-12 and mesh
        N=4*stride+n
        ix=np.concatenate([j*stride+np.arange(n) for j in range(5)])
        amp=np.zeros(N,complex)
        amp[ix]=np.sqrt(mass*dx/(2*np.pi*v))*t
        left=np.fft.fft(amp)
        amp[ix]*=np.exp(1j*k)
        right=np.fft.fft(amp)
        integrated=4*np.pi*J*np.vdot(left,right).imag/(N*dx)
        diff=abs(integrated-score[0])
        assert diff<1.e-8
    return dict(width=a,coupling=g,shift=shift,p=score[0],residual=cost,returned=energy,
                deposit=gap*score[0],plus=score[1],minus=score[2],contrast=score[1]-score[2],flux_error=diff)


rows=[run(128),run(128,g=0.),run(128,shift=.01),run(128,a=.005)]
ref=rows[0]
save('sidepair-data',rows)
steps=[]
for n in (8,16,32,64,128,256):
    r=run(n,mesh=True,fft=(n<=128))
    steps.append(dict(per_band=n,activation=r['p'],cost=r['residual'],contrast=r['contrast'],
                      max_error=max(abs(r[k]-ref[k]) for k in ('p','residual','contrast')),
                      fft=int(n<=128),current_error=r['flux_error'] if n<=128 else 'NA'))
assert steps[-1]['max_error']<1.e-8
save('sidepair-steps',steps)
trials=[]
for r in rows:
    l,m=rng.binomial(12000,np.clip([r['plus'],r['minus']],0,1))
    trials.append(dict(width=r['width'],coupling=r['coupling'],shift=r['shift'],plus=l,minus=m,
                       observed=(int(l)-int(m))/12000))
save('sidepair-trials',trials)
fig,(a,b)=figure('sidepair','Two side resonances return the high bands and let the other three write')
x=np.linspace(.002,.94,16000)
t,k,v=junction(x,.025,0.)
a.plot(x,abs(t)**2,color=blue,lw=1.6,label='Transmission')
centers=.011+np.arange(5)/5
a.scatter(centers,abs(junction(centers,.025,0.)[0])**2,color=orange,label='Band centers',zorder=3)
a.set(xlabel='Outgoing energy in cycles per step',ylabel='Chance of raising the mark',ylim=(-.05,1.29))
a.legend(fontsize=8,ncol=2)
T=np.geomspace(1.e4,2.e6,240)
b.loglog(T,np.minimum(1.,2*np.pi*.25*2*(63000/(2*np.pi*T))**2),color=blue)
b.axhline(.002,ls='--',lw=1.,c=gray,label='Activation tolerance')
b.scatter([1.e6],[2*np.pi*.25*2*(63000/(2*np.pi*1.e6))**2],color=orange,label='Proposed read')
b.set(xlabel='Read delay in steps',ylabel='Worst-case population error bound')
b.legend(fontsize=8)
finish(fig,'sidepair')
