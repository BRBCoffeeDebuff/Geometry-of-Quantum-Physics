"""Drive surface, analyzer surface and occupied-level statistics."""
import numpy as np
from common import save

frames=[np.eye(2),np.array([[1,1],[1,-1]])/np.sqrt(2),
        np.array([[1,-1j],[1,1j]])/np.sqrt(2)]
rows=[]


def drive(case,n,N):
    th=2*np.pi*np.arange(N)/N
    z=np.exp(1j*th)
    U=np.zeros((N,2,2),complex)
    dU=np.zeros_like(U)
    for j,sgn in enumerate([1,-1]):
        if case=="opposite":
            r=.5*sgn
            U[:,j,j]=(z-r)/(1-r*z)
            dU[:,j,j]=z*(1-r*r)/(1-r*z)**2
        else:
            c={"common":1,"differential":sgn}.get(case,(2+4*sgn)/np.sqrt(15))
            U[:,j,j]=z*np.exp(1j*c/n*np.sin(n*th))
            dU[:,j,j]=(1+c*np.cos(n*th))*U[:,j,j]
    if case=="coupled":
        t=.09
        V=np.tile(np.eye(2,dtype=complex)*np.sqrt(1-t),(N,1,1))
        V[:,0,1]=-np.sqrt(t)*z**(-2)
        V[:,1,0]=np.sqrt(t)*z**2
        G=np.zeros_like(V)
        G[:,0,1]=-2*V[:,0,1]
        G[:,1,0]=2*V[:,1,0]
        dU=G@U+V@dU
        U=V@U
    return U,dU


def measure(U,L):
    # Truncate after transforming occupied input modes. Use no measured
    # negative levels near the artificial lower edge of the input.
    coeff=np.fft.fft(U,axis=0)/len(U)
    r=np.arange(-L,L)
    s=np.arange(-2*L,0)
    T=coeff[r[:,None]-s[None,:]].transpose(0,2,1,3).reshape(4*L,4*L)
    Q=T@T.conj().T
    m=2*L
    neg=Q[:m,:m]
    cross=Q[m:,:m]
    cond=Q[m:,m:]-cross@np.linalg.solve(neg,cross.conj().T)
    clean=np.exp(np.linalg.slogdet(neg)[1])
    pairs=[]
    noise=[]
    for B in frames:
        H=np.einsum("a,iajb,b->ij",B[0],Q.reshape(2*L,2,2*L,2),B[0].conj())
        noise.append(np.trace(H).real-np.linalg.norm(H)**2)
        M=np.einsum("ac,icjd,bd->iajb",B,cond.reshape(L,2,L,2),B.conj())
        pairs.append(clean*(np.trace(M[:,0,:,0]).real*np.trace(M[:,1,:,1]).real
                            -np.linalg.norm(M[:,0,:,1])**2))
    return np.mean(pairs),clean,np.array(noise),L*2-np.trace(neg).real


def cost(U):
    q=np.fft.fft(U,axis=0)/len(U)
    return (abs(np.fft.fftfreq(len(U))*len(U))@np.sum(abs(q)**2,axis=(1,2))).real


def trial(case,n,N,depth,role):
    U,G=drive(case,n,N)
    adj=U.conj().transpose(0,2,1)
    D=G@adj
    A=D.mean(axis=0)
    E=np.mean(np.trace(D@D,axis1=1,axis2=2)).real/2
    J=np.mean(np.trace(D,axis1=1,axis2=2)**2).real
    old=(1+np.linalg.det(A).real*J/(2*E))/3
    mu=(cost(U)-2)/2
    noise=[]
    signed=[]
    for B in frames:
        P=np.outer(B[0].conj(),B[0])
        signed.append(np.trace(A@P).real)
        noise.append(cost(adj@P@U)/2)
    proxy=1-np.mean(noise)-np.mean((np.array(signed)-1)**2)
    lo=max(0,proxy-mu)
    hi=min(1,proxy+mu+2*mu**2/3)
    split=clean=err=hole=""
    if depth:
        assert 3*depth<N
        split,clean,observed,hole=measure(U,depth)
        err=max(np.max(abs(observed-noise)),abs(mu-hole))
        if role=="check":
            assert err<1e-8 and lo-1e-8<split<hi+1e-8
    if case in ("matched","opposite") and role in ("check","tail"):
        assert abs(E-5/3)<1e-8 and abs(J-68/15)<1e-8
        assert np.linalg.norm(A-np.eye(2))<1e-8
    rows.append(dict(case=case,role=role,harmonic=n,mesh=N,depth=depth,
                     energy=E,phase=J,formula=old,mu=mu,proxy=proxy,lo=lo,hi=hi,
                     split=split,clean=clean,hole=hole,error=err))


for case in ["opposite","common","differential","coupled","matched"]:
    for N in [16,32,64,256,1024]:
        trial(case,16,N,0,"mesh")
    for depth in [12,24,48,96,144]:
        trial(case,16,1024,depth,"depth")
    trial(case,16,1024,160,"check")
    print(case,*(round(rows[-1][k],9) for k in ("formula","mu","proxy","split","error")))
for n in [2,3,4,5,6,8,10,12,16,20,24,28,32,40,48,56,64]:
    trial("matched",n,2048,max(48,n*5),"check")
for n in [80,128,256,512,1024,2048,4096]:
    trial("matched",n,32*n,0,"tail")
save("turntail-data",rows)
print(len(rows),"rows")
