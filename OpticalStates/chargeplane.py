"""40X. Compare calibrated two-current rotations with rank-two charge symmetries."""
from fractions import Fraction
from itertools import product
from math import pi, sqrt, acos, ceil, log, exp, degrees, gcd, isqrt
import numpy as np
from common import save

TARGETS=[("primary",pi/6),("held70",acos(sqrt(.7))),("held45",pi/4)]
SEED=402026
CARTAN=np.array([[1/sqrt(2),1/sqrt(6)],[-1/sqrt(2),1/sqrt(6)],[0.,-2/sqrt(6)]])


def rot(theta):
    c,s=np.cos(theta),np.sin(theta)
    return np.array([[c,-s],[s,c]])


def fidelity(M,R):
    return (np.sum(M*R)/2)**2


def coincidence(M,R):
    # Explicit reference, output overlap includes projections exactly once.
    b=np.eye(2).reshape(4)/sqrt(2)
    return abs((np.kron(R,np.eye(2))@b).conj()@(np.kron(M,np.eye(2))@b))**2


def symmetries(G,h):
    B=np.linalg.cholesky(G).T
    for vals in product(range(-h,h+1),repeat=4):
        A=np.array(vals).reshape(2,2)
        if np.array_equal(A.T@G@A,G):
            yield B@A@np.linalg.inv(B)


def lattice():
    rows=[]
    for kind,G in [('oblique',[[4,1],[1,6]]),('rectangle',[[2,0],[0,4]]),
                   ('square',[[4,0],[0,4]]),('hexagon',[[4,-2],[-2,4]]),
                   ('A1xA1',[[2,0],[0,2]]),('A2',[[2,-1],[-1,2]]),
                   ('skew_basis',[[4,12],[12,40]])]:
        G=np.array(G)
        for h in [1,2,4,8,12]:
            # Deliberately widen the integer box for the last, skew case.
            if h>2 and kind!='skew_basis':
                continue
            mats=list(symmetries(G,h))
            for label,theta in TARGETS:
                R=rot(theta)
                direct=[coincidence(M,R) for M in mats]
                maxerr=max(abs(fidelity(M,R)-f) for M,f in zip(mats,direct))
                assert maxerr<1.e-10
                rows.append(dict(lattice=kind,entry_range=h,count=len(mats),target=label,
                            probability=max(direct),error=maxerr))
    assert rows[-1]['count']==8
    save('chargeplane-data',rows)
    return rows


def enhanced():
    rng=np.random.default_rng(SEED)
    rows=[]
    for dim in [2,3]:
        D=(np.array([[1.],[-1.]])/sqrt(2) if dim==2 else CARTAN)
        H=np.array([np.diag(v) for v in D.T])
        for count in [64,1024,8192]:
            Z=(rng.normal(size=(count,dim,dim))+1j*rng.normal(size=(count,dim,dim)))
            U,T=np.linalg.qr(Z)
            phase=T.diagonal(axis1=1,axis2=2)
            U=U*(phase/abs(phase))[:,None,:]
            U=U/np.exp(1j*np.angle(np.linalg.det(U))/dim)[:,None,None]
            # Group conjugation of all traceless diagonal generators.
            out=U[:,None]@H[None,:,:,:]@U[:,None].conj().swapaxes(-1,-2)
            first=np.einsum('iab,njba->nij',H,out)
            independent=D.T@abs(U)**2@D
            error=np.max(abs(first-independent))
            assert error<1.e-10
            if dim==2:
                # A1 + center. Also test two independently rotated A1 factors.
                M=np.tile(np.eye(2),(count,1,1))
                M[:,0,0]=first[:,0,0].real
                two=M.copy()
                two[:,1,1]=np.roll(M[:,0,0],1)
                family=[("A1+line",M),("A1xA1",two)]
            else:
                family=[("A2",first.real)]
            for name,mat in family:
                for label,theta in TARGETS:
                    R=rot(theta)
                    prob=np.sum(mat*R,axis=(1,2))**2/4
                    loss=1-np.sum(mat**2,axis=(1,2))/2
                    rows.append(dict(family=name,draws=count,target=label,
                             mean_outside=loss.mean(),largest=prob.max(),error=error))
    save("chargeplane-enhanced",rows)
    return rows


