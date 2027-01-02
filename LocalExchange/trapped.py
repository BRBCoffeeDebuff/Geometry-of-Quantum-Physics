"""Time-domain vs spectral-kernel return. Energies and times in K=hbar=1 units."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import expm,null_space
from scipy.optimize import brentq
from scipy.integrate import quad
from scipy.special import jv
rng=np.random.default_rng(621109)
def lower(gap): return (1+gap/np.hypot(2,gap))/2
def random_delay(f,T):
    return quad(lambda t:2*(T-t)*f(t)/(T*T),0,T,epsabs=2.e-12,epsrel=2.e-12,limit=1200)[0]
def kernel(E,w,T):
    return w@np.sinc((E[:,None]-E[None,:])*T/(2*np.pi))**2@w
def chain(t):
    return (jv(0,2*t)+jv(2,2*t))**2
def pair(t,d):
    return 1-4*np.sin(np.hypot(2,d)*t/2)**2/(4+d*d)
def band(gap,n,eps):
    # Negative atom and n equal masses at midpoints of an interval above zero.
    # Keep variance exactly one. A conservative sufficient condition on B is checked below.
    p=lower(gap)+(1-lower(gap))*eps
    rad=.25*eps
    offset=rad*((2*np.arange(n)+1)/n-1)
    mean=np.sqrt(p/(1-p)*(1-(1-p)*np.mean(offset**2)))
    lam=mean*(1-p)/p
    E=np.r_[-lam,mean+offset]
    w=np.r_[p,np.full(n,(1-p)/n)]
    assert p*(mean-rad)-(1-p)*lam>=gap
    assert abs(w@E)<1.e-12 and abs(w@(E*E)-1)<1.e-12
    return E,w
data,tests,checks,series=[],[],[],[]
for T in [10.,40.,80.,160.]:
    for label,fun in [('resonant',lambda t:pair(t,0)),('gap one',lambda t:pair(t,1)),
                      ('signed chain',chain),('narrow band',None)]:
        if fun is None:
            E,w=band(0.,96,.18)
            fun=lambda t:abs(w@np.exp(-1j*t*E))**2
        if label=='signed chain':
            j=np.arange(1,513)
            E=2*np.cos(j*np.pi/513)
            w=2*np.sin(j*np.pi/513)**2/513
        elif label!='narrow band':
            d=float(label=='gap one')
            E=np.array([0.,np.hypot(2,d)])
            w=np.array([lower(d),1-lower(d)])
        a=random_delay(fun,T)
        b=kernel(E,w,T)
        assert abs(a-b)<1.e-9
        if label!='signed chain': assert a>=.25-1.e-9
        tests.append(dict(case=label,span=T,integral=a,kernel=b,difference=abs(a-b),at_half_pi=fun(np.pi/2)))
for gap in (0.,1.,2.):
    for eps in [.5,.15,.05,.01,.002]:
        n=100
        E,w=band(gap,n,eps)
        v=np.sqrt(w)
        Q=null_space(v[None,:])
        B=Q.T@(E[:,None]*Q)
        g=Q.T@(E*v)
        assert np.linalg.eigvalsh(B)[0]>=gap-1.e-9 and abs(np.linalg.norm(g)-1)<1.e-9
        T=2*np.pi/(E[2]-E[1])
        series.append(dict(gap=gap,eps=eps,weight=w[0],edge=np.linalg.eigvalsh(B)[0],limit=lower(gap)**2,
                           time_average=w@w,continuum_average=w[0]**2,span=T,finite_average=kernel(E,w,T)))
    for n in (2,5,12,25):
        worst=0.
        for j in range(80):
            x=rng.exponential(1.,n)+gap
            g=rng.normal(size=n)+1j*rng.normal(size=n)
            g/=np.linalg.norm(g)
            lam=brentq(lambda l:l-sum(abs(g)**2/(l+x)),0.,2.,xtol=1.e-14)
            p=1/(1+sum(abs(g)**2/(x+lam)**2))
            H=np.diag(np.r_[0.,x]).astype(complex)
            H[1:,0]=g
            H[0,1:]=g.conj()
            eig,V=np.linalg.eigh(H)
            w=abs(V[0,:])**2
            t=rng.uniform(0,100)
            P=abs(expm(-1j*t*H)[0,0])**2
            worst=max(worst,abs(eig[0]+lam),abs(p-w[0]),abs(P-abs(w@np.exp(-1j*t*eig))**2))
            assert p>=lower(gap)-1.e-9 and P>=(2*p-1)**2-1.e-9
            assert kernel(eig,w,t)>=p*p-1.e-9
        assert worst<1.e-9
        checks.append(dict(gap=gap,receiver=n,random=80,worst=worst))

for T in np.linspace(1.,80.,160):
    data.append(dict(span=T,resonant=random_delay(lambda t:pair(t,0),T),
                     gap_one=random_delay(lambda t:pair(t,1),T),chain=random_delay(chain,T)))
# Exact signed-chain limit vs finite approximants with increasing observation range.
approx=[]
for T in [80.,160.]:
    target=random_delay(chain,T)
    for n in (8,16,32,64,128,256,512):
        j=np.arange(1,n+1)
        E=2*np.cos(j*np.pi/(n+1))
        w=2*np.sin(j*np.pi/(n+1))**2/(n+1)
        y=kernel(E,w,T)
        approx.append(dict(span=T,n=n,finite=y,infinite=target,error=abs(y-target),finite_long_time=w@w))
    assert abs(y-target)<1.e-9
save('trapped-data',data)
save('trapped-tests',tests)
save('trapped-sharp',series)
save('trapped-random',checks)
save('trapped-chain',approx)
fig,(a,b)=figure('trapped','An empty source at one instant can still retain a large return',size=(10.,3.7))
t=np.linspace(0.,10.,501)
for name,label,col,fun in [('resonant','Equal energies',blue,lambda t:pair(t,0)),
                            ('gap_one','One-unit gap',orange,lambda t:pair(t,1)),
                            ('chain','Band on both sides',green,chain)]:
    a.plot(t,fun(t),color=col,label=label)
    b.plot([x['span'] for x in data],[x[name] for x in data],color=col)
a.set(xlabel='Time',ylabel='Source return probability',title='One chosen time',ylim=(-.02,1.04))
b.axhline(.25,ls=':',color=gray)
b.text(26,.28,'One-sided lower bound',fontsize=9)
b.set(xlabel='Delay range',ylabel='Mean return probability',title='Difference of two random times',ylim=(-.02,1.04))
b.legend(*a.get_legend_handles_labels(),fontsize=8,ncols=1,loc="upper right")
finish(fig,'trapped')
print(tests[10])
