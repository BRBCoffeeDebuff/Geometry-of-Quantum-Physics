"""Largest heat reading under random physical mixing, Note 67P."""
from math import sqrt,exp
from itertools import product
from common import np,save,figure,finish,blue,green,orange,gray

rng=np.random.default_rng(67016)
M,K,c,r,cut,bias=65536,.50,1.,.02,.013,.003
L=c-K
def mub(d):
    if d==2:
        return np.array([np.eye(2),np.array([[1,1],[1,-1]])/sqrt(2),
            np.array([[1,1j],[1,-1j]])/sqrt(2)])
    a,j,x=np.indices((d,d,d))
    return np.concatenate([np.eye(d)[None],np.exp(2j*np.pi*((a*x*x+j*x)%d)/d)/sqrt(d)])

def bound(d):
    return (1+(d-1)/sqrt(d+1))/d

def optical(d):
    U=mub(d)
    unit=overlap=0.
    for i,B in enumerate(U):
        unit=max(unit,abs(B@B.conj().T-np.eye(d)).max())
        if i:
            overlap=max(overlap,abs(abs(U[:i]@B.conj().T)**2-1/d).max())
    worst=purity=0.
    for rank in (1,3):
        for j in range(32):
            a=rng.normal(size=(d,rank))+1j*rng.normal(size=(d,rank))
            a/=np.linalg.norm(a)
            w=(abs(U@a)**2).sum(axis=2)
            worst=max(worst,w.max(axis=1).mean())
            purity=max(purity,abs((w*w).sum()-1-np.linalg.norm(a@a.conj().T)**2))
    exact=''
    if d<=5:
        exact=0.
        for labels in product(range(d),repeat=d+1):
            linked=U[np.arange(d+1),labels]
            exact=max(exact,np.linalg.eigvalsh(linked.conj().T@linked)[-1]/(d+1))
        assert abs(exact-bound(d))<1e-9 if d==2 else exact<=bound(d)+1e-9
    assert max(unit,overlap,purity,worst-bound(d))<1e-9
    # A Haar row of a full complex unitary and the normalized exponential construction
    a=rng.normal(size=(48000,d))+1j*rng.normal(size=(48000,d))
    q=abs(a)**2
    h=q.max(axis=1)/q.sum(axis=1)
    avg=sum(1/i for i in range(1,d+1))/d
    se=h.std(ddof=1)/sqrt(len(h))
    assert abs(h.mean()-avg)<5*se
    return dict(d=d,haar=avg,sim_haar=h.mean(),se=se,finite_upper=bound(d),
        sampled=worst,finite_exact=exact,unit_error=unit,overlap_error=overlap,
        purity_error=purity,threshold_eta=bound(d)/(.998*(1-2*r-K)))

def score(heat,err,energy,lam):
    lower=np.maximum(0,np.minimum(c,np.max(heat+err,axis=1)-r)-K)
    return lower-lam*energy

def expected(e,d):
    one=.998*e+.002*e*(1-e)
    both=.001*e**2
    same=2/(d+1)
    return one*(L-r)+both*(same*L+(1-same)*(L-2*r/3))-bound(d)

def photon(d,e,kind):
    U=mub(d)
    a=np.eye(d,dtype=complex)[0]
    if kind=='uniform':
        a=np.ones(d)/sqrt(d)
    if kind=='complex':
        a=rng.normal(size=d)+1j*rng.normal(size=d)
        a/=np.linalg.norm(a)
    probabilities=abs(U@a)**2
    assert abs((probabilities**2).sum()-2)<1e-9
    setting=rng.integers(d+1,size=M)
    cum=np.cumsum(probabilities[setting],axis=1)
    cum[:,-1]=1.
    heat=np.zeros((M,d))
    sent=rng.choice(3,M,p=[.001,.998,.001])
    lost=np.zeros(M)
    for i in range(2):
        output=(rng.random((M,1))>cum).sum(axis=1)
        arrived=(sent>i)&(rng.random(M)<e)
        heat[np.arange(M),output]+=arrived
        lost+=(sent>i)&~arrived
    total=heat.sum(axis=1)+lost
    assert np.array_equal(total,sent)
    z=score(heat,rng.uniform(-r,r,heat.shape),total,bound(d))
    se=z.std(ddof=1)/sqrt(M)
    want=expected(e,d)
    assert abs(z.mean()-want)<5*se
    trials.append(dict(case=kind,absorption=e,expectation=want,mean=z.mean(),se=se,
        total=total.mean(),all_escape=(heat.max(axis=1)==0).sum(),
        one_port=(np.count_nonzero(heat,axis=1)==1).sum(),
        two_ports=(np.count_nonzero(heat,axis=1)==2).sum()))

