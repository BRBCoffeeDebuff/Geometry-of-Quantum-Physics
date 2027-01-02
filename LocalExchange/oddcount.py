"""92E. Certifying single occupation using one click and a delayed phase bit."""
from common import np,save,figure,finish,blue,green,orange,gray
from scipy.stats import beta
from scipy.optimize import linprog
name='oddcount'
rng=np.random.default_rng(92005)


def need(P):
    y=np.clip(P,.5,1.)
    return .5-np.sqrt(y*(1-y))


def lower(P,C,h):
    if h<=0 or h>=1:return np.zeros_like(C)
    c3=1-(1-h)**3
    return np.maximum(0,(c3*need(P)-C)/(c3-h))


def optimal(B,turn):
    # Give the phase reader access to a purifying reference.
    v=B.ravel()
    alt=(np.exp(1j*turn*np.arange(len(B)))[:,None]*B).ravel()
    r=np.linalg.qr(np.stack([v,alt],axis=1))[1]
    D=r@np.diag([1.,-1.])@r.conj().T
    return .5+np.linalg.eigvalsh(D)[-1]/2


def random_case(n,h,t):
    B=rng.normal(size=(n,3))+1j*rng.normal(size=(n,3))
    B[0]*=np.sqrt(n)
    B[1]*=np.sqrt(n)
    B/=np.linalg.norm(B)
    probs=np.sum(abs(B)**2,axis=1)
    click=(1-(1-h)**np.arange(n))@probs
    p=optimal(B,t)
    L=lower(p,click,h)
    assert L<=probs[1]+1.e-8
    return dict(dimension=n,eff=h,phase=t,P=p,C=click,p1=probs[1],bound=L)


save(name+'-states',[random_case(n,h,np.pi+s) for n in [4,8,17,61] for s in [0.,.45,-.75]
                     for h in [.1,.35,.8] for _ in range(15)])


def lp(k,h,p,C):
    ids=np.arange(k+1)
    # Require the optimal success to be at least p, so odd weight lies
    # in a two-sided interval. The click rate here is fixed exactly.
    obj=np.eye(1,k+1,1)[0]
    A=np.array([ids%2,-(ids%2)])
    res=linprog(obj,A_ub=A,b_ub=[1-need(p),-need(p)],
                A_eq=[np.ones(k+1),1-(1-h)**ids],b_eq=[1,C],bounds=(0,None),
                method='highs',options={'primal_feasibility_tolerance':1e-9})
    if not res.success:
        assert res.status==2
        return ''
    assert res.fun+1.e-8>=lower(p,C,h)
    return res.fun


rows=[]
for h in [.1,.35,.8,1.]:
    for p in [.5,.65,.91,.981,1.]:
        r=need(p)
        for t in [0.,.4,1.,1.5,2.]:
            c3=1-(1-h)**3
            C=(h+(c3-h)*min(t,1))*r+(1-c3*r)*max(t-1,0)*.95
            values=[lp(k,h,p,C) for k in [2,3,8,40,100]]
            assert values[-1]!='' and abs(values[-1]-lower(p,C,h))<1e-8
            rows.append(dict(h=h,p=p,C=C,lower=lower(p,C,h),
                             **{'cut'+str(k):v for k,v in zip([2,3,8,40,100],values)}))
save(name+'-lp',rows)


def rates(h,x=.43):
    # Independent analytic recomputation from no-click probabilities.
    w=np.array([.005,.994,.001])
    exposure=.98*(.5+np.array([1,-1])*.998*np.sqrt(x*(1-x)))
    quiet=(1-1.e-5)*((1-exposure[:,None])**np.arange(3))@w
    q=.5+.5*(quiet[1]-quiet[0])
    c=1-(1-1.e-5)*((1-h*x)**np.arange(3))@w
    true=w[1]*x+w[2]*2*x*(1-x)
    return q,c,true


scan=[]
for i in range(1,101):
    h=i/100
    p,C,truth=rates(h)
    scan.append(dict(eta=h,P=p,C=C,actual=truth,minimum=float(lower(p,C,h)),
                     with_bias=float(lower(p-.001,C+.001,h)),
                     naive_wrong_eta=float(lower(p,C,.8))))
save(name+'-data',scan)
# Direct counterexamples, including a pi/2 encoder on the two sector.
controls=[]
for k in [1,2,3,5,31]:
    v=np.zeros((k+1,1))
    v[[0,k],0]=np.sqrt(.5)
    for angle in [np.pi,np.pi/2,np.pi+.1]:
        p=optimal(v,angle)
        for h in [.35,1.]:
            c=(1-(1-h)**k)/2
            controls.append(dict(n=k,phase=angle,eta=h,P=p,C=c,actual=float(k==1)/2,
                                 inferred=float(lower(p,c,h))))
save(name+'-controls',controls)


def experiment(h,drop):
    n=2000000; reps=10000
    p,c,_=rates(h)
    a=rng.binomial(n,p*(1-drop),reps)
    u=rng.binomial(n,c*(1-drop)+drop,reps)
    y=beta.ppf(.0025,a,n+1-a)-.001
    z=beta.ppf(.9975,u+1,n-u)+.001
    L=lower(y,z,h)
    hit=L>.25
    return dict(eta=h,missing=drop,trials=n,lower_mean=L.mean(),
                q05=np.quantile(L,.05),q95=np.quantile(L,.95),
                power=hit.mean(),mc_se=hit.std()/np.sqrt(reps))


power=[experiment(h,v) for h in [.01,.1,.35,.5,.8,1.]
       for v in [0,.001,.003,.005,.007,.01,.02]]
save(name+'-power',power)
fig,(ax,bx)=figure(name,'A perfect on/off counter cannot tell one photon from three',(11,4.1))
for k,col,desc in [('actual',gray,'Actual in the simulation'),('minimum',blue,'Certified by exact rates'),
                   ('with_bias',orange,'With 0.001 bias per rate')]:
    ax.plot([v['eta'] for v in scan],[v[k] for v in scan],color=col,label=desc)
ax.set(title='One calibrated attenuation can help',xlabel='Monitor efficiency',
       ylabel='Single-occupation probability',ylim=(-.02,.49))
ax.legend(fontsize=8,loc='lower center')
for rate,col in [(0,blue),(.003,green),(.01,orange)]:
    sel=[v for v in power if v['missing']==rate]
    bx.plot([j['eta'] for j in sel],[j['lower_mean'] for j in sel],
            'o-',label=str(100*rate)+'% missing',color=col)
bx.axhline(.25,ls='--',color=gray,label='Registered level')
bx.set(title='Two million trials per arm',xlabel='Monitor efficiency',
       ylabel='Mean lower confidence bound',ylim=(-.02,.41))
bx.legend(fontsize=8,loc='lower center')
finish(fig,name)
