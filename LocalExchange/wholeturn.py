"""92F. Global common phase choices and total click cost."""
from common import np,save,figure,finish,blue,green,orange,gray
from scipy.stats import beta
from scipy.optimize import minimize_scalar,brentq
name='wholeturn'
rng=np.random.default_rng(92006)


def support(K,h,d):
    # Return the cost and an attaining mixture: weight of the zero
    # residue strategy, its contrast and its occupied fraction.
    c2=h*(2-h)
    if K==0:
        return c2*d,1-d,0.,0.
    a=(1-(1-h)**K)/2
    t=max(0.,1-c2/a)
    point=(1-t*t)/(1+t*t)
    u=min(d,point)
    w=(1-d)/(1-point) if d>point else 1.
    r=(1-np.sqrt(max(0,1-u*u)))/2
    return w*2*a*r+(1-w)*c2,w,u,r


def cost(K,h,D,s):
    if s>=D:return s*h
    return s*h+(1-s)*support(K,h,(D-s)/(1-s))[0]


def infer(K,h,D,C):
    D=np.clip(D,0.,1.)
    if cost(K,h,D,0)<=C:return 0.
    # Locate a feasible value, including a possible minimum in the interior.
    def test(v):
        return cost(K,h,D,v)-C
    res=minimize_scalar(test,bounds=(0.,D),method='bounded',options=dict(xatol=1e-13))
    top=min([res.x,D],key=test)
    if test(top)>1e-10:return -1.
    if test(top)>0:return top
    return brentq(test,0,top,xtol=1.e-13)


def average(v,n,odd,K):
    # Matrix averaging and binary testing in the actual occupied basis.
    rho=np.outer(v,v.conj())
    if K:
        phase=np.exp(2j*np.pi*np.outer(np.arange(K),n)/K)
        mixed=rho*(phase.T@phase.conj()/K)
    else:
        mixed=rho*(n[:,None]==n)
    sign=(-1.)**odd
    return np.maximum(0,np.linalg.eigvalsh(mixed-mixed*sign[:,None]*sign)).sum()


def build(K,h,D,s):
    price,w,u,r=support(K,h,(D-s)/(1-s))
    n=np.array([0,K or 4,2,2,1,1])
    odd=np.array([0,1,0,1,0,1])
    probs=(1-s)*np.array([w*(1-r),w*r,(1-w)/2,(1-w)/2,0.,0.])
    probs[-2:]=s/2
    contrast=average(np.sqrt(probs),n,odd,K)
    click=probs@(1-(1-h)**n)
    assert abs(contrast-D)<1.e-8 and abs(click-cost(K,h,D,s))<1.e-8
    # Independent search over the share y of perfectly readable two-photon
    # states. For the continuous case no zero-residue vacuum coherence remains.
    d=(D-s)/(1-s)
    if K:
        def alt(y):
            return h*(2-h)*y+(1-(1-h)**K)*((1-y)-np.sqrt(max(0,(1-y)**2-(d-y)**2)))/2
        v=minimize_scalar(alt,bounds=(0,d),method='bounded',options=dict(xatol=1e-13))
        assert abs(min(v.fun,alt(0),alt(d))-price)<1.e-8
    return dict(K=K,eta=h,D=D,singles=s,alias_weight=w,conditional_occupation=r,
                predicted=cost(K,h,D,s),click=click,actual_contrast=contrast)


Ks=[0,2,3,4,8,16,32]
examples=[build(k,h,d,s) for k in Ks for h in [.1,.35,.5,.8]
          for d in [.5,.9,.98,1.] for s in [0.,.25,.49]]
save(name+'-construct',examples)


def check(k,h,cut):
    n=np.r_[0,np.repeat(np.arange(1,cut+1),2)]
    odd=np.r_[0,np.tile([0,1],cut)]
    B=rng.normal(size=len(n))+1j*rng.normal(size=len(n))
    B[0]*=np.sqrt(cut)
    B/=np.linalg.norm(B)
    # A mixture with one phase-random input in the same apparatus.
    g=rng.random()
    D=g*average(B,n,odd,k)
    click=abs(B)**2@(1-(1-h)**n)
    s=sum(abs(B[n==1])**2)
    floor=cost(k,h,D,s)
    assert floor<=click+1e-8
    return dict(K=k,eta=h,cut=cut,coherent=g,contrast=D,click=click,singles=s,floor=floor)


save(name+'-states',[check(k,h,n) for n in [2,5,12,32] for k in Ks for h in [.1,.35,.8]
                     for _ in range(5)])


def rates(x=.43):
    w=np.array([.005,.994,.001])
    u=.98*(.5+np.array([1,-1])*.998*np.sqrt(x*(1-x)))
    q=(1-1e-5)*((1-u[:,None])**np.arange(3))@w
    c=1-(1-1e-5)*(w@(.65**np.arange(3)))
    return .5+(q[1]-q[0])/2,c


p,C=rates()
D=2*p-1
scan=[]
for k in [0,*range(2,41)]:
    floor=cost(k,.35,D,0)
    lowest=infer(k,.35,D,C)
    assert 0<=lowest<=.994
    scan.append(dict(K=k,P=p,D=D,C=C,no_single_cost=floor,minimum=lowest,
                     biased=infer(k,.35,D-.002,C+.001)))
save(name+'-data',scan)


def forecast(drop):
    N=2000000
    reps=12000
    a=rng.binomial(N,p*(1-drop),reps)
    b=rng.binomial(N,C*(1-drop)+drop,reps)
    lower=beta.ppf(.0025,a,N+1-a)-.001
    upper=beta.ppf(.9975,b+1,N-b)+.001
    d=np.maximum(0,2*lower-1)
    # At .35 the vacuum curve alone sets the no-single floor.
    minimum=(1-.65**16)*(1-np.sqrt(1-d*d))/2
    hit=upper<minimum
    return dict(K=16,missing=drop,N=N,mean_minimum=minimum.mean(),mean_upper=upper.mean(),
                power=hit.mean(),mc_se=hit.std()/np.sqrt(reps))


save(name+'-power',[forecast(t) for t in [0.,.0005,.001,.002,.003,.004,.005,.01,.02]])
fig,(ax,bx)=figure(name,'The entire pulse gets the same private phase',(10.9,4.1))
xs=np.linspace(0,1,401)
for k,c,lab in [(2,orange,'Two angles'),(16,blue,'Sixteen angles'),(0,green,'Continuous uniform')]:
    ax.plot(xs,[cost(k,.35,u,0) for u in xs],label=lab,color=c)
ax.scatter([D],[C],label='Simulated rates',color=gray,zorder=5)
ax.set(title='Lowest monitor rate without singles',xlabel='Sign advantage (twice accuracy minus one)',
       ylabel='All-path click probability')
ax.legend(fontsize=8)
bx.plot([r['K'] for r in scan[1:]],[r['minimum'] for r in scan[1:]],color=blue,
        marker='.',label='Finite uniform menu')
bx.axhline(scan[0]['minimum'],color=green,ls='--',label='Continuous uniform')
bx.set(title='The gap survives large finite menus',xlabel='Number of common phases',
       ylabel='Certified single-occupation probability',ylim=(-.04,1))
bx.legend(fontsize=8,loc='center right')
finish(fig,name)
