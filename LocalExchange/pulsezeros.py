"""A loop built from the same nonnegative calorimeter readings."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.special import roots_laguerre
from scipy.stats import poisson
from numpy.polynomial.legendre import leggauss
name='pulsezeros'
seed=8322
rng=np.random.default_rng(seed)
n=100000
M=64
eps=.01
bias=.005
center=np.log(4)+1j*np.pi


def loop(m):
    return center+np.exp(2j*np.pi*np.arange(m)/m)


def phi(z,p=.8,h=.04):
    return np.exp(-.125*z)*(1-p+p*np.exp(-z))/(1+h*z)


def blank(z):
    return 1/(1+.03*z)


def empirical(x,z):
    v=np.zeros(len(z),complex)
    for block in np.array_split(x,50):
        v+=np.exp(-block[:,None]*z).sum(axis=0)
    return v/len(x)


def inspect(z,f):
    v=np.roll(f,-1)-f
    a=np.clip(-np.real(v*np.conj(f))/np.maximum(1.e-100,abs(v)**2),0,1)
    dist=min(abs(f+a*v))
    turn=np.angle(np.roll(f,-1)*np.conj(f)).sum()/(2*np.pi)
    # A second calculation using upward and downward crossings.
    crossings=sum((1 if u.imag<=0<w.imag else -1)
                  for u,w in zip(f,np.roll(f,-1))
                  if (u.imag<=0<w.imag or w.imag<=0<u.imag)
                  and (u.real-(w.real-u.real)*u.imag/(w.imag-u.imag))>0)
    assert abs(crossings-turn)<1e-8
    h=min(z.real)
    length=max(abs(np.roll(z,-1)-z))
    mesh=length**2/(2*np.exp(2)*h*h)
    return dist,int(round(turn)),mesh


def allowance(m,n):
    return 2*np.sqrt(np.log(8*m/eps)/n)


def one(tag,z,f):
    d,w,r=inspect(z,f)
    return dict(model=tag,M=len(z),closest=d,index=w,mesh=r,clear=d-r)


def signal(kind,N):
    def draw():
        return .125+rng.binomial(1,.8,N)+rng.exponential(.04,N)
    if kind=='primary':
        return draw()
    if kind=='two':
        return draw()+draw()
    if kind=='reverse':
        return .125+rng.binomial(1,.2,N)+rng.exponential(.04,N)
    if kind=='coherent':
        k=rng.poisson(1,N)
        return .125*k+rng.binomial(k,.8)+rng.gamma(k,.04)
    if kind=='loss':
        return rng.binomial(1,.65,N)*draw()
    if kind=='broad':
        return .125+rng.binomial(1,.8,N)+rng.exponential(1.,N)
    if kind=='fake':
        return np.zeros(N)
    raise ValueError


def model(kind,z):
    if kind=='coherent':
        return np.exp(phi(z)-1)
    if kind=='primary':
        return phi(z)
    if kind=='two':
        return phi(z)**2
    if kind=='loss':
        return .35+.65*phi(z)
    if kind=='reverse':
        return phi(z,.2)
    if kind=='broad':
        return phi(z,.8,1.)
    return np.ones_like(z)


z=loop(M)
# Statistical control and held-out perturbations. Only 'primary' is confirmatory.
sim,readings=[],[]
base=signal('primary',n)
primary_background=rng.exponential(.03,n)
all_reads=base+primary_background
baseblank=rng.exponential(.03,n)
for kind in ['primary','two','coherent','reverse','fake','loss','broad']:
    if kind=='primary':
        full,b=all_reads,baseblank
    elif kind=='fake':
        full=signal('primary',n)
        b=signal('primary',n)
    else:
        full=signal(kind,n)+rng.exponential(.03,n)
        b=rng.exponential(.03,n)
    f=empirical(full,z)
    g=empirical(b,z)
    back=blank(z) if kind!='fake' else phi(z)
    expected=model(kind,z)*back
    D,W,r=inspect(z,f)
    d,w,_=inspect(z,g)
    error=max(max(abs(f-expected)),max(abs(g-back)))
    budget=r+bias+allowance(M,n)
    sim.append(dict(kind=kind,n=n,margin_full=D,margin_background=d,empirical_error=error,
                    budget=budget,turn_full=W,turn_blank=w,turn_difference=W-w,
                    certified=int(min(D,d)>budget),actual=inspect(z,model(kind,z))[1]))
    if kind=='primary':
        assert min(D,d)>budget and W-w==1 and error<allowance(M,n)
        for a,bv,h,e in zip(z,f,g,expected):
            readings.append(dict(real=a.real,delay=a.imag,full_real=bv.real,full_imag=bv.imag,
                            blank_real=h.real,blank_imag=h.imag,pred_real=e.real,pred_imag=e.imag))
save(name+'-data',readings)
save(name+'-trials',sim)

grid=[]
for kind in ['primary','two','coherent','reverse','loss','broad']:
    for m in [4,8,16,32,64,128,256,1024]:
        u=loop(m)
        grid.append(one(kind,u,model(kind,u)*blank(u)))
save(name+'-mesh',grid)
stats=[]
for nn in [1000,5000,10000,25000,50000,n]:
    lim=allowance(M,nn)
    v=empirical(all_reads[:nn],z)
    w=empirical(baseblank[:nn],z)
    a,i,r=inspect(z,v)
    b,j,_=inspect(z,w)
    stats.append(dict(n=nn,stat=lim,bias=bias,path=r,nearest=min(a,b),
                      observed_error=max(max(abs(v-phi(z)*blank(z))),max(abs(w-blank(z)))),
                      difference=i-j,certified=int(min(a,b)>lim+bias+r)))
save(name+'-sizes',stats)

# Quadrature of the action-weighted frequency spectrum and a Poisson sum.
tests=[]
for L in [4,12,24,48]:
    s,w=roots_laguerre(L)
    l=np.exp(-.125*z)*(1-.8+.8*np.exp(-z))*(np.exp(-z[:,None]*(.04*s))@w)
    k=np.arange(L)
    compound=(l[:,None]**k)@poisson.pmf(k,1)
    # Integrate logarithmic derivative along edges via Gauss-Legendre.
    x,v=leggauss(L)
    delta=(np.roll(z,-1)-z)/2
    u=z[:,None]+delta[:,None]*(1+x)
    dlog=-.125-.8*np.exp(-u)/(.2+.8*np.exp(-u))-.04/(1+.04*u)
    winding=delta@(dlog@v)/(2j*np.pi)
    tests.append(dict(order=L,integral_error=max(abs(l-phi(z))),
                        mixture_error=max(abs(compound-np.exp(phi(z)-1))),
                        residue_error=abs(winding-1)))
assert max(list(tests[-1].values())[1:])<1e-8
save(name+'-check',tests)
# A non-ordered additive family. Compare two ways to exceed a budget.
t=np.linspace(.1,10,100)
average=.125+.8+.04
A=phi(t)
B=np.exp(-np.sqrt(2)*average*t)
mask=B**2<A**3
assert mask.any()
save(name+'-order',[dict(depth=u,three_A=a**3,two_B=b**2,reversed=int(j))
                   for u,a,b,j in zip(t,A,B,mask)])
cap=[]
for level in [.6,1.,1.15,1.5,2.,5.]:
    v=empirical(np.minimum(level,all_reads),z)
    d,i,r=inspect(z,v)
    cap.append(dict(clip=level,exceeded=np.mean(all_reads>level),turn=i,nearest=d,
                    error=max(abs(v-phi(z)*blank(z))),bias_cap=2*np.mean(all_reads>level)))
save(name+'-clip',cap)

fig,(a,b)=figure(name,'Discrete preparation sizes can coexist with continuous readings',(11.2,4.3))
bins=np.linspace(0,1.55,105)
a.hist(all_reads,bins=bins,color=blue,alpha=.88,weights=np.ones_like(all_reads)/n)
a.set(xlabel='Measured energy in reference units',ylabel='Fraction in each bin',
      title='One launch, two broad bands and background')
a.text(.48,.78,'Each band contains a\ncontinuum of energies',ha='center',transform=a.transAxes)
for tag,col,title in [('primary',blue,'One excitation'),('two',orange,'Two independent'),('coherent',green,'Coherent pulse')]:
    u=loop(701)
    h=model(tag,u)*blank(u)
    b.plot(h.real,h.imag,color=col,label=title)
v=np.array([row['full_real']+1j*row['full_imag'] for row in readings])
b.scatter(v.real,v.imag,c=blue,s=7,zorder=4)
b.scatter([0],[0],s=39,c=gray,marker='x',zorder=5)
b.set_aspect('equal',adjustable='datalim')
b.set(xlabel='Mean damped cosine',ylabel='Mean negative damped sine',
      title='The circle in the delay plane maps to these loops')
b.legend(fontsize=8,loc='lower right')
for ax in a,b:
    ax.grid(alpha=.18)
finish(fig,name)