def controls():
    rows=[]
    for label,theta in TARGETS:
        R=rot(theta)
        # Z^2 symmetry in a rotated observation frame, same powers as desired.
        reflection=rot(theta/2)@np.diag([1.,-1.])@rot(-theta/2)
        for name,M in [("free",R),("mirror",reflection),("hex",rot(pi/3)),
                        ("axis",np.eye(2)),("weak",.7*R)]:
            rows.append(dict(target=label,example=name,modes=2,power=M[0,0]**2,
                    probability=coincidence(M,R),outside=1-np.linalg.norm(M)**2/2))
        for n in [7,8,11,12,120,1000]:
            k=round(theta*n/(2*pi))
            x=2*pi*np.arange(n)/n
            V=np.column_stack((np.cos(x),np.sin(x)))*sqrt(2/n)
            # Permute all physical axes. Read only the two Fourier coordinates.
            U=np.roll(V,k,axis=0)
            M=V.T@U
            assert np.linalg.norm(U-V@M)<1.e-10
            rows.append(dict(target=label,example="cycle",modes=n,power=M[0,0]**2,
                    probability=coincidence(M,R),outside=np.linalg.norm(U-V@M)**2/2))
    save("chargeplane-controls",rows)


def sublattice():
    rows=[]
    # Enumerate by increasing denominator. The real 70/30 angle lies in quadrant one.
    for tol in [100,1000,10000]:
        for d in range(1,100000):
            found=False
            # Integer bounds include the full power tolerance, independent of
            # the parametrization by pairs of coprime integers.
            lo=isqrt((7*tol-10)*d*d//(10*tol))
            hi=isqrt((7*tol+10)*d*d//(10*tol))
            for a in range(lo,hi+1):
                b=isqrt(d*d-a*a)
                err=abs(Fraction(a*a,d*d)-Fraction(7,10))
                if a*a+b*b==d*d and gcd(a,b)==1 and err<=Fraction(1,tol):
                    M=np.array([[a,-b],[b,a]])/d
                    # Kernel modulo d has d pairs for a primitive triple.
                    residues=np.arange(d,dtype=np.int64)
                    y=residues*(a*pow(b,-1,d)%d)%d
                    assert np.all((b*residues+a*y)%d==0)
                    rows.append(dict(tolerance=1/tol,a=a,b=b,index=d,retained_classes=1/d,
                           power=M[0,0]**2,error=float(err),probability=coincidence(M,rot(TARGETS[1][1]))))
                    found=True
                    break
            if found:break
        assert found
    save("chargeplane-index",rows)


def curves():
    rows=[]
    square=list(symmetries(np.eye(2,dtype=int)*4,2))
    hexagon=list(symmetries(np.array([[4,-2],[-2,4]]),2))
    for theta in np.linspace(0,pi/2,361):
        R=rot(theta)
        s=max(fidelity(M,R) for M in square)
        h=max(fidelity(M,R) for M in hexagon)
        rows.append(dict(angle=degrees(theta),square=s,hexagon=h,all=max(h,s)))
    save("chargeplane-curve",rows)


def threshold():
    bias=.02
    mid=.875
    slack=1-mid-bias
    n=ceil(log(100)/(2*slack**2))
    save("chargeplane-test",[dict(n=n,success=int(n*mid)+1,bias=bias,threshold=mid,
              risk=exp(-2*n*slack**2),previous=exp(-2*(n-1)*slack**2))])


if __name__=="__main__":
    values=lattice()+enhanced()
    for name,theta in TARGETS:
        empirical=max(r.get('largest',r.get('probability')) for r in values if r['target']==name)
        envelope=max(np.cos(theta-j*pi/3)**2 for j in range(3))
        envelope=max(envelope,np.sin(theta)**2)
        assert abs(empirical-envelope)<1.e-10
    controls()
    sublattice()
    curves()
    threshold()
