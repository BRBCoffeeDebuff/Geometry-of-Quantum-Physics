"""Binary microstructure at a cancellation port, with no amplification."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.stats import binom
name='halffield'
rng=np.random.default_rng(8403)

def field(n,r,smooth=False,phase=0.):
    t=(np.arange(n)+.5)/n
    f=(1+.4*np.cos(2*np.pi*t))/np.sqrt(1.08) if smooth else np.ones(n)
    b=(np.mod(t*r,1)<.5).astype(float)
    # two actual splitter matrices acting on the incident mode
    state=np.array([[2.,-1.],[1.,2.]])/np.sqrt(5)@np.stack([f,0*f]).astype(complex)
    state[0]*=b*np.exp(1j*phase)
    bright,dark=np.array([[1.,1.],[1.,-1.]])/np.sqrt(2)@state
    k=np.fft.fftfreq(n,1/n)
    dark_power=abs(np.fft.fft(dark)/n)**2
    coef=np.fft.fft(b)/n
    mat=coef[(np.arange(5)[:,None]-np.arange(5))%n]
    return dict(n=n,rate=r,smooth=int(smooth),phase=phase,full=dark_power.sum(),
                finite=dark_power[abs(k)<=4].sum(),compact=dark_power@(1/(1+k*k)),
                floor=dark_power@(.2+.8/(1+k*k)),entry_err=max(abs(mat-.5*np.eye(5)).ravel()),
                time=np.mean(abs(dark)**2),open=np.mean(b),bright=np.mean(abs(bright)**2))

rows=[]
for sm in (False,True):
    for r in (1,2,3,4,5,6,8,16,32,64,128,256):
        z=field(480*1024,r,sm)
        assert max(abs(z['full']-.1),abs(z['time']-.1))<1e-9
        if r>4: assert z['entry_err']<1e-9
        if r>4+int(sm): assert z['finite']<1e-9
        rows.append(z)
save(name+'-data',rows)
mesh=[]
for r in (2,16,128):
    j=np.arange(1,20001,2)
    exact=.8/np.pi**2*np.sum(1/(j*j*(1+(j*r)**2)))
    for n in 2**np.arange(10,20):
        z=field(n,r)
        mesh.append(dict(n=n,rate=r,grid=z['compact'],series=exact,error=abs(z['compact']-exact)))
    assert mesh[-1]['error']<1e-9
save(name+'-mesh',mesh)
controls=[field(1024,r,False,ph) for r,ph in [(32,.3),(32,np.pi),(512,0.),(1024,0.),(2048,0.)]]
assert abs(controls[0]['full']-(.3-.2*np.cos(.3)))<1e-10
assert controls[-1]['entry_err']>.4
save(name+'-checks',controls)
N=2000
k=int(binom.ppf(.01,N,.018))-1
assert binom.cdf(k,N,.018)<=.01<binom.cdf(k+1,N,.018)
trials=[]
for case,p in [('common',.001),('binary_floor',.018),('binary_collected',.1),
               ('binary_restricted',.001),('phase_drift',.2*(1-np.cos(.4))+.001)]:
    obs=rng.binomial(N,p)
    assert abs(obs-N*p)<6*np.sqrt(N*p*(1-p))
    trials.append(dict(case=case,n=N,p=p,observed=obs,cut=k,reject=int(obs<=k),
                       reject_probability=binom.cdf(k,N,p)))
save(name+'-trials',trials)
fig,(a,b)=figure(name,'A cancellation port can move the signal out of sight',(10.5,4.1))
t=(np.arange(512)+.5)/512
for r,off,color in [(4,1.4,blue),(16,-1.4,green)]:
    sign=2*(np.mod(t*r,1)<.5).astype(float)-1
    a.plot(t,off+sign,lw=1.5,color=color,drawstyle='steps-mid')
a.set(xlabel='Position in the pupil or time in the gate',title='The residual field changes sign')
a.set_yticks([-1.4,1.4],labels=['16 cycles','4 cycles'])
for key,label,c,sty in [('full','All modes',blue,'-'),('finite','Nine modes',orange,'o-'),
                        ('compact','Decaying sensitivity',green,'--'),('floor','20% minimum',gray,'-.')]:
    sub=[z for z in rows if not z['smooth']]
    b.plot([z['rate'] for z in sub],[z[key] for z in sub],sty,color=c,label=label,ms=4)
b.set(xscale='log',xlabel='Binary cycles in the aperture',ylabel='Detected fraction of input',title='The collection range decides the test')
b.set_xticks([1,4,16,64,256],labels=[1,4,16,64,256])
b.legend(loc='center right',fontsize=9)
finish(fig,name)
print(trials,mesh[-1])
