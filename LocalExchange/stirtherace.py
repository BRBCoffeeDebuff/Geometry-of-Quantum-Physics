"""Uniform winner discrepancy after finite random pair mixing. Discrete commands from fixed starts."""
from common import np,save,figure,finish,blue,orange,green,gray
from math import gamma,ceil,log
from itertools import combinations,product
name='stirtherace'
kap=np.sqrt((1+np.sqrt(5))/4)
def rate(m):return 1-(1-kap)*2*(m+1)/(3*m*(m-1))
def const(m):return (m-1)*gamma(1.5)*gamma(m)/gamma(m-.5)
def bound(m,k):
    d=((m-1)*rate(m)**k/(2*const(m)))**(1/m)
    return min(1.,const(m)*d*m/(m-1)),d
def cost(m,e):
    d=e*(m-1)/(const(m)*m)
    return ceil(log(2*const(m)*d**m/(m-1))/log(rate(m)))
P=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])
raw=np.eye(2)-2j*np.concatenate([P,-P])
J=raw/np.sqrt(5)
def exact(K):
    # Gaussian-integer recursion for a binary input. P(A)=.70 at stationarity.
    data=[]
    for k in range(K+1):
        threshold=7*5**k
        count=ties=0
        for seq in product(range(6),repeat=k):
            x,y=1+0j,0j
            for i in seq:
                a,b=raw[i]
                x,y=a[0]*x+a[1]*y,b[0]*x+b[1]*y
            n=round((x*x.conjugate()).real)
            assert round(n+(y*y.conjugate()).real)==5**k
            count+=int(10*n<=threshold)
            ties+=int(10*n==threshold)
        # Direct normalized group propagation in a different representation.
        z=np.zeros((1,3));z[0,2]=1
        for _ in range(k):
            blocks=[]
            for a in range(3):
                p=np.eye(3)[a]
                for s in [-1,1]:
                    blocks.append(-.6*z+1.6*(z@p)[:,None]*p+s*.8*np.cross(p,z))
            z=np.vstack(blocks)
        assert abs(count/6**k-np.mean(z[:,2]<=.4))<1.e-9
        data.append(dict(steps=k,words=6**k,first=count,exact_ties=ties,frequency=count/6**k))
    return data
