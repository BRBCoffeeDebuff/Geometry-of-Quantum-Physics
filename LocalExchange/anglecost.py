"""Energy instead of a dimension in a conditional entropy slope test."""
from common import np, save, figure, finish, blue, green, orange, gray
from scipy.special import polygamma, xlogy
from scipy.linalg import expm
from math import comb
name='anglecost'
rng=np.random.default_rng(8315)


def slope(h):
    k=1+h
    return 6*np.arccosh(((h+k)**2*polygamma(1,k))**(1/3))


def budget(h,angle):
    return angle*slope(h/np.cos(angle/2)**2)


def marginal(t,d,m):
    a=t.reshape(d,m,-1)
    return np.einsum('ije,ike->jk',a,a.conj())


def stats(a):
    p,v=np.linalg.eigh(a)
    ok=p>1e-14
    return p[ok],v[:,ok],-xlogy(p[ok],p[ok]).sum()


def cond(t,d,m):
    return stats(t@t.conj().T)[2]-stats(marginal(t,d,m))[2]


def rand(shape):
    t=rng.normal(size=shape)+1j*rng.normal(size=shape)
    return t/np.linalg.norm(t)


def test(d,m,h):
    z=rand((d*m,d*m+3))
    w=rand(z.shape)
    w-=z*np.vdot(z,w)
    w/=np.linalg.norm(w)
    p,v,_=stats(z@z.conj().T)
    q,u,_=stats(marginal(z,d,m))
    L=(v*np.log(p))@v.conj().T-np.kron(np.eye(d),(u*np.log(q))@u.conj().T)
    deriv=-2*np.vdot(w,L@z).real
    arc=lambda t: np.cos(t)*z+np.sin(t)*w
    est=(cond(arc(h),d,m)-cond(arc(-h),d,m))/(2*h)
    # Separately resolve both exponential moments in each number sector.
    amp=np.einsum('ij,kil->kjl',u.conj(),v.reshape(d,m,-1))
    wt=abs(amp)**2*p
    logratio=np.log(p[None,:]/q[:,None])
    second=np.sum(wt*logratio**2)
    moment=np.sum(wt*np.cosh(logratio),axis=(1,2))
    err=abs(second-np.linalg.norm(L@z)**2)
    mean=np.arange(d)@wt.sum((1,2))
    assert err<1e-9 and moment.max()<1+1e-9
    assert abs(deriv)<slope(mean) and abs(deriv-est)<1e-6
    return dict(levels=d,memory=m,energy=mean,step=h,analytic=deriv,difference=est,
                error=abs(deriv-est),spectral_error=err,largest_cosh=moment.max(),
                bound=slope(mean),number_resolved=2*np.sqrt(np.sum(
                 wt.sum((1,2))*np.arccosh(1/wt.sum((1,2)))**2)))


def sp(d,a):
    k=np.arange(1,d)
    m=np.diag(np.sqrt(k*(d-k)),-1)
    return expm(np.arcsin(np.sqrt(a))*(m-m.T))


def lamp(x,eps):
    # Random joint memory, bright beam and exactly 0 or 1 extra dark photon.
    # Compare R versus the accessible output of a second splitter on B.
    d,m=6,3
    a=x/(1+x)
    c=np.zeros((d,d,m),complex)
    for j,p in enumerate([1-eps,eps]):
        c[j,:d-1,:]=np.sqrt(p)*rand((d-1,m))
    t=np.zeros_like(c)
    for n in range(d):
        j=np.arange(n+1)
        t[j,n-j,:]=sp(n+1,a)@c[j,n-j,:]
    ref=t.transpose(0,2,1).reshape(d*m,d)
    back=np.zeros((d,m,d,d),complex)
    for j in range(d):
        for lose in range(j+1):
            back[j-lose,:,:,lose]=np.sqrt(comb(j,lose)*(1-x)**lose*x**(j-lose))*t[:,j,:].T
    back=back.reshape(d*m,-1)
    energy=lambda v:np.arange(d)@(abs(v.reshape(d,-1))**2).sum(1)
    h=max(energy(ref),energy(back))
    angle=np.arccos(np.clip(np.linalg.svd(ref.conj().T@back,compute_uv=False).sum(),0,1))
    cap=2*np.arcsin(np.sqrt((1+x)*eps/2))
    gap=abs(cond(ref,d,m)-cond(back,d,m))
    assert angle<cap+1e-7 and gap<=budget(h,angle)+1e-9
    return dict(x=x,lit=eps,mean_cap=h,angle=angle,cap=cap,entropy_gap=gap,
                budget=budget(h,cap))


