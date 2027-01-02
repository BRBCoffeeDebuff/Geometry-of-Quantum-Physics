"""Three motion envelopes. Fit all intervals, retain missing records, bound union over anchors."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.stats import binom
from scipy.integrate import quad
from itertools import combinations
from math import comb,acos,cos,sin,pi,exp
name='threepatches'
P=1/64;pm=P-.00025;pp=P+.00025
K=1.05;rad=pi/180;eta=rad;delta=rad/2
D=2*(K*acos(1-2*pp)+eta+delta)
N=20000;gross=.0001
def cover(u,r,width):
    x=np.sort(u);n=len(x)
    nxt=np.searchsorted(x,x+width,side='right')
    prev=np.zeros(n+1,dtype=int)
    for _ in range(r):
        take=nxt-np.arange(n)+prev[nxt]
        prev[:-1]=np.maximum.accumulate(take[::-1])[::-1]
    return n-int(prev[0])
def brute(x,r,w):
    if len(x)<=r:return 0
    return min(sum(not any(a<=v<=a+w for a in anchors) for v in x)
               for anchors in combinations(x,r))
def power():
    risk=binom.sf(8,N,gross);rows=[];fail=risk
    assert 3*(D+2*delta)<pi
    for k in range(4):
        s=k*(D+2*delta)/2
        mass=sin(s)
        assert abs(quad(lambda a:sin(a)/2,pi/2-s,pi/2+s)[0]-mass)<1.e-9
        miss=pm*(1-mass)
        term=comb(N,k)*pm**k*binom.cdf(16,N-k,miss)
        rows.append(dict(k=k,length_deg=D/rad,coverage_upper=mass,miss=miss,union_term=term))
        fail+=term
    save(name+'-risk',rows)
    print('size and power',risk,1-fail)
    windows=[(0,27),(63,72),(108,117),(153,180)]
    assert 36*rad>D
    n=40000000;t=.00009
    tail=12*exp(-n*t**2/(2*(pp+gross+t/3)))
    cond=[]
    for lo,hi in windows:
        a=(lo+.5)*rad if lo else 0
        b=(hi-.5)*rad if hi<180 else pi
        num=1 if lo==0 or hi==180 else 2
        p=pm*(cos(a)-cos(b))/2
        assert p>2*num*(gross+t)
        cond.append(dict(lo=lo,hi=hi,starts_per_cut=n,fields=num,minimum=p,twice_margin=2*num*(gross+t),family_bound=tail))
    save(name+'-binary',cond)
def trial(mode,rng):
    x=rng.uniform(-1,1,N)
    if mode=='pile':x=.998+.002*rng.random(N)
    z=x[x>=1-2*P];n=len(z)
    u=np.sqrt(1-z*z)*np.cos(rng.uniform(0,2*pi,n))
    if mode=='fresh':y=rng.uniform(-1,1,n)
    elif mode=='random':
        c=rng.uniform(-1,1,n);y=c*z+np.sqrt(1-c*c)*u
    elif mode=='four':
        h=rng.choice([0,60,120,180],n)*rad
        y=np.cos(h)*z+np.sin(h)*u
    else:
        h=rng.choice([0,90,180],n,p=[.125,.75,.125])*rad
        y=np.cos(h)*z+np.sin(h)*u
    a=np.arccos(np.clip(y,-1,1))
    # Nonlinear readout errors of bounded size.
    a=np.clip(a+delta*np.sin(23*a),0,pi)
    missed=0
    if mode=='damaged':
        ids=rng.choice(n,min(8,n),replace=False)
        a[ids[:4]]=rng.uniform(0,pi,len(ids[:4]))
        a=np.delete(a,ids[4:]);missed=len(ids[4:])
    out=cover(a,3,D)
    assert len(a)+missed==n
    if mode in ('damaged','three','pile'):assert out<=8
    return n,missed,out,a
def main():
    rng=np.random.default_rng(8708)
    power()
    enum=[]
    for n in range(1,12):
        for r in [1,2,3]:
            for j in range(10):
                v=rng.integers(0,24,n)
                t=cover(v,r,4)
                assert t==brute(v,r,4)
                enum.append(dict(n=n,r=r,test=j,miss=t))
    save(name+'-small',enum)
    rows=[];summary=[]
    fig,ax=figure(name,'How much of the next reading can three movements reach?',(11.1,4.3))
    examples=[]
    for mode in ['three','fresh','random','four','damaged','pile']:
        counts=[]
        for j in range(100):
            n,lost,x,a=trial(mode,rng);counts.append(x)
            rows.append(dict(model=mode,block=j,starts=N,early=n,missing=lost,uncovered=x,reject=int(x>8)))
            if j==0 and mode in ('three','fresh'):
                examples.extend(dict(model=mode,id=i,deg=b/rad) for i,b in enumerate(a))
                b=ax[int(mode=='fresh')]
                b.hist(a/rad,bins=np.arange(0,181,5),color=blue if mode=='fresh' else green,edgecolor='white')
                if mode=='three':
                    for h in [0,90,180]:b.axvspan(h-D/(2*rad),h+D/(2*rad),alpha=.12,color=green)
                b.set(title=('Three movements' if mode=='three' else 'Fresh power split')+f', {x} outside best cover',
                   xticks=[0,45,90,135,180],xlim=(0,180),xlabel='Final polar angle (degrees)',ylabel='First A records per 5°')
        summary.append(dict(model=mode,blocks=100,min=min(counts),median=np.median(counts),max=max(counts),
                            rejected=sum(x>8 for x in counts)))
    save(name+'-data',rows);save(name+'-trials',summary);save(name+'-angles',examples);finish(fig,name)
if __name__=='__main__':main()
