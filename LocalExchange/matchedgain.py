"""Matched squared gain densities for the programmed return test."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.special import ndtr,eval_hermitenorm,factorial,roots_hermitenorm
from scipy.integrate import quad
name="matchedgain"
rng=np.random.default_rng(72011)
def phi(x):
    return np.exp(-x*x/2)/np.sqrt(2*np.pi)
def envelope(v,r):
    t=(1+v)**(-.5)
    return 2*phi(t)*eval_hermitenorm(2*r-1,t)*(v/(1+v))**r/np.sqrt(factorial(2*r))
def integral(v,r):
    def func(x):
        h=ndtr(np.sqrt(v)*x-1.)+ndtr(-np.sqrt(v)*x-1.)
        return h*phi(x)*eval_hermitenorm(2*r,x)/np.sqrt(factorial(2*r))
    return 2*quad(func,0.,13.,points=[.01,.1,1.],epsabs=1.e-13)[0]
for r in range(1,7):
    for v in [.01,1.,3.,300.]:
        assert abs(integral(v,r)-envelope(v,r))<1.e-10
def gram(x,y):
    return np.exp(-2.*(x[:,None]-y)**2)
j=np.arange(3)
R=np.linalg.cholesky(gram(j,j)).T
x,y,z=R.T
a=x@z
b=x@y
A=.5*(np.outer(x,z)+np.outer(z,x))-a*np.outer(y,y)
eig,V=np.linalg.eigh(A)
assert eig[0]<eig[1]<0<eig[2]
lam=eig[2]
c=(1+a)/2
d=(1-a)/2
assert abs(lam-(c-a+np.sqrt((c+a)**2-4*a*b*b))/2)<1.e-13
plus=V[:,2]
mix=(V[:,:2]*(-eig[:2]/lam))@V[:,:2].T
minus=V[:,0]*np.sqrt(-eig[0]/lam)+1j*V[:,1]*np.sqrt(-eig[1]/lam)
assert np.linalg.norm(mix-np.outer(minus,minus.conj()).real)<1.e-13
assert np.linalg.norm(np.outer(plus,plus)-mix-A/lam)<1.e-12

def scale(p):
    return np.linalg.solve(R,p)*np.exp(-np.array([0.,2.,12.]))
def poly(p):
    return np.convolve(scale(p),scale(p).conj()).real
assert np.max(abs(poly(plus)-poly(minus)))<1.e-12
assert abs(plus@minus)<1.e-12
def simple(t):
    N=np.sqrt(1+t*t+2*t*a)
    return (x+t*z)/N,(x-t*z+2j*np.sqrt(a*t)*y)/N
def prob(B,q):
    return np.linalg.norm(B@q)**2
def build(D,M,n):
    nodes,w=roots_hermitenorm(n)
    w=w/np.sqrt(2*np.pi)
    v=np.exp(-2+4*np.arange(D+3)[:,None]+2*nodes)
    packet=[]
    for r in range(1,M+1):
        p=np.arange(r,D+1)
        G=gram(p,p)
        moments=envelope(v,r)@w
        cols=gram(p,j)*moments[p[:,None]+j]
        L=np.linalg.cholesky(G)
        block=np.linalg.solve(L,cols)@np.linalg.inv(R)/np.sqrt(2.)
        assert np.linalg.norm(block.T@block-.5*np.linalg.inv(R.T)@cols.T@np.linalg.solve(G,cols)@np.linalg.inv(R))<1.e-12
        packet.append(block)
    return np.vstack(packet)
rows=[]
for D,m,k in [(6,2,32),(6,2,128),(12,2,128),(12,4,128),(12,4,256),(16,7,256),(21,7,512)]:
    B=build(D,m,k)
    T=B.T@B
    signed=(B@x)@(B@z)-a*prob(B,y)
    p=prob(B,plus)
    q=prob(B,minus)
    assert abs(p-q-signed/lam)<1.e-13
    assert abs(q-np.trace(T@mix))<1.e-13
    assert np.linalg.eigvalsh(T)[-1]<1.
    u,w=simple(1.)
    gap=prob(B,u)-prob(B,w)
    assert abs(gap-signed/c)<1.e-12
    rows.append(dict(degree=D,pairs=m,nodes=k,old=signed,eigenvalue=lam,
                     rate1=p,rate2=q,gap=p-q,simple_gap=gap,bound_gain=1/lam))
assert abs(rows[-1]['old']-5.94270644382e-6)<1.e-9
assert abs(rows[-1]['gap']-rows[-2]['gap'])<1.e-10
save(name+'-data',rows)
save(name+'-states',[dict(component=h,first=plus[h],second_real=minus[h].real,
       second_imag=minus[h].imag,scale1=scale(plus)[h],scale2real=scale(minus)[h].real,
       scale2imag=scale(minus)[h].imag) for h in range(3)])
scan=[]
for t in np.exp(np.linspace(-4.,4.,81)):
    u,w=simple(t)
    assert max(abs(poly(u)-poly(w)))<1.e-12
    p0,q0=prob(B,u),prob(B,w)
    assert abs((p0-q0)-4*t*signed/(1+t*t+2*t*a))<1.e-12
    scan.append(dict(t=t,rate1=p0,rate2=q0,gap=p0-q0,variance=p0*(1-p0)+q0*(1-q0)))
save(name+'-scan',scan)
# On a separate positive finite support, use the corresponding scale
# normalization and a full independent-fiber response.
v=np.array([.2,.5,1.,1.5,4.])
Y=v[:,None]**j
Y=Y/np.linalg.norm(Y,axis=0)
h=Y[:,0]@Y[:,2]
f1=(Y[:,0]+Y[:,2])/np.sqrt(2+2*h)
f2=(Y[:,0]-Y[:,2]+2j*np.sqrt(h)*Y[:,1])/np.sqrt(2+2*h)
assert np.max(abs(abs(f1)**2-abs(f2)**2))<1.e-12
resp=sum(envelope(v,r)**2/2 for r in range(1,9))
assert abs(resp@(abs(f1)**2-abs(f2)**2))<1.e-12
# A complex test invisible to the real part, and complete loss of coordinate coherence.
e0,e1=np.eye(3)[:2]
f=(e0+1j*e1)/np.sqrt(2.)
g=f.conj()
assert abs(f.conj()@g)<1.e-12 and max(abs(poly(f)-poly(g)))<1.e-12
assert abs(prob(B,f)-prob(B,g))<1.e-12
save(name+'-controls',[dict(test='real_meter',gap=p-q),
           dict(test='erase_register_phase',gap=np.diag(T)@(plus**2-abs(minus)**2)),
           dict(test='finite_support',gap=resp@(abs(f1)**2-abs(f2)**2)),
           dict(test='conjugate_pair_real_meter',gap=prob(B,f)-prob(B,g)),
           dict(test='conjugate_pair_complex_meter',gap=abs(f.conj()@f)**2-abs(f.conj()@g)**2)])
def logrisk(N,delta,var):
    assert delta>0
    return -N*delta**2/(2*(var+delta/3))
trials=[]
for N in (2_000_000,200_000_000):
    A1,A2=rng.binomial(N,[p,q])
    se=np.sqrt((p*(1-p)+q*(1-q))/N)
    assert abs((A1-A2)/N-(p-q))<5*se+2/N
    for count,rate in [(A1,p),(A2,q)]:
        assert abs(count-N*rate)<5*np.sqrt(N*rate*(1-rate))+2.
    risks=[logrisk(N,4.8e-6,.00030),logrisk(N,.00006,.00030),
           logrisk(N,p-q-6.8e-6,.0002),logrisk(N,.00004,.0002)]
    if N==200_000_000:
        assert p+q<.0002
        assert max(risks)<np.log(.001) and np.logaddexp(*risks[2:])<np.log(.001)
    trials.append(dict(n=N,first=A1,second=A2,observed=(A1-A2)/N,pooled=(A1+A2)/N,
                       se=se,log_null=risks[0],log_high=risks[1],log_miss=risks[2],log_cap=risks[3]))
save(name+'-trials',trials)
fig,(ax,bx)=figure(name,'Two preparations can hide exactly the same gain distribution',(11.,4.1))
l=np.linspace(-9,21,601)
for state,style,color,label in [(plus,'-',blue,'First'),(minus,'--',orange,'Second')]:
    density=abs(np.polynomial.polynomial.polyval(np.exp(l),scale(state)))**2*phi((l+2)/2)/2
    ax.plot(l,density,style,lw=2.2,color=color,label=label)
ax.set(title='The two curves coincide',xlabel='Log squared gain',ylabel='Density')
ax.legend(fontsize=8)
bx.semilogx([o['t'] for o in scan],[1e6*o['gap'] for o in scan],color=blue,label='Explicit pair')
bx.axhline(1e6*(p-q),color=green,ls=':',label='Exact ceiling')
bx.axhline(1e6*signed,color=gray,ls='--',label='Earlier signed contrast')
bx.set(title='A limit on the raw difference',xlabel='Relative amplitude of the quadratic input',ylabel='Difference per million')
bx.legend(fontsize=8)
finish(fig,name)
