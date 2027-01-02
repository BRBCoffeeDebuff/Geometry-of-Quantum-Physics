"""50R. One harmonic distance and two independent parity gains."""
from math import pi,cos,sin,sqrt
import numpy as np
from phaseprice import I,X,Y,Z,kron
from common import save

A=.74
D=np.eye(4)
U=kron(Z,Z)
V=kron(X,X)
H=kron(Y,Y)


def bell(j,k):
    return (D+j*U)@(D+k*V)/4


def output(z,x,h,g):
    r=(I+z*Z+x*X)/2
    total=np.zeros((4,4),complex)
    for j,k in [(1,1),(1,-1),(-1,1),(-1,-1)]:
        effect=(I+j*h*Z+k*g*X)/4
        total+=np.trace(r@effect)*bell(j,k)
    return total


def action(z,x,n):
    # Integrate the real squared gradient in polar coordinates using
    # independent angular samples and midpoint radial quadrature.
    t=2*pi*np.arange(n)/n
    radius=(np.arange(n)+.5)/n
    radial=z*np.cos(t)+x*np.sin(t)
    tangent=x*np.cos(t)-z*np.sin(t)
    gradient=A*A*(tangent**2+radial**2)
    return 2*pi*np.mean(radius)*np.mean(gradient)


def interval(p,q):
    # Coordinate is minus YY, the mean product of the two parities.
    return abs(p+q)-1,1-abs(p-q)


def main():
    rng=np.random.default_rng(5018)
    rows=[]
    for h,g in [(0.,0.),(.6,.8),(.8,-.6),(1/sqrt(2),)*2,(1.,0.),(.9,.8),(1.,1.),(1.001,0.)]:
        R=np.hypot(h,g)
        err=0.
        for t,a,b in rng.uniform(-pi,pi,(96,3)):
            z,x=cos(t),sin(t)
            p,q=h*z,g*x
            M=output(z,x,h,g)
            B=cos(a)*Z+sin(a)*X
            C=cos(b)*Z+sin(b)*X
            prob=np.trace(M@kron((I+B)/2,(I+C)/2)).real
            err=max(err,abs(prob-(1+p*cos(a)*cos(b)+q*sin(a)*sin(b))/4),
                    abs(np.trace(M@kron(I,C))),abs(np.trace(M@kron(B,I))))
            # Independently valid state at a single phase.
            rho=(D+p*U+q*V-p*q*H)/4
            if max(abs(h),abs(g))<=1:
                assert min(np.linalg.eigvalsh(rho))>-1.e-9
        r=output(h/R,g/R,h,g) if R else output(0,0,h,g)
        v=min(np.linalg.eigvalsh(r))
        assert err<1.e-9 and abs(v-(1-R)/4)<1.e-9
        rows.append(dict(alpha=h,beta=g,minimum_local=(1-max(abs(h),abs(g)))/4,
                         minimum_linear=v,half_gap=max(R-1,0),error=err))
    save("maskwave-data",rows)
    turns=[]
    for t in np.linspace(0,2*pi,181):
        z,x=cos(t),sin(t)
        f=action(z-1,x,32)
        # Fourier action computed from a sampled boundary.
        r=np.arange(64)*pi/32
        c=np.fft.fft(A*((z-1)*np.cos(r)+x*np.sin(r)))/64
        y=2*pi*np.dot(abs(np.fft.fftfreq(64)*64),abs(c)**2)
        assert abs(f-y)<1.e-9 and abs(f-2*pi*A**2*(1-z))<1.e-9
        turns.append(dict(angle=t,bulk=f,spectrum=y,one=.5,
                          weak=(1+z/sqrt(2))/2,strong=(1+z)/2))
    save("maskwave-turns",turns)
    print(rows[-2])


if __name__=="__main__":
    main()
