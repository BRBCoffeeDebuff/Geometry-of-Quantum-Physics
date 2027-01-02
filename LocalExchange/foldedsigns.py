"""Sign cycling with real filtered histories. Compare a direct spectral sum."""
from common import np,save,figure,finish,blue,orange,green,gray
from itertools import product
name='foldedsigns'
rng=np.random.default_rng(8405)
N=100000
R=.6
eps=2*R**2*np.sqrt(np.log(8/.01)/N)+.001
def tones(y,j,k): return np.array([y+j,y-j,y+k,k-y])
def wave(y,j,k,a,n,amps,angles,s,c):
    # Four periods, both Fourier signs, causal power multiplier, then a real gate.
    t=np.arange(n)*8*np.pi/n
    x=tones(y,j,k)
    f=(s*amps)@np.exp(1j*x[:,None]*t).real*2
    l=np.fft.fftfreq(n,4/n)
    filt=np.ones(n,dtype=complex)
    nz=abs(l)>0
    filt[nz]=abs(l[nz])**a*np.exp(.5j*np.pi*a*np.sign(l[nz])*c)
    q=np.fft.ifft(np.fft.fft(f)/filt).real
    v=.5+2*np.real(angles[0]*np.exp(1j*j*t)+angles[1]*np.exp(1j*k*t))
    return (np.fft.fft(q*v)*filt/n)[int(4*y)]
def direct(y,j,k,a,amp,C,F,c):
    z=(y/tones(y,j,k))**a
    return np.stack([C.conjugate(),C,F.conjugate(),F*np.exp(1j*np.pi*a*c)],axis=-1)*z*amp

mesh=[]
for y,j,k in [(5.25,3,8),(7.75,2,11)]:
    for a,c in [(0,1),(.5,1),(.5,-1),(.31,1)]:
        C,F=.11*np.exp(.34j),.12*np.exp(-.97j)
        amp=np.array([.75,1.,.62,.93])
        coef=direct(y,j,k,a,amp,C,F,c)
        for n in (64,128,256,512):
            err=0.
            for s in product((-1,1),repeat=4):
                pred=wave(y,j,k,a,n,amp,(C,F),np.array(s),c)
                err=max(err,abs(pred-np.dot(coef,s)))
            mesh.append(dict(y=y,j=j,k=k,order=a,sign=c,points=n,error=err))
            if n>=256: assert err<1e-10
save(name+'-mesh',mesh)
ratios=[]
for a in (0,.25,.5,.75,1):
    y=5.25
    for j in (1,2,3,4):
        amp=direct(y,j,8,a,1,.11+0j,.12+0j,1)
        ratios.append(dict(order=a,rate=j,low_over_high=abs(amp[1]/amp[0])**2,
                           expected=((y+j)/(y-j))**(2*a)))
save(name+'-data',ratios)
rows=[]
for model,a,c in [('raw',0,1),('retarded',.5,1),('advanced',.5,-1),
                  ('gains',.5,1),('cable',0,1),('scrambled',.5,1),('missing',.5,1)]:
    h=np.array([.66,.92,.83,.64] if model=='gains' else [1.]*4,dtype=complex)
    if model=='cable': h[3]=1j # phase of the signed input coefficient contributing at -2.75
    b=.11
    f=0 if model=='missing' else .12
    gain=.97*np.exp(.39j)
    signs=rng.choice((-1,1),size=(N,4))
    C=b*np.exp(1j*rng.uniform(-np.pi,np.pi,N))
    F=f*np.exp(1j*rng.uniform(-np.pi,np.pi,N))
    coef=direct(5.25,3,8,a,h,C,F,c)
    noise=.025*np.exp(1j*rng.uniform(0,2*np.pi,N))
    G=gain*(np.exp(1j*rng.uniform(0,2*np.pi,N)) if model=='scrambled' else 1)
    measured=G*np.sum(coef*signs,axis=1)+noise
    assert abs(measured).max()<=R
    z=measured/np.maximum(1,abs(measured)/R)
    values=(z[:,None]**2)*signs[:,::2]*signs[:,1::2]
    m=values.mean(axis=0)
    ref=direct(5.25,3,8,a,h,complex(b),complex(f),c)
    target=2*gain**2*ref[::2]*ref[1::2]
    if model=='scrambled': target*=0
    se=values.std(axis=0)/np.sqrt(N)
    assert max(abs(m-target)/se)<6
    cross=m[1]*m[0].conjugate()
    radius=eps*(abs(m[0])+abs(m[1]))+eps**2
    def distance(u): return abs(cross-u*max(0,(cross*u.conjugate()).real))
    row=dict(model=model,n=N,mean1_real=m[0].real,mean1_imag=m[0].imag,
          mean2_real=m[1].real,mean2_imag=m[1].imag,phase=np.angle(cross),
          norm=abs(cross),radius=radius,mean_error_bound=eps,
          reject_raw=int(distance(1)>radius),reject_retarded=int(distance(1j)>radius),
          reject_advanced=int(distance(-1j)>radius),max_z=abs(z).max(),
          max_err_se=max(abs(m-target)/se))
    rows.append(row)
save(name+'-trials',rows)
fig,(a,b)=figure(name,'Four sign flips test a quarter turn at one receiver',(10.5,4.25))
for y,c in [(0,blue),(.25,gray),(.5,orange)]:
    r=[r for r in ratios if r['order']==y]
    a.plot([r['rate'] for r in r],[r['low_over_high'] for r in r],'o-',color=c,label=f'Order {y:g}')
a.set(xlabel='Tone spacing from the receiver',ylabel='Power ratio',title='With calibrated equal input power')
a.legend(fontsize=9)
a.set_xticks([1,2,3,4])
t=np.linspace(0,2*np.pi,151)
b.axvline(0,color=gray,lw=.6)
b.axhline(0,color=gray,lw=.6)
for j,c in [(0,blue),(1,orange),(2,green)]:
    r=rows[j]
    q=1000*r['norm']*np.exp(1j*r['phase'])
    ring=q+r['radius']*1000*np.exp(1j*t)
    b.fill(ring.real,ring.imag,color=c,alpha=.2)
    b.plot([0,q.real],[0,q.imag],'o-',color=c,label=r['model'].capitalize(),ms=4)
b.set(title='Product of the two signed averages',xlabel='Real part × 1,000',ylabel='Imaginary part × 1,000',
      aspect='equal',xlim=(-1.4,1.7),ylim=(-1.06,1.06))
b.legend(loc='upper left',fontsize=8)
finish(fig,name)
print(rows[0])
