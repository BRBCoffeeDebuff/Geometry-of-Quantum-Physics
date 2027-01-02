"""Two local monotone counters. Compare constructive probabilities, grid search and direct gates."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.optimize import linear_sum_assignment
from scipy.integrate import quad
name='fewthresholds'
def conditional(p,w,eta):
    lo=np.cumsum(w)-w
    A=np.clip((eta*p-lo)/w,0,1)
    B=np.clip((eta*(1-p)-(1-lo-w))/w,0,1)
    return A,B
def law(p,w,eta):
    A,B=conditional(p,w,eta)
    return np.array([w@((1-A)*(1-B)),w@(A*(1-B)),w@((1-A)*B),w@(A*B)])
def bound(w,eta):
    if eta==0:return 0.,0.
    shift=np.maximum(0,w-(1-eta))
    return (shift**3/w).sum()/(6*eta),(shift**2/w).max()/4
def ordered(capacity,slots,prefix=()):
    if slots==0:
        yield prefix
    else:
        for k,n in enumerate(capacity):
            if n:
                c=capacity.copy()
                c[k]-=1
                yield from ordered(c,slots-1,prefix+(k,))
def optimize(capacity,s):
    # One label per atom of A's rising marginal. Assign B's atoms independently by matching.
    m=sum(capacity); k=len(capacity)
    copies=np.repeat(np.arange(k),capacity)
    y=np.arange(s+1)[:,None]+np.arange(m)[None,:]<s
    best=1.;num=0
    for seq in ordered(capacity,s):
        num+=1
        x=np.vstack([np.zeros(k),np.eye(k)[list(seq)]]).cumsum(axis=0)
        cost=((x/np.array(capacity))[:,copies].T@y)/(s*m)
        r,c=linear_sum_assignment(cost)
        best=min(best,cost[r,c].sum())
    return best,num
def gates(w,eta,N,rng):
    p=rng.random(N)
    i=rng.choice(len(w),size=N,p=w)
    l=(np.cumsum(w)-w)[i]
    A=eta*p>l+w[i]*rng.random(N)
    B=eta*(1-p)>1-l-w[i]+w[i]*rng.random(N)
    return np.bincount(A.astype(int)+2*B,minlength=4)/N
def run():
    rows=[];tests=[];samples=[]
    for K in [1,2,3,4,7,8]:
        w=np.ones(K)/K
        for eta in sorted(set([0.,.50,.8,.95,1.,1.-1./K])):
            target,peak=bound(w,eta)
            if eta:
                lo=(np.cumsum(w)-w)/eta
                hi=(np.cumsum(w)-(1-eta))/eta
                knots=np.unique(np.clip(np.r_[lo,hi,0,1],0,1))
                q=quad(lambda x:law(x,w,eta)[-1],0,1,points=knots,epsabs=1.e-12)[0]
                d=max(law(x,w,eta)[-1] for x in (knots[1:]+knots[:-1])/2)
            else:q=d=0.
            for p in np.linspace(0,1,17):
                P=law(p,w,eta)
                assert max(abs(P[[1,2]]+P[3]-eta*np.array([p,1-p])))<1.e-10
            assert max(abs(q-target),abs(d-peak))<1.e-8
            rows.append(dict(labels=K,eta=eta,double=target,peak=peak,neither=1-eta+target,
                      Aonly=eta/2-target,Bonly=eta/2-target,integral_error=abs(q-target)))
    save(name+'-data',rows)
    for cap in [[4],[2,2],[3,3],[4,4],[2,3,2],[3,2,1],[2,2,2,2],[1]*7]:
        m=sum(cap);w=np.array(cap)/m
        for s in [m-1,m]:
            val,num=optimize(cap,s)
            eta=s/m
            q,pk=bound(w,eta)
            predicted=sum(law(i/s,w,eta)[-1] for i in range(s))/s
            # The continuum bound loses at most K/(6*m*s) on this mesh.
            assert q-val<=len(w)/(6*m*s)+1.e-10 and val<=predicted+1.e-10
            tests.append(dict(capacity=' '.join(map(str,cap)),s=s,labels=len(cap),candidates=num,
                      discrete_min=val,ordered=predicted,continuum_min=q,difference=q-val))
    save(name+'-trials',tests)
    rng=np.random.default_rng(8614)
    N=200000
    for w in [np.array([1.]),np.array([.2,.3,.5]),np.ones(4)/4,np.ones(7)/7]:
        for eta in [.8,.95,1.]:
            e=bound(w,eta)[0];v=gates(w,eta,N,rng)
            err=max(abs(v-np.array([1-eta+e,eta/2-e,eta/2-e,e])))
            assert err<np.sqrt(np.log(96/.01)/(2*N))
            samples.append(dict(weights=' '.join(f'{z:.8g}' for z in w),eta=eta,N=N,
                  neither=v[0],Aonly=v[1],Bonly=v[2],double=v[3],largest_error=err))
    save(name+'-samples',samples)
    # Continuous shared threshold, and a nonmonotone discrete code on seven full splits.
    r=rng.random(N);p=rng.random(N)
    assert not np.any((r<p)&(1-r<1-p))
    for j in range(8):
        A=np.array([(j>>i)&1 for i in range(3)])
        assert np.dot([1,2,4],A)==j and (A@(1-A))==0
    fig,(a,b)=figure(name,'How much coordination do two counters need?',(10.7,4.05))
    x=np.linspace(0,1,501)
    for eta,c in [(1.,orange),(.9,blue),(.75,green)]:
        w=np.ones(4)/4
        a.plot(x,[law(p,w,eta)[3] for p in x],color=c,label=f'{eta:.0%} efficient')
    a.set(title='Four common labels, private thresholds',xlabel='Fraction reaching A',ylabel='Chance of both reports',ylim=(-.004,.083))
    a.legend(ncol=3,fontsize=8,loc='upper center')
    for k,c in [(1,gray),(2,orange),(4,blue),(8,green)]:
        w=np.ones(k)/k
        b.plot(x,[bound(w,v)[0] for v in x],color=c,label=str(k))
    b.set(title='Smallest average over uniform splits',xlabel='Common efficiency',ylabel='Chance of both reports')
    b.legend(title='Number of labels',fontsize=8)
    finish(fig,name)
if __name__=='__main__':run()
