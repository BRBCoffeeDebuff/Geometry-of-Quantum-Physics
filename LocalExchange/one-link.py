"""Single-excitation mirror with a rank-one cut, and mixed initiation tests."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import expm,svdvals
from scipy.integrate import solve_ivp
rng=np.random.default_rng(618919)
curve,checks,controls=[],[],[]

def right_angles(Y,X):
    return np.arctan2(svdvals(Y),svdvals(X)[::-1])

def chain(n,central=1.,inside=1.):
    j=np.arange(1,2*n)
    edge=np.sqrt(j*(2*n-j))/n
    edge[n-1]*=central
    edge[0]*=inside
    return np.diag(edge,1)+np.diag(edge,-1)
def embedding(n,name):
    # Right half is embedded into fixed energies or pairs, with residuals.
    L=np.eye(n)
    if name=='fixed':
        W=np.eye(n)
        M=np.full(n,2.)
    else:
        W=np.vstack([L,L])/np.sqrt(2)
        M=np.repeat([1.,3.],n)
    V=np.zeros((n+len(M),2*n))
    V[:n,:n]=L
    V[n:,n:]=W
    m=np.r_[np.zeros(n),M]
    return V,m,4-m

for n in [2,3,4,7,8]:
    stop=np.pi*n/2
    H=chain(n)
    eig,U=np.linalg.eigh(H)
    start=np.eye(2*n,dtype=complex)[:,:n]
    Y=(U*np.exp(-1j*eig*stop))@U.T@start
    target=(-1j)**(2*n-1)*start[::-1,:]
    assert np.linalg.norm(Y-target)<1.e-9
    # Coherent second pass, without any readout between the halves.
    Z=(U*np.exp(-2j*eig*stop))@U.T@start
    assert np.linalg.norm(Z+start)<1.e-9
    for tol in (1.e-5,1.e-8,1.e-11):
        result=solve_ivp(lambda t,v:(-1j*H@v.reshape(2*n,n)).ravel(),(0,stop),start.ravel(),
                         rtol=tol,atol=tol/50,method='DOP853')
        error=np.linalg.norm(result.y[:,-1].reshape(2*n,n)-Y)
        checks.append(dict(N=n,tolerance=tol,steps=len(result.t)-1,error=error))
    assert result.success and error<1.e-8
    for label,center,inside,ratio in [('ideal',1.,1.,1.),('early',1.,1.,.97),('open cut',0.,1.,1.),
                                      ('changed end',1.,.75,1.)]:
        A=chain(n,center,inside)
        e,W=np.linalg.eigh(A)
        t=stop*ratio
        Z=(W*np.exp(-1j*e*t))@W.T@start
        s=svdvals(Z[n:])
        ang=right_angles(Z[n:],Z[:n]).sum()
        assert ang<=center*t+1.e-8
        controls.append(dict(N=n,control=label,floor=s[-1]**2,mean=(s@s)/n,cost=center*t,
                             sum_angles=ang,transferred_rank=int(sum(s>1.e-8))))
    for name in ('fixed','split'):
        V,M,R=embedding(n,name)
        full=V@H@V.T
        assert np.linalg.norm(full@np.diag(M+R)-np.diag(M+R)@full)<1.e-10
        assert np.linalg.matrix_rank(full[n:,:n])==1
        assert abs(svdvals(full[n:,:n]).sum()-1)<1.e-10
        e,W=np.linalg.eigh(full)
        for a in np.linspace(0,1,81):
            t=a*stop
            Y=(W*np.exp(-1j*e*t))@W[:n,:].T
            assert np.linalg.norm(Y-V@(U*np.exp(-1j*eig*t))@U[:n,:].T)<1.e-8
            G=Y[n:].conj().T@Y[n:]
            mean=Y.conj().T@(M[:,None]*Y)
            assert np.linalg.norm(mean-2*G)<1.e-8
            second=Y.conj().T@(M[:,None]**2*Y)
            assert np.linalg.norm(second-(4 if name=='fixed' else 5)*G)<1.e-8
            S=right_angles(Y[n:],Y[:n]).sum()
            assert S<=t+1.e-8
            if n==4:
                curve.append(dict(model=name,time=t,mean=np.trace(mean).real/n,
                     second=np.trace(second).real/n,floor=np.linalg.eigvalsh(G)[0],
                     angles=S,upper_cost=t))
# Random restrictions and mixed probes.
extra=[]
for n,r in [(2,1),(3,2),(4,3),(3,4)]:
    left=n*r+1
    right=left+2
    size=left+right
    gaps=[]
    for trial in range(150):
        U=np.eye(size)
        cost=0.
        for step in range(3):
            H=rng.normal(size=(size,size))+1j*rng.normal(size=(size,size))
            H=(H+H.conj().T)/np.sqrt(4*size)
            dt=rng.uniform(.02,1.)
            cost+=dt*svdvals(H[left:,:left]).sum()
            U=expm(-1j*dt*H)@U
        S=right_angles(U[left:,:left],U[:left,:left]).sum()
        C=U[left:-1,:n*r]
        q=rng.dirichlet(np.ones(r))
        H=np.vstack([np.sqrt(b)*C[:,i*n:i*n+n] for i,b in enumerate(q)])
        t=svdvals(H)
        s=svdvals(C)
        assert min(np.cumsum(s[:n])-np.cumsum(t))>=-1.e-8
        measured=np.arcsin(t).sum()
        gap=np.arcsin(s).sum()-measured
        assert cost>=S-1.e-8 and S>=np.arcsin(s).sum()-1.e-8
        assert measured>=n*np.arcsin(t.min())-1.e-8 and gap>=-1.e-8
        if r==1: assert gap<1.e-8
        else: assert gap>1.e-9
        gaps.append(gap)
    extra.append(dict(N=n,r=r,cases=150,smallest_gap=min(gaps),largest_gap=max(gaps)))
save("one-link-data",curve)
save("one-link-steps",checks)
save("one-link-tests",controls)
save("one-link-mixed",extra)
print(controls[4:8],extra[-1])
fig,(a,b)=figure("one-link","One link can transfer four independent wave shapes",size=(10.1,3.9))
rows=[r for r in curve if r['model']=='fixed']
x=np.array([r['time'] for r in rows])
a.plot(x,x,color=gray,lw=4.8,alpha=.6,label="Accumulated coupling")
a.plot(x,[r['angles'] for r in rows],color=blue,ls='--',label="Sum of rotation angles")
a.plot(x,4*np.arcsin(np.sqrt(np.clip([r['floor'] for r in rows],0,1))),color=orange,
       label="From worst input alone")
a.set(xlabel="Time × central coupling",ylabel="Angle in radians",title="The limit is reached at the mirror time")
a.legend(fontsize=8)
for m,style,col in [('fixed','-',blue),('split','--',orange)]:
    group=[r for r in curve if r['model']==m]
    if m=='fixed':
        b.plot(x,[r['mean'] for r in group],color=green,lw=2.5,label="Mean in both receivers")
    b.plot(x,[np.sqrt(max(0,r['second']-r['mean']**2)) for r in group],style,
           color=col,alpha=.8,lw=1.2,label=m.title()+" standard deviation")
b.set(xlabel="Time × central coupling",ylabel="Energy in units of Δ",title="Same mean, different receipts")
b.legend(fontsize=8,loc="upper left")
finish(fig,"one-link")
