"""Nearest-neighbor mode concentration and thermal count records."""
from common import np,figure,finish,save,blue,orange,green,gray
from scipy.stats import nbinom
from itertools import combinations
name='depthrows'
mu=.25;eta=.6;t=eta/(mu*(1+mu))
rng=np.random.default_rng(8510)
def merge(a,b,w):
    # Merge the collective modes in [a,b) in inverse order to spreading.
    h=(b-a+1)//2
    L=a;R=b-1
    layers=[]
    left=right=1
    for j in range(h-1):
        layer=[]
        if L<a+h-1:
            layer.append((L,1,left));L+=1;left+=1
        if R>a+h:
            layer.append((R-1,right,1));R-=1;right+=1
        layers.append(layer)
    if R>L:layers.append([(L,right,left)])
    for s,layer in enumerate(layers):
        for i,p,q in layer:
            # First row weights (sqrt(q),sqrt(p)). For leftward accumulation
            # keep the first row, for rightward accumulation retain the second.
            keep_second=(i<a+h-1)
            G=np.sqrt([q,p])/np.sqrt(q+p)
            mat=np.array([G,[-G[1],G[0]]])
            if keep_second:mat=mat[::-1]
            w[s][i:i+2,i:i+2]=mat
def make(n,d):
    b=max(1,2*d)
    layers=[np.eye(n) for _ in range(d)]
    for i in range(0,n,b):merge(i,min(n,i+b),layers)
    U=np.eye(n)
    for M in layers:
        assert abs(M.T@M-np.eye(n)).max()<1e-10
        assert np.max(abs(np.arange(n)[:,None]-np.arange(n))[abs(M)>1e-11])<=1
        U=M@U
    return U
def target(n,d):
    b=min(n,max(1,2*d))
    return np.array([min(b,n-i) for i in range(0,n,b)]+[0]*(n-(n+b-1)//b))/n
def dist(m):
    if m==0:return np.array([0]),np.ones(1)
    p=1/(1+mu)
    k=np.arange(int(nbinom.ppf(1-2e-14,m+1,p))+3)
    return k,nbinom.pmf(k,m,p)
def perf(n,d):
    b=min(n,max(1,2*d))
    a,r=divmod(n,b)
    x,P=dist(a);y,Q=dist(int(r!=0));z,R=dist(n-a-int(r!=0))
    prob=P[:,None,None]*Q[None,:,None]*R[None,None,:]
    total=x[:,None,None]+y[None,:,None]+z[None,None,:]
    score=(b*x[:,None,None]+r*y[None,:,None])/n
    l=1+t*(score-mu)
    mix=1+t*(total/n-mu)
    tail=max(abs(1-prob.sum()),abs(1-(prob*l).sum()),abs(1-(prob*mix).sum()))
    assert tail<1e-9
    out=dict(n=n,depth=d,max_sites=b,full_groups=a,remainder=r,
             dark=(prob*(l>1+1e-12)).sum(),hit=(prob*l*(l>1+1e-12)).sum(),
             blank_tv=(prob*np.maximum(0,l-1)).sum(),mix_tv=(prob*np.maximum(0,l-mix)).sum(),
             tail=tail)
    return out
def random_circuit(n,d):
    U=np.eye(n,dtype=complex)
    for _ in range(d):
        free=set(range(n))
        for i in rng.permutation(n-1):
            if i in free and i+1 in free and rng.random()<.88:
                G=np.linalg.qr(rng.normal(size=(2,2))+1j*rng.normal(size=(2,2)))[0]
                U[i:i+2]=G@U[i:i+2]
                free.difference_update([i,i+1])
    return U
rows=[];checks=[]
for n in [2,3,4,5,7,8,13,16,32,64]:
    for d in range((n+1)//2+1):
        U=make(n,d)
        p=abs(U.sum(axis=1))**2/n
        e=max(abs(np.sort(p)[::-1]-target(n,d)))
        assert e<1e-9,(n,d,p)
        top=0.;support=0
        for _ in range(16):
            V=random_circuit(n,d)
            u=abs(V@np.exp(1j*rng.uniform(0,2*np.pi,n)))**2/n
            top=max(top,max(np.cumsum(np.sort(u)[::-1]-target(n,d))))
            support=max(support,np.max((abs(V)>1e-10).sum(axis=1)))
            assert max(abs((V@V.conj().T).diagonal()/n-1/n))<1e-9
        assert top<1e-9 and support<=max(1,2*d)
        row=perf(n,d)
        row.update(circuit_error=e,random_violation=top,largest_support=support)
        rows.append(row)
# All configurations up to a total count cutoff, independent direct summation.
for n in range(2,6):
    kmax=int(nbinom.ppf(1-1e-12,n+1,1/(1+mu)))+1
    div=np.array(list(combinations(range(n+kmax),n)))
    K=np.diff(div,axis=1,prepend=-1)-1
    P=mu**K.sum(axis=1)/(1+mu)**(K.sum(axis=1)+n)
    def evaluate(p):
        density=1+t*(K@p-mu)
        return np.array([P@abs(density-1),P@abs(density-1-t*(K.mean(axis=1)-mu))])/2
    for d in range((n+1)//2+1):
        r=perf(n,d)
        opt=evaluate(abs(make(n,d).sum(axis=1))**2/n)
        err=max(abs(opt-[r['blank_tv'],r['mix_tv']]))
        gap=0.
        for _ in range(12):
            candidate=evaluate(abs(random_circuit(n,d).sum(axis=1))**2/n)
            gap=max(gap,max(candidate-opt))
        assert max(err,gap)<1e-8
        checks.append(dict(n=n,d=d,cut=kmax,patterns=len(P),err=err,violation=gap))
# Long edges: pairs at successively doubled separations.
n=64
u=np.ones(n)/np.sqrt(n)
long=[]
for d in range(1,7):
    w=2**(d-1)
    for i in range(0,n,2*w):
        u[[i,i+w]]=np.array([[1.,1.],[1.,-1.]])@u[[i,i+w]]/np.sqrt(2)
    assert abs(max(u**2)-2**d/n)<1e-10
    long.append(dict(depth=d,reach=w,peak=max(u**2),local=2*d/n,blank_tv=perf(n,w)['blank_tv']))
save(name+'-data',rows);save(name+'-checks',checks);save(name+'-long',long)
fig,(a,b)=figure(name,'How much light can meet before the count?',(10.9,4.07))
data=[r for r in rows if r['n']==64]
d=[r['depth'] for r in data]
a.plot(d,[r['blank_tv'] for r in data],'o-',color=blue,ms=3,label='Wave versus blank')
a.plot(d,[r['mix_tv'] for r in data],'s-',color=green,ms=3,label='Wave versus random site')
a.plot(range(1,7),[r['blank_tv'] for r in long],'--',color=orange,label='Long links versus blank')
a.set(xlabel='Parallel layers on 64 sites',title='Best count contrast',ylabel='Alarm probability difference')
a.legend(fontsize=8)
for d,col in [(0,gray),(1,blue),(3,green),(7,orange)]:
    p=abs(make(13,d).sum(axis=1))**2/13
    b.plot(np.arange(1,14),np.sort(p)[::-1].cumsum(),'o-',ms=4,color=col,label=f'Depth {d}')
b.set(title='Thirteen sites, including partial groups',xlabel='Number of brightest outputs retained',ylabel='Cumulative share of added light')
b.legend(fontsize=8)
finish(fig,name)
print(data[4]);print(data[6]);print(data[-1])
