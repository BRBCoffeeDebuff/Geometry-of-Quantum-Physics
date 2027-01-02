"""A universal ceiling on a uniform acceptance floor with hidden fluctuations."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.optimize import linprog
from scipy.linalg import expm
rng=np.random.default_rng(618620)
data,tests,controls=[],[],[]

def response(C,q):
    k=len(C)
    H=C.reshape(k,len(q),-1)*np.sqrt(q)[None,:,None]
    return H.conj().transpose(0,2,1)@H

def build(k,h,l):
    # k-2 blocks of h columns for the middle level, last l divided
    # equally between the low and high rows. Ready weights from block sizes.
    n=(k-2)*h+l
    q=np.repeat([h,l-h],[h,l-h]).astype(float)
    q/=q.sum()
    T=np.zeros((k,l,n))
    for a in range(1,k-1):
        T[a,:h,(a-1)*h:a*h]=np.eye(h)
    T[0,:,-l:]=np.eye(l)/np.sqrt(2)
    T[-1,:,-l:]=np.roll(np.eye(l),1,axis=0)/np.sqrt(2)
    C=(T/np.sqrt(q)[None,:,None]).reshape(k,-1)
    C/=np.linalg.norm(C,2)
    return C,q,n

for k in [2,3,4,5,6]:
    for c in (1,2,3):
        h,l=(k-1)*c,k*c
        C,q,n=build(k,h,l)
        E=response(C,q)
        M=np.full(k,2.)
        M[[0,-1]]=[1,3]
        R=4-M
        assert np.linalg.norm(C@C.T-np.eye(k))<1.e-9
        G=E.sum(axis=0)
        floor=np.linalg.eigvalsh(G)[0]
        assert np.linalg.norm(G-floor*np.eye(n))<1.e-9
        assert np.linalg.norm(np.tensordot(M-2,E,axes=1))<1.e-9
        assert np.linalg.norm(np.tensordot(R+M,E,axes=1)-4*G)<1.e-9
        assert abs(floor*n*n-((k-1)**2+1))<1.e-8
        assert (k-1)**2<n*n*floor
        extremes=np.trace(E[0]+E[-1])/n
        # A receiver with the same rows but all meter energies equal to two.
        flat_m=np.full(k,2.)
        assert np.linalg.norm(np.tensordot(flat_m-M,E,axes=1))<1.e-9
        if c==1:
            U=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
            assert np.linalg.norm(U.conj().T@G@U-floor*np.eye(n))<1.e-9
            # Complete the isometry by leaving its orthogonal complement unchanged.
            for _ in range(5):
                v=rng.normal(size=n)+1j*rng.normal(size=n)
                v/=np.linalg.norm(v)
                state=np.kron(np.diag(np.sqrt(q)),v[:,None])
                accepted=C@state
                failed=state-C.T@accepted
                pop=np.sum(abs(accepted)**2,axis=1)
                assert abs(sum(pop)+np.linalg.norm(failed)**2-1)<1.e-9
                assert abs(sum(pop)-floor)<1.e-9 and abs(pop@(M-2))<1.e-9
            if k<=4:
                H=np.zeros((k+l*n,k+l*n))
                H[-k:,:-k]=C
                H[:-k,-k:]=C.T
                A=expm(-1j*np.pi/2*H)[-k:,:-k]
                assert np.linalg.norm(A+1j*C)<1.e-9
            if k==3:
                over_inputs=np.trace(E,axis1=1,axis2=2)/n
                # Unbalanced energies or ready weights break at least one premise.
                for label,weight,levels in [('normal',q,M),('bias',np.array([.6,.3,.1]),M),
                         ('asymmetric',q,np.array([1.,2.,3.5])),('unused',q,M)]:
                    D=C.copy()
                    if label=='unused': D[0]=0.
                    F=response(D,weight)
                    g=F.sum(axis=0)
                    m=np.tensordot(levels,F,axes=1)
                    means=np.diag(m)/np.diag(g)
                    controls.append(dict(case=label,minimum=np.linalg.eigvalsh(g)[0],
                                    mean_range=np.ptp(means),off_rate=np.trace(F[0]+F[-1])/n))
        data.append(dict(k=k,N=n,ready=l,minimum=floor,scaled=floor*n*n,off=extremes,
                         maximum_unrestricted=k*k/n**2))
    # Independent no-fluctuation cap, input dimension divisible by k.
    n=k*((k-1)**2+1)
    r=n//k
    W=np.zeros((k,r,n))
    for j in range(n): W[j%k,j//k,j]=1/np.sqrt(r)
    E=response(W.reshape(k,-1),np.ones(r)/r)
    assert np.linalg.norm(sum(E)-np.eye(n)*(k/n)**2)<1.e-9
    assert np.linalg.eigvalsh(sum(E))[0]*n*n>(k-1)**2+1

def fill(q,b,m):
    # At most m of each label at weighted cost b.
    return m*np.clip((b/m-np.r_[0,np.cumsum(1/q)[:-1]])*q,0,1).sum()
def lp(q,b,m):
    result=linprog(-np.ones(len(q)),A_ub=[1/q],b_ub=[b],bounds=(0,m),method="highs")
    assert result.success
    return -result.fun
for k in [2,3,4,5,6]:
    worst=0.
    ratio=0.
    for _ in range(80):
        q=np.sort(rng.uniform(.08,1.,rng.integers(2,18)))[::-1]
        q/=q.sum()
        b=rng.uniform(.8,1.2*np.sum(1/q))
        w=rng.uniform()
        left=rng.uniform(w,1)
        right=1+w-left
        cap=(k-1)**2+1+2*(k-1)*w
        mass=0.
        for m,cnt in [(1,k-2),(left,1),(right,1)]:
            f=lp(q,b,m)
            worst=max(worst,abs(f-fill(q,b,m)))
            mass+=cnt*f
        ratio=max(ratio,mass**2/(cap*b))
        assert ratio<=1+1.e-8
    assert worst<1.e-8
    tests.append(dict(k=k,trials=80,largest_ratio=ratio,max_lp_error=worst))
print(controls,tests[-1])
save("capacity-data",data)
save("capacity-tests",tests)
save("capacity-controls",controls)
fig,(a,b)=figure("capacity","A constant mean limits how efficiently a small receiver can vary its payments",size=(10.5,4))
k=np.arange(2,11)
a.plot(k,np.ones(len(k)),ls='--',color=gray,label="Unrestricted ceiling")
a.fill_between(k,(k-1)**2/k**2,((k-1)**2+1)/k**2,color=blue,alpha=.19,label="Gap between ceilings")
a.plot(k,((k-1)**2+1)/k**2,'o-',color=blue,label="Variable payment ceiling")
a.plot(k,(k-1)**2/k**2,ls=':',color=orange,label="One fewer state, upper bound")
a.set(xlabel="Accepted physical dimension",ylabel="Fraction of unrestricted ceiling",ylim=(.2,1.05),
      title="Every incident mode succeeds at least p")
a.legend(fontsize=7.6,loc="lower right")
labels=['Low','Middle','High']
b.bar(np.arange(3)-.16,over_inputs,color=orange,width=.32,label="Variable")
b.bar(np.arange(3)+.16,[0.,sum(over_inputs),0.],color=blue,width=.32,label="Fixed")
b.set(xticks=np.arange(3),xticklabels=labels,xlabel="Meter payment",ylabel="Joint probability per launch",
      title="Five modes, three accepted directions",ylim=(0,.24))
b.legend(fontsize=8)
finish(fig,"capacity")
