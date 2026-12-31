"""41K. Half-line density modes and unrestricted single-determinant fidelity."""
from math import sqrt,ceil,log,exp
import numpy as np
from scipy.special import roots_laguerre,eval_genlaguerre,eval_laguerre
from scipy.optimize import minimize
from common import save


def quadrature(n,points,translation):
    # x=2*tau*l. Gaussian quadrature includes exp(-x) from the two
    # square-root weights of kernels in the scalar product.
    x,w=roots_laguerre(points)
    s=x[:,None]+x
    return (np.sqrt(w[:,None]*w)*eval_genlaguerre(n-1,1,s)*
            np.exp(1j*translation*s/2)/sqrt(n))


def special(n):
    return 1. if n==1 else (1-1/n)**(n-1)


def minors(V,K):
    # K[p,j] is the amplitude for substituting empty orbital p at slot j.
    n=len(K)
    cols=np.arange(n)
    total=0j
    for p,j in zip(*np.nonzero(K)):
        rows=cols.copy()
        rows[j]=n+p
        total+=K[p,j].conjugate()*np.linalg.det(V[rows,:])
    return abs(total)**2


def search(K,rng):
    # Free complex graph above the occupied orbitals. No prescribed pairing
    # of occupied and empty coordinates in this search.
    n=len(K)
    def unpack(x):
        return x[:n*n].reshape(n,n)+1j*x[n*n:].reshape(n,n)
    def loss(x):
        Z=unpack(x)
        H=np.eye(n)+Z.conj().T@Z
        logdet=np.linalg.slogdet(H)[1]
        a=np.vdot(K,Z)
        d=2*(Z@np.linalg.inv(H)-K/a.conjugate())
        return logdet-2*log(abs(a)),np.r_[d.real.ravel(),d.imag.ravel()]
    seed=rng.normal(size=2*n*n)/sqrt(n)
    result=minimize(loss,seed,method="L-BFGS-B",jac=True,
                    options=dict(ftol=1.e-14,gtol=1.e-10,maxiter=1500))
    V,_=np.linalg.qr(np.vstack((np.eye(n),unpack(result.x))))
    direct=minors(V,K)
    assert abs(direct-exp(-result.fun))<1.e-8
    return direct,result.nit,bool(result.success)


def wave():
    rows=[]
    data=[]
    opt=[]
    rng=np.random.default_rng(4111)
    for n in [1,2,3,4,5,6,10]:
        K=np.eye(n)[::-1]/sqrt(n)
        for translation in [0.,1.317]:
            for size in [2,4,8,16,32,64]:
                A=quadrature(n,size,translation)
                x,w=roots_laguerre(size)
                C=np.array([np.sqrt(w)*np.exp(.5j*translation*x)*eval_laguerre(j,x)
                           for j in range(n)])
                sv=np.linalg.svd(A,compute_uv=False)
                target=np.r_[np.full(n,1/sqrt(n)),np.zeros(max(0,size-n))]
                err=max(abs(np.pad(sv,(0,max(0,n-size)))-target))
                poly=np.linalg.norm(A-C.T@K@C)
                rows.append(dict(order=n,translation=translation,grid=size,norm=np.linalg.norm(A),
                    one=sv[0]**2,sv_error=err,identity_error=poly))
                if size>=n:
                    assert max(err,poly)<1.e-8
        # Construct independent rotations, retaining all configurations.
        V=np.vstack((sqrt(1-1/n)*np.eye(n),K))
        realized=minors(V,K)
        assert abs(realized-special(n))<1.e-10
        best=0.
        for trial in range(8):
            value,nit,ok=search(K,rng)
            opt.append(dict(order=n,trial=trial,iterations=nit,converged=ok,overlap=value,
                            shortfall=special(n)-value))
            best=max(best,value)
        assert best<=special(n)+1.e-8
        data.append(dict(order=n,one_pair=1/n,all_slater=special(n),by_minors=realized,
                         optimizer=best,deficit=special(n)-best))
    # The graph coordinate is singular for an exact orbital swap. Check that
    # endpoint in an angular coordinate, independently of that optimizer.
    cut=[]
    for x in [1.,10.,100.,1000.,1.e4,1.e5]:
        V=np.array([[1.],[x]])/np.hypot(1,x)
        cut.append(dict(chart="graph",value=x,prob=minors(V,np.eye(1))))
    for angle in [0.,45.,89.,89.99,90.]:
        t=angle*np.pi/180
        V=np.array([[np.cos(t)],[np.sin(t)]])
        cut.append(dict(chart="degrees",value=angle,prob=minors(V,np.eye(1))))
    assert cut[-1]["prob"]==1.
    save("whichwave-edge",cut)
    save("whichwave-grid",rows)
    save("whichwave-data",data)
    save("whichwave-opt",opt)


def more():
    rows=[]
    for name,K in [("mixed",np.array([[1/sqrt(2),.5],[.5,0.]])),
                   ("two_streams",np.eye(2)/sqrt(2)),
                   ("unequal_streams",np.diag([sqrt(.8),sqrt(.2)]))]:
        u,s,vh=np.linalg.svd(K)
        for angle in np.arange(91):
            t=angle*np.pi/180
            a=np.arctan2(s[0]*np.sin(t),s[1]*np.cos(t))
            V=np.vstack((vh.conj().T@np.diag(np.cos([a,np.pi/2-t])),
                         u@np.diag(np.sin([a,np.pi/2-t]))))
            # Optimize one of the angles explicitly only for tracing this control.
            p=minors(V,K)
            assert p<=s[0]**2+1.e-9
            rows.append(dict(target=name,degree=angle,top=s[0]**2,overlap=p))
    save("whichwave-more",rows)
    lo=1/3
    hi=special(3)
    mid=(lo+hi)/2
    gap=(hi-lo)/2-.01
    n=ceil(log(100)/(2*gap*gap))
    save("whichwave-test",[dict(one=lo,three=hi,bias=.01,n=n,cut=int(n*mid)+1,
          midpoint=mid,risk=exp(-2*n*gap**2),previous=exp(-2*(n-1)*gap**2))])


if __name__=="__main__":
    wave()
    more()
