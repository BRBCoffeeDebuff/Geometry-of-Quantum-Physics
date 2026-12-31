"""One fixed analyzer, a rotating-frame proof, and independent laboratory evolution."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.integrate import solve_ivp
from scipy.linalg import expm
from scipy.stats import binom
from scipy.optimize import minimize_scalar
rng=np.random.default_rng(621237)
X=np.array([[0.,1.],[1.,0.]])
Y=np.array([[0.,-1j],[1j,0.]])
Z=np.diag([1.,-1.])
B=(np.eye(2)-Z)/2
start=np.ones(2,complex)/np.sqrt(2)
def xyz(v):
    return np.array([np.vdot(v,np.kron(P,np.eye(len(v)//2))@v).real for P in (X,Y,Z)])
def phase(D,t):return np.angle(np.exp(1j*D*t))
def value(D,t,g):
    b=np.pi/2-abs(phase(D,t))/2
    return np.cos(min(np.pi/2,np.hypot(2*g*t,b)))
def optimal(D,g):return np.pi*D/(D**2+16*g*g)
def directions(D,t):
    b=phase(D,t)
    offset=np.copysign(np.pi/2-abs(b)*.5,b)
    ang=-.25*t+offset
    return offset,np.array([np.cos(ang),np.sin(ang),0.])
def adversary(D,t,g,k=None):
    offset,n=directions(D,t)
    rate=min(g,np.sqrt(max(0.,np.pi**2/4-offset**2))/(2*t))
    vals=[]
    for omega,m in [(.25,offset),(.25+D,-offset)]:
        def H(s):
            a=(m/t-omega)*s
            return omega*B+rate*(np.cos(a)*Y-np.sin(a)*X)
        if k:
            v=start.copy()
            for j in range(k):v=expm(-1j*t/k*H((j+.5)*t/k))@v
        else:
            sol=solve_ivp(lambda s,v:-1j*H(s)@v,[0.,t],start,method='DOP853',atol=1.e-14,rtol=1.e-12)
            assert sol.success
            v=sol.y[:,-1]
        vals.append(xyz(v))
    return np.array(vals)
def shots(m):
    if m<=.003+1.e-8:return '',''
    p=(1+m-.003)/2
    upper=int(np.ceil(2*np.log(1000)/(m-.003)**2))
    lo,hi=-1,upper//2
    while hi-lo>1:
        mid=(hi+lo)//2
        if binom.cdf(mid,2*mid+1,p)<=.001:hi=mid
        else:lo=mid
    return upper,2*hi+1
examples=[];tests=[];scan=[];steps=[]
for D,g in [(1.,1.),(4.,1.),(8.,1.),(20.,1.),(1.,0.),(0.,1.)]:
    times=[.125,.3,.5]
    if D:
        times.extend([optimal(D,g),2*optimal(D,g),2*np.pi/D,3*np.pi/D])
        q=minimize_scalar(lambda t:-value(D,t,g),bounds=(0,2*optimal(D,g)),method='bounded',options={'xatol':1.e-12})
        assert abs(q.fun+value(D,optimal(D,g),g))<1.e-9
    for t in times:
        v=adversary(D,t,g)
        n=directions(D,t)[1]
        m=value(D,t,g)
        assert abs(v[0]@n-m)+abs(v[1]@n+m)+np.linalg.norm((v[0]-v[1])*.5-m*n)<1.e-8
        bound,count=shots(m)
        examples.append(dict(delta=D,g=g,time=t,margin=m,success=(1+m)/2,
                             distance=np.linalg.norm(v[0]-v[1])/2,hoeffding=bound,odd=count))
        if D==g==1 and t==optimal(D,g):
            for k in [8,32,128,512,2048,8192]:
                error=np.linalg.norm(adversary(D,t,g,k)-v)
                phi=(np.arange(k)+.5)*2*np.pi/k
                directions2=np.array([np.cos(phi),np.sin(phi),np.zeros(k)])
                best=max((v[0]-v[1])@directions2/2)
                steps.append(dict(k=k,error=error,best=best,loss=m-best))
            assert error<1.e-8 and m-best<1.e-8
def herm(n):
    A=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)); A=A+A.conj().T
    return A/np.linalg.norm(A,2)
def perturb(n):
    a=np.kron(X,herm(n))+np.kron(Y,herm(n))
    return a/np.linalg.norm(a,2)
for j in range(60):
    D=[1.,4.,8.,20.][j%4]
    t=optimal(D,1.)*rng.uniform(.2,1.7)
    n=directions(D,t)[1]
    m=value(D,t,1.)
    for omega,sgn in [(.25,1),(.25+D,-1)]:
        h=4
        H0=np.kron(omega*B,np.eye(h))+np.kron(np.eye(2),8*herm(h))
        U,V=perturb(h),perturb(h)
        def generator(s):
            a=.5+.5*np.cos(15*s)
            return H0+a*U+(1-a)*V
        v=solve_ivp(lambda s,v:-1j*generator(s)@v,[0,t],np.kron(start,np.eye(h)[0]),
                   method="DOP853",atol=1.e-13,rtol=1.e-11).y[:,-1]
        result=sgn*(xyz(v)@n)
        assert result>=m-1.e-8
        tests.append(dict(trial=j,delta=D,time=t,omega=omega,predicted=m,signed=result))
for t in np.linspace(0,.49,360):
    s=2*t
    old=max(0.,np.sin(t/2)-(1-np.cos(s)))
    q=np.pi/2-np.sqrt((np.pi/2)**2-s**2)
    scan.append(dict(t=t,free=np.sin(t/2),disk=old,angle=max(0.,np.cos(s)*np.sin(t/2-q)),exact=value(1.,t,1.)))
save('frame-data',examples)
save('frame-tests',tests)
save('frame-steps',steps)
save('frame-series',scan)
fig,(a,b)=figure('frame','The best guaranteed contrast comes before ambiguity',size=(10.4,3.85))
t=[r['t'] for r in scan]
for name,col,label in [('disk',gray,'Displacement bound'),('angle',orange,'Angle bound'),('exact',blue,'Exact guarantee')]:
    a.plot(t,[r[name] for r in scan],color=col,label=label)
a.set(title='One analyzer, two candidate frequencies',xlabel='Time',ylabel='Guaranteed probability difference',ylim=(-.002,.069))
a.legend(fontsize=8)
x=np.linspace(.05,6.,220)
b.plot(x,[optimal(d,1.) for d in x],color=blue,label='Best wait')
b.plot(x,[2*optimal(d,1.) for d in x],color=orange,label='First possible overlap')
b.set(title='Transverse interaction bound set to one',xlabel='Frequency separation',ylabel='Time')
b.legend(fontsize=8)
finish(fig,"frame")
print(examples[3])
