"""Limited random phase mixing for the multi-launch comparison."""
from itertools import product
from math import factorial, exp,lgamma,log,sqrt,comb
from scipy.stats import binom
from scipy.linalg import hadamard
from common import np,save,figure,finish,blue,orange,green,gray
rng=np.random.default_rng(67020)
d,n,t=2048,96,.009
turns=np.array([1,1j,-1,-1j])

def envelope(j,s=1.,d=d,n=n,t=t):
    return min(1.,exp(log(d*n)+lgamma(j+1)+j*log(s/(d*t))))

def exact():
    # Coefficients of X^a conjugate(X)^b added one arm at a time.
    tables=[]
    for dim in (2,4,6):
        v=rng.normal(size=dim)+1j*rng.normal(size=dim)
        v/=np.linalg.norm(v)
        z=np.array(list(product(turns,repeat=dim)))
        energy=abs(z@v)**2
        p=np.zeros((19,19),complex)
        p[0,0]=1.
        for b in v:
            out=np.zeros_like(p)
            for i,j in product(range(19),repeat=2):
                for k in range(i+1):
                    for l in range(k%4,j+1,4):
                        out[i,j]+=comb(i,k)*comb(j,l)*b**k*b.conjugate()**l*p[i-k,j-l]
            p=out
        for a in (1,2,3,4,8,12,16,18):
            mean=(energy**a).mean()
            assert abs(p[a,a]-mean)<1e-9*max(1.,mean) and mean<=(1+1e-9)*factorial(a)
            tables.append(dict(modes=dim,power=a,enumerated=mean,expanded=p[a,a].real,
                              bound=factorial(a)))
    save('phasepeaks-exact',tables)

