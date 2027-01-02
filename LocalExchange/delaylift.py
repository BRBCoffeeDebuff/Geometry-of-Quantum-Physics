"""Separate shift and delay tests vs interference of their orders on positive frequencies."""
from common import np,figure,finish,blue,orange,green,gray,save
from scipy.integrate import quad
from scipy.linalg import eigh_tridiagonal
name='delaylift'
rng=np.random.default_rng(89001)
a=1/np.sqrt(5)
r=(np.sqrt(5)-1)/2
pi=np.pi


def kernel(x):
    x=np.asarray(x)
    u=x-1
    return np.divide(-np.sin(pi*u/2)**2,u*(x+1),out=np.zeros_like(u,dtype=float),where=u!=0)


def integral(x):
    return quad(lambda t:np.sin(t)/2,0,pi,weight='cos',wvar=x,epsabs=2e-13)[0]


def geom(ratio,m):
    p=ratio**np.arange(m)
    return p/np.linalg.norm(p)


def top(n,x,m):
    return eigh_tridiagonal(a*kernel(x+n*np.arange(m)),np.full(m-1,(1-a)/2),
                            eigvals_only=True,select='i',select_range=(m-1,m-1))[0]


def direct(psi,n,x,u):
    # Embed both arms in the full output including the newly shifted top frequency.
    ident=np.r_[psi,0j]
    lifted=np.r_[0j,psi]
    phase=np.exp(-1j*u*(x+n*np.arange(len(ident))))
    delayed=ident*phase
    after=lifted*phase
    before=np.r_[0j,delayed[:-1]]
    return np.array([np.linalg.norm(ident-delayed)**2,np.linalg.norm(ident-lifted)**2,
                     np.linalg.norm(after-before)**2])/4


rows=[]
for x in np.r_[0,.25,1-1e-9,1,1+1e-9,1.5,2,3,10,125.5,rng.uniform(0,100,151)]:
    q=integral(x)
    rows.append(dict(total_frequency=x,integral=q,closed=float(kernel(x)),error=abs(kernel(x)-q)))
assert max(v['error'] for v in rows)<1e-9
save(name+'-window',rows)

bounds=[]
for n in [1,2,3,5,10,20,50,100,500,2000]:
    for x in [1e-7,.05,.4,.97]:
        for m in [8,32,128]:
            xi=x+n*np.arange(m)
            psi=geom(r,m)
            delay=kernel(xi)@(psi**2)
            lift=psi[1:]@psi[:-1]
            lower=a*delay+(1-a)*lift
            eig=top(n,x,m)
            assert eig+1e-10>=lower and eig<=r+1e-10
            bounds.append(dict(occupation=n,offset=x,levels=m,geometric=lower,largest=eig,
                               guarantee=(1-eig)/2,distance=r-eig))
save(name+'-data',bounds)

checks=[]
for i in range(240):
    n=int(rng.integers(1,14))
    m=int(rng.integers(2,28))
    x=rng.uniform(.001,n)
    u=rng.uniform(0,pi)
    psi=rng.normal(size=m)+1j*rng.normal(size=m)
    psi/=np.linalg.norm(psi)
    di,si,oi=direct(psi,n,x,u)
    theory=(1-np.cos(n*u))/2
    err=abs(oi-theory)
    leak=(1-np.dot(abs(psi)**2,kernel(x+n*np.arange(m))))/2
    avg=a*leak+(1-a)*si
    assert err<1e-9 and avg>=(1-r)/2-1e-10
    checks.append(dict(case=i,photons=n,levels=m,phase=u,delay=di,lift=si,
                       mixed_mean=avg,order=oi,order_error=err))
save(name+'-trials',checks)
broken=[]
for m in [8,32,128,512,2048]:
    n=32
    x=1e-9
    psi=np.ones(m)/np.sqrt(m)
    # k*pi/16 aliases n=32. Each delay is an exact multiple of the ladder period.
    grid=np.array([direct(psi,n,x,u) for u in np.linspace(0,pi,17)]).mean(axis=0)
    broken.append(dict(levels=m,delay_only=grid[0],shift_only=grid[1],
                       separate_grid=a*grid[0]+(1-a)*grid[1],order_grid=grid[2],
                       order_continuous=.5,failed_converter=direct(psi,0,x,.7)[2]))
    assert grid[2]<1e-12 and abs(grid[1]-1/(2*m))<1e-10
save(name+'-broken',broken)
print('integration',max(v['error'] for v in rows))
print('order',max(v['order_error'] for v in checks))
print('tightest',min(bounds,key=lambda v:v['distance']))
fig,(ax,bx)=figure(name,'One finite delay window and a separate upward shift',(10.8,3.9))
x=np.linspace(0,5,1001)
ax.plot(x,kernel(x),color=blue,lw=2)
ax.axhline(0,color=gray,lw=.8)
ax.axvline(1,ls=':',color=gray)
ax.fill_between(x,kernel(x),0,where=x>=1,color=orange,alpha=.2)
ax.text(1.35,.45,'No positive contribution\nabove the lift rate',fontsize=10)
ax.set(xlabel='Total angular frequency / lift rate',ylabel='Mean signed delay return',ylim=(-.5,1.07))
subset=[v for v in bounds if v['levels']==128 and v['offset']==1e-7]
bx.plot([v['occupation'] for v in subset],[v['guarantee'] for v in subset],'o-',color=orange,label='Ladder optimization')
bx.axhline((1-r)/2,ls='--',color=blue,label='Proved worst case')
bx.set(xscale='log',xlabel='Excitation number, lowest frequency near zero',ylabel='Smallest warning probability')
bx.legend(loc='upper right',fontsize=9)
finish(fig,name)
