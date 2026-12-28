"""Rational sign certificate, positive spring synthesis and endpoint controls."""
import csv
from fractions import Fraction as F
from math import pi,ceil,log2
import numpy as np
from numpy.polynomial import Polynomial
from approx import Target
from regions import save,ROOT


def certificate(label):
    # Exact rational coefficients in x = cos(s/2), only needed for mix0.
    with (ROOT/"sensitivity-carriers.csv").open() as f:
        pairs=[(F(r["carrier"]),F(r["weight"])) for r in csv.DictReader(f) if r["label"]==label]
    if label=="single4":
        c=pairs[0][0]
        return dict(label=label,segments=0,area_lower=float(c),numerator_lower=float(c*c*(c*c+F(1,4))))
    x=Polynomial([F(0),F(1)])
    T=[Polynomial([F(1)]),x]
    for i in range(4):
        T.append(2*x*T[-1]-T[-2])
    A=C=Z=Polynomial([F(0)])
    for u,a in pairs:
        for v,b in pairs:
            freq=abs(2*(u-v))
            assert freq.denominator==1
            cos=T[int(freq)]
            A=A+a*b*v*cos
            C=C+a*b*u*v**2*cos
            Z=Z-a*b*v**3*cos
    Ap=Polynomial([F(i)*v for i,v in enumerate(A.coef) if i])
    P=F(1,4)*A*A+F(1,2)*A*(3*C+Z)-F(3,16)*(1-x*x)*Ap*Ap
    def lower(p):
        u=F(1,32)
        result=[]
        for j in range(-31,32,2):
            shifted=Polynomial([F(0)])
            for value in reversed(p.coef):
                shifted=shifted*(j*u+x*u)+value
            assert all(isinstance(v,F) for v in shifted.coef)
            result.append(shifted.coef[0]-sum(abs(y) for y in shifted.coef[1:]))
        return min(result)
    assert lower(A)>0 and lower(P)>0
    return dict(label=label,segments=32,area_lower=float(lower(A)),numerator_lower=float(lower(P)))


def evolution(w,angle):
    x,y=np.cos(angle),np.sin(angle)
    return np.array([[x,y/w],[-w*y,x]])


def synthesize(M,width):
    # Angles are clockwise in scaled coordinates.
    L=8*(1+np.log(2/width))/width
    while True:
        T=np.diag([np.sqrt(L),1/np.sqrt(L)])
        N=T@M@np.linalg.inv(T)
        U,s,V=np.linalg.svd(N)
        # Complete first column and row to rotations explicitly.
        n=max(1,ceil(log2(s[0])))
        r=s[0]**(1/n)
        a=np.arctan2(V[0,1],V[0,0])%(2*pi)
        b=(-np.arctan2(U[1,0],U[0,0])-n*pi)%(2*pi)
        schedule=[(L,a)]+[(L,pi/2),(L/r,pi/2)]*n+[(L,b)]
        remain=width-sum(t/w for w,t in schedule)
        if remain*L>=2*pi:
            # Full turn, no change to the final matrix.
            schedule.append((2*pi/remain,2*pi))
            break
        L*=1.25
    R=np.eye(2)
    for omega,angle in schedule:
        R=evolution(omega,angle)@R
    err=np.max(abs(R-M))/max(1,np.max(abs(M)))
    return schedule,err


if __name__=="__main__":
    signals,runs=[],[]
    save("approx-certificates",[certificate(lab) for lab in ("single4","mix0")])
    for lab in ["single4","mix0"]:
        for S in range(2,11):
            a=Target(lab,S,.01)
            width=1-a.t
            for side,M in [("input",a.basis(-a.end)),("output",np.linalg.inv(a.basis(a.end)))]:
                schedule,err=synthesize(M,width)
                peak=max(w for w,t in schedule)
                runs.append(dict(label=lab,S=S,side=side,width=width,peak=peak,
                                 segments=len(schedule),relative_error=err,
                                 initial_energy=(1+peak*peak)/4 if side=="input" else ""))
                if S==4:
                    for j,(w,t) in enumerate(schedule):
                        signals.append(dict(label=lab,S=S,side=side,order=j,
                                            frequency=w,duration=t/w))
                if S==4:
                    assert err<1e-6
    save("approx-switches",signals)
    save("approx-synthesis",runs)
