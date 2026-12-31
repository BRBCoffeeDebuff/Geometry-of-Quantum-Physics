"""65M. Project outgoing causal and noncausal waves onto the two halves in time."""
from common import np,figure,finish,save,blue,orange,green,gray
from scipy.integrate import quad
rng=np.random.default_rng(65013)
pi=np.pi


def response(w,p,mode):
    q=1-p
    shape=np.array([1.,-1.])[:,None]
    scale=np.sqrt([p,q])[:,None]
    h=scale*np.exp(1j*np.log(p/q)/(2*pi)*shape*np.log(w.astype(complex)))
    if mode=='delayed':
        h*=np.exp(.7j*w)
    if mode=='zero-phase':
        h=abs(h).astype(complex)
    assert abs((abs(h)**2).sum(axis=0)-1.).max()<1.e-10
    return h


def split(n,p,mode):
    # theta increases by 2pi as w runs over all detunings. The incident
    # Lorentzian norm is uniform in theta. Fourier indices <=0 are pre-cut.
    theta=(np.arange(n)+.5)*2*pi/n-pi
    w=np.tan(theta/2)
    h=response(w,p,mode)
    comp=np.fft.fft(h,axis=1)/n
    masses=(abs(comp)**2).sum(axis=0)
    assert abs(masses.sum()-1)<1.e-10
    early=masses[0]+masses[n//2+1:].sum()+.5*masses[n//2]
    return early, masses[0],masses[n//2],(abs(h[0,w<0])**2).mean(),(abs(h[0,w>0])**2).mean()


def delay(p,mode,dw):
    u=response(np.array([1-dw,1.,1+dw]),p,mode)
    return (u[:,1].conj()@(u[:,2]-u[:,0])).imag/(2*dw)


def bound(lo,hi):
    return np.sqrt(lo*hi)+np.sqrt((1-lo)*(1-hi))


series=[]
small=[]
trials=[]
for p in [.99,.90]:
    q=1-p
    for mode in ['outer','delayed','zero-phase']:
        for n in [256,1024,4096,16384,65536,262144]:
            early,first,nyquist,lo,hi=split(n,p,mode)
            exact={'outer':2*np.sqrt(p*q),'delayed':2*np.sqrt(p*q)*np.exp(-1.4),
                   'zero-phase':.75+.5*np.sqrt(p*q)}[mode]
            series.append(dict(pass_rate=p,setting=mode,modes=n,negative=lo,positive=hi,
                               early=early,zero_index=first,nyquist=nyquist,exact=exact,
                               error=abs(early-exact),ceiling=bound(lo,hi)))
        assert abs(early-exact)<.005
        for step in [.05,.005,.0005,.00005]:
            lag=delay(p,mode,step)
            # Independent quadrature of the entropy cost: integrate over
            # the opposite half-line. The same side makes zero contribution.
            cost=quad(lambda x:(p*np.log(p/q)+q*np.log(q/p))/(2*pi*(1-x)**2),
                      -np.inf,0.,epsabs=1.e-11)[0]
            small.append(dict(pass_rate=p,setting=mode,step=step,
                              delay=lag,bound=cost,excess=lag-cost))
        if mode!='zero-phase':
            assert abs(lag-cost-(.7 if mode=='delayed' else 0.))<1.e-5
        else:
            assert lag<cost-.1
        tests=100000
        vals=rng.binomial(tests,[lo,hi,early])/tests
        l,h,e=vals
        safe=1. if h-l<=.026 else bound(l+.013,h-.013)
        trials.append(dict(pass_rate=p,setting=mode,negative=l,positive=h,early=e,
                           safe=safe,reject=int(e>safe+.013)))
        assert (e>safe+.013)==(mode=='zero-phase')
save('thresholdlag-data',series)
save('thresholdlag-delay',small)
save('thresholdlag-trials',trials)

# Independent check in physical time. Sample the switched waveform on a long
# interval. Half-step spectral offsets avoid the undefined value at the edge.
direct=[]
for duration,rate in [(64,128),(256,128),(1024,128),(1024,512),(1024,1024)]:
    n=duration*rate
    w=(np.fft.fftfreq(n)*n+.5)*2*pi/duration
    inp=np.sqrt(2)/(1+1j*w)
    energy=(abs(inp)**2).sum()
    for mode in ['outer','delayed','zero-phase']:
        h=response(w,.99,mode)
        # Change time origin by half a step to avoid the cutoff.
        y=np.fft.fft(h*inp*np.exp(-.5j*w/rate),axis=1)
        ratio=(abs(y[:,n//2:])**2).sum()/(energy*n)
        direct.append(dict(duration=duration,samples_per_time=rate,setting=mode,
                           norm=energy/duration,early=ratio))
save('thresholdlag-time',direct)
assert max(abs(d['early']-s['early']) for d,s in
           zip(direct[-3:],series[5:18:6]))<.005

fig,(a,b)=figure('thresholdlag','A sharper frequency split puts more of a rising pulse after cutoff')
q=np.geomspace(.0001,.5,300)
a.semilogx(q,2*np.sqrt(q*(1-q)),color=blue,lw=2,label='Largest early fraction')
a.semilogx(q,.75+.5*np.sqrt(q*(1-q)),color=orange,ls='--',label='Noncausal control')
a.set(xlabel='Wrong exit on each half',ylabel='Fraction out before cutoff',ylim=(0,1.05))
a.legend(fontsize=8,loc='lower right')
b.semilogx(q,(1-2*q)*np.log((1-q)/q)/(2*pi),color=blue,lw=2,label='Minimum for a step profile')
b.set(xlabel='Wrong exit on each half',ylabel='Group delay at detuning one',ylim=(-.05,1.6))
for ax in [a,b]:
    ax.axvline(.01,c=gray,lw=1,ls=':')
for item in series[5::6]:
    if item['setting']=='outer':
        a.plot(1-item['pass_rate'],item['early'],'o',color=green)
for item in small[3::4]:
    if item['setting']=='outer':
        b.plot(1-item['pass_rate'],item['delay'],'o',color=green)
b.legend(fontsize=8)
finish(fig,'thresholdlag')
