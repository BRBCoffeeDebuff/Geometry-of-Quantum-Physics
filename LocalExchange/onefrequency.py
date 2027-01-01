"""Quarter-delay generator and monochromatic probes with two different ladders."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import expm,block_diag
from scipy.stats import skellam
name='onefrequency'
rng=np.random.default_rng(72022)
pi=np.pi
tau=pi/2
u=tau*np.sqrt(2)
heldtime=np.sqrt(3.)
def delayed(K,X,t):
    phase=np.exp(1j*t*K)
    return phase[:,None]*X*phase[None,:].conj()
def corr(K,X,p,t):
    A=delayed(K,X,t)
    a=(np.diag(X@A)@p).real
    b=np.sum(np.cos((K[:,None]-K[None,:])*t)*abs(X)**2*p[None,:])
    assert abs(a-b)<1.e-9
    return a
def design(d,delta):
    n=np.arange(d)
    p=2.**(-n)
    p/=p.sum()
    w=np.sqrt(n[1:]/2*(1+delta*(-1.)**n[1:]))
    x=np.diag(w,1)+np.diag(w,-1)
    c0=corr(n,x,p,0.)
    x=x*np.sqrt(1.5/c0)
    return n,x,p,c0
def transition(x,p,s):
    d=len(p)
    U=expm(1j*s*x)
    assert np.linalg.norm(U.conj().T@U-np.eye(d))<1.e-9
    y=abs(U)**2*p[None,:]
    k=np.arange(d)
    gap=k[:,None]-k[None,:]
    return np.bincount((gap+d-1).flatten(),weights=y.flatten(),minlength=2*d-1)
def osc(k,s):
    return skellam.pmf(k,s*s,s*s/2)
def dark(x,y,p,h):
    a=expm(1j*h*x)
    b=expm(1j*h*y)
    loop=a@b@a.conj().T@b.conj().T
    z=np.diag(loop)@p
    return np.sum(abs(loop-np.eye(len(p))*z/abs(z))**2,axis=0)@p/4
rows=[]
rates=[]
distrib=[]
tops=[]
hidden=[]
step=np.sqrt(2.)
final={}
for d in [16,32,64,128]:
    for delta in [0.,.6]:
        K,X,p,c0=design(d,delta)
        Y=delayed(K,X,tau)
        for t in [0.,2*tau,u,2*u,heldtime]:
            val=corr(K,X,p,t)
            assert abs(val-1.5*np.cos(t))<1.e-9
            rows.append(dict(d=d,delta=delta,t=t,raw_var=c0,matched=val,target=1.5*np.cos(t)))
        B=-1j*(X@Y-Y@X)
        b=np.diag(B).real
        assert np.linalg.norm(B-np.diag(b))<1.e-9
        mu=b@p
        assert abs(mu-1)<1.e-9
        v=((b-mu)**2@p)/4
        predicted=delta**2*(17-1/81)/(4*(1-delta/9)**2)
        if d==128:
            assert abs(v-predicted)<1.e-9
        for h in [.25,.125,.05,.01,.001]:
            value=dark(X,Y,p,h)
            rates.append(dict(d=d,delta=delta,h=h,dark=value,ratio=value/h**4,
                     finite=v,limiting=predicted,comm_mean=mu))
        k=np.arange(1-d,d)
        for s in [.5,1.,step]:
            q=transition(X,p,s)
            target=osc(k,s)
            tv=(np.sum(abs(q-target))+max(0.,1-target.sum()))/2
            if d==128 and not delta:
                assert tv<1.e-6
            tops.append(dict(d=d,delta=delta,s=s,same=q[d-1],exact_osc=target[d-1],tv=tv,
                   mean=q@k,second=q@(k*k)))
            if d==128 and s==step:
                final[delta]=q[d-1]
                for gap,prob,ref in zip(k,q,target):
                    distrib.append(dict(delta=delta,gap=int(gap),p=prob,oscillator=ref))
        # Add a completely unobserved offset to the clock. Interleave by a
        # random basis permutation before measuring the actual clock gaps.
        order=rng.permutation(2*d)
        K2=np.r_[K,K+np.sqrt(2.)/3][order]
        X2=block_diag(X,X)[np.ix_(order,order)]
        p2=np.r_[.4*p,.6*p][order]
        C=corr(K2,X2,p2,u)
        assert abs(C-1.5*np.cos(u))<1.e-9
        prob=abs(expm(1j*step*X2))**2*p2[None,:]
        difference=K2[:,None]-K2[None,:]
        off=prob[abs(difference-np.rint(difference))>1.e-9].sum()
        same=prob[abs(difference)<1.e-9].sum()
        assert off<1.e-10 and abs(same-q[d-1])<1.e-10
        hidden.append(dict(d=d,delta=delta,corr=C,off_ladder=off,same=same,
                          same_one=q[d-1],gap=np.diff(np.sort(K2)).min()))
save(name+'-data',rows)
save(name+'-rates',rates)
save(name+'-held',tops)
save(name+'-dist',distrib)
save(name+'-offsets',hidden)
aliases=[]
best=1.e10
for k in range(1,10001):
    f=1+4*k
    a=abs(np.cos(u*f)-np.cos(u))
    b=abs(np.cos(2*u*f)-np.cos(2*u))
    if max(a,b)<best:
        best=max(a,b)
        aliases.append(dict(k=k,f=f,u=a,twou=b,combined=a*a,
                    extra_time=abs(np.cos(f*heldtime)-np.cos(heldtime))))
save(name+'-alias',aliases)
trials=[]
boundary=np.mean(list(final.values()))
for N in [1000,100000]:
    for delta,p in final.items():
        y=(rng.random(N)<p).mean()
        se=np.sqrt(p*(1-p)/N)
        assert abs(y-p)<5*se+2/N
        margin=max(0.,abs(p-boundary)-.002)
        trials.append(dict(n=N,delta=delta,prob=p,measured=y,se=se,threshold=boundary,
                   log10risk=-2*N*margin**2/np.log(10),passed=int(2*N*margin**2>np.log(1000))))
save(name+'-trials',trials)
fig,(ax,bx)=figure(name,'One frequency can conceal a different drive',(10.8,4.3))
for delta,col,label,move in [(0.,blue,'Oscillator',-.18),(.6,orange,'Alternating',.18)]:
    times=np.linspace(0,2*pi,121)
    n,x,p,_=design(32,delta)
    vals=[corr(n,x,p,t) for t in times]
    ax.plot(times,vals,linestyle='--' if delta else '-',lw=1.8 if delta else 3,color=col,label=label)
    sub=[r for r in distrib if r['delta']==delta and abs(r['gap'])<=6]
    bx.bar([r['gap']+move for r in sub],[r['p'] for r in sub],width=.35,color=col,label=label)
instants=np.array([0,u,2*tau,2*u])
ax.scatter(instants,1.5*np.cos(instants),color=green,label='Four readings',zorder=4)
ax.set(title='Identical correlation at every delay',xlabel='Delay in clock units',ylabel='Symmetrized correlation',ylim=(-1.75,1.75))
ax.legend(fontsize=8,loc='lower right')
bx.set(title='Kick at strength √2',xlabel='Change in clock level',ylabel='Probability')
bx.legend(fontsize=8)
finish(fig,name)
