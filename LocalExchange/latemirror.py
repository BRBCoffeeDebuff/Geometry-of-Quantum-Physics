"""Read a stored label directly or in a reflected basis, after both writes."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.stats import binom
name='latemirror'
rng=np.random.default_rng(76013)


def R(d):
    return np.full((d,d),2./d)-np.eye(d)


def overlap(t,c):
    return (np.sqrt(t*c)+np.sqrt((1-t)*(1-c)))**2


def ceiling(t,d):
    a,b=sorted([(1-2/d)**2,4/d**2])
    return overlap(t,np.clip(t,a,b))


def interval(t,d):
    if d==2:return 1-t,1-t
    c=(1-2/d)**2
    low=np.maximum(np.sqrt(t*c)-np.sqrt((1-t)*(1-c)),0.)**2
    return low,overlap(t,c)


def inspect(tag,Z):
    # Z[i,j,e] is amplitude for first, last, an outside label.
    d=len(Z)
    prob=abs(Z)**2
    assert abs(prob.sum()-1)<1.e-10
    joint=prob.sum(2)
    direct=np.trace(joint)
    T=np.einsum('ki,ije->kje',R(d),Z)
    turned=np.trace((abs(T)**2).sum(2))
    # Compare a density matrix trace with direct detector amplitudes.
    M=np.diag(np.eye(d).ravel())
    U=np.kron(R(d),np.eye(d))
    V=Z.reshape(d*d,-1)
    rho=V@V.conj().T
    assert abs(np.trace(rho@M)-direct)<1.e-10
    assert abs(np.trace(rho@U.T@M@U)-turned)<1.e-10
    t=np.clip(turned,0,1)
    lo,hi=interval(t,d)
    guess=np.max(prob,axis=0).sum()
    assert lo-1.e-9<=direct<=hi+1.e-9 and guess<=ceiling(t,d)+1.e-9
    return dict(case=tag,d=d,t=t,repeat=direct,lower=lo,upper=hi,guess=guess,
                limit=ceiling(t,d),last0=joint[:,0].sum())


def component(d,i,t):
    # At fixed final label 0, resolve coordinate i into parallel/perpendicular pieces.
    w=R(d)[:,0].copy()
    if w[i]<0:w=-w
    e=np.eye(d)[:,i]
    e=e-w*w[i]
    e/=np.linalg.norm(e)
    return np.sqrt(t)*w,np.sqrt(1-t)*e


def emit(d,x):
    Z=np.zeros((d,d,1),complex)
    Z[:,0,0]=x
    return Z


def extremes(d,t):
    s,e=component(d,0,t)
    a=inspect('upper',emit(d,s+e))
    if s[0]>=e[0]:
        z=s-e
    else:
        v=np.zeros(d)
        v[1:3]=np.array([1,-1])/np.sqrt(2)
        ratio=s[0]/e[0]
        z=s-ratio*e+np.sqrt(1-ratio**2)*np.sqrt(1-t)*v
    b=inspect('lower',emit(d,z))
    # Use the exact design t for boundary comparisons. Re-evaluation at a
    # rounded t near 0 or 1 loses half the digits through the square root.
    assert max(abs(a['t']-t),abs(b['t']-t))<1.e-10
    low,high=interval(t,d)
    assert abs(a['repeat']-high)<1.e-9 and abs(b['repeat']-low)<1.e-9
    p=R(d)[:,0]**2
    if t<p.min() or t>p.max():
        idx=np.argmin(p) if t<p.min() else np.argmax(p)
        u,v=component(d,idx,t)
        Z=emit(d,u+v)
    else:
        Z=np.zeros((d,d,2))
        f=(t-p.min())/(p.max()-p.min()) if p.max()>p.min() else 1.
        Z[np.argmax(p),0,0]=np.sqrt(f)
        Z[np.argmin(p),0,1]=np.sqrt(1-f)
    c=inspect('best outside',Z)
    assert abs(c['t']-t)<1.e-10 and abs(c['guess']-ceiling(t,d))<1.e-9
    return [a,b,c]


rows=[]
control=[]
for d in [2,3,4,7]:
    for t in np.unique(np.r_[np.linspace(0,1,51),.98]):
        if d==2:
            z=np.zeros((2,2,2))
            z[0,0,0]=np.sqrt(1-t)
            z[1,0,1]=np.sqrt(t)
            rows.append(inspect('bit',z))
        else:rows+=extremes(d,t)
    for jdist in [np.ones(d)/np.sqrt(d),np.eye(d)[0]]:
        z=(R(d)*jdist)[...,None]
        control.append(inspect('ideal',z))
        copy=z*np.eye(d)[:,None,:]
        control.append(inspect('external copy',copy))
        control.append(inspect('wrong rotation',np.eye(d)[:,:,None]*jdist[None,:,None]))
    for i in range(30):
        z=rng.normal(size=(d,d,d))+1j*rng.normal(size=(d,d,d))
        control.append(inspect('random state',z/np.linalg.norm(z)))
        # Sequential positive Kraus operators on a hidden d-dimensional system.
        def operations():
            X=rng.normal(size=(d,d,d))
            T=X@X.transpose(0,2,1)
            w,U=np.linalg.eigh(T.sum(0))
            W=(U/np.sqrt(w))@U.T
            ops=[]
            for u in T:
                w,U=np.linalg.eigh(W@u@W)
                ops.append((U*np.sqrt(np.maximum(0,w)))@U.T)
            return np.array(ops)
        A,B=operations(),operations()
        z=np.einsum('jlk,ik->ijl',B,A[:,:,0])
        control.append(inspect('two unsharp writes',z))
save(name+'-data',rows)
save(name+'-controls',control)
# One retained extra copy with arbitrary inner products:
# unrecorded amplitude sqrt(1-u), orthogonal copied amplitude sqrt(u).
scan=[]
for d in (2,3,4,7):
    z=R(d)[:,:,None]/np.sqrt(d)
    for u in np.linspace(0,1,51):
        Z=np.concatenate((z*np.sqrt(1-u),z*np.eye(d)[:,None,:]*np.sqrt(u)),axis=2)
        a=inspect('partial',Z)
        assert abs(a['t']-(1-u+u*sum(R(d)[0]**4)))<1.e-10
        scan.append(dict(copy=u,**a))
save(name+'-scan',scan)
n,N=3000,20000
rad=.005+np.sqrt(np.log(1000)/(2*n))


def allowed(x):
    return overlap(np.maximum(x/n-rad,4/9),4/9)


trials=[]
for law,t,g in [('perfect',1.,4/9),('edge',.98,ceiling(.98,3)),
                ('adverse valid',.985,ceiling(.98,3)+.005),
                ('informed switch',.98,.95),('adverse false',.975,.945)]:
    c=rng.binomial(n,t,N)
    k=rng.binomial(n,g,N)
    grid=np.arange(n+1)
    exact=binom.pmf(grid,n,t)@binom.sf(np.floor(n*(allowed(grid)+rad)),n,g)
    trials.append(dict(case=law,N=N,n=n,t=t,g=g,reject=sum(k/n-rad>allowed(c)),exact=exact))
save(name+'-trials',trials)
fig,(l,r)=figure(name,'Rotate the first memory only after both labels have been written',(11.9,4.35))
x=np.linspace(0,1,501)
lo,hi=interval(x,3)
l.fill_between(x,lo,hi,color=blue,alpha=.16)
l.plot(x,lo,color=blue,lw=2)
l.plot(x,hi,color=blue,lw=2)
l.scatter([1],[1/9],color=orange,s=65,zorder=4)
l.annotate('1/9',xy=(1.,1/9),xytext=(.82,.09),color=orange,
           arrowprops={'arrowstyle':'->','color':orange})
l.set(title='Three labels, direct comparison',xlabel='Agreement after reflection',
      ylabel='Possible original repetition rate',ylim=(-.04,1.06),xlim=(-.01,1.035))
for d,col,style in [(3,blue,'-'),(4,orange,'--'),(7,green,'-.')]:
    r.plot(x,ceiling(x,d),color=col,ls=style,lw=2,label=str(d)+' labels')
r.scatter([.98],[.95],color=gray,marker='x',s=55,zorder=4)
r.set(xlabel='Agreement after reflection',ylabel='Maximum chance to guess the first label',
      title='What can an outside record already know?',ylim=(.19,1.06),xlim=(-.01,1.035))
r.legend(loc='lower left')
finish(fig,name)
