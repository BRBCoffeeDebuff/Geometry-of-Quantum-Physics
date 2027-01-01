"""Signed updates with a silent branch and a two-control forward experiment."""
from common import np,save,figure,finish,blue,orange,green,gray
from itertools import product
from scipy.linalg import block_diag,expm
from scipy.optimize import linprog
name='signedpath'
rng=np.random.default_rng(74001)
eps=1e-9
def wedge(x,y):
    q=np.outer(x,y.conj())
    return q-q.conj().T
sigma,tau=np.array(list(product([1.,-1.],repeat=2))).T
f=np.ones(4)/2
a,b,c=f*sigma,f*tau,f*sigma*tau
z=np.zeros(4)
rot=(wedge(a,f)+wedge(c,b))/2
def apparatus(t,g,k):
    H=block_diag(rot,rot)+t*np.kron(np.array([[0.,-1],[1.,0]]),np.eye(4))
    other=(wedge(c,f)+k*wedge(b,a))/2
    K=block_diag(other,other)+g*(wedge(np.r_[b,z],np.r_[z,f])+wedge(np.r_[c,z],np.r_[z,a]))
    return np.r_[f,z],H,K,np.tile(sigma,2),np.tile(tau,2)
def masks(spectrum,k=1.):
    # Three real transfer amplitudes, loose and tight label ceilings.
    d=(1+k**2)/(2*k)
    factors=np.vstack((k+spectrum,k-spectrum,np.sqrt(np.maximum(0,2*(1-spectrum**2)))))/np.sqrt(2*(1+k**2))
    assert max(abs(np.sum(factors**2,axis=0)-1))<eps
    return np.array([d,-d,0]),factors
def experiment(model,h,s,sim=0):
    p,H,K,A,B=model
    U=expm(s*K)
    labels,filters=masks(A)
    chances=abs((U@(filters*p).T).T)**2
    assert abs(chances.sum()-1)<eps
    cost=labels[:,None]*B
    forward=np.sum(cost*chances)
    ideal=np.vdot(U@p,B*(U@(A*p))).real
    onexit=abs(U@p)**2@(A*B)
    assert abs(forward-ideal)<eps
    stim=np.array([1,-1])
    loads=np.array([abs(U@expm(i*h*H)@p)**2/2 for i in stim])
    rates=stim[:,None]*B/np.sin(h)
    direct=np.sum(rates*loads)
    err=2*H@p-A*p
    used=np.vdot(U@p,B*(U@err)).real
    if sim:
        trial=rng.choice(rates.ravel(),size=sim,p=loads.ravel())-rng.choice(cost.ravel(),size=sim,p=chances.ravel())
        se=np.sqrt((np.sum(rates**2*loads)-direct**2+np.sum(cost**2*chances)-forward**2)/sim)
        assert abs(trial.mean()-(direct-forward))<5*se+.0001
        return trial.mean(),se
    return dict(h=h,s=s,control=direct,reference=forward,contrast=direct-forward,
                wrong_exit=onexit,tangent=used)
def relaxation(x,steps):
    # Diagonal instruments. One Gram matrix per label, relaxed by testing
    # two-coordinate directions. Unknown entries include coherent cross terms.
    a=np.array([-1.,x,1.])
    levels=np.array([-1.,-.5,0.,.5,1.])
    cols=[(j,u,v) for j,d in enumerate(levels) for u in range(3) for v in range(u,3)
          if all(i==1 or d==a[i] for i in [u,v])]
    eye=np.eye(len(cols))
    def elem(j,u,v):
        key=(j,min(u,v),max(u,v))
        return eye[cols.index(key)] if key in cols else np.zeros(len(cols))
    eq,rhs,ineq=[],[],[]
    for u in range(3):
        eq.append(sum(elem(j,u,u) for j in range(len(levels))))
        rhs.append(1.)
        for v in range(u,3):
            eq.append(sum(d*elem(j,u,v) for j,d in enumerate(levels)))
            rhs.append(.5*(a[u]+a[v]))
    for j,u,v in cols:
        if u==v:
            ineq.append(-elem(j,u,v))
            continue
        for p,q in [(u,v),(v,u)]:
            for r in np.linspace(-1,1,2*steps+1):
                ineq.append(-elem(j,p,p)-2*r*elem(j,p,q)-r*r*elem(j,q,q))
    obj=sum(d**2*elem(j,1,1) for j,d in enumerate(levels))
    lp=linprog(obj,A_eq=eq,b_eq=rhs,A_ub=ineq,b_ub=np.zeros(len(ineq)),bounds=(None,None),method='highs')
    assert lp.success
    return lp.fun
def random_complex(n,m):
    return rng.normal(size=(n,m))+1j*rng.normal(size=(n,m))
def orth(n,m):
    return np.linalg.qr(random_complex(n,m))[0]
