"""Static detuned contacts and accepted bare-energy change statistics."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import expm,svdvals
from scipy.optimize import root
from scipy.integrate import solve_ivp
rng=np.random.default_rng(620205)

def unitary(n):
    return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]

def measures(C,q,x,y,tol):
    r,k=len(q),len(y)
    n=C.shape[1]//r
    blocks=C.reshape(k,r,n)
    F=sum(q[i]*z.conj().T@z for i,z in enumerate(blocks.transpose(1,0,2)))
    floor,peak=np.linalg.eigvalsh(F)[[0,-1]]
    joint=np.sum(abs(blocks)**2,axis=2)*q[None,:]/n
    delta=y[:,None]-x[None,:]
    assert np.max(svdvals(C))<=1+1.e-9
    for cost in [(abs(delta)>tol),delta**2,abs(delta),rng.random((k,r))]:
        low=floor*np.sort(cost.ravel())[:n].sum()/n
        assert (cost*joint).sum()>=low-1.e-9
    return dict(floor=floor,peak=peak,success=joint.sum(),mismatch=joint[abs(delta)>tol].sum(),
                signed=(joint*delta).sum(),second=(joint*delta**2).sum()),joint

def tune(x,y,q,p,duration):
    # Each physical finish has its own star. Solve for the actual couplings,
    # then build one Hamiltonian in input x ready + accepted coordinates.
    r,k=len(x),len(y)
    n=r*k
    target=p/q
    w=np.sqrt(target)
    start=w*np.arcsin(np.linalg.norm(w))/np.linalg.norm(w)
    E=np.r_[np.repeat(x,n),y]
    H=np.diag(E)
    gs=[]
    for a in range(k):
        def residual(g):
            h=np.diag(np.r_[x,y[a]])
            h[-1,:r]=h[:r,-1]=g/duration
            v,D=np.linalg.eigh(h)
            last=(D[-1,:]*np.exp(-1j*v*duration))@D.T
            return abs(last[:-1])**2-target
        result=root(residual,start,tol=1.e-12)
        g=result.x/duration
        assert np.max(abs(residual(g*duration)))<1.e-10
        gs.append(g)
        for i in range(r):
            H[n*r+a,n*i+a*r+i]=H[n*i+a*r+i,n*r+a]=g[i]
    return H,np.array(gs)

sweep,examples,steps,extras=[],[],[],[]
for split in np.linspace(0,1.6,41):
    x=np.array([0.,split])
    y=x.copy()
    q=np.array([2/3,1/3])
    H,g=tune(x,y,q,.125,1.)
    U=expm(-1j*H)
    stats,J=measures(U[8:,:8],q,x,y,0.)
    assert abs(stats['floor']-.125)<1.e-9 and np.max(abs(J-1/32))<1.e-9
    assert abs(stats['signed'])<1.e-9 and abs(stats['second']-split**2/16)<1.e-9
    assert abs(stats['mismatch']-(1/16 if split>0 else 0))<1.e-9
    sweep.append(dict(split=split,g00=g[0,0],g01=g[0,1],g10=g[1,0],g11=g[1,1],
                      resolved=measures(U[8:,:8],q,x,y,.24)[0]['mismatch'],**stats))
    if split in (0.,1.,1.6):
        for tol in (1.e-5,1.e-8,1.e-12):
            out=solve_ivp(lambda t,z:(-1j*H@z.reshape(10,10)).ravel(),[0.,1.],
                          np.eye(10,dtype=complex).ravel(),rtol=tol,atol=tol/10,method="DOP853")
            err=np.linalg.norm(out.y[:,-1].reshape(10,10)-U,2)
            steps.append(dict(split=split,tolerance=tol,error=err))
        assert err<1.e-9
    if split==1.:
        for label in ['tuned','resonant pairs only','zero','equal weights','unresolved','extra outputs']:
            K=H.copy()
            yy=y
            if label=='resonant pairs only':
                K[:4,9]=K[9,:4]=0.
                K[4:8,8]=K[8,4:8]=0.
            if label=='zero': K=np.diag(np.diag(H))
            if label=='extra outputs':
                yy=np.array([0.,0.,1.,1.])
                K=np.diag(np.r_[np.repeat(x,4),yy])
                for j in range(4):
                    i=j//2
                    K[8+j,4*i+j]=K[4*i+j,8+j]=np.arcsin(np.sqrt(.125/q[i]))
            qq=q if label!='equal weights' else np.array([.5,.5])
            V=expm(-1j*K)
            w,J=measures(V[8:,:8],qq,x,yy,1.1 if label=='unresolved' else 0.)
            # Compare a two-time reading of bare energy including all failures.
            eps=np.diag(K)
            allsecond=((eps[:,None]-eps[None,:8])**2*abs(V[:,:8])**2*np.repeat(qq,4)/4).sum()
            if label=='extra outputs': assert abs(w['floor']-.125)<1.e-9 and w['mismatch']==0.
            examples.append(dict(case=label,all_second=allsecond,**w))
for n,r,k in [(4,2,2),(3,2,2),(5,3,2),(6,3,2),(8,4,3),(9,3,3)]:
    for _ in range(100):
        q=rng.dirichlet(np.ones(r))
        x,y=rng.normal(size=r),rng.normal(size=k)
        C=unitary(n*r+k)[n*r:,:n*r]
        w,J=measures(C,q,x,y,.3)
        # A direct contraction using the cheapest n pairs for squared mismatch.
        pairs=np.argsort(((y[:,None]-x[None,:])**2).ravel())[:n]
        p=.8/np.sum(1/q)
        C=np.zeros((k,r*n),complex)
        basis=unitary(n)
        for j,pair in enumerate(pairs):
            a,i=divmod(pair,r)
            C[a,n*i:n*(i+1)]=np.sqrt(p/q[i])*basis[j]
        w,J=measures(C,q,x,y,.3)
        low=p*np.sort(((y[:,None]-x[None,:])**2).ravel())[:n].sum()/n
        assert abs(w['second']-low)<1.e-9 and abs(w['floor']-p)<1.e-9
    if n==k*r:
        for t in (.03,.15):
            H,g=tune(x,y,q,p,t)
            C=expm(-1j*H*t)[n*r:,:n*r]
            w,J=measures(C,q,x,y,.3)
            assert np.max(abs(J-p/n))<1.e-9
    extras.append(dict(N=n,ready=r,outputs=k,trials=100,static_tests=2*int(n==k*r)))
save("detuned-data",sweep)
save("detuned-tests",examples)
save("detuned-steps",steps)
save("detuned-sizes",extras)
fig,(a,b)=figure('detuned','A split register can recover the lost inputs by changing bare energy')
s=np.array([x['split'] for x in sweep])
a.plot(s,[x['success'] for x in sweep],color=blue,label="Any success")
a.step(s,[x['mismatch'] for x in sweep],where="pre",color=orange,label="Success with a change")
a.step(s,[x['resolved'] for x in sweep],ls='--',where="pre",color=green,label="Change resolved above 0.24 Δ")
a.set(xlabel="Register splitting in units of Δ",ylabel="Probability per launch",title="Uniform inputs, retuned couplings",ylim=(-.01,.17))
a.legend(fontsize=8,loc="lower right")
b.plot(s,[x['signed'] for x in sweep],color=green,label="Mean change / Δ")
b.plot(s,[x['second'] for x in sweep],color=orange,label="Mean squared change / Δ²")
b.set(xlabel="Register splitting in units of Δ",ylabel="Moment per launch",title="Bare energy change on successes",ylim=(-.01,.18))
b.legend(fontsize=8)
finish(fig,"detuned")
print(examples[0],max(x['error'] for x in steps if x['tolerance']==1.e-12))