def controls(d):
    U=mub(d)
    s=rng.integers(d+1,size=M)
    j=rng.integers(d,size=M)
    prev=np.roll(s,1)
    prev[0]=0
    history=np.where(prev==0,.6,1.)
    history[np.arange(0,M,511)]=100.
    for label,key,actual,energy in [
           ('previous setting',prev,s,history),('setting leak',s,s,np.ones(M)),
           ('fixed mixer',np.zeros(M,int),np.zeros(M,int),np.ones(M))]:
        # Send into the inverse of a proposed output. Use matrix products in batches.
        z=[]
        for k in range(0,M,512):
            ix=slice(k,k+512)
            a=U[key[ix],j[ix]].conj()
            w=abs((U[actual[ix]]@a[:,:,None])[:,:,0])**2
            hit=(key[ix]==actual[ix])
            assert np.max(abs(w.max(axis=1)-np.where(hit,1.,1/d)))<1e-9
            h=w*energy[ix,None]
            z.extend(score(h,np.full_like(h,r),energy[ix],bound(d)))
        variants.append(dict(case=label,energy=energy.mean(),excess=np.mean(z)))
    # Stores really hold 1. Uniform inputs leave at least 1/d at each port.
    # A predetermined uniform wave would not ensure that after mixing.
    # Send d orthogonal unresolved components, one per arm. All settings split equally.
    # Spend one in cyclic order, starting each full, refilling from d gates.
    stores=np.ones(d)
    for k in range(M):
        stores+=1/d
        stores[k%d]-=1
        stores=np.minimum(1,stores)
        assert stores.min()>-1e-9
    variants.append(dict(case='stores hold one',energy=1.,excess=L-bound(d)))

D=31
data=[optical(d) for d in [2,3,5,7,11,13,17,31,43]]
save('brightest-data',data)
trials,variants=[],[]
for kind in ('coordinate','uniform','complex'):
    photon(D,.5,kind)
photon(D,.4,'complex')
controls(D)
save('brightest-trials',trials)
save('brightest-controls',variants)
lam=bound(D)
floor=.998*.5*(1-2*r-K)-lam
false=exp(-2*M*((cut-bias)/L)**2)
miss=exp(-2*M*((floor-cut-bias)/(L+2*lam))**2)
save('brightest-check',[dict(lambda_MUB=lam,excess_floor=floor,
    mean=expected(.50,D),false_upper=false,miss_upper=miss,
    eta_for_cut=(lam+cut+bias)/(.998*(L-2*r)),calibration_slack=floor-cut-bias)])
assert floor>cut+bias and false<.001 and miss<.05
fig,(x,y)=figure('brightest','A randomly chosen mixer and the largest heat reading')
ds=[v['d'] for v in data]
x.plot(ds,[v['finite_upper'] for v in data],'o-',color=blue,label='Finite bases, upper bound')
x.plot(ds,[v['haar'] for v in data],'o-',color=green,label='Uniform rotation, optimum')
x.axhline(.998*.5*(L-2*r),color=orange,ls='--',label='Photon credit floor at 50%')
x.set(xlabel='Number of modes',ylabel='Credit per unit input',title='Concentration of wave energy')
x.legend(fontsize=8.5)
e=np.linspace(.3,.65,120)
y.plot(100*e,.998*e*(L-2*r)-lam,color=blue,label='Conservative excess')
y.plot(100*e,expected(e,D),color=green,label='Uniform meter noise')
y.axhline(cut+bias,color=orange,ls='--',label='Cut plus allowance')
y.axhline(0,color=gray,lw=.7)
y.scatter([50],[floor],color=blue,zorder=3)
y.set(xlabel='Absorption (%)',ylabel='Average excess per launch',title='31 receivers, 32 settings')
y.legend(fontsize=8.5,loc='upper left')
finish(fig,'brightest')