checks,search,data,grid,refine,trials,power=[],[],[],[],[],[],[]
for j in range(70):
    # An entangled input with an inaccessible three-dimensional spectator.
    n=int(rng.integers(3,8))
    v=np.r_[-1,rng.uniform(-1,1,n-2),1]
    q=orth(n,n)
    A=(q*v)@q.conj().T
    ext=lambda x:np.kron(x,np.eye(3))
    m=3*n
    y=random_complex(m,1)[:,0]
    y/=np.linalg.norm(y)
    rho=np.outer(y,y.conj())
    # Common isometry with an additional discarded output qubit.
    U=orth(2*m,m)
    P=orth(m,m)
    sign=rng.choice([-1.,1.],m)
    read=np.kron((P*sign)@P.conj().T,np.eye(2))
    dual=U.conj().T@read@U
    jordan=(ext(A)@rho+rho@ext(A))/2
    target=np.trace(dual@jordan).real
    proj=0
    for i in range(n):
        x=ext(q[:,i:i+1]@q[:,i:i+1].conj().T)@y
        proj+=v[i]*np.vdot(x,dual@x).real
    for k in [1.,.5]:
        w,mask=masks(v,k)
        post=np.array([ext((q*z)@q.conj().T)@y for z in mask])
        estimate=sum(w[i]*np.vdot(x,dual@x).real for i,x in enumerate(post))
        exact=sum(w[i]*np.outer(x,x.conj()) for i,x in enumerate(post))
        lab2=w**2@np.sum(abs(post)**2,axis=1)
        # Three coherent arms, equal mixing of first two.
        p=ext(A)@y
        root=ext((q*np.sqrt(1-v*v))@q.conj().T)@y
        arms=np.array([k*y,p,root])/np.sqrt(1+k*k)
        mix=np.array([[1,1,0],[1,-1,0],[0,0,np.sqrt(2)]])/np.sqrt(2)
        out=mix@arms
        dist=np.linalg.norm(out-post)
        m2=np.vdot(p,p).real
        assert dist<eps and abs(estimate-target)<eps and np.linalg.norm(exact-jordan)<eps
        assert abs(lab2-(1+k*k)*(1+m2/k**2)/4)<eps
        checks.append(dict(case=j,k=k,dimension=n,target=target,mean=estimate,
                           label2=lab2,coherent_error=dist,projective=proj,projective_error=abs(target-proj)))
assert max(v['projective_error'] for v in checks)>.05
for x in np.linspace(-1,1,33):
    bound=(1+x*x)/2
    coarse=relaxation(x,4)
    fine=relaxation(x,32)
    assert coarse<=bound+eps and abs(fine-bound)<eps
    w,mask=masks(np.array([x]),.5)
    search.append(dict(x=x,lower=bound,coarse=coarse,fine=fine,relaxed_cap=w[0],relaxed=w**2@(mask[:,0]**2)))
cases=dict(reference=apparatus(0,0,1),unused=apparatus(.4,0,1),
           active=apparatus(.4,.75,1),rerouted=apparatus(0,0,0))
h=np.pi/4
s=np.pi/3
for key,m in cases.items():
    v=experiment(m,h,s)
    data.append(dict(model=key,**v))
    if key=='rerouted':
        assert abs(v['wrong_exit']-v['reference'])>.3
    if key!='active':
        assert abs(v['contrast'])<eps
    for t in np.linspace(0,2,151):
        grid.append(dict(model=key,**experiment(m,h,t)))
    for small in [.2,.05,.01,.002,.0004]:
        r=experiment(m,small,s)
        refine.append(dict(model=key,**r))
        if small==.0004:
            assert abs(r['contrast']-r['tangent'])<1e-6
def cutoff(n):
    return .006+2*(1+1/np.sin(h))*np.sqrt(np.log(1000)/(2*n))
for n in (512,2048,8192,16384,65536):
    power.append(dict(pairs=n,cutoff=cutoff(n),min_for_power_999=2*cutoff(n),
                      sufficient=int(data[2]['contrast']>2*cutoff(n))))
    if n in [512,16384]:
        for j,(key,m) in enumerate(cases.items()):
            val,se=experiment(m,h,s,n)
            trials.append(dict(model=key,pairs=n,expected=data[j]['contrast'],observed=val,
                               se=se,cutoff=cutoff(n),reject=int(val>cutoff(n))))
for tag,rows in zip(('data','noise','random','angles','refine','trials','power'),
                    (data,search,checks,grid,refine,trials,power)):
    save(name+'-'+tag,rows)
fig,(ax,bx)=figure(name,'A forward test of whether a stored change reaches the meter',(10.7,4.13))
for key,txt,color,style in [('active','Store used',orange,'-'),('unused','Store ignored',blue,'-'),('rerouted','Paths mixed, no store',green,'--')]:
    rows=[v for v in grid if v['model']==key]
    ax.plot([v['s'] for v in rows],[v['contrast'] for v in rows],style,color=color,lw=2,label=txt)
ax.axvline(s,color=gray,ls=':',lw=1)
ax.set(xlabel='Second rotation parameter s',ylabel='True tilt minus forward reference',title='Same first-stage echo for both stores')
ax.legend(fontsize=9)
xx=[v['x'] for v in search]
bx.plot(xx,[v['lower'] for v in search],color=blue,lw=2,label='Optimal at cap 1')
bx.scatter(xx[::3],[v['fine'] for v in search[::3]],color=orange,s=18,label='Linear program bound',zorder=3)
bx.plot(xx,[v['relaxed'] for v in search],ls='--',color=green,lw=2,label='Example at cap 1.25')
bx.set(xlabel='First imbalance eigenvalue',ylabel='Mean squared reference label',title='Noise cost of the first measurement')
bx.legend(fontsize=8.7)
finish(fig,name)
