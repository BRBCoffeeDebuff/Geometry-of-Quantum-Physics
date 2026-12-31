"""Direction scan of one circular polarization and a fixed linear receiver."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.stats import binom
from math import sqrt,exp
rng=np.random.default_rng(69018)
tol=1e-9
pi=np.pi

def sphere(N):
    z=1-2*(.5+np.arange(N))/N
    phi=pi*(3-np.sqrt(5))*np.arange(N)
    r=np.sqrt(1-z*z)
    return np.c_[r*np.cos(phi),r*np.sin(phi),z]

def frame(n,h=1):
    t=np.eye(3)[np.argmin(abs(n),axis=1)]
    a=np.cross(n,t)
    a=a/np.linalg.norm(a,axis=1)[:,None]
    return (a+1j*h*np.cross(n,a))/sqrt(2)

def projectors(n):
    x,y,z=n.T
    K=np.zeros((len(n),3,3))
    K[:,0,1],K[:,0,2],K[:,1,2]=-z,y,-x
    return (np.eye(3)-n[:,:,None]*n[:,None,:]+1j*(K-K.transpose(0,2,1)))/2

def gain(A,e):
    return np.sum(abs(e@A.T)**2,axis=1)
basis=np.eye(3)
axes=np.vstack([basis,(basis+basis[[1,2,0]])/sqrt(2)])
def scan(M):
    return np.array([np.einsum('nij,ji->n',projectors(s*axes),M).real for s in (1,-1)])
def recover(z):
    f=z.mean(0)
    g=(z[0]-z[1])/2
    M=np.diag(f[:3].sum()-2*f[:3]).astype(complex)
    for i,j,k in [(0,1,2),(1,2,0),(2,0,1)]:
        M[i,j]=f[i]+f[j]-2*f[i+3]-1j*g[k]
        M[j,i]=M[i,j].conjugate()
    return M

def canonical(A):
    u=np.linalg.svd(A,full_matrices=True)[2][-1].conj()
    u*=np.exp(-.5j*np.angle(u@u))
    x=u.real/np.linalg.norm(u.real)
    y=u.imag/np.linalg.norm(u.imag)
    assert abs(x@y)<tol
    z=np.cross(x,y)
    return np.array([x,y,z,-x,-y,-z])

def random(r):
    A=rng.normal(size=(r,3))+1j*rng.normal(size=(r,3))
    return A/np.linalg.norm(A,2)
checks=[]
F=frame(sphere(1200))
for r in [1,2,3]:
    rr=[]
    for _ in range(240):
        A=random(r)
        M=A.conj().T@A
        x=scan(M)
        y=np.r_[gain(A,frame(axes)),gain(A,frame(-axes))]
        error=max(abs(x.ravel()-y).max(),np.max(abs(M-recover(x))),
           np.max(abs(y[:6]-gain(A,frame(-axes,-1)))))
        assert error<tol
        h=gain(A,F)
        ratio=h.min()/h.max()
        if r==2:
            rates=gain(A,frame(canonical(A)))
            assert rates.min()/rates.max()<=.5+tol
            ratio=min(ratio,rates.min()/rates.max())
        if r<3:assert abs(x-.65).max()>=.65/(3+2*sqrt(17))-tol
        rr.append([error,ratio,abs(x-.65).max()])
    checks.append(dict(rank=r,N=len(rr),error=max(t[0] for t in rr),
         largest_sampled_ratio=max(t[1] for t in rr),closest_scan=min(t[2] for t in rr)))
save('skyport-checks',checks)
sets={'one linear':np.array([[0.,0.,1.]]),
      'one circular':np.array([[1.,-1j,0.]])/sqrt(2),
      'two linear':np.eye(3)[:2],
      'two complex':random(2),
      'three linear':np.eye(3)*sqrt(.65)}
rows=[]
for name,A in sets.items():
    for N in (100,1000,10000,100000):
        n=sphere(N)
        p=gain(A,frame(n))
        rows.append(dict(case=name,N=N,minimum=min(p),maximum=max(p),ratio=min(p)/max(p),mean=p.mean()))
save('skyport-data',rows)
ref=[]
for name,A in sets.items():
    s=scan(A.conj().T@A)
    for k,n in enumerate(axes):
        ref.append(dict(case=name,x=n[0],y=n[1],z=n[2],forward=s[0,k],backward=s[1,k]))
save('skyport-scan',ref)
# Direction-sensitive two-output control. Check range and output orthogonality.
control=[]
n=sphere(400)
x=frame(n)
xy=x[:,:2]
v=xy/np.linalg.norm(xy,axis=1)[:,None]
for i,p in enumerate(v[:12]):
    # Invert the circular-component ratio on the direction sphere.
    # Use circular coordinates, e_+ = (1,i,0)/sqrt(2).
    circ=np.array([[1,1j],[1,-1j]])/sqrt(2)
    target=np.array([-p[1].conjugate(),p[0].conjugate()])
    c=circ.conj()@target
    # for u=(e_theta+i e_phi)/sqrt(2), c_minus/c_plus = -exp(2i phi)*tan(theta/2)^2
    phi=.5*np.angle(-c[1]/c[0])
    theta=2*np.arctan(sqrt(abs(c[1]/c[0])))
    m=np.array([[np.sin(theta)*np.cos(phi),np.sin(theta)*np.sin(phi),np.cos(theta)]])
    w=frame(m)[0,:2]
    w/=np.linalg.norm(w)
    overlap=abs(np.vdot(p,w))**2
    assert overlap<tol
    control.append(dict(index=i,raw_gain=np.vdot(xy[i],xy[i]).real,
                         gain=np.vdot(p,p).real,orthogonal_overlap=overlap))
save('skyport-control',control)
N=12000
k=.65/(3+2*sqrt(17))
bound=exp(-2*N*(k-.03-.005)**2)
miss=24*exp(-2*N*.025**2)
assert max(bound,miss)<.001
results=[]
for name,x in [('closest direction',np.array([.65-k+.005])),
               ('flat',np.full(12,.655)),('two dipoles',scan(np.diag([.85,.85,0])).ravel())]:
    K=30000
    z=rng.binomial(N,x,(K,len(x)))
    se=np.sqrt(x*(1-x)/(N*K))
    assert np.all(abs(z.mean(0)/N-x)<5*se)
    passed=((z>=7440)&(z<=8160)).all(1).mean()
    # tail on either side. For the closest direction this is a conservative stress point.
    low=binom.cdf(7439,N,x)
    high=binom.sf(8160,N,x)
    success=np.prod(1-low-high)
    risk=success if name!='flat' else -np.expm1(np.log1p(-low-high).sum())
    results.append(dict(case=name,settings=len(x),N=N,batches=K,
       simulated_pass=passed,risk=risk if risk>0 else 'below floating range',bound=miss if name=='flat' else bound))
save('skyport-trials',results)
fig,(a,b)=figure('skyport','One visible signal can collect several independent amplitudes',(10.5,3.9))
t=np.linspace(0,pi,361)
v=frame(np.c_[np.sin(t),np.zeros_like(t),np.cos(t)])
for (lab,col) in [('one circular',orange),('two linear',blue),('three linear',green)]:
    a.plot(t*180/pi,gain(sets[lab],v),label=lab,color=col)
a.set(xlabel='direction from north (degrees)',ylabel='gain for circular input',xticks=[0,45,90,135,180],ylim=(-.03,1.04))
a.legend(fontsize=8,loc='lower left')
for (lab,col) in [('one circular',orange),('two linear',blue),('three linear',green)]:
    x=scan(sets[lab].conj().T@sets[lab]).ravel()
    b.plot(np.arange(12)+1,x,'o',ms=5,color=col,label=lab)
b.axhspan(.62,.68,color=green,alpha=.14)
b.set(xticks=np.arange(12)+1,xlabel='calibrated illumination setting',ylabel='fraction reaching the common output',ylim=(-.03,1.04))
finish(fig,'skyport')
