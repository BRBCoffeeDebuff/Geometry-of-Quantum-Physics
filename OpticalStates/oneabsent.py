"""46C. A missing count, measured by one quiet arm and one small tap."""
from math import sqrt,pi,exp,gamma
import numpy as np
from numpy.polynomial.laguerre import laggauss
from emptyrow import splitter
from common import save


def inputs():
    def pure(v):
        return np.outer(v,np.conj(v))/np.vdot(v,v)
    return dict(plus=pure([1.,1.]),mix=np.eye(2)/2,winding=pure([1.,1j,2.,-1j]),
                false=np.array([[0,0,sqrt(2)],[0,2,0],[sqrt(2),0,1.]])/3,
                odd=pure([0.,1.,0.,-1.]),blank=pure([1.]))


def kernel(H,z):
    # Polynomial after removing the common Gaussian.
    v=[np.ones_like(z,dtype=complex)]
    for n in range(1,len(H)):
        v.append(v[-1]*z/sqrt(n))
    return np.einsum("i...,ij,j...->...",np.conj(v),H,v).real


def tap(H,z,r,n,k):
    t,w=laggauss(n)
    u=np.sqrt(t)[:,None]*np.exp(2j*pi*np.arange(k)/k)
    h=sqrt(r/2)*u
    delta=kernel(H,z+h)*kernel(H,z-h)-kernel(H,z)**2
    return exp(-2*abs(z)**2)*(w@np.mean(delta,axis=1))


def mixed(A,B):
    # Full two-input density transformation, including cross-shell coherences.
    n=len(A)
    beams=np.zeros(((2*n-1)**2,n*n))
    for i in range(n):
        for j in range(n):
            wave=splitter(i,j)
            for k,v in enumerate(wave):
                beams[k*(2*n-1)+i+j-k,i*n+j]=v
    assert np.max(abs(beams.T@beams-np.eye(n*n)))<1.e-12
    return (beams@np.kron(A,B)@beams.T).reshape((2*n-1,)*4)


def blocks(Y,z):
    m=len(Y)
    v=[exp(-abs(z)**2)]
    for i in range(1,m):
        v.append(v[-1]*sqrt(2)*z/sqrt(i))
    return np.einsum('j,jdld,l->d',np.conj(v),Y,v).real


def evaluate():
    result=[]
    grid=[]
    for name,H in inputs().items():
        Y=mixed(H,H)
        for z in (0.,.2,.6,1.1j,.35+.42j):
            cond=blocks(Y,z)
            first=cond[1] if len(cond)>1 else 0.
            for r in (.5,.1,.025,.005):
                expected=sum(x*r**j for j,x in enumerate(cond) if j>0)
                for n,k in [(2,4),(2,24),(12,4),(12,24),(32,64)]:
                    d=tap(H,z,r,n,k)
                    grid.append(dict(case=name,x=float(np.real(z)),y=float(np.imag(z)),
                             tap=r,radial=n,angular=k,error=abs(d-expected)))
                    if n==32 or (n==12 and k==24):
                        assert abs(d-expected)<1.e-9
                result.append(dict(case=name,x=float(np.real(z)),y=float(np.imag(z)),
                             tap=r,quadrature=d,number=expected,slope=d/r,limit=first))
    save("oneabsent-data",result)
    save("oneabsent-grid",grid)


def conditional():
    H=inputs()
    base=H["plus"]
    cases=[("pure",base,base),("independent",H["mix"],H["mix"])]
    rows=[]
    for phi in (pi/3,pi/2,pi):
        v=np.array([1,np.exp(1j*phi)])/sqrt(2.)
        cases.append(("offset_"+str(round(phi,5)),base,np.outer(v,v.conj())))
    minus=base*np.array([[1,-1],[-1,1]])
    for name,A,B in cases+[("common_coin",None,None)]:
        Y=(mixed(A,B) if A is not None else .5*(mixed(base,base)+mixed(minus,minus)))
        P=np.einsum('jdjd->d',Y).real
        for r in (.01,.05,.1,.2,.4,.8):
            event=P[1]*r+P[2]*r*r
            rows.append(dict(case=name,tap=r,empty=P[0],one=P[1],two=P[2],event=event))
    save("oneabsent-output",rows)
    rows=[]
    for t in (.01,.1,.5,1.,2.,4.,8.,16.,32.):
        # Independent coherent signs. Half the pairs have a difference wave of power 2t.
        for r in (.01,.1,.4):
            rows.append(dict(t=t,tap=r,first=t*exp(-2*t),
                             event=.5*(exp(-2*t*(1-r))-exp(-2*t)),
                             impurity=.5*(1-exp(-4*t)),distance=.5*(1-exp(-2*t))))
    save("oneabsent-weak",rows)


def radial():
    rows=[]
    for a in (1.,1.5,2.,3.5):
        for r in (.5,.2,.05,.01,.001):
            joint=(r/2)**(2*a)*gamma(2*a+1)/gamma(a+1)**2
            rows.append(dict(power=a,tap=r,zero_joint=joint,ratio=joint/r,
                              peak=exp(-a)*a**a/gamma(a+1)))
    save("oneabsent-radial",rows)


def event(P,r,eta,d):
    return (1-d)*sum(p*((1-eta*(1-r))**n-(1-d)*(1-eta)**n) for n,p in enumerate(P))


def decision():
    rows=[]
    for r in (.39,.40,.41):
        for eta in (.94,.95,.96):
            for d in (0.,.0005):
                hi=event([.875,0.,.125],r,eta,d)
                lo=event([.625,.25,.125],r,eta,d)
                rows.append(dict(tap=r,eta=eta,dark=d,pure=hi,mixed=lo))
    save("oneabsent-loss",rows)
    high=.125*(.06+.96*.41)**2+.0005+.004
    low=.9995*(.25*(.94*.39)+.125*(.94*.39)**2)-.004
    cut=.067
    save("oneabsent-test",[dict(n=n,low=low,high=high,cut=cut,
                   false=exp(-2*n*(low-cut)**2),miss=exp(-2*n*(cut-high)**2))
              for n in (1400,1600,1700,1800,2000)])


if __name__=="__main__":
    evaluate()
    conditional()
    radial()
    decision()
