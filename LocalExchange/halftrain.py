"""Measure only relations and compare entropy and candidate-list size."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.stats import binom
from math import comb,factorial,log2,sqrt
from itertools import permutations
tol=1e-9
rng=np.random.default_rng(69007)
def H(z):
    z=np.asarray(z)
    z=z[z>1e-15]
    return -(z@np.log2(z))
def sectors(n,s):
    w=np.array([i for i in range(2**n) if i.bit_count()==s])
    F=np.array([[(-1)**((x&i).bit_count()%2) for i in w] for x in range(1<<n)])
    return w,F
def matching(n,s):
    r=min(s,n-s)
    w,F=sectors(n,s)
    # Each distinct set of disjoint pairs, without order.
    patterns=sorted({tuple(sorted(tuple(sorted((u[2*i],u[2*i+1]))) for i in range(r)))
               for u in permutations(range(n))})
    M=[]
    b=max(s,n-s)
    cross=factorial(b)//factorial(b-r)
    for a in patterns:
        permitted=np.array([all(((j>>i)^(j>>k))&1 for i,k in a) for j in w])
        for ans in range(1<<r):
            sig=np.array([(-1)**sum(((ans>>z)&1)*((j>>i)&1) for z,(i,k) in enumerate(a)) for j in w])
            M.append(sig*permitted/sqrt(cross*2**r))
    M=np.array(M)
    residual=np.max(abs(M.T@M-np.eye(len(w))))
    assert residual<tol
    channel=(F@M.T)**2/len(w)
    assert np.max(abs(channel.sum(axis=1)-1))<tol
    info=0
    support=[]
    for j,row in enumerate(channel.T):
        post=row/row.sum()
        info+=row.mean()*(n-H(post))
        support.append(np.sum(post>tol))
        a=patterns[j>>r]
        ans=j%(1<<r)
        for x in np.nonzero(post>tol)[0]:
            y=sum((((x>>i)^(x>>k))&1)<<z for z,(i,k) in enumerate(a))
            assert ans==y
    assert max(support)==min(support)==2**(n-r) and abs(info-r)<tol
    # Independently test X and Y distributions and entropy on random directions.
    worst=-1
    for _ in range(80):
        v=rng.normal(size=len(w))+1j*rng.normal(size=len(w))
        v/=np.linalg.norm(v)
        state=np.zeros(2**n,complex)
        state[w]=v
        mat=np.ones((1,1))
        for _ in range(n):mat=np.kron(mat,[[1,-1j],[1,1j]])/sqrt(2)
        h=abs(F@v)**2/(2**n)
        assert np.max(abs(abs(mat@state)**2-h))<tol
        worst=max(worst,n-H(h))
    assert worst<=n/2+tol
    # A competing complete measurement, each projected Walsh vector.
    ch=(F@F.T)**2/(len(w)*2**n)
    unit=n-H(ch[0])
    assert np.max(abs(ch.sum(axis=0)-1))<tol
    return dict(n=n,s=s,rank=len(w),outputs=len(M),residual=residual,possible=min(support),
            pairs=info,best_random=worst,walsh=unit)
save('halftrain-checks',[matching(n,s) for n in range(1,7) for s in range(n+1)])
def one(n):
    k=np.arange(n+1)
    density=(n-2*k)**2/n
    y=density>0
    return (binom.pmf(k,n,.5)[y]*density[y])@np.log2(density[y])
edges=[dict(n=n,symmetric=one(n),pairs=1) for n in list(range(2,35))+[48,64,100,128,512,2048]]
save('halftrain-edge',edges)
data=[]
for p in [.5,.25,.05]:
    for n in list(range(1,17))+[24,32,48,64,128,256,512,1024,2048,4096]:
        k=np.arange(n+1)
        w=binom.pmf(k,n,p)
        h=w@np.minimum(k,n-k)
        lo=h+(w[1]+w[-2])*max(0,one(n)-1) if n>=3 else h
        upper=min(n*.5*(1-w[0]-w[-1]),n*H([p,1-p])-H(w))
        assert lo<=upper+tol
        fixed=(n//2)*2*p*(1-p)
        if p==.5:
            r=n//2
            form=n/2-n/2*(comb(2*r,r)/4**r)
            assert abs(h-form)<tol
        data.append(dict(p=p,n=n,fixed=fixed,pair=h,improved=lo,upper=upper,
              holevo=n*H([p,1-p])-H(w),ceiling=n*.5,clocked_fair=n if p==.5 else ''))
save('halftrain-data',data)
N=1800
K=30000
cut=int(np.ceil(N*(6/16+4/16)/2))
trials=[]
for name,p in [('joint',6/16),('fixed',4/16)]:
    arr=rng.multinomial(N,[2/16,8/16,6/16] if name=='joint' else [.25,.5,.25],K)
    se=sqrt(p*(1-p)/(K*N))
    freq=arr[:,2].mean()/N
    assert abs(freq-p)<5*se
    risk=binom.cdf(cut-1,N,p-.01) if name=='joint' else binom.sf(cut-1,N,p+.01)
    assert risk<.001
    trials.append(dict(case=name,N=N,batches=K,mean_answers=(arr[:,1]+2*arr[:,2]).mean()/N,
            cutoff=cut,two_answers=p,simulated=freq,se=se,adverse_error=risk))
save('halftrain-trials',trials)
fig,(a,b)=figure('halftrain','A long train of fair markers gives about half a readable bit each',(10.8,4.05))
z=[u for u in data if u['p']==.5 and u['n']>=2]
for key,c,label in [('holevo',gray,'quantum information'),('upper',orange,'classical upper bound'),('pair',blue,'joint pairing'),('fixed',green,'preset pairs')]:
    a.semilogx([u['n'] for u in z],[u[key]/u['n'] for u in z],color=c,label=label,lw=1.8)
a.set(xlabel='number of markers',ylabel='bits per marker',ylim=(0,1.04))
a.legend(fontsize=8,loc='upper left')
z=[u for u in edges if u['n']<=32]
b.axhline(1,color=blue,ls='--',label='one exact relative sign')
b.plot([u['n'] for u in z],[u['symmetric'] for u in z],color=orange,marker='.',label='symmetric readout')
b.set(title='Only one excitation in the whole train',xlabel='number of markers',ylabel='bits given one excitation',ylim=(.74,1.11))
b.legend(fontsize=8,loc='lower right')
finish(fig,'halftrain')
