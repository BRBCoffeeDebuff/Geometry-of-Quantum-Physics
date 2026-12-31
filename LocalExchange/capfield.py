"""Transport through a smooth field and compare returns at random cap areas."""
from common import np,save,figure,finish,blue,orange,green,gray
from math import pi,exp
from scipy.linalg import expm
from scipy.integrate import quad,solve_ivp
rng=np.random.default_rng(68012)
a=2*pi
eps=1e-9
bias=.015
worst=.02+2*.05
cut=.56
N=100
alpha=exp(-N*(cut-worst-bias)**2/2)
miss=exp(-N*(1-bias-cut)**2/2)
assert alpha<.001 and miss<.001
P=np.diag([1.,0.])
X=np.array([[0.,1.],[1.,0.]])
I=np.eye(2)
def beta(t,d=False):
    x=t*(1-t)
    if x<=1e-7:return 0.
    return np.exp(4-1/x)*((1-2*t)/x**2 if d else 1.)
scale=quad(lambda t: beta(t,True)**2,0,1,epsabs=1e-12)[0]
b=np.sqrt(.05/scale)
def field(t,der=False):
    return P*(1 if der else t)+b*beta(t,der)*X
Q=np.linalg.qr(rng.normal(size=(2,2))+1j*rng.normal(size=(2,2)))[0]
def via_ode(t):
    A=field(t)
    C=field(t,True)
    def fun(s,y):
        U,D=y.reshape(2,2,2)
        return np.stack([1j*a*A@U,1j*a*(C@U+A@D)]).flatten()
    r=solve_ivp(fun,(0,1),np.stack([I,I*0]).astype(complex).ravel(),method="DOP853",
                rtol=1e-12,atol=1e-14)
    assert r.success
    U,D=r.y[:,-1].reshape(2,2,2)
    H=U.conj().T@D/(1j*a)
    return U,H
audit=[]
for t in [0.,.125,.25,.4167,.5,.75,.8125,1.]:
    U,H=via_ode(t)
    A=field(t)
    C=field(t,True)
    def local(s):
        V=expm(1j*a*s*A)
        return V.conj().T@C@V
    pts,weights=np.polynomial.legendre.leggauss(24)
    pred=sum(w*local((s+1)/2)/2 for s,w in zip(pts,weights))
    err=np.linalg.norm(U-expm(1j*a*A))
    mix=np.linalg.norm(H-pred)
    assert max(mix,err,np.linalg.norm(Q@U@Q.conj().T-expm(1j*a*Q@A@Q.conj().T)))<eps
    assert abs(np.trace(H)-1)<eps
    l,h=np.linalg.eigvalsh(C)
    audit.append(dict(t=t,lower=l,upper=h,ode=err,variation=mix,
            local_cost=np.linalg.norm(C)**2/2,angular_cost=np.linalg.norm(H)**2/2))
save('capfield-local',audit)
def wave(t):return np.stack([expm(1j*a*field(x)) for x in t])
def cross(U,step):
    return (U.conj()*np.roll(U,-step,axis=0)).sum((1,2))/2
rows=[]
for n in [16,32,64,128,256,512]:
    t=np.arange(n)/n
    U=wave(t)
    k=np.rint(np.fft.fftfreq(n)*n)
    p=(abs(np.fft.fft(U,axis=0)/n)**2).sum((1,2))/2
    moment=p@k
    local=np.mean([b**2*beta(x,True)**2 for x in t])
    E=p@(k*(k-1))
    assert abs(p.sum()-1)<eps
    for h in [.5,.1875]:
        c=cross(U,int(h*n))
        val=p@np.exp(1j*a*h*k)
        ref=.5*(1+np.exp(1j*a*h))
        assert abs(c.mean()-val)<eps
        if n>=128:
            assert max(abs(local-.05),abs(moment-.5))<eps and E<=.05+eps
            assert abs(val-ref)<=(1-np.cos(a*h))*E+eps
        rows.append(dict(n=n,shift=h,excess=local,mean=moment,spectral_excess=E,
               outside=p[(k!=0)&(k!=1)].sum(),real=val.real,imag=val.imag,
               error=abs(val-ref),bound=.05*(1-np.cos(a*h)),max_single=abs(c-ref).max()))
