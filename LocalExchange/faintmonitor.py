"""92H. An attenuated whole-pulse monitor and finitely many phase checks."""
from common import np,save,figure,finish,blue,green,orange,gray
from scipy.stats import beta
name='faintmonitor'
rng=np.random.default_rng(92008)


def certificate(P,C,h=.10,K=16,e=.02):
    c2=h*(2-h)
    ck=1-(1-h)**K
    if ck<=2*c2:
        return np.zeros_like(P)
    a=c2/(ck-c2)
    R=c2/(1-a+(1/a-1)*e**2)
    return np.maximum(0,(R*(2*P-1-a)-C)/(c2-h))


def rates(h,x=.43):
    prob=np.array([.005,.994,.001])
    v=.998
    read=.98
    quiet=(1-1.e-5)*(1-read*(.5+np.array([1,-1])*
                              v*np.sqrt(x*(1-x))))[:,None]**np.arange(3)@prob
    C=1-(1-1.e-5)*((1-h)**np.arange(3))@prob
    return .5+(quiet[1]-quiet[0])/2,C


def direct(K,h,count,mode):
    phi=2*np.pi*np.arange(K)/K
    mix=rng.uniform(0,.02)
    probs=(1-mix)/K+mix*rng.dirichlet(np.ones(K))
    phi+=rng.normal(size=K)*2.e-5
    leak=abs(probs@np.exp(1j*np.outer(phi,np.arange(1,K)))).max()
    n=np.array([0,1,1,2,2,3,4,K-1,K,K+1,2*K,2*K+1,1003,7007])
    bit=np.array([0,1,0,1,0,1,1,1,1,0,1,1,0,1])
    v=rng.normal(size=len(n))+1j*rng.normal(size=len(n))
    if mode=='near':
        v[1:3]=120*rng.uniform(.85,1.15,2)
    elif mode=='bright':
        v[0]=35
        v[8]=16
    v/=np.linalg.norm(v)
    # Direct average over the actual menu, using a relative rotation
    # which can have a large error on the bright states.
    B=(v*np.exp(1j*np.outer(phi,n))).T*np.sqrt(probs)
    rho=B@B.conj().T
    U=(-1.)**bit*np.exp(1j*rng.uniform(-.0005,.0005)*n)
    diff=rho-rho*np.outer(U,U.conj())
    D=np.maximum(0,np.linalg.eigvalsh(diff)).sum()
    w=abs(v)**2
    C=w@(1-(1-h)**n)
    s=w[n==1].sum()
    value=certificate((1+D)/2,C,h,K,leak)
    assert value<=s+1.e-8 and leak<.02
    return dict(K=K,eta=h,trial=count,kind=mode,leak=leak,D=D,C=C,p1=s,certified=value)


save(name+'-states',[direct(K,h,k,key) for K in [8,16,32] for h in [.04,.10,.15]
                     for key in ['near','random','bright'] for k in range(24)])
rows=[]
for K in [4,8,16,32,64]:
    for i in range(1,41):
        h=i/100
        p,c=rates(h)
        c2=h*(2-h)
        rows.append(dict(K=K,eta=h,success=p,click=c,bound=certificate(p,c,h,K),
                         exact=certificate(p,c,h,K,0),biased=certificate(p-.001,c+.001,h,K),
                         circle=(c2*(2*p-1)-c)/(c2-h),usable=int(1-(1-h)**K>2*c2)))
save(name+'-data',rows)


def broken():
    # Vacuum plus two photons, with one photon in the shifted path.
    # If the common angle is known to the reader it can be undone.
    p=.5+np.sqrt(.4*.6)
    c=.4*(1-.9**2)
    return [dict(control='leaked_turn',P=p,C=c,actual=0,false_bound=certificate(p,c)),
            dict(control='unmonitored_pair',P=1.,C=0.,actual=0,false_bound=certificate(1.,0.)),
            dict(control='sign_wire_on_vacuum',P=1.,C=0.,actual=0,
                 false_bound=certificate(1.,0.))]


save(name+'-controls',broken())


def proposal(N,miss):
    p,c=rates(.1)
    m=12000
    s=rng.binomial(N,(1-miss)*p,size=m)
    k=rng.binomial(N,miss+(1-miss)*c,size=m)
    lo=beta.ppf(.0025,s,N-s+1)-.001
    hi=beta.ppf(.9975,k+1,N-k)+.001
    low=certificate(lo,hi)
    hit=low>.85
    return dict(N=N,missing=miss,mean_lower=low.mean(),q05=np.quantile(low,.05),
                q95=np.quantile(low,.95),power=hit.mean(),mc_se=hit.std()/np.sqrt(m))


power=[proposal(n,miss) for n in [50000,250000,1000000,2000000]
       for miss in [0.,.00025,.0005,.001,.002,.003,.005,.01]]
save(name+'-power',power)
fig,(ax,bx)=figure(name,'How to charge a bright alternative for the clicks it would make',(10.9,4.1))
for K,col in [(8,gray),(16,blue),(32,green)]:
    t=[j for j in rows if j['K']==K]
    ax.plot([j['eta'] for j in t],[j['biased'] for j in t],color=col,label=str(K)+' angles')
ax.scatter([.10],[rows[89]['biased']],color=orange,zorder=4,label='Planned setting')
ax.set(xlabel='Monitor efficiency',ylabel='Lower bound on one excitation',
       title='Finite calibration and 0.001 bias per rate',ylim=(-.05,1))
ax.legend(fontsize=8)
for n,col in [(50000,gray),(250000,green),(2000000,blue)]:
    t=[j for j in power if j['N']==n]
    bx.plot([100*j['missing'] for j in t],[j['mean_lower'] for j in t],
            color=col,label=f'{n:,} per arm',marker='o')
bx.axhline(.85,color=orange,ls='--',label='Registered threshold')
bx.set(xlabel='Missing logs (%)',ylabel='Mean lower confidence bound',title='Sixteen common angles')
bx.legend(fontsize=8)
finish(fig,name)
