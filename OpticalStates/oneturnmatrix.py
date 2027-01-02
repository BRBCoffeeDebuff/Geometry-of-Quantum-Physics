"""A degree-one time boundary, signed rows and an independent finite sea."""
import numpy as np
from common import save
rows=[]
p=.70


def drive(kind,arg,m,N):
    # Increasing angle is the positive z orientation. A prime below means
    # (1/i)d/dtheta, not an energy operator on a physical clock.
    th=2*np.pi*np.arange(N)/N
    z=np.exp(1j*th)
    U=np.tile(np.eye(m,dtype=complex),(N,1,1))
    G=np.zeros_like(U)
    U[:,0,0]=G[:,0,0]=z
    if kind in ("blank","reverse","double"):
        j=dict(blank=0,reverse=-1,double=2)[kind]
        U[:,0,0]=z**j
        G[:,0,0]=j*z**j
        if j==2:
            U[:,0,0]=U[:,1,1]=z
            G[:,0,0]=G[:,1,1]=z
    elif kind=="ripple":
        U[:,0,0]=z*np.exp(1j*arg*np.sin(2*th))
        G[:,0,0]=(1+2*arg*np.cos(2*th))*U[:,0,0]
    elif kind=="displaced":
        root=.32+.44j
        U[:,0,0]=(z-root)/(1-np.conj(root)*z)
        G[:,0,0]=z*(1-abs(root)**2)/(1-np.conj(root)*z)**2
    elif kind in ("tilt","spectator","many"):
        # A product of elementary time-varying lossless rotations.
        pairs={"tilt":[(0,1,1)],"spectator":[(1,2,1)],
               "many":[(0,2,1),(3,1,2),(2,4,2),(1,0,3),(5,3,1)]}[kind]
        for i,j,k in pairs:
            R=np.tile(np.eye(m,dtype=complex),(N,1,1))
            B=np.zeros_like(R)
            R[:,i,i]=R[:,j,j]=np.sqrt(1-arg)
            R[:,i,j]=-np.sqrt(arg)*z**(-k)
            R[:,j,i]=np.sqrt(arg)*z**k
            B[:,i,j]=-k*R[:,i,j]
            B[:,j,i]=k*R[:,j,i]
            G=B@U+R@G
            U=R@U
    L=np.eye(m,dtype=complex)
    L[:2,:2]=[[np.sqrt(p),-np.sqrt(1-p)],[np.sqrt(1-p),np.sqrt(p)]]
    if kind=="many":
        # Same orthogonal change of axes for all meshes.
        source=np.random.default_rng(55718)
        L=np.linalg.qr(source.normal(size=(m,m))+1j*source.normal(size=(m,m)))[0]
    return th,L@U,L@G


def distance(A):
    spec=np.linalg.eigvalsh(A)
    return (np.sum(abs(spec[:-1]))+abs(spec[-1]-1))/2


def finite(U,th,D):
    # Propagate each occupied incoming wave in time, project onto the window
    # [-D,D) and keep the lower buffer [-2D,-D) out of the measured modes.
    m=U.shape[1]
    idx=np.arange(-D,D)
    start=np.exp(1j*np.outer(th,np.arange(-2*D,0)))
    end=np.exp(-1j*np.outer(idx,th))/len(th)
    Y=(end@(U[:,:,:,None]*start[:,None,None,:]).reshape(len(th),-1))
    Y=Y.reshape(2*D,m,m,2*D).reshape(2*D*m,-1)
    Q=Y@Y.conj().T
    cut=D*m
    pos=Q[cut:,cut:]
    neg=Q[:cut,:cut]
    cross=Q[cut:,:cut]
    holes=np.eye(cut)-neg
    def channels(W):
        return np.trace(W.reshape(D,m,D,m),axis1=0,axis2=2)
    A=channels(pos)-channels(holes)
    prob=np.linalg.det(neg).real
    if prob>1e-9:
        cond=pos-cross@np.linalg.solve(neg,cross.conj().T)
        single=prob*channels(cond)
        miss=1-np.linalg.eigvalsh(single)[-1]
    else:
        miss=np.nan
    return A,(np.trace(holes)+np.trace(pos)).real,prob,miss


def study(kind,arg,m,mesh,depth):
    th,U,G=drive(kind,arg,m,mesh)
    check=np.mean(G@U.conj().transpose(0,2,1),axis=0)
    coeff=np.fft.fft(U,axis=0)/mesh
    n=np.fft.fftfreq(mesh)*mesh
    W=coeff@coeff.conj().transpose(0,2,1)
    A=np.einsum("n,nij->ij",n,W)
    cost=np.dot(abs(n),np.trace(W,axis1=1,axis2=2)).real
    turn=np.trace(A).real
    err=np.linalg.norm(A-check)
    unit=round(turn)==1
    ratio=distance(A) if unit else ""
    rec=dict(case=kind,arg=arg,m=m,mesh=mesh,depth=depth,turn=turn,cost=cost,
             port=A[0,0].real,smallest=np.linalg.eigvalsh(A)[0],distance=ratio,
             derivative_error=err,sea_error="",clean="",failure="")
    if depth>0:
        a,f,clean,miss=finite(U,th,depth)
        rec.update(sea_error=max(np.linalg.norm(a-A),abs(f-cost)),clean=clean,
                   failure=miss if unit else "")
        if mesh>=512 and depth>=32:
            assert rec["sea_error"]<1e-8 and err<1e-8
            if unit:
                assert miss<=cost-1+1e-8 and clean>=1-(cost-1)/2-1e-8
            if kind=="tilt":
                assert abs(miss-(2*arg-arg**2))<1e-8
    if unit and mesh>=512:
        assert ratio<=cost-1+1e-8
        if kind=="tilt" and arg<=.25:
            assert max(abs(cost-1-2*arg),abs(ratio-2*arg))<1e-8
        if kind=="displaced":
            assert abs(rec["port"]-p)<1e-8 and abs(cost-1)<1e-8
    rows.append(rec)


for kind,arg,m in [("base",0,2),("blank",0,2),("reverse",0,2),("double",0,2),
                   ("displaced",0,2),("tilt",.02,2),("spectator",.02,3),
                   ("ripple",.42,2),("many",.008,6)]:
    for mesh in [64,128,512,1024]:
        study(kind,arg,m,mesh,0)
    for depth in [4,8,16,32,48]:
        study(kind,arg,m,512,depth)
    print(kind,rows[-1]["cost"],rows[-1]["distance"],rows[-1]["failure"])
for arg in np.linspace(0,.25,51):
    for kind,m in [("tilt",2),("spectator",3)]:
        study(kind,arg,m,512,8)
save("oneturnmatrix-data",rows)
print(len(rows),"rows")
