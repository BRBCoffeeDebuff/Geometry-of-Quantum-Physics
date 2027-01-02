"""A fixed cubic relaxation and four ways to seed or read it."""
from common import np,save,figure,finish,blue,green,orange,gray
from scipy.integrate import solve_ivp
name='twosides'
modes=['linear','cubic','flat','boundary']
rng=np.random.default_rng(8423)
def prepare(p,x,mode):
    r=p-x
    side=np.where(r>0,p,1-p)
    u=abs(r)/side
    cut=np.ones_like(r)
    if mode=='linear':
        z=r
    elif mode=='cubic':
        z=r**3
    elif mode=='flat':
        # Avoid evaluating log(0) at a hand-prepared tie.
        z=np.sign(r)*np.exp(-np.log(np.where(u>0,u,1.))**2)
    else:
        z=r
        cut=side
    return z,cut
def ideal(mode,s,P):
    if mode=='linear': return np.minimum(P,np.exp(-s))
    if mode=='cubic': return np.minimum(P,np.exp(-s/3))
    return P*np.exp(-s if mode=='boundary' else -np.sqrt(s))
def direct(z,cut,r):
    h=cut/np.hypot(1.,cut)
    def event(t,y):
        return abs(y[0])-h
    event.terminal=True
    sol=solve_ivp(lambda t,y:y-y**3,(0.,150.),[z/np.hypot(1,z)],events=event,
                  method='DOP853',rtol=r,atol=r*min(abs(z),1.)*.05 if z else r*1e-5)
    assert sol.success and sol.status==int(z!=0)
    if z==0: return np.inf
    assert np.sign(sol.y[0,-1])==np.sign(z)
    return sol.t[-1]
N=2**17
data=[]
checks=[]
precision=[]
for p in [.5,.7,.1,.97]:
    x=rng.uniform(size=N)
    for mode in modes:
        z,cut=prepare(p,x,mode)
        time=np.log(cut/abs(z))
        for s in [1.,3.,6.,12.]:
            for left in [True,False]:
                P=p if left else 1-p
                freq=np.mean((time>s)&((z>0)==left))
                target=ideal(mode,s,P)
                sd=np.sqrt(target*(1-target)/N)
                assert abs(freq-target)<6*sd or N*target<20
                data.append(dict(p=p,mode=mode,deadline=s,label=1 if left else 2,
                               joint=freq,ideal=target,conditional=target/P,N=N,
                               n_late=int(np.rint(N*freq)),sampling_SE=sd))
        for plus in (True,False):
            for u in (0,.01,.10,.5,.9):
                r=p-u*p if plus else p+u*(1-p)
                zz,h=prepare(p,np.array([r]),mode)
                z0,H=zz[0],h[0]
                a,b=[direct(z0,H,eps) for eps in (2e-9,3e-12)]
                ex=np.log(H/abs(z0)) if u else np.inf
                assert not u or abs(b-ex)<1e-6
                checks.append(dict(p=p,mode=mode,side='plus' if plus else 'minus',u=u,
                          initial=z0,threshold=H,T=b if u else 'never',exact=ex if u else 'never',
                          coarse_err=abs(a-ex) if u else '',fine_err=abs(b-ex) if u else ''))
        for eps in (1e-3,1e-6,1e-12,1e-24):
            if mode=='flat':
                theo=np.exp(-np.sqrt(-np.log(eps)))
            else:
                width=eps**(1/3) if mode=='cubic' else eps
                theo=min(p,width)+min(1-p,width)
            precision.append(dict(p=p,mode=mode,eps=eps,ambiguous=theo,sampled=np.mean(abs(z)<=eps),N=N))
save(name+'-data',data)
save(name+'-checks',checks)
save(name+'-trials',precision)
fig,(a,b)=figure(name,'The hidden price of matching the clock',(11.,4.1))
s=np.linspace(0,7,300)
for P,label,color in [(.7,'Likely port',blue),(.3,'Other port',orange)]:
    a.plot(s,ideal('linear',s,P)/P,color=color,label=label)
a.plot(s,np.exp(-s),color=green,ls='--',label='Moving cuts, either port')
a.set(xlabel='Time × growth rate',ylabel='Fraction late given the final label',title='Linear seed, 70 / 30 input')
a.legend(fontsize=9)
e=np.linspace(2,20,250)
for mode,color,title in [('linear',blue,'Linear or moving cuts'),('cubic',orange,'Cubic seed'),('flat',green,'Flat seed')]:
    w=10.**(-e)
    prob=np.exp(-np.sqrt(-np.log(w))) if mode=='flat' else 2*w**(1/3 if mode=='cubic' else 1.)
    b.semilogy(e,prob,color=color,label=title)
b.set(xlabel='Decimal places of seed resolution',ylabel='Ambiguous fraction',title='Flat seeds need exceptional precision',ylim=(1e-8,.7))
b.legend(fontsize=9,loc='lower left')
finish(fig,name)
print(max(z['fine_err'] or 0 for z in checks))
