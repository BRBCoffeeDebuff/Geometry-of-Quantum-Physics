"""39M. A bounded energy return, discrete solves and a continuum enclosure."""
from decimal import Decimal as Dec, localcontext
from fractions import Fraction as Rat
from math import sqrt,pi
import numpy as np
from scipy.linalg import helmert,eigh
from scipy.optimize import brentq,minimize
from common import save
from ending import bandwidth


def cells(n):
    edges=np.r_[-1.,np.arange(n+1)/n]
    z=edges.astype(np.longdouble)
    d=abs(z[:,None]-z[None,:])
    g=d*d*(.5*np.log(np.where(d==0,1,d))-.75)/np.longdouble(pi)
    return edges,np.asarray(np.diff(np.diff(g,axis=1),axis=0),float)


def spectral(n,K):
    H=helmert(n)*sqrt(n)
    y=np.r_[1.,-np.ones(n)]
    D,V=eigh(H@K[1:,1:]@H.T)
    assert min(D)>0
    G=H.T@V
    g=G.T@(K@y)[1:]
    def at(budget):
        assert budget>=2
        if budget==2:
            return y.copy(),None
        def excess(mu):
            return np.sum((g/(D+mu))**2)-(budget-2)
        lam=brentq(excess,0,100,xtol=5e-16) if excess(0)>0 else 0.
        return y+np.r_[0.,-G@(g/(D+lam))],lam
    return at


def direct(n,K,budget):
    def y(x):
        return np.r_[1.,x]
    z=minimize(lambda x:y(x)@K@y(x),-np.ones(n),jac=lambda x:2*(K@y(x))[1:],
               constraints=[dict(type="eq",fun=lambda x:x.sum()+n,jac=lambda x:np.ones(n)),
                            dict(type="ineq",fun=lambda x:budget-1-x@x/n,jac=lambda x:-2*x/n)],
               method="SLSQP",options=dict(ftol=2e-12,maxiter=1000))
    assert z.success,z.message
    return z.fun


def certify(y,mu):
    # Rational feasible waveform and enclosure independent of eigensolver accuracy.
    n=len(y)-1
    assert n==128
    base=10**9
    precision=10**21
    v=[round(float((t+1)*.999999)*base)-base for t in y[1:]]
    v[-1]=-n*base-sum(v[:-1])
    E=1+Rat(sum(t*t for t in v),n*base**2)
    B=Rat(9,4)
    assert E<B and sum(v)==-n*base
    lam=Rat(round(mu*base),base)
    assert lam>0
    # All distances k/128 are exact decimals. Enclose every corner to 1e-18.
    with localcontext() as ctx:
        ctx.prec=55
        pi0=Dec("3.1415926535897932384626433832795028841971693993751")
        def atan_bounds(q):
            partial=sum(Rat((-1)**j,(2*j+1)*q**(2*j+1)) for j in range(50))
            return partial,partial+Rat(1,101*q**101)
        a0,a1=atan_bounds(5)
        b0,b1=atan_bounds(239)
        assert Rat(pi0)-Rat(1,10**48)<16*a0-4*b1<16*a1-4*b0<Rat(pi0)+Rat(1,10**48)
        G=[0]
        for j in range(1,2*n+1):
            z=Dec(j)/n
            G.append(int(precision*z*z*(z.ln()/2-Dec(".75"))/pi0))
    def corner(a,b,c,d):
        return G[abs(b-d)]-G[abs(a-d)]-G[abs(b-c)]+G[abs(a-c)]
    edges=[-n]+list(range(n+1))
    cells=list(zip(edges,edges[1:]))
    x=[base]+v
    action_terms=[sum(corner(a,b,c,d)*s for (c,d),s in zip(cells,x)) for a,b in cells]
    A=Rat(sum(j*k for j,k in zip(x,action_terms)),precision*base**2)
    size=Rat(sum(abs(t) for t in x),base)
    err=Rat(4,10**18)
    F=[Rat(n*z,precision*base)+lam*Rat(r,base) for z,r in zip(action_terms[1:],v)]
    residual=max(abs(xi-sum(F)/n) for xi in F)+2*n*err*size
    gap=lam*(B-E)+(residual**2+E/(9*n*n))/lam
    lo,hi=A-err*size**2-gap,A+err*size**2
    # Round OUT, including output serialization.
    out=10**9
    floor=lo.numerator*out//lo.denominator
    ceil=-((-hi.numerator*out)//hi.denominator)
    assert ceil-floor<out//1000
    save("afford-proof",[dict(n=n,denom=base,lambda_numerator=int(lam*base),energy=float(E),
                             lower_nano=floor,upper_nano=ceil,width_nano=ceil-floor,
                             residual_bound=float(residual))])
    save("afford-pulse",[dict(j=j,numerator=t,power_normalized=t/base) for j,t in enumerate(v)])
    return floor/out,ceil/out


def main():
    grid=[]
    for n in [4,8,16,32,64,128,256,512]:
        edges,K=cells(n)
        at=spectral(n,K)
        for B in [2.,2.01,2.1,2.25,2.5,3.,4.]:
            y,lam=at(B)
            A=y@K@y
            E=1+y[1:]@y[1:]/n
            assert abs(y[1:].mean()+1)<1e-9 and E<=B+1e-9
            check=None
            if n<=32 and B>2:
                check=direct(n,K,B)
                assert abs(check-A)<1e-8
            grid.append(dict(n=n,B=B,action=A,energy=E,peak=max(abs(y)),lam=lam,check=check))
            if B==2.25 and n==128:
                low,high=certify(y,lam)
            if n==512 and B==2.25:
                assert low<=A<=high
    save("afford-grid",grid)
    rows=[]
    bands=[]
    for name,split,mode in [("flat",.25,0),("quarter",.25,1),("reversed",.25,-1)]:
        d=.5*sqrt((1-split)/split) if mode else 0.
        y=np.array([1.,-1.-d,-1.+d*split/(1-split)])
        edges=np.array([-1.,0.,split,1.])
        if mode<0:
            y[1:]=y[1:][::-1]
            edges[2]=1-split
        _,K=cells(4)
        y4=np.r_[1.,np.repeat(y[1:],np.round(np.diff(edges)[1:]*4).astype(int))]
        A=y4@K@y4
        E=(np.diff(edges)*y)@y
        assert abs(E-(2.25 if mode else 2.))<1e-10 and abs(np.diff(edges)@y)<1e-12
        rows.append(dict(case=name,switch=edges[2],first=y[1],second=y[2],energy=E,action=A,
                         gap_upper=A-low,gap_lower=A-high,with_error=A-low+.005))
        for omega in [32,256,2048,8192]:
            obs=bandwidth(edges,y,omega)
            assert -1e-10<A-obs<E/omega
            bands.append(dict(case=name,omega=omega,observed=obs,error=A-obs,cap=E/omega))
    save("afford-data",rows)
    save("afford-band",bands)
    curve=[]
    _,K=cells(128)
    at=spectral(128,K)
    for B in np.linspace(2.,4.,101):
        y,lam=at(B)
        curve.append(dict(B=B,action=y@K@y,peak=max(abs(y)),lam=lam))
    save("afford-profile",curve)


if __name__=="__main__":
    main()
