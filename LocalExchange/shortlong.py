"""Independent signed transfers, wrapped tests and lift. No interpolation used."""
from common import np,save,figure,finish,blue,green,gray,orange
name='shortlong'
rng=np.random.default_rng(8409)
def arg(v): return np.angle(np.exp(1j*v))
def trial(N,key,signs=True):
    j=np.arange(N+1)
    t=j/N
    w=1+2*t
    tau=rng.uniform(-170,170)
    D=np.pi/2+2*tau*w
    drift=np.zeros(N+1)
    mag=np.zeros(N+1)
    if key=='isolated': drift[1]=np.pi
    if key=='slow': drift=np.pi*(2*t-4*t**2)
    if key=='between': drift=np.sin(2*np.pi*j)
    if key=='random': drift=rng.uniform(-.0049,.0049,len(t))
    if key=='ramp': drift=.0199*np.minimum(t,1-t)*2
    if key=='constant': drift+=.21
    if key=='scale': mag=.02*t
    g=(.6+.15*rng.random(len(j)))*np.exp(1j*rng.uniform(-np.pi,np.pi,len(j)))
    h=np.sqrt(w)*np.exp(mag+1j*(D+drift)/2)
    if signs: h*=rng.choice([-1,1],len(j))
    # Each comparison may have its own independent real gate.
    def measured(a,b,c):
        s=.1*np.exp(1j*rng.uniform(-np.pi,np.pi,len(a)))
        def Q(i,k):
            up=g[i]*g[k]*s*h[i]/h[k]
            down=g[k]*g[i]*s.conj()*h[k]/h[i]
            return up/down
        return np.angle(Q(c,b)/Q(b,a))
    k=j[1:-1]
    local=measured(k-1,k,k+1)
    gap=np.minimum(k,N-k)
    edge=measured(k-gap,k,k+gap)
    # Every magnitude uses the first tone as a reference.
    coeff=.1*np.exp(1j*rng.uniform(-np.pi,np.pi,N))
    up=g[1:]*g[0]*coeff*h[1:]/h[0]
    down=g[0]*g[1:]*coeff.conj()*h[0]/h[1:]
    m=max(abs(np.log(abs(up/down)/w[1:])))
    l=N//2
    C=np.fft.fft(.45+.12*np.cos(j[:8]*np.pi/4+.9)+.18*np.cos(j[:8]*np.pi/2-.7))/8
    P=abs(g[0])**2*C[2]*h[0]/h[0].conjugate()
    P*=np.conj(g[N]*g[0]*C[2]*h[N]/h[0])*(g[N]*g[l]*C[1]*h[N]/h[l])
    P*=(g[0]*g[l]*C[-1]*h[0]/h[l])*np.conj(g[l]**2*C[0])
    fold=abs(np.angle(-1j*P))
    v=2*np.angle(h)
    assert max(abs(arg(edge-(v[k-gap]+v[k+gap]-2*v[k]))))<1e-8
    assert max(abs(arg(local-np.diff(v,n=2))))<1e-8
    # Integrate the principal curvatures twice and compare each lifted sample.
    b0=v[0]
    df=np.r_[v[1]-v[0],local].cumsum()
    f=np.r_[b0,b0+df.cumsum()]
    assert max(abs(arg(f-v)))<1e-8
    est=f[0]+(f[-1]-f[0])*t
    gaptest=f[k-gap]+f[k+gap]-2*f[k]
    intercept=est[0]-(est[-1]-est[0])/2
    phase_error=max(abs(arg(f-est+intercept-np.pi/2)))/2
    short,long=max(abs(local)),max(abs(edge))
    ok=max(short,long)
    if ok<np.pi/5:
        assert max(abs(edge-gaptest))<1e-8
        assert max(abs(f-est))<=long+1e-8
        assert phase_error<=long+fold/2+1e-8
    if key=='isolated': assert long<1e-8 and short>3.
    if key=='slow' and N>=64: assert short<.02 and long>1.
    return dict(N=N,case=key,delay=tau,near=short,endpoint=long,fold=fold,logmag=m,
                lift_chord=max(abs(f-est)),phase_error=phase_error,
                accepted=int(max(ok,fold)<=.02 and m<=.01))
data=[]
checks=[]
trials=[]
for N in [8,32,64,128,512]:
    for key in ('true','random','ramp','slow','isolated','between','scale','constant'):
        data.append(trial(N,key))
    for z in range(30): checks.append(trial(N,'random'))
    # Per comparison residuals are independent across repeated blocks.
    M=3*N-1
    for tol,sigma,sys in ((.01,.02,.003),(.02,.04,.006)):
        blocks=int(np.ceil(2*(sigma/(tol-sys))**2*np.log(2*M/.05)))
        trials.append(dict(N=N,outputs=M,tolerance=tol,sigma=sigma,systematic=sys,
                           blocks=blocks,prob_bound=2*M*np.exp(-blocks/2*((tol-sys)/sigma)**2)))
save(name+'-data',data)
save(name+'-checks',checks)
save(name+'-trials',trials)
pairs=[]
for N in (8,32,64,128,512):
    j=np.arange(N+1)
    g=(.5+.3*rng.random(N+1))*np.exp(1j*rng.uniform(-np.pi,np.pi,N+1))
    h=np.sqrt(1+2*j/N)*np.exp(1j*(np.pi/4+9*j/N))
    s=rng.choice([-1.,1.],N+1)
    c=np.fft.fft(rng.uniform(.2,.8,10*N))/(10*N)
    def table(g,h):
        y=(N//2+j)[:,None]
        x=np.column_stack((y,-y)).ravel()[None,:]
        z=g/h
        return (g*h)[:,None]*c[y-x]*np.column_stack((z,z.conj())).ravel()[None,:]
    err=max(abs(table(g,h)-table(s*g,s*h)).ravel())
    assert err<1e-12
    pairs.append(dict(N=N,flips=sum(s<0),signed_entries=2*(N+1)**2,error=err))
save(name+'-signs',pairs)
fig,(a,b)=figure(name,'Each spacing catches what the other can miss',(10.55,4.05))
N=64
x=np.arange(N+1)/N
a.plot(1+2*x,np.pi*(2*x-4*x*x),color=blue,label='Gentle curve')
a.scatter(1+2*x,np.pi*(np.arange(N+1)==1),s=13,color=orange,label='One wrong phase')
a.set(title='Extra doubled phase, 65 tones',xlabel='Frequency',ylabel='Radians')
a.legend(loc='lower left')
for i,key,c in [(0,'slow',blue),(1,'isolated',orange)]:
    row=next(z for z in data if z['case']==key and z['N']==N)
    bars=b.bar(np.arange(2)+.34*(i-.5),[row['near'],row['endpoint']],width=.32,color=c)
    b.bar_label(bars,fmt='%.3f',padding=4)
b.axhline(.02,ls='--',color=green)
b.set_xticks([0,1],['Nearest triples','Endpoint triples'])
b.set(title='Largest wrapped residual',ylabel='Radians',ylim=(0,3.68))
finish(fig,name)
print(pairs[-1])
