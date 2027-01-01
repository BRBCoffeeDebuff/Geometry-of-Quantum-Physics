"""Absolute energy alarms for an exchange with a thermal reference."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import expm
from scipy.special import roots_legendre
from scipy.stats import beta as betadist
name='onealarm'
rng=np.random.default_rng(72026)
vmin=.5-1/(4*np.pi)
eps,limit,miss=.005,.02,.00002
alpha=.001
target=.1
tests,trials,resources,rare,areas=[],[],[],[],[]

def loss(x):
    z=np.exp(-np.abs(x)/2)
    return (1-z)**2/(1+z*z)

def certificate(s):
    return 2*(1+np.exp(-s))/(vmin*(1-np.exp(-s/2))**2)

def normed(E):
    p=np.exp(-E)
    return p/p.sum()

def fail0(N):
    return -np.expm1(np.log(alpha)/N)

def need(s,res):
    room=target**2/certificate(s)-loss(res)-miss
    return int(np.ceil(np.log(alpha)/np.log1p(-room))) if room>0 else None

def rate(n):
    return .5*(1-np.sinc(2*np.sqrt(n)))

for s in (1.,np.log(2),.5,2.):
    for res in (0.,.015,.025,.035,.05):
        for k in (0,1,5):
            hi=betadist.ppf(1-alpha,k+1,100000-k)
            if k==0:
                assert abs(fail0(100000)-hi)<1e-12
            resources.append(dict(s=s,resolution=res,alarms=k,n=100000,upper_probability=hi,
                    coefficient=certificate(s),assumed_miss=miss,
                    max_miss_at_target=target**2/certificate(s)-loss(res)-hi,
                    upper_distance=np.sqrt(certificate(s)*(hi+loss(res)+miss)),
                    need_if_zero=need(s,res) or 'impossible'))

def run(key,E,s,angle=0.):
    d,h=E.shape
    e=E.ravel()
    V=np.eye(e.size)
    if angle:
        for i in range(0,d-1,2):
            a,b=i*h,(i+1)*h+1
            V[np.ix_([a,b],[a,b])]=[[np.cos(angle),-np.sin(angle)],
                                     [np.sin(angle),np.cos(angle)]]
    T=np.kron(V,np.eye(2))
    energy=(e[:,None]+[0.,s]).ravel()
    probs=normed(energy)
    work=energy[:,None]-energy[None,:]
    A=V@np.diag(np.sqrt(normed(e)))@V.T
    tau=normed(s*np.arange(d))
    B=np.einsum('n,nanb->ab',np.sqrt(tau),A.reshape(d,h,d,h))
    state=np.kron(np.diag(tau),B@B/np.trace(B@B))
    trace_distance=np.linalg.norm(A@A-state,ord='nuc')/2
    root=T@np.diag(np.sqrt(probs))@T.T
    C=np.kron(np.kron(np.diag(np.sqrt(np.arange(1,d)),1),np.eye(h)),[[0,0],[1,0]])
    G=C+C.T
    eta,Q=np.linalg.eigh(G)
    weights=(Q.T@root@Q)**2
    exact=(weights*(1-np.sinc(eta[:,None]-eta[None,:]))).sum()
    assert trace_distance**2 <= certificate(s)*exact+1e-9
    # The first verification uses a matrix exponential. The rate integrations
    # use the explicit 2-by-2 rotations, in the unknown energy basis.
    left,right=np.where(C>0)
    strength=C[left,right]
    def pulse(t):
        U=np.eye(len(probs),dtype=complex)
        U[left,left]=U[right,right]=np.cos(t*strength)
        U[left,right]=U[right,left]=-1j*np.sin(t*strength)
        return U
    assert np.linalg.norm(pulse(-.72)-expm(.72j*G))<1e-10
    for order in (8,16,32,64):
        nodes,weights=roots_legendre(order)
        P=np.zeros_like(work)
        for t,r in zip(nodes*np.pi,weights/2):
            P+=r*np.abs(T.T@pulse(t)@T)**2*probs[None,:]
        alarm=P[abs(work)>limit].sum()
        val=(P*loss(work)).sum()
        blind=P[(abs(work)>1e-9)&(abs(work)<=limit)].sum()
        tests.append(dict(case=key,levels=d,s=s,quad=order,alarm=alarm,blind=blind,
             score=val,commutator_half=exact,error=abs(val-exact),trace_distance=trace_distance,
             score_bound=np.sqrt(certificate(s)*max(exact,0)),
             alarm_bound=np.sqrt(certificate(s)*(alarm+loss(limit+eps)+miss))))
    assert abs(val-exact)<1e-8
    assert abs(P.sum()-1)<1e-10
    if d==32 and not angle:
        simulate(key,E,s,alarm)
    return alarm

def simulate(key,E,s,alarm):
    d,h=E.shape
    for size in (5000,100000):
        ix=rng.choice(E.size,size,p=normed(E.ravel()))
        n,j=ix//h,ix%h
        atom=(rng.random(size)<1/(1+np.exp(s))).astype(int)
        t=rng.uniform(-np.pi,np.pi,size)
        moved=(rng.random(size)<np.sin(t*np.sqrt(n+atom))**2)&(n+atom<d)
        end=n+(2*atom-1)*moved
        signal=E[end,j]-E[n,j]+s*(n-end)
        seen=abs(signal+rng.uniform(-eps,eps,size))>limit
        se=np.sqrt(alarm*(1-alarm)/size)
        assert abs(seen.mean()-alarm)<5*se+.0001
        risk=''
        if key in ('common','step'):
            p=miss if key=='common' else alarm+miss
            risk=p*(1-p)/(size*(mid-miss)**2)
        trials.append(dict(case=key,n=size,ideal=alarm,flags=seen.sum(),estimate=seen.mean(),
             se=se,midpoint=mid if risk!='' else '',risk_bound=risk))

mid=.5*rate(1)*np.exp(-1)*(1+np.exp(-.8))/(1+np.exp(-1))/(1+np.exp(-.8)/np.expm1(1))
for d in (8,16,32):
    n=np.arange(d)[:,None]
    run('common',n,1.)
    p=run('step',n+.8*(n>0),1.)
    if d==32:
        assert abs(p-2*mid)<1e-10
    run('blind',n+.01*(n>0),1.)
    run('hidden',np.log(2)*n+np.log(9)*((n+np.arange(2))%2),np.log(2))
    run('rotated',n+np.log(3)*np.arange(2),1.,.19)
for m in (2,4,8,12,16,20):
    cost=np.exp(2*m)
    z=(1-np.exp(-m)+np.exp(-m-cost))/(1-np.exp(-1))
    pref=rate(m)*np.exp(-m)/(z*(1+np.exp(-1)))
    rare.append(dict(step=m,cost=cost,alarm=pref*(1+np.exp(-cost)),
                    mean=pref*cost*(1-np.exp(-cost)),score=pref*(1+np.exp(-cost))*loss(cost)))
k=1
prior=0
levels=set(range(1,129))
for _ in range(11):
    levels.add(k*k)
    prior,k=k,prior+2*k
for n in sorted(levels):
    menu=.5*(np.sin(np.pi*np.sqrt(n))**2+np.sin(np.pi*np.sqrt(2*n))**2)
    areas.append(dict(level=n,uniform=rate(n),gaussian=-np.expm1(-2*n)/2,
                 menu=menu,mixed=.2*rate(n)+.8*menu))
    assert rate(n)>=vmin
for suffix,tbl in [('data',tests),('trials',trials),('precision',resources),
                   ('rare',rare),('areas',areas)]:
    save(name+'-'+suffix,tbl)

fig,(ax,bx)=figure(name,'What can a quiet energy meter rule out?',(10.6,4.25))
N=np.geomspace(1e3,1e7,200)
for c,r in zip([blue,green,orange],[.015,.025,.05]):
    ax.semilogx(N,np.sqrt(certificate(1)*(fail0(N)+miss+loss(r))),color=c,
                label=f'Resolution {r:.3f}')
ax.axhline(.1,ls=':',color=gray)
ax.scatter([1e5],[np.sqrt(certificate(1)*(fail0(1e5)+miss+loss(.025)))],
           color=green,zorder=4)
ax.set_xlabel('Trials with no alarms')
ax.set_ylabel('Upper bound on state distance')
ax.legend(fontsize=9)
ax.set_ylim(0,.38)
x=[r['step'] for r in rare]
for y,col,label in [('alarm',blue,'Chance of an alarm'),('mean',orange,'Mean work in thermal units')]:
    bx.semilogy(x,[r[y] for r in rare],'.-',lw=2,markersize=9,color=col,label=label)
bx.set_ylabel('Value on a logarithmic scale')
bx.set_xlabel('Location of a growing energy jump')
bx.legend(fontsize=9,loc='upper left')
bx.set_ylim(1e-10,1e10)
finish(fig,name)
