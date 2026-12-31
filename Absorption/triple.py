"""30M. Rotating both occupied paths before two threshold detectors."""
from math import pi,exp,sqrt
import numpy as np
from scipy.optimize import linprog
from common import save

SEED=3001301
TOL=1.e-9
NS=(0,1,2,3,4,5,6,7,10)
EFF=(0.,.2,.5,.8,1.,.37)
P=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])
I=np.eye(2)
T=np.array([[1,1j,0],[0,0,sqrt(2)],[-1,1j,0]])/sqrt(2)


def settings():
    axes=np.eye(3)
    for name,v,p in (
        ("one",axes[[2]],[1.]),
        ("two",axes[[2,0]],[.5,.5]),
        ("cartesian",axes,[1/3]*3),
        ("weighted",axes,[.5,.3,.2]),
        ("tilted",[[0,0,1],[1,0,0],[1,2,3]],[.31,.22,.47]),
        ("tetrahedron",[[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]],[.25]*4)):
        v=np.asarray(v,float)
        yield name,v/np.linalg.norm(v,axis=1)[:,None],np.array(p)


def rotate(axis,n):
    # Build the many-boson matrix by applying each input creation operator.
    G=np.tensordot(axis,P,axes=1)
    _,V=np.linalg.eigh(G)
    U=V[:,::-1].conj().T
    H=np.zeros((n+1,n+1),complex)
    for a in range(n+1):
        v=np.ones(1,complex)
        for j,num in enumerate((a,n-a)):
            for m in range(num):
                r=np.arange(len(v))
                left=np.r_[0.,v*U[0,j]*np.sqrt(r+1)]
                right=np.r_[v*U[1,j]*np.sqrt(len(v)-r),0.]
                v=(left+right)/sqrt(m+1)
        H[:,a]=v
    assert np.max(abs(H.conj().T@H-np.eye(n+1)))<TOL
    return H


def counts(axes,weights,n,eta):
    k=np.arange(n+1)
    a,b=(1-eta)**k,(1-eta)**(n-k)
    q=np.array([a*b,a*(1-b),(1-a)*b,(1-a)*(1-b)])
    response=np.zeros((4,n+1,n+1),complex)
    for axis,weight in zip(axes,weights):
        H=rotate(axis,n)
        response+=weight*(H.conj().T@(q[:,:,None]*H))
    assert np.max(abs(response.sum(axis=0)-np.eye(n+1)))<TOL
    assert np.min(np.linalg.eigvalsh(response))>-TOL
    return response


def labeled_pair(axes,weights):
    # Two different internal tags. No symmetrization of the path labels.
    C=np.zeros((4,4),complex)
    for u,p in zip(axes,weights):
        g=np.tensordot(u,P,axes=1)
        a,b=(I+g)/2,(I-g)/2
        C+=p*(np.kron(a,b)+np.kron(b,a))
    return np.linalg.eigvalsh(C)


def sectors():
    data=[]
    for name,axes,w in settings():
        M=(axes.T*w)@axes
        m=max(0.,np.linalg.eigvalsh(M)[0])
        tagged=labeled_pair(axes,w)
        assert max(abs(tagged-np.r_[np.linalg.eigvalsh(M),1.]))<TOL
        for eta in EFF:
            prev=0.
            for n in NS:
                R=counts(axes,w,n,eta)
                q=1-(1-eta)**n
                one=n*eta*(1-eta)**(n-1) if n else 0.
                val=np.linalg.eigvalsh(R[-1])
                assert val[0]>=prev-TOL and val[0]>=m*(q-one)-TOL
                if n==2:
                    assert np.max(abs(T.conj().T@R[-1]@T-eta**2*M))<TOL
                assert np.max(abs(R[0]-(1-q)*np.eye(n+1)))<TOL
                prev=val[0]
                data.append(dict(axes=name,n=n,eta=eta,m=m,held=int(n in (7,10) or
                                 eta==.37 or name in ("tilted","tetrahedron")),
                                 any_hit=q,min_both=val[0],max_both=val[-1],
                                 selected_pair_floor=m*eta**2 if n>=2 else 0.,
                                 survival_floor=m*(q-one),tag_pair_min=tagged[0]*eta**2))
    save("triple-data",data)


