"""65D. Compare the Airy approximation, a discrete optimum and a physical mixer."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import eig_banded
from scipy.special import airy,ai_zeros
from itertools import combinations

rng=np.random.default_rng(65004)
root=-ai_zeros(1)[0][0]


def curvature(n):
    r=1/np.sqrt(n)
    return (n*n-1)*(1+2*r)/(12*(2+2*r))


def optimal(n,N,price,cap=None,cut=False):
    j=np.arange(N)
    h=np.zeros((n,N))
    h[0]=(j%n==0)+1/n-price*(j if cap is None else np.minimum(j,cap))
    for d in range(1,n):
        h[d,:-d]=(n-d)/n**2
        if cut:
            h[0,-d:]+=(n-d)/n**2
    values,z=eig_banded(h,lower=True,select='i',select_range=(N-1,N-1))
    return values[0],abs(z[:,0])


def score(n,f):
    assert abs(f@f-1)<1.e-10
    j=np.arange(len(f))
    p=f[::n]@f[::n]
    y=np.convolve(f,np.ones(n)/n)
    return p,y@y,j@(f*f)


def profile(n,s,end=12,weights=True):
    j=np.arange(end*s)
    base=airy((j+1)/s-root)[0]
    if weights:
        base*=1/np.sqrt(n)+(j%n==0)
    return base/np.linalg.norm(base)


def row(n,s,end,mode,f):
    p,q,mu=score(n,f)
    loss=1+1/np.sqrt(n)-p-q
    lim=curvature(n)*4*root**3/27
    return dict(n=n,scale=s,cutoff=end,mode=mode,mean=mu,p=p,q=q,loss=loss,
                scaled=mu**2*loss,limit=lim,ratio=mu**2*loss/lim)


data=[]
for n in [2,3,4,5,8]:
    for s in [4,8,16,32,64,128]:
        _,v=optimal(n,12*s,curvature(n)/s**3)
        for mode,f in [('free',v),('weighted',profile(n,s)),('smooth',profile(n,s,weights=False))]:
            out=row(n,s,12,mode,f)
            data.append(out)
            if s==128 and mode!='smooth':
                assert abs(out['ratio']-1)<.05
save('dialmean-data',data)
tails=[]
for end in [3,4,5,6,8,10,12]:
    tails.append(row(4,32,end,'cut',profile(4,32,end)))
for d in [0,512,4096,32768]:
    u=profile(4,32)
    if d:
        v=np.zeros(d+1)
        v[:len(u)]=np.sqrt(.999)*u
        v[-1]=np.sqrt(.001)
        u=v
    tails.append(row(4,32,d,'late',u))
save('dialmean-tail',tails)


def bounds(N):
    lo,v=optimal(4,N,1/64,32)
    hi,_=optimal(4,N,1/64,32,True)
    # Tail pays 1/2 and its extra cut diagonal is at most (3+2+1)/16.
    assert 1.375 < lo <= hi+1.e-12
    return lo,hi,v


cuts=[]
for N in [32,40,48,64,80,128]:
    lo,hi,_=bounds(N)
    cuts.append(dict(sites=N,lower=lo,upper=hi,gap=hi-lo))
save('dialmean-cuts',cuts)
lower,computed,f=bounds(64)
assert abs(lower-computed)<1.e-9 and abs(computed-cuts[-1]['upper'])<1.e-9
upper=1.39316953807  # rational certificate in checks/mean_bound.py
assert computed<upper


def propagate(name,f,switch=False):
    n=4
    N=len(f)
    phi=2*np.pi*np.arange(N)/N
    columns=np.zeros((N+n-1,N,n),complex)
    for j in range(n):
        for d,amp in enumerate(f):
            columns[j+d,d,j]=amp
    columns=np.fft.fft(columns,axis=1,norm='ortho')
    a=columns.reshape(-1,n)
    assert np.max(abs(a.conj().T@a-np.eye(n)))<1.e-10
    delay=np.zeros(N)
    for j in range(n):
        delay+=(abs(columns[j:j+N,:,j])**2).sum(axis=1)/n
    assert abs(delay-f*f).max()<1.e-10
    if switch:
        delay[:]=0.
        delay[0]=1.
        phi=2*np.pi*np.arange(n)/n
        columns=np.exp(1j*np.outer(phi,np.arange(n)))[None,:,:]/2
    k=np.arange(N)
    single=(k%n==0)-np.minimum(k,32)/64
    cases=[]
    for i,j in combinations(range(4),2):
        for angle in np.pi*np.arange(4)/2:
            wave=(columns[:,:,i]+np.exp(1j*angle)*columns[:,:,j])/np.sqrt(2)
            prob=(abs(wave)**2).sum(axis=0)
            cases.append((prob,.25+1.5*np.cos(angle+(j-i)*phi)))
    q=np.mean([a@b for a,b in cases])
    p,z,mu=score(n,f)
    theory=p+z-np.minimum(k,32)@(f*f)/64
    expected=delay@single+q
    assert abs(expected-(2 if switch else theory))<1.e-9
    runs=100000
    sd=rng.multinomial(runs,delay)
    count=rng.multinomial(runs,np.ones(len(cases))/len(cases))
    pair=sum(rng.multinomial(t,a)@b for t,(a,b) in zip(count,cases))
    observed=(sd@single+pair)/runs
    return dict(case=name,late=delay[33:].sum(),mean=delay@k,phase=q,expected=expected,
                observed=observed,upper=upper,reject=int(observed>upper+.06))


delayed=np.r_[np.sqrt(.98)*f,np.sqrt(.02)]
trials=[propagate('bank',f),propagate('late',delayed),propagate('flag',f,True)]
assert [r['reject'] for r in trials]==[0,0,1]
save('dialmean-trials',trials)
fig,(a,b)=figure('dialmean','How much does a late report matter?')
a.bar(np.arange(20),f[:20]**2,width=.74,color=[blue if j%4==0 else green for j in range(20)])
a.set(xticks=range(0,20,2),title='First 20 delays in the test bank',xlabel='Added delay in slots',ylabel='Fraction of incident power')
for name,label,c in [('free','Direct optimization',blue),('weighted','Airy envelope',orange)]:
    points=[r for r in data if r['n']==4 and r['mode']==name]
    b.plot([r['mean'] for r in points],[r['scaled'] for r in points],'.-',color=c,label=label)
b.axhline(points[0]['limit'],color=green,ls='--',label='Large-mean limit')
b.set(title='Four dial positions',xscale='log',xlabel='Mean added delay in slots',
      ylabel='Mean delay squared × score loss')
b.legend(fontsize=8)
finish(fig,'dialmean')
