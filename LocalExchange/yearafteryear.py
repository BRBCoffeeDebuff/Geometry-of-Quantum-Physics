"""Entropy of finite records. Exact state or word laws versus actual trajectories."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.stats import binom
name='yearafteryear'
def entropy(p):
    v=p[p>0]
    return -v@np.log2(v)
def exact(mode,n):
    if mode in ('flip','coin'):
        p=.18 if mode=='flip' else .5
        w=np.arange(1<<n);num=sum((((w>>i)^(w>>(i+1)))&1 for i in range(n-1)),np.zeros_like(w))
        return .5*p**num*(1-p)**(n-1-num)
    if mode=='rotation':
        a=np.array([[1,1],[1,0],[0,1],[0,0]])
        v=np.column_stack([a,1-a])
        word=v[:,np.arange(n)%4]@(1<<np.arange(n-1,-1,-1))
    else:
        k=6 if mode=='wheel' else n
        v=np.arange(1<<k)
        word=sum(((v>>(j%k))&1)<<(n-1-j) for j in range(n))
    return np.bincount(word,minlength=1<<n)/len(word)
def sample(mode,rng,N,depth):
    x=rng.normal(size=(N,3));x/=np.linalg.norm(x,axis=1)[:,None]
    r=rng.integers(64,size=N)
    u,v=rng.random((2,N));u0=u.copy();v0=v.copy()
    w=np.zeros(N,dtype=int)
    for j in range(depth):
        if mode=='baker':
            a=(u>=.5).astype(int)
            u=2*u-a;v=(v+a)/2
        elif mode=='wheel':
            a=r//32;r=2*r%64+a
        else:
            a=x[:,2]>0
            if mode=='rotation':x[:,0],x[:,2]=x[:,2].copy(),-x[:,0].copy()
            else:
                flip=rng.random(N)<(.18 if mode=='flip' else .5)
                x[flip,0]*=-1;x[flip,2]*=-1
        w=2*w+a
    if mode=='baker':
        for j in range(depth):
            a=(v>=.5).astype(int);v=2*v-a;u=(u+a)/2
        assert max(np.max(abs(u-u0)),np.max(abs(v-v0)))<1.e-9
    return w
def main():
    rng=np.random.default_rng(8711)
    N=262144;depth=12
    modes=['rotation','flip','coin','wheel','baker']
    rows=[];summary=[];probs=[]
    fields=len(modes)*sum(2**i for i in range(1,depth+1))
    radius=np.sqrt(np.log(2*fields/.01)/(2*N))
    fig,(a,b)=figure(name,'A long run needs a continuing source of randomness or stretch',(11.2,4.2))
    for mode,col,title in zip(modes,[gray,orange,blue,green,'#9c6090'],
                 ['Fixed quarter turn','18% random flip','Fair random flip','Six-bit wheel','Square baker']):
        path=sample(mode,rng,N,depth)
        values=[];bias=[];old=0.
        for n in range(1,depth+1):
            law=exact(mode,n)
            f=np.bincount(path>>(depth-n),minlength=1<<n)/N
            err=np.max(abs(law-f));H=entropy(law)
            assert abs(law.sum()-1)<1.e-9 and err<radius
            target=dict(rotation=min(n,2),wheel=min(n,6),flip=1+(n-1)*entropy(np.array([.18,.82])),coin=n,baker=n)[mode]
            assert abs(H-target)<1.e-9
            rows.append(dict(model=mode,n=n,exact_bits=H,additional=H-old,empirical=entropy(f),
                          N=N,largest_probability_error=err,simultaneous=radius,seen=sum(f>0)))
            if n==5:
                probs.extend(dict(model=mode,word=f'{i:05b}',exact=v,sample=f[i]) for i,v in enumerate(law))
            old=H;values.append(H);bias.append(entropy(f)-H)
        summary.append(dict(model=mode,exact=values[-1],sample_gap=bias[-1],support=sum(law>0),
                           first_third_agreement=np.mean((((path>>(depth-1))^(path>>(depth-3)))&1)==0)))
        x=np.arange(1,depth+1);a.plot(x,values,color=col,label=title,lw=2.2,ls='--' if mode=='baker' else '-')
        if mode in ['baker','wheel','flip']:b.plot(x,bias,color=col,label=title,lw=1.9,marker='.',ms=6)
    a.set(xlabel='Number of launches',ylabel='Exact record entropy (bits)',title='Fair flips and the baker coincide')
    b.set(xlabel='Number of launches',ylabel='Estimate minus exact (bits)',title='Sampling can obscure the rate')
    a.legend(fontsize=8);b.legend(fontsize=9)
    save(name+'-data',rows);save(name+'-trials',summary);save(name+'-words',probs)
    save(name+'-risk',[dict(N=100,agreement_threshold=10,size=binom.sf(9,100,.02),
                             miss=binom.cdf(9,100,.48))])
    finish(fig,name)
if __name__=='__main__':main()
