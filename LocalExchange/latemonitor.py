"""92C. Open or divert the final input without replacing the early memory."""
from common import np,save,figure,finish,blue,green,orange,gray
name='latemonitor'
rng=np.random.default_rng(92003)


def bound(M,C,F,eta):
    M=np.asarray(M)
    n=np.minimum(M,C/eta)
    safe=np.maximum(1e-25,M-n)
    low=F*M<(M-n)**2
    high=(np.sqrt(F)+np.sqrt(n*np.maximum(0,1-F/safe)))**2
    return np.where(low,high,M)


def trial(dim,rank,k):
    # The last mode has vacuum and several occupied directions.
    # Memory has two independent dimensions and is never reset.
    B=rng.normal(size=(dim*2,rank))+1j*rng.normal(size=(dim*2,rank))
    M=rng.uniform(.3,1.)
    occ=rng.choice([0.,.005,.1,.35,.8,1.])
    B[:2]*=np.sqrt(M*(1-occ))/np.linalg.norm(B[:2])
    B[2:]*=np.sqrt(M*occ)/np.linalg.norm(B[2:])
    rho=B@B.conj().T
    z=np.r_[0,rng.uniform(.65,1,dim-1)]
    C=np.trace(rho@np.kron(np.diag(z),np.eye(2))).real
    no=sum((1-z[i])*rho[2*i:2*i+2,2*i:2*i+2] for i in range(dim))
    repl=np.zeros_like(rho)
    repl[:2,:2]=no
    d=len(B)
    T=np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))[0]
    effect=T@np.diag(rng.random(d))@T.conj().T
    P=np.trace(effect@rho).real
    F=np.trace(effect@repl).real
    limit=float(bound(M,C,F,.65))
    assert P<=limit+1.e-8
    return dict(dim=dim,rank=rank,trial=k,mass=M,occupied=occ,click=C,quiet_success=F,
                open_success=P,ceiling=limit)


save(name+'-data',[trial(n,r,k) for n,r in [(2,1),(3,2),(6,5),(11,1)] for k in range(80)])


def extremal(M,C,F,eta):
    # Basis vacuum|0>, occupied|1>, vacuum|1>. The last vector is
    # present after a photon is diverted and the monitor misses it.
    n=min(M,C/eta)
    s=M-n
    c=min(1.,F/s) if s>1e-12 else 1.
    g=(F-s*c)/(n-C) if n-C>1e-12 else 0.
    assert -1e-8<=g<=1+1e-8
    h=np.sqrt([s,n,0.])
    if M<1e-15:
        E=np.zeros((3,3))
    elif c<s/M:
        a=np.sqrt([c,1-c,0])
        E=np.outer(a,a)
    else:
        a=h/np.sqrt(M)
        perp=np.array([-a[1],a[0],0])
        E=np.outer(a,a)+((M*c-s)/n if n>1e-12 else 0.)*np.outer(perp,perp)
    E[2,2]=g
    ev=np.linalg.eigvalsh(E)
    assert ev.min()>=-1e-8 and ev.max()<=1+1e-8
    P=h@E@h
    F2=np.trace(E@np.diag([s,0.,n-C]))
    opt=float(bound(M,C,F,eta))
    assert max(abs(P-opt),abs(F-F2))<1e-8
    return dict(M=M,C=C,F=F,eta=eta,expected=opt,achieved=P,readback=F2)


rows=[extremal(M,M*z,(1-z)*M*rate,eta)
      for M in [0.,.75,1.] for z in [0.,.008,.1,.4,.8,1.]
      for rate in [0.,.25,.5,.99,1.] for eta in [.2,.8,1.]]
save(name+'-attain',rows)

# Compare with a packet that is physically absent or present.
curve=[]
for n in np.linspace(0,1,201):
    psi=np.array([np.sqrt(1-n),np.sqrt(n)])
    U=np.array([[1,1],[1,-1]])/np.sqrt(2)
    p=abs(U@psi)**2
    mixture=abs(U)**2@abs(psi)**2
    assert abs(p[0]-(.5+np.sqrt(n*(1-n))))<1e-8
    curve.append(dict(occupied=n,coherent=p[0],no_phase=mixture[0],packet=.5+n/2,
                      ceiling=float(bound(1,n,(1-n)/2,1))))
save(name+'-curve',curve)


def experiment(case,loss):
    # Correct answers among D in the open and no-click diverted groups.
    M=.75; eta=.8; n=.01
    N=200000; repeats=15000
    honest=.5+np.sqrt(n*(1-n))
    p=honest if case=='clean' else .1+.9*honest
    blank=.5 if case!='both' else .55
    open_prob=np.array([M*p,M*(1-p),1-M])
    monitor=np.array([M*n*eta,M*(1-n*eta)*blank,M*(1-n*eta)*(1-blank),1-M])
    obs=rng.multinomial(N,np.r_[open_prob*(1-loss),loss],size=repeats)/N
    mon=rng.multinomial(N,np.r_[monitor*(1-loss),loss],size=repeats)/N
    rad=np.sqrt(np.log(800)/(2*N))+.001
    upper=bound(np.minimum(1,1-obs[:,2]+rad),mon[:,0]+mon[:,-1]+rad,
                mon[:,1]+mon[:,-1]+rad,eta)
    lower=obs[:,0]-rad
    good=lower>upper
    return dict(case=case,missing=loss,N=N,mean_open_lower=lower.mean(),
                mean_limit=upper.mean(),power=good.mean(),mc_se=good.std()/np.sqrt(repeats))


power=[experiment(case,loss) for case in ['clean','open_only','both']
       for loss in [0,.00025,.0005,.001,.002,.005,.01]]
save(name+'-power',power)
fig,(ax,bx)=figure(name,'A shutter tests what the last input can add',(10.7,4.1))
small=curve[:81]
for key,c,label in [('coherent',blue,'Coherent wave'),('packet',orange,'Absent or present'),
                    ('no_phase',gray,'Phase erased')]:
    ax.plot([100*t['occupied'] for t in small],[t[key] for t in small],color=c,label=label)
ax.set(title='One excitation, with a retained reference',xlabel='Occupation of the last path (%)',
       ylabel='Probability of the correct sign')
ax.legend(fontsize=8)
for case,c,label in [('open_only',orange,'Extra sign wire on open trials'),
                     ('both',blue,'Same wire in both arms')]:
    t=[r for r in power if r['case']==case]
    bx.plot([100*r['missing'] for r in t],[r['mean_open_lower']-r['mean_limit'] for r in t],marker='o',color=c,label=label)
bx.axhline(0,color=gray,ls=':')
bx.set(title='The planned stress test misses the leak',xlabel='Missing records (%)',
       ylabel='Mean rejection margin (positive rejects)')
bx.legend(fontsize=8)
finish(fig,name)
