"""53F. Which overlap powers fit in a complex wave space?"""
from math import sqrt, pi
import numpy as np
from scipy.integrate import quad
from scipy.stats import binom
from common import save


def lift(x,r,s):
    v=np.array([1j])
    for _ in range(r):
        v=np.kron(v,x)
    for _ in range(s):
        v=np.kron(v,x.conj())
    return v


def orbit(m,r,s,rng):
    X=rng.normal(size=(m,9))+1j*rng.normal(size=(m,9))
    X/=np.linalg.norm(X,axis=0)
    Y=np.array([lift(x,r,s) for x in X.T]).T
    G=X.conj().T@X
    H=Y.conj().T@Y
    expected=G**r*G.conj()**s
    err=np.max(abs(H-expected))
    # An independent read of the first tensor coordinate. Also compare all-match angles.
    q=abs(Y.reshape(m,-1,9))**2
    first=q.sum(axis=1)
    overlap=abs(Y[[j*((m**(r+s)-1)//(m-1)) for j in range(m)]])**(2/(r+s))
    delta=np.max(abs(first-overlap))
    assert max(err,delta)<1e-9
    return dict(paths=m,forward=r,reverse=s,dimension=len(Y),gram=err,reader=delta,
                normalization=max(abs(first.sum(axis=0)-1)))


def kernel(t,ang,h,d):
    z=1-t+t*np.exp(1j*ang)
    return abs(z)**h*np.exp(1j*d*np.angle(z))


def circle(t,h,d,j):
    f=lambda x:(kernel(t,x,h,d)*np.exp(-1j*x*j)).real
    val=quad(f,-pi,pi,epsabs=1e-13,epsrel=1e-13)[0]/(2*pi)
    out=[]
    for N in (3,5,9,17,33,65):
        a=2*pi*np.arange(N)/N
        G=kernel(t,a[None,:]-a[:,None],h,d)
        u=np.exp(-1j*j*a)/N
        coeff=(u.conj()@G@u).real
        mineig=np.linalg.eigvalsh(G/N)[0]
        out.append(dict(degree=h,charge=d,t=t,mode=j,points=N,integral=val,
                        coefficient=coeff,minimum=mineig,error=abs(coeff-val)))
    assert out[-1]["error"]<1e-9
    return out


def main():
    rng=np.random.default_rng(5306)
    orb=[orbit(m,r,s,rng) for m in (3,4,7) for r,s in ((1,0),(0,1),(1,1),(2,1),(3,2))]
    save("idlepaths-orbit",orb)
    lat=[]
    for h,d,j in [(1,1,1),(2,0,2),(3,1,-1),(5,1,-3),(1.5,0,2),(3,0,3),
                  (2,4,-1),(3,-5,1),(4.5,1,-3),(2,1,-2),(5,1,4)]:
        for t in (.05,.15,.3):
            lat.extend(circle(t,h,d,j))
    save("idlepaths-data",lat)
    comp=[]
    for h in range(1,9):
        A=2**(-h/2)
        comp.append(dict(degree=h,charge=h%2,overlap=A,exponent=2/h,record=A**(2/h),
                         dark=(1-A)/2,ordinary_exponent=A*A))
    save("idlepaths-reference",comp)
    # Two-path and missing-record controls.
    out=[]
    for x in (.1,.3,.5,.7,.9):
        f=lambda t:t*t/(t*t+(1-t)**2)
        out.append(dict(t=x,binary=f(x),binary_sum=f(x)+f(1-x),
                        three_sum=f(x)+2*f((1-x)/2),miss=1-x*x-(1-x)**2))
    save("idlepaths-controls",out)
    p=comp[0]["dark"]+.005
    q=comp[2]["dark"]-.005
    k=int(binom.ppf(.975,1000,p))+1
    row=dict(n=1000,threshold=k,p=p,q=q,size=binom.sf(k-1,1000,p),
             power=binom.sf(k-1,1000,q))
    save("idlepaths-power",[row])
    print(row,max(r["gram"] for r in orb),max(r["reader"] for r in orb),
          max(r["error"] for r in lat if r["points"]==65))


if __name__=="__main__":
    main()
