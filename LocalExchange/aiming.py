"""Two-sided integer bounds on the worst adaptive optical moment. Note 67X."""
from math import isqrt,ceil,exp,log,pi,sqrt,comb
from functools import lru_cache
from fractions import Fraction as F
from collections import defaultdict
from common import np,save,figure,finish,blue,orange,green,gray
rng=np.random.default_rng(67024)
Q,R=10**12,10**17
G,J=2048,32
n=12

@lru_cache(None)
def cosine(a,b):
    """Integer bracket, scaled by R, for cos(pi*a/b), b a power of two."""
    if not a:
        return R,R
    if 2*a==b:
        return 0,0
    if 2*a>b:
        l,h=cosine(b-a,b)
        return -h,-l
    l,h=cosine(a,b//2)
    return isqrt(R*(l+R)//2),isqrt(R*(h+R)//2)+1

def shifts(g,j,up):
    den=cosine(1,16*j)[0] if up else R
    rows=[]
    for i in range(j+1):
        row=[]
        for k in range(4):
            a=i+2*j*k
            l,h=cosine(a,8*j)
            if up:
                v=-((-g*max(abs(l),abs(h)))//(2*den))
            else:
                v=g*max(0,l,-h)//(2*den)
            q=g*abs(np.cos(pi*a/(8*j)))/2
            if up:
                assert q/np.cos(pi/(16*j))<=v+1e-8
            else:
                assert v<=q+1e-8
            row.append(v)
        rows.append(row)
    return rows

def terminal(t,g,D,up):
    # exp((t/100)/g) in [1+x+x^2/2,1+x+x^2/(2(1-x))].
    x=F(t,100*g)
    y=1+x+x*x/(2*(1-x)) if up else 1+x+x*x/2
    u,v=y.numerator,y.denominator
    start=15*g//4
    vals=[0]*(start+1)
    scale=Q
    for k in range(start+1,D+1):
        scale=(scale*u+(v-1 if up else 0))//v
        vals.append(scale-Q)
    assert max(vals)<2**59
    return np.array(vals[:0:-1]+vals,dtype=np.int64)

def dp(t,g,j,up,steps=12,policies=False):
    moves=shifts(g,j,up)
    width=max(max(row) for row in moves)
    val=terminal(t,g,steps*width,up)
    plans=[]
    for step in range(steps):
        size=len(val)-2*width
        best=np.full(size,-1,dtype=np.int64)
        if policies:
            choice=np.zeros(size,dtype=np.int32)
        for i,row in enumerate(moves):
            average=np.zeros(size,dtype=np.int64)
            for h in row:
                average+=val[width-h:width-h+size]
                average+=val[width+h:width+h+size]
            average=(average+(7 if up else 0))//8
            if policies:
                choice[average>best]=i
            np.maximum(best,average,out=best)
        if policies:
            plans.append(choice)
        val=best
    assert len(val)==1
    if policies:
        return int(val[0]),plans[::-1],moves
    return int(val[0])

def photon(t):
    # Upper bound on E exp(-t Y/100) - 1. Count both possible hot lamps.
    p=F(19,40)
    delta=F(0)
    for k in (11,12):
        y=F(998*k-1000,1002)-F(39,4)
        x=y*t/100
        s=a=F(1)
        for j in range(1,23):
            a*=x/j
            s+=a
        delta+=2*F(998,1000)**12*comb(n,k)*p**k*(1-p)**(n-k)*(1/s-1)
    return ceil(delta*Q)

def design(t,upper):
    # All rates represented in units of 1/Q. log(1+x) <= x.
    thresholds=np.arange(500,951,dtype=np.int64)
    null=thresholds*t*10000-upper
    rates=-thresholds[None,:]*np.arange(40,101)[:,None]*10000-mgfs[:,None]
    best=np.argmax(rates,axis=0)
    alt=rates.max(axis=0)
    def required(level,r):
        return np.where(r>0,(level+r-1)//np.maximum(1,r),10**16)
    need=np.maximum(required(6908*(Q//1000),null),required(2996*(Q//1000),alt))
    i=int(need.argmin())
    blocks=int(need[i])
    return dict(tilt=t,upper_scaled=upper,photon_tilt=int(best[i])+40,
                cutoff_ppm=int(thresholds[i]),wave_rate=int(null[i]),photon_rate=int(alt[i]),
                blocks=blocks,false=exp(-blocks*int(null[i])/Q),miss=exp(-blocks*int(alt[i])/Q))

mgfs=np.array([photon(t) for t in range(40,101)],dtype=np.int64)
choices=[design(t,dp(t,G,J,True)) for t in [82,90,100,110,120,130]]
save('aiming-design',choices)
pick=min(choices,key=lambda w:w['blocks'])
print(pick,flush=True)
t=pick['tilt']
rows=[]
for g,j in [(128,J),(512,J),(1024,J),(G,4),(G,8),(G,16),(G,J),(4096,J),(G,64)]:
    low,high=[dp(t,g,j,y)/Q for y in (False,True)]
    assert low<=high
    rows.append(dict(g=g,angles=j,lower=low,upper=high,relative=(high-low)/low))
save('aiming-data',rows)
assert rows[6]['relative']<.02
# Single step starting at an arbitrary noncentral point near the kink.
# Use the same shifts and rounding but no feedback.
test=[]
for x in (3.5,3.625,3.75,3.875,4):
    angles=np.linspace(0,pi/8,8193)
    q=np.cos(angles[:,None]+pi*np.arange(8)/4)/2
    vals=np.expm1(t/100*np.maximum(0,x+q-3.75)).mean(axis=1)
    pair=[]
    for up in [False,True]:
        delta=np.array(shifts(G,J,up))/G
        q=np.concatenate([delta,-delta],axis=1)
        pair.append(np.expm1(t/100*np.maximum(0,x+q-3.75)).mean(axis=1).max())
    assert pair[0]<=vals.max()+1e-8 and pair[1]>=vals.max()-1e-8
    test.append(dict(x=x,lower=pair[0],direct=vals.max(),upper=pair[1]))
save('aiming-check',test)

def convolution(steps):
    # Opposite directions occur in pairs. Aggregate by signed multiplicities.
    dist={(0,0,0,0):1}
    for _ in range(n):
        out=defaultdict(int)
        for a,p in dist.items():
            for j in range(4):
                for k in [-1,1]:
                    out[a[:j]+(a[j]+k,)+a[j+1:]]+=p
        dist=out
    v=abs(np.array(list(dist))@steps)
    return np.expm1(t/100*np.maximum(v-3.75,0))@np.array(list(dist.values()))/(8**n)

base=convolution(.5*np.cos(pi*np.arange(4)/4))
half=convolution(.5*np.cos(pi*np.arange(4)/4+pi/8))
env=convolution(.5*np.cos(pi*(2*np.arange(4)+1)/16)/np.cos(pi/16))
# An independent propagation uses an interior policy. We track both its
# virtual rounded totals and the actual field in the physical interferometer.
low,plans,dirs=dp(t,G,J,False,policies=True)
N=500000
x=np.zeros(N,dtype=int)
real=np.zeros(N)
direct=np.zeros(N)
dirs=np.array(dirs)
for j in range(n):
    k=plans[j][x+len(plans[j])//2]
    noise=rng.integers(8,size=N)
    shift=pi*k/(8*J)
    z=np.exp(1j*(pi*noise/4+shift))
    real+=abs((1+z)/2)**2-.5
    direct+=np.cos(pi*noise/4)/2
    x+=np.sign(z.real).astype(int)*dirs[k,noise%4]
trials=[]
for name,val,ref in [('rounded policy',x/G,low/Q),('actual policy',real,''),
                    ('fixed',direct,base)]:
    y=np.expm1(t/100*np.maximum(abs(val)-3.75,0))
    se=y.std(ddof=1)/sqrt(N)
    if ref!='':
        assert abs(y.mean()-ref)<5*se+1e-9
    else:
        assert y.mean()<=pick['upper_scaled']/Q+5*se
    trials.append(dict(case=name,reference=ref,mean=y.mean(),se=se))
save("aiming-trials",trials)
save("aiming-compare",[dict(fixed=base,half=half,lower=low/Q,upper=pick['upper_scaled']/Q,
          envelope=env,leaked=np.expm1(t/100*2.25),full_blocks=99556,
          partial_blocks=52882,adaptive_blocks=pick['blocks'])])
fig,(a,b)=figure('aiming','How much does feedback help a wave?')
a.bar([0,1,2,3],[base,half,low/Q,env],color=[blue,blue,green,orange])
a.errorbar([2],[low/Q],yerr=[[0],[(pick['upper_scaled']-low)/Q]],capsize=6,color=gray,fmt='none')
a.set(xticks=range(4),xticklabels=['Aligned','Halfway','Adaptive','Envelope'],
      title='Bounds on the exponential moment',ylabel='Moment minus one')
a.ticklabel_format(axis='y',style='sci',scilimits=(0,0))
ids=[row for row in rows if row['angles']==J]
for key,col in [('lower',blue),('upper',orange)]:
    b.plot([v['g'] for v in ids],[v[key] for v in ids],'o-',label=key.capitalize(),color=col)
b.set(title='Hold the angular grid fixed',xlabel='Steps per unit heat')
b.ticklabel_format(axis='y',style='sci',scilimits=(0,0))
b.legend()
finish(fig,'aiming')
