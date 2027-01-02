"""Deadlines from an early pulse, independent tie integral, direct time checks."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.integrate import solve_ivp,quad
from scipy.special import roots_legendre
from itertools import combinations
from functools import lru_cache
from math import factorial
name='longdecisions'
@lru_cache(None)
def nodes(n):
    x,w=roots_legendre(n)
    return (x+1)/2,w/2
def spectrum(d):
    a=np.zeros((len(d),d.shape[1]+1,d.shape[1]+1))
    a[:,0,0]=-.2
    a[:,0,1:]=a[:,1:,0]=.4/np.sqrt(d.shape[1])
    a[:,np.arange(1,d.shape[1]+1),np.arange(1,d.shape[1]+1)]=d
    return np.linalg.eigh(a)
def seeds(score):
    v,U=spectrum(score/(1+score))
    y=(U@(U[:,0,:]*np.exp(-1.5j*v))[:,:,None])[:,:,0]
    return abs(y[:,1:])**2
def limit(p,i,j,beta,eta,n):
    m=len(p)
    b=beta/(beta-1)
    L=2*b-1
    J=quad(lambda t:t**(2*b-2)/(1-t)**b,0,1-eta,epsrel=1e-12,epsabs=1e-12)[0]
    if m==3:
        pk=p[3-i-j]
        r,w=nodes(n)
        # z from the tied score to third, W = p_k z
        W=r**(beta+1)
        z=W/pk
        a=1-W
        jac=(beta+1)*pk**(-1/(beta+1))
    else:
        z=np.zeros(1)
        a=w=np.ones(1)
        jac=1.
    score=np.tile(a[:,None],(1,m))
    if m==3: score[:,2]+=z
    d=score/(1+score)
    v,U=spectrum(d)
    # Frozen center history. Differentiate leaf power in its Fourier argument.
    t,h=nodes(24)
    t=t*1.5
    c=(np.exp(-1j*v[:,:,None]*t)*U[:,0,:,None]**2).sum(axis=1)
    def leaf(x):
        q=np.exp(1j*x[:,None]*t)*c*(.6/np.sqrt(m)*h)
        amp=q.sum(axis=1)
        return abs(amp)**2,2*(amp.conj()*(1j*t*q).sum(axis=1)).real
    f,fp=leaf(d[:,0])
    H=-fp/f/(1+a)**2
    coeff=(J/((beta-1)*f))**(1/L)/H
    if m==3:
        # Evaluate delta_3/z without subtracting close intensities.
        avg=sum(wt*leaf(d[:,0]+s*z/(1+a)/(1+a+z))[1] for s,wt in zip(*nodes(16)))
        G=-avg/f/(1+a)/(1+a+z)
        coeff*=G**(-b/L)
    return 2*factorial(m-1)*np.prod(p)*jac*(coeff@w)
def duration(u,beta,eta,steps):
    # Seeds supplied in descending order. Fixed Gauss rule for log(1-v w_max).
    ratio=u[:,1:]/u[:,:1]
    r=ratio[:,0]
    assert r.max()<1.
    top=np.maximum(0,np.log((1-eta)*r/eta/(1-r)))
    x,w=nodes(steps)
    s=top[:,None]*x
    hh=np.exp(-s)
    log=-s
    for rr in ratio.T:
        log+=np.log((1-rr)[:,None]+hh*rr[:,None])
    z=top*(np.exp(-s-beta/(beta-1)*log)@w)
    return np.log1p(z/((beta-1)*u[:,0]))
def late(p,i,j,beta,eta,T,n):
    # v from leader to runner, z from runner to last. Integrate z and bracket v.
    if len(p)==3:
        c=p[3-i-j]
        r,g=nodes(n)
        z=r**3/c
        g=g*3*r*r/c
    else:
        c=0.
        z=np.zeros(1)
        g=np.ones(1)
    maximum=(1-c*z)/(1-p[i])
    def clock(v):
        a=1-(1-p[i])*v-c*z
        scores=[a,a+v]
        if len(p)==3: scores.append(a+v+z)
        return duration(seeds(np.column_stack(scores)),beta,eta,n)
    # Test the single-crossing assumption for these numerics on each slice.
    prev=np.full(len(z),np.inf)
    for f in np.geomspace(1e-5,1,28):
        now=clock(f*maximum)
        assert not np.any((prev<=T)&(now>T))
        prev=now
    lo=np.zeros(len(z))
    hi=maximum.copy()
    for _ in range(48):
        mid=(lo+hi)/2
        active=(hi-lo)>5e-15
        test=clock(np.where(active,mid,maximum/2))>T
        lo=np.where(active&test,mid,lo)
        hi=np.where(active&~test,mid,hi)
    return factorial(len(p)-1)*np.prod(p)*((lo+hi)/2@g)
def many(p,beta,eta,rng):
    # Independently sampled uniform complex sphere. No tie parametrization.
    N=2**17
    a=[]
    pair=[]
    for _ in range(N//2048):
        z=rng.normal(size=(2048,len(p),2))
        X=(z*z).sum(axis=2)
        X/=X.sum(axis=1,keepdims=True)
        u=seeds(X/p)
        ids=np.argsort(-u,axis=1)
        pair.extend(np.sort(ids[:,:2],axis=1))
        a.extend(duration(np.take_along_axis(u,ids,axis=1),beta,eta,48))
    return np.array(a),np.array(pair)
def direct(p,beta,eta,rng):
    err=[]
    for _ in range(12):
        X=rng.dirichlet(np.ones(len(p)))
        d=X/(p+X)
        def star(t,x):
            return -1j*np.r_[-.2*x[0]+.4*x[1:].sum()/np.sqrt(len(p)),d*x[1:]+.4*x[0]/np.sqrt(len(p))]
        s=solve_ivp(star,(0,1.5),np.eye(len(p)+1,dtype=complex)[0],method='DOP853',
                  rtol=1e-12,atol=1e-14)
        u=abs(s.y[1:,-1])**2
        def rhs(t,y): return y*(1-y-beta*(y.sum()-y))
        def event(t,y): return np.sort(y)[-2]-eta*y.max()
        event.terminal=True
        sol=solve_ivp(rhs,(0,200),u,events=event,rtol=1e-12,atol=1e-14)
        assert s.success and sol.status==1
        ts=duration(np.sort(seeds((X/p)[None,:]))[:,::-1],beta,eta,64)[0]
        err.append(abs(sol.t[-1]-ts))
    return max(err)
plans=[('binary',[.7,.3],2.,.1),('three',[.6,.3,.1],2.,.1),
       ('equal',[1/3]*3,2.,.1),('held',[.6,.3,.1],3.,.2)]
summary=[]
data=[]
trials=[]
rng=np.random.default_rng(8421)
fig,(ax,bx)=figure(name,'How long do two lamps stay in contention?',(11.,4.3))
for tag,p,beta,eta in plans:
    p=np.array(p)
    slope=(beta-1)/(beta+1)
    print(tag,flush=True)
    err=direct(p,beta,eta,rng)
    assert err<1e-6
    times,pairs=many(p,beta,eta,rng)
    comb=list(combinations(range(len(p)),2))
    A=np.array([limit(p,i,j,beta,eta,96) for i,j in comb])
    A0=np.array([limit(p,i,j,beta,eta,48) for i,j in comb])
    rel=max(abs(A0/A-1))
    assert rel<1e-6
    prod=np.array([p[i]*p[j] for i,j in comb])
    for q,(i,j) in enumerate(comb):
        summary.append(dict(case=tag,beta=beta,eta=eta,pair=10*(i+1)+j+1,exponent=slope,
                     pair_coef=A[q],total=A.sum(),late_share=A[q]/A.sum(),close_share=prod[q]/prod.sum(),
                     rel_refine=rel,direct_err=err,mean=times.mean(),mean_SE=times.std()/np.sqrt(len(times))))
    Tset=np.array([13.,18.,24.,32.,48.,66.] if beta==2. else [10.,14.,18.,24.,32.,42.])
    cols=[]
    for T in Tset:
        def full(n):
            return np.array([late(p,i,j,beta,eta,T,n)+late(p,j,i,beta,eta,T,n) for i,j in comb])
        a=full(42)
        refined=full(72)
        cols.append(refined)
        for q,(i,j) in enumerate(comb):
            f=refined[q]
            count=sum((times>T)&(pairs[:,0]==i)&(pairs[:,1]==j))
            mean=len(times)*f
            z=(count-mean)/np.sqrt(mean*(1-f))
            if mean>=20: assert abs(z)<6
            trials.append(dict(case=tag,T=T,pair=10*(i+1)+j+1,points=len(times),observed=count,
                          predicted=mean,z=z if mean>=20 else '',coarse=a[q],fine=f,
                          late_share=f/refined.sum(),limit_share=A[q]/A.sum()))
        data.append(dict(case=tag,T=T,finite=refined.sum(),coarse=a.sum(),asymptotic=A.sum()*np.exp(-slope*T),
                    scaled=refined.sum()*np.exp(slope*T),target=A.sum(),ratio=refined.sum()*np.exp(slope*T)/A.sum(),
                    sampled=sum(times>T),N=len(times)))
    if tag in ('binary','three'):
        col=np.array(cols)
        color=blue if tag=='binary' else orange
        ax.semilogy(Tset,col.sum(axis=1),'o-',color=color,label=f'{len(p)} ports')
        ax.semilogy(Tset,A.sum()*np.exp(-slope*Tset),'--',color=color)
        if tag=='three':
            for q,colr in enumerate((blue,orange,green)):
                bx.plot(Tset,col[:,q]/col.sum(axis=1),'o-',color=colr,label=['1 & 2','1 & 3','2 & 3'][q])
                bx.axhline(A[q]/A.sum(),ls='--',color=colr)
                bx.axhline(prod[q]/prod.sum(),ls=':',color=colr)
ax.set(xlabel='Deadline × growth rate',ylabel='Fraction still below tenfold contrast',title='Dashed lines show the long-time formula')
ax.legend(fontsize=9)
bx.set(xlabel='Deadline × growth rate',ylabel='Share among unresolved launches',title='Dotted lines show close-frequency pairs',ylim=(0,.78))
bx.legend(fontsize=9,loc='upper right',ncol=3)
save(name+'-data',data)
save(name+'-trials',trials)
save(name+'-limits',summary)
finish(fig,name)
