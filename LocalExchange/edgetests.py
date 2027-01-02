"""Paired threshold tests for a resonant contact, with a deliberately aliased calibration."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.integrate import solve_ivp,quad
from scipy.stats import binom

name='edgetests'
rng=np.random.default_rng(76025)
pi=np.pi
def spin(a,b):
    return np.array([2*(a.conj()*b).real,2*(a.conj()*b).imag,abs(a)**2-abs(b)**2])
def amp(x,N,phi):
    return np.sqrt(x)+0j,np.sqrt(N-x)*np.exp(1j*phi)

def evolve(a,b,kind,q=0,g=.31,tol=3e-13):
    def rhs(_,v):
        a,b=v
        X,Y,D=spin(a,b)
        N=abs(a)**2+abs(b)**2
        if kind=='speed':
            return -1j*pi*((.5+q*N)*np.array([b,a])+q*X*v)
        if kind=='twist':
            return -1j*(pi/2*np.array([b,a])+2*g*D*np.array([a,-b]))
        if kind=='coordinates':
            x,c=abs(a)**2,abs(b)**2
            F=(x-1)*(c-1)
            return -1j*g*np.array([(c-1)*Y*a-1j*F*b,(x-1)*Y*b+1j*F*a])
        raise ValueError(kind)
    sol=solve_ivp(rhs,(0,1),np.array([a,b]),method='DOP853',atol=tol/5,rtol=tol)
    assert sol.success
    return sol.y[:,-1]

def reduced(V,N,kind,g):
    def rate(_,v):
        X,Y,D=v
        if kind=='twist':
            return 2*np.cross([pi/2,0,2*g*D],v)
        F=((N-2)**2-D**2)/4
        return g*np.array([2*F*D+D*Y**2,-D*Y*X,-2*F*X])
    r=solve_ivp(rate,(0,1),V,atol=1e-13,rtol=1e-12,method='DOP853')
    assert r.success
    return r.y[:,-1]

def exact(a,b,q):
    N=abs(a)**2+abs(b)**2
    t=pi*(.5+q*N)
    return np.exp(-1j*q*pi*spin(a,b)[0])*np.array(
        [a*np.cos(t)-1j*b*np.sin(t),b*np.cos(t)-1j*a*np.sin(t)])

cases=[]
for tag,Ns in [('one',np.full(12,1.5)),('grid',np.arange(25,37)/20),
               ('random',rng.uniform(1.2,1.8,12))]:
    for N,phi in zip(Ns,rng.uniform(0,2*pi,12)):
        for x in [1,N-1]:
            a,b=amp(x,N,phi)
            scores=[]
            for q in [0,2,20]:
                scores.append(abs(exact(a,b,q)[1])**2-x)
            twist=evolve(a,b,'twist')
            v=spin(a,b)
            check=np.max(abs(spin(*twist)-reduced(v,N,'twist',.31)))
            # Canonical change followed by exchange and inverse change
            f=evolve(a,b,'coordinates',g=.75)
            conj=evolve(*(-1j*f[::-1]),'coordinates',g=-.75)
            ref=reduced(v,N,'coordinates',1.5)*[1,-1,-1]
            check=max(check,np.max(abs(spin(*conj)-ref)))
            assert check<1e-8 and abs(abs(conj[1])**2-x)<1e-8
            cases.append(dict(design=tag,total=N,phase=phi,x=x,ideal=scores[0],
                              slope2=scores[1],slope20=scores[2],
                              twist=abs(twist[1])**2-x,analytic=abs(conj[1])**2-x,
                              check=check))
save(name+'-data',cases)
for tag in ('one','grid'):
    assert max(abs(r['slope20']) for r in cases if r['design']==tag)<1e-9
checks=[]
for tol in [1e-7,1e-10,3e-13]:
    errs=[]
    for r in cases[-4:]:
        a,b=amp(r['x'],r['total'],r['phase'])
        direct=evolve(a,b,'speed',20,tol=tol)
        errs.append(max(abs(direct-exact(a,b,20))))
    checks.append(dict(tolerance=tol,amplitude_error=max(errs)))
assert max(errs)<1e-8
save(name+'-solver',checks)
rows=[]
for q in [0,1,2,4,10,20,40]:
    n=2**17
    N=rng.uniform(1.2,1.8,n)
    x=rng.random(n)*N
    a,b=amp(x,N,rng.uniform(0,2*pi,n))
    z=abs(exact(a,b,q)[1])**2
    flags=np.ones(n,dtype=bool)
    for _ in range(2):
        u=rng.uniform(0,2,n)
        flags&=np.floor((x+u)/2)!=np.floor((z+u)/2)
    theory=quad(lambda s:s*s*np.sin(q*pi*s)**2/12,1.2,1.8,epsabs=1e-13,limit=200)[0]/.6
    assert abs(flags.mean()-theory)<.005
    grid=np.arange(25,37)/20
    rows.append(dict(q=q,grid_error=np.max(abs(np.sin(pi*q*grid))),
                     flags=flags.mean(),theory=theory,analog=np.mean((z-x)**2)/4))
save(name+'-checks',rows)
n=2000
cut=int(binom.isf(.001,n,.005))+1
trials=[]
for p in [.005,.055,rows[-2]['theory']]:
    obs=rng.binomial(n,p,20000)
    trials.append(dict(N=n,probability=p,cut=cut,reject=binom.sf(cut-1,n,p),
                       miss=binom.cdf(cut-1,n,p),simulated=np.mean(obs>=cut)))
assert trials[0]['reject']<=.001 and trials[1]['reject']>=.95
save(name+'-trials',trials)
fig,(ax,bx)=figure(name,'A regular set of totals can miss a rapid change of speed',(10.7,4.1))
s=np.linspace(1.2,1.8,1801)
ax.plot(s,np.sin(20*pi*s)**2/3,lw=1.4,c=orange)
ax.scatter(grid,np.zeros(12),s=24,color=blue,zorder=3,label='Calibration totals')
ax.set(title='Mean squared error across the sphere',xlabel='Total action',ylabel='Error divided by total squared',
       ylim=(-.018,.41))
ax.legend(loc='upper center',fontsize=9)
for i,key in enumerate(['slope2','slope20','twist','analytic']):
    for j,(tag,col) in enumerate([('one',gray),('grid',blue),('random',orange)]):
        selected=[abs(r[key]) for r in cases if r['design']==tag]
        bx.scatter([i+.21*(j-1)], [max(selected)],s=43,c=col,label=tag if not i else None)
bx.set(title='Largest threshold residual',xticks=np.arange(4),
       xticklabels=['Slow','Fast','Twist','Analytic'],ylabel='Action error',ylim=(-.04,1.13))
bx.legend(loc='upper center',ncol=3,fontsize=9)
finish(fig,name)
