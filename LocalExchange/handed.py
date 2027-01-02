"""Direct optical effects versus odd-subset Pauli triples. No assumed photon distribution."""
from itertools import product
from functools import reduce,lru_cache
from math import comb
from scipy.linalg import expm
from common import np,save,figure,finish,blue,orange,green
rng=np.random.default_rng(301204)
rows,tests=[],[]
I=np.eye(2)
pauli=[np.array([[0.,1.],[1.,0.]]),np.array([[0.,-1j],[1j,0.]]),np.diag([1.,-1.])]

@lru_cache(None)
def effects(n,a=1.,d=0.):
    j=np.arange(n+1)
    J=np.diag(np.sqrt(j[1:]*(n+1-j[1:])),1)
    R=expm((J.T-J)*np.pi/4)
    D=np.diag((1-d)*((1-a)**j-(1-a)**(n-j)))
    X=R@D@R.T
    Y=(1j**j)[:,None]*X*(-1j)**j
    return [X,Y,D],1-(1-d)**2*(1-a)**n

def subset(n,u):
    bits=list(product([0,1],repeat=n))
    H=np.array([[int(sum(b)==j)/np.sqrt(comb(n,j)) for j in range(n+1)] for b in bits])
    M=sum(reduce(np.kron,[u if r else I for r in b]) for b in bits if sum(b)%2)
    return H.T@M@H/(2**(n-1))

for n in range(1,7):
    E,_=effects(n)
    err=max(abs(E[j]-subset(n,u)).max() for j,u in enumerate(pauli))
    assert err<1.e-9
    tests.append(dict(case="subset",n=n,m=0,eta=1.,score=err,limit=1.e-9))

def witness(A,B,O):
    return sum(O[i,j]*np.kron(x,y) for i,x in enumerate(A) for j,y in enumerate(B))

def check(R,n,m,a,b,d,tag):
    A,ca=effects(n,a,d)
    B,cb=effects(m,b,d)
    p=ca*cb
    T=np.array([[np.trace(R@np.kron(x,y)).real for y in B] for x in A])
    bound=(np.linalg.svd(T,compute_uv=False).sum()-p)/4
    N=-np.minimum(np.linalg.eigvalsh(R.reshape(n+1,m+1,n+1,m+1).transpose(0,3,2,1)
                                     .reshape(R.shape)),0.).sum()
    assert bound<=N+1.e-9
    tests.append(dict(case=tag,n=n,m=m,eta=a,score=bound,limit=N))
    return bound,N

for n,m in ((0,3),(1,1),(2,1),(3,1),(4,4),(6,3),(9,5)):
    dim=(n+1)*(m+1)
    def rand(size):
        return rng.normal(size=size)+1j*rng.normal(size=size)
    for a,b,d in ((1.,1.,0.),(.78,.92,.0007)):
        for _ in range(8):
            for tag,V in (("product",np.kron(rand((n+1,1)),rand((m+1,1)))),
                          ("mixed",rand((dim,3)))):
                R=V@V.conj().T
                check(R/np.trace(R),n,m,a,b,d,tag)
            O=np.linalg.qr(rng.normal(size=(3,3)))[0]
            for sign in (1,-1):
                H=witness(effects(n,a,d)[0],effects(m,b,d)[0],sign*O)
                vec=np.linalg.eigh(H)[1][:,-1:]
                check(vec@vec.conj().T,n,m,a,b,d,"extreme"+str(sign))
for n in range(1,17):
    A,p=effects(n)
    for orientation,O in [("reflection",np.diag([1.,-1.,1.])),("rotation",np.eye(3))]:
        H=witness(A,pauli,O)
        eig,U=np.linalg.eigh(H)
        vec=U[:,-1:]
        R=vec@vec.conj().T
        z,N=check(R,n,1,1.,1.,0.,orientation)
        value=eig[-1]
        if n==1 and orientation=="reflection":
            assert abs(z-.5)<1e-12
        rows.append(dict(photons_A=n,photons_B=1,frame=orientation,maximum=value,
                         lower=(value-1)/4,actual=N))
print(rows[:6])
for h in np.linspace(0.,1.,41):
    v=np.array([np.sqrt(h),0.,0.,np.sqrt(1-h)])
    z,N=check(np.outer(v,v),1,1,1.,1.,0.,"pure qubits")
    assert abs(z-N)<1e-12
# A fixed product in z, but three dial labels all actually measure z.
R=np.diag([1.,0.,0.,0.])
fake=sum(np.trace(R@np.kron(pauli[2],pauli[2])) for _ in range(3))
assert fake==3.
tests.append(dict(case="invalid axes",n=1,m=1,eta=1.,score=(fake-1)/4,limit=0.))
save("handed-data",rows)
save("handed-tests",tests)
fig,(a,b)=figure("handed","One counter pair per side, many possible photon numbers")
for orient,label,col,ax in [("reflection","Reversed orientation",blue,a),("rotation","Same orientation",orange,b)]:
    data=[s for s in rows if s["frame"]==orient]
    ax.plot([s["photons_A"] for s in data],[s["maximum"] for s in data],"o-",ms=4,color=col)
    ax.axhline(1.,ls="--",color=green,label="Separable ceiling")
    ax.set_xlabel("Photons at A, with one photon at B")
    ax.set_title(label,fontsize=10)
    ax.set_xticks([1,4,8,12,16])
    ax.legend(fontsize=8)
a.set_ylabel("Largest sum of three correlations")
finish(fig,"handed")
