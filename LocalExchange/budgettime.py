"""Four event rates and a conservative independently calibrated time exclusion."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.stats import beta
from scipy.integrate import solve_ivp,simpson
from scipy.optimize import brentq
from numpy.polynomial.legendre import leggauss
rng=np.random.default_rng(630901)
pi=np.pi
def box(t,T,b,a,l,k):
    # lower, upper endpoints of duration, half separation and linewidth
    m=(b*b+l*l)*max(0.,64/T**2-4*a*a)
    z=2*k*a
    s=np.exp(-2*l*t)
    return m/np.hypot(m+2*z*z,4*z*a*a),max(0.,1-s-k/np.hypot(k,b)*(1+s))
def bounds(t,a,k):
    return box(t,t,a,a,k,k)
def allowed(ceiling,info):
    m,g=info
    B=2*np.arcsin(np.sqrt(ceiling))
    W=2*np.arcsin(np.sqrt(min(1.,2*ceiling/g))) if g>0 else pi
    return B+W-np.arcsin(m)
info=box(5.98,6.02,.495,.505,.275,.285)
# Round lower bounds down to simplify the decision.
assert info[0]>.478 and info[1]>.445
safe=(.478,.445)
def upper(count,N):
    return min(1.,.005+beta.isf(.00025,count+1,N-count)) if count<N else 1.
floor=brentq(lambda x:allowed(x,safe),0.,.1)
rates=[]
for n in [1000,2500,5000,10000,20000,50000]:
    for count in [0,1,2,3,5,10,20,50]:
        u=upper(count,n)
        h=min(1.,count/n+.005+np.sqrt(np.log(4000)/(2*n)))
        rates.append(dict(N=n,count_each=count,cp=u,hoeffding=h,ceiling_required=floor,
                          slack=allowed(u,safe),reject=int(allowed(u,safe)<0)))
save('budgettime-rates',rates)
print(info,floor,int(np.floor(np.log(.00025)/np.log1p(.005-floor)))+1)
x,w=leggauss(128)
def trial(T,k,b,case,raw,verify=False):
    a=.5
    ri=np.array([k+1j*a,k-1j*a])
    t=T*(x+1)/2;weight=T*w/2
    freq=2j*pi*np.arange(-(len(b)//2),len(b)//2+1)/T
    # Analytic endpoint map with Fourier input, then minimum-norm correction
    c=b/np.sqrt(T)
    def wave(s):
        return np.exp(np.outer(s,freq))@c
    def kernel(s):
        return np.sqrt(2*k)*np.exp(np.outer(s-T,ri.conj()))
    def store(s):
        out=[]
        for r in ri:
            out.append(np.sqrt(2*k)*(np.exp(np.outer(s,freq))-np.exp(-r*s)[:,None])@(c/(r+freq)))
        return np.array(out)
    f=wave(t);z=store(t)
    end=store(np.array([T]))[:,0]
    H=kernel(t)
    G=H.conj().T@(H*weight[:,None])
    correction=np.linalg.solve(G,end)
    f0=f-H@correction
    norm=np.sqrt(np.dot(weight,abs(f0)**2))
    assert norm>1.e-6
    # Response to each of the two correction functions
    zs=[]
    for r in ri:
        M=2*k*(np.exp(np.outer(t-T,ri.conj()))-np.exp(-r*t)[:,None]*np.exp(-T*ri.conj()))/(r+ri.conj())
        zs.append(M@correction)
    z0=(z-np.array(zs))/norm
    f0/=norm
    def output(f,z,end):
        return np.column_stack(((f-np.sqrt(2*k)*z)*np.sqrt(weight),end))
    Y=output(f,z,end)
    V=output(f0,z0,[0,0])
    full=np.vdot(*Y)
    ov=np.vdot(*V)
    down=abs(end)**2
    m,g=bounds(T,a,k)
    if g==0:g0=0.
    else:g0=max(0.,np.arcsin(m)-2*np.arcsin(np.sqrt(min(1.,down.sum()/g))))
    err=max(np.max(abs(np.sum(abs(Y)**2,axis=1)-1)),np.max(abs(np.sum(abs(V)**2,axis=1)-1)),
            abs(norm**2+np.vdot(end,correction).real-1),max(0.,m-abs(ov)),max(0.,np.sin(g0)-abs(full)))
    err_ode=0.
    if verify:
        def rhs(t,z):
            y=np.exp(freq*t)@c
            yh=(y-np.sqrt(2*k)*np.exp((t-T)*ri.conj())@correction)/norm
            return -np.tile(ri,2)*z+np.sqrt(2*k)*np.repeat([y,yh],2)
        sol=solve_ivp(rhs,[0,T],np.zeros(4,complex),method='DOP853',rtol=2.e-13,atol=1.e-14)
        assert sol.success
        err_ode=np.max(abs(sol.y[:,-1]-np.r_[end,0.,0.]))
    assert max(err,err_ode)<1.e-8
    return dict(case=case,t=T,k=k,trial=raw,down1=down[0],down2=down[1],overlap=abs(full),
                floor=np.sin(g0),projected=abs(ov),projected_floor=m,check=err,ode=err_ode)
def shape(T,k):
    w=2*pi/T
    u=(w*w-k*k-.25-2j*k*w)/4
    c=np.array([u.conjugate(),(k*k+.25)/2,u])
    return c/np.linalg.norm(c)
k=.5*np.sqrt(2-np.sqrt(3.))
T=2*pi/np.sqrt(3*(.25-k*k))
wave=shape(T,k)
data=[trial(T,k,wave,'G',0,True),trial(6,.28,wave,'shortened',0,True),
      trial(6,.28,np.array([1]),'square',0,True),trial(6,.28,shape(6,.28),'reset',0,True)]
checks=[]
for i in range(96):
    c=rng.normal(size=9)+1j*rng.normal(size=9)
    checks.append(trial(rng.uniform(3.8,8.1),rng.uniform(.12,.56),c/np.linalg.norm(c),'random',i,i<8))
save('budgettime-tests',checks)
# Deliberate orthogonal tag makes the resetting outputs distinguishable
# without changing either final down rate.
bad=data[-1].copy();bad.update(case='forbidden tag',overlap=0.,projected=0.,check=bad['projected_floor'])
data.append(bad)
save('budgettime-data',data)
from scipy.signal import lfilter
steps=[]
for n in [256,1024,4096,16384,65536]:
    t=(np.arange(n)+.5)*6/n
    f=np.exp(2j*pi*np.outer(t/6,[-1,0,1]))@wave/np.sqrt(6)
    r=.28+.5j
    z=lfilter([-np.expm1(-6*r/n)*np.sqrt(.56)/r],[1.,-np.exp(-6*r/n)],f)
    steps.append(dict(n=n,err=abs(abs(z[-1])**2-data[1]['down1'])))
assert steps[-1]['err']<1.e-8
save('budgettime-steps',steps)
fig,(a,b)=figure('budgettime','What would rule out a stationary one-port explanation?',size=(10.3,3.85))
grid=np.linspace(3.8,8.4,181)
for e,color,label in [(0.,blue,'Exact return'),(.001,green,'0.1% absent'),(.005,orange,'0.5% absent')]:
    line=[]
    for t in grid:
        m,g=bounds(t,.5,.28)
        ang=max(0,np.arcsin(m)-2*np.arcsin(np.sqrt(2*e/g)))
        line.append(np.sin(ang))
    a.plot(grid,line,label=label,color=color)
a.set(xlabel='Duration at unit separation',ylabel='Required final overlap',ylim=(-.02,1.04))
a.legend(fontsize=8)
n=np.arange(600,15001)
b.plot(n,100*(.005-np.expm1(np.log(.00025)/n)),color=blue,label='Upper limit with zero errors')
b.axhline(100*floor,color=orange,ls='--',label='Exclusion threshold')
b.set(xlabel='Trials per rate',ylabel='Error rate (%)',ylim=(.47,1.24))
b.legend(fontsize=8,loc='upper right')
finish(fig,'budgettime')
