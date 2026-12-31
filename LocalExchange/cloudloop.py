"""Two oscillator displacements mark a preferred axis without changing any pair intensities."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.stats import poisson,binom
from scipy.spatial.transform import Rotation
from math import sqrt,pi,comb,factorial
rng=np.random.default_rng(70002)
lam=1.5
def spin(z,t):
    x=(1-z)/2
    return np.array([sqrt(comb(4,k))*(1-x)**((4-k)/2)*x**(k/2)*np.exp(1j*k*t) for k in range(5)]).T

def spinor(n):
    return spin(n[:,2],np.arctan2(n[:,1],n[:,0]))
def osc(n):
    return sqrt(lam)*np.stack([n[:,0]+1j*n[:,1],n[:,2]],axis=1)
def fock(n,L):
    a,b=osc(n).T
    Y=np.array([a**k*b**(h-k)/sqrt(factorial(k)*factorial(h-k)) for h in range(L+1) for k in range(h+1)]).T
    return Y/np.linalg.norm(Y,axis=1)[:,None]
def product(x):
    return np.prod((x.conj()*np.roll(x,-1,axis=0)).sum(axis=1))
def cycle(x):
    a,b,c=x
    y=np.einsum('i,j,k->ijk',a,b,c)
    return np.vdot(y,y.transpose(1,2,0))
def exact(n,tag='complex'):
    p=product(spinor(n))
    if tag=='none':
        return p
    A=sqrt(lam)*n if tag=='real' else osc(n)
    return p*np.exp(np.sum(A.conj()*np.roll(A,-1,axis=0))-len(n)*lam)
t=2*pi*np.arange(3)/3
north=np.column_stack([np.cos(t)/3,np.sin(t)/3,np.full(3,sqrt(8)/3)])
R=np.diag([1,-1,-1])
base=product(spinor(north))
quadrature=base.conjugate()/abs(base)
point=[]
for tag in ['none','real','complex']:
    for label,P in [('north',north),('south',north@R)]:
        e=exact(P,tag)
        y=quadrature*e
        point.append(dict(case=tag,cap=label,real=e.real,imag=e.imag,tag_phase=np.angle(y),
                          quadrature=y.imag,abs_loop=abs(e)))
        assert abs(product(spinor(P))-cycle(spinor(P)))<1e-9
        for L in range(5):
            a=fock(P,L)
            assert abs(product(a)-cycle(a))<1e-9
            g=a*np.exp(1j*rng.uniform(0,2*pi,(3,1)))
            assert abs(product(g)-product(a))<1e-9
    if tag!='complex':
        assert abs(exact(north,tag)-exact(north@R,tag))<1e-9
save('cloudloop-data',point)
s=lam*sqrt(3)/6
assert abs(abs(base)-(11/12)**6)<1e-9
assert abs(exact(north)*quadrature-abs(base)*np.exp(-.75+1j*s))<1e-9
assert abs(product(spinor(np.array([[0.,0.,1],[0.,0.,-1],[1.,0.,0]]))))<1e-9
# Independent pairs and rotations, including generic nonmeridian paths.
a=rng.normal(size=(1600,3))
a/=np.linalg.norm(a,axis=1)[:,None]
b=Rotation.random(random_state=rng).apply(a)
A=np.vstack((a,b))
rot=Rotation.random(random_state=rng).as_matrix()
def pairs(W):
    u,v=np.split(W,2)
    return np.sum(u.conj()*v,axis=1)
target=(1+np.sum(a*b,axis=1))**4/16*np.exp(2*lam*(np.sum(a*b,axis=1)-1))
data=[]
for L in [0,1,2,3,4,5,6,8,10,12,14,16]:
    def intensity(A):
        return abs(pairs(fock(A,L))*pairs(spinor(A)))**2
    y=intensity(A)
    diff=max(abs(y-intensity(A@rot)))
    gap=max(abs(y-target))
    tail=poisson.sf(L,lam)
    assert gap<=4*tail+1e-9 and diff<=8*tail+1e-9
    def Y(n):
        return np.imag(quadrature*product(spinor(n))*product(fock(n,L)))
    score=.4*(Y(north)-Y(north@R))
    assert abs(score-.8*point[-2]['quadrature'])<.8*6*tail+1e-9
    data.append(dict(cut=L,coordinates=5*(L+1)*(L+2)//2,tail=tail,uniform_bound=8*tail,
                     pair_error=gap,rotated_gap=diff,mean_sign=score))
save('cloudloop-cut',data)
# File the tag contribution to the phase on latitude polygons.
flux=[]
for N in [24,96,384,1536]:
    for theta in [0,pi/6,pi/2,3*pi/4,pi]:
        t=2*pi*np.arange(N)/N
        n=np.stack([np.cos(t)*np.sin(theta),np.sin(t)*np.sin(theta),np.cos(theta)*np.ones(N)],axis=1)
        D=osc(n)
        h=np.sum(D.conj()*np.roll(D,-1,axis=0)).imag
        assert abs(h-lam*N*np.sin(2*pi/N)*np.sin(theta)**2)<1e-9
        flux.append(dict(steps=N,theta=theta,phase_sum=h,limit=2*pi*lam*np.sin(theta)**2))
save('cloudloop-latitude',flux)
trials=[]
for name,r in [('null',.5025),('alternative',.5*(1+.8*point[-2]['quadrature']-.005))]:
    N=12000
    risk=binom.sf(6269,N,r) if name=='null' else binom.cdf(6269,N,r)
    assert risk<.001
    x=rng.binomial(N,r,50000)
    se=sqrt(r*(1-r)/N/len(x))
    assert abs(x.mean()/N-r)<5*se
    trials.append(dict(case=name,N=N,cut=6270,risk=risk,rate=r,batches=len(x),mean=x.mean()/N,
                       se=se,reject=np.mean(x>=6270)))
save('cloudloop-trials',trials)
fig,(a,b)=figure('cloudloop','Identical pair intensities can hide a rotating loop phase',(10.4,3.9))
x=np.linspace(0,pi,200)
for tag,c in [('real',blue),('complex',orange)]:
    h=np.array([np.angle(exact(north@Rotation.from_rotvec([q,0,0]).as_matrix(),tag)*quadrature) for q in x])
    a.plot(180*x/pi,h,color=c,label=tag+' displacements')
a.set(xlabel='turn of the triangle (degrees)',ylabel='additional phase (radians)',xticks=[0,45,90,135,180],ylim=(-.73,.52))
a.legend(fontsize=9,loc='lower left')
L=[r['cut'] for r in data if r['cut']>=2]
for key,c,label in [('uniform_bound',blue,'pair variation ceiling'),('mean_sign',orange,'loop score')]:
    b.semilogy(L,[r[key] for r in data if r['cut']>=2],'.-',color=c,label=label)
b.set(xlabel='maximum total oscillator excitation',ylabel='absolute size',ylim=(1e-13,10))
b.legend(loc='lower left',fontsize=9)
finish(fig,'cloudloop')
