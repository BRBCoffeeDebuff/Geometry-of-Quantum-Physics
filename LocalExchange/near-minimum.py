"""Bounds on the spread of conditional means under an upper crossing-angle budget."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.optimize import brentq, minimize
from scipy.linalg import eigvalsh,svdvals
rng=np.random.default_rng(619202)
data,tests,comparisons=[],[],[]
def squared_bound(k,A):
    return max(j*np.sin(min(np.pi/2,A/j))**2 for j in range(1,k+1))
def estimates(k,L,A):
    # L = number of incident modes times sqrt(calibrated minimum).
    A=min(A,k*np.pi/2)
    target=k*np.sin(A/k)
    assert target>=L-1.e-8
    first=L**2/squared_bound(k,A)-k+1
    def cap(t):
        return np.sin(t)+(k-1)*np.sin(min(np.pi/2,(A-t)/(k-1)))-L
    t=0.
    if cap(0)<0:
        t=A/k if cap(A/k)<=1.e-13 else brentq(cap,0,A/k,xtol=5.e-15)
    if t==0.: second=0.
    else:
        R=max(0.,k-max(0.,target-L)/np.sin(t))
        second=R*R/k-k+1
    return max(0.,first),max(0.,second),np.sin(t)
for k in [2,3,4,5]:
    # Compare the finite formula to constrained direct optimization.
    worst=0.
    for A in np.linspace(.07,k*np.pi/2-.07,13):
        top=-1
        limit=squared_bound(k,A)
        for _ in range(18):
            x=rng.uniform(.1,1.,k)
            x=A*x/sum(x)
            opt=minimize(lambda u:-np.sin(u)@np.sin(u),np.minimum(x,np.pi/2),
                 bounds=[(0,np.pi/2)]*k,constraints={'type':'eq','fun':lambda u:sum(u)-A},
                 method="SLSQP",options={'ftol':1.e-12,'maxiter':200})
            if opt.success: top=max(top,-opt.fun)
        worst=max(worst,abs(limit-top))
        assert top<=limit+1.e-8
    print("optimization",k,worst)
    tests.append(dict(k=k,check="allocation",trials=13*18,error=worst))
    for alpha in [.12,.45,1/np.sqrt(2),.96,1.]:
        low=k*np.arcsin(alpha)
        for A in np.linspace(low,k*np.pi/2,61):
            u,v,s=estimates(k,k*alpha,A)
            assert max(u,v)<=1.+1.e-8
            if A==low: assert abs(v-1.)<1.e-8
            data.append(dict(k=k,alpha=alpha,angle=A,squared=u,smallest=v,sine_floor=s))
    if k>4: continue
    err=0.
    for trial in range(240):
        n=k+trial%4
        r=(n+k-1)//k+trial%5
        C=np.linalg.qr(rng.normal(size=(n*r,k))+1j*rng.normal(size=(n*r,k)))[0].conj().T
        C=(rng.uniform(.15,.99,k)[:,None])*C
        q=rng.dirichlet(np.ones(r))
        X=np.sqrt(q)[None,:,None]*C.reshape(k,r,n)
        E=X.conj().transpose(0,2,1)@X
        G=sum(E)
        eig,V=np.linalg.eigh(G)
        if eig[0]<=0: raise ValueError("expected full support")
        W=(V/np.sqrt(eig))@V.conj().T
        Y=X@W
        D=(np.sqrt(q)[None,:,None]*Y).reshape(k,n*r)
        L=n*np.sqrt(eig[0])
        angles=np.arcsin(svdvals(C))
        A=sum(angles)
        prices=np.sort(rng.uniform(size=k))
        prices=(prices-prices[0])/np.ptp(prices)
        means=eigvalsh(np.tensordot(prices,E,axes=1),G)
        spread=np.ptp(means)
        err=max(err,abs(np.vdot(D,C)-np.sqrt(eig).sum()))
        assert np.linalg.norm(D,2)<=1+1.e-8
        assert np.linalg.norm(D)**2<=k-1+spread+1.e-8
        f,g,low=estimates(k,L,A)
        assert max(f,g)<=spread+1.e-8 and low<=min(np.sin(angles))+1.e-8
    assert err<1.e-8
    tests.append(dict(k=k,check="mixed",trials=240,error=err))

# Predeclared nominal table. Incomplete accounting uses only one of two
# equally strong couplings on a four-label ready mixture.
p=.125-.002*(1+6*np.sqrt(2))
D=2*np.sqrt(2)*10*.004/p
def bound(A):
    f,g,_=estimates(2,4*np.sqrt(p),A)
    return D/max(f,g,1.e-15)
for A in np.linspace(np.pi/2,np.pi,250):
    f,g,s=estimates(2,4*np.sqrt(p),A)
    comparisons.append(dict(angle=A,p_lower=p,mean_width=D,squared=f,smallest=g,
                            energy_bound=bound(A) if max(f,g)>0 else ''))
print("nominal",p,D,estimates(2,4*np.sqrt(p),1.65),bound(1.65),
      "angle limit",brentq(lambda t:bound(t)-2,1.65,2.5))
C=np.array([np.diag((1j)**(j*np.arange(4))).ravel()/2 for j in range(2)])
A=np.arcsin(svdvals(C)).sum()
E=(C.reshape(2,4,4).conj().transpose(0,2,1)@C.reshape(2,4,4))/4
assert np.linalg.norm(E[1]-E[0])<1.e-10 and np.linalg.norm(sum(E)-np.eye(4)/8)<1.e-10
assert abs(A-np.pi)<1.e-8 and bound(A/2)<2 and bound(A)>2

save("near-minimum-data",data)
save("near-minimum-tests",tests)
save("near-minimum-probes",comparisons)
fig,(a,b)=figure("near-minimum","Small excess coupling leaves less room for hidden payments",size=(10.3,3.9))
sub=[d for d in data if d['k']==3 and d['alpha']==.45]
for j,col,tag in [('squared',orange,'Squared sines'),('smallest',blue,'Smallest angle')]:
    a.plot([d['angle'] for d in sub],[d[j] for d in sub],color=col,label=tag)
a.set(title="Three directions, weaker transfer",xlabel="Upper angle budget (radians)",
      ylabel="Minimum visible fraction of gap",ylim=(-.05,1.05),xlim=(sub[0]['angle']-.02,2.2))
a.legend(fontsize=8)
x=np.linspace(np.pi/2,2,100)
b.plot(x,[bound(t) for t in x],color=blue,label="Gap ceiling")
b.axhline(2,ls='--',color=gray,label="Target gap of 2")
b.scatter([1.65],[bound(1.65)],color=orange,zorder=5,label="Proposed allowance")
b.set(title="Two directions, noisy calibration",xlabel="Upper angle budget (radians)",
      ylabel="Payment gap in units of Δ",ylim=(0,5),xlim=(1.55,2.))
b.legend(fontsize=8)
finish(fig,"near-minimum")
