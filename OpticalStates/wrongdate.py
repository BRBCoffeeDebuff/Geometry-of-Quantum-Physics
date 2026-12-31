"""Repeated blank projection, fallible immutable readout and a returning amplitude."""
import numpy as np
from scipy.linalg import schur
from common import save


def step(N,kind):
    # Space = N silent basis states and N orthogonal first-reading slots.
    # Each slot may feed straight back into silence at the next visit.
    if kind=="random":
        rng=np.random.default_rng(5930+N)
        A=rng.normal(size=(2*N,2*N))+1j*rng.normal(size=(2*N,2*N))
        U=np.linalg.qr(A)[0]
        v=np.eye(2*N,dtype=complex)[:,0]
    elif kind=="scalar":
        a=np.exp(-.5/N)
        b=np.sqrt(1-a*a)
        U=np.eye(2*N,dtype=complex)
        U[0,0],U[0,N],U[N,0],U[N,N]=a,-b,b,a
        U*=np.exp(-1j*np.arccos(a))
        v=np.eye(2*N,dtype=complex)[:,0]
    else:
        a=np.exp(-.5/N)
        b=np.sqrt(1-a*a)
        I=np.eye(N)
        W=np.roll(I,1,axis=0)
        U=np.block([[a*W,-b*W],[b*I,a*I]]).astype(complex)
        v=np.zeros(2*N,complex)
        v[0]=np.sqrt(kind)
        v[1]=np.sqrt(1-kind)
    return U,v


def run(N,kind):
    U,v=step(N,kind)
    T,Z=schur(U,output="complex")
    angle=(-np.angle(np.diag(T)))%(2*np.pi)
    angle[abs(np.diag(T)-1)<1.e-10]=0.
    cost=angle@(abs(Z.conj().T@v)**2)
    x=v.copy()
    raw=v.copy()
    live=[x[:N]]
    uncut=[v@v.conj()]
    hits=[]
    for k in range(N):
        x=U@x
        hits.append(x[N:].copy())
        x[N:]=0
        live.append(x[:N].copy())
        raw=U@raw
        uncut.append(v.conj()@raw)
    live=np.array(live)
    hits=np.array(hits)
    cumulative=np.cumsum(np.sum(abs(hits)**2,axis=1))
    good=np.cumsum(abs(np.diag(hits))**2)
    error=max(0.,cumulative[-1]-good[-1])
    # Gram of an artificial history, stacked from fresh branches.
    gram=live.conj()@live.T
    for j in range(N):
        gram[j+1:,j+1:]+=hits[:N-j].conj()@hits[:N-j].T
    err=max(np.max(abs(gram[:-1,:-1]-gram[1:,1:])),abs(1-cumulative[-1]-np.linalg.norm(x)**2),
            abs(gram[0,1]-uncut[1]),np.max(abs(gram[0,1:]-uncut[1:])-
                                        np.sqrt(np.arange(1,N+1)*cumulative)))
    floor=max(0.,np.sqrt(good[-2])-np.sqrt(2*error))**2
    assert err<1.e-8 and cost>=floor-1.e-8
    if kind=="scalar" and N>=8:
        assert cost<cumulative[-2]
    return dict(N=N,model=kind,angle=cost,success=good[-1],early_good=good[-2],
                wrong=error,silent=1-cumulative[-1],two_tick=floor,
                unobserved_change=np.max(abs(gram[0]-uncut)),identity=err,
                dishonest_external=cumulative[-2] if kind=="scalar" else 0.)


D=[run(n,k) for n in (4,8,16,32,64) for k in ("scalar","random",0.,.7,.95,1.)]
save("wrongdate-data",D)
print(len(D),max(d["identity"] for d in D))
for d in D:
    if d["N"]==32 and d["model"] in ("scalar",.95):
        print(d)
# A conservative smooth-window inequality for prescribed first-date masses.
R=[]
for n in (256,4096,65536,2**20,2**24,2**28):
    t=np.arange(1,int(n**.4)+1)
    early=-np.expm1(-t/n)
    penalty=np.cumsum(2*np.sqrt(early/t))
    q=-np.expm1(-1.)
    for c in (1.,.95,.7):
        for m in (int(n**.2),int(n**.3),int(n**.4)):
            k=(m+1)//2
            d=c*(-np.expm1(-(n-m+1)/n))
            rough=(4*np.pi/3)*(k*(2*k*k+1)/3)**(-.25)
            lam=np.geomspace(.001,1.e5,2048)
            value=d*2*np.pi/np.log1p(2*np.pi/lam)-lam*q
            R.append(dict(N=n,correct=c,m=m,smooth=rough,early=penalty[m-2],
                          penalty_parameter=lam[value.argmax()],raw=value.max(),
                          lower=max(0.,value.max()-rough-penalty[m-2])))
save("wrongdate-scales",R)
