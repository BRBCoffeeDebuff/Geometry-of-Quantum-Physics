"""Three one-sided comparator responses. All phase angles in radians."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.stats import binom
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

name='threehigh'
rng=np.random.default_rng(76026)
pi=np.pi
totals=np.linspace(1.2,1.8,7)
margin=.012
def angle(N):
    return np.arccos(2/N-1)
def limit(q,h,k):
    a=np.cos(q)
    b=np.sin(q)*np.cos(pi/k)
    return np.arccos(np.cos(h)/np.hypot(a,b))-np.arctan2(b,a)
def ring(q,phi):
    return np.stack([np.sin(q)*np.cos(phi),np.sin(q)*np.sin(phi),
                     np.cos(q)*np.ones_like(phi)],axis=-1)

def search(q,h,angles):
    # Given a proposed axis direction, intersect each half-space directly.
    phi=np.linspace(0,2*pi,65536,endpoint=False)
    coeff=np.min(np.cos(phi[:,None]-angles),axis=1)
    r=coeff.argmax()
    def slack(b):
        return min(ring(q,angles)@ring(b,phi[r]))-np.cos(h)
    return brentq(slack,0,pi),phi[r]

rows=[]
for N in totals:
    q=angle(N)-margin
    h=angle(N)+.006+.005*N
    for k in [1,2,3,4,6,12]:
        phases=np.arange(k)*2*pi/k
        beta=limit(q,h,k)
        alt,direction=search(q,h,phases)
        assert abs(beta-alt)<1e-4
        test=ring(beta,pi+pi/k)
        assert abs(min(ring(q,phases)@test)-np.cos(h))<1e-9
        # Splitting the worst allowed orientation error into field and readout
        rows.append(dict(N=N,k=k,planned=q,outer=h,beta=beta,
                         angular_search=alt,search_error=abs(beta-alt),
                         bound=np.sin(min(pi,beta+.5*.05+.005*1.8)/2)))
save(name+'-data',rows)
n0=1.5
q0=angle(n0)-margin
h0=angle(n0)+.006+.005*n0
bad,phi=search(q0,h0,np.array([0,.01,.02]))
print('clustered',bad,phi)
tri=np.arange(3)*2*pi/3
def spin(a,b):
    return np.array([2*(a.conj()*b).real,2*(a.conj()*b).imag,abs(a)**2-abs(b)**2])
def simulate(N,n,scale,tol=1e-11):
    # Noncommuting b0=(pi,0,0), b1=(0,.001,0), C=diag(0,0,.006).
    def rhs(_,v):
        omega=np.array([pi,N*.001,N*scale*v[2]])
        return np.cross(omega,v)
    sol=solve_ivp(rhs,[0,1],n,rtol=tol,atol=tol/10,method='DOP853')
    assert sol.success
    return sol.y[:,-1]
def direct(N,n,scale):
    a=np.sqrt(N*(1+n[2])/2)
    b=N*(n[0]+1j*n[1])/(2*a)
    def rhs(_,v):
        a,b=v
        _,Y,D=spin(a,b)
        return -.5j*(pi*np.array([b,a])+.001*(Y*v+N*np.array([-1j*b,1j*a]))
                     +scale*D*np.array([a,-b]))
    sol=solve_ivp(rhs,[0,1],[a,b],rtol=1e-12,atol=1e-13,method='DOP853')
    assert sol.success
    return spin(*sol.y[:,-1])/N
checks=[]
for N in totals:
    for j,n in enumerate(ring(angle(N)-margin,tri)):
        ref=direct(N,n,.006)
        err=[]
        for tol in [1e-6,1e-9,1e-11]:
            out=simulate(N,n,.006,tol)
            err.append(max(abs(ref-out)))
        assert err[-1]<1e-8
        assert -out[2]>2/N-1
        checks.append(dict(N=N,phase=j,stored=N*(1-out[2])/2,first=err[0],
                           second=err[1],fine=err[2]))
save(name+'-solver',checks)
scans=[]
for N in np.linspace(1.2,1.8,13):
    probes=ring(angle(N)-margin,tri)
    fast=pi+20*pi*N
    fastheight=-(np.cos(fast)*probes[:,2]+np.sin(fast)*probes[:,1])
    held=rng.normal(size=(12,3))
    held/=np.linalg.norm(held,axis=1)[:,None]
    worst=0
    for n in held:
        out=simulate(N,n,.006)
        worst=max(worst,abs(n[2]+out[2])/2)
    scans.append(dict(N=N,fast_high=sum(fastheight>2/N-1),
                      fast_max_error=abs(np.cos(fast/2)),heldout_max=worst))
save(name+'-controls',scans)
failure=binom.sf(4,9,.02)
trials=[]
for tag,rates in [('all high',[.98]*21),('one low',[.02]+[.98]*20),('many low',[.02]*21)]:
    prob=np.prod(binom.sf(4,9,rates))
    yes=(rng.binomial(9,rates,size=(20000,21))>=5).all(1)
    trials.append(dict(model=tag,settings=21,repeats=9,analytic=prob,
                       empirical=yes.mean(),union=21*failure))
assert trials[0]['analytic']>.95 and 21*failure<.001
save(name+'-trials',trials)
fig,(a,b)=figure(name,'Three phases can constrain an unknown rotation',(10.7,4.1))
# Feasible potential input axes projected onto the transverse plane
x=np.linspace(-.085,.085,601)
X,Y=np.meshgrid(x,x)
Z=np.sqrt(1-X**2-Y**2)
for i,n in enumerate(ring(q0,tri)):
    f=n[0]*X+n[1]*Y+n[2]*Z-np.cos(h0)
    if i==0:
        best=f.copy()
    else:
        best=np.minimum(best,f)
    a.contour(X,Y,f,[0],colors=[blue],linewidths=1.2)
a.contourf(X,Y,best,levels=[0,1],colors=['#a0d8c7'])
theta=np.linspace(0,2*pi,361)
r=np.sin(limit(q0,h0,3))
a.plot(r*np.cos(theta),r*np.sin(theta),ls=':',color=orange)
a.scatter([0],[0],c=green,s=20)
a.set(aspect='equal',title='Allowed axes at total 1.5',xlabel='Horizontal component',ylabel='Vertical component')
for k,col in [(2,orange),(3,blue),(6,green)]:
    b.plot(totals,[100*r['bound'] for r in rows if r['k']==k],'o-',label=f'{k} phases',color=col)
b.axhline(5,ls=':',c=gray,label='5% target')
b.set(ylim=(0,None),title='Including calibration and gaps between tests',
      xlabel='Nearest tested total',ylabel='Maximum error (% of total)')
b.legend(ncol=2,fontsize=9)
finish(fig,name)
