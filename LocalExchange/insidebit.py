"""65Z. Count all changes, not the parity at the two endpoints."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import expm
rng=np.random.default_rng(65026)
N=100000
u=.125
g=(1-u**.25)/(1-u)
beta=(g-.25*u**(-.75))/(1-u)
alpha=g-(1+u)*beta
minimum=-.25*np.log(u)/(1-u)


def thermal(f):
    # Three-state construction with one inactive zero before thermal resets.
    h=f/8
    b=(.25-h*.5)/(1-h)
    mu=(.25-h*.5)/(1-h)
    a=mu+(.09375/(1-h)**2)/mu
    p=np.array([.5*mu/a,.5,.5*(1-mu/a)])
    Q=np.zeros((3,3))
    Q[:2,:2]=np.array([[-a,a],[b,-b]])*(-np.log1p(-a-b)/(a+b))
    Q+=(-np.log1p(-h))*(p[None,:]-np.eye(3))
    y=np.array([0,1,0])
    return p,Q,y


def changes(p,Q,y,t):
    return (p[:,None]*expm(t*Q)*(y[:,None]!=y)).sum()


def diagnose(p,Q,y):
    R=Q*(y[:,None]!=y)
    P=expm(Q)
    prob=P@y
    H=np.where(y==1,1-prob,prob)
    table=np.array([p@(1-y),(p*(1-y))@H,(p*(1-y))@(H**2),(p*y)@(H**2)])
    # Probability generating function E[z^number] evaluated at 1, 0 and -1.
    def F(z):
        return (p@expm(Q+(z-1)*R)).sum()
    assert abs(F(1)-1)<1.e-10
    D=changes(p,Q,y,1.)
    assert abs(F(-1)-(1-2*D))<1.e-10
    no=sum((p[y==v]@expm(Q[np.ix_(y==v,y==v)])).sum() for v in (0,1))
    assert abs(F(0)-no)<1.e-10
    activity=(p@R).sum()
    assert activity>=D-1.e-10 and no+D<=1+1.e-10
    return R,table,dict(expected_flips=activity,prob_change=D,no_flip=no,
                         back_after_flips=1-D-no,early=changes(p,Q,y,.25))


rows=[]
for f in np.r_[0.,1-np.geomspace(.95,1.e-9,65)]:
    p,Q,y=thermal(f)
    R,law,d=diagnose(p,Q,y)
    assert abs(law-[.5,.125,5/64,1/32]).max()<1.e-10
    assert d['expected_flips']>=minimum-1.e-10
    assert d['early']>=.25*g-1.e-10
    rows.append(dict(fraction=f,**d))
assert abs(rows[0]['expected_flips']-minimum)<1.e-10
assert abs(rows[0]['early']-.25*g)<1.e-10
save('insidebit-data',rows)
simple=(np.array([.5,.5]),np.log(2)*np.array([[-.5,.5],[.5,-.5]]),np.array([0,1]))
assert abs(diagnose(*simple)[2]['expected_flips']-.5*np.log(2))<1.e-10
controls=[('isolated',thermal(0.)),('connected',thermal(.8)),('fast',thermal(.999999)),
          ('single rate',simple)]
deriv=[]
for label,(p,Q,y) in controls:
    R,law,d=diagnose(p,Q,y)
    for eps in (1.e-2,1.e-3,1.e-4,1.e-5,1.e-6):
        est=(p@(expm(Q+eps*R)-expm(Q-eps*R))).sum()/(2*eps)
        deriv.append(dict(case=label,step=eps,estimated=est,exact=d['expected_flips'],
                          error=est-d['expected_flips']))
    assert abs(deriv[-1]['error'])<1.e-7
save('insidebit-step',deriv)
trials=[]
for label,(p,Q,y) in controls+[('gated',thermal(.8))]:
    vals=[changes(p,Q,y,t) for t in (1.,2.,.25)]
    if label=='gated':
        # No evolution for the first quarter. Full rate scaled by 4/3 thereafter.
        assert np.max(abs(expm(.75*(4*Q/3))-expm(Q)))<1.e-10
        vals[-1]=0.
    obs=rng.binomial(N,vals)/N
    pay=np.array([alpha,beta,-1.])
    val=obs@pay
    trials.append(dict(case=label,early=vals[-1],expected=pay@vals,first=obs[0],second=obs[1],
                       quarter=obs[2],observed=val,reject=int(val>.025)))
assert [r['reject'] for r in trials]==[0,0,0,0,1]
save('insidebit-trials',trials)

# Direct jump simulation on hidden states, including invisible transitions.
def paths(p,Q,y,n):
    rate=-Q.diagonal()
    jump=Q/np.where(rate>0,rate,1.)[:,None]+np.eye(len(p))
    start=rng.choice(len(p),p=p,size=n)
    current=start.copy()
    flips=np.zeros(n,int)
    remaining=np.ones(n)
    ids=np.flatnonzero(rate[current]>0)
    while len(ids):
        remaining[ids]-=rng.exponential(1/rate[current[ids]])
        ids=ids[remaining[ids]>0]
        before=current[ids]
        after=(rng.random(len(ids))[:,None]>jump[before].cumsum(axis=1)).sum(axis=1)
        flips[ids]+=(y[before]!=y[after])
        current[ids]=after
    assert np.array_equal(flips%2,(y[start]!=y[current]).astype(int))
    return flips


paths_out=[]
for label,device in controls:
    exact=diagnose(*device)[2]
    flips=paths(*device,200000)
    for size in (2000,20000,len(flips)):
        sample=flips[:size]
        se=sample.std(ddof=1)/np.sqrt(size)
        paths_out.append(dict(case=label,size=size,mean=sample.mean(),se=se,expected=exact['expected_flips'],
                              odd=np.mean(sample%2),odd_exact=exact['prob_change'],
                              none=np.mean(sample==0),none_exact=exact['no_flip']))
    assert abs(sample.mean()-exact['expected_flips'])<6*se
    assert abs(np.mean(sample==0)-exact['no_flip'])<.006
save('insidebit-paths',paths_out)
fig,(a,b)=figure('insidebit','The same three readings can hide very different numbers of switches')
xs=[-np.log10(1-d['fraction']) for d in rows]
a.plot(xs,[d['expected_flips'] for d in rows],lw=2,color=blue)
a.axhline(.25,c=gray,ls='--',label='Different endpoints')
a.set(ylabel='Mean switches per interval',xlabel='Closeness to the fast limit (decimal digits)')
a.legend(fontsize=8)
b.stackplot(xs,*[[d[key] for d in rows] for key in ('no_flip','back_after_flips','prob_change')],
            colors=[green,orange,blue],alpha=.85)
b.set(ylabel='Probability',xlabel='Closeness to the fast limit (decimal digits)',xlim=(0,9),ylim=(0,1))
for k,t in [(.12,'No switch'),(.58,'Switched and returned'),(.87,'Different endpoints')]:
    b.text(4.5,k,t,color='white',ha='center',fontsize=9)
finish(fig,'insidebit')
