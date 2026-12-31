"""Canonical cost from two whole-port profiles, with independent vacuum checks."""
import numpy as np
from scipy.linalg import expm, null_space
from common import save

rng=np.random.default_rng(55603)
data=[]


def near(a,b):
    assert np.max(abs(np.asarray(a)-b))<1e-8,(a,b)


def J(m):
    e=np.eye(m)
    return np.block([[0*e,-e],[e,0*e]])


def pair(z):
    return np.r_[z.real,z.imag]


def complete(p,q,A,B):
    # Construct the real canonical complement explicitly in two active modes.
    m=len(p)
    c=np.sqrt(p)
    d=np.sqrt(q)
    H=c@d
    angle=np.arcsin(min(1.,1/(np.sqrt(A*B)*H)))
    e=pair(c)
    u=e*np.sqrt(A)
    v=pair(np.sqrt(B)*np.exp(1j*angle)*d)
    j=J(m)
    # Complete arbitrary input representatives with the needed symplectic area.
    z=np.sqrt(A)*(v-e*(e@v))-j@e
    g=np.linalg.norm(z)
    t=np.hypot(1,g)
    if g<=1e-10:
        # This routine uses the nontrivial two-mode case below.
        raise ValueError("parallel profiles do not need a two-mode completion")
    w=z/g
    R=null_space(np.stack([c,d]))
    rest=np.column_stack([pair(x) for x in R.T]) if m>2 else np.empty((2*m,0))
    return np.column_stack([u,np.sqrt(t)*w,rest,v,(j@w+g*e)/np.sqrt(t),j@rest])


def audit(tag,S,keep=None):
    m=len(S)//2
    j=J(m)
    near(S.T@j@S,j)
    u,v=S[:,0],S[:,m]
    a=u[:m]**2+u[m:]**2
    b=v[:m]**2+v[m:]**2
    A,B=sum(a),sum(b)
    # Vacuum subtraction by propagating both covariance and first moments.
    cov=.5*S@S.T
    blank=(cov.diagonal()[:m]+cov.diagonal()[m:]-1)/2
    for col,ans in [(0,a),(m,b)]:
        second=cov+2*np.outer(S[:,col],S[:,col])
        E=(second.diagonal()[:m]+second.diagonal()[m:]-1)/2
        near(E-blank,ans)
    # Creation block of the same real map via complexification.
    V=(S[:m,:m]-S[m:,m:]+1j*(S[m:,:m]+S[:m,m:]))/2
    near(blank,(abs(V)**2).sum(axis=1))
    if keep is not None:
        a,b,blank=a[:keep],b[:keep],blank[:keep]
        A,B=sum(a),sum(b)
    H=np.sqrt(a/A)@np.sqrt(b/B)
    M=(A+B)/2
    floor=1/H-1
    cost=(M+np.sqrt(1+A*B*(1-H**2))-2)/2
    N=sum(blank)
    if keep is None:
        assert np.sqrt(A*B)*H>=1-1e-8
        assert N>=cost-1e-8 and cost>=floor-1e-8
        if tag in ("sharp","many","fixed"):
            near(N,cost)
        if tag in ("sharp","many"):
            near([N,M],[floor,1/H])
        if tag=="passive":
            near([H,M,N],[1,1,0])
    data.append(dict(case=tag,modes=m,observed=m if keep is None else keep,
                     overlap=H,gain_a=A,gain_b=B,mean=M,blank=N,
                     profile_floor=floor,both_floor=cost))
    return H,M,N


def flow(H,steps):
    # Hamiltonian flow via implicit midpoint, distinct from the exponential.
    n=len(H)
    h=J(n//2)@H/(2*steps)
    return np.linalg.matrix_power(np.linalg.solve(np.eye(n)-h,np.eye(n)+h),steps)


def main():
    for m in [2,3,5,8]:
        for _ in range(20):
            W=rng.normal(size=(2*m,2*m))
            H=(W+W.T)/np.sqrt(20*m)
            j=J(m)
            P=(H+j.T@H@j)/2
            audit("passive",expm(j@P))
            S=expm(j@H)
            audit("active",S)
            if _==0:
                err=[]
                for n in [32,64,128]:
                    T=flow(H,n)
                    audit("step"+str(n),T)
                    err.append(np.linalg.norm(S-T))
                assert min(np.array(err[:-1])/err[1:])>3.9
                near(S,flow(H,32768))
        for _ in range(12):
            p,q=rng.dirichlet(np.ones(m),size=2)
            h=np.sqrt(p)@np.sqrt(q)
            for tag,A,B in [("many",1/h,1/h),("fixed",.8/h,1.8/h)]:
                S=complete(p,q,A,B)
                for col,z,gain in [(0,p,A),(m,q,B)]:
                    near((S[:m,col]**2+S[m:,col]**2)/gain,z)
                audit(tag,S)
    for a in np.linspace(.01,1.50,101):
        p=np.array([1.,0.])
        q=np.array([np.cos(a)**2,np.sin(a)**2])
        audit("sharp",complete(p,q,1/np.cos(a),1/np.cos(a)))
    # Changing gain alone, no redistribution.
    audit("squeeze",np.diag([2.,1.,.5,1.]))
    # 75/25 becomes 25/75. Compare the ideal device with a hidden common arm.
    p=np.array([.75,.25])
    for loss in [0.,.50,.90,.99]:
        a,b=(1-loss)*p,(1-loss)*p[::-1]
        if loss:
            a,b=np.r_[a,loss],np.r_[b,loss]
        h=np.sqrt(a)@np.sqrt(b)
        S=complete(a,b,1/h,1/h)
        audit("many",S)
        if loss:
            h0,M0,N0=audit("missed",S,2)
            assert M0<1/h0 and N0<1/h0-1
    save("blankphase-data",data)
    print(len(data),data[-2:])


if __name__=="__main__":
    main()