def run():
    rng=np.random.default_rng(8623)
    save(name+'-exact',exact(6))
    sizes=[]
    for m in [2,3,4,8,16,32]:
        for eps in [.1,.02,.01]:
            k=cost(m,eps)
            b,d=bound(m,k)
            assert b<=eps and bound(m,k-1)[0]>eps
            sizes.append(dict(m=m,tol=eps,k=k,bound=b,cap_radius=d,pair_constant=const(m),rate=rate(m)))
    save(name+'-trials',sizes)
    rows=[];checks=[]
    N=10000
    # One evolving ensemble per start, with a new command per pulse per step.
    for m in [2,3,4]:
        pairs=np.array(list(combinations(range(m),2)))
        k=cost(m,.02)
        p={2:[.7,.3],3:[.6,.3,.1],4:[.47,.31,.2199,.0001]}[m]
        p=np.array(p)
        # The tie start has normalized shares p. The equal amplitude start has a tie for equal gains.
        starts=np.array([np.eye(m)[0],np.sqrt(p),np.arange(1,m+1)*np.exp(1j*np.arange(m)**2),np.ones(m)])
        starts/=np.linalg.norm(starts,axis=1)[:,None]
        gains=np.array([p,p,p,np.ones(m)/m])
        z=np.repeat(starts,N,axis=0)
        ind=np.arange(len(z))[:,None]
        times=sorted(set([0,1,2,3,5,6,10,20,k//3,k//2,k]))
        for h in range(k+1):
            if h in times:
                for a,case in enumerate(['single','tied','generic','balanced']):
                    f=abs(z[a*N:(a+1)*N])**2
                    ratios=f/gains[a]
                    # Bracket numerical near-ties and use first admissible index for reporting.
                    near=(ratios<=ratios.min(1)[:,None]+1.e-9)
                    pick=np.argmax(near,axis=1)
                    ties=near.sum(1)>1
                    for i,pr in enumerate(gains[a]):
                        v=np.mean(pick==i)
                        rows.append(dict(m=m,start=case,steps=h,N=N,label=i+1,p=pr,frequency=v,
                               unique=np.mean(near[:,i]&~ties),possible=near[:,i].mean(),tied=ties.mean(),
                               bound=bound(m,h)[0],mean_energy=f[:,i].mean()))
            if h==k:break
            idx=(ind,pairs[rng.integers(len(pairs),size=len(z))])
            r=rng.integers(6,size=len(z))
            z[idx]=np.einsum('bij,bj->bi',J[r],z[idx])
        assert max(abs(np.linalg.norm(z,axis=1)-1))<1.e-9
        # Independent small-angle check directly in the nearly tied projected pair.
        X=rng.normal(size=(N,m))+1j*rng.normal(size=(N,m));X/=np.linalg.norm(X,axis=1)[:,None]
        Y=X+.04*(rng.normal(size=X.shape)+1j*rng.normal(size=X.shape));Y/=np.linalg.norm(Y,axis=1)[:,None]
        ip=(X.conj()*Y).sum(1)
        delta=np.sqrt(np.maximum(0.,1-abs(ip)**2))
        x=abs(X[:,:2])**2;y=abs(Y[:,:2])**2
        ratio=abs(x[:,0]/x.sum(1)-y[:,0]/y.sum(1))*np.sqrt(x.sum(1))
        assert max(ratio-delta)<1.e-9
        # Uniform random permutation of one occupied coordinate. Mean profile uniform.
        perm=np.eye(m)
        choices=np.argmin(perm/p,axis=1)
        checks.append(dict(m=m,max_ratio=max(ratio/delta),permutation_first=np.mean(choices==0),
                           mean_x1=perm[:,0].mean(),target_first=p[0],arbitrary_receiver_tv=1))
    e=np.sqrt(log(6*len(rows)/.01)/(2*N))
    for r in rows:
        r['joint_radius']=e
        assert r['unique']>=r['p']-r['bound']-e and r['possible']<=r['p']+r['bound']+e
    for t,p in zip(checks,[.7,.6,.47]):
        t['direct_first']=rng.binomial(N,p)/N
    # Membership in the exact six-step support has probability one for the walk and zero for a uniform x.
    z=np.zeros((1,3));z[0,2]=1
    for _ in range(6):
        z=np.vstack([-.6*z+1.6*(z@p)[:,None]*p+s*.8*np.cross(p,z) for p in np.eye(3) for s in [-1,1]])
    support=set(np.round((z[:,2]+1)*5**6/2).astype(int))
    assert all(v in support for v in np.round((z[:,2]+1)*5**6/2).astype(int))
    assert not any(v in support for v in 5**6*rng.random(10000))
    print('six-step share support size',len(support))
    save(name+'-data',rows);save(name+'-controls',checks)
    fig,(l,r)=figure(name,'How long before the minimum rule forgets its start?',(10.7,4.15))
    for txt,col in [('single',blue),('tied',orange),('generic',green)]:
        s=[v for v in rows if v['m']==2 and v['start']==txt and v['label']==1]
        l.plot([v['steps']+1 for v in s],[v['frequency'] for v in s],'-o',color=col,label=txt)
    l.axhline(.70,ls='--',color=gray,label='Target')
    l.set(title='Binary first label, 10,000 trials per start',xlabel='Number of mixing steps',ylabel='Fraction labeled first',ylim=(-.04,1.04),xscale='log')
    l.set_xticks([1,2,6,21,81],['0','1','5','20','80'])
    l.legend(fontsize=8,loc='lower right')
    for m,col in [(2,green),(3,blue),(4,orange),(8,gray)]:
        v=np.arange(0,cost(m,.01)+1)
        r.semilogy(v,[bound(m,x)[0] for x in v],color=col,label=f'{m} modes')
    r.axhline(.02,ls=':',color=gray)
    r.set(title='Sufficient bounds for any initial wave',xlabel='Mixing steps',ylabel='Maximum label error bound')
    r.legend(fontsize=8)
    finish(fig,name)
if __name__=='__main__':run()
