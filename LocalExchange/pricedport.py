"""66D. Capacity of a charged record. Enumerate swaps without a huge dense bath."""
from common import np,save,figure,finish,blue,orange,green,gray
from itertools import product
rng=np.random.default_rng(66004)


def cap(levels,m,z):
    g=np.array(levels)
    weights=z**np.arange(len(g))
    return np.minimum(g[1:],m*g[:-1])@weights[1:]/(g@weights)


def theory(c):
    t=np.array([0.,1.,1.5,2.,3.])
    return np.max(((c+c*c/2)*t-c*c*t*t/2)/3)


def optimize(d,c,reps=36):
    # Coordinate ascent on full complex effects. Maximize a linear functional
    # on one matrix at a time by diagonalizing its coefficient.
    best=-1
    for k in range(reps):
        effects=[]
        for _ in range(3):
            V,_=np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))
            effects.append((V*rng.uniform(0,c,d))@V.conj().T)
        for _ in range(42):
            for i in rng.permutation(3):
                val,vec=np.linalg.eigh(np.eye(d)-effects[(i+1)%3]-effects[(i+2)%3])
                effects[i]=(vec*(c*(val>0)))@vec.conj().T
        result=sum(np.trace((np.eye(d)-effects[i])@effects[(i+1)%3]).real for i in range(3))/(3*d)
        best=max(best,result)
    return best


def trace_opt(d,c):
    best=-1
    # Extreme one-direction effects on independent vectors, with optional zero.
    for k in range(32):
        effects=[np.zeros((d,d)) for i in range(3)]
        for i in range(3):
            v=rng.normal(size=d)+1j*rng.normal(size=d)
            effects[i]=c*np.outer(v,v.conj())/np.vdot(v,v)
        for _ in range(34):
            for i in range(3):
                val,V=np.linalg.eigh(np.eye(d)-effects[(i+1)%3]-effects[(i+2)%3])
                effects[i]=c*np.outer(V[:,-1],V[:,-1].conj()) if val[-1]>0 else np.zeros((d,d))
        result=sum(np.trace((np.eye(d)-effects[i])@effects[(i+1)%3]).real for i in range(3))/(3*d)
        best=max(best,result)
    return best


def receiver(g,m,z,dephase=False):
    # Explicit matched indices for each input level. Mode 0 is a chosen ray in
    # the blank, mode 1 its orthogonal direction. Unmatched modes stay put.
    g=np.array(g)
    levels=np.repeat(np.arange(len(g)),g)
    weights=z**levels
    weights/=weights.sum()
    n=len(weights)
    index=np.arange(n*(1+m))
    energy=np.r_[levels,np.tile(levels+1,m)]
    for k in range(1,len(g)):
        lo=np.where(levels==k-1)[0]
        dst=np.concatenate([lo+(j+1)*n for j in range(m)])
        src=np.where(levels==k)[0]
        length=min(len(dst),len(src))
        src,dst=src[:length],dst[:length]
        index[src],index[dst]=dst,src
    assert np.array_equal(index[index],np.arange(len(index)))
    assert np.array_equal(energy[index],energy)
    assert abs((z**energy)[index]-z**energy).max()<1.e-12
    bath_in=np.r_[weights,np.zeros(m*n)]
    distribution=bath_in[index]
    eta=distribution[n:].sum()
    assert abs(eta-cap(g,m,z))<1.e-10
    assert abs((np.tile(levels,m+1)@distribution)+eta-levels@weights)<1.e-10
    # Propagate the actual remaining blank after each fresh bath interaction.
    def step(rho,j):
        phase=np.exp(2j*np.pi*j/3)
        V=np.array([[1.,1.],[phase,-phase]])/np.sqrt(2)
        X=V.conj().T@rho@V
        # For each bath input keep both components if uncoupled, only the
        # orthogonal component on the blank if the first was swapped out.
        A=np.ones((n,2))
        A[:,0]=index[:n]<n
        result=X*((A.T*weights)@A)
        return V@result@V.conj().T,(np.trace(X)-np.trace(result)).real
    scores=[]
    for j in range(3):
        X,f=step(np.eye(2)/2,j)
        if dephase:
            X=np.diag(X.diagonal())
        Y,s=step(X,(j+1)%3)
        assert abs(f+s+np.trace(Y)-1)<1.e-10
        scores.append(s)
    if not dephase:
        assert abs(np.mean(scores)-eta*(.5-eta/8))<1.e-10
    return dict(gap=-np.log(z),marks=m,levels=len(g),bath_states=n,eta=eta,score=np.mean(scores),
                blank_cost=np.log(1+3*m*z/2))


rows=[]
for m,z in [(1,1/3),(3,1/3),(1,.95)]:
    for n in range(2,11):
        for g in [[1]*n,[3**i for i in range(n)]]:
            rows.append(receiver(g,m,z))
rows.append(receiver([1]*32,1,.95))
save('pricedport-data',rows)

checks=[]
for c,d in product([.22,.45,.68,.75,.8,.843,.85,.9,.95,1.],[2,3,4]):
    est=optimize(d,c,15)
    sharp=theory(c)
    trace=trace_opt(d,c)
    assert est<=sharp+1.e-10 and trace<=c*(.5-c/8)+1.e-10
    checks.append(dict(cap=c,dimension=d,spectral=est,upper=sharp,spectral_gap=sharp-est,
                       trace=trace,trace_bound=c*(.5-c/8)))
save('pricedport-check',checks)
trials=[]
for name,g,m,z,dephase in [('expanded',[3**k for k in range(10)],3,1/3,False),
                           ('dephased',[3**k for k in range(10)],3,1/3,True),
                           ('single',[3**k for k in range(10)],1,1/3,False),
                           ('thin bath',[1]*10,3,1/3,False),
                           ('small charge',[1]*32,1,.95,False)]:
    row=receiver(g,m,z,dephase)
    score=rng.binomial(300000,row['score'])/300000
    trials.append(dict(case=name,**row,observed=score,
                       rejects_single=int(score>.20) if z==1/3 else -1,
                       rejects_stochastic=int(score>1/3+.0075)))
save('pricedport-trials',trials)
fig,(a,b)=figure('pricedport','More microscopic states can make the same visible charge easier to raise')
x=np.linspace(0,1,301)
a.plot(x,[theory(y) for y in x],c=blue,label='Operator limit only')
a.plot(x,x*(.5-x/8),c=green,label='One state per mark')
a.axhline(1/3,ls='--',color=gray,label='Stochastic ceiling')
a.set(xlabel='Activation limit',ylabel='Largest allowed second-port score',ylim=(0,.56))
a.legend(fontsize=8)
for m,rich,col,lab in [(3,True,blue,'Three per mark, growing bath'),(1,True,green,'One per mark, growing bath'),
                       (3,False,orange,'Three per mark, simple bath')]:
    r=[k for k in rows if k['gap']>1 and k['marks']==m and (k['levels']!=k['bath_states'])==rich]
    b.plot([t['levels'] for t in r],[t['score'] for t in r],'.-',color=col,label=lab)
b.axhline(1/3,ls='--',c=gray)
b.set(xlabel='Bath energy levels at the larger gap',ylabel='Trine score',ylim=(0,.51))
b.legend(fontsize=8)
finish(fig,'pricedport')
