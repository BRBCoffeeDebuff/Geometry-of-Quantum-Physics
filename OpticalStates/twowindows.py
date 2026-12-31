"""42J. Current covariance on two intervals, computed without a two-interval modular kernel."""
from math import pi,exp,ceil,log
import numpy as np
from scipy.fft import dst
from scipy.linalg import solve_triangular,svd
from scipy.integrate import quad
from common import save

LEAD=64*pi/15
BASE=8*pi/3


def mesh(n):
    theta=pi*np.arange(1,n+1)/(n+1)
    return np.cos(theta),np.sin(theta)


def sine(f,n):
    """Integrals against the first n sines with vacuum normalization."""
    x,h=mesh(len(f))
    return dst(f*h,type=1)[:n]*pi/(2*(len(f)+1))/np.sqrt(np.arange(1,n+1)*pi/2)


def coupling(D,n,q):
    # Local coordinates x and D-y. Reflection reverses the symplectic form.
    x,h=mesh(q)
    m=-np.outer(h,h)/(pi*(D-x[:,None]-x[None,:])**2)
    p=dst(dst(m,type=1,axis=0)[:n,:],type=1,axis=1)[:,:n]
    j=np.arange(1,n+1)
    return p*pi/(2*(q+1)**2*np.sqrt(np.outer(j,j)))


def factor(n,C):
    j=np.arange(1,n+1)
    a,b=j[:,None],j[None,:]
    B=np.divide(4*np.sqrt(a*b),np.where((a+b)%2,a*a-b*b,np.inf))/pi
    L=np.linalg.cholesky(np.eye(n)+C)
    R=np.linalg.cholesky(np.eye(n)-C)
    left=solve_triangular(L,B,lower=True)
    Z=solve_triangular(R,left.T,lower=True).T
    U,e,Vh=svd(Z,full_matrices=False)
    assert e.max()<1+1.e-11
    return L,R,U,e,Vh


def probes(D,n,q):
    x,_=mesh(q)
    a=np.zeros(n)
    a[0]=np.sqrt(pi/2)
    b=sine((D**2/4-1)/(D/2-x)**2,n)
    y=sine(x,n)
    # Sign, same geometric image after interval exchange, and a tilted mode.
    P=np.stack([a,a,a,a,a],axis=1)
    Q=np.stack([a,-a,b,y,-y],axis=1)
    return (P+Q)/np.sqrt(2),(P-Q)/np.sqrt(2)


def entropy(parts,v,epsilon=1.e-12):
    L,R,U,e,Vh=parts
    z=np.clip(e,0.,1-epsilon)
    f=np.divide(np.arctanh(z),z,where=z!=0,out=np.ones_like(z))
    A=U.T@solve_triangular(L,v[0],lower=True)
    B=Vh@solve_triangular(R,v[1],lower=True)
    return 2*(f@(A*A+B*B))


def exact(D):
    # Only the secondary control has exchange symmetry in the conformal coordinate.
    def inv(x):
        w=1-x*x
        return .5*w*((D-x)**2-1)/(((D-x)**2-1)-w)
    return 4*pi*quad(inv,-1,1,epsabs=1.e-13,epsrel=1.e-13)[0]


def scans():
    data=[]
    grid=[]
    reg=[]
    for D in (3,4,6,10,20,40,80):
        reference=exact(D)
        values=[]
        for n in (16,32,64,128,256,512):
            C=coupling(D,n,n+15)
            model=factor(n,C)
            tests=probes(D,n,n+15)
            out=entropy(model,tests)
            values.append(out)
            grid.append(dict(D=D,n=n,plus=out[0],minus=out[1],gap=out[0]-out[1],
                         matched=out[2],exact=reference,error=out[2]-reference))
            if D in [3,10,80] and n in [64,512]:
                for eps in [1.e-6,1.e-9,1.e-12,1.e-14]:
                    a=entropy(model,tests,eps)
                    reg.append(dict(D=D,n=n,epsilon=eps,plus=a[0],minus=a[1],
                             gap=a[0]-a[1],matched=a[2],raw_max=max(model[3])))
        # Eliminate the leading n^-2 and n^-3 errors using three levels.
        def extrap(v):
            return (32*v[-1]-12*v[-2]+v[-3])/21
        top=extrap(values)
        drift=max(abs(top-extrap(values[:-1])))
        plus,minus,parity,t1,t2=top
        gap=plus-minus
        scaled=gap*D**2
        # Zero of the cross term against a nontrivial linear combination.
        null=(t1-t2)/gap
        data.append(dict(D=D,plus=plus,minus=minus,gap=gap,scaled=scaled,limit=LEAD,
                         ratio=scaled/LEAD,matched_error=parity-reference,drift=drift,
                         null_shift=null,precision=gap/2))
        assert drift<1.e-6 and abs(parity-reference)<1.e-6
        if D in [40,80]:
            assert abs(scaled/LEAD-1)<.01
    save("twowindows-grid",grid)
    save("twowindows-regulator",reg)
    save("twowindows-data",data)


def controls():
    out=[]
    for n in [16,32,64,128,256,512]:
        v=probes(3,n,n+15)
        z=entropy(factor(n,np.zeros((n,n))),v)
        for q in [n+1,2*n+1]:
            C=coupling(3,n,q)
            a=entropy(factor(n,C),probes(3,n,q))
            out.append(dict(n=n,quadrature=q,gap=a[0]-a[1],matched_error=a[2]-exact(3),
                        uncoupled=z[0],uncoupled_gap=z[0]-z[1],independent_limit=BASE))
        assert abs(z[0]-z[1])<1.e-10
    save("twowindows-control",out)
    # Independent check of the single-window response and leading prefactor.
    def gram(y):
        t=np.tanh(y)
        return 4/pi*quad(lambda z: np.arctanh(z)/(z*(1-t*t*z*z)),0,1,
                          epsabs=1.e-10,epsrel=1.e-10)[0]
    calc=[]
    for y in [0.,.25,.5,1.,2.,3.,4.]:
        v=gram(y)
        ref=pi/2+2*y*y/pi
        calc.append(dict(y=y,integral=v,formula=ref,error=v-ref))
        assert abs(v-ref)<1.e-7
    save("twowindows-gram",calc)
    n=ceil(2*log(100)/(.99**2))
    save("twowindows-test",[dict(first=1,second=-1,threshold=0,span=2,bias=.01,n=n,
                                risk=exp(-n*(.99**2)/2))])


if __name__=="__main__":
    scans()
    controls()
