"""Four mixer phases and four admission settings. Compare full shells to modular selection."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.stats import binom
from scipy.special import gammaln
from scipy.linalg import expm
from math import comb
from functools import lru_cache
name='pairturn'
rng=np.random.default_rng(77013)
def unit(z):
    return z/np.linalg.norm(z)
def wave(x,n):
    j=np.arange(n+1)
    return unit(np.sqrt(x)**j*np.exp(-.5*gammaln(j+1)))
def proj(psi,k):
    # Contributions to a vacuum at the difference exit by input number.
    # Keep cross terms with number differences k modulo 2k.
    n,m=psi.shape
    src=np.zeros((n+m-1,2*k),complex)
    for i,j in zip(*np.nonzero(psi)):
        src[i+j,j%(2*k)]+=psi[i,j]*np.sqrt(comb(i+j,int(j))/2**int(i+j))
    return 4*np.vdot(src[:,:k],src[:,k:]).real
def cc(psi):
    return np.sum(abs(psi[1:,1:])**2)
@lru_cache(None)
def matrix(n):
    j=np.arange(1,n+1)
    a=np.diag(np.sqrt(j*(n+1-j)),1)
    return expm(np.pi/4*(a.T-a))
def propagate(psi,phi):
    n,m=psi.shape
    F=np.zeros_like(phi,dtype=float)
    for k in range(n+m-1):
        v=np.array([psi[i,k-i] if i<n and k-i<m else 0 for i in range(k+1)])
        inp=v[:,None]*np.exp(1j*np.outer(np.arange(k,-1,-1),phi))
        out=matrix(k)@inp
        assert np.max(abs(np.sum(abs(out)**2,axis=0)-np.sum(abs(v)**2)))<1e-10
        F+=abs(out[-1])**2
    return F
def scan(psi,k):
    f=propagate(psi,np.arange(2*k)*np.pi/k)
    return f[::2].mean()-f[1::2].mean()
def path(n,ang=0):
    a=np.zeros((n+1,n+1),complex)
    a[0,n]=np.exp(1j*ang)
    a[n,0]=1
    return unit(a)
def cat(u):
    return np.sqrt([1-u,0,u])
def lim(c):
    return np.sqrt(c)-c/2
rows=[]
def record(label,psi):
    c=cc(psi)
    d=proj(psi,2)
    f=propagate(psi,np.arange(4)*np.pi/2)
    rows.append(dict(input=label,C=c,D1=proj(psi,1),D2=d,D3=proj(psi,3),
                D4=proj(psi,4),limit=lim(c),linear=2*d-1.5*c,
                raw_quarter=f[0]-f[1],F0=f[0],F90=f[1],F180=f[2],F270=f[3]))
    for k in [1,2,3,4]:
        assert abs(proj(psi,k)-scan(psi,k))<1e-8
for n in range(1,11):
    record('shared '+str(n),path(n))
    assert abs(proj(path(n),2)-(2**(1-n) if n%4==2 else 0))<1e-12
record('shared pair with imaginary phase',path(2,np.pi/2))
record('coherent .6 each',np.outer(wave(.6,14),wave(.6,14)))
for u in [.001,.1,.4,.9]:
    record('two independent local pairs '+str(u),np.outer(cat(u),cat(u)))
    assert abs(rows[-1]['D2']-u*(1-u))<1e-10
save(name+'-data',rows)
grid=[]
for x in [.05,.6,2,6]:
    for n in [2,4,8,16,32,48]:
        a=wave(x,n)
        psi=np.outer(a,a)
        c=cc(psi)
        d=proj(psi,2)
        raw=1-np.exp(-x)
        grid.append(dict(mean=x,cutoff=n,C=c,D2=d,expected=.5*raw**2,err=abs(d-.5*raw**2),
                         limit=lim(c),unaveraged=raw))
    assert grid[-1]['err']<1e-8
save(name+'-grid',grid)
checks=[]
for n in [2,4,8,16]:
    size=8192
    def draw():
        a=rng.normal(size=(size,n+1))+1j*rng.normal(size=(size,n+1))
        a[:,0]*=np.exp(rng.uniform(-3,5,size))
        return a/np.linalg.norm(a,axis=1,keepdims=True)
    a,b=draw(),draw()
    b[::2]=a[::2]
    b[1::4]=a[1::4]*(1j)**np.arange(n+1)
    c=np.sum(abs(a[:,1:])**2,axis=1)*np.sum(abs(b[:,1:])**2,axis=1)
    d=np.zeros(size)
    for k in range(1,2*n+1):
        j=np.arange(max(0,k-n),min(n,k)+1)
        w=np.sqrt(np.array([comb(k,l)/2**k for l in j]))
        v=a[:,k-j]*b[:,j]*w
        M=np.array([v[:,j%4==l].sum(1) for l in range(4)])
        d+=4*np.real(M[:2].conj()*M[2:]).sum(0)
    for i in range(5):
        assert abs(d[i]-scan(np.outer(a[i],b[i]),2))<1e-8
    for m in [1,4,16]:
        C=c.reshape(-1,m).mean(1)
        D=d.reshape(-1,m).mean(1)
        for count in [256,len(C)]:
            gap=lim(C[:count])-abs(D[:count])
            checks.append(dict(cutoff=n,mixture=m,count=count,min_slack=min(gap),
                         peak_tangent=max(2*abs(D[:count])-1.5*C[:count])))
            assert min(gap)>-1e-9
save(name+'-checks',checks)
N=100000
p0=.54+.004
p1=.99*(.5+.99*.8**2/10)-.004
cut=int(binom.isf(.001,N,p0))+1
assert binom.sf(cut-1,N,p0)<=.001<binom.sf(cut-2,N,p0)
trials=[]
def add(s,p):
    r=rng.binomial(N,p,100000)
    trials.append(dict(case=s,N=N,p=p,cut=cut,reject=binom.sf(cut-1,N,p),
                       miss=binom.cdf(cut-1,N,p),synthetic=np.mean(r>=cut)))
add('ceiling plus allowance',p0)
add('controlled pair floor',p1)
for x,y,v in [(.8,.8,1),(.6,.9,1),(.8,.8,.5),(.4,.6,1)]:
    add('pair %.1f %.1f visibility %.1f'%(x,y,v),.5+.99*x*y*v/10)
# The switch inputs always appear empty. A setting bit triggers false
# clicks at the odd phase steps with probability .6 even on a blank.
add('phase setting leak on vacuum',.5+2*.6/10)
save(name+'-trials',trials)
fig,(a,b)=figure(name,'A quarter turn reveals a pair that two opposite signs miss',(11.35,4.1))
theta=np.linspace(0,2*np.pi,361)
for j,c,label in [(2,orange,'Shared pair'),(6,green,'Six shared')]:
    f=propagate(path(j),theta)
    a.plot(theta*2/np.pi,f,color=c,label=label)
    a.scatter(np.arange(5),f[::90],s=24,color=c)
a.set(xlabel='Phase change in quarter turns',ylabel='Probability of silence',xticks=range(5),
      title='Same pattern of signs, different size',ylim=(-.05,.69))
a.legend(loc='upper center',ncol=2,fontsize=8)
u=np.linspace(0,1,401)
b.fill_between(u**2,0,lim(u**2),color=blue,alpha=.09)
b.plot(u**2,lim(u**2),color=blue,label='Separable upper bound')
b.plot(u**2,u*(1-u),ls='--',color=green,label='Local pair superpositions')
b.plot(u**2,u**2/2,color=gray,label='Aligned coherent inputs')
b.scatter(0,.5,color=orange,s=38,zorder=5,label='Ideal shared pair')
b.set(xlabel='Overlap, C',ylabel='Four-phase difference',xlim=(-.03,1.02),
      title='A second harmonic alone is insufficient',ylim=(-.025,.68))
b.legend(loc='upper center',ncol=2,fontsize=8)
finish(fig,name)
