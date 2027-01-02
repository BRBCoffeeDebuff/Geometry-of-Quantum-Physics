"""One right angle. Independently exponentiate angular momentum and average rotated frames."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import eigh_tridiagonal
from scipy.special import eval_jacobi
from scipy.stats import binom
from math import comb,pi,sqrt
rng=np.random.default_rng(69020)
tol=1e-9
def mid(j):
    k=j//2
    return (-1)**k*(comb(2*k,k)/4**k)/(2*(k+1) if j%2 else 1)
def entry(j,a):
    # Rotation around x (identical diagonal to y by conjugation with z).
    m=np.arange(-j,j,dtype=float)
    b=np.sqrt((j-m)*(j+m+1))/2
    ev,V=eigh_tridiagonal(np.zeros(2*j+1),b)
    return np.exp(-1j*np.outer(a,ev))@(V[j+1]**2)
def other(j,a):
    return np.cos(a/2)**2*eval_jacobi(j-1,0,2,np.cos(a))
rows=[]
for j in list(range(1,41))+[60,80,100,150]:
    a=np.r_[pi/2,0,pi,rng.uniform(0,pi,18)]
    x=entry(j,a)
    z=mid(j)
    assert abs(x[0]-z)<tol and max(abs(x-other(j,a)))<tol
    rows.append(dict(j=j,coefficient=z,diagonal=x[0].real,match=z*z,bright=.4*(1+z),
                     off_axis_error=max(abs(x-other(j,a)))))
save('rightsign-data',rows)
m=[]
for eta in [0.,.01,.1,.2,.4,.75,1.]:
    for j in [2,3,4,5,8,12,24]:
        v=(1-eta)*.5+eta*entry(j,np.array([pi/2]))[0].real
        assert 8*(.5-v)>=eta-tol
        m.append(dict(j=j,other_weight=eta,mean=v,upper=min(1,max(0,8*(.5-v))),bright=.4*(1+v)))
save('rightsign-mix',m)
# Anisotropy: scalar phase exp(i beta n_z) on circular frames.
# Integrate squared orthogonal projection onto the ordinary sector.
def low(beta,k):
    z,W=np.polynomial.legendre.leggauss(k)
    # phi-averaged projector (I-nn^T+i[n]x)/2 with axial symmetry.
    X=np.zeros((3,3),complex)
    for a,u in zip(z,W):
        X+=u/4*np.exp(1j*beta*a)*np.array([[(1+a*a)/2,-1j*a,0],
             [1j*a,(1+a*a)/2,0],[0,0,1-a*a]])
    return 3*np.linalg.norm(X)**2
N=100000
n=rng.normal(size=(N,3))
n/=np.linalg.norm(n,axis=1)[:,None]
l=np.cross(n,rng.normal(size=(N,3)))
l/=np.linalg.norm(l,axis=1)[:,None]
s=np.cross(n,l)
# Rotate n to l about s, transporting the local circular frame.
a=(l+1j*s)/sqrt(2)
b=(-n+1j*s)/sqrt(2)
u=np.sum(a.conj()*b,axis=1)
assert max(abs(u-.5))<tol
angles=[]
for beta in [0,.01,.2,.5,1.,2.,4.,9.]:
    obj=np.real(u*np.exp(1j*beta*(l[:,2]-n[:,2])))
    theory=.5*np.sinc(beta*sqrt(2)/pi)
    se=obj.std(ddof=1)/sqrt(N)
    assert abs(obj.mean()-theory)<5*se+tol
    p=low(beta,96)
    err=abs(p-low(beta,48))
    assert err<tol and 1-p<=8*(.5-theory)+tol
    angles.append(dict(beta=beta,N=N,mean=obj.mean(),theory=theory,se=se,
              first_weight=p,refinement=err,upper=min(1,8*(.5-theory))))
save('rightsign-angles',angles)
bias=[]
for j in (1,2,4,8,32,120):
    for shift in (.001,.005,.01,.05):
        k=entry(j,np.array([pi/2+shift]))[0].real
        bias.append(dict(j=j,radians=shift,true=k,rate_shift=.4*(k-mid(j))))
save('rightsign-bias',bias)
trials=[]
for name,r in [('null',.5915),('ideal',.5985)]:
    K=50000
    n=300000
    risk=binom.sf(178499,n,r) if name=='null' else binom.cdf(178499,n,r)
    assert risk<.001
    y=rng.binomial(n,r,K)
    se=sqrt(r*(1-r)/(K*n))
    assert abs(y.mean()/n-r)<5*se
    trials.append(dict(case=name,N=n,cut=178500,rate=r,risk=risk,batches=K,simulated=y.mean()/n,
                  se=se,reject_fraction=(y>=178500).mean()))
save('rightsign-trials',trials)
fig,(a,b)=figure('rightsign','A right-angle comparison needs the sign of the interference',(10.4,4.05))
x=np.arange(1,19)
a.bar(x,[mid(int(j)) for j in x],color=[green if j==1 else orange if j==4 else blue for j in x])
a.axhline(0,color=gray,lw=.8)
a.axhline(.375,color=orange,lw=.9,ls='--')
a.set(xticks=[1,2,4,6,8,10,12,14,16,18],xlabel='angular momentum index',ylabel='signed right-angle overlap',ylim=(-.57,.57))
t=np.linspace(0,pi,300)
for j,c in [(1,green),(2,blue),(4,orange)]:
    b.plot(t*180/pi,other(j,t),color=c,label=f'index {j}')
b.axvline(90,color=gray,lw=.9,ls=':')
b.axhline(0,color=gray,lw=.7)
b.legend(fontsize=8)
b.set(xticks=[0,45,90,135,180],xlabel='angle between rays (degrees)',ylabel='interference overlap')
finish(fig,'rightsign')
