"""Forward flow to the first face, with no precomputed winning index."""
from common import np,figure,finish,save,blue,green,orange,gray
from scipy.integrate import solve_ivp
name='outward'
plans=['radial','turn','faster']
def field(x,p,mode):
    v=x-p
    if mode=='turn':
        a=x[:,:3]
        v[:,:3]+=2*a*(np.roll(a,1,axis=1)-np.roll(a,-1,axis=1))
    if mode=='faster':
        v*=1+x[:,0,None]
    return v
def rate(y,p,mode):
    v=field(y[:,:-1],p,mode)
    return np.column_stack((v,(v*v).sum(axis=1)))
def step(y,p,mode,h):
    a=rate(y,p,mode)
    b=rate(y+.5*h*a,p,mode)
    c=rate(y+.5*h*b,p,mode)
    d=rate(y+h*c,p,mode)
    return y+h*(a+2*(b+c)+d)/6
def integrate(X,p,mode,dt):
    n,m=X.shape
    left=np.arange(n)
    y=np.column_stack((X,np.zeros(n)))
    T=np.full(n,np.inf)
    out=y.copy()
    for j in range(int(20/dt)):
        if not len(left): break
        z=step(y,p,mode,dt)
        stop=np.min(z[:,:m],axis=1)<=0
        if stop.any():
            mid=y[stop]
            h=np.zeros((len(mid),1))
            u=mid
            for a in range(31):
                inc=dt*2**(-a-1)
                v=step(u,p,mode,inc)
                use=np.min(v[:,:m],axis=1)>0
                u[use]=v[use]
                h[use]+=inc
            ix=left[stop]
            T[ix]=dt*j+h[:,0]
            out[ix]=u
        left=left[~stop]
        y=z[~stop]
    return T,out
def adaptive(x,p,mode):
    def edge(t,u):
        return min(u[:-1])
    edge.terminal=True
    sol=solve_ivp(lambda t,u:rate(u[None,:],p,mode)[0],(0,20),np.r_[x,0.],
             method='DOP853',rtol=5e-13,atol=2e-14,events=edge,dense_output=True,max_step=.04)
    assert sol.status==1
    return sol
rng=np.random.default_rng(8424)
bins=[]
rows=[]
checks=[]
for p in (np.array([.7,.3]),np.array([.6,.3,.1]),np.array([.4,.3,.2,.1])):
    m=len(p)
    N=32768 if m==3 else 16384
    X=rng.dirichlet(np.ones(m),size=N)
    base=np.argmin(X/p,axis=1)
    for mode in (plans if m==3 else plans[:1] if m==2 else plans[:2]):
        print(m,mode,flush=True)
        T,Y=integrate(X,p,mode,.035)
        miss=sum(~np.isfinite(T))
        assert miss==0
        face=Y[:,:m].argmin(axis=1)
        V=np.exp(-(m-1)*T)
        U=Y[np.arange(N),(face+1)%m]
        if m>2: U=1-(1-U)**(m-2)
        nt=4
        nu=4 if m>2 else 1
        for i in range(m):
            for j in range(nt):
                for k in range(nu):
                    obs=sum((face==i)&(V*nt>=j)&(V*nt<j+1)&(U*nu>=k)&(U*nu<k+1)) if m>2 else sum((face==i)&(V*nt>=j)&(V*nt<j+1))
                    th=p[i]/(nt*nu)
                    Z=(obs-N*th)/np.sqrt(N*th*(1-th))
                    if mode!='faster': assert abs(Z)<6
                    bins.append(dict(m=m,mode=mode,face=i+1,tbin=j,position=k,N=N,count=obs,null=N*th,z=Z))
        e=Y[:,-1]
        d=np.mean(face!=base)
        target=(2/(m+1)-2/m+p@p+(24/(m*(m+1)*(m+2)*(m+3))*2 if mode=='turn' else 0))/(m-1)
        rows.append(dict(m=m,mode=mode,N=N,miss=miss,p1=np.mean(face==0),delay=T.mean(),
                   delay_SE=T.std()/np.sqrt(N),cost=e.mean(),target=target if mode!='faster' else '',
                   cost_SE=e.std()/np.sqrt(N),changed=d,changed_SE=np.sqrt(d*(1-d)/N),
                   max_sum_err=max(abs(Y[:,:m].sum(axis=1)-1))))
        S,W=integrate(X[:32],p,mode,.005)
        for i,x in enumerate(X[:32]):
            ref=adaptive(x,p,mode)
            y=ref.y[:,-1]
            a=max(abs(T[i]-ref.t[-1]),max(abs(Y[i]-y)))
            b=max(abs(S[i]-ref.t[-1]),max(abs(W[i]-y)))
            assert b<1e-6
            checks.append(dict(m=m,mode=mode,i=i,coarse=a,fine=b))
save(name+'-trials',bins)
save(name+'-data',rows)
save(name+'-checks',checks)
fig,(a,b)=figure(name,'The same exit statistics allow different paths',(10.9,4.15))
P=np.array([.6,.3,.1])
corners=np.array([[0.,0.],[1.,0.],[.5,np.sqrt(3)/2]])
x=np.array([[.49,.33,.18],[.32,.56,.12],[.78,.18,.04],[.24,.34,.42],[.55,.37,.08]])
for ax,mode,col,title in [(a,'radial',blue,'Straight motion'),(b,'turn',orange,'An extra circulation')]:
    ax.plot(*corners[[0,1,2,0]].T,color=gray,lw=1.25)
    for i,Q in enumerate(corners):
        xy=(Q-[.5,.31])*1.12+[.5,.31]
        ax.text(*xy,str(i+1),ha='center',va='center')
    for j,u in enumerate(x):
        sol=adaptive(u,P,mode)
        r=sol.sol(np.linspace(0,sol.t[-1],200))[:-1].T@corners
        ax.plot(*r.T,color=col)
        ax.scatter(*r[0],s=24,color=col,zorder=3,label='Start' if j==0 else None)
        ax.scatter(*r[-1],s=40,color=col,marker='x',zorder=3,label='First contact' if j==0 else None)
    ax.set(xlim=(-.15,1.15),ylim=(-.12,.98),aspect='equal',title=title)
    ax.axis('off')
    ax.legend(loc='upper left',fontsize=8.5)
finish(fig,name)
print(max(d['fine'] for d in checks))
