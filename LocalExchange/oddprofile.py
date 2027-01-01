"""Separability test by direct Fock propagation and an independent phase-space integral."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.special import gammaln,roots_hermite
from math import comb
from functools import lru_cache
from scipy.linalg import expm
from scipy.stats import binom

name='oddprofile'
rng=np.random.default_rng(77012)
def unit(a):
    return a/np.linalg.norm(a)
def coherent(alpha,n):
    j=np.arange(n+1)
    return unit(alpha**j*np.exp(-.5*gammaln(j+1)))
def ket(j,n):
    return np.eye(n+1)[j]
def product(a,b):
    return np.outer(a,b)
def curve(c):
    return 2*np.sqrt(c)-c
def fock(psi):
    # Probability in each extreme output, coherently adding all
    # paths of fixed total number. Include every available excitation.
    n,m=psi.shape
    s=np.zeros(n+m-1,complex)
    t=np.zeros_like(s)
    for i,j in zip(*np.nonzero(psi)):
        w=psi[i,j]*np.sqrt(comb(i+j,i)/2**(int(i+j)))
        s[i+j]+=w
        t[i+j]+=(-1)**j*w
    return np.sum(abs(psi[1:,1:])**2),np.sum(abs(s)**2-abs(t)**2)
@lru_cache(None)
def mixer(n):
    # Exponentiate a real skew generator in an entire shell including
    # all bunched outputs, even if above the local input cutoff.
    j=np.arange(1,n+1)
    a=np.diag(np.sqrt(j*(n+1-j)),1)
    return expm(np.pi/4*(a.T-a))
def direct(psi):
    n,m=psi.shape
    D=0.
    for k in range(1,n+m-1):
        v=np.array([psi[i,k-i] if i<n and k-i<m else 0 for i in range(k+1)])
        out=mixer(k)@v
        assert abs(np.vdot(v,v)-np.vdot(out,out))<1e-10
        D+=abs(out[-1])**2-abs(out[0])**2
    return D
def phase(a,b,k):
    x,w=roots_hermite(k)
    z=(x[:,None]+1j*x[None,:])/np.sqrt(2)
    def prof(a):
        v=a*np.exp(-.5*gammaln(1+np.arange(len(a))))
        return abs(np.polynomial.polynomial.polyval(z,v))**2
    A,B=prof(a),prof(b)
    return np.sum(w[:,None]*w[None,:]*A*(B-B[::-1,::-1]))/np.pi

checks=[]
for n in [1,3,6,10]:
    a,b=[unit(rng.normal(size=n+1)+1j*rng.normal(size=n+1)) for _ in range(2)]
    psi=product(a,b)
    c,d=fock(psi)
    v=direct(psi)
    assert abs(v-d)<1e-10
    for k in [3,6,10,16,24,32]:
        q=phase(a,b,k)
        checks.append(dict(local_cutoff=n,order=k,analytic_fock=d,generator=v,integral=q,error=abs(q-v)))
    assert abs(q-v)<1e-8
save(name+'-checks',checks)
grid=[]
for x in [.01,.5,2.,5.]:
    for n in [2,4,8,16,24,36,48]:
        a=coherent(np.sqrt(x),n)
        c,d=fock(product(a,a))
        gap=curve(c)-d
        grid.append(dict(mean_per_arm=x,cutoff=n,C=c,D=d,gap=gap,error=abs(d+np.expm1(-2*x))))
        assert gap>=-1e-10
    assert abs(gap)<1e-8 and abs(d+np.expm1(-2*x))<1e-8
save(name+'-grid',grid)
# Random tests in batches using a polynomial map with both signs.
def cases(n,count):
    def draw():
        a=rng.normal(size=(count,n+1))+1j*rng.normal(size=(count,n+1))
        a[:,0]*=np.exp(rng.uniform(-3,4,count))
        return a/np.linalg.norm(a,axis=1,keepdims=True)
    a,b=draw(),draw()
    b[::3]=a[::3]
    b[1::3]=a[1::3]*(-1)**np.arange(n+1)
    c=np.sum(abs(a[:,1:])**2,axis=1)*np.sum(abs(b[:,1:])**2,axis=1)
    d=np.zeros(count)
    for k in range(1,2*n+1):
        j=np.arange(max(0,k-n),min(n,k)+1)
        w=np.sqrt(np.array([comb(k,l)/2**k for l in j]))
        f=a[:,k-j]*b[:,j]*w
        d+=abs(f.sum(1))**2-abs((f*(-1)**j).sum(1))**2
    return c,d
samples=[]
for n in [1,3,8,16]:
    c,d=cases(n,16384)
    for g in [1,4,16]:
        cc=c.reshape(-1,g).mean(1)
        dd=d.reshape(-1,g).mean(1)
        for t in [256,len(cc)]:
            gap=curve(cc[:t])-abs(dd[:t])
            assert gap.min()>-1e-9
            samples.append(dict(cutoff=n,mixture=g,draws=t,min_gap=gap.min(),
                                peak_tangent=max(abs(dd[:t])-1.5*cc[:t])))
save(name+'-samples',samples)
data=[]
def example(label,psi):
    c,d=fock(psi)
    p00=abs(psi[0,0])**2
    data.append(dict(input=label,vacuum=p00,C=c,D=d,ceiling=curve(c),naive=2*np.sqrt(p00*c),
                     tangent=d-1.5*c,win=.5+(d-1.5*c)/8))
n=12
v=ket(0,n)
def path(k,angle=0):
    return (product(ket(k,n),v)+np.exp(1j*angle)*product(v,ket(k,n)))/np.sqrt(2)
def local(u):
    return np.sqrt(1-u)*v+np.sqrt(u)*ket(1,n)
a=coherent(np.sqrt(-np.log(.6)),n)
example('coherent pair',product(a,a))
example('zero or one locally',product(local(.4),local(.4)))
example('two single photons',product(ket(1,n),ket(1,n)))
example('one shared',path(1))
example('one shared, quadrature',path(1,np.pi/2))
example('two shared',path(2))
example('three shared',path(3))
example('five shared',path(5))
example('one each or vacuum',unit(product(v,v)+product(ket(1,n),ket(1,n))))
assert data[0]['D']>data[0]['naive']+.15
assert abs(data[1]['D']-data[1]['naive'])<1e-10
assert abs(data[3]['D']-1)<1e-10 and abs(data[5]['D'])<1e-10
assert abs(data[6]['D']-.25)<1e-10
save(name+'-data',data)
trials=[]
for etaA,etaB,phase0,visibility,dark in [(.8,.8,0,1,.01),(.9,.4,0,1,.01),
                (.9,.1,0,1,.01),(.8,.8,0,.5,.01),(.8,.8,np.pi/2,1,.01)]:
    p=.5+(1-dark)*np.sqrt(etaA*etaB)*visibility*np.cos(phase0)/8
    trials.append(dict(etaA=etaA,etaB=etaB,angle=phase0,visibility=visibility,dark=dark,
                       win=p,cut=10179,reject=binom.sf(10178,18000,p)))
save(name+'-trials',trials)
fig,(a,b)=figure(name,'The same fringe limit survives independent quantum sources',(11.45,4.1))
u=np.linspace(0,1,1001)
a.fill_between(u**2,0,curve(u**2),color=blue,alpha=.1)
a.plot(u**2,curve(u**2),color=blue,label='All separable states')
a.plot(u**2,2*u*(1-u),color=green,ls='--',label='At most one per arm')
a.scatter(.16,.64,marker='s',color=blue,label='Coherent pair',zorder=4)
a.scatter([0,0],[1,.25],color=orange,label='One or three shared',zorder=5)
a.set(xlabel='Signal overlap, C',ylabel='Absolute fringe change',xlim=(-.035,1),ylim=(-.045,1.075),
      title='A cutoff on local number changes the answer')
a.legend(fontsize=8,loc='lower right',frameon=True)
theta=np.linspace(-np.pi,np.pi,241)
for k,col,label in [(1,orange,'One photon'),(2,green,'Two photons'),(3,blue,'Three photons')]:
    dif=[fock(path(k,t))[1] for t in theta]
    b.plot(theta/np.pi,dif,color=col,label=label)
b.set(xlabel='Relative phase of the two alternatives / π',ylabel='Signed change in click rate',ylim=(-1.12,1.42),
      title='All photons left or all right in superposition')
b.legend(ncol=3,loc='upper center',fontsize=8)
finish(fig,name)
