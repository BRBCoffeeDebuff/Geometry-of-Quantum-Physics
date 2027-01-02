"""92A. Whole-pulse occupation from asymmetric mode routing."""
from common import np,save,figure,finish,blue,green,orange,gray
from scipy.stats import beta
name='twocounters'
rng=np.random.default_rng(92001)
a,b,r=.8,.18,.92
W=1+9/32
risk=.00125


def price(u,v,z):
    return max((2-u)/(2*u*v),1/(u*z))


def monitor(n,m,u,v,z):
    # Exact inclusion-exclusion, ordered as none, A only, B only, both.
    empty=(1-u-v)**n*(1-z)**m
    noA=(1-u)**n
    noB=(1-v)**n*(1-z)**m
    return np.array([empty,noB-empty,noA-empty,1-noA-noB+empty])


def add(law,u,v):
    # States are the two latched gate bits. No reset within the launch.
    out=np.zeros(4)
    for k,p in enumerate(law):
        out[k]+=p*(1-u-v)
        out[k|1]+=p*u
        out[k|2]+=p*v
    return out


def score(p,u,v,z):
    return (p[1]+p[3])/u-price(u,v,z)*p[3]


rows=[]
for u,v,z in [(a,b,r),(.45,.45,.15),(.23,.76,.91),(.5,.5,1.),(.95,.01,.004)]:
    current=np.array([1.,0.,0.,0.])
    for n in range(501):
        pos=current
        for m in range(6):
            direct=monitor(n,m,u,v,z)
            bound=score(pos,u,v,z)
            assert abs(direct-pos).max()<1e-9
            assert bound<=int(n==1 and m==0)+1e-9
            if n in [0,1,2,3,5,20,500] and m in [0,1,5]:
                rows.append(dict(a=u,b=v,r=z,target=n,other=m,A=1-pos[0]-pos[2],
                                 both=pos[3],bound=bound,truth=int(n==1 and m==0),
                                 weak_penalty=bound+.01*pos[3]))
            pos=add(pos,0,z)
        current=add(current,u,v)
save(name+'-data',rows)


def adjusted(e,blank):
    floor=.4873429352*(1-blank)+.3203125*blank
    q=floor/W
    return W*np.maximum(0,np.sqrt(q*(1-e))-np.sqrt(e*(1-q)))**2


# Pure and mixed preparations with matching monitor counts, and a readout
# which can see the relative amplitude. Also compare with Poisson light.
checks=[]
for e in np.r_[0.,np.logspace(-8,-1,15),.5,1.]:
    p=(1-e)*monitor(1,0,a,b,r)+e*monitor(0,1,a,b,r)
    q=.4873429352/W
    vec=np.array([np.sqrt(1-e),np.sqrt(e)])
    effect=np.array([np.sqrt(q),-np.sqrt(1-q)])
    pure=W*abs(effect@vec)**2
    mix=W*((effect**2)@(vec**2))
    assert pure>=adjusted(e,0)-1.e-9 and abs(score(p,a,b,r)-(1-e))<1e-9
    checks.append(dict(error=e,credit=score(p,a,b,r),coherent=pure,incoherent=mix,
                       angular_bound=adjusted(e,0),mixture_bound=(1-e)*.4873429352))
save(name+'-coherence',checks)
controls=[]
for mu in [0,.01,.1,.5,1.,2.,4.,10.,25.]:
    na,nb=np.exp(-mu*a),np.exp(-mu*b)
    p=np.array([na*nb,(1-na)*nb,na*(1-nb),(1-na)*(1-nb)])
    assert score(p,a,b,r)<=mu*np.exp(-mu)+1e-9
    controls.append(dict(mean=mu,poisson_single=mu*np.exp(-mu),credit=score(p,a,b,r),
                         both=p[3]))
save(name+'-classical',controls)
assert score(monitor(1,1,a,b,0),a,b,r)>.99999
assert score(monitor(1,0,a,b,r),a,b,r)>.99999  # same data if wrong mode replaces target


def upper(k,n):
    idx,inverse=np.unique(k,return_inverse=True)
    values=np.ones(len(idx))
    mask=idx<n
    values[mask]=beta.ppf(1-risk,idx[mask]+1,n-idx[mask])
    return values[inverse]


def power(N,drop):
    m=5000
    # Perfect target pulse, dark clicks in the monitor only.
    dark=1.e-7
    p=add(add(monitor(1,0,a,b,r),dark,0),0,dark)
    counts=rng.multinomial(N,np.r_[p*(1-drop),drop],size=m)
    hits=counts[:,1]+counts[:,3]
    both=counts[:,3]+counts[:,-1]
    # Round A counts down before evaluating exact limits, to save computation.
    h=max(1,N//10000000)
    A=np.maximum(0,1-upper(N-(hits//h)*h,N)-1e-6)
    C=np.minimum(1,upper(both,N)+1e-6)
    error=np.clip(1-A/a+price(a,b,r)*C,0,1)
    blank=min(1.,upper(np.array([0]),50000)[0]+.0005)
    limit=adjusted(error,blank)
    # Propagate ports on untouched signals. Blank and load records complete.
    cost=[];law=[]
    for y,s in [(1,1),(0,-1)]:
        for k in range(4):
            law.append(1/32)
            cost.append(y*k/8+(W-k/8)/4)
        for f in [1,-1]:
            law.append((.5+s*f/np.sqrt(2))**2/4)
            final=(.5+f/np.sqrt(2))**2/1.5
            cost.append(y+(9/32)*(y-final)**2)
    assert abs(np.dot(law,cost)-.47265625)<1e-9
    n=3000000
    data=rng.multinomial(n,law,size=m)@np.array(cost)/n
    high=data+.0015+W*np.sqrt(np.log(1/risk)/(2*n))
    win=high<limit
    return dict(monitors=N,lost_monitor=drop,error_limit=error.mean(),mean_floor=limit.mean(),
                mean_upper=high.mean(),power=win.mean(),mc_se=win.std()/np.sqrt(m))


out=[power(N,drop) for N in [10**6,10**7,10**8,10**9,10**10]
     for drop in [0.,1e-6,1e-5,1e-4]]
save(name+'-power',out)
fig,(ax,bx)=figure(name,'Two counters can check the input, at a price',(10.6,4.1))
e=np.logspace(-7,-1,400)
ax.semilogx(e,adjusted(e,0),color=blue,label='Possible coherence')
ax.semilogx(e,(1-e)*.4873429352,color=green,label='Independent mixtures')
ax.axhline(.47265625,color=orange,ls='--',label='Ideal variable load')
ax.set(xlabel='Probability outside the target state',ylabel='Lower limit on weighted error',
       title='Small amplitudes can matter')
ax.legend(fontsize=8)
for rate,c in [(0.,blue),(1e-6,green),(1e-5,orange)]:
    pts=[t for t in out if t['lost_monitor']==rate]
    bx.semilogx([t['monitors'] for t in pts],[t['power'] for t in pts],
                marker='o',label=str(int(rate*1e6))+' missing per million',color=c)
bx.set(xlabel='Independent monitor launches',ylabel='Probability of rejection',
       title='Even a perfect source is difficult to certify',ylim=(-.05,1.05))
bx.legend(fontsize=8,loc='center left')
finish(fig,name)
