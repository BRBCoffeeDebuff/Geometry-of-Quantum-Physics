"""Reverse the memory at an earlier time. Let the detector respond separately."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.stats import beta,binom
rng=np.random.default_rng(73009)
name='earlyreturn'
scan,checks,late,trial,power=[],[],[],[],[]
def unit(n):
    return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
def root(E):
    t,V=np.linalg.eigh(E)
    assert min(t)>-1e-9 and max(t)<1+1e-9
    return (V*np.sqrt(t.clip(0)))@V.conj().T
def bound(a,p):
    return a*max(0.,a+p-1)
def example(f):
    a=.90
    U=np.eye(16,dtype=complex)
    U[:8,:8]=0.
    for i in (0,1):
        U[i,4*i]=np.sqrt(a)
        U[6+i,4*i]=np.sqrt(1-a)
        U[i,4*(1-i)+1]=np.sqrt(1-a)
        U[6+i,4*(1-i)+1]=-np.sqrt(a)
        U[2+i,4*(1-i)+2]=1
        U[4+i,4*(1-i)+3]=1
    V=np.eye(4,dtype=complex)
    V[1:3,1:3]=[[np.sqrt(1-f),1j*np.sqrt(f)],[1j*np.sqrt(f),np.sqrt(1-f)]]
    return np.kron(V,np.eye(4))@U
def run(U,w,V,E,tag,rows,copy=False,x=-1.):
    # psi indices are reference R, output P, memory M and unobserved purifier H.
    # V is a late isometry from P to observed O and local environment J.
    m=len(w)
    assert np.linalg.norm(U@U.conj().T-np.eye(4*m))<1e-9
    assert np.linalg.norm(V.conj().T@V-np.eye(4))<1e-9
    psi=U.reshape(4,m,4,m)[:,:,:2,:].transpose(2,0,1,3)*np.sqrt(w/2)
    X=psi.transpose(1,0,2,3).reshape(4,-1)
    G=X@X.conj().T
    a=G[0,0].real
    visible=a+G[1,1].real
    c=np.dot(np.diag(G).real,[0.,.8,.8,.96])
    assert c>=.8*(1-a)-1e-9
    env=len(V)//4
    K=root(E)
    D=V.reshape(4,env,4)
    B=U.conj().T[:,:m].reshape(4,m,m)
    # Copy label in the memory before decoding in the broken control.
    if copy:
        label=np.eye(2)[np.arange(m)%2]
        psi=(psi[:,:,:,:,None]*label[None,None,:,None,:]).reshape(2,4,m,-1)
    # Route 1, propagate and measure the complete delayed apparatus first.
    future=np.einsum('ojp,rpmh->rojmh',D,psi)
    p0=np.linalg.norm(future[:,0])**2
    tested=np.einsum('ao,rojmh->rajmh',K,future)
    p=np.linalg.norm(tested)**2
    back=np.einsum('sim,rajmh->rsiajh',B,tested)
    F=np.linalg.norm(back[0,0]+back[1,1])**2/2
    # Route 2, apply the inverse on a fresh 00 and test the entangled pair first.
    early=np.einsum('sim,rpmh->rsiph',B,psi)
    amp=(early[0,0]+early[1,1])/np.sqrt(2)
    both=np.einsum('ao,ojp,iph->iajh',K,D,amp)
    unconditional=np.linalg.norm(amp)**2
    # Route 3, reduce everything on the detector side to one effect at the cut.
    A=V.conj().T@np.kron(E,np.eye(env))@V
    Y=amp.transpose(1,0,2).reshape(4,-1)
    F2=np.trace(A@Y@Y.conj().T).real
    err=max(abs(p-np.trace(G@A)),abs(F-F2),abs(F-np.linalg.norm(both)**2))
    assert err<1e-9
    if not copy:
        assert F>=bound(a,p)-1e-9 and unconditional>=a*a-1e-9
    rows.append(dict(case=tag,early_fraction=x,blank=a,field_only=visible,alarm=c,
                     field_alarm=.8*(1-visible),final_00=p0,accept=p,minimum=bound(a,p),
                     wrong_field=bound(visible,p),joint=F,unconditional=unconditional,error=err))
    return F,unconditional
w=np.array([1.,0.,0.,0.])
I=np.eye(4)
E=np.diag([.83/.9,1,1,1])
for f in np.linspace(0,1,51):
    U=example(f)
    for detach in (False,True):
        F,H=run(U,w,I,E,'copied' if detach else 'intact',scan,detach,f)
        assert abs(F-.747/(1+int(detach)))<1e-9 and abs(H-.81/(1+int(detach)))<1e-9
# Future maps include driving a blank into an occupied state, erasure with a
# local environment, late reporting and no report before the decision deadline.
U=example(0.)
X=np.kron(I[:2,:2],np.array([[0.,1.],[1.,0.]]))
run(U,w,X,X@E@X.T,'late_drive',late)
run(U,w,np.kron(np.array([[1],[0],[0],[0]]),I),.93*I,'erasure',late)
run(U,w,I,np.zeros((4,4)),'never',late)
for delay in (0.,.1,1.,3.,10.,100.):
    reported=1. if delay==0 else -np.expm1(-1/delay)
    run(U,w,I,reported*E,'mean_delay_'+str(delay),late)
for m in (2,3,4):
    for j in range(16):
        W=unit(4)
        Ef=(W*rng.random(4))@W.conj().T
        v=rng.random(m) if j%2 else np.ones(m)
        run(unit(4*m),v/v.sum(),unit(12)[:,:4],Ef,'mixed_'+str(m),checks)
alpha=.001/3
def lo(k,n):
    return beta.ppf(alpha,k,n+1-k) if k else 0.
def hi(k,n):
    return beta.ppf(1-alpha,k+1,n-k) if k<n else 1.
def pred(c,p,n):
    a=max(0.,1-(hi(c,n)+.0005)/.78)
    return a,bound(a,max(0.,lo(p,n)-.002))
for n in (5000,100000):
    c=rng.binomial(n,scan[0]['alarm'])
    p=rng.binomial(n,scan[0]['accept'])
    a,minimum=pred(c,p,n)
    for r in scan[:2]:
        F,H=r['joint'],r['unconditional']
        # Draw complete joint record of meter and Bell, including misses.
        k,l,u,v=rng.multinomial(n,[F,H-F,.93-F,1-H-.93+F])
        for count,prob in [(k,F),(k+l,H),(k+u,.93),(c,.08),(p,.93)]:
            assert abs(count/n-prob)<5*np.sqrt(prob*(1-prob)/n)+.0001
        top=hi(k,n)+.003
        trial.append(dict(n=n,case=r['case'],alarms=c,accept=p,blank_min=a,
                 minimum=minimum,both=k,bell_only=l,meter_only=u,neither=v,
                 upper=top,reject=int(top<minimum)))
for n in (500,1000,2000,5000,10000,100000):
    c=int(binom.ppf(.9995,n,.0805))
    p=int(binom.ppf(.0005,n,.928))
    a,b=pred(c,p,n)
    k=int(binom.ppf(alpha,n,b-.003))-1
    assert hi(k,n)+.003<b
    power.append(dict(n=n,alarm_max=c,accept_min=p,blank=a,floor=b,
                      joint_max=k,power=.999*binom.cdf(k,n,.3765)))
for tag,data in [('data',scan),('circuits',checks),('later',late),
                 ('trials',trial),('power',power)]:
    save(name+'-'+tag,data)
fig,(ax,bx)=figure(name,'Check the emitted light and what can still emit',(10.5,4.1))
part=scan[::2]
f=[w['early_fraction'] for w in part]
ax.plot(f,[w['wrong_field'] for w in part],color=orange,label='Light alone (invalid)',lw=2)
ax.plot(f,[w['joint'] for w in part],color=blue,label='Joint test and correct floor',lw=2)
ax.plot(f,[w['joint'] for w in scan[1::2]],color=gray,ls='--',label='Memory label escapes')
ax.set(xlabel='Fraction of the residual already emitted',ylabel='Joint return per launch',ylim=(.29,1.07))
ax.legend(fontsize=9,loc='center right')
time=np.geomspace(.04,100,240)
p=-.93*np.expm1(-1/time)
bx.semilogx(time,0*time+.81,color=green,label='Ignore the meter')
bx.semilogx(time,p*.747/.93,color=blue,label='Return and timely acceptance')
bx.semilogx(time,np.maximum(0,.9*(p-.1)),color=orange,ls='--',label='Guaranteed joint minimum')
bx.set(xlabel='Mean report time / reporting deadline',ylabel='Probability per launch',ylim=(-.035,1.04))
bx.legend(fontsize=9,loc='center right')
finish(fig,name)
