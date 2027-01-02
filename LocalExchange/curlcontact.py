"""Contact normalization and a longitudinal massive control. Angular units c=a=1."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import expm
from scipy.stats import binom
from math import pi,sqrt
rng=np.random.default_rng(70019)
I=np.eye(3)
def unit(z): return z/np.linalg.norm(z)
def curl(k):
    x,y,z=k
    return 1j*np.array([[0,-z,y],[z,0,-x],[-y,x,0]])
# One constant matrix and three linear ones.
def constraints(V):
    res=[]
    for k in V:
        coeff=np.kron(np.r_[1,k],np.eye(9))
        res.append(np.vstack([np.kron(k,I),np.kron(I,k)])@coeff)
    return np.vstack(res)
def K(c,k): return np.r_[1,k]@c.reshape(4,9)
ranks=[]
V=rng.normal(size=(48,3))
for n in (1,2,3,4,5,6,8,12,24,48):
    A=constraints(V[:n])
    U,s,H=np.linalg.svd(A,full_matrices=True)
    rank=sum(s>1e-9)
    ranks.append(dict(inputs=n,rank=rank,freedom=36-rank))
assert rank==35
vec=H[-1]
for k in rng.normal(size=(100,3)):
    assert np.linalg.norm(K(vec,k).reshape(3,3)-np.sign(K(vec,I[2])[3])*curl(k).imag/sqrt(6))<1e-9
save('curlcontact-rank',ranks)
# Use vector potential q and its time derivative p. E=-p and B=curl q.
# Each unit oscillator gives an i times derivative commutator weight.
def response(k,w,t):
    C=curl(k)
    r=np.linalg.norm(k)
    P=I-np.outer(k,k)/r**2
    A=np.block([[0*I,I],[-w*w*I,0*I]])
    F=expm(A*t)
    S=np.block([[0*I,I],[-I,0*I]])
    B=np.hstack([C,0*I])
    E=np.hstack([0*I,-I])
    # complex frequency representation with q=(a+a*)/sqrt(2w)
    b=C/sqrt(2*w)
    e=1j*w*I/sqrt(2*w)
    QB=2*w*b@b.conj().T
    QE=2*w*e@e.conj().T
    assert np.linalg.norm(C@QE@C-w*w*QB)<1e-9
    assert np.linalg.norm(E@S@B.conj().T-C)<1e-9
    signal=-B@A@F@S@B.conj().T
    assert np.linalg.norm(signal-QB*np.cos(t*w))<1e-9
    assert np.linalg.norm(QB-r*r*P)<1e-9
    return np.trace(signal).real/(2*r*r)
T=pi/2
data=[]
for r in (1.,.5,.2,.1,.05,.02,.01,.005,.001):
    k=r*unit(rng.normal(size=3))
    C=curl(k)
    B=C@C
    # A longitudinal-free contact imposes a polynomial electric moment that vanishes at zero.
    # A massive vector instead has total electric weight (r^2+m^2)I-kk^T.
    for model,m,v in [('free',0.,1.),('slow',0.,.5),('massive',1.,1.)]:
        w=np.hypot(m,v*r)
        L=v*v*B+m*m*I
        assert np.linalg.norm(C@L@C-w*w*B)<1e-9
        ret=response(k,w,T)
        assert abs(ret-np.cos(T*w))<1e-9
        data.append(dict(r=r,law=model,return_amplitude=ret,magnetic=r*r,electric=w*w,
                         longitudinal=np.linalg.norm(L@k)/r,abs_difference=r*r*(1-ret),
                         normalized_difference=1-ret,bound=.5*T*T*w*w))
        assert 1-ret<=.5*T*T*w*w+1e-9
save('curlcontact-data',data)
# For an angular average the transverse projector is (2/3)I. Test a common local derivative filter.
grid=[]
for n in (3,6,12,24):
    z,g=np.polynomial.legendre.leggauss(n)
    Q=np.zeros((3,3),complex)
    r=1.3
    for j,a in enumerate(z):
        for phi in np.arange(2*n)*pi/n:
            k=r*np.array([sqrt(1-a*a)*np.cos(phi),sqrt(1-a*a)*np.sin(phi),a])
            C=curl(k)
            Q+=g[j]/(4*n)*(C@C)
    grid.append(dict(order=n,points=2*n*n,worst=np.max(abs(Q-2*r*r/3*I))))
    assert grid[-1]['worst']<1e-9
save('curlcontact-grid',grid)
controls=[]
for r in (.1,1.,2.,5.):
    k=r*unit(rng.normal(size=3))
    C=curl(k)
    B=C@C
    filt=1+r*r
    G=filt**2*C
    assert np.linalg.norm(G@k)<1e-9
    assert np.linalg.norm(C@G-filt**2*B)<1e-9
    # A positive two-speed mixture remains transverse with the same total magnetic moment.
    slow=.6*np.cos(r*T)+.4*np.cos(r*T/2)
    controls.append(dict(r=r,filter_gain=filt**2,mixed_amplitude=slow,pure=np.cos(r*T),
                         mixed_electric_ratio=.6+.4/4))
save('curlcontact-controls',controls)
trials=[]
for name,w,err in [('free',.1,-.01),('massive',sqrt(1.01),.01)]:
    p=.4*(1+np.cos(w*T))+err
    risk=binom.cdf(299,500,p) if err<0 else binom.sf(299,500,p)
    assert risk<.001
    for n in (5000,50000):
        b=rng.binomial(500,p,n)
        se=sqrt(p*(1-p)/500/n)
        assert abs(b.mean()/500-p)<5*se
        trials.append(dict(case=name,N=500,cut=300,rate=p,risk=risk,batches=n,mean=b.mean()/500,se=se))
save('curlcontact-trials',trials)
fig,(a,b)=figure('curlcontact','A local curl fixes the magnetic weight but leaves the wave speed open',(11.2,4))
for key,col in [('free',blue),('slow',green),('massive',orange)]:
    L=[q for q in data if q['law']==key]
    r=[q['r'] for q in L]
    a.loglog(r,[q['abs_difference'] for q in L],'-o',ms=3,color=col,label=key)
    b.semilogx(r,[q['return_amplitude'] for q in L],'-o',ms=3,color=col,label=key)
a.set(xlabel='wave number',ylabel='absolute magnetic change',title='The raw response shrinks in every case')
b.set(xlabel='wave number',ylabel='normalized return at time π/2',title='After dividing by the spatial weight',ylim=(-1,1.34))
b.legend(ncol=3,fontsize=9)
finish(fig,'curlcontact')