def controlled_masks():
    # Uniform and focused sign patterns on 64 coordinates. Enumerate the
    # correlation on a random ordered pair of distinct nonzero directions.
    H=hadamard(64)
    flat=H[np.arange(64)//8,np.arange(64)%8]
    assert np.all(abs(H@flat)==8)
    values=[]
    for a in range(1,64):
        for b in range(1,64):
            if a!=b:
                values.append(flat[0]*flat[a]*flat[b]*flat[a^b])
    avg=np.mean(values)
    prob=2/64
    assert abs(prob+(1-prob)*avg)<1e-12
    # The random address change only permutes the power spectrum.
    family=np.concatenate([H,H*flat])
    S=family@H.T
    energy=S**2/(2*d*64)
    peak=(energy[:,None,:]+energy[None,:,:]).max(axis=2)
    weights=np.repeat([prob/64,(1-prob)/64],64)
    yes=(peak*2048>1+t*2048)
    rate=weights@yes@weights
    assert abs(rate-(1-(1-prob)**2))<1e-10
    assert np.min(peak[yes])>=.015625-1e-10
    # Each pulse is four times the previous one until a high output has paid.
    # The first such pulse exceeds 3/4 of energy spent thus far.
    c=int(50000)
    kinds=rng.random((c,8,2))<prob
    labels=rng.integers(0,64,size=kinds.shape)+64*(~kinds)
    done=np.zeros(c,bool)
    total=np.zeros(c)
    previous=np.zeros(c)
    for i in range(8):
        power=(~done)*2048*4**i
        total+=power
        a,b=labels[:,i,0],labels[:,i,1]
        hottest=(energy[a]+energy[b]).max(axis=1)*power
        previous=np.maximum(previous,hottest)
        done|=previous>1+t*total
    target=1-(1-prob)**16
    assert abs(done.mean()-target)<5*sqrt(target*(1-target)/c)
    # Check on the actual full array. Arm labels 0..63 form a subcube.
    Hbig=hadamard(d,dtype=np.int8).astype(float)/sqrt(d)
    for _ in range(24):
        a,b=rng.integers(128,size=2)
        x=np.zeros(d,complex)
        x[:64]=(1-1j)*(family[a]+1j*family[b])/16
        assert abs(np.linalg.norm(x)-1)<1e-10
        assert abs(max(abs(Hbig@x)**2)-peak[a,b])<1e-10
    save('phasepeaks-controls',[dict(flat_fourth=avg,mixed_fourth=prob+(1-prob)*avg,
                single=rate,adaptive_lower=target,adaptive_sample=done.mean(),
                max_total=total.max(),ten_or_more=binom.sf(9,64,rate))])

def waves():
    out=[]
    for rank in (1,3):
        peaks=[]
        a=rng.normal(size=(d,rank))+1j*rng.normal(size=(d,rank))
        a/=np.linalg.norm(a)
        for _ in range(40):
            z=rng.choice(turns,(100,d))
            f=sum(abs(np.fft.fft(z*v,axis=1,norm='ortho'))**2 for v in a.T)
            assert abs(f.sum(axis=1)-1).max()<1e-9
            peaks.extend(f.max(axis=1))
        out.append(dict(rank=rank,launches=len(peaks),mean_peak=np.mean(peaks),
                        above_threshold=sum(np.array(peaks)>t)))
    save('phasepeaks-optics',out)

def photons():
    # For the uniform occupied mode, use the exact phase mask distribution
    # for an independent photon via its average. Also sample full optics below.
    q=0.
    term=1.
    for m in range(n+1):
        if m:
            term*=1-(m-1)/d
        q+=comb(n,m)*term*2.**-n
    B=40000
    ports=rng.integers(d,size=(B,n))
    absent=rng.random((B,n))>.5
    labels=np.where(absent,np.arange(n)+d,ports)
    collision=(np.diff(np.sort(labels,axis=1),axis=1)==0).any(axis=1)
    assert abs(collision.mean()-(1-q))<5*sqrt(q*(1-q)/B)
    # Explicit independent masks, Fourier propagation and sampling, in 32 arms.
    small=32
    a=rng.normal(size=small)+1j*rng.normal(size=small)
    a/=np.linalg.norm(a)
    obs=[]
    for _ in range(20):
        z=rng.choice(turns,size=(512,12,small))
        cdf=np.cumsum(abs(np.fft.fft(a*z,axis=2,norm='ortho'))**2,axis=2)
        j=(rng.random((512,12,1))>cdf).sum(axis=2)
        j=np.where(rng.random(j.shape)<.5,j,small+np.arange(12))
        obs.extend((np.diff(np.sort(j,axis=1),axis=1)==0).any(axis=1))
    ref=1-sum(comb(12,m)*2.**-12*np.prod(1-np.arange(m)/small) for m in range(13))
    assert abs(ref-np.mean(obs))<5*sqrt(ref*(1-ref)/len(obs))
    save('phasepeaks-trials',[dict(d=d,blocks=B,expected=1-q,sample=collision.mean()),
            dict(d=small,blocks=len(obs),expected=ref,sample=np.mean(obs))])
    return binom.cdf(9,64,1-q)

exact()
controlled_masks()
waves()
miss=photons()
rows=[]
for k in range(1,19):
    p=envelope(k)
    held=envelope(k,1.01)
    rows.append(dict(moment=k,distinct_arms=2*k,wave=p,held=held,
        false_upper=binom.sf(9,64,p),held_false=binom.sf(9,64,held),miss=miss))
assert rows[-1]['false_upper']<.001 and miss<.05
save('phasepeaks-data',rows)
fig,(x,y)=figure('phasepeaks','Rare bright spots need stronger control')
indices=[a['distinct_arms'] for a in rows]
x.semilogy(indices,[a['wave'] for a in rows],color=blue,marker='.',label='Flat mixer')
x.semilogy(indices,[a['held'] for a in rows],color=green,ls='--',label='1% excess allowed')
x.set(xlabel='Distinct arms with independent controls',ylabel='Upper probability per block',
      title='Guarantee for 96 launches')
x.legend(fontsize=8.5)
j=np.arange(1,9)
y.plot(j,1-(1-2/64)**(2*j),'o-',color=orange,label='Four-wise independent example')
y.axhline(rows[-1]['wave'],color=blue,ls='--',label='36-wise independent bound')
y.set(xlabel='Bright pulses attempted in one block',title='Stopping after a focused pulse',
      ylabel='Block success probability',ylim=(0,.52),xticks=j)
y.legend(fontsize=8.5)
finish(fig,'phasepeaks')
