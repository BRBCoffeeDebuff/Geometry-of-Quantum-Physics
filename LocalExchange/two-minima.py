"""Coupling angles at fixed accepting dimension, including the preparation."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import expm,svdvals,eigvalsh
rng=np.random.default_rng(617571)
data,tests,models=[],[],[]
def unitary(n):
    z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    return np.linalg.qr(z)[0]
def test(C,q,E):
    k,m=C.shape
    n=m//len(q)
    H=C.reshape(k,len(q),n)*np.sqrt(q)[None,:,None]
    A=H.conj().transpose(0,2,1)@H
    G=sum(A)
    vals=np.linalg.eigvalsh(G)
    p=max(0,vals[0])
    t=svdvals(C)
    assert max(t)<1.+1.e-8
    # Use sines for the block, explicit known endpoints for unit singular values.
    t[np.abs(1-t)<1.e-13]=1.
    angles=np.arcsin(t)
    assert min(np.cumsum(t)-np.cumsum(np.sqrt(np.maximum(vals[::-1][:k],0))))>=-1.e-8
    assert t.sum()>=sum(np.sqrt(np.maximum(vals,0)))-1.e-7
    floor=k*np.arcsin(min(1.,n*np.sqrt(p)/k))
    assert angles.sum()+1.e-8>=floor
    W=np.tensordot(E,A,axes=1)
    M=eigvalsh(W,G) if p>1.e-11 else None
    return p,angles.sum(),floor,M,G

for k in (1,2,3,4):
    for r in [1,2,3,4]:
        n=k*r
        q=np.ones(r)/r
        V=unitary(n).reshape(r,k,n)
        base=np.hstack([v/np.sqrt(r) for v in V])
        assert np.linalg.norm(base@base.conj().T-np.eye(k))<1.e-10
        fees=np.linspace(1,3,k)
        for alpha in (.21,.5,.73,1.):
            C=alpha*base
            p,cost,low,means,G=test(C,q,fees)
            assert np.linalg.norm(G-np.eye(n)*(alpha/r)**2)<1.e-8
            assert abs(cost-k*np.arcsin(alpha))<1.e-8
            assert np.max(abs(means-np.repeat(fees,r)))<1.e-8
            # Integrate the constant crossing block for time one.
            left=base.shape[1]
            H=np.zeros((left+k,)*2,complex)
            H[left:,:left]=np.arcsin(alpha)*base
            H[:left,left:]=H[left:,:left].conj().T
            U=expm(-1j*H)
            assert np.linalg.norm(U[left:,:left]+1j*C)<1.e-8
            angles=np.arccos(np.clip(svdvals(U[left:,left:]),0,1))
            assert abs(angles.sum()-cost)<1.e-8
            # Stripped of a common amplitude, the output contains a full basis.
            R=H[left:,:left].reshape(k,r,n).transpose(1,0,2).reshape(n,n)
            assert np.linalg.matrix_rank(R)==n
            data.append(dict(n=n,k=k,r=r,minimum=p,cost=cost,ideal=k*np.arcsin(alpha),
                             energy_range=np.ptp(means)))
        if r>1:
            biased=.8*q+.2*np.eye(r)[0]
            p,cost,low,means,G=test(base*.66,biased,fees)
            assert cost>low+1.e-7
        if k>1:
            C=base*np.linspace(.38,.73,k)[:,None]
            p,cost,low,means,G=test(C,q,fees)
            assert cost>low+1.e-7
# Test nondivisible dimensions and nonisometric restrictions.
for n,k in [(3,2),(5,2),(5,3),(4,2),(6,3),(8,4)]:
    r=(n+k-1)//k
    best=np.inf
    for _ in range(180):
        C=unitary(n*r)[:k,:]*rng.uniform(.2,.99,k)[:,None]
        q=rng.dirichlet(np.ones(r))
        p,cost,low,means,G=test(C,q,np.linspace(1,3,k))
        best=min(best,cost-low)
        assert cost>low
    tests.append(dict(n=n,k=k,ready=r,cases=180,smallest_gap=best))

def record(name,C,q,E):
    p,cost,low,m,G=test(C,q,E)
    A=C.reshape(len(E),len(q),4)*np.sqrt(q)[None,:,None]
    joint=np.sum(abs(A)**2,axis=(1,2))/4
    off=joint[abs(np.array(E)-2)>.5].sum()
    models.append(dict(name=name,p=p,angle=cost,floor=low,ready=len(q),
                       k=len(E),low=m.min(),high=m.max(),off=off))
    print(name,p,cost,low,m.min(),m.max(),off)
V=np.eye(4).reshape(2,2,4)
C=np.hstack([v*.5 for v in V])
record("two ready fixed",C,[.5,.5],[2,2])
record("two ready varied",C,[.5,.5],[1,3])
W=np.array([np.diag(1j**(j*np.arange(4))).ravel()/2 for j in range(2)])
record("four ready split",W,np.ones(4)/4,[1,3])
record("four ready fixed",W,np.ones(4)/4,[2,2])
record("pure fixed",np.eye(4)/np.sqrt(8),[1.],[2]*4)
save("two-minima-data",data)
save("two-minima-tests",tests)
save("two-minima-models",models)
fig,(a,b)=figure("two-minima","The cheapest crossing depends on which states are available",size=(10.4,3.85))
for k,color in [(1,gray),(2,blue),(4,green)]:
    x=np.linspace(0,(k/4)**2,401)
    a.plot(x,k*np.arcsin(np.clip(4*np.sqrt(x)/k,0,1)),color=color,label=f"{k} accepted")
a.set(xlim=(0,.3),ylim=(0,3.4),xlabel="Minimum acceptance",ylabel="Integrated coupling in radians",
      title="Four incoming modes")
a.legend(fontsize=8)
for j,i in enumerate([4,0,2]):
    m=models[i]
    b.bar(j,m['angle'],width=.56,color=[green,blue,orange][j])
    b.text(j,m['angle']+.06,"%.3f"%m['angle'],ha="center",fontsize=9)
b.set(xticks=[0,1,2],xticklabels=["4 accepted\n1 ready","2 accepted\n2 ready","2 accepted\n4 ready"],
      ylim=(0,3.65),ylabel="Minimum angle in radians",title="Same rate of one in eight")
finish(fig,"two-minima")
