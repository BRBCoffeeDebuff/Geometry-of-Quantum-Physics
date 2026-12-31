"""Visible output noise from finite opposite preparations in two input phases."""
import numpy as np
from scipy.linalg import schur
from common import save

rng=np.random.default_rng(55604)
data=[]


def near(a,b):
    assert np.max(abs(np.asarray(a)-b))<1e-8,(a,b)


def O(m):
    I=np.eye(m)
    return np.block([[0*I,I],[-I,0*I]])


def bound(a,b):
    A,B=sum(a),sum(b)
    K=np.sqrt(a)@np.sqrt(b)
    v=A*B-K*K+(1+max(0.,1.-K))**2
    return ((A+B)/2+np.sqrt(v)-2)/2


def audit(tag,X,N,target=False):
    m=len(X)//2
    a,b=(X[:m]**2+X[m:]**2).T
    A,B=sum(a),sum(b)
    K=np.sqrt(a)@np.sqrt(b)
    C=O(m)-X@O(1)@X.T
    s=np.linalg.svd(C,compute_uv=False)
    fixed=(sum(s)+A+B-2*m)/4
    u,v=X.T
    L=u@v
    c=u@O(m)@v
    near(fixed,((A+B)/2+np.sqrt(max(0,A*B-L*L)+4*max(0,1-c))-2)/2)
    low=bound(a,b)
    assert N>=fixed-1e-8 and fixed>=low-1e-8 and low>=-1e-8
    if target:
        near(N,low)
    data.append(dict(case=tag,ports=m,A=A,B=B,K=K,area=c,blank=N,
                     fixed=fixed,visible=low))


def noise_factor(C):
    # Orthonormal reduction by real Schur, independent of the scalar optimum.
    T,Q=schur(C,output="real")
    y,z=[],[]
    k=0
    while k<len(C):
        if k+1<len(C) and abs(T[k,k+1])>1e-11:
            t=T[k,k+1]
            y.append(Q[:,k]*np.sqrt(abs(t)))
            z.append(np.sign(t)*Q[:,k+1]*np.sqrt(abs(t)))
            k+=2
        else:
            k+=1
    Y=np.array(y+z).T if y else np.zeros((len(C),0))
    near(C,Y@O(len(y))@Y.T)
    return Y


def channel(a,b,tag):
    k=np.sqrt(a)@np.sqrt(b)
    g=np.pi/2 if k<=1 else np.arcsin(1/k)
    m=len(a)
    u=np.r_[np.sqrt(a),np.zeros(m)]
    v=np.r_[np.cos(g)*np.sqrt(b),np.sin(g)*np.sqrt(b)]
    X=np.column_stack([u,v])
    Y=noise_factor(O(m)-X@O(1)@X.T)
    h=Y.shape[1]//2
    D=np.column_stack([u,Y[:,:h],v,Y[:,h:]])
    near(D@O(h+1)@D.T,O(m))
    N=np.linalg.norm((D[:m,:h+1]-D[m:,h+1:]
                    +1j*(D[m:,:h+1]+D[:m,h+1:]))/2)**2
    audit(tag,X,N,True)


def fock(psi,phi,d):
    # Two oscillators and an unobserved three-valued register.
    D=np.diag(np.sqrt(np.arange(1,d)),1)
    R=[(D+D.T)/np.sqrt(2),(D-D.T)/(1j*np.sqrt(2))]
    def pad(v):
        e=np.zeros((d,d,3),complex)
        e[:v.shape[0],:v.shape[1]]=v
        return e.reshape(d*d,3)
    psi,phi=map(pad,[psi,phi])
    obs=[np.kron(x,np.eye(d)) for x in R]+[np.kron(np.eye(d),x) for x in R]
    obs=[obs[i] for i in (0,2,1,3)]
    def means(w):
        return np.array([np.vdot(w,x@w).real for x in obs])
    s=[means((psi+t*phi)/np.sqrt(2)) for t in [1,-1,1j,-1j]]
    X=np.column_stack([s[0]-s[1],s[2]-s[3]])/np.sqrt(2)
    q=np.arange(d)
    N=np.sum(abs(psi.reshape(d,d,3))**2*(q[:,None]+q[None,:])[:,:,None])
    near(N,(sum(np.linalg.norm(x@psi)**2 for x in obs)-2)/2)
    return X,N


def main():
    for a,b in [([0],[0]),([.4],[.4]),([2.3],[2.3]),([4],[.25]),
                ([1],[0]),([1,0],[0,1]),([.375,.125],[.125,.375])]:
        channel(np.array(a),np.array(b),"control")
    for f in np.linspace(0,2,81):
        channel(f*np.array([.75,.25]),f*np.array([.25,.75]),"swap")
        channel(f*np.array([1.,0]),f*np.array([0.,1]),"apart")
    for m in [1,2,3,5]:
        for _ in range(25):
            a,b=np.exp(rng.uniform(-3,2,size=(2,m)))
            channel(a,b,"held")
    for _ in range(40):
        z=rng.normal(size=(48,2))+1j*rng.normal(size=(48,2))
        a,b=np.linalg.qr(z)[0].T.reshape(2,4,4,3)
        for mix in [0.,.25,.9]:
            psi=a*(1-mix)
            psi[0,0,0]+=mix
            psi/=np.linalg.norm(psi)
            phi=b-psi*np.vdot(psi,b)
            phi/=np.linalg.norm(phi)
            near(np.vdot(psi,phi),0.)
            X,N=fock(psi,phi,5)
            U,V=fock(psi,phi,8)
            near(X,U)
            near(N,V)
            audit("isometry",X,N)
    # Orthogonal vacuum and delocalized one-photon output. Complete attenuation
    # in one unobserved register is allowed, without producing blank counts.
    a=np.zeros((2,2,3),complex)
    b=a.copy()
    a[0,0,0]=1
    b[1,0,0]=.5
    b[0,1,0]=.5j
    b[0,0,1]=1/np.sqrt(2)
    X,N=fock(a,b,5)
    near(X[:,1],-O(2)@X[:,0])
    audit("dark",X,N,True)
    save("seenblank-data",data)
    print(len(data),data[4:7])


if __name__=="__main__":
    main()