save('capfield-data',rows)
frequencies,spectrum=k,p
controls=[]
for name,k,p in [("split",[0,1],[.5,.5]),("high",[0,1,2],[.535,.44,.025]),
                 ("low",[-1,0,1],[.025,.44,.535]),("one higher",[0,2],[.75,.25]),
                 ("one below",[-1,1],[.25,.75])]:
    p=np.array(p)
    k=np.array(k)
    mu=p@k
    e=p@(k*(k-1))
    for h in [.5,.1875]:
        z=np.exp(1j*a*h)
        C=p@(z**k)
        gap=abs(C-1-mu*(z-1))
        assert abs(gap-e*(1-z.real))<eps
        controls.append(dict(name=name,nu=mu,shift=h,excess=e,re=C.real,im=C.imag,error=gap))
save('capfield-controls',controls)
def rotating(t):
    # Evaluate via the two eigenvalues of each 2x2 matrix.
    A=t[:,None,None]*P+b*np.array([beta(x) for x in t])[:,None,None]*X
    z,w=np.linalg.eigh(A)
    return (w*np.exp(1j*a*z)[:,None,:])@w.swapaxes(1,2)
assert np.max(abs(rotating(t)-U))<eps
# Random beginnings, not mesh samples. Compare unconditional fringe to quadrature.
L=10000
T=rng.uniform(size=L*N)
w=rotating(T)
v=rotating((T+.5)%1)
complex_sample=(w.conj()*v).sum((1,2))/2
sim=complex_sample.real
assert abs(sim).max()<eps
assert abs(complex_sample.imag.mean())<5*complex_sample.imag.std()/np.sqrt(len(T))
base=cross(U,n//2).mean().real
assert abs(sim.mean()-base)<eps
# Deliberate undercoverage of t.
def tilt(x):return np.sqrt(.1)*(np.sqrt(.25+.0001)-np.sqrt((x-.5)**2+.0001))
# For a smooth field on the sphere B(t) need only be smooth on [0,1],
# with B(t)-t vanishing at both poles.
biased=.5*(1-np.cos(a*(tilt(.5)-tilt(0.))))
assert biased>.12
trials=[]
for label,p,signal in [('smooth',base,sim),('extreme+bias',worst+bias,worst+bias),
                       ('unit-bias',1-bias,1-bias),('wrong weights',.998,.998),
                       ('biased areas',biased,biased),('drifted unit',0.,0.)]:
    m=np.where(rng.uniform(size=N*L)<.5*(1+signal),1,-1).reshape(L,N).mean(1)
    se=np.sqrt((1-p*p)/(L*N))
    assert abs(m.mean()-p)<=5*se
    trials.append(dict(case=label,N=N,blocks=L,target=p,measured=m.mean(),se=se,
                rejected=(m>cut).sum(),alpha=alpha,miss=miss))
save('capfield-trials',trials)
fig,(ax,bx)=figure("capfield","What can the local response tell us about two loops?",(9.9,3.85))
d=np.linalg.eigvalsh(np.stack([field(x,True) for x in t]))
ax.fill_between(t,0,1,color=gray,alpha=.09)
for j,c in enumerate([blue,green]):
    ax.plot(t,d[:,j],color=c,label=["lower rate","upper rate"][j])
ax.set(xlabel="area fraction",ylabel="local curvature in turns",xlim=(0,1))
ax.legend(fontsize=8,loc="center")
s=np.linspace(0,1,257)
C=np.exp(1j*a*np.outer(s,frequencies))@spectrum
err=abs(C-.5*(1+np.exp(1j*a*s)))
ax2=.05*(1-np.cos(a*s))
bx.fill_between(s,0,ax2,color=green,alpha=.13)
bx.plot(s,ax2,color=green,label="bound, attained by extra winding")
bx.plot(s,err,color=blue,label="changing internal axes")
bx.set(xlabel="separation between the two cap fractions",ylabel="absolute mean fringe error",
       xlim=(0,1),ylim=(-.002,.14))
bx.legend(fontsize=8,loc="upper center")
finish(fig,"capfield")
