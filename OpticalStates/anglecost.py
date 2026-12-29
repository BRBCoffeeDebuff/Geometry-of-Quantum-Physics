"""40G. A phase-averaged displacement on the 0,1 input code."""
from math import sqrt,exp,lgamma,log,pi
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import linprog
from common import save

ts=[1.,.5,.1,.01,.9,.001,2-sqrt(2)]


def cost(t):
    if not t:
        return 0.
    return t+exp(-t)*(1+max(0.,1-(2-t)**2/2))/(2-t)


def coefficients(t,K):
    # indices -1,0,...,K. Each row is a pair of amplitudes for a shift.
    k=np.arange(0,K+1)
    a=np.zeros((K+2,2))
    if not t:
        a[1,:]=1.
        return a
    a[1:,0]=[exp((-t+j*log(t)-lgamma(j+1))/2) for j in k]
    a[0,1]=-sqrt(t)*a[1,0]
    a[1:,1]=a[1:,0]*(k+1-t)/np.sqrt(k+1)
    return a


def allocation(a):
    # column sums one up to the omitted tail in the zero-shift column
    p,q=(a*a).T
    W=np.zeros((len(a)-1,len(a)))
    d0=p[1]-q[1]
    if d0==0:
        W[0,1]=1.
        return W
    D=max(0.,p[2]-q[2])
    W[1,0]=D/q[0]
    W[0,0]=1-W[1,0]
    W[0,1]=(q[0]-D)/d0
    for j in range(2,len(a)):
        W[j-1,j]=1.
        W[j-1,1]=max(0.,q[j]-p[j])/d0
    assert W.min()>=-1.e-12
    return W


def lp(a):
    # Independent stock-by-shift formulation on a truncated normalized target.
    p,q=(a*a).T
    p=p/p.sum()
    q=q/q.sum()
    K=len(p)-2
    b,k=np.where(np.arange(-1,K+1)[None,:]<=np.arange(K+1)[:,None])
    A=np.zeros((2*K+3,len(b)))
    A[k,np.arange(len(b))]=1.
    A[K+2+b,np.arange(len(b))]=(p[k]-q[k])/(p[k]+q[k])
    u=np.r_[(p+q)/2,np.zeros(K+1)]
    # Multiplying the probabilities and dropping the redundant last
    # stock-balance constraint keeps rare shifts above the absolute tolerance.
    scale=1.e6
    res=linprog(b,A_eq=A[:-1],b_eq=u[:-1]*scale,method="highs",
                options=dict(primal_feasibility_tolerance=1.e-8,dual_feasibility_tolerance=1.e-9))
    assert res.success,res.message
    return res.fun/scale,max(abs(A@(res.x/scale)-u))


def direct(t,m,angles):
    v,U=eigh_tridiagonal(np.zeros(m),np.sqrt(np.arange(1,m)))
    D=(U*np.exp(-1j*v*sqrt(t)))@U[:2,:].T
    h=(1j)**np.arange(m)
    D=D*h[:,None]*h[:2].conj()
    shift=np.arange(m)[:,None]-np.arange(2)
    phases=np.exp(2j*pi*np.arange(angles)[:,None]*shift.ravel()[None,:]/angles)
    z=phases*D.ravel()
    return z.T@z.conj()/angles


def check():
    rows=[]
    sol=[]
    stock=[]
    for t in ts:
        for K in [5,10,18,32]:
            a=coefficients(t,K)
            W=allocation(a)
            p,q=(a*a).T
            e=W@p
            mean=e@np.arange(K+1)
            val,res=lp(a)
            rows.append(dict(t=t,K=K,formula=cost(t),lp=val,lp_error=abs(val-cost(t)),
                residual=res,construction=mean,mean_error=abs(mean-cost(t)),
                norm_error=max(abs(1-p.sum()),abs(1-q.sum())),balance=max(abs(e-W@q))))
            if K>=18:
                assert abs(val-cost(t))<1.e-7 and abs(mean-cost(t))<1.e-10
            if K==32:
                stock.extend(dict(t=t,b=j,mass=v) for j,v in enumerate(e))
        for m,angles in [(9,4),(16,12),(32,12),(32,64)]:
            # Choi matrix of explicit conserving implementation, from its
            # initial stocks and orthogonal output tags. Keep all input columns.
            C=np.zeros((2*m,2*m))
            for b in range(len(W)):
                for j in np.flatnonzero(W[b]>0):
                    k=j-1
                    z=np.zeros((m,2))
                    for n in [0,1]:
                        if 0<=k+n<m:
                            z[k+n,n]=a[j,n]*sqrt(W[b,j])
                    C+=np.outer(z.ravel(),z.ravel())
            B=direct(t,m,angles)
            err=np.max(abs(B-C))
            w=B[2,5].real
            sol.append(dict(t=t,levels=m,angles=angles,max_error=err,interference=w,
                 formula=a[2,0]*a[2,1],counts_only=0.,no_push=0.))
            if angles==64:
                assert err<1.e-11
    save("anglecost-grid",rows)
    save("anglecost-stock",stock)
    save("anglecost-phase",sol)


def curve():
    out=[]
    for t in [0.,.0001,.001,.01]+list(np.linspace(.02,1.,99)):
        a=coefficients(t,32)
        p,q=(a*a).T
        d=np.dot(a[1],[1,1])
        # Trace distance to the unchanged normalized entangled probe output:
        # one 2x2 rank-one difference and a positive orthogonal part.
        w=(p[1]+q[1])/2
        err=(1-w+sqrt(max(0.,(1+w)**2-d**2)))/2
        out.append(dict(t=t,channel=cost(t),counts=t*(1+exp(-t)),mean=t,
                       interference=a[2,0]*a[2,1],identity_error=err,
                       identity_upper=min(1.,sqrt(max(0.,1-(1-t)**2*exp(-t))))))
    save("anglecost-data",out)


def witness():
    a=coefficients(1.,32)
    p,q=(a*a).T
    c=a[2,0]*a[2,1]
    K=5
    w=q@np.clip(np.arange(-1,len(q)-1),0,K)+2*c-.4*p[2]-1.6*q[2]
    # Three independent bounded sample means. One fixed threshold.
    n=300000
    null=1.368
    bias=.005
    threshold=1.40
    width=.4**2+(K+.6)**2+4**2
    low=exp(-2*n*(threshold-null-bias)**2/width)
    high=exp(-2*n*(w-threshold-bias)**2/width)
    assert w>threshold+bias and max(low,high)<.01
    save("anglecost-test",[dict(n_each=n,K=K,threshold=threshold,bias=bias,
                     null=null,target=w,size=low,miss=high)])


if __name__=="__main__":
    check()
    curve()
    witness()
