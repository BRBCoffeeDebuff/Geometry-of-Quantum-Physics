"""Unknown bath, one recorded bit and held-out runs of reverse probes."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import expm
from scipy.stats import beta
name='unknownreceiver'
rng=np.random.default_rng(73001)
s=np.log(4.)
r,q=.25,.5
g=1/(1+r)
eps,bias=.005,2e-5
alpha=.001
rows,counts,trial,limits,precision=[],[],[],[],[]
def bound(f):
    return np.sqrt(2*(f/g+r*np.expm1(.025/2)**2))/(1-q)
def rootdiag(x):
    return np.diag(np.sqrt(x))
def investigate(key,d,mode='swap',gap=s,h=1,twist=0):
    n=np.arange(d)
    N=h*d
    L=np.arange(N-h)
    angle=np.full(N-h,np.pi/2)
    if mode=='jc':
        angle*=np.repeat(np.sqrt(n[1:]),h)
    if mode=='idle':
        angle*=0
    # First index ground, second excited. Bath indices run inside.
    G=np.zeros((2*N,2*N))
    G[L+h,L+N]=G[L+N,L+h]=angle
    U=expm(-1j*G)
    assert np.linalg.norm(U.conj().T@U-np.eye(2*N))<1e-10
    B=U[:N,N:]
    B0=np.zeros_like(B)
    B0[L+h,L]=-1j*np.sin(angle)
    assert np.linalg.norm(B-B0)<1e-12
    E=(n[:,None]*gap+np.arange(h)*np.log(3)).ravel()
    V=np.eye(N)
    if twist:
        a,b=0,h+1
        V[np.ix_([a,b],[a,b])]=[[np.cos(twist),-np.sin(twist)],
                                [np.sin(twist),np.cos(twist)]]
    p=np.exp(-E)
    p/=p.sum()
    A=V@rootdiag(p)@V.T
    Hbasis=V.T@B@V
    flow=abs(Hbasis)**2
    F=flow*p[None,:]
    R=flow*p[:,None]
    x=E[:,None]-E[None,:]-s
    outside=abs(x)>.02
    assert np.all(abs(abs(x)-.02)>eps)
    failure=max(0,1-F.sum())
    alarm=g*(r*F[outside].sum()+R[outside].sum())
    flags=alarm+r*g*failure
    residual=np.linalg.norm(A@B-q*B@A)**2+r*failure
    energy=(flow*(np.sqrt(p[:,None])-q*np.sqrt(p[None,:]))**2).sum()+r*failure
    assert abs(energy-residual)<1e-10
    assert residual<=flags/g+r*np.expm1(.025/2)**2+1e-10
    # A nilpotent successful transition has an explicit one-sided shift embedding.
    # D is calculated from the cosine blocks, including the vacuum.
    D=np.diag(np.r_[np.ones(h),abs(np.cos(angle))])
    assert np.linalg.norm(D@D+B@B.conj().T-np.eye(N))<1e-10
    W=np.eye(N)
    blocks=[]
    rho=A@A
    surv=[1.]
    for i in range(d):
        blocks.append(D@W)
        W=W@B.conj().T
        rho=B.conj().T@rho@B
        surv.append(max(0,np.trace(rho).real))
    J=np.vstack(blocks)
    assert np.linalg.norm(J.conj().T@J-np.eye(N))<1e-10
    sqrtstate=J@A@J.conj().T
    # The tail beyond d is zero on the measured state.
    ds=sqrtstate[:,N:]
    shifted=np.zeros_like(sqrtstate)
    shifted[:,:-N]=ds
    sub=np.zeros_like(sqrtstate)
    sub[N:,:]=sqrtstate[:-N,:]
    spill=r*np.linalg.norm(sqrtstate[-N:,:])**2
    assert abs(np.linalg.norm(shifted-q*sub)**2+spill-residual)<1e-9
    # Project onto thermal square roots. Normalize including the exact geometric tail.
    a=np.sqrt(1-r)*q**n
    Y=sum(a[j]*T@A@T.conj().T for j,T in enumerate(blocks))
    norm=np.linalg.norm(Y)**2
    eta=Y@Y.conj().T/norm
    target=np.kron(np.diag(a*a),eta)
    dist=(np.abs(np.linalg.eigvalsh(sqrtstate@sqrtstate-target)).sum()+r**d)/2
    assert dist**2<=1-norm+1e-9<=2*residual/(1-q)**2+2e-9
    masses=-np.diff(surv)
    tv=(abs(masses-a*a).sum()+r**d)/2
    assert tv<=dist+1e-9
    for i in range(d):
        counts.append(dict(case=key,d=d,k=i,at_least=surv[i],exactly=masses[i],
                           ideal_at_least=r**i,ideal_mass=a[i]**2))
    for m in [2,4,8,12,20]:
        censor=surv[min(m,d)]
        coarse=(abs(masses[:m]-a[:m]**2).sum()+max(0,r**d-r**m)+abs(censor-r**m))/2
        assert coarse<=tv+1e-10
        limits.append(dict(case=key,d=d,cap=m,unfinished=censor,ideal=r**m,
               capped_tv=coarse,expected_probes=sum(surv[:m])))
    rows.append(dict(case=key,d=d,multiplicity=h,twist=twist,forward_failure=failure,
                     energy_alarm_on_exchanges=alarm,flag=flags,reverse=R.sum(),
                     outside_last_row=spill,root_residual=residual,distance=dist,projection_squared=1-norm,
                     distance_bound=bound(flags),count_tv=tv,tail8=surv[min(8,d)]))
    return flags,F,R,x,masses

def simulate(key,info,mid):
    flags,F,R,x,masses=info
    p=np.r_[g*r*F.ravel(),g*R.ravel(),g*r*max(0,1-F.sum()),g*max(0,1-R.sum())]
    values=np.r_[x.ravel(),-x.ravel(),0.,0.]
    for N in (5000,100000):
        draws=rng.choice(len(p),N,p=p/p.sum())
        obs=(abs(values[draws]+rng.uniform(-eps,eps,N))>.02)|(draws==len(p)-2)
        se=np.sqrt(flags*(1-flags)/N)
        assert abs(obs.mean()-flags)<5*se+.0001
        upper=beta.ppf(1-alpha,obs.sum()+1,N-obs.sum())
        rate=flags+bias
        risk=rate*(1-rate)/N/(abs(flags-mid)-bias)**2
        draws=rng.choice(len(masses),N,p=np.maximum(masses,0)/np.maximum(masses,0).sum())
        z=masses[8:].sum()
        assert abs((draws>=8).mean()-z)<5*np.sqrt(z*(1-z)/N)+.0001
        trial.append(dict(case=key,N=N,flags=obs.sum(),rate=obs.mean(),predicted=flags,se=se,
                 midpoint=mid,risk=risk,need_n=int(np.floor(N*risk/.001))+1,upper_flag=upper,distance_limit=bound(upper+bias),
                 unfinished8=np.count_nonzero(draws>=8),finished_zero=np.count_nonzero(draws==0)))
for d in (4,8,12,20):
    S=investigate('full',d)
    J=investigate('square_root',d,'jc')
    if d==12:
        mid=(S[0]+J[0])/2
        simulate('full',S,mid)
        simulate('square_root',J,mid)
for key,opts in [('quiet_idle',dict(mode='idle')),('multiple',dict(h=2)),
               ('rotated',dict(h=2,twist=.17)),('below',dict(gap=s+.01)),
               ('wrong',dict(gap=s+.35))]:
    investigate(key,12,**opts)
room=g*((1-q)**2*.1**2/2-r*np.expm1(.025/2)**2)-bias
for N in (5000,100000):
    high=-np.expm1(np.log(alpha)/N)
    precision.append(dict(n=N,zero_limit=high,allowance=bias,state_bound=bound(high+bias),
                           zero_n_required=int(np.ceil(np.log(alpha)/np.log1p(-room)))))
for suffix,tbl in [('data',rows),('counts',counts),('caps',limits),('trials',trial),
                   ('precision',precision)]:
    save(name+'-'+suffix,tbl)
fig,(ax,bx)=figure(name,'Conserving energy does not specify how well an atom transfers it',(10.3,4.1))
for label,c,key in [('Complete exchange',blue,'full'),('Square-root coupling',orange,'square_root')]:
    d=[u for u in rows if u['case']==key]
    ax.semilogy([u['d'] for u in d],[u['flag'] for u in d],'o-',color=c,label=label)
    f=[u for u in counts if u['case']==key and u['d']==12 and u['k']<5]
    bx.bar(np.arange(5)+(-.18 if key=='full' else .18),[u['exactly'] for u in f],
           width=.36,color=c)
ax.set_xticks([4,8,12,20])
ax.set_ylabel('Chance of a flag')
ax.set_xlabel('Number of receiver levels')
ax.legend(fontsize=9)
bx.set_xticks(range(5))
bx.text(4.16,2e-5,'zero',ha='center',color=orange,fontsize=9)
bx.set_yscale('log')
bx.set_ylim(1e-5,1.2)
bx.set_ylabel('Probability on a logarithmic scale')
bx.set_xlabel('Extractions before first failure')
bx.set_title('Reuse the same 12-level receiver',fontsize=11)
finish(fig,name)