def g(t):
    return xlogy(1+t,1+t)-xlogy(t,t)


def thermal(t,h):
    # A thermal square-root vector parametrized by squeezing t, unit speed.
    n=np.sinh(t)**2
    exact=2*np.sqrt(n*(1+n))*np.log1p(1/n)
    est=(g(np.sinh(t+h)**2)-g(np.sinh(t-h)**2))/(2*h)
    assert abs(est-exact)<1e-6
    return dict(energy=n,increment=h,exact=exact,measured=est,naive=2*np.arccosh(1+n),
                rigorous=slope(n))


cases=[test(d,m,1e-5) for d,m in [(2,4),(4,2),(5,7),(12,3),(3,18)] for _ in range(16)]
save(name+"-data",cases)
save(name+"-lamp",[lamp(x,e) for x in (.5,.25,2/3) for e in [0,1e-9,1e-6,.001,.1]])
temp=[thermal(np.arcsinh(np.sqrt(n)),h) for h in (1e-6,1e-7)
      for n in [1e-5,.001,.01,.1,1,10,100]]
save(name+"-thermal",temp)
assert temp[2]['exact']>temp[2]['naive']

rows=[]
for d in [2,4,16,256,10000,1000000]:
    # The memory labels two distinct preparations of a uniform number law.
    for h in [.05,.005,1e-5]:
        gap=2*np.sin(h)*np.log(d)
        H=(d-1)/2
        rows.append(dict(levels=d,mean=H,angle=h,gap=gap,ratio=gap/h,
                         finite=2*np.arccosh(d),effective=slope(H/np.cos(h/2)**2)))
        assert gap<=budget(H,h)
save(name+"-flag",rows)
def clipped(h,angle):
    k=np.ceil(h/angle**2)+1
    z=h/k
    err=-xlogy(z,z)-xlogy(1-z,1-z)+z*g(h/z)
    return 2*(err+angle*np.arccosh(1+k))


trials=[]
for x in [.5,.25,2/3]:
    for n in [100000,10000000,1000000000]:
        eta=.90
        eps=-np.expm1(np.log(.01)/n)/eta
        angle=2*np.arcsin(np.sqrt((1+x)*eps/2))
        trials.append(dict(x=x,launches=n,missed=1-eta,zero_click_upper=eps,
                      angle=angle,nats=budget(x/(1-x),angle),clipped=clipped(x/(1-x),angle),size=(1-eta*eps)**n))
save(name+"-trials",trials)
fig,(ax,ay)=figure(name,'How far can the uncertainty move per radian?',(10.5,4))
n=np.geomspace(1.e-4,1.5e6,450)
ax.semilogx(n,slope(n),c=blue,label='Energy bound')
ax.semilogx(n,2*np.log(1+2*n),c=orange,label='Flagged pair at integer dimension')
ax.semilogx(n,2*np.sqrt(n*(1+n))*np.log1p(1/n),c=green,label='Thermal beam')
ax.set(xlabel='Mean photon number',ylabel='Nats per radian',title='No fixed slope works at all energies')
ax.legend(fontsize=9)
ns=np.geomspace(1e-5,.5,300)
ay.loglog(ns,2*np.sqrt(ns*(1+ns))*np.log1p(1/ns),c=green,label='Slope along thermal family')
ay.loglog(ns,2*np.arccosh(1+ns),c=orange,label='Replace dimension by 1 + mean')
ay.set(title='A shortcut fails at low energy',xlabel='Mean photon number',ylabel='Nats per radian')
ay.legend(fontsize=9)
for a in ax,ay:
    a.grid(alpha=.18)
finish(fig,name)
