"""51X. Regular rotation families compressed to three labels."""
from math import pi,sqrt,sin
from itertools import product
import numpy as np
from scipy.special import roots_legendre
from common import save


def polygon(q):
    b,r=divmod(q,3)
    return ((3-r)*sin(b*pi/q)+r*sin((b+1)*pi/q))/(q*sin(pi/q))


def exhaustive(q):
    z=np.exp(2j*pi*np.arange(q)/q)
    best=0.
    for lab in product(range(3),repeat=q-1):
        w=[0j,0j,0j]
        w[0]=1.
        for u,h in zip(z[1:],lab):
            w[h]+=u
        best=max(best,sum(abs(a) for a in w)/q)
    assert abs(best-polygon(q))<1.e-11
    return best


def measure(q):
    centers=2*pi*np.arange(q)/q
    V=np.exp(-1j*np.outer(centers,np.arange(3)))/sqrt(q)
    gram=np.max(abs(V.conj().T@V-np.eye(3)))
    if q==2:
        assert gram>.99
        return None
    assert gram<1.e-10
    c=np.array([3.,sqrt(6.),1.])/4
    h=np.array_split(np.arange(q),3)
    angles=np.array([np.angle(np.exp(1j*centers[idx]).sum()) for idx in h])
    cuts=np.sort(np.r_[0.,2*pi,(angles+pi/2)%(2*pi),(angles-pi/2)%(2*pi)])
    x,w=roots_legendre(16)
    points=(cuts[:-1,None]+cuts[1:,None]+np.diff(cuts)[:,None]*x)/2
    u=points.ravel()
    state=c*np.exp(1j*np.outer(u,np.arange(3)))
    elementary=abs(state@V.T)**2
    reduced=np.column_stack([elementary[:,idx].sum(axis=1) for idx in h])
    assert np.max(abs(reduced.sum(axis=1)-1.))<1.e-10
    risk=np.sum(reduced*(np.cos(u[:,None]-angles)<0),axis=1)
    val=np.diff(cuts)@risk.reshape(points.shape)@w/(4*pi)
    e=.5-sqrt(6)*polygon(q)/(2*pi)
    assert abs(val-e)<1.e-8
    return dict(q=q,factor=polygon(q),integrated=val,minimum=e,gram_error=gram)


def main():
    measure(2)
    scan=[measure(q) for q in [3,4,5,6,7,8,9,10,12,15,24,60,120,999,4096]]
    save("polyclock-data",scan)
    save("polyclock-brute",[dict(q=q,codes=3**(q-1),maximum=exhaustive(q),
                                formula=polygon(q)) for q in range(3,11)])
    cap=3*sqrt(3)/(2*pi)
    save("polyclock-curve",[dict(q=q,rate=.5-sqrt(6)*polygon(q)/(2*pi),
                           continuous=.5-sqrt(6)*cap/(2*pi)) for q in range(3,73)])
    print(scan[:2],max(abs(r["integrated"]-r["minimum"]) for r in scan))


if __name__=="__main__":
    main()
