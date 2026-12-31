"""One-use channel comparison. Search a supporting direction, then propagate the actual bit."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.integrate import solve_ivp
from scipy.optimize import minimize_scalar
from scipy.stats import binom
rng=np.random.default_rng(630101)
I=np.eye(2)
X=np.array([[0.,1.],[1.,0.]])
Y=np.array([[0.,-1j],[1j,0.]])
B=np.diag([0.,1.])
phases=[1,1j,-1,-1j]
def grid(L,alpha,n):
    x=np.linspace(0,np.pi/2,n+1)
    num=np.cos(np.hypot(L,x-alpha))**2
    den=np.sin(2*x[1:-1])
    rem=.75*(np.pi/(2*n))**2
    upper=np.min(num[1:-1]/den)
    lower=np.min((num[1:-1]-rem)/den) if min(num[0],num[-1])>rem else 0.
    return max(0.,lower),min(1.,upper)
def optimum(L,alpha):
    if np.hypot(L,np.pi/2-alpha)>=np.pi/2-1.e-13:return 0.,np.pi/2
    fun=lambda a:np.cos(np.hypot(L,a-alpha))**2/np.sin(2*a)
    r=minimize_scalar(fun,bounds=(0.,np.pi/2),method="bounded",options={"xatol":1.e-13})
    return r.fun,r.x
def channel(omega,t,k,v):
    out=[]
    for phase in phases:
        def H(s):
            h=v*phase*np.exp(-1j*(omega+2*k/t)*s)
            return omega*B+h.real*X+h.imag*Y
        sol=solve_ivp(lambda s,U:(-1j*H(s)@U.reshape(2,2)).ravel(),[0,t],I.astype(complex).ravel(),
                      atol=1.e-14,rtol=1.e-12,method="DOP853")
        assert sol.success
        out.append(sol.y[:,-1].reshape(2,2))
    return out
def score(U,ref):
    outcomes=[]
    for phase in phases:
        psi=np.array([1.,phase])/np.sqrt(2)
        read=np.array([1.,phase*ref])/np.sqrt(2)
        p=np.mean([abs(np.vdot(read,u@psi))**2 for u in U])
        outcomes.append(2*p-1)
    return np.mean(outcomes)
def distance(U,V,psi):
    rho=np.outer(psi,psi.conj())
    d=len(psi)//2
    def send(ops):
        a=[np.kron(u,np.eye(d)) for u in ops]
        return sum(u@rho@u.conj().T for u in a)/len(a)
    return np.linalg.norm(send(U)-send(V),ord='nuc')/2
def count(M):
    if M<=.003:return 0,0
    p=(1+M-.003)/2
    n=int(np.ceil(2*np.log(1000)/(M-.003)**2))
    l,h=-1,n//2
    while h-l>1:
        k=(l+h)//2
        if binom.cdf(k,2*k+1,p)<=.001:h=k
        else:l=k
    return n,2*h+1
rows=[];grids=[];tests=[];scan=[]
for D,g,t in [(1.,1.,t) for t in [.125,.3,2*np.pi/17,.5,4*np.pi/17,np.pi/4]]+[(1.,0.,.5),(8.,1.,.5),(2.,1.,np.pi/4)]:
    ang=np.angle(np.exp(1j*D*t));a=abs(ang)/2
    L=g*t
    val,lam=optimum(L,a/2)
    if val>1.e-12:
        for k in [256,1024,4096,16384,65536,262144]:
            low,high=grid(L,a/2,k)
            grids.append(dict(delta=D,g=g,t=t,N=k,low=low,high=high,estimate=val))
            assert low<=val+1.e-10 and high>=val-1.e-10
        assert high-low<1.e-8
        v=g
        K=lam-a/2
    else:
        low=high=0.
        v=np.sqrt(a/2*(np.pi-a/2))/t
        K=np.pi/2-a/2
    s=np.sign(ang)
    U=channel(.25,t,-s*K,v)
    V=channel(.25+D,t,s*K,v)
    ref=1j*s*np.exp(-1j*(.25*t+ang/2))
    left=score(U,ref);right=score(V,ref)
    bell=distance(U,V,I.ravel()/np.sqrt(2))
    assert max(abs(left-val),abs(right+val),abs(bell-val))<1.e-8
    for j in range(40):
        z=rng.normal(size=6)+1j*rng.normal(size=6)
        z/=np.linalg.norm(z)
        result=distance(U,V,z)
        tests.append(dict(delta=D,g=g,t=t,trial=j,distance=result,ceiling=val))
        assert result<=val+1.e-8
    N,odd=count(low)
    rows.append(dict(delta=D,g=g,t=t,support=lam,estimate=val,lower=low,upper=high,
                     field=v,angle_rate=K/t,positive=left,negative=right,bell_distance=bell,
                     hoeffding=N,odd=odd))
for t in np.linspace(.001,np.pi/4,311):
    a=t/2
    phi=np.pi/2-np.sqrt((np.pi/2)**2-t*t)
    crude=np.cos(t)**2*np.sin(max(0.,a-2*phi))
    witness=(1-(2*t/np.pi)**2)*np.sin(max(0.,a-2*phi))
    m,_=optimum(t,a/2)
    assert crude<=m+1.e-9 and m<=witness+1.e-9
    scan.append(dict(t=t,old_lower=crude,old_upper=witness,margin=m))
save('product-data',rows)
save('product-grids',grids)
save('product-tests',tests)
save('product-series',scan)
fig,(a,b)=figure('product','One geometric minimum fixes the best guaranteed signal',size=(10.5,3.92))
x=np.linspace(.8,1.562,270)
y=np.cos(np.hypot(.5,x-.125))**2/np.sin(2*x)
a.plot(x,y,color=blue)
a.plot(rows[3]['support'],rows[3]['estimate'],'o',color=orange,label='Minimum')
a.set(title='At a wait of 0.5',xlabel='Auxiliary angle in radians',ylabel='Upper bound on the optimum',ylim=(.05,.36))
a.legend(fontsize=8)
t=[r['t'] for r in scan]
for key,col,label,style in [('old_lower',gray,'Previous guarantee','--'),('old_upper',orange,'Previous pair',':'),('margin',blue,'Exact value','-')]:
    b.plot(t,[r[key] for r in scan],color=col,label=label,ls=style)
b.set(title='Four directions are sufficient',xlabel='Wait',ylabel='Probability difference',ylim=(-.003,.13))
b.legend(fontsize=8)
finish(fig,'product')
print(rows[3])
