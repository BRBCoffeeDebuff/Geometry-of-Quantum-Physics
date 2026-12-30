"""51A. Perfect lists on a hexagon of temporal displacements."""
from itertools import product
from math import sqrt,pi
import numpy as np
from scipy.optimize import brentq
from scipy.linalg import null_space
from common import save
from howmany import fock

def cubic(x):
    return 9*x**3-13*x**2+27*x-15


hstar=brentq(cubic,0,1,xtol=1.e-15)
angle=np.arange(6)*pi/3
F=np.exp(1j*np.outer(angle,np.arange(-2,3)))
wrongs=[np.arange(3)+3*np.array(bits) for bits in product([0,1],repeat=3)]
sub=[null_space(F[z]) for z in wrongs]
A=np.array([0,1,0,0,-1])/4
B=np.array([-1,0,0,1,0])/4


def modes(h):
    return np.array([fock(np.array([1,sqrt((1+h)/2)*np.exp(1j*x),
                        sqrt((1-h)/2)*np.exp(-1j*x)])/sqrt(2),2) for x in angle]).T


def check(h):
    V=modes(h)
    G=V.conj().T@V
    p=np.linalg.norm(V@F.conj()/6,axis=0)**2
    a,b=A@p,B@p
    T=a+b
    alpha,beta=p[0],p[-1]
    u,v=alpha-a*a/T,beta-b*b/T
    possible=abs(h)<=hstar+1.e-13
    assert possible==(min(u,v)>=-1.e-13)
    r,Z=(a/T,A) if h>=0 else (b/T,B)
    witness=np.eye(5)[0 if h>=0 else -1]-2*r*Z+r*r*(A+B)
    margin=witness@p
    assert abs(margin-(u if h>=0 else v))<1.e-9
    slack=min(np.linalg.eigvalsh(M.conj().T@(witness[:,None]*M)).min() for M in sub)
    assert slack>=-1.e-10
    err=max(abs(F.conj()@np.diag(p)@F.T-G).ravel())
    loss=0.
    if possible:
        polynomials=[np.convolve([-1.,2.,-2.,1.],[a,-b])/sqrt(T),
                     sqrt(max(0,u))*np.array([-1.,0.,0.,1.,0.]),
                     sqrt(max(0,v))*np.array([0.,-1.,0.,0.,1.])]
        rows=[]
        for z in polynomials:
            for j in range(6):
                rows.append(np.roll(F@z,j)/sqrt(6))
        Y=np.array(rows)
        # Recover the amplitude map on the occupation span, not just its diagonal.
        L=Y@np.linalg.pinv(V,rcond=1.e-10)
        O=L@V
        out=abs(O)**2
        loss=np.minimum(out[:,:3],out[:,3:]).sum()/6
        err=max(err,abs(O-Y).max(),abs(O.conj().T@O-G).max(),
                abs(L.conj().T@L-V@np.linalg.pinv(V,rcond=1.e-10)).max(),loss)
    else:
        assert margin<0
    assert err<1.e-8
    floor=(min(0,margin)/(2*np.linalg.norm(witness,np.inf)))**2/2
    return dict(hand=h,possible=int(possible),left=u,right=v,margin=margin,slack=slack,
                bound=floor,defect=err,constructed_error=loss if possible else "")


def main():
    data=[check(h) for h in np.linspace(-1,1,801)]
    save("tilted-data",data)
    checks=[check(h) for h in [0.,.5,.75,.9,1.]+[s*(hstar+d) for s in [-1,1] for d in [-1.e-6,0.,1.e-6]]]
    save("tilted-checks",checks)
    print(hstar,max(z["defect"] for z in data+checks),checks[2])


if __name__=="__main__":
    main()
