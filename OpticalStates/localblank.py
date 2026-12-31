"""Conditional means, unequal frequencies and joints that fool a single probe."""
from math import sqrt, cosh, pi, asin, exp, tanh
import numpy as np
from scipy.linalg import expm, solve_continuous_lyapunov, block_diag
from common import save

rng=np.random.default_rng(55616)
rows=[]


def close(a,b):
    assert np.max(abs(np.asarray(a)-b))<1e-8,(a,b)


def put(case,a,b,h,x,y="",z="",se="",N=""):
    rows.append(dict(case=case,k1=a,k2=b,gap=h,value=x,reference=y,
                     extra=z,standard_error=se,trials=N))


def transitions(K,Q,h):
    # Van Loan block exponential for exact integrated noise.
    d=len(K)
    Z=np.zeros_like(K)
    M=expm(np.block([[-K,Q],[Z,K.T]])*h)
    P=M[:d,:d]
    S=M[:d,d:]@P.T
    V=solve_continuous_lyapunov(K,Q)
    close(S,V-P@V@P.T)
    return V,P,S


def inspect(K,Q,k,h):
    V,P,S=transitions(K,Q,h)
    Z=np.zeros_like(K)
    I=np.eye(len(K))
    H=np.block([[I,Z,Z],[P,I,Z],[P@P,P,I]])
    G=H@block_diag(V,S,S)@H.T
    c=np.diag(1/(2*np.cosh(k*h)))
    W=np.hstack([-c,I,-c])
    A=W@G
    E=W@H
    D=len(K)
    return V,A[:,2*D:],E[:,:D],W@G@W.T


def draw(K,Q,h,N):
    V,P,S=transitions(K,Q,h)
    x=rng.multivariate_normal(np.zeros(len(K)),V,N)
    y=x@P.T+rng.multivariate_normal(np.zeros(len(K)),S,N)
    z=y@P.T+rng.multivariate_normal(np.zeros(len(K)),S,N)
    return x,y,z


def check(name,a,b,h,w,target,N):
    s=w.std(ddof=1)/sqrt(N)
    assert abs(w.mean()-target)<=6*s+1e-8,(name,w.mean(),target,s)
    put(name,a,b,h,w.mean(),target,"",s,N)


def pair(a,b,rho,v1,v2):
    k=np.array([a,b])
    K=np.diag(k)
    C=np.diag(np.sqrt(2*k*np.array([v1,v2])))
    Q=C@np.array([[1,rho],[rho,1]])@C
    for h in [2.**-i for i in range(12)]+[.6]:
        V,A,E,B=inspect(K,Q,k,h)
        close(E,0.)
        close(np.diag(A),0.)
        close(np.diag(V),[v1,v2])
        close(np.diag(B),np.tanh(k*h)*[v1,v2])
        u=Q[0,1]/(a+b)
        t=u*exp(-b*h)*(1-cosh(b*h)/cosh(a*h))
        close(A[0,1],t)
        put("residual",a,b,h,A[0,1],t,A[0,1]/h**2)
    if a!=b and rho:
        assert abs(t)>.001
    for N in [12000,180000]:
        x,y,z=draw(K,Q,h,N)
        w=y[:,0]-(x[:,0]+z[:,0])/(2*cosh(a*h))
        check("own",a,b,h,w*z[:,0],0.,N)
        check("mixed",a,b,h,w*z[:,1],t,N)
        truth=2/pi*asin(t/sqrt(v1*v2*tanh(a*h)))
        check("sign",a,b,h,np.sign(w*z[:,1]),truth,N)
        check("fourth",a,b,h,y[:,0]**4,3*v1**2,N)
        amp=rng.choice([.5,sqrt(1.75)],size=N)
        check("mixture",a,b,h,(amp*y[:,0])**4,3*v1**2*1.5625,N)
    put("scale",a,b,rho,4*a*v1,4*b*v2,Q[0,1])


def controls():
    I=np.eye(2)
    J=np.array([[0.,-1.],[1.,0.]])
    K=I+2*pi*J
    for h in np.linspace(.01,2.,200):
        V,A,E,B=inspect(K,2*I,np.ones(2),h)
        e=np.linalg.norm(E,ord=2)
        put("alias",1,1,h,e,abs(A).max())
        if abs(h-round(h))<1e-10:
            close(e,0.)
            close(A,0.)
        if abs(h-.25)<1e-10:
            assert e>.4
    # Exact two-state law, same scalar covariance and midpoint for every h.
    for h in [.018,.2,.6,2.]:
        v=np.array([1.,-1.])
        P=expm(h*np.array([[-.5,.5],[.5,-.5]]))
        m=((P*v)@P)/(P@P)
        t=np.add.outer(v,v)/(2*cosh(h))
        close(m,t)
        close(P@v,v*np.exp(-h))
        put("jump",1,1,h,abs(m-t).max(),np.exp(-h))


def main():
    pair(1.,3.,0.,1.,.1)
    pair(1.,3.,.9,1.,1.)
    pair(1.,1.,.9,1.,.7)
    pair(np.sqrt(2),np.pi,-.55,2.,.3)
    controls()
    save("localblank-data",rows)
    print(len(rows))


if __name__=="__main__":
    main()
