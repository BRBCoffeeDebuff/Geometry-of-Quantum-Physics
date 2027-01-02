"""Weight directions by the incident overlap and read one port. No fitted response in the simulator."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.stats import binom
from scipy.special import eval_jacobi
from math import pi,sqrt
rng=np.random.default_rng(69021)
tol=1e-9

def frames(t,p):
    c=np.sqrt(1-t*t)
    n=np.c_[c*np.cos(p),c*np.sin(p),t]
    u=(np.c_[t*np.cos(p),t*np.sin(p),-c]+1j*np.c_[-np.sin(p),np.cos(p),np.zeros_like(p)])/sqrt(2)
    return n,u
def source(n,u,name):
    z=n[:,2]
    if name=='ordinary':return sqrt(.8)*u
    if name=='phase':return sqrt(.8)*np.exp(1j*1.5*z[:,None])*u
    if name=='one':return u[:,2:3]
    if name=='gain':return (.5+.45*z[:,None])*u
    if name=='hidden':return sqrt(.8)*np.exp(5j*(z*(1-z*z))[:,None])*u
    raise ValueError(name)
def fit(n,u,w,name):
    y=source(n,u,name)
    G=np.sum(w*np.sum(abs(y)**2,axis=1))
    B=(y.T*w)@u.conj()
    proj=3*B
    tail=np.sum(w*np.sum(abs(y-u@proj.T)**2,axis=1))
    p=1-tail/G
    assert abs(3*np.linalg.norm(B)**2-G*p)<tol
    return G,p,G*(.5+p/3)
def integral(name,k):
    z,w=np.polynomial.legendre.leggauss(k)
    n,u=frames(np.repeat(z,8),np.tile(np.arange(8)*pi/4,k))
    return fit(n,u,np.repeat(w/16,8),name)
def random(N,method):
    n,u=frames(rng.uniform(-1,1,N),rng.uniform(-pi,pi,N))
    r=rng.uniform(-pi,pi,N)
    v=sqrt(2)*np.real(u*np.exp(-1j*r[:,None]))
    if method=='weighted':z=2*np.sqrt(rng.random(N))-1
    elif method=='uniform':z=rng.uniform(-1,1,N)
    elif method=='right':z=np.zeros(N)
    m=z[:,None]*n+np.sqrt(1-z*z)[:,None]*v
    # Rodrigues rotation of the local frame and incident complex vector.
    K=np.cross(n,m)
    w=u+np.cross(K,u)+np.cross(K,np.cross(K,u))/(1+z[:,None])
    assert max(abs(np.sum(w.conj()*u,axis=1)-(1+z)/2))<tol
    return n,u,m,w
def direct(sample,name,extra=1):
    n,u,m,w=sample
    a=source(n,u,name)
    b=source(m,w,name)*extra
    bright=np.sum(abs(a+b)**2,axis=1)/4
    dark=np.sum(abs(a-b)**2,axis=1)/4
    assert max(bright+dark)<=1+tol
    return bright
N=80000
names=('ordinary','phase','one','gain','hidden')
data=[]
checks=[]
for method in ['weighted','uniform','right']:
    sample=random(N,method)
    for name in names:
        y=direct(sample,name)
        G,p,r=integral(name,80)
        err=max(abs(np.array(integral(name,40))-[G,p,r]))
        assert err<tol
        s=y.std(ddof=1)/sqrt(N)
        if method=='weighted':assert abs(y.mean()-r)<5*s+tol
        data.append(dict(case=name,sampler=method,N=N,mean_gain=G,weight=p,target=r,
                 mean=y.mean(),se=s,refine=err))
    if method=='weighted':
        for phase in [0.,.005,.05,.25,pi/2,pi]:
            y=direct(sample,'ordinary',np.exp(1j*phase))
            a=.4*(1+2*np.cos(phase)/3)
            assert abs(y.mean()-a)<5*y.std()/sqrt(N)+tol
            checks.append(dict(phase=phase,mean=y.mean(),target=a,bias=a-2/3))
save('skydraw-data',data)
save('skydraw-phase',checks)
# All ordered pairs of a discrete isotropic frame, with the diagonal included.
n,u=frames(np.array([0.,0.,0.,0.,1.,-1.]),np.arange(6)*pi/2)
grid=[]
for name in names:
    G,p,r=fit(n,u,np.ones(6)/6,name)
    total=Z=0.
    for i in range(6):
        for j in range(6):
            z=1+n[i]@n[j]
            if z<tol:continue
            z/=36
            v=np.vdot(u[i],u[j])
            y=direct((n[i:i+1],u[i:i+1],n[j:j+1],u[j:j+1]*v.conjugate()/abs(v)),name)
            total+=z*y[0]
            Z+=z
    assert abs(total-r)<tol and abs(Z-1)<tol
    grid.append(dict(case=name,discrete_weight=p,sky_weight=integral(name,80)[1],predicted=r,observed=total))
save('skydraw-grid',grid)
h=[]
for k in [12,32,80,160]:
    x,w=np.polynomial.legendre.leggauss(k)
    for j in [1,2,4,9,31,60,106,203]:
        K=(1+x)/2*eval_jacobi(j-1,0,2,x)
        val=w@((1+x)*K)/2
        if k==160:assert abs(val-(2/3 if j==1 else 0))<tol
        h.append(dict(nodes=k,j=j,overlap=val,target=2/3 if j==1 else 0))
save('skydraw-harmonics',h)
trials=[]
for method,n,cut,lo,hi in [('weighted',5000,3200,.8*(.5+.8/3),2/3),
    ('right short',5000,2975,.59,.60),('right original',300000,178500,.59,.60)]:
    for name,r in [('null',lo+.0015),('ideal',hi-.0015)]:
        risk=binom.sf(cut-1,n,r) if name=='null' else binom.cdf(cut-1,n,r)
        if method!='right short':assert risk<.001
        K=50000
        x=rng.binomial(n,r,K)
        se=sqrt(r*(1-r)/(n*K))
        assert abs(x.mean()/n-r)<5*se
        trials.append(dict(method=method,case=name,N=n,cut=cut,rate=r,risk=risk,batches=K,
                           simulated=x.mean()/n,se=se,reject_fraction=(x>=cut).mean()))
save('skydraw-trials',trials)
fig,(a,b)=figure('skydraw','A distribution of separations reads out the ordinary component',(10.7,4.05))
t=np.linspace(0,pi,241)
a.plot(t*180/pi,(1+np.cos(t))*np.sin(t)*pi/360,label='weighted pairs',color=green)
a.plot(t*180/pi,np.sin(t)*pi/360,label='independent directions',color=blue)
a.set(xlabel='separation (degrees)',ylabel='probability per degree',xticks=[0,45,90,135,180],ylim=(0,.015))
a.legend(fontsize=8)
x=np.linspace(0,1,101)
b.plot(x,.8*(.5+x/3),color=green,label='weighted pairs')
b.fill_between(x,.4*(1-.5*(1-x)+.5*x),.4*(1+.375*(1-x)+.5*x),alpha=.2,color=blue,label='possible at 90 degrees')
b.set(xlabel='fraction in ordinary response',ylabel='bright reports per launch',ylim=(.15,.71))
b.legend(fontsize=8,loc='lower right')
finish(fig,'skydraw')
