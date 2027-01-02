"""Degree two. Test boundary speeds against filled-level coincidence counts."""
import numpy as np
from common import save

pauli=[np.array([[1,1],[1,-1]])/np.sqrt(2),
       np.array([[1,-1j],[1,1j]])/np.sqrt(2),np.eye(2)]


def factor(z,a,v):
    P=np.outer(v,v.conj())
    den=1-np.conj(a)*z
    w=(z-a)/den
    g=z*(1-abs(a)**2)/den**2
    return np.eye(2)+(w-1)[:,None,None]*P,g[:,None,None]*P


def drive(a,b,t,N,eps):
    th=2*np.pi*np.arange(N)/N
    z=np.exp(1j*th)
    V,dV=factor(z,a,np.array([1.,0.]))
    W,dW=factor(z,b,np.array([np.sqrt(t),np.sqrt(1-t)*np.exp(.73j)]))
    U=V@W
    dU=dV@W+V@dW
    if eps:
        ph=np.exp(1j*eps*np.sin(3*th))
        dU[:,0,:]=(dU[:,0,:]+(3*eps*np.cos(3*th))[:,None]*U[:,0,:])*ph[:,None]
        U[:,0,:]*=ph[:,None]
    return th,U,dU


def measure(th,U,L):
    # Occupied waves in the time representation, projected onto [-L,L).
    start=np.exp(1j*np.outer(th,np.arange(-2*L,0)))
    end=np.exp(-1j*np.outer(np.arange(-L,L),th))/len(th)
    y=end@(U[:,:,:,None]*start[:,None,None,:]).reshape(len(th),-1)
    y=y.reshape(2*L,2,2,2*L).reshape(4*L,-1)
    Q=y@y.conj().T
    neg=Q[:2*L,:2*L]
    pos=Q[2*L:,2*L:]
    cross=Q[2*L:,:2*L]
    cond=pos-cross@np.linalg.solve(neg,cross.conj().T)
    clean=np.linalg.det(neg).real
    values=[]
    for R in pauli:
        T=np.kron(np.eye(L),R)
        M=T@cond@T.conj().T
        pairs=np.trace(M[::2,::2]).real*np.trace(M[1::2,1::2]).real
        pairs-=np.linalg.norm(M[::2,1::2])**2
        values.append(clean*pairs)
    count=np.trace(pos).real+2*L-np.trace(neg).real
    return values,count,clean


rows=[]
def trial(case,a,b,t,N,L,eps=0,phi=0):
    th,U,dU=drive(a,b,t,N,eps)
    speed=dU@U.conj().transpose(0,2,1)
    A=speed.mean(axis=0)
    det=np.linalg.det(A).real
    energy=np.mean(np.trace(speed@speed,axis1=1,axis2=2)).real/2
    total=np.mean(np.trace(speed,axis1=1,axis2=2)**2).real
    ratio=total/(2*energy)
    S=(1+det*ratio)/3
    same=(1-abs(a)**2)*(1-abs(b)**2)/abs(1-a.conjugate()*b)**2
    x=y=z=mean=cost=clean=error=photon=""
    if L:
        (x,y,z),cost,clean=measure(th,U,L)
        mean=(x+y+z)/3
        error=abs(mean-S)
        if not eps and t==0:
            # Direct symmetric amplitude for a split through a balanced splitter.
            u=np.sqrt(1-abs(a)**2)*np.conj(a)**np.arange(L)
            v=np.sqrt(1-abs(b)**2)*np.conj(b)**np.arange(L)
            photon=np.linalg.norm((np.outer(u,v)-np.outer(v,u))/2)**2
            if L>=48:
                assert abs(photon-(1-same)/2)<1e-8 and abs(x+photon-1)<1e-8
        if not eps and L>=48:
            assert max(abs(cost-2),abs(1-clean),error)<1e-8
    if not eps and N>=256:
        assert abs(det-(1-t)*(1+t*same))<1e-8
        assert abs(ratio-(1+same)/(1+t*same))<1e-8
    rows.append(dict(case=case,a_re=a.real,a_im=a.imag,b_re=b.real,b_im=b.imag,
                     squared=t,eps=eps,mesh=N,depth=L,overlap=same,det=det,
                     energy=energy,total=total,ratio=ratio,boundary=S,
                     x=x,y=y,z=z,average=mean,error=error,cost=cost,clean=clean,
                     photon=photon,angle=phi))


for name,a,b,t,eps in [("same",.5,.5,0,0),("opposite",.5,-.5,0,0),
                       ("repeated",.5,.5,.4,0),("parallel",.5,-.5,1,0),
                       ("complex",.32+.44j,-.41+.13j,.38,0),
                       ("asymmetric",.12-.23j,.55j,.87,0),("ripple",.5,-.5,0,.3)]:
    for N in [32,64,128,256,512]:
        trial(name,a,b,t,N,0,eps)
    for L in [4,8,16,32,48]:
        trial(name,a,b,t,512,L,eps)
    r=rows[-1]
    print(name,*(round(r[k],8) for k in ("boundary","average","clean","error","x")))
for angle in np.linspace(0,np.pi,45):
    trial("sweep",.5,.5*np.exp(1j*angle),0,256,24,phi=angle/np.pi)
for t in np.linspace(0,1,31):
    trial("rotate",.32+.44j,-.41+.13j,t,256,24)
save("twoturnmatrix-data",rows)
print(len(rows),"rows")
