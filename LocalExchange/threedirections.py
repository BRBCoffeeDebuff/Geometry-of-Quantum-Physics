"""Directional transfer and failure of probing only a subspace. c=1."""
from common import np,save,figure,finish,blue,orange,green,gray
from math import pi,sqrt
from scipy.stats import binom
from scipy.linalg import expm
rng=np.random.default_rng(70016)
P=pi/2
K=3/(1-1/pi**2)/(1-pi/4)
axes=np.eye(3)
tet=np.array([[1.,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])/sqrt(3)
def unit(x):
    return x/np.linalg.norm(x,axis=-1,keepdims=True)
def frame(a):
    return a.T@a/len(a)
def evaluate(a,B):
    z=np.sqrt(np.maximum(np.einsum('ij,jk,ik->i',a,B,a),0))
    return np.mean(np.cos(P*z))
B=np.diag([1.,1.,.25])
data=[]
for name,a in [('axes',axes),('tetrahedron',tet),('plane',axes[:2])]:
    W=frame(a)
    lam=np.linalg.eigvalsh(W)[0]
    e=evaluate(a,B)
    data.append(dict(case=name,minimum=lam,mean=e,worst=.25,
                     bound=K*e/lam if lam>0 else 'none'))
assert data[2]['mean']<1e-9
save('threedirections-data',data)
narrow=[]
for angle in np.linspace(0,pi/2,91):
    a=axes.copy()
    a[2]=[np.cos(angle),0.,np.sin(angle)]
    e=evaluate(a,B)
    L=np.linalg.eigvalsh(frame(a))[0]
    assert abs(L-(1-np.cos(angle))/3)<1e-9
    narrow.append(dict(angle=angle*180/pi,minimum=L,pool=e,weakest=.25))
save('threedirections-angles',narrow)
# Probe arbitrary mixtures of ellipsoidal scalar fields on hold-out directions.
checks=[]
for j in range(700):
    a=unit(rng.normal(size=(rng.integers(3,11),3)))
    lam=np.linalg.eigvalsh(frame(a))[0]
    g=rng.dirichlet(np.ones(4))
    probes=unit(rng.normal(size=(40,3)))
    risk=np.zeros(len(probes))
    E=0.
    H=np.zeros((3,3))
    for weight in g:
        U,_=np.linalg.qr(rng.normal(size=(3,3)))
        speeds=np.array([1.,1.,rng.uniform()])
        M=U@np.diag(speeds**2)@U.T
        E+=weight*evaluate(a,M)
        H+=weight*(axes-M)
        risk+=weight*(1-np.linalg.norm((probes@U)*speeds,axis=1))**2
    top=np.linalg.eigvalsh(H)[-1]
    assert lam*top<=6/pi*E+1e-9
    assert lam*max(risk)<=K*E+1e-9
    checks.append(dict(index=j,min_eigenvalue=lam,reading=E,max_risk=max(risk),
                       curvature=top,upper=K*E/lam))
save('threedirections-random',checks)
# Unequal opposite responses in a local complex field. Matrix is positive by Schur complement.
def operator(k):
    r2=k@k
    z=k[2]
    return np.array([[r2,z],[z,4+z+.5*r2]])
def response(k,t):
    w,g=np.linalg.eigh(operator(k))
    assert min(w)>-1e-9
    return np.cos(t*np.sqrt(np.maximum(0,w)))@(g[0]**2)
def full(k,t):
    I=np.eye(2)
    return expm(t*np.block([[0*I,I],[-operator(k),0*I]]))[0,0]
asym=[]
D=.25*(1-4/pi**2)
for sign in (1,-1):
    a=sign*axes[2]
    R=response(a,P)
    assert pi/6*D<=R<=pi/2*D
    for n in (6,24,96,384):
        idx=np.r_[np.arange(-n,0),np.arange(1,n+1)]
        d=1-(-1.)**idx*np.array([response(2*i*a,P) for i in idx])
        estimate=sum(d/(idx*(idx-.5)))/(2*pi)
        assert abs(R-estimate)<=2/(pi*n*(1-.5/n))+1e-9
        asym.append(dict(sign=sign,n=n,exact=R,partial=estimate,curvature=D))
    assert abs(R-full(a,P))<1e-9
assert abs(asym[0]['exact']-asym[-1]['exact'])>.01
save('threedirections-opposite',asym)
# Checks of the cone only on the axes miss a faster diagonal.
wrong=axes.copy()
wrong[0,1]=wrong[1,0]=.5
assert abs(evaluate(axes,wrong))<1e-9
def sphere(n):
    i=np.arange(n)
    z=1-2*(i+.5)/n
    f=pi*(3-sqrt(5))*i
    return np.stack([np.sqrt(1-z*z)*np.cos(f),np.sqrt(1-z*z)*np.sin(f),z],axis=1)
grid=[]
for n in (24,96,384,1536,6144):
    a=sphere(n)
    V=np.einsum('ij,jk,ik->i',a,wrong,a)
    grid.append(dict(points=n,minimum=np.linalg.eigvalsh(frame(a))[0],
                     peak_speed=sqrt(max(V)),exact=sqrt(1.5)))
assert grid[-1]['peak_speed']>1.22
save('threedirections-grid',grid)
trials=[]
for tag,M,err in [('round',axes,.005),('slow',B,-.005)]:
    r=.4*(1+evaluate(axes,M))+err
    risk=binom.sf(2199,5000,r) if err>0 else binom.cdf(2199,5000,r)
    assert risk<.001
    for n in (100000,1000000):
        i=rng.integers(0,3,n)
        yes=rng.random(n)<.4*(1+np.cos(P*np.sqrt(M[i,i])))+err
        se=sqrt(r*(1-r)/n)
        assert abs(yes.mean()-r)<5*se
        trials.append(dict(case=tag,N=5000,cut=2200,rate=r,risk=risk,draws=n,observed=yes.mean(),se=se))
save('threedirections-trials',trials)
fig,(a,b)=figure('threedirections','Three spatial directions need a speed bound in every direction',(11.1,4.15))
t=[r['angle'] for r in narrow]
a.plot(t,[r['minimum'] for r in narrow],color=blue,label='smallest frame eigenvalue')
a.plot(t,[r['pool'] for r in narrow],color=orange,label='mean response')
a.legend(fontsize=9)
a.set(xlabel='angle of third probe above plane (degrees)',ylabel='dimensionless value',ylim=(-.01,.44))
u=np.linspace(0,pi,361)
b.plot(u*180/pi,np.sqrt(1+.5*np.sin(2*u)),color=green)
b.axhline(1,color=gray,ls=':')
b.scatter([0,90,180],[1,1,1],color=blue,label='axis tests',zorder=4)
b.set(xlabel='direction within plane (degrees)',ylabel='actual front speed',ylim=(.65,1.37))
b.legend()
finish(fig,'threedirections')
