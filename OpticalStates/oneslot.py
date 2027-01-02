"""50O. Individually quantum records need not agree about a missing scalar."""
from math import pi,sqrt,acos
import numpy as np
from common import save
from phaseprice import X,Z,Y,I,kron
from zeropair import projections

R=3/sqrt(40)
H=kron(Y,Y).real


def matrix(t):
    # Four times the visible part of the normalized two-qubit output.
    z=np.cos(t);x=np.sin(t)
    a=R*(1-R*z)/(1-R*R)
    b=-R*(z-R)/(1-R*R)
    d=-R*x/(3*sqrt(1-R*R))
    return (np.eye(4)+a*(kron(Z,I)+kron(I,Z))+b*kron(Z,Z)
            +b/3*kron(X,X)+d*(kron(X,Z)+kron(Z,X))).real


def bounds(A):
    # When a strictly feasible point exists, the middle two generalized roots
    # bracket the PSD interval since YY has inertia (2,2).
    vals=np.linalg.eigvals(-H@A)
    assert max(abs(vals.imag))<1.e-7
    l,h=sorted(vals.real)[1:3]
    for q in [l,h,(l+h)/2]:
        assert min(np.linalg.eigvalsh(A+q*H))>=-1.e-9
    for q in [l-1.e-6,h+1.e-6]:
        assert min(np.linalg.eigvalsh(A+q*H))<-1.e-9
    return l,h


def test_formula(t,b,c):
    # Independent conditioning on a transformed first question.
    D=np.diag([1/sqrt(1+R),1/sqrt(1-R)])
    v=D@np.array([np.cos(t/2),np.sin(t/2)])
    f=2*np.arctan2(v[1],v[0])
    p=(1+R*projections([f,b,c],1/3)[0])/(4*(1+R*np.cos(f)))
    rb,rc=[np.array([np.cos(q/2),np.sin(q/2)]) for q in (b,c)]
    w=kron(rb,rc)
    return abs(w@matrix(t)@w/4-p)


def main():
    rows=[]
    rng=np.random.default_rng(5015)
    for t in np.linspace(0,pi,361):
        l,h=bounds(matrix(t))
        e=max(test_formula(t,*x) for x in rng.uniform(-pi,pi,(4,2)))
        assert e<1.e-9
        rows.append(dict(t=t,z=np.cos(t),low=l,high=h,error=e))
    save("oneslot-data",rows)
    z0=np.array(bounds(matrix(0)))
    z1=np.array(bounds(matrix(pi)))
    assert abs(z0[1]-R/(3*(1+R)))<1.e-9
    assert abs(z1[1]-(1-7*R/3)/(1-R))<1.e-9
    test=[]
    for name,z in [("old",R),("center",0.)]:
        a=(1+z)/2
        g=a*z0+(1-a)*z1
        h=np.mean([bounds(matrix(t)) for t in [acos(z),-acos(z)]],axis=0)
        assert (g[1]<h[0])==(name=="center")
        test.append(dict(name=name,z=z,Zlo=g[0],Zhi=g[1],other_lo=h[0],
                         other_hi=h[1],gap=h[0]-g[1]))
    save("oneslot-mixtures",test)
    for s in [1,-1]:
        v=np.array([0,1,1,-4*s])
        assert v@H@v==2
        assert v@matrix(s*pi/2)@v<-.2
    # Ordinary channel with one perfect output and an independent blank.
    for t in np.arange(24)*pi/12:
        ctrl=kron(I+np.cos(t)*Z+np.sin(t)*X,I)
        assert np.linalg.eigvalsh(ctrl).min()>-1.e-9 and abs(np.trace(H@ctrl))<1.e-9
    print(test,max(v["error"] for v in rows))


if __name__=="__main__":
    main()
