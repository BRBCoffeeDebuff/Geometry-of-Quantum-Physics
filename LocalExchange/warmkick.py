"""Local quantum pulse, exact finite systems. No state sampling."""
from common import np,figure,finish,save,green,blue,orange,gray
from scipy.linalg import expm
from numpy.polynomial.hermite import hermgauss
name='warmkick'
def op(a): return np.linalg.norm(a,2)
def trace(a): return np.trace(a).real
def tv(a): return abs(np.linalg.eigvalsh(a)).sum()/2
def ring(n,beta,kind):
    j=np.arange(2**n)
    X=[np.eye(len(j))[j^(1<<i)] for i in range(n)]
    Z=[np.diag(1-2*((j>>i)&1)).astype(float) for i in range(n)]
    g={'zz':0.,'zx':.7,'tilt':.7+.32*np.cos(np.arange(n)*1.93)}[kind]
    J=np.broadcast_to(g,n)
    H=-sum(Z[i]@Z[i-1]+J[i]*X[i] for i in range(n))
    U=[.8*x+.6*z if kind=='tilt' else x for x,z in zip(X,Z)]
    e,R=np.linalg.eigh(H)
    val=np.exp(-beta*(e-e[0]))
    val/=val.sum()
    diff=e[:,None]-e
    rho=(R*val)@R.T
    # Bare pulses and the optimal two-outcome measurement.
    kicked=[u@rho@u.T for u in U]
    Q=sum(kicked)/n
    eig,basis=np.linalg.eigh(Q-rho)
    b=basis[:,eig>1e-11]
    F=b@b.T
    d,a=trace(F@rho),trace(F@Q)
    t=tv(Q-rho)
    assert abs(a-d-t)<1e-8
    err=0.
    if n<=6:
        ref=expm(-beta*H)
        ref/=trace(ref)
        q=sum(u@ref@u.T for u in U)/n
        err=max(op(rho-ref),abs(t-tv(q-ref)))
    if kind=='zz':
        r=np.diag(rho)
        alternate=sum(r[j^(1<<i)] for i in range(n))/n
        err=max(err,abs(np.sum(abs(alternate-r))/2-t))
    assert err<1e-8
    W=[R.T@u@R for u in U]
    K=max(op(w*diff**2) for w in W)
    norm=np.sqrt(val[:,None]*val)
    remote=np.minimum(np.arange(n),n-np.arange(n))>1
    def smear(s):
        D=[]; B=[]; mod=[]; maxid=0.
        for w in W:
            v=w*np.exp(-s*s*diff**2/2)
            delta=(v*val)@v.T-(v.T@v)*(val[:,None]+val)/2
            A=v*np.exp(beta*diff/2)
            C=v*np.exp(-beta*diff/2)
            M=A@A.T-(C.T@A+A.T@C)/2
            maxid=max(maxid,op(delta-M*norm))
            D.append(delta);B.append(v);mod.append(M)
        gram=np.einsum('iab,jab->ij',np.array(D),np.array(mod))
        ave=sum(D)/n
        gap=tv(ave-R.T@(Q-rho)@R)
        cap=np.sqrt(max(0.,gram.mean()))/2+K*s*s
        assert max(maxid,gap-K*s*s,t-cap,abs(gram-gram.T).max())<1e-8
        return gram[0,remote],gap,cap,maxid,B[0],mod[0]
    far0,_,raw,_,_,_=smear(0.)
    s=.125
    far,gap,cap,identity,V,M=smear(s)
    # Test the complex-shifted real-time integral on a less narrow Gaussian.
    sr=.29
    x,p=hermgauss(56)
    times=x*np.sqrt(2)*sr
    wt=p/np.sqrt(np.pi)*np.exp(beta**2/(8*sr**2)-1j*times*beta/(2*sr**2))
    val2=sum(w*np.exp(1j*t0*diff) for w,t0 in zip(wt,times))*W[0]
    quad=op(val2-W[0]*np.exp(-sr**2*diff**2/2+beta*diff/2))
    assert quad<1e-8
    return dict(model=kind,n=n,beta=beta,tv=t,known_tv=tv(kicked[0]-rho),dark=d,hit=a),dict(
        model=kind,n=n,beta=beta,farthest=far0[len(far0)//2],nonneighbor_max=abs(far0).max(),
        filtered_nonlocal=abs(far).max(),s=s,K=K,filter_error=gap,error_bound=K*s*s,
        raw_cap=raw,filtered_cap=cap,independent=err,identity=identity,quadrature=quad)
rows=[];checks=[]
for beta in (.45,1.2):
    for kind in ('zz','zx','tilt'):
        for n in range(4,9 if beta==.45 else 7):
            r,c=ring(n,beta,kind)
            rows.append(r);checks.append(c)
            if kind=='zz': assert c['nonneighbor_max']<1e-8
for n in (4,6,8):
    vacuum=np.zeros(2**n)
    vacuum[0]=1.
    change=sum(np.roll(vacuum,2**i) for i in range(n))/n
    assert abs(abs(vacuum-change).sum()/2-1)<1e-14
save(name+'-data',rows);save(name+'-checks',checks)
fig,(a,b)=figure(name,'Quantum spin rings after a single unannounced pulse',(10.7,4.1))
for k,l,col in [('zz','Commuting',green),('zx','Transverse field',blue),('tilt','Disordered, tilted',orange)]:
    data=[r for r in rows if r['model']==k and r['beta']==.45]
    rr=[r for r in checks if r['model']==k and r['beta']==.45]
    n=[r['n'] for r in data]
    a.plot(n,[r['tv'] for r in data],'o-',color=col,label=l)
    a.plot(n,[r['known_tv'] for r in data],'--',color=col)
    if k!='zz':
        b.semilogy(n,[abs(r['farthest']) for r in rr],'o-',color=col,label=l)
for ax in (a,b):
    ax.set(xticks=n,xlabel='Sites on the ring')
    ax.legend(fontsize=8)
a.set(ylabel='Best difference in alarm probabilities',title='Dashed curves give the address')
b.set(ylabel='Absolute thermal inner product',title='Distant terms need not cancel exactly')
finish(fig,name)
print(rows[9]);print(max(r['quadrature'] for r in checks))
