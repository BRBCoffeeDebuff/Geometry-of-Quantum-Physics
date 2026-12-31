"""Construct the fields directly from rotating plane waves and check the generator."""
import numpy as np
from numpy.polynomial import Polynomial
from light import power, TESTS
from regions import save

SEED=260002
TOL=1e-11


def columns(k,name,rng):
    """Positive-frequency (E,B) columns, independent azimuth frame and phases."""
    r=np.linalg.norm(k)
    n=k/r
    v=rng.normal(size=3)
    v-=n*(n@v)
    v/=np.linalg.norm(v)
    w=np.cross(n,v)
    E=[]
    for sign in (1,-1):
        phase=np.exp(2j*np.pi*rng.random())
        E.append(np.sqrt(r*power(sign*r,name)/4)*(v+1j*sign*w)*phase)
    return np.hstack([E,np.cross(n,E)]).T


def check_modes():
    rng=np.random.default_rng(SEED)
    rows=[]
    for j in range(256):
        k=rng.normal(size=3)
        k*=rng.uniform(.1,4.)/np.linalg.norm(k)
        r=np.linalg.norm(k)
        C=1j*np.cross(k,np.eye(3)).T
        Z=np.zeros_like(C)
        standard=np.block([[Z,C],[-C,Z]])
        for test in TESTS:
            plus=columns(k,test,rng)
            minus=columns(-k,test,rng)
            # Fourier coefficient of the commutator divided by i.
            J=(plus@plus.conj().T-minus.conj()@minus.T)/1j
            def symbol(sig):
                return (C@C/r**2+sig*C/r)/2
            W=sum(power(sig*r,test)*symbol(sig) for sig in (1,-1))
            K=C@W
            predicted=np.block([[Z,K],[-K,Z]])
            error=np.max(abs(predicted-J))
            exact=sum(symbol(sig)/power(sig*r,test) for sig in (1,-1))
            D=np.block([[exact,Z],[Z,exact]])
            flow=np.max(abs(J@D-standard))
            wrong=np.max(abs(J-standard))
            frequency=np.max(abs(standard@plus+1j*r*plus))
            imbal=0.
            if test=="unequal":
                # Half the sum of the electric block covariance at k and its transpose.
                cov=(plus@plus.conj().T+minus.conj()@minus.T)[:3,:3]/2
                imbal=np.max(abs(K.diagonal()-cov.diagonal()))
            local_error=0.
            if test=="derivative":
                T=np.eye(3)+.15*C
                U=.15*C
                redefinition=np.block([[T,U],[-U,T]])
                local_error=np.max(abs(redefinition@standard@redefinition.conj().T-J))
            assert max(error,flow,frequency,local_error,imbal)<TOL
            if test!="ordinary":
                assert wrong>1e-7
            rows.append(dict(trial=j,model=test,kx=k[0],ky=k[1],kz=k[2],bracket=error,
                             flow=flow,frequency=frequency,local_filter=local_error,
                             same_axis=imbal,wrong_energy=wrong))
    save("light-modes",rows)
    print("max matrix errors",[(key,max(x[key] for x in rows))
                                for key in ("bracket","flow","frequency","local_filter","same_axis")])


def interpolation():
    q=np.array([-2.,-1.,1.,2.])
    poly=Polynomial([0.])
    for x in q:
        basis=Polynomial.fromroots(q[q!=x])
        poly+=np.sqrt(power(x,"unequal"))*basis/basis(x)
    vanish=Polynomial.fromroots(q)
    fit=poly**2+.01*vanish**2
    assert max(abs(fit(q)-power(q,"unequal")))<TOL
    rows=[]
    for x in np.linspace(-3,3,121):
        rows.append(dict(signed_k=x,fitted=int(x in q),piecewise=power(x,"unequal"),
                         local=fit(x),derivative=power(x,"derivative"),
                         damped=power(x,"damped")))
    save("light-fit",rows)
    print("matched at four points, held out at +3",fit(3.),power(3.,"unequal"))


if __name__=="__main__":
    check_modes()
    interpolation()
