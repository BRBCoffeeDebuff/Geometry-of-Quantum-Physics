"""Real-geometry predictions vs a separate complex state-vector test oracle.
No external data. Unit directions in the internal 3D ball."""
import numpy as np
from oscillator import save,norm2,measure
I=np.eye(3);Z=I[2];signs=np.array([1.,-1.])
Q=np.array([I]+[2*np.outer(e,e)-I for e in I])
def ray(r,u,v):
    # Pure pair with local frames u,v. Maps (1,A a) to the unnormalized
    # conditional vector (1+A m.a,n+A T a) at the other end.
    s=np.sqrt((1-r)*(1+r))
    L=np.zeros((4,4));L[0,0]=1.
    L[0,1:]=r*u[:,2];L[1:,0]=-r*v[:,2]
    L[1:,1:]=-v@np.diag([s,s,1])@u.T
    return L
def steer(L,a):
    h=L[0,1:]@a
    c=L[1:,0]+signs[:,None]*(L[1:,1:]@a)
    # The first gain uses a unit lift of the local bias.
    m=L[0,1:]; G=norm2(m+signs[:,None]*a)+max(0,1-m@m)
    assert np.max(abs(G-2*(1+signs*h)))<1e-12
    denom=(1+signs*h)[:,None]
    if np.any(denom<1e-12):
        for j in np.where(denom[:,0]<1e-12)[0]:c[j]=Z;denom[j]=1.
    return G/4,c/denom
def pair(L,a,b):
    rate,v=steer(L,a)
    second=norm2(v[:,None,:]+signs[None,:,None]*b)
    return rate[:,None]*second/4
def network(L,M,a,d):
    p,x=steer(L,a);q,y=steer(M.T,d)
    # 2 outer outcomes x 4 station branches x 2 outer outcomes
    return p[:,None,None]*q[None,None,:]*norm2(y[None,None,:,:]-(x@Q.transpose(0,2,1)).transpose(1,0,2)[:,:,None,:])/8
def compose(L,M,a,d):
    out=np.zeros((2,4,2));t=[]
    for k,R in enumerate(Q):
        J=np.zeros((4,4));J[0,0]=1;J[1:,1:]=-R
        P=M@J@L;c=P[0,0]
        if c>1e-12:
            P=P/c
            out[:,k,:]=c*pair(P,a,d)/4
            t.append(np.linalg.norm(P[0,1:]))
        else:t.append(np.nan)
    return out,np.array(t)
# Independent complex-amplitude oracle. These objects never enter the geometric predictors.
eye=np.eye(2);pauli=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])
def spin(a):return np.tensordot(a,pauli,axes=1)
def eigen(a):return np.linalg.eigh(spin(a))[1][:,::-1]
def ket(r,U,V):
    B=np.array([[0.,np.sqrt((1+r)/2)],[-np.sqrt((1-r)/2),0.]])
    return U@B@V.T
bells=np.array([ket(0,eye,K) for K in [eye,*pauli]])
def oracle(P,S,a,d):
    left=eigen(a).conj().T@P;right=S@eigen(d).conj()
    return abs(np.einsum('ij,bjk,kl->ibl',left,bells.conj(),right))**2
def basis(z):
    # Quaternion -> rotation and corresponding 2x2 unitary.
    w,x,y,t=z/np.linalg.norm(z);v=np.array([x,y,t])
    k=np.array([[0,-t,y],[t,0,-x],[-y,x,0]])
    return (2*w*w-1)*I+2*np.outer(v,v)+2*w*k,w*eye-1j*spin(v)
def run(seed=44912,N=3000):
    rng=np.random.default_rng(seed); errs=[]
    for i in range(N):
        r,t=rng.random(2)
        if i<9:r,t=[0.,.6,1.][i%3],[0.,.6,1.][i//3]
        (u,U),(v,V),(w,W),(z,B),(aa,_),(dd,_)=map(basis,rng.standard_normal((6,4)))
        a=aa[:,2];d=dd[:,2]
        L=ray(r,u,v);M=ray(t,w,z)
        P=ket(r,U,V);S=ket(t,W,B)
        eval1=pair(L,a,d)
        eval2=abs(eigen(a).conj().T@P@eigen(d).conj())**2
        test=network(L,M,a,d);ref=oracle(P,S,a,d)
        p,_=steer(L,a);q,_=steer(M.T,d)
        errs.append(dict(trial=i,r1=r,r2=t,pair=np.max(abs(eval1-eval2)),
         reverse=np.max(abs(eval1-pair(L.T,d,a).T)),network=np.max(abs(test-ref)),
         independent=np.max(abs(test.sum(1)-np.outer(p,q))),
         compose=np.max(abs(test-compose(L,M,a,d)[0]))))
    peaks={k:max(r[k] for r in errs) for k in list(errs[0])[3:]}
    print('Maxima over',N,'random frame sets',peaks);assert max(peaks.values())<2e-12
    save('links.csv',errs)
    rows=[]
    for r,t in [(.6,.6),(.9,.2),(0.,0.),(1.,1.)]:
        L=ray(r,I,I);M=ray(t,I,I)
        old=network(L,M,Z,Z)
        tab,bias=compose(L,M,Z,Z)
        assert np.allclose(old,tab)
        assert np.allclose(old,oracle(ket(r,eye,eye),ket(t,eye,eye),Z,Z))
        for j in range(4):
            rows.append(dict(r1=r,r2=t,station=['I','X','Y','Z'][j],
              rate=tab[:,j,:].sum(),bias=bias[j] if np.isfinite(bias[j]) else 'undefined'))
    save('swapping.csv',rows); print(rows[:4])
    # A second route. A single four-channel distance comparison with product gains.
    simulations=[]
    L=ray(.6,I,I);p,x=steer(L,Z)
    e=norm2(rng.standard_normal((1000000,4,2)));e/=e.sum(1,keepdims=True)
    for deg in [0,15,30,45,60,75,90]:
        b=Z*np.cos(np.deg2rad(deg))+I[0]*np.sin(np.deg2rad(deg))
        gain_A=np.linalg.norm(L[0,1:]+signs[:,None]*Z,axis=-1)**2+(1-np.sum(L[0,1:]**2))
        gain_B=norm2(x[:,None,:]+signs[None,:,None]*b)
        w,T=measure(e,(gain_A[:,None]*gain_B).reshape(-1))
        counts=np.bincount(w,minlength=4)/len(w)
        assert max(abs(counts-pair(L,Z,b).ravel()))<.0025
        simulations.append(dict(degrees=deg,p_Aplus=sum(counts[:2]),p_Bplus=sum(counts[::2]),
                               mean_minimum=T.mean(),max_error=max(abs(counts-pair(L,Z,b).ravel()))))
    print(simulations[-1]);save('pair_simulation.csv',simulations)
    # Negative probabilities are failures of the assumptions for those dimensions.
    dims=[]
    for d in range(1,11):
        R=-np.eye(d);R[0,0]=1 if d%2 else -1
        assert np.linalg.det(R)>0
        dims.append(dict(d=d,min_probability_over_w=1+np.trace(R)))
    save('dimension.csv',dims)
if __name__=='__main__':run()
