"""Finite precision transfer from two settings. No integration over hidden initial states."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import expm
from scipy.stats import binom

name='endpowers'
rng=np.random.default_rng(77003)
pi=np.pi
nlo,nhi=1.2,1.8
width=nhi-nlo
def magnitude(P):
    return np.linalg.norm(P,axis=-1)
def speed(P,B):
    r=magnitude(P)
    d=np.sum(P*B,axis=-1)/np.where(r==0,1,r)
    return np.sqrt(d**2+np.sinc(r/(2*pi))**2*np.maximum(0,magnitude(B)**2-d**2))
def error(P):
    r=magnitude(P)
    return np.hypot(np.cos(r/2),P[...,2]*np.sinc(r/(2*pi))/2)
def bound(e,d):
    low=pi-2*np.arcsin(e)-d/2
    return (1+d/low)*(e/np.sqrt(1-e*e)+d/8)
def margins(N):
    angle=np.arccos(2/N-1)
    q,h=angle-.012,angle+.006
    a,b=np.cos(q),.5*np.sin(q)
    beta=np.arccos(np.cos(h)/np.hypot(a,b))-np.arctan2(b,a)
    return dict(N=N,q=q,h=h,beta=beta,e=np.sin(beta/2),S=.06*np.sqrt(2)/N)
ms=[margins(N) for N in [nlo,nhi]]
e=max(m['e'] for m in ms)
d=width*max(m['S'] for m in ms)
for m in ms:
    m.update(d=d,uniform_bound=bound(e,d))
assert bound(e,d)<.04
save(name+'-data',ms)

# Independent matrix exponential, operator error from the largest projector discrepancy.
paulis=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])
def unit(P):
    return expm(-.5j*np.einsum('j,jab->ab',P,paulis))
def indirect(U):
    return np.linalg.norm(U.conj().T@np.diag([0,1])@U-np.diag([1,0]),2)
base=[(np.zeros(3),np.ones(3)),(np.array([2*pi,0,0]),np.array([0.,3.,0]))]
base.extend(zip(rng.normal(size=(64,3))*5,rng.normal(size=(64,3))*2))
steps=[]
for h in [.01,.001,.0001,.00001]:
    jac,err=[],[]
    for P,B in base:
        mid=unit(P)
        g=mid.conj().T@(unit(P+h*B)-unit(P-h*B))/(2*h)
        jac.append(abs(speed(P,B)-2*np.linalg.norm(g,2)))
        err.append(abs(indirect(mid)-error(P)))
    steps.append(dict(h=h,max_speed_error=max(jac),max_amount_error=max(err)))
assert max(jac)<1e-6 and max(err)<1e-9
save(name+'-checks',steps)
# Stress the bound with near-horizontal axes and a common odd turn count.
n=4000
rho=(2*rng.integers(0,10000,n)+1)*pi
rho[:1000]=pi
def axis(radius,y,z):
    return np.stack([np.sqrt(radius**2-y*y-z*z),y,z],-1)
v=rng.uniform(0,1,n)*np.sqrt(d*rho/2)
offset=rng.uniform(-.1,.1,n)
az=rng.uniform(-.05,.05,n)*rho
P=axis(rho+offset,-v,az)
Q=axis(rho+offset+rng.uniform(-.01,.01,n),v,az+rng.uniform(-.01,.01,n))
D=Q-P
ee=np.maximum(error(P),error(Q))
dd=np.maximum(speed(P,D),speed(Q,D))
keep=(dd<=1)&(ee<=.2)
assert sum(keep)>3000
envelope=bound(ee[keep],dd[keep])
grids=[]
for cells in [8,32,128,512]:
    worst=ee[keep].copy()
    for s in np.arange(cells+1)/cells:
        worst=np.maximum(worst,error(P[keep]+s*D[keep]))
    grids.append(dict(cells=cells,kept=sum(keep),max_observed=max(worst),
                      min_slack=min(envelope-worst),max_ratio=max(worst/envelope)))
assert np.min(envelope-worst)>-1e-9
save(name+'-grids',grids)
def band(r,d):
    # scalar chord parameter x, solved without subtractive cancellation
    b=8/r
    x=2*d*d/(b+np.sqrt(b*b+4*(1-4/r**2)*d*d))
    u=np.sqrt(r*x/2)
    L=np.array([np.sqrt(r*r-u*u),u,0.])
    R=L*np.array([1,-1,1])
    return L,R
rows=[]
for turns in [0,1,5,10,50,100,500,1000,5000,10000,50000,100000]:
    r=pi*(1+2*turns)
    L,R=band(r,d)
    drift=speed(L,R-L)
    assert abs(d-drift)<1e-8
    midpoint=error((L+R)/2)
    rows.append(dict(turns=turns,scaled_speed=drift,endpoint=error(L),
                     midpoint=midpoint,sharp_limit=np.sin(d/8)))
    assert midpoint<np.sin(d/8)+1e-9
assert abs(midpoint-np.sin(d/8))<1e-6
save(name+'-turns',rows)
# Both perfect settings, only one derivative small. Choose an enormous base turn count.
r=pi*200001
P=np.array([r,0,0])
D=np.array([0,np.sqrt(8*pi*r+16*pi**2),0])
assert speed(P,D)<d and speed(P+D,D)>1
assert max(error(P),error(P+D))<1e-8 and error(P+D/2)>.99999
# Piecewise affine generators at every stage, cancel to first order at both ends.
i,j,k=np.eye(3)
def variable(s):
    U=unit(2*pi*s*j)
    V=unit(2*pi*s*(j+k)/np.sqrt(2))
    return unit(pi*i)@U@V@U.conj().T@V.conj().T
for t in [0.,1.]:
    assert indirect(variable(t))<1e-10
    assert np.linalg.norm(variable(t+1e-5)-variable(t-1e-5))/2e-5<1e-6
assert indirect(variable(.5))>1-1e-10
test=[]
for s in np.linspace(0,1,301):
    test.append(dict(fraction=s,one_slope=error(P+s*D),
                     changing=indirect(variable(s)),fast_affine=error((pi+2*pi*s)*i),
                     sharp_family=error((1-s)*L+s*R)))
save(name+'-controls',test)
miss=6*binom.sf(4,9,.02)+2*binom.sf(28,32,.53)
power=1-6*binom.sf(4,9,.02)-2*binom.cdf(28,32,.98)
assert miss<.001 and power>.95
trials=[]
for case,p in [('perfect',.98),('one fast',.53)]:
    high=rng.binomial(9,.98,size=(50000,6))
    phase=rng.binomial(32,[p,.98],size=(50000,2))
    pass_all=(high.min(axis=1)>=5)&(phase.min(axis=1)>=29)
    trials.append(dict(case=case,pass_rate=pass_all.mean(),risk_union=miss,
                       power_lower=power,joint_calibration_failure=.001))
save(name+'-trials',trials)
fig,(a,b)=figure(name,'What can happen between two perfect exchanges?',(10.9,4.3))
a.semilogx([1+r['turns'] for r in rows],[100*r['midpoint'] for r in rows],color=blue,marker='o',ms=4,label='Exact endpoints, both speeds bounded')
a.axhline(100*np.sin(d/8),color=green,ls='--',label='Sharp limit')
a.set(xlabel='One plus the number of hidden full turns',ylabel='Worst midpoint error (% of total)',title='A single fixed interaction',ylim=(-.02,.62))
a.legend(loc='lower right',fontsize=8)
for key,c,label in [('changing',orange,'Changing interaction'),('one_slope',blue,'Only one speed bounded'),('sharp_family',green,'Both speeds bounded')]:
    b.plot([nlo+width*r['fraction'] for r in test],[100*r[key] for r in test],color=c,label=label)
b.set(xlabel='Total input action',ylabel='Worst error (% of total)',title='Ways to miss a complete failure',ylim=(-4,135))
b.legend(fontsize=8,ncol=2,loc='upper center')
finish(fig,name)
