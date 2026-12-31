"""51S. What a clock score reveals about spectral lines."""
from math import pi,sqrt,log,ceil
import numpy as np
from scipy.special import roots_legendre
from clockcertificate import C,T,proof,F
from common import save


def main():
    ref=proof()
    t=float(T)
    ell=float(ref["eigen_floor"])
    c=np.asarray(C,dtype=float)
    c/=np.linalg.norm(c)
    j=np.arange(len(c))
    width=1.e-5
    assert ref["mean"]+F(1,200000)<F(1,2)
    x,w=roots_legendre(32)
    w=w/2
    y=(x+1)*width/2
    # Conditional record on the circle. Build the amplitudes in each
    # energy strip, then discard the fractional coordinate after squaring.
    rows=[]
    for turns in [0.,.37,1.,17.,100000.,100000.23]:
        offset=.13
        phase=np.exp(-2j*pi*(turns%1)*j)
        angle=np.exp(2j*pi*offset*j)
        inner=np.outer(np.exp(-2j*pi*y*turns),phase*c)@angle
        density=w@abs(inner)**2
        base=abs((phase*c)@angle)**2
        int_density=np.array([1-width/2,width/2])@abs(
            np.outer(np.exp(-2j*pi*np.array([0.,turns%1])),phase*c)@angle)**2
        overlap=(phase@(c*c))*(w@np.exp(-2j*pi*turns*y))
        integer=(phase@(c*c))*(1-width/2+width/2*np.exp(-2j*pi*(turns%1)))
        theory=abs(phase@(c*c))**2*np.sinc(width*turns)**2
        assert max(abs(density-base),abs(int_density-base),
                   abs(abs(overlap)**2-theory))<1.e-8
        rows.append(dict(turns=turns,bare_record=base,band_record=density,
                         integer_record=int_density,continuous_return=abs(overlap)**2,
                         integer_return=abs(integer)**2))
    save("nearclock-data",rows)
    # Every phase coefficient agrees because the unobserved offset
    # contributes a unit-modulus common factor within each energy strip.
    for k in range(len(c)):
        ac=c[k:]@c[:len(c)-k]
        assert abs(w.sum()*ac-ac)<1.e-12
    tails=[]
    for n in [1,17,10**3,10**6]:
        level=n+F(1,4)
        mass=F(1,200000)/level
        assert ref["mean"]+mass*level<F(1,2)
        tails.append(dict(level=float(level),pop=float(mass),distance=float(mass/4),
                          added_mean=float(mass*level),second_moment=float(mass*level**2)))
    save("nearclock-tail",tails)
    scan=[]
    for e in [.105,.12]:
        for K in [4096,10**6,10**8]:
            slack=.5+t*e-ell
            gap=slack+sqrt(2*t/K)
            eta=sqrt(t/K)
            off=min(1.,(slack+eta)/.1)
            assert eta<.1
            scan.append(dict(error_cap=e,K=K,distance=gap,outside_tenth=off,
                  return_lower=max(0.,1-2*pi*gap)**2))
    save("nearclock-budget",scan)
    mesh=[]
    for K in np.unique(np.rint(np.geomspace(1.e3,1.e9,97)).astype(int)):
        values={}
        for e in [.105,.12]:
            values[str(e)]=min(1.,(.5+t*e-ell+sqrt(t/K))/.1)
        mesh.append(dict(K=K,close=values["0.105"],loose=values["0.12"]))
    save("nearclock-curve",mesh)
    print(rows[4],ceil(log(20)/(2*.001**2)))


if __name__=="__main__":
    main()
