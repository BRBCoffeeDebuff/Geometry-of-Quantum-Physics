"""66Y. Sharp timing channel comparison and a rational enclosure over all normal shifts."""
from common import np,save,figure,finish,blue,orange,green,gray
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import pi,exp,sqrt
from scipy.special import ndtr,ndtri
from scipy.integrate import quad

# Bound 1/sqrt(2pi) using alternating series for the two terms in Machin's identity.
def atan(q):
    a=sum((-1)**j*F(1,(2*j+1)*q**(2*j+1)) for j in range(20))
    return a,a+F(1,41*q**41)


l,h=atan(5)
r,s=atan(239)
pl,ph=16*l-4*s,16*h-4*r
unit=10**18
K=398942280401432677
assert 2*ph*K*K<=unit**2<=2*pl*(K+1)**2


@lru_cache(None)
def Q(x):
    # Integer bounds for unit times the normal upper tail on [0,6.5].
    assert F(0)<=x<=F(13,2)
    a,b=x.numerator,x.denominator
    v,w=a*unit,b
    mid=0
    for j in range(129):
        mid+=(-1)**j*(v//(w*(2*j+1)))
        v*=a*a
        w*=2*b*b*(j+1)
    assert v<259*w
    lo=unit//2-((mid+131)*(K+1)//unit+1)
    hi=unit//2-((mid-131)*K//unit)+2
    assert 0<lo<=hi and hi-lo<200
    return lo,hi


def plus(s,d):
    # upper bound on unit * (Q(s)-Q(s+d))
    return Q(s)[1]-Q(s+d)[0]


def minus(d):
    return unit-2*Q(d/2)[1]


assert Q(F(6,5))[0]*100>11*unit
assert minus(F(3,2))*2>unit
assert minus(F(3,100))-plus(F(0),F(3,100))>Q(F(5))[1]
checks=[]
d=F(3,100)
while d<F(3,2):
    e=min(5*d/4,F(3,2))
    largest=-unit*unit
    count=0
    for i in range(12):
        for j in range(i,50):
            x,y=F(i,10),F(j,10)
            a,b=Q(x+F(1,10))[0],Q(y+F(1,10))[0]
            bound=(plus(x,d)-minus(d)+plus(y,e))*unit-2*a*b
            assert bound<0
            largest=max(largest,bound)
            count+=1
    checks.append(dict(lo=str(d),hi=str(e),boxes=count,upper=float(F(largest,unit**2))))
    d=e
save('timedpair-certificate',checks)
pairs=[(0,1),(0,2),(1,2)]
def finite(P):
    # Each row is the input law when facing one of the two possible partners.
    actions=[]
    for M in P:
        actions.append(np.array([np.asarray(M)@t for t in product((0.,1.),repeat=len(M[0]))]))
    def xor(p,q):
        return p+q-2*p*q
    def total(a,b,c):
        return xor(a[0],b[0])+xor(a[1],c[0])+xor(b[1],c[1])
    best=max(total(*v) for v in product(*actions))
    reduced=max(total(*v) for v in product(*actions)
                if any((q==0).all() for q in v))
    assert abs(best-reduced)<1e-11
    return best/3


scan=[]
for r in np.arange(101)/100:
    windows=[[r,1-r,0],[0,1-r,r]]
    indicator=[[(1+r)/2,(1-r)/2],[(1-r)/2,(1+r)/2]]
    w=finite([windows]*3)
    y=finite([indicator]*3)
    assert max(abs(w-(2+max(r,2*r*(1-r)))/3),abs(y-(2+r)/3))<1e-10
    scan.append(dict(distance=r,window=w,binary=y,normal=(2+r)/3))
save('timedpair-scan',scan)
extra=finite([[[.1,.9],[.6,.4]],[[.4,.3,.3],[.2,.6,.2]],[[.1,.7,.2],[.2,.2,.6]]])
rows=[]
for d in [.1,.25,.5,1.,1.5,2.,2*ndtri(.55)]:
    tv=2*ndtr(d/2)-1
    for n in [50,500,5000]:
        # Condition on a constant third bit. Optimize the second Gaussian test
        # by its likelihood ratio for each candidate first test.
        p=np.arange(n+1)/n
        g=ndtr(ndtri(p)-d)
        a=np.maximum(1-2*p,0)
        u=np.full_like(a,-np.inf)
        u[a>0]=d/2+np.log(a[a>0])/d
        gains=p-g+a*ndtr(u)-ndtr(u-d)
        est=(2+max(gains))/3
        value=quad(lambda t:exp(-t*t/2)/sqrt(2*pi),-d/2,d/2,epsabs=1e-13)[0]
        assert abs(value-tv)<1e-12 and abs(est-(2+tv)/3)<1e-10
        rows.append(dict(d=d,steps=n,tv=tv,normal=est,integral=value,asymmetric=extra))
save('timedpair-data',rows)
# Independent ideal pulse and counter simulation. Only designated lamps have signal.
rng=np.random.default_rng(66025)
N=20000
ctx=rng.integers(0,3,N)
bits=rng.random((N,3))<.0001
count=rng.choice(3,N,p=[.03,.96,.01])
for m in [0,1]:
    use=np.flatnonzero((count>m)&(rng.random(N)<.85))
    bits[use,np.array(pairs)[ctx[use],rng.integers(0,2,len(use))]]=True
# A and B take the exclusive left sliver when facing each other. C always says yes.
private=rng.uniform(0,10,(N,3))
local=np.zeros_like(bits)
local[:,2]=(ctx!=0)
for i in [0,1]:
    local[:,i]=(private[:,i]+(ctx!=0)<1.) & ((ctx==0)|(ctx==i+1))
# Leaked timing pad recovers the partner and permits exact disagreement.
leak=private+(ctx!=0)[:,None]-private
broken=np.zeros_like(bits)
broken[:,2]=(ctx!=0)
broken[:,0]=leak[:,0]<.5
trials=[]
for label,signals in [('optics',bits),('uniform delays',local),('leaked pad',broken)]:
    for i,(j,k) in enumerate(pairs):
        group=signals[ctx==i]
        hist=np.bincount(group@[4,2,1],minlength=8)
        trials.append(dict(case=label,setting=i,N=len(group),points=sum(group[:,j]^group[:,k]),
                           **{f'p{m:03b}':v for m,v in enumerate(hist)}))
save('timedpair-trials',trials)
fig,(a,b)=figure('timedpair','Two timing clues with equal distinguishability can lead to different scores')
a.fill_between([0,10],0,.1,alpha=.34,color=blue,label='First partner')
a.fill_between([1,11],0,.1,alpha=.33,color=orange,label='Second partner')
a.set(xlabel='Relative arrival time',ylabel='Probability density',ylim=(0,.14))
a.legend(ncol=2,fontsize=8)
for name,label,c in [('window','Uniform window',orange),('normal','Gaussian or binary',blue)]:
    b.plot([r['distance'] for r in scan],[r[name] for r in scan],c=c,label=label)
b.set(xlabel='Total variation distance',ylabel='Maximum mean disagreement')
b.legend(fontsize=8)
finish(fig,'timedpair')
