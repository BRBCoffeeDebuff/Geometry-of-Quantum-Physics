"""A route reader, an optical bypass and randomly chosen difference ports."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.optimize import minimize_scalar

rng=np.random.default_rng(73015)
name='darkreference'
eps=1e-8
sq=lambda x:np.vdot(x,x).real
root=lambda x:np.sqrt(np.maximum(x,0))
def random(shape):
    return rng.normal(size=shape)+1j*rng.normal(size=shape)
def unit(n):
    return np.linalg.qr(random((n,n)))[0]
def weights(k,lam):
    assert lam>max(k*k)
    return (1+k*k)*lam/(lam-k*k)
def circuit(V,k,U=None):
    # axes path, unresolved optical mode, outside state in reader basis
    n=len(k)
    p=np.array([sq(v) for v in V])
    d=[]
    for i,c in enumerate(k):
        w=V[0] if U is None else U[i]@V[0]
        pair=np.stack((w,V[i+1]))
        mix=np.array([[1.,c],[-c,1.]])/root(1+c*c)
        bright,dark=np.tensordot(mix,pair,axes=(1,0))
        assert abs(sq(bright)+sq(dark)-p[0]-p[i+1])<eps
        d.append(sq(dark))
    # Group outside outcomes into n guesses
    success=sum(sq(V[i+1,:,i::n]) for i in range(n))
    return p,np.array(d),success

def matrix(k,lam,U,b):
    n,d=len(k),len(U[0])
    I=np.eye((n+1)*d).reshape(n+1,d,-1)
    H=lam*I[0].T@I[0]+0j
    for i,t in enumerate(k):
        f=(I[i+1]-t*U[i]@I[0])/root(1+t*t)
        H+=b[i]*f.conj().T@f
    return [H-x.T@x for x in I[1:]]
def sharp(k,lam,t):
    # Columns correspond to orthogonal reader outcomes
    z=k[:,None]*root(t)[None,:]
    z+=np.diag((lam/k-k)*root(t))
    V=np.vstack([root(t),z])[:,None,:]
    return V/np.linalg.norm(V)
def audit(k,lam,kind):
    n=len(k)
    b=weights(k,lam)
    U=[unit(3) for _ in k]
    H=matrix(k,lam,U,b)
    edges=[np.linalg.eigvalsh(x)[0] for x in H]
    weak=[]
    for j in range(n):
        damaged=b.copy()
        damaged[j]*=.999
        weak.append(np.linalg.eigvalsh(matrix(k,lam,U,damaged)[j])[0])
    assert max(abs(np.array(edges)))<eps and max(weak)<0
    V=sharp(k,lam,rng.dirichlet(np.ones(n)))
    p,d,h=circuit(V,k)
    err=abs(h-lam*p[0]-b@d)
    assert err<eps
    for j in range(12):
        V=random((n+1,3,2*n))
        V*=root(rng.uniform(.5,1)/sq(V))
        p,d,h=circuit(V,k,U)
        limit=lam*p[0]+b@d
        # Direct projection of each externally resolved column on the witness.
        gap=0.
        for l in range(2*n):
            x=V[:,:,l].ravel()
            gap+=np.vdot(x,H[l%n]@x).real
        assert h<=limit+eps and abs(gap-limit+h)<eps
        tests.append(dict(case=kind,n=n,lam=lam,loss=1-p.sum(),hit=h,bound=limit,
                     slack=gap,edge=min(edges),weakened=max(weak),sharp_error=err))

def matched(q,a,r):
    # Optimize directly over coupler ratios at fixed price by stationary roots.
    p=q*(1-r)
    m=root(p*a*r)
    def choice(lam):
        x=p+lam*r
        k=2*lam*m/(x+root(x*x-4*lam*m*m))
        return k
    def bound(lam):
        k=choice(lam)
        return lam*r+np.sum(lam*(p+r*k*k-2*m*k)/(lam-k*k))
    lam=minimize_scalar(bound,bounds=(1e-7,1./r),method='bounded',
                        options={'xatol':1e-14}).x
    # Independent 73N maximizer via one scalar root. All a strictly interior.
    from scipy.optimize import brentq
    def t(z):
        u,v=p*a,p*(1-a)
        return .5*(1+(u-v-z)/np.hypot(u-v-z,2*root(u*v)))
    price=brentq(lambda z:t(z).sum()-1.,0,1,xtol=1e-15)
    f=t(price)
    A=np.stack([root(x)*root(f)+root((1-x)/(1-y))*(v-root(y*f))
                for x,y,v in zip(a,f,np.eye(len(a)))])
    V=np.vstack([root(r*f),root(p)[:,None]*A])[:,None,:]
    k=choice(lam)
    pp,d,h=circuit(V,k)
    ceiling=lam*r+weights(k,lam)@d
    assert max(abs(ceiling-h),abs(bound(lam)-h),max(abs(pp[1:]-p)))<eps
    if len(a)==2:
        lower=max(0.,root(np.prod(q*a))-root(np.prod(q*(1-a))))
        assert abs(h/(1-r)-.5*(1+root(1-4*lower**2)))<eps
    vec=lambda x:' '.join(format(z,'.12g') for z in x)
    fits.append(dict(r=r,q=vec(q),a=vec(a),k=vec(k),lam=lam,price=price/r,
                    dark=vec(d),hit=h,bound=ceiling,conditional=h/(1-r),gap=ceiling-h))

q=np.array([.70,.30])
k=root(q)
lam=.85
b=weights(k,lam)
data,tests,fits,trials,power,controls=[],[],[],[],[],[]
audit(k,lam,'primary')
for n in (2,3,5,8):
    for _ in range(8):
        kk=rng.uniform(.1,1.2,n)
        audit(kk,max(kk**2)+rng.uniform(.08,.5),'random')
matched(q,np.array([.98,.98]),.5)
matched(np.array([.60,.30,.10]),np.array([.95,.70,.40]),.5)
for n in (2,3,5,8):
    for _ in range(12):
        a=rng.uniform(.09,.97,n)
        if sum(a)<1.05:
            a[:2]=[.83,.74]
        matched(rng.dirichlet(np.ones(n)),a,rng.uniform(.18,.8))

def wave(z,phase=0.):
    # Common reference tag e0. Two mutually orthogonal record directions.
    V=np.zeros((3,1,4),complex)
    V[0,0,0]=np.exp(1j*phase)*root(.5)
    for i,p in enumerate(q):
        V[i+1,0,0]=root(p*z/2)
        V[i+1,0,i+2]=root(p*(1-z)/2)
    return V
def summarize(V,label,angle=0.,z=1.,leak=False):
    p,d,h=circuit(V,k)
    if leak:
        # Deliberately read a different device on the direct setting.
        G,_,h=circuit(wave(0.),k)
        assert max(abs(G-p))<eps
    bound=lam*p[0]+b@d
    if not leak:
        assert h<=bound+eps
    return dict(case=label,z='' if leak or label=='sharp' else z,phase=angle,r=p[0],d1=d[0],d2=d[1],
                hit=h,ceiling=bound,score=h-bound)
for z in np.linspace(0,1,101):
    for phase in (0.,np.pi/8,np.pi/2,np.pi):
        data.append(summarize(wave(z,phase),'rotation',phase,z))
# In a single encounter with the sign register, fresh or reused for a later
# launch, the dark-port margins do not see the later unitary on the register.
signed=wave(0.)
H=np.array([[1.,1.],[1.,-1.]])/root(2.)
basis=np.kron(H,H)
Z=signed[:,0,:]@basis
for label in ('fresh_signs','reused_signs'):
    tagged=np.einsum('ia,ab->ib',Z,basis.T)[:,None,:]
    control=summarize(tagged,label,z=0.)
    if label=='reused_signs':
        # Sum over all second paths after their controlled sign. The
        # first link is kept in a delay, second path and register discarded.
        extra=np.vstack([np.ones(4),2*basis[2],2*basis[3]])
        p2=np.r_[.5,q/2]
        A=(Z[:,None,:]*extra[None,:,:]*root(p2)[None,:,None]).reshape(3,1,-1)
        _,test,_=circuit(A,k)
        assert max(abs(test-[control['d1'],control['d2']]))<eps
    controls.append(control)
controls+=[summarize(wave(1.),'aligned'),summarize(wave(1.,np.pi),'inverted',np.pi),
           summarize(sharp(k,lam,np.array([.6,.4])),'sharp'),
           summarize(wave(1.),'choice_leak',leak=True)]

pg=.25
pc=(1-pg)*b/b.sum()
outcomes=np.array([1/pg,-lam/pg,-b[0]/pc[0],-b[1]/pc[1],0.])
w=.018
allow=.005
logf=np.log1p(w*(outcomes-allow))
def rates(d):
    p=np.array([pg*d['hit'],pg*d['r'],pc[0]*d['d1'],pc[1]*d['d2']])
    assert p.sum()<=1+eps
    return np.r_[p,1-p.sum()]
def simulate(n,case,source):
    # Cycle the supplied source list, independently choose the setting.
    group=np.arange(n)%len(source)
    prob=np.array([rates(s) for s in source])[group]
    choice=rng.choice(3,n,p=np.r_[pg,pc])
    toss=rng.random(n)
    ht,rr,x,y=np.array([[s[key] for s in source] for key in ('hit','r','d1','d2')])[:,group]
    index=np.select([(choice==0)&(toss<ht),(choice==0)&(toss<ht+rr),
                      (choice==1)&(toss<x),(choice==2)&(toss<y)],[0,1,2,3],default=4)
    count=np.bincount(index,minlength=5)
    assert np.all(abs(count-prob.sum(0))<=5*root((prob*(1-prob)).sum(0))+.0001*n+1e-9)
    L=np.cumsum(logf[index])
    passage=np.flatnonzero(L>=np.log(1000))
    trials.append(dict(case=case,n=n,hit=count[0],bypass=count[1],dark1=count[2],dark2=count[3],
                      other=count[4],score=outcomes@count/n,expected=prob.mean(0)@outcomes,
                      log_e=L[-1],max_log=max(L),reject=int(len(passage)>0),
                      first=int(passage[0]+1) if len(passage) else 0))
for n in (5000,200000):
    for c in controls:
        simulate(n,c['case'],[c])
    simulate(n,'drift',[controls[i] for i in [0,2,3,4,2,4,4]])
p=rates(controls[-1])
mu=p@logf
var=p@(logf-mu)**2
for n in (500,1000,2000,5000,10000,20000,50000,100000,200000):
    gap=n*mu-np.log(1000.)
    power.append(dict(n=n,log_mean=n*mu,log_sd=root(n*var),threshold=np.log(1000),
                     lower=gap*gap/(n*var+gap*gap) if gap>0 else 0.))
for key,rows in zip(('data','checks','matched','controls','trials','power'),
                   (data,tests,fits,controls,trials,power)):
    save(name+'-'+key,rows)
fig,(ax,bx)=figure(name,'A single launch can test a record kept outside the paths',(10.4,4.1))
for k0,color in [('hit',orange),('ceiling',blue)]:
    r=[j for j in data if j['phase']==0]
    ax.plot([j['z'] for j in r],[j[k0] if k0=='hit' else min(.5,j[k0]) for j in r],
            color=color,lw=2.3,label='Correct and active' if k0=='hit' else 'Bound capped at active rate')
ax.set(xlim=(.80,1.005),ylim=(.338,.515),xlabel='Weight of the common tag',ylabel='Probability per launch')
ax.legend(loc='center left',fontsize=9)
for i,(case,t) in enumerate(zip(['aligned','sharp','drift','choice_leak'],['Aligned','Equality','Drift','Early leak'])):
    row=next(r for r in trials if r['n']==200000 and r['case']==case)
    bx.bar(t,row['score'],color=orange if row['reject'] else green,width=.56)
    y=row['score']
    bx.text(i,y+(.045 if y>0 else -.052),f'{y:+.3f}',va='bottom' if y>0 else 'top',ha='center',fontsize=9)
bx.axhline(allow,lw=1,color=gray,linestyle='--',label='Allowed mean')
bx.legend(loc='lower left',fontsize=9)
bx.set(ylabel='Average score',ylim=(-2.2,.35))
finish(fig,name)
