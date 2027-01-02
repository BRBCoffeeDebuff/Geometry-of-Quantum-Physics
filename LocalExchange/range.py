"""Joint limit from a common apparatus for two sharp payments."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import eigvalsh,expm
rng=np.random.default_rng(616037)
data,tests,examples=[],[],[]

def ceiling(n,w):
    return 2/((n//2)*(np.sqrt(1+w)+np.sqrt(1-w))+(n%2))**2

def check(C,q):
    # C is k by r*N, ready index first. Return click and high effects.
    k,m=C.shape
    r=len(q)
    n=m//r
    assert np.linalg.norm(C,2)<1+1.e-9
    block=C.reshape(k,r,n)
    X=block*np.sqrt(q)[None,:,None]
    E=X.conj().transpose(0,2,1)@X
    A=E.sum(axis=0)
    p=np.linalg.eigvalsh(A)[0]
    assert p>1.e-12
    values=eigvalsh(E[-1],A)
    w=np.clip(np.ptp(values),0.,1.)
    # If both ranks are below n, positivity and invertibility of A force
    # eigenvalues 0 and 1. Treat this endpoint exactly before taking sqrt(1-w).
    if r<n:
        assert abs(w-1)<1.e-8
        w=1.
    assert p<=ceiling(n,w)+1.e-8,(n,r,p,w,values,ceiling(n,w))
    # Direct check on normalized complex probes against the generalized spectrum.
    for _ in range(5):
        u=rng.normal(size=n)+1j*rng.normal(size=n)
        u/=np.linalg.norm(u)
        pop=np.diag(C@np.kron(np.diag(q),np.outer(u,u.conj()))@C.conj().T).real
        t=pop[-1]/sum(pop)
        assert values[0]-1.e-8<=t<=values[-1]+1.e-8
    # Flatten the click effect and compare majorization and trace-root bounds.
    e,V=np.linalg.eigh(A)
    Y=X@((V*np.sqrt(p/e))@V.conj().T)
    R=(Y@Y.conj().transpose(0,2,1)).sum(axis=0)
    eig=np.linalg.eigvalsh(R)[::-1]
    z=p*(1+values[::-1]-values)
    h=max(n,r)
    assert min(np.cumsum(np.pad(z,(0,h-n))-np.pad(eig,(0,h-r))))>=-1.e-8
    assert np.sqrt(np.maximum(0,eig)).sum()<=np.sqrt(2)+1.e-7
    return p,w

def attain(n,t):
    # Make two orthogonal rows without using the formula for the bound.
    z=np.r_[np.full(n//2,(1+t)/2),np.full(n//2,(1-t)/2)]
    X=np.array([np.roll(np.diag(np.sqrt(1-z)),n//2,axis=0),np.diag(np.sqrt(z))])
    q=np.sqrt(np.sum(abs(X)**2,axis=(0,2)))
    keep=q>1.e-14
    q=q[keep]/sum(q)
    C=(X[:,keep,:]/np.sqrt(q)[None,:,None]).reshape(2,-1)
    C/=np.linalg.norm(C,2)
    return C,q

for n in (2,4,6,8):
    for t in np.linspace(0,1,101):
        C,q=attain(n,t)
        p,w=check(C,q)
        assert abs(w-t)<1.e-8 and abs(ceiling(n,t)-p)<1.e-8
        assert np.linalg.norm(C@C.T-np.eye(2))<1.e-8
        if n==4 and t in (0.,.6,1.):
            M=np.zeros((C.shape[1]+2,)*2)
            M[-2:,:-2]=C
            M[:-2,-2:]=C.T
            U=expm(-1j*np.pi/2*M)
            assert np.linalg.norm(U[-2:,:-2]+1j*C)<1.e-9
        data.append(dict(N=n,spread=w,attained=p,limit=ceiling(n,t),ready_rank=len(q)))
for n in [2,3,4,5,6,8]:
    ratios=[]
    for j in range(300):
        r=int(rng.integers((n+1)//2,n+4))
        q=rng.uniform(.05,1.,r)
        q/=sum(q)
        U=np.linalg.qr(rng.normal(size=(r*n,2))+1j*rng.normal(size=(r*n,2)))[0]
        C=U.conj().T
        if j%2: C[0]*=.4
        p,w=check(C,q)
        ratios.append(p/ceiling(n,w))
    tests.append(dict(N=n,cases=len(ratios),max_fraction=max(ratios)))
# The 0.75 trial does not separate the two bounds. Keep that result.
for t in (.75,.73):
    a=np.array([0.,t,t,t])
    independent=min(1/sum(np.sqrt(b))**2 for b in (a,1-a))
    print(t,"separate cap",independent,"joint cap",ceiling(4,t))
    if t==.73: assert independent>.15>ceiling(4,t)
# Three accepted rows with equal weights and complementary energies.
C=np.array([np.diag((1j)**(j*np.arange(4))).ravel()/2 for j in range(3)])
assert np.linalg.norm(C@C.conj().T-np.eye(3))<1.e-10
G=C.reshape(3,4,4)/2
E=G.conj().transpose(0,2,1)@G
assert np.allclose(E,np.eye(4)[None,:,:]/16)
assert np.allclose(E[0]-E[2],0.)
print("three directions",np.trace(E.sum(axis=0)).real/4)
factor=1+6*np.sqrt(2)
# Independently reconstruct all vertices of the sixteen-rate error box.
from itertools import combinations
errmax=0.
for i in range(0,2**16,2048):
    signs=2*((np.arange(i,i+2048)[:,None]>>np.arange(16))&1)-1
    M=np.zeros((len(signs),4,4),complex)
    for j in range(4):
        M[:,j,j]=signs[:,j]
    for j,(a,b) in enumerate(combinations(range(4),2)):
        c=(signs[:,a]+signs[:,b])/2
        M[:,a,b]=signs[:,4+2*j]-c-1j*(signs[:,5+2*j]-c)
        M[:,b,a]=M[:,a,b].conj()
    errmax=max(errmax,np.linalg.norm(M,axis=(1,2)).max())
assert abs(errmax-10)<1.e-9
for e in np.linspace(0,.006,121):
    p=3/16-e*factor
    oldwidth=8*e*factor/p
    width=40*np.sqrt(2)*e/p
    gap=width/np.sqrt(1-(4/(16*p)-1)**2) if p>1/8 else None
    oldgap=oldwidth/np.sqrt(1-(4/(16*p)-1)**2) if p>1/8 else None
    if abs(e-.002)<1.e-9: print("nominal",p,width,gap,oldgap)
    examples.append(dict(error=e,acceptance_lower=p,mean_width=width,gap_bound=gap,row_gap=oldgap))
print("risk",64*np.exp(-18))
save("range-data",data)
save("range-tests",tests)
save("range-probes",examples)
fig,(a,b)=figure("range","How much variation can the mean conceal?",size=(9.9,3.8))
x=np.linspace(0,1,501)
a.plot(x,[ceiling(4,t) for t in x],color=blue,label="Two directions")
a.fill_between(x,0,[ceiling(4,t) for t in x],color=blue,alpha=.1)
a.scatter([0],[3/16],marker="X",color=orange,label="Three directions",zorder=4)
a.axhline(1/8,color=gray,ls='--',lw=1.)
a.set(xlabel="Range of conditional mean / payment gap",ylabel="Minimum acceptance",ylim=(0,.27),
      title="Four incident modes")
a.legend(fontsize=8,loc="lower right")
b.plot([c['error'] for c in examples],[c['gap_bound'] for c in examples],color=blue,label='Spectral spread')
b.plot([c['error'] for c in examples],[c['row_gap'] for c in examples],color=gray,ls='-.',label='Row estimate')
b.axhline(1,color=orange,ls="--",label="Gap of one energy unit")
b.axvline(.002,color=gray,lw=1,ls=':')
b.set(xlabel="Acceptance error per probe",ylabel="Upper bound in units of Δ",ylim=(0,3.1),
      title="Illustrative 16-probe calibration")
b.legend(fontsize=8)
finish(fig,"range")
