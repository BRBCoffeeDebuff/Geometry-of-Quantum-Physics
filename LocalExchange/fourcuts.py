"""Order constraints at one counter. Exact support check, interval construction and noisy gates."""
from common import np,save,figure,finish,blue,orange,green,gray
from itertools import combinations
from scipy.optimize import linprog
from scipy.stats import beta,binom
name='fourcuts'
t=1/3;rho=t/(1-t)
def menu(k,eta):
    g=(1-k*(1-eta))/(k+1)
    return (g+np.arange(k)*(g+1-eta))/eta
def points(A,B):
    hits=[0.]
    for x,y in sorted(zip(A,1-B),key=lambda z:z[1]):
        if x>y+1.e-10: raise ValueError('impossible no-double rate')
        if y<1-1.e-10 and x>hits[-1]+1.e-10:hits.append(y)
    return np.array(hits+[1.])
def realize(A,B,hits):
    w=np.diff(hits)
    x=np.clip((A[:,None]-hits[:-1])/w,0,1)
    y=np.clip((B[:,None]+hits[1:]-1)/w,0,1)
    assert max(np.max(abs(x@w-A)),np.max(abs(y@w-B)),np.max(x*y))<1.e-8
    return w
def direct(A,B):
    # For each possible support of activation times, solve for masses and both response curves.
    m=len(A)
    for k in range(1,m+2):
        n=k*(1+2*m)
        w=np.eye(n)[:k];X,Y=np.eye(n)[k:].reshape(2,m,k,n)
        eq=np.vstack([w.sum(0),X.sum(1),Y.sum(1)])
        ub=np.vstack([(X-w).reshape(-1,n),(Y-w).reshape(-1,n),-np.diff(X,axis=0).reshape(-1,n)])
        for active in combinations(range(m+1),k):
            allow=np.arange(m)[:,None]>=np.array(active)
            b=np.r_[np.ones(k),allow.ravel(),(~allow).ravel()]
            res=linprog(np.zeros(n),ub,np.zeros(len(ub)),eq,np.r_[1,A,B],
                        bounds=np.c_[np.zeros(n),b],method='highs')
            if res.success:return k
    raise ValueError('infeasible')
def probabilities(p,eta):
    # Derive gates by conditioning on the number of quanta surviving.
    z=np.zeros((len(p),4))
    for incident,f in [(1,.999),(2,.001)]:
        a=np.array([1.,0,0,0])[None,:]*np.ones((len(p),1))
        for dx,prob in [(1,.0001),(2,.0001)]:
            for j in range(4):
                if j&dx==0:
                    a[:,j|dx]+=a[:,j]*prob
                    a[:,j]*=1-prob
        for _ in range(incident):
            z1=a*(1-eta)
            for j in range(4):
                z1[:,j|1]+=eta*p*a[:,j]
                z1[:,j|2]+=eta*(1-p)*a[:,j]
            a=z1
        z+=f*a
    return z
bias=.001
def limits(lo,hi,n,r):
    low=beta.ppf(r,np.maximum(1,lo),n-lo+1)
    low=np.maximum(0,np.where(lo==0,0,low)-bias)
    u=beta.isf(r,hi+1,np.maximum(1,n-hi))
    u=np.minimum(1,np.where(hi==n,1,u)+bias)
    return low-rho*u[:,0],u[:,1]+u[:,0]+u[:,2]/t
def gap(l,u):
    return min(np.r_[l[0],l[1:]-u[:-1],1-u[-1]])
def worst(P,n):
    q=.01/(4*len(P))
    lo=binom.ppf(q,n,np.maximum(0,P[:,1]-bias))
    hi=binom.ppf(1-q,n,np.minimum(1,P[:,[0,1,3]]+bias))
    return gap(*limits(lo,hi,n,q))
