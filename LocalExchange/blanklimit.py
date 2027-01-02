"""91Z. Imperfect blank calibration for a common jump."""
from common import np,save,figure,finish,blue,green,orange,gray
from scipy.optimize import minimize_scalar
from scipy.stats import beta
rng=np.random.default_rng(91026)
name='blanklimit'
L=9/32
floor=.4873429352
def conservative(delta):
    return (1-delta)*floor+delta*(1+L)/4


def silent(P,w,l,d,x):
    A=w@np.minimum(P,x)
    return (1+l)/2-d*(1-d)*(A+l*(1+x)/2)-l*d*np.sqrt(max(0,1-2*x+((1-d)*x)**2))/2


def fixed(P,w,l,d):
    def value(x):
        return silent(P,w,l,d,x)
    t=minimize_scalar(value,method='bounded',bounds=(0,.5),options=dict(xatol=1e-13))
    x=min([0.,*P,t.x],key=value)
    return x,value(x)


def inspect(n,index):
    # The no-payment branch is filtered coherently at each slot.
    # Nonlocal mixing of all surviving amplitudes is allowed at the end.
    p=rng.dirichlet(np.ones(n))*.5
    w=rng.dirichlet(np.ones(n))
    l=rng.choice([.01,L,1.,1.3])
    P=np.cumsum(p)
    P[-1]=.5
    d=[1.,.5,rng.random()][index%3]
    phase=rng.uniform(-np.pi,np.pi,n)
    H=np.r_[np.sqrt(p)*np.exp(1j*phase),1/np.sqrt(2)]
    pair=np.column_stack([H,H])
    pair[-1,1]*=-1
    v=1.
    avg=0.
    for j in range(n):
        vac=rng.uniform(.65,1) if index%5 else 1.
        if index%17==0 and j==0:vac=0.
        occ=rng.uniform(0,1)
        filt=np.full(n+1,vac,dtype=complex)
        filt[j]=occ*np.exp(1j*rng.uniform(-np.pi,np.pi))
        pair*=filt[:,None]
        v*=vac**2
        mass=np.sum(abs(pair)**2,axis=0)
        assert abs(mass[0]-mass[1])<1e-8
        x=1-mass[0]
        avg+=w[j]*x
    h,b=pair.T
    diff=(2*d-d*d)*np.outer(h,h.conj())-d*d*np.outer(b,b.conj())
    e,U=np.linalg.eigh(diff)
    ports=abs(U.conj().T@pair)**2
    level=(e>1.e-12)*d
    terminal=x*(.5-d*(1-d))+np.sum(ports*(level[:,None]-np.array([1.,0.]))**2)/2
    direct=.5-d*(1-d)*avg+l*terminal
    blank=1-v
    assert abs(h.conj()@b-(blank-x))<1.e-8
    blind=(1+l)*(.5-d*(1-d))
    y,best=fixed(P,w,l,d)
    rate=min(x,blank)
    z=np.clip((x-rate)/(1-rate),0,.5) if rate<1-1.e-12 else 0
    immediate=rate*blind+(1-rate)*silent(P,w,l,d,z)
    limit=best+blank*min(0.,blind-best)
    assert direct+1e-8>=immediate>=limit-1.e-8
    return dict(n=n,case=index,d=d,penalty=l,blank=blank,paid=x,earlier=avg,
                observed=direct,matched=immediate,optimal=limit,silent=best)


save(name+'-data',[inspect(n,j) for n in [1,2,8,12] for j in range(80)])
P=np.arange(1,9)/16
w=np.ones(8)/8
curves=[]
for d in [.5,.59861,.8,1.]:
    x,J=fixed(P,w,L,d)
    # Direct unitary propagation on the silent branch and both random policies.
    R=np.array([[np.sqrt(.5-x)]*2,[np.sqrt(.5),-np.sqrt(.5)]])
    e,V=np.linalg.eigh(R@np.diag([d*(2-d),-d*d])@R.T)
    prob=abs(V.T@R)**2
    loss=np.sum(prob*((e>0)[:,None]*d-np.array([1,0]))**2)/2
    gross=loss+x*(.5-d*(1-d))
    opt=.5-d*(1-d)*(w@np.minimum(x,P))+L*gross
    assert abs(opt-J)<1.e-8
    for q in np.linspace(0,1,101):
        early=(1-q)*opt+q*(1+L)*(.5-d*(1-d))
        delay=early+q*d*(1-d)*w[:-1].sum()
        assert min(early,opt)>=conservative(q)-1e-8
        curves.append(dict(d=d,blank=q,x=x,silent=opt,early=early,delayed=delay,
                           best=min(early,opt),uniform=conservative(q)))
save(name+'-curves',curves)


def trial(b,miss):
    # One independent false-start coin at date one for signals and blanks.
    law=[b]
    cost=[(1+L)/4]
    for h,sign in [(1,1),(0,-1)]:
        for k in range(4):
            law.append((1-b)/32)
            cost.append(h*k/8+(1+L-k/8)/4)
        for port in [-1,1]:
            a=(.5+port/np.sqrt(2))**2/1.5
            law.append((1-b)*(.5+sign*port/np.sqrt(2))**2/4)
            cost.append(h+L*(a-h)**2)
    assert abs(np.dot(cost,law)-((1-b)*.47265625+b*(1+L)/4))<1e-8
    n,m=300000,50000
    count=12000
    r=rng.multinomial(n,np.r_[np.array(law)*(1-miss),miss],size=count)
    score=r@np.r_[cost,1+L]/n
    upper=score+.0015+(1+L)*np.sqrt(np.log(400)/(2*n))
    nb=rng.binomial(m,b+(1-b)*miss,size=count)
    k,inv=np.unique(nb,return_inverse=True)
    u=np.ones(len(k))
    valid=k<m
    u[valid]=beta.ppf(.9975,k[valid]+1,m-k[valid])
    lower=conservative(np.minimum(1,u[inv]+.0005))
    reject=upper<lower
    return dict(blank=b,missing=miss,signal=n,blanks=m,mean_upper=upper.mean(),
                mean_lower=lower.mean(),power=reject.mean(),mc_se=reject.std()/np.sqrt(count))


power=[trial(b,m) for b in [0,.01,.05,.2,.5,.7,1.] for m in [0,.002,.004,.006,.008,.01]]
save(name+'-power',power)
fig,(ax,bx)=figure(name,'How much can a false start help a fixed-size payment?',(10.8,4.15))
z=np.linspace(0,1,101)
ax.plot(z,conservative(z),color=gray,ls='--',label='Safe floor for all sizes')
for d,c in [(.5,blue),(.59861,green),(1.,orange)]:
    sample=[row['best'] for row in curves if row['d']==d]
    ax.plot(z,sample,color=c,label='Size '+str(d))
ax.set(title='Best error at a given blank allowance',xlabel='Allowed blank start probability',
       ylabel='Weighted squared error')
ax.legend(fontsize=8)
for q,c in [(0,green),(.2,blue),(.5,orange)]:
    t=[r for r in power if r['blank']==q]
    bx.plot([r['missing']*100 for r in t],[r['power'] for r in t],marker='o',
            label=str(int(q*100))+'% false starts',color=c)
bx.set(title='Forecast for the variable controller',xlabel='Missing records (%)',
       ylabel='Probability of rejecting a common size',ylim=(-.05,1.05))
bx.legend(fontsize=8)
finish(fig,name)
