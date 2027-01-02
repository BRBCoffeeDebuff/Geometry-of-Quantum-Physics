"""92D. Phase-bit success and a single monitor click, all launches."""
from common import np,save,figure,finish,blue,green,orange,gray
from scipy.stats import beta,poisson
name='phasesign'
rng=np.random.default_rng(92004)
weights=np.array([.005,.994,.001])
dark=1.e-5


def classical(c,eta=.8):
    return .5+.5*np.sqrt(1-(1-c)**(4/eta))


def direct(mu):
    # Photon basis, then two orthonormal directions from QR.
    h=np.sqrt(poisson.pmf(np.arange(260),mu))
    assert abs(h@h-1)<1e-8
    k=h*(-1.)**np.arange(len(h))
    _,R=np.linalg.qr(np.stack([h,k],axis=1))
    diff=R@np.diag([1.,-1.])@R.T
    return .5+np.linalg.eigvalsh(diff)[-1]/2


def mixed(m,eta):
    intensity=rng.uniform(0,m,size=7)
    w=rng.dirichlet(np.ones(7))
    # Photon-count basis of the input marginal purifies into an unrestricted
    # reference. Compute the optimal binary readout on this pure joint pair.
    diag=poisson.pmf(np.arange(260)[:,None],intensity)@w
    B=np.sqrt(diag)
    R=np.linalg.qr(np.stack([B,B*(-1.)**np.arange(len(B))],axis=1))[1]
    P=.5+np.linalg.eigvalsh(R@np.diag([1.,-1.])@R.T)[-1]/2
    C=1-diag@((1-eta)**np.arange(len(B)))
    ceiling=classical(C,eta)
    known=w@np.array([direct(v) for v in intensity])
    assert P<=ceiling+1e-8 and known<=P+1e-8
    return dict(maximum=m,eta=eta,mean=w@intensity,click=C,ceiling=ceiling,
                purified=P,known_components=known)


save(name+'-mixtures',[mixed(m,eff) for m in [.1,1,5,60] for eff in [.42,.8,1.]
                       for _ in range(35)])


def arm(x=.43,vis=.998,eff=.98,eta=.8,p=weights,bg=dark):
    # Relative to the CORRECT port. Swap the ports for the other sign.
    amp=np.array([np.sqrt(1-x),np.exp(1j*np.arccos(vis))*np.sqrt(x)])
    ports=abs(np.array([[1,1],[1,-1]])@amp/np.sqrt(2))**2
    hit=ports*eff
    # Perfect registration for one or more after independent loss.
    laws=[]
    for j in range(3):
        gates=np.array([1.,0,0,0])
        seq=[hit]*j+[np.array([bg,0]),np.array([0,bg])]
        for u,v in seq:
            old=gates
            gates=np.zeros(4)
            for k,prob in enumerate(old):
                gates[k]+=prob*(1-u-v)
                gates[k|1]+=prob*u
                gates[k|2]+=prob*v
        laws.append(gates)
    empty,yes,no,both=p@np.array(laws)
    success=yes+(empty+both)/2
    c=1-(1-bg)*(p@((1-eta*x)**np.arange(3)))
    bias=(1-bg)*sum(p[j]*((1-hit[1])**j-(1-hit[0])**j) for j in range(3))
    assert abs(success-(1+bias)/2)<1e-8
    return dict(x=x,visibility=vis,eff=eff,monitor=eta,none=empty,right=yes,wrong=no,
                both=both,P=success,C=c,classical=classical(c,eta),
                margin=success-classical(c,eta))


rows=[]
for x in np.arange(1,100)/100:
    row=arm(x)
    ideal=arm(x,1.,1.,.8,np.array([0,1.,0]),0)
    mu=-np.log(1-ideal['C'])/.8
    ref=direct(mu)
    assert abs(ref-ideal['classical'])<1e-8
    rows.append(dict(**row,ideal=ideal['P'],laser=ref,ideal_margin=ideal['margin']))
save(name+'-data',rows)


def exact(n,k,upper):
    # Cache repeated binomial limits, including all and none.
    u,idx=np.unique(k,return_inverse=True)
    if upper:
        ok=u<n
        val=np.ones(len(u))
        val[ok]=beta.ppf(.9975,u[ok]+1,n-u[ok])
    else:
        ok=u>0
        val=np.zeros(len(u))
        val[ok]=beta.ppf(.0025,u[ok],n-u[ok]+1)
    return val[idx]


def experiment(x,vis,eff,drop):
    t=arm(x,vis,eff)
    n=2000000; m=12000
    low=exact(n,rng.binomial(n,(1-drop)*t['P'],size=m),False)-.001
    up=np.minimum(1,exact(n,rng.binomial(n,drop+(1-drop)*t['C'],size=m),True)+.001)
    margin=low-classical(up)
    return dict(x=x,vis=vis,eff=eff,missing=drop,N=n,mean_lower=low.mean(),
                mean_upper=classical(up).mean(),power=(margin>0).mean(),
                mc_se=(margin>0).std()/np.sqrt(m))


powers=[experiment(*t,dr) for t in [(.43,.998,.98),(.43,.998,.96),(.43,.98,.98),
        (.43,0.,.98),(.01,.998,.98),(.35,.998,.98)]
        for dr in [0.,.001,.002,.004,.006,.008,.01,.02]]
save(name+'-power',powers)
ctrl=[]
for mu in [.01,.1,.5,1.,2.,5.]:
    actual=direct(mu)
    for eta in [0.,.4,.8,1.]:
        c=1-np.exp(-eta*mu)
        ctrl.append(dict(mean=mu,actual_efficiency=eta,assumed=.8,P=actual,C=c,
                         assumed_ceiling=classical(c),excess=actual-classical(c)))
save(name+'-controls',ctrl)
fig,(ax,bx)=figure(name,'A late phase guess tests the state in the shifted path',(10.7,4.2))
sel=rows[:50]
ax.plot([k['C'] for k in sel],[k['classical'] for k in sel],color=orange,
        label='Best coherent mixture')
ax.plot([k['x']*.8 for k in sel],[k['ideal'] for k in sel],color=blue,label='One ideal excitation')
ax.plot([k['C'] for k in sel],[k['P'] for k in sel],color=green,ls=':',label='Imperfect example')
ax.set(xlabel='Monitor click probability',ylabel='Probability of a correct sign',
       title='No photon-number cutoff')
ax.legend(fontsize=8)
for key,col,label in [('ideal_margin',blue,'Ideal'),('margin',green,'Imperfect')]:
    bx.plot([j['x'] for j in sel],[100*j[key] for j in sel],color=col,label=label)
bx.axhline(0,color=gray,ls=':')
bx.scatter([.43],[100*rows[42]['margin']],color=orange,zorder=4,label='Planned comparison')
bx.set(xlabel='Splitter fraction sent to the phase choice',ylabel='Excess (percentage points)',
       title='The advantage disappears for a very weak input')
bx.legend(fontsize=8)
finish(fig,name)