def run():
    rng=np.random.default_rng(8616)
    p=menu(4,.95);A=.95*p;B=.95*(1-p)
    n=10000
    data=[];trials=[];checks=[]
    for eta in [.95,1.,.75,.70]:
        P=probabilities(p,eta)
        R=np.array([rng.multinomial(n,row) for row in P])
        l,u=limits(R[:,1],R[:,[0,1,3]],n,.01/16)
        for i,z in enumerate(p):
            data.append(dict(eta=eta,p=z,N=n,neither=R[i,0],onlyA=R[i,1],onlyB=R[i,2],
                          both=R[i,3],left=l[i],right=u[i]))
        trials.append(dict(eta=eta,n=n,ideal_labels=len(points(eta*p,eta*(1-p)))-1,
                     observed_gap=gap(l,u),safe_gap=worst(P,n)))
        if eta==.95:l0,u0=l,u
    save(name+'-data',data);save(name+'-trials',trials)
    P=probabilities(p,.95)
    save(name+'-power',[dict(n=N,lower_gap=worst(P,N)) for N in [2500,5000,n,20000,40000,80000,160000]])
    tests=[(A,B),(.75*p,.75*(1-p)),(np.array([.2,.4,.5]),np.array([.6,.5,.4])),
           (np.array([0,.2,.45,.45,.7]),np.array([.97,.7,.45,.48,0]))]
    for i in range(4):tests.append((np.delete(A,i),np.delete(B,i)))
    for i in range(48):
        a=np.sort(rng.integers(0,31,size=rng.integers(2,6)))/30
        b=rng.random(len(a))*(1-a)
        if i%2:b=np.minimum.accumulate(b)
        if i%3==2:b=1-a
        tests.append((a,b))
    for j,(a,b) in enumerate(tests):
        h=points(a,b)
        w=realize(a,b,h)
        k=direct(a,b)
        assert len(w)==k
        checks.append(dict(case=j,A=' '.join(map(str,a)),B=' '.join(map(str,b)),
                      optimal_weights=' '.join(map(str,w)),greedy=len(w),LP=k))
    save(name+'-checks',checks)
    # Rounding under arbitrary B. Include deterministic and almost threshold responses.
    for k in [1,2,4,7]:
        for rep in range(1000):
            w=rng.dirichlet(np.ones(k))
            a=np.sort(rng.uniform(size=(7,k)),axis=0)
            if rep%2:a=np.round(a*3)/3
            b=rng.random(a.shape)
            s=(a*(1-b))@w;c=(a*b)@w;d=((1-a)*(1-b))@w
            mass=(a>t)@w
            assert max(np.max(s-rho*d-mass),np.max(mass-s-d-c/t))<1.e-9
    # Four cuts from three binary digits. Forbidden by conditional monotonicity.
    digits=(np.arange(1,5)[:,None]>>np.arange(3))&1
    assert np.all(digits@(2**np.arange(3))==np.arange(1,5)) and np.any(np.diff(digits,axis=0)<0)
    fig,(a,b)=figure(name,'Four splits require five common labels',(10.2,3.9))
    for i in range(4):
        for ax,L,U,y,c in [(a,A,1-B,i,blue),(a,l0,u0,i+.22,orange)]:
            ax.plot([L[i],U[i]],[y,y],'o-',color=c,lw=2.7,ms=4,label=('Ideal' if c==blue else 'With errors') if i==0 else None)
    a.set(xlim=(-.02,1.02),ylim=(-.45,4.2),yticks=range(4),yticklabels=[f'{z:.2%}' for z in p],
          xlabel='Required location of a boundary',ylabel='Split sent to A',title='A separate boundary for each split')
    a.legend(loc='upper left',fontsize=9)
    for i in range(4):
        ids=np.delete(np.arange(4),i);h=points(A[ids],B[ids])
        b.barh(i,np.diff(h),left=h[:-1],color=[blue,green,orange,gray],height=.5)
    b.set(xlim=(0,1),yticks=range(4),yticklabels=[f'{z:.2%}' for z in p],xlabel='Four shared bins covering one turn',
          ylabel='Split omitted',title='Drop any split and four labels suffice')
    finish(fig,name)
if __name__=='__main__':run()
