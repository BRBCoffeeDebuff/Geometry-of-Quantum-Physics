"""Finite hidden delay menus in the 78R experiment. All arrival laws fixed before readout."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.special import ndtr,ndtri,rel_entr,roots_legendre
from scipy.integrate import quad
from fractions import Fraction as F
from itertools import combinations_with_replacement
from math import exp,pi,sqrt
name='delaymenu'
rng=np.random.default_rng(78025)

# Discrete theorem tests. Work in substeps and unnormalized integer masses.
def check_integer(weights,m,k,d):
    density=np.array(weights,dtype=np.int64)
    mass=int(density.sum())
    skew=np.pad(density,(0,d))-np.pad(density,(d,0))
    rem=np.zeros(k,dtype=np.int64)
    np.add.at(rem,np.arange(len(skew))%k,skew)
    grid=np.zeros((m-1)*k+1,dtype=np.int64)
    grid[::k]=1
    raw=np.convolve(grid,skew)
    tv=F(int(abs(raw).sum()),2*m*mass)
    residue=F(int(abs(rem).sum()),2*mass)
    price=residue+F(d,k*m)
    return tv,residue,min(price,F(1))
tested=[]
for m in (1,2,5,7,13,23):
    for k in (2,3,5,7):
        count=eq=0
        for seq in combinations_with_replacement(range(4),5):
            if seq[-1]==0: continue
            w=seq+seq[-2::-1]
            for d in range(1,2*k+2):
                obs,rem,upper=check_integer(w,m,k,d)
                assert rem<=obs<=upper
                count+=1
                eq+=int(obs==upper and upper<1)
        tested.append(dict(menu=m,substeps=k,checks=count,equal_below_one=eq))
assert sum(t['checks'] for t in tested)>=10000
save(name+'-integer',tested)

# Jitter J measured in spacings, truncated at +/-5 sigma. Menu centers 0,...,M-1.
norm=1-2*ndtr(-5)
def density(t,s):
    z=t/s
    return np.where(abs(z)<=5,np.exp(-z*z/2)/(s*sqrt(2*pi)*norm),0.)
def finite(t,s,m):
    # local pulse indices that could contribute at the observation time
    i=np.floor(t).astype(int)
    result=np.zeros_like(t)
    for j in range(-int(5*s)-1,int(5*s)+2):
        k=i+j
        result+=density(t-k,s)*((k>=0)&(k<m))
    return result/m
def gaussint(s,m,d,order):
    centers=np.r_[np.arange(m),np.arange(m)+d]
    cuts=np.unique(np.round(np.r_[centers-5*s,centers,centers+5*s],11))
    x,w=roots_legendre(order)
    half=np.diff(cuts)/2
    t=cuts[:-1,None]+half[:,None]*(1+x)
    return float(half@(abs(finite(t,s,m)-finite(t-d,s,m))@w)/2)
def bins(s,m,d,res):
    # Exact masses from normal CDF differences. Repeat by convolving with the comb.
    half=round(5*s*res)
    assert abs(half-5*s*res)<1e-8
    mass=np.diff(ndtr(np.arange(-half,half+1)/(s*res)))/norm
    z=np.zeros(len(mass)+(m-1)*res)
    for i in range(m): z[i*res:i*res+len(mass)]+=mass/m
    assert abs(z.sum()-1)<1e-11
    u=round(d*res)
    assert abs(u-d*res)<1e-8
    diff=np.pad(z,(0,u))-np.pad(z,(u,0))
    remainder=np.pad(diff,(0,(-len(diff))%res)).reshape(-1,res).sum(axis=0)
    return float(abs(diff).sum()/2),float(abs(remainder).sum()/2)
def bound(s,d,m):
    q=exp(-2*pi*pi*s*s)
    return min(1,d/m+4/pi*q/(1-q**3)+4*ndtr(-5))
data=[]
for m in (100,7,127):
    for s in (.1,.2,.3,.4,.5,.6,.7,.8,.9,1.):
        for d in (0,.4,.5,1):
            coarse,_=bins(s,m,d,500)
            fine,wrap=bins(s,m,d,5000)
            a=gaussint(s,m,d,48)
            b=gaussint(s,m,d,192)
            u=bound(s,d,m)
            assert abs(fine-b)<.00002,(m,s,d,a,b,fine)
            assert fine<=u+1e-10 and wrap<=fine+1e-10
            # Bins and d are aligned, including the truncation. This also
            # tests the general inequality on a discretized measurement.
            assert fine<=wrap+d/m+1e-10
            data.append(dict(menu=m,jitter_steps=s,shift_steps=d,bins500=coarse,bins5000=fine,
                     order48=a,order192=b,wrapped_bins=wrap,finite_bound=u))
save(name+'-data',data)

# A distinguishing reader accepts where the unshifted density is larger.
samples=[]
for m,s,d in [(100,.1,.4),(100,.3,.4),(100,.8,.4),(7,.8,.5),(127,.5,1)]:
    n=200000
    def yes(offset):
        t=rng.integers(0,m,n)+s*ndtri(ndtr(-5)+rng.random(n)*norm)+offset
        return np.mean(finite(t,s,m)>finite(t-d,s,m))
    left= yes(0)
    right=yes(d)
    expected=next(a['bins5000'] for a in data if
                 (a['menu'],a['jitter_steps'],a['shift_steps'])==(m,s,d))
    assert abs(left-right-expected)<.008
    samples.append(dict(menu=m,jitter_steps=s,shift_steps=d,pairs=n,unshifted=left,shifted=right,
                        difference=left-right,prediction=expected))
save(name+'-samples',samples)

# Negative controls. Local reader checks the residue BEFORE timestamp noise.
controls=[]
M=100
s=.8
d=.4
variance=s*s*(1-10*exp(-25/2)/(sqrt(2*pi)*norm))
for setting in ['zero','public','electronic','equal_variance','cell_uniform']:
    n=200000
    def read(flag):
        time=rng.integers(0,M,n).astype(float)+flag*d
        if setting=='equal_variance':
            time+=rng.choice([-1,0,1],n,p=[variance/2,1-variance,variance/2])
        if setting=='public':
            j=s*ndtri(ndtr(-5)+rng.random(n)*norm)
            time=(time+j)-j
        if setting=='cell_uniform':
            time+=rng.random(n)
            mark=time<d
        else: mark=abs(time-np.rint(time))<.1
        if setting=='electronic':
            timestamp=time+rng.normal(0,s,n)
            assert np.std(timestamp-time)>.79
        return mark.mean()
    rate=read(0)-read(1)
    expected=d/M if setting=='cell_uniform' else 1.
    assert abs(rate-expected)<.008
    controls.append(dict(model=setting,menu=M,shift=d,TV=expected,observed=rate,
                         wrapped=0 if setting=='cell_uniform' else 1,claimed_bound=expected))
# Two very narrow bands separated by M+1/2 steps. Same wrapped law after half-step shift.
# For atoms this is exact, and a common sub-quarter-step broadening keeps supports disjoint.
obs,rem,wrong=check_integer([1]+[0]*(2*M)+[1],M,2,1)
assert (obs,rem,wrong)==(1,0,F(1,200))
controls.append(dict(model='two_bands',menu=M,shift=.5,TV=obs,observed='exact',wrapped=rem,
                     claimed_bound=wrong))
save(name+'-controls',controls)

# Photon calculation in ps. Separate the measurement jitter from the physical delay.
# 78R settings with nonzero support. Each repeated name occurs twice.
E='13 15 17 24 25 28 34 37 48 78'.split()
p=np.array([.5 if e in ['15','25','34','78'] else .25 for e in E])
assert abs(2*sum(p)-7)<1e-15
delays=np.array([(1000 if e in ['13','28'] else 0)+z for i,e in enumerate(E) for z in (.4*i,4)])
A=delays[:,None]+(np.arange(100)+.5)*10
scale=np.hypot(50,30)
def ungated(x,sd=scale):
    return (ndtr((-250-x)/sd)+ndtr((x-2250)/sd)).mean(axis=1)
def phi(z): return exp(-z*z/2)/sqrt(2*pi)
x,w=roots_legendre(64)
miss=sum((5*w0*phi(5*z)/norm)*ungated(A+40*z) for w0,z in zip(w,x))
infinite=ungated(A,np.hypot(scale,8))
second=[]
for i,row in enumerate(A):
    def tails(t):
        return phi(t)*float(ungated(np.array([row+8*t,row-8*t])).sum())
    correction=quad(tails,5,np.inf,epsabs=1e-15)[0]
    second.append((infinite[i]-correction)/norm)
assert max(abs(miss-second))<1e-8
photon=.05+.95*(miss@np.repeat(p,2))/7
save(name+'-photon',[dict(path=e,setting=v,offset_ps=delays[i],ideal=p[i//2],gate_miss=miss[i],
                  by_subtraction=second[i],observed=.95*p[i//2]*(1-miss[i]))
                  for i,(e,v) in enumerate((e,v) for e in E for v in e)])
def div(a,b):return rel_entr(a,b)+rel_entr(1-a,1-b)
def evaluate(label,u):
    D=8*u
    lower=max(0,min(1-D,1-u,1-D-u+2*D*u))/7
    a=(lower-.01)/2
    b=(photon+.01)/2
    r=183/4096
    risk=exp(-2048*div(r,a)) if a>r else 1.
    power=1-exp(-2048*div(184/4096,b))
    return dict(case=label,tv=u,wave=lower,photon=photon,protected_wave=lower-.01,
                protected_photon=photon+.01,n=2048,cutoff=183,risk=risk,power=power)
trials=[evaluate('nominal',bound(.8,.4,100)),evaluate('rounded',.004006)]
assert trials[1]['risk']<.001 and trials[1]['power']>.998
save(name+'-trials',trials)
fig,(a,b)=figure(name,'Can the arrival time give away the route?',(11,4.05))
t=np.linspace(42,46,2501)
for scale,c,label in [(.2,orange,'2 ps'),(.8,blue,'8 ps')]:
    a.plot(t*10,M*finite(t,scale,M),color=c,label=label,lw=2)
    a.plot(t*10,M*finite(t-.4,scale,M),'--',color=c,lw=1.4)
a.set(title='Same path shifted by 4 ps (dashed)',xlabel='Arrival time relative to first option (ps)',
      ylabel='Density relative to a flat menu',xlim=(420,460),ylim=(0,2.15))
a.legend(title='Physical jitter',fontsize=9,loc='upper right')
z=[r for r in data if r['menu']==M and r['shift_steps']==.4]
for key,c,label,style in [('finite_bound',green,'Certified upper bound','--'),
                          ('bins5000',blue,'Whole pulse time','o-'),('wrapped_bins',orange,'Time modulo 10 ps','.-')]:
    b.semilogy([r['jitter_steps']*10 for r in z],[max(1e-8,r[key]) for r in z],style,
               color=c,label=label,lw=2,ms=4)
b.set(title='Best difference in two firing probabilities',xlabel='Jitter scale before truncation (ps)',
      ylabel='Total variation',ylim=(1e-8,2))
b.legend(fontsize=9)
finish(fig,name)
