"""Minimum conditional information for a prescribed failure rate under a hard angular cap."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.special import roots_legendre,rel_entr
from scipy.optimize import brentq,minimize
from scipy.stats import binom
name='memoryangle'
pi=np.pi
ln=np.log(2)
rng=np.random.default_rng(80014)
F=1/3
d0=np.arcsin(np.sqrt(F))
d1=np.arccos(1-2*F)
def quad(m):
    z,w=roots_legendre(m)
    z=(z+1)/2
    return z,z*w
z,w=quad(320)
def kl(q,p):
    return (rel_entr(q,p)+rel_entr(1-q,1-p))/ln
def ring(L,z,w):
    p=np.arctan2(z,np.cos(L)*np.sqrt(1-z*z))/pi
    return p,w*np.sin(L)**2
def tilt(p,k):
    return p/(p+(1-p)*np.exp(-k))
def solve(L,z=z,w=w):
    p,W=ring(L,z,w)
    base=(1-np.cos(L))/2
    bound=np.sin(L)**2
    assert abs(W@p-base)<2e-8
    result=dict(cap=np.degrees(L),unassisted=base,unlimited=bound,lambda_nat=None,
                bits=None,binary=None)
    if L<d0-1e-12:
        return result
    if L>=d1-1e-12:
        result.update(bits=0.,binary=0.,lambda_nat=0.)
        return result
    k=np.inf if abs(L-d0)<1e-12 else brentq(lambda k:W@tilt(p,k)-F,0,60)
    result.update(lambda_nat=k,bits=W@kl(tilt(p,k),p),binary=kl(F,base))
    assert result['bits']+1e-7>=result['binary']
    return result
caps=[0,np.radians(35),d0,*np.radians([36,40,45,51,60,70]),d1,np.radians(75),pi/2]
rows=[solve(L) for L in caps]
curves=[solve(d) for d in np.linspace(d0,d1,141)]
n=260000
samples=[]
for L,r in zip(caps,rows):
    if r['bits'] is None:
        continue
    # Fix the old arrow at +z by rotational invariance. Use a random azimuth
    # of the actual preparation and measure a sign directly in 3 dimensions.
    t=np.sqrt(rng.random(n))
    az=rng.uniform(0,2*pi,n)
    v=np.sqrt(1-t*t)
    s=np.stack((v*np.cos(az),v*np.sin(az),t),axis=1)
    # If no information is needed turn just far enough to hit the target.
    Luse=min(L,d1)
    p=np.arccos(np.minimum(1.,t*np.cos(Luse)/(v*np.sin(Luse))))/pi
    k=r['lambda_nat']
    q=tilt(p,k) if np.isfinite(k) else (p>0).astype(float)
    choose=rng.random(n)<q
    phi=az+pi+rng.uniform(-1,1,n)*pi*p
    phi[~choose]=az[~choose]+rng.uniform(-1,1,(~choose).sum())*pi*(1-p[~choose])
    out=np.stack((np.sin(Luse)*np.cos(phi),np.sin(Luse)*np.sin(phi),
                  np.full(n,np.cos(Luse))),axis=1)
    actual=(np.sum(s*out,axis=1)<0)
    assert np.array_equal(choose,actual)
    info=np.log2(np.where(actual,q,1-q)/np.where(actual,p,1-p))
    samples.append(dict(cap=r['cap'],turn=np.degrees(Luse),n=n,negative=actual.mean(),
                        info_bits=info.mean(),se=info.std()/np.sqrt(n),
                        predicted=r['bits'],first_harmonic=abs(np.mean(np.exp(1j*phi)))))
    assert abs(actual.mean()-F)<.006 and abs(info.mean()-r['bits'])<.012
# Finite channel with several rings of allowed output coordinates at 45 degrees.
# Cyclic symmetrization permits uniform angular weights on each ring. Count
# all sign changes from dot products. Optimize ring weights, then the tilt.
L=pi/4
ref=solve(L)
checks=[]
for m in [12,24,48,96,192,384]:
    angle=2*pi*(np.arange(m)+.37)/m
    height=np.sqrt((np.arange(m*4)+.5)/(4*m))
    src=np.column_stack((np.sqrt(1-height**2),np.zeros_like(height),height))
    hit=[]
    for d in np.linspace(0,L,6):
        dst=np.stack((np.sin(d)*np.cos(angle),np.sin(d)*np.sin(angle),
                      np.full(m,np.cos(d))),axis=1)
        hit.append(((src@dst.T)<0).mean(axis=1))
    P=np.stack(hit,axis=1)
    def opt(k):
        B=1+np.expm1(k)*P
        def loss(q):
            return -np.log(B@q).mean()
        def grad(q):
            return -np.mean(B/(B@q)[:,None],axis=0)
        res=minimize(loss,np.ones(6)/6,method='SLSQP',jac=grad,
                     bounds=[(0,1)]*6,constraints={'type':'eq','fun':lambda q:q.sum()-1},
                     options={'ftol':1e-12})
        assert res.success
        return res.x,res.fun
    k=brentq(lambda k:tilt(P@opt(k)[0],k).mean()-F,0,8,xtol=1e-10)
    q,neg=opt(k)
    info=(k*F+neg)/ln
    checks.append(dict(azimuths=m,heights=4*m,rings=6,outer_weight=q[-1],
                       fitted_lambda=k,discrete=info,continuum=ref['bits'],
                       difference=info-ref['bits']))
assert abs(checks[-1]['difference'])<.003
p,W=ring(L,z,w)
k=brentq(lambda b:W@kl(tilt(p,b),p)-.05,0,10)
p0=W@tilt(p,k)+.01
p1=F-.01
risk=[dict(n=9000,threshold=2700,upper_null=p0,lower_ideal=p1,
           false_reject=binom.sf(2699,9000,p0),miss=binom.cdf(2699,9000,p1))]
for key,vals in [('data',rows),('curve',curves),('trials',samples),('grid',checks),('risk',risk)]:
    save(name+'-'+key,vals)
fig,(a,b)=figure(name,'Extra knowledge can compensate for a shorter turn',(11.0,4.2))
x=np.linspace(0,90,700)
a.plot(x,np.sin(np.radians(x))**2,label='full preparation known',color=orange)
a.plot(x,np.sin(np.radians(x)/2)**2,label='arrow alone',color=blue)
a.axhline(1/3,color=gray,ls='--')
a.scatter(np.degrees([d0,d1]),[F,F],color=[orange,blue],zorder=4)
a.set(xlabel='Maximum turn (degrees)',ylabel='Largest negative return probability',xlim=(0,90),ylim=(0,1.02))
a.legend(fontsize=8,loc='upper left')
for key,col,lab in [('bits',blue,'sharp bound'),('binary',gray,'discard height information')]:
    b.plot([r['cap'] for r in curves],[r[key] for r in curves],color=col,label=lab)
b.scatter([r['cap'] for r in samples],[r['info_bits'] for r in samples],color=orange,label='direct samples',s=17,zorder=4)
b.set(xlabel='Maximum turn (degrees)',ylabel='Extra information for a 1/3 negative rate (bits)',xlim=(34,78),ylim=(0,None))
b.legend(fontsize=8)
finish(fig,name)
print(rows[5],risk)
