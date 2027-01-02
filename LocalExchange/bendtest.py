"""Endpoint intervals. Synthesis convention exp(+i frequency*time)."""
from common import np,save,figure,finish,blue,green,gray,orange
name='bendtest'
rng=np.random.default_rng(8408)
def response(x,model):
    a,b=np.sqrt(x),np.pi/4+2.63*x
    if model=='raw': return np.ones_like(x,dtype=complex)
    if model=='advanced': b=b-np.pi/2
    if model=='ripple': a*=np.exp(.2*np.sin(np.log2(x)*53*2*np.pi))
    if model in ('small','bent'):
        b=b+(.002 if model=='small' else .4)*(x-1)*(3-x)
    return a*np.exp(1j*b)
def gain(x): return (.78+.13*np.sin(2*x))*np.exp(1j*(x**2-.2*np.cos(12*x)))
def read(x,model):
    h=response(x,model)
    g=gain(x)
    # Nonreciprocal substitute on the raw field, no change of gate.
    if model=='unequal':
        back=g*h
        out=g/h
        h=np.ones_like(h)
    else: back=out=g
    phase=rng.uniform(-np.pi,np.pi,(2,x.shape[-1]))
    angles=np.arange(32)[:,None]*2*np.pi/32
    wave=.47+.20*np.cos(angles+phase[0])+.12*np.cos(2*angles+phase[1])
    c=np.fft.fft(wave,axis=0)/len(wave)
    def T(i,j):
        a=abs(j)-1
        z=out[a]/h[a]
        return back[i-1]*h[i-1]*c[i-j]*(z if j>0 else z.conjugate())
    def Q(i,j): return T(i,j)/T(j,i)
    adj=Q(3,2)/Q(2,1)
    mag=np.log(abs(Q(3,1))*x[0]/x[2])
    expected=h if model!='unequal' else response(x,'true')
    assert abs(np.angle(adj/(expected[2]*expected[0]/expected[1]**2)**2)).max()<1e-9
    assert abs(mag-2*np.log(abs(expected[2]/expected[0])*np.sqrt(x[0]/x[2]))).max()<1e-9
    # Fold test applies only at triple 1,2,3.
    P=T(1,-1)*T(3,1).conjugate()*T(3,2)*T(1,2)*T(2,2).conjugate()
    return mag,np.angle(adj),np.angle(-1j*P)
models=['true','raw','advanced','ripple','small','bent','unequal']
data=[]
for M in [64,256,4096]:
    t=np.linspace(0,2,M+1)[1:]
    x=np.array([np.ones_like(t),1+t/2,1+t])
    z=np.array([3-t,3-t/2,3+0*t])
    for model in models:
        m1,d1,f=read(x,model)
        m2,d2,_=read(z,model)
        a,b,c=max(abs(m1)),max(abs(d1).max(),abs(d2).max()),abs(f[-1])
        if model in ('true','unequal'): assert max(a,b,c)<1e-9
        data.append(dict(model=model,intervals=M,logmag=a,adjacent=b,fold=c,
                         passgrid=int(a<=.01 and b<=.02 and c<=.02)))
save(name+'-data',data)
trials=[]
s=2**.25
for model in models:
    m,d,_=read(np.array([[1.],[(1+s)/2],[s]]),model)
    trials.append(dict(model=model,top=s,logmag=m[0],adjacent=d[0],separate=int(abs(m[0])>.02 or abs(d[0])>.04)))
save(name+'-trials',trials)
def table(lo,hi,dtheta):
    # All translations on a finite lattice. Choose a small gate in both worlds.
    pos=np.arange(lo,hi+1)
    y=pos[:,None]
    x=np.r_[pos,-pos][None,:]
    n=np.arange(1,2*hi+1)
    c=np.zeros(4*hi+1,complex)
    c[0]=.5
    c[n]=(.08/hi)*np.exp(.13j*n**2)
    # When a harmonic has both uses, keep its ordinary (difference) phase.
    def run(a):
        k=c.copy()
        k[n[n>hi-lo]]*=np.exp(-2j*a)
        k[-n]=np.conj(k[n])
        wave=np.fft.ifft(k)*len(k)
        assert max(abs(wave.imag))<1e-10 and min(wave.real)>.17 and max(wave.real)<.83
        def H(z): return response(abs(z)/lo,'true')*np.exp(1j*a)
        v=H(abs(x))
        return gain(y/lo)*np.where(x>0,gain(abs(x)/lo),gain(abs(x)/lo).conjugate())*k[y-x]*H(y)/np.where(x>0,v,v.conjugate())
    A,B=run(0),run(dtheta)
    err=abs(B/A-1)
    assert abs(np.max(err)-(0. if hi<3*lo else 2*abs(np.sin(dtheta))))<1e-9
    return dict(low=lo,high=hi,rotation=dtheta,ratio=hi/lo,
            relative=float(err.max()),changed=int((err>1e-9).sum()),entries=err.size)
rows=[table(L,j*L//10,a) for L in (10,30,100) for j in (15,20,25,29,30,31,35)
      for a in (.33,-np.pi/2)]
save(name+'-overlap',rows)
fig,(a,b)=figure(name,'Two ways to expose a hidden change',(10.65,4.15))
t=np.linspace(1,1.3,1701)[1:]
m,_,_=read(np.array([np.ones_like(t),(1+t)/2,t]),'ripple')
a.plot(t,m,color=blue)
a.axhspan(-.01,.01,color=green,alpha=.3)
a.scatter([s],[.4],color=orange,zorder=5)
a.set(xlabel='Upper frequency with lower fixed at 1',ylabel='Log reversal error',
      title='A moving endpoint sees the ripple',xlim=(1,1.3),ylim=(-.47,.47))
for y,label,l,h in [(2,'Differences',0,1.9),(2,'Sums',2,5.8),(1,'Differences',0,2),(1,'Sums',2,6)]:
    c=blue if label=='Differences' else orange
    b.plot([l,h],[y,y],lw=8,color=c,solid_capstyle='butt')
    b.text((l+h)/2,y+.14,label,ha='center',color=c)
b.scatter([2],[1],s=95,facecolor='white',edgecolor=green,lw=2.5,zorder=5)
b.set(title='A shared harmonic fixes the phase',xlabel='Gate harmonic frequency',xlim=(-.15,6.2),ylim=(.6,2.55))
b.set_yticks([1,2],['3 : 1','2.9 : 1'])
finish(fig,name)
print(data[-7:])
