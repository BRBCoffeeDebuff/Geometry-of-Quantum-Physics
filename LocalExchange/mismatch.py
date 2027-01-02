"""No matching premise. Direct Born tables, partial transpose, and broken controls."""
from math import comb
from scipy.linalg import expm
from common import np,save,figure,finish,blue,orange,green
rng=np.random.default_rng(1983)
rows,tests=[],[]

def weight(k):
    return (comb(k*k,(k*k-k)//2)/2**(k*k))**2

def effect(n,a,m):
    j=np.arange(n+1)
    U=np.diag(np.sqrt(j[1:]*(n+1-j[1:])),1)
    U=expm((U-U.T)*np.pi/4)
    V=np.exp(2j*np.pi*np.outer(np.arange(m)/m,j))
    Z=U.T@(((1-a)**j)[:,None]*U)
    return Z*V[:,:,None]*V[:,None,:].conj()

def check(R,n,l,a,b,m,k):
    A,B=effect(n,a,m),effect(l,b,m)
    S=R.reshape(n+1,l+1,n+1,l+1)
    p=np.einsum("iajb,xji,yba->xy",S,A,B,optimize=True).real
    assert p.min()>-1e-11 and p.max()<1+1.e-11
    f=abs(np.fft.fft2(p)[k,k])/m**2
    single=abs(np.fft.fft(p[:,0])[k])/m
    neg=-np.minimum(np.linalg.eigvalsh(S.transpose(0,3,2,1).reshape(R.shape)),0).sum()
    e=1.
    if n==l:
        e=1-np.trace(R.diagonal().reshape(n+1,n+1)).real
    return f/weight(k),single/weight(k),max(e,0.),neg

def pure(v):
    v=v.reshape(-1)/np.linalg.norm(v)
    return np.outer(v,v.conj())

def rand(n):
    return rng.normal(size=n)+1j*rng.normal(size=n)

for n,l in [(1,1),(1,3),(2,2),(3,4),(4,4),(6,6)]:
    for k in range(1,min(n,l,2)+1):
        for a,b in ((1.,1.),(.67,.93)):
            for model in ("product","random","near"):
                d=(n+1)*(l+1)
                for j in range(10):
                    if model=="product":
                        R=pure(np.kron(rand(n+1),rand(l+1)))
                    elif model=="random":
                        M=rand(d*3).reshape(d,3)
                        R=M@M.conj().T
                        R/=np.trace(R)
                    else:
                        V=np.eye(n+1,l+1)*rand(l+1)
                        R=pure(V+10**(-j/3)*rand(d).reshape(V.shape))
                    f,s,e,N=check(R,n,l,a,b,19,k)
                    assert f-1.5*e<=N+1.e-9
                    tests.append(dict(model=model,n=n,l=l,k=k,eta=a,rep=j,
                                      double=f,single=s,mismatch=e,negativity=N,bound=f-1.5*e))
for k in (1,2):
    n=k*k
    i=(n-k)//2
    V=np.zeros((n+1,n+1))
    V[i,i]=V[i+k,i+k]=1.
    R=pure(V)
    f,s,e,N=check(R,n,n,1.,1.,19,k)
    assert abs(f-N)<1.e-9
    bad,*_=check(R,n,n,1.,1.,2*k,k)
    assert abs(bad-2*N)<1.e-9
    tests.append(dict(model="aliased",n=n,l=n,k=k,eta=1.,rep=0,
                      double=bad,single=s,mismatch=e,negativity=N,bound=bad-1.5*e))

for t in np.linspace(0.,.5,101):
    state=np.kron([np.sqrt(1-t),np.sqrt(t)],[1.,0.])
    for model,R in (("one local superposition",pure(state)),("noisy Bell",
                    (1-t)*pure(np.eye(2))+t*np.diag([0.,.5,.5,0.]))):
        f,s,e,N=check(R,1,1,1.,1.,9,1)
        bound=f-1.5*e
        assert bound<N+1.e-12
        if model.startswith("one"):
            assert f<1.e-12 and abs(s-np.sqrt(t*(1-t)))<1.e-12
        else:
            assert abs(N-(.5-t))<1.e-12 and abs(f-(1-t)/2)<1.e-12
        rows.append(dict(model=model,mismatch=t,double=f,single=s,negativity=N,
                         lower=max(0.,bound),broken=max(0.,s-1.5*e)))
R=pure(np.ones(4))
P=np.diag([1.,0.,0.,1.])
assert abs(check(R,1,1,1.,1.,9,1)[-1])<1.e-12
assert abs(check(2*P@R@P,1,1,1.,1.,9,1)[-1]-.5)<1.e-12
save("mismatch-data",rows)
save("mismatch-tests",tests)
fig,(a,b)=figure("mismatch","A second phase dial protects against local interference")
for ax,model,title,series in [
    (a,"one local superposition","Product state",[("broken","Wrong one-dial estimate",orange),("lower","Two dials",blue)]),
    (b,"noisy Bell","Entangled pair with mismatches",[("negativity","Actual negativity",green),("lower","Two-dial lower bound",blue)])]:
    data=[s for s in rows if s["model"]==model]
    for key,label,col in series:
        ax.plot([s["mismatch"] for s in data],[s[key] for s in data],lw=2,color=col,label=label)
    ax.set_title(title,fontsize=10)
    ax.set_xlabel("Probability of a mismatch")
    ax.legend(fontsize=8)
a.set_ylabel("Estimated negativity")
finish(fig,"mismatch")
