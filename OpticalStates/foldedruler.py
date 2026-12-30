"""47T. Coherent displacement ruler. Primal folded waves and a spectral dual."""
from math import pi,sqrt,ceil,exp
import numpy as np
from scipy.optimize import minimize,brentq
from scipy.special import eval_genlaguerre,gammaln
from scipy.linalg import eigh,eigvalsh
from scipy.stats import binom
from common import save
from wavecall import lowest


def operators(N,d,m):
    # Exact Hermite cosine matrix elements in real arithmetic, including harmonics of V^2.
    i,j=np.indices((N,N))
    a=np.minimum(i,j)
    b=abs(i-j)
    out=[np.eye(N)]
    for r in range(1,2*m+1):
        t=r*r*d*d/2
        y=np.exp(.5*(gammaln(a+1)-gammaln(a+b+1)+b*np.log(t)-t))
        out.append(y*eval_genlaguerre(a,b,t)*np.where(b%2,0,(-1)**(b//2)))
    return np.array(out)


def best(N,d,m):
    mat=operators(N,d,m)
    H=np.diag(2*np.arange(N)+1.)
    def trial(x):
        A=H+np.tensordot(x,mat[1:m+1],axes=(0,0))
        e,u=eigh(A,subset_by_index=[0,0])
        u=u[:,0]
        return -e[0],-np.einsum("i,j,kij->k",u,u,mat[1:m+1])
    opt=minimize(trial,np.zeros(m),method="BFGS",jac=True,tol=1.e-10)
    x=opt.x
    V=np.tensordot(x,mat[1:m+1],axes=(0,0))
    e,v=eigh(H+V,subset_by_index=[0,0])
    beta=2*N+1-np.sum(abs(x))
    assert e[0]<beta
    # P V(I-P) V P by multiplying the Fourier series before compression.
    c=np.r_[x[::-1],0.,x]/2
    c2=np.convolve(c,c)
    c2[2*m]/=2
    V2=2*np.tensordot(c2[2*m:],mat,axes=(0,0))
    D=V2-V@V
    assert eigvalsh(D)[0]>-1.e-8
    def bound(z):
        return eigvalsh(H+V-D/(beta-z),subset_by_index=[0,0])[0]-z
    lb=brentq(bound,0.,e[0]+1.e-7,xtol=1.e-12)
    return x,v[:,0],lb,e[0],np.linalg.norm(opt.jac)


def primal(d,v,L,edge=26.):
    period=2*pi/d
    K=ceil(edge/period)
    q=(np.arange(-L*K-L//2,L*K+L//2)/L)*period
    older=np.zeros_like(q)
    last=np.pi**(-.25)*np.exp(-q*q/2)
    y=np.zeros_like(q)
    dy=np.zeros_like(q)
    for n,c in enumerate(v):
        y+=c*last
        dy+=c*(sqrt(2*n)*older-q*last)
        older,last=last,sqrt(2/(n+1))*q*last-sqrt(n/(n+1))*older
    # Smooth compact taper before repeating, leaving at least one full central period.
    t=np.clip((abs(q)-edge+2)/2,0.,1.)
    f=(1+np.cos(pi*t))/2
    df=-np.sign(q)*pi/4*np.sin(pi*t)
    dy=f*dy+df*y
    y=f*y
    def fold(a):
        return np.tile(a.reshape(-1,L).sum(axis=0),2*K+1)
    g=fold(y*y)
    assert g.min()>1.e-8
    u=y/np.sqrt(period*g)
    du=(dy-y*fold(y*dy)/g)/np.sqrt(period*g)
    dp=period/L
    Q=(du@du)*dp
    P=((q*u)@(q*u))*dp
    assert abs(dp*(u@u)-1)<1.e-10
    def overlap(z):
        return dp*np.sum(u*u*np.exp(1j*q*z))
    return Q,P,q,u,overlap


def main():
    rows=[]
    mesh=[]
    overlaps=[]
    for d in (2.,1.,1.5,2.5,3.):
        for N,m in [(32,3),(64,5),(112,8)]:
            a,v,lo,ritz,grad=best(N,d,m)
            for L in (32,128,512):
                Q,P,q,u,ov=primal(d,v,L)
                hi=Q+P
                mesh.append(dict(d=d,N=N,m=m,L=L,lower=(lo-1)/2,upper=(hi-1)/2,
                                 gap=(hi-lo)/2,ritz=ritz,grad=grad))
            assert hi>=lo-1.e-9
        vac=primal(d,[1.],512)
        price=(hi-1)/2
        assert price<(lowest(d)-1)/2 and price<(vac[0]+vac[1]-1)/2+1.e-9
        rows.append(dict(d=d,lower=(lo-1)/2,upper=price,gap=(hi-lo)/2,position=(lowest(d)-1)/2,
                         base=(vac[0]+vac[1]-1)/2,P2=P,Q2=Q,flat=pi*pi/(3*d*d)))
        if d==2.:
            assert hi-lo<.0002
            for j in list(range(1,11))+[.8,1.05,1.2]:
                overlaps.append(dict(j=j,shift=j*d,returnprob=abs(ov(j*d))**2,
                                     vacuum=exp(-.5*(j*d)**2)))
            assert max(a["returnprob"] for a in overlaps[:10])<1.e-20
            x=np.linspace(-5.,5.,501)
            amp=np.array([(np.cos(q*t)@u)*(2*pi/d/L)/sqrt(2*pi) for t in x])
            assert abs(np.trapezoid(amp*amp,x=x)-1)<.01
            save("foldedruler-wave",[dict(x=t,amplitude=b,density=b*b) for t,b in zip(x,amp)])
            save("foldedruler-dual",[dict(j=i+1,value=w) for i,w in enumerate(a)])
    save("foldedruler-data",rows)
    save("foldedruler-grid",mesh)
    save("foldedruler-overlap",overlaps)
    # Fair neighboring labels, project onto zero shift. Also report the vacuum Helstrom risk.
    a=.002
    b=.5*exp(-2)-.002
    for n in range(1,10000):
        cut=int(binom.ppf(.99,n,a))+1
        e1=binom.sf(cut-1,n,a)
        e2=binom.cdf(cut-1,n,b)
        if max(e1,e2)<.01:
            break
    assert max(e1,e2)<.01
    save("foldedruler-test",[dict(n=n,cut=cut,alpha=e1,beta=e2,
                                  vacuumopt=.5*(1-sqrt(1-exp(-2))),vacuumproject=.5*exp(-2))])


if __name__=="__main__":
    main()
