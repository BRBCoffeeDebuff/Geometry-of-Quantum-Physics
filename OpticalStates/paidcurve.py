"""51F. The finite-sector curve and the price of variable photon number."""
from math import pi,factorial,exp
import mpmath as mp
import numpy as np
from scipy.optimize import linprog
from scipy.stats import poisson
from scipy.special import roots_legendre
from common import save

mp.mp.dps=65


def semicircle(k):
    j=np.arange(-k,k+1)
    d=j[:,None]-j[None,:]
    W=.5*np.sinc(d/2)*(-1.)**d
    vals,V=np.linalg.eigh(W)
    return vals[0],V[:,0]


def moment(k):
    # Even functions in x=cos(theta), arcsine weight, dimension k+1.
    def half(j):
        return mp.gamma((j+1)/2)/(2*mp.sqrt(mp.pi)*mp.gamma((j+2)/2))
    T=mp.matrix(k+1)
    W=mp.matrix(k+1)
    for i in range(k+1):
        for j in range(k+1):
            v=half(i+j)
            T[i,j]=v*(1+(-1)**(i+j))
            W[i,j]=v*(-1)**(i+j)
    L=mp.cholesky(T)**-1
    return mp.eigsy(L*W*L.T,eigvals_only=True)[0]


def disconnected(k):
    j=np.arange(-k,k+1)
    D=j[:,None]-j[None,:]
    # Choose the wrong endpoints where cos(3 theta)<0.
    W=np.where(D%3==0,.5*np.sinc(D/6)*(-1.)**(D//3),0.)
    return np.linalg.eigvalsh(W)[0]


def main():
    data=[]
    e=[]
    for k in range(17):
        value=moment(k)
        err,c=semicircle(k)
        other=disconnected(k)
        dif=abs(err-float(value))
        assert dif<1.e-9 and other>=err-1.e-9
        if k:
            assert value<e[-1]/2
        data.append(dict(k=k,error=mp.nstr(value,27),double=err,disconnected=other,
                         difference=dif,relative=dif/float(value),ratio=float(value/e[-1]) if k else ""))
        e.append(value)
    assert abs(e[2]-(mp.mpf(".5")-mp.sqrt(22)/(3*mp.pi)))<mp.mpf("1.e-55")
    save("paidcurve-data",data)
    v,c=semicircle(2)
    x,w=roots_legendre(128)
    t=pi+pi*x/2
    wrong=w@abs(np.exp(1j*np.outer(t,np.arange(-2,3)))@c)**2/4
    assert abs(v-wrong)<1.e-9
    # Test the moment disc used in the independent k=2 proof.
    disk=[]
    for u in np.linspace(0,1,101):
        b=(1-u*u)*np.exp(2j*pi*np.arange(256)/256)-u**3/3
        val=2*u*u+abs(b)**2+abs(u*u+2*u*b)
        assert val.max()<=22/9+1.e-10 and val.max()<=val[0]+1.e-10
        disk.append(dict(u=u,peak=val.max(),real=val[0],upper=22/9))
    save("paidcurve-disk",disk)
    grid=[]
    for B in np.linspace(0,5,101):
        l=int(B)
        vals=np.array(e,dtype=float)
        pc=(1-B+l)*vals[l]+(B-l)*vals[l+1]
        lp=linprog(vals*1.e6,A_eq=np.array([np.ones(len(e)),np.arange(len(e))]),
                   b_eq=[1,B],method="highs")
        assert lp.success and abs(lp.fun/1.e6-pc)<1.e-9
        # Poisson comparison, assigning chance above the tabulated cutoff.
        mass=np.array([exp(-B)*B**i/factorial(i) for i in range(len(e))])
        grid.append(dict(B=B,error=pc,lp=lp.fun/1.e6,poisson=mass@vals+.5*poisson.sf(len(e)-1,B)))
    save("paidcurve-budget",grid)
    print(data[2],data[-1],wrong)


if __name__=="__main__":
    main()
