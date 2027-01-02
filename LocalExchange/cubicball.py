"""Positive cubic radial mask, clock projection and a quadratic alias."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.special import roots_legendre
from scipy.optimize import brentq
import mpmath as mp
from functools import lru_cache

name="cubicball"
rng=np.random.default_rng(71013)
mp.mp.dps=55

@lru_cache(None)
def nodes(n):
    u,w=roots_legendre(n)
    return (u+1)/2,w/2

def spatial(d,z,n):
    r,w=nodes(n)
    return (d+3)*(d+2)*(d+1)/2*np.dot(w*r*r*(1-r)**d,np.sinc(z*r/np.pi))

def clock(z,n):
    r,w=nodes(n)
    weight=3*w*(1-r)**4*(1+4*r)
    return np.dot(weight,np.cos(z*r)),np.dot(weight,.5*r*r*np.sinc(z*r/np.pi))

def formula(z):
    if z==0:
        return 1.,1/28
    u=mp.mpf(float(z))
    h=360*(u*u+u*mp.sin(u)-4*(1-mp.cos(u)))/u**6
    neg=180*((4-mp.cos(u))*u*u+9*u*mp.sin(u)-24*(1-mp.cos(u)))/u**8
    return float(h),float(neg)

def lower(s):
    return .01 if s<=20 else 80/s**3

rows=[]
for z in [0,.1,1,3,4,8,20,80]:
    h,neg=formula(z)
    assert lower(z*z)<=neg<=1/28
    for n in [10,128]:
        hs=spatial(3,z,n)
        ht,dt=clock(z,n)
        err=max(abs(hs-h),abs(ht-h),abs(dt-neg))
        if n==128:
            assert err<1e-9
        rows.append(dict(z=z,n=n,formula=h,spatial=hs,temporal=ht,
                         negative_slope=neg,integrated=dt,floor=lower(z*z),error=err))
save(name+'-data',rows)

# Failure control. The quadratic response locally increases.
z1=7*np.pi/2
q=spatial(2,z1,128)
z2=brentq(lambda x: spatial(2,x,128)-q,z1+.01,2*z1)
assert z2>z1+.01 and abs(spatial(2,z2,128)-q)<1e-10
aliases=[]
for d in range(4):
    a=spatial(d,z1,128)
    b=spatial(d,z2,128)
    slope=(spatial(d,z1+.00001,128)-spatial(d,z1-.00001,128))/.00002
    if d==2:
        assert slope>0 and abs(a-b)<1e-9
    if d==3:
        assert slope<0 and b<a
    aliases.append(dict(degree=d,z1=z1,z2=z2,first=a,second=b,slope_z1=slope,delta=b-a))
save(name+'-alias',aliases)

# Periodic fields depending on x_1 and time, R=T=1. Real cosines.
size=256
x=np.arange(size)*2*np.pi/size
fields=[]
for label,pairs in [('free',[(1,1),(3,3),(4,4)]),
                    ('low',[(1,2),(3,3),(4,2),(0,4),(3,4)]),
                    ('high',[(80,81)])]:
    diff=np.zeros((size,size))
    wave=np.zeros_like(diff)
    for k,o in pairs:
        tone=rng.normal()*np.cos(k*x[None,:]-o*x[:,None]+rng.uniform(0,2*np.pi))
        diff+=(clock(o,128)[0]-spatial(3,k,128))*tone
        wave+=(k*k-o*o)*tone
    band=max(max(p) for p in pairs)**2
    a,b=np.sqrt(np.mean(diff**2)),np.sqrt(np.mean(wave**2))
    assert lower(band)*b-1e-11<=a<=b/28+1e-11
    if label=='high':
        assert a<.01*b
    fields.append(dict(case=label,band_squared=band,delta_rms=a,waveop_rms=b,
                       lower_rms=lower(band)*b,upper_rms=b/28,low_band_claim=.01*b))
save(name+'-fields',fields)

tests=[]
for label,z in [('match',3.),('driven',np.sqrt(10.))]:
    signal=clock(z,128)[0]-spatial(3,3.,128)
    observed=rng.normal(signal,.04,1600).mean()
    worst=0. if label=='match' else -.01
    margin=(.005-.001)/.001
    bound=np.exp(-margin**2/2)
    assert bound<.001 and abs(observed-signal)<.005
    assert abs(signal)<1e-9 if label=='match' else signal<=worst
    tests.append(dict(case=label,omegaT=z,kR=3,signal=signal,mean=observed,
                      conservative=worst,threshold=-.005,risk_bound=bound))
save(name+'-trials',tests)

fig,(a,b)=figure(name,'One ball and the recording at its center',(11,4.2))
r=np.linspace(0,1,401)
a.plot(r,(1-r)**3,color=blue,label="space, per volume")
a.plot(r,(1-r)**4*(1+4*r),color=orange,label="time, per interval")
a.set(xlabel="Distance or absolute time as fraction of limit",ylabel="Weight relative to peak",title="The two positive masks")
a.legend()
z=np.geomspace(.4,80,480)
b.loglog(z,[formula(t)[1] for t in z],color=blue,label="actual slope magnitude")
b.loglog(z,[lower(t*t) for t in z],color=orange,linestyle="--",label="guarantee")
b.axvline(np.sqrt(20),color=gray,lw=1,ls=":")
b.set(xlabel="Scaled wave number or frequency",ylabel="Change per squared frequency",title="High frequencies lose sensitivity")
b.legend()
finish(fig,name)
