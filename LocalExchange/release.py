"""Test a finite lag version of spectral escape, including a continuous spectrum."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import expm,eigh_tridiagonal
from scipy.integrate import quad
from scipy.special import jv
from scipy.stats import semicircular
rng=np.random.default_rng(621228)
data,tests,refine,errors=[],[],[],[]
def A(t): return jv(0,2*t)+jv(2,2*t)
def exact(t,n):
    return (-1j)**n*(jv(n,2*t)+jv(n+2,2*t))
def sine(t,u,n):
    # Continuous sine transform of a truncated analytic half-line wave.
    j=np.arange(1,n+1)
    z=exact(t,j)
    def density(x): return 2/np.pi*abs(z@np.sin(j*x))**2
    f=lambda x:density(x)*np.cos(2*u*np.cos(x))
    val,err=quad(f,0,np.pi,limit=300,epsabs=1.e-11,epsrel=1.e-11)
    return val,err
def chain(n,t,u):
    E,V=eigh_tridiagonal(np.zeros(n+1),np.ones(n))
    z=V@(V[0,:]*np.exp(-1j*t*E))
    b,w=eigh_tridiagonal(np.zeros(n),np.ones(n-1))
    prob=abs(w.T@z[1:])**2
    return z,b,prob,prob@np.exp(-1j*u*b)
for t in [2.,8.,20.,40.]:
    u=2.
    for n in [8,16,32,64,128,256]:
        z,b,w,S=chain(n,t,u)
        v,e=sine(t,u,n)
        refine.append(dict(time=t,n=n,finite=S.real,sine=v,quad_error=e,
                           discrepancy=abs(S-v),source_error=abs(z[0]-A(t))))
    assert abs(S-v)<1.e-9 and abs(z[0]-A(t))<1.e-9
for t in np.linspace(.25,40,160):
    u=2.
    z,b,w,S=chain(192,t,u)
    sincerror=abs(S-A(u))
    avg=quad(lambda s:A(s)**2,t,t+u,epsabs=1.e-12)[0]/u
    bound=abs(A(t)*A(t+u))+u*np.sqrt((1-A(t)**2)*avg)
    assert sincerror<=bound+1.e-9
    # Kolmogorov distance of the finite approximation to the full continuous law.
    cum=w.cumsum()
    target=semicircular.cdf(b/2)
    ks=max(max(abs(cum-target)),max(abs(cum-w-target)))
    data.append(dict(time=t,source=abs(z[0])**2,first_three=np.linalg.norm(z[1:4])**2,
                     outgoing=w.sum(),second=w@(b*b),receiver=S.real,lag=A(u),lag_error=sincerror,
                     average_return=avg,return_bound=bound,cdf_discrepancy=ks))
for n in [2,4,8,12]:
    slack,defect=[],[]
    for j in range(80):
        H=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
        H=(H+H.conj().T)/(2*np.sqrt(n))
        H[0,0]=0.
        k=np.linalg.norm(H[1:,0])
        t,u=rng.uniform(0.,7.),rng.uniform(.01,4.)
        f=expm(-1j*t*H)[:,0]
        V=expm(-1j*u*H)
        R=expm(-1j*u*H[1:,1:])
        S=np.vdot(f[1:],R@f[1:])
        a=f[0]
        ap=(V@f)[0]
        lag=V[0,0]
        E,O=np.linalg.eigh(H)
        mass=abs(O[0,:])**2
        # Quadrature for the exact complex Duhamel correction and late probability.
        b,W=np.linalg.eigh(H[1:,1:])
        h=(f[1:].conj()@W)*(W.conj().T@H[1:,0])
        amp=lambda s:mass@np.exp(-1j*(t+s)*E)
        integrand=lambda s:(h@np.exp(-1j*(u-s)*b))*amp(s)
        corr=quad(integrand,0,u,complex_func=True,epsabs=1.e-12)[0]
        avg=quad(lambda s:abs(amp(s))**2,0,u,epsabs=1.e-12)[0]/u
        defect.append(abs(S-(lag-np.conj(a)*ap+1j*corr)))
        slack.append(abs(a*ap)+k*u*np.sqrt(max(0.,1-abs(a)**2)*avg)-abs(S-lag))
    assert max(defect)<1.e-9 and min(slack)>-1.e-9
    tests.append(dict(dimension=n,cases=80,maximum_error=max(defect),minimum_slack=min(slack)))
for name,t,lag in [('chain',20.,2.),('resonant pair',np.pi/2,2.)]:
    if name=='chain':
        f=A
        z,b,w,S=chain(192,t,lag)
        S=S.real
    else:
        f=np.cos
        S=1.
    v0,v1=f(t)**2,f(t+lag)**2
    avg=quad(lambda r:f(r)**2,t,t+lag)[0]/lag
    rhs=np.sqrt(v0*v1)+lag*np.sqrt((1-v0)*avg)
    upper=np.sqrt((v0+.03)*(v1+.03))+lag*np.sqrt(avg+.03)
    oneupper=np.hypot(abs(S)+.055,.055)
    errors.append(dict(case=name,lag=f(lag),receiver=S,p0=v0,p1=v1,average=avg,
                       bound=rhs,upper_bound=upper,lag_high=np.hypot(abs(f(lag))+.055,.055),
                       receiver_high=oneupper,departure_low=1-v0-.03))
save("release-data",data)
save("release-tests",tests)
save("release-steps",refine)
save("release-probes",errors)
fig,(a,b)=figure("release","What is still visible after the pulse leaves?",size=(10.,3.8))
t=[x["time"] for x in data]
for key,name,col in [('outgoing','Anywhere beyond the source',blue),('first_three','First three receiver sites',orange)]:
    a.plot(t,[r[key] for r in data],label=name,color=col)
a.set(xlabel="Time in inverse hopping units",ylabel="Probability",title="A local reading fades")
a.legend(fontsize=8)
b.plot(t,[r["receiver"] for r in data],color=green,label="Receiver energy phase")
b.axhline(A(2),ls=":",color=orange,label="Source amplitude at lag 2")
b.set(title="The energy spectrum remembers the source",ylabel="Real part of complex average",xlabel="Time in inverse hopping units")
b.legend(fontsize=8)
finish(fig,'release')
print(errors[0])