def infer():
    # Discrete extreme points in n<=10. Each n contributes its least and most
    # coincident eigenstate. Match both observed totals without using the formula.
    rows=[]
    for name,axes,w in settings():
        m=np.linalg.eigvalsh((axes.T*w)@axes)[0]
        if m<1.e-9:
            continue
        v=T@np.linalg.eigh((axes.T*w)@axes)[1][:,0]
        for eta in EFF[1:]:
            cols=[]
            probes=[]
            for n in range(11):
                R=counts(axes,w,n,eta)
                if n<=2:
                    state=v if n==2 else np.eye(n+1)[-1]
                    probes.append(np.einsum("i,kij,j->k",state.conj(),R,state).real)
                vals=np.linalg.eigvalsh(R[-1])
                for d in (vals[0],vals[-1]):
                    cols.append([1,1-R[0,0,0].real,d,float(n==1)])
            C=np.array(cols).T
            for a,b,c in ((.05,.92,.03),(.42,.4,.18),(0.,0.,1.),(0.,1.,0.)):
                freqs=np.array([a,b,c])@probes
                q,d=1-freqs[0],freqs[-1]
                predicted=(q-d*(2-eta)/(m*eta))/eta
                ans=linprog(C[-1],A_eq=C[:3],b_eq=[1,q,d],bounds=(0,None),method="highs")
                assert ans.success and abs(ans.fun-predicted)<1.e-6 and abs(predicted-b)<TOL
                rows.append(dict(axes=name,eta=eta,vacuum=a,one=b,two=c,neither=freqs[0],
                                 B_only=freqs[1],A_only=freqs[2],both=d,
                                 lower=predicted,optimized=ans.fun))
    save("triple-infer",rows)


def envelope(s):
    return s if s>=2/3 else (2-s)**2/(8*(1-s))


def unknown():
    # Maximize the one-survivor fraction over a dense efficiency grid, then
    # compare to the score of an explicit one and two photon mixture.
    e=np.linspace(0.,1.,10001)
    f=np.maximum.reduce([n*e*(1-e)**(n-1) for n in range(2,50)])
    _,axes,w=list(settings())[2]
    rows=[]
    for s in (0.,.1,.25,.5,.6,.63,2/3,.7,.9,1.):
        g=s*e+(1-s)*f
        i=np.argmax(g)
        best=(2-s)/(4*(1-s)) if s<2/3 else 1.
        direct=sum(x*counts(axes,w,n,best)[:,-1,-1].real for x,n in ((s,1),(1-s,2)))
        value=1-direct[0]-3*direct[-1]
        assert abs(value-envelope(s))<TOL and abs(g[i]-value)<1.e-6
        rows.append(dict(single=s,optimal_eta=best,grid_eta=e[i],envelope=envelope(s),
                         grid=g[i],score=value))
    save("triple-loss",rows)


def breaks():
    rows=[]
    for name,axes,w in settings():
        R=counts(axes,w,2,1.)
        val,V=np.linalg.eigh(R[-1])
        for kind,state in (("evasive",V[:,0]),("first_path",np.array([0.,0.,1.]))):
            q=np.einsum("i,kij,j->k",state.conj(),R,state).real
            rows.append(dict(axes=name,case=kind,neither=q[0],B_only=q[1],A_only=q[2],both=q[3]))
    # With two different internal tags, only the first is visible. The second
    # photon is in a blind spectral band in B. Both always enter the apparatus.
    for name in ("blind_B","leaked_basis"):
        q=np.zeros(4)
        for axis in np.eye(3):
            U=rotate(axis,1)
            if name=="blind_B":
                # Two distinguishable photons enter paths A and B. Tag 2 is invisible.
                q+=np.r_[0.,abs(U[:,1])**2,0.]/3
            else:
                V=rotate(axis,2)
                v=V.conj().T[:,2]
                a=abs(V@v)**2
                q+=np.r_[0.,a[0],a[2],a[1]]/3
        assert abs(q[3])<TOL and abs(q.sum()-1)<TOL
        rows.append(dict(axes="cartesian",case=name,neither=q[0],B_only=q[1],A_only=q[2],both=q[3]))
    save("triple-break",rows)


def design():
    N,k=65536,45000
    p,q=.8*.8+.005,.8*.92-.005
    size=exp(-2*(k-N*p)**2/(N*4.5**2))
    miss=exp(-2*(N*q-k)**2/(N*4.5**2))
    assert p<k/N<q and size<.01 and miss<.05
    rng=np.random.default_rng(SEED)
    rows=[]
    for tag,mean in (("null",p),("design",q)):
        totals=4.5*rng.binomial(N,(mean+3.5)/4.5,50000)-3.5*N
        rows.append(dict(case=tag,N=N,cutoff=k,bias=.005,adverse=mean,size=size,
                         power=1-miss,replications=len(totals),endpoint_hit=np.mean(totals>=k)))
    save("triple-cost",rows)


if __name__=="__main__":
    sectors()
    infer()
    unknown()
    breaks()
    design()
