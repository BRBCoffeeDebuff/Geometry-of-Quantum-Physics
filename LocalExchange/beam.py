"""Minimize joint normalized time over the common trial function and linewidth."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.optimize import brentq,minimize_scalar
from scipy.linalg import eigh
from scipy.integrate import solve_ivp
from numpy.polynomial import Legendre as L
from numpy.polynomial.legendre import leggauss
pi=np.pi
def p_of(q):
    return brentq(lambda p:p*np.tan(p/2)+q*np.tanh(q/2),pi+1.e-9,2*pi,xtol=1.e-14)
def deriv(q):
    p=p_of(q)
    rate=-(np.tanh(q/2)+q/2/np.cosh(q/2)**2)/(np.tan(p/2)+p/2/np.cos(p/2)**2)
    s=q/p
    return s*(s*s-3)/(3*s*s-1)+rate
def S(q):
    p=p_of(q)
    return (p*p+q*q)/np.sqrt(2*(q*q-p*p))
q=brentq(deriv,5.,18.,xtol=1.e-14)
p=p_of(q)
rho=(q*q-p*p)/2
exact=S(q)
print('q,p,tension,time',q,p,2*rho,exact)
def beam(x):
    r=np.cos(p/2)/np.cosh(q/2)
    return (np.cos(p*x)-r*np.cosh(q*x),-p*np.sin(p*x)-q*r*np.sinh(q*x),
            -p*p*np.cos(p*x)-q*q*r*np.cosh(q*x))
def smooth(eps):
    def evaluate(x):
        u,d,dd=beam(x)
        t=np.maximum(0,1-(.5-abs(x))/eps)
        m=1-t**3;b=-3*t**2*np.sign(x)/eps
        return (m*u,m*d+b*u,m*dd+2*b*d-6*t*u/eps**2)
    return evaluate
def sine(n):
    def evaluate(x):
        s=np.cos(pi*x)
        return s**n,-n*pi*np.sin(pi*x)*s**(n-1),n*pi*pi*((n-1)*s**(n-2)-n*s**n)
    return evaluate
def tilt(x):
    u,d,dd=beam(x)
    return np.exp(2j*x)*np.array([u,d+2j*u,dd+4j*d-4*u])
# Independent Ritz family in the clamped polynomial space on [-1,1]
grid,ww=leggauss(96)
ritz=[]
for N in [1,3,5,7,9,11,13]:
    polys=[L([2/3,0,-2/3])**2*L.basis(j) for j in range(N)]
    gram=[]
    for order in range(3):
        Y=np.stack([P.deriv(order)(grid)*2**order for P in polys])
        gram.append((Y*ww)@Y.T)
    a,b,c=gram
    def value(x):
        return np.sqrt(eigh(c/x+2*b+x*a,a,eigvals_only=True,subset_by_index=[0,0])[0])
    res=minimize_scalar(value,bounds=(2.,100.),method='bounded')
    assert res.success
    ritz.append(dict(size=N,trial=res.x,S=res.fun,gap=res.fun-exact))
assert abs(ritz[-1]['gap'])<1.e-8
save('beam-ritz',ritz)
def design(fun,edges,delta):
    W=np.zeros(3)
    for l,r in zip(edges,edges[1:]):
        pts=(l+r)/2+grid*(r-l)/2
        Y=np.array(fun(pts))
        W+=abs(Y)**2@ww*((r-l)/2)
    A=W[1]/W[0];B=W[2]/W[0]
    duration=np.sqrt(2*(A+np.sqrt(B)))/delta
    k=np.sqrt((np.sqrt(B)-A)/2)/duration
    norm=np.sqrt(8*k*k*(delta/2)**2*duration*W[0])
    return duration,k,norm,A,B
def check(name,fun,edges,delta=1.,offset=0.,error=0.):
    T,k,norm,A,B=design(fun,edges,delta)
    a=delta/2
    def waves(x):
        u,d,dd=fun(x)
        return ((dd/T**2+2*k*d/T+(k*k+a*a)*u)/norm,
                (dd/T**2+(a*a-k*k+2j*k*a)*u)/norm)
    def rhs(t,z):
        f,y0=waves(t/T-.5)
        K=k+error
        dz=-(K+1j*(det+offset))*z[:2]+np.sqrt(2*K)*f
        y=f-np.sqrt(2*K)*z[:2]
        return np.r_[dz,np.conj(y[0])*y[1],abs(z[:2])**2,
                     np.conj(y0)*y,abs(f)**2]
    det=np.array([a,-a])
    z=np.zeros(8,complex)
    peak=0.
    for l,r in zip(edges,edges[1:]):
        sol=solve_ivp(rhs,[(l+.5)*T,(r+.5)*T],z,method='DOP853',atol=3.e-14,rtol=1.e-12,dense_output=True)
        assert sol.success
        peak=max(peak,np.max(abs(sol.sol(np.linspace((l+.5)*T,(r+.5)*T,1201))[:2])**2))
        z=sol.y[:,-1]
    if not offset and not error:
        assert max(abs(z[0]),abs(z[1]),abs(z[2]),abs(z[7]-1),
                   abs(z[3]+z[4]-1/k),abs(abs(z[5])**2-1),abs(z[6]))<1.e-8
    return dict(shape=name,delta=delta,T=T,k=k,A=A,B=B,final=max(abs(z[:2]))**2,
                overlap=abs(z[2]),low=abs(z[5])**2,high=abs(z[6])**2,mean_area=(z[3]+z[4]).real/2,
                peak_est=peak,edge=abs(waves(-.5)[0]),norm=z[-1].real)
edge=[-.5,.5]
rows=[check('beam',beam,edge),check('rescale',beam,edge,2.),check('complex',tilt,edge),
      check('detuning error',beam,edge,offset=.05),check('width error',beam,edge,error=.03)]
for n in [2,3,4]:
    rows.append(check('sine'+str(n),sine(n),edge))
for ep in [.1,.05,.02,.01,.005,.002,.001]:
    rows.append(check('smoothed'+str(ep),smooth(ep),[-.5,-.5+ep,.5-ep,.5]))
assert abs(rows[0]['T']-exact)<1.e-8
save('beam-data',rows)
fig,(a,b)=figure('beam','How much time does shaping the incident pulse save?',size=(10.4,3.75))
xx=np.linspace(-.5,.5,601)
curves=[dict(x=x) for x in xx]
for label,fun,color,ls,ends in [('Minimum',beam,blue,'-',edge),('Squared sine',sine(2),orange,'--',edge),
                             ('Smooth edge',smooth(.02),green,':',[-.5,-.48,.48,.5])]:
    T,k,norm,_,_=design(fun,ends,1.)
    u,d,dd=fun(xx)
    f=(dd/T**2+2*k*d/T+(k*k+.25)*u)/norm
    a.plot(xx+.5,f,color=color,ls=ls,label=label)
    for row,y in zip(curves,f):row[label]=y
save('beam-series',curves)
a.set(xlabel='Fraction of pulse duration',ylabel='Incident amplitude')
a.legend(fontsize=8,loc='upper center',ncol=3)
a.set_ylim(-.17,1.14)
shapes=[0,5,6,7,10]
y=np.arange(len(shapes))
b.barh(y,[rows[j]['T'] for j in shapes],color=[blue,orange,gray,gray,green])
b.set_yticks(y,['Minimum','Squared sine','Cubed sine','Fourth power','Smooth edge'])
b.set(xlabel='Duration × frequency separation',xlim=(0,13.4))
b.invert_yaxis()
for i,j in enumerate(shapes):
    t=rows[j]['T']
    b.text(t+.12,i,f'{t:.3f}',va='center',fontsize=8)
finish(fig,'beam')
print(rows[0])
