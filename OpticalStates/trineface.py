"""50K. Check every parameter of the contact family with independent channels."""
from math import pi,acos
import numpy as np
from common import save
from phaseprice import maps,out
from twodials import S,quantum


def law(C,z,u,angles):
    g=4-6*C
    w=np.exp(1j*u)
    axes=S*np.exp(1j*np.array(angles))
    B=axes.sum(axis=1)
    P=axes.prod(axis=1)
    a=(2+w*B.conj())/16
    b=np.sqrt(3)*(B.conj()+w*B*P.conj())/16
    c=(B+2*w)*P.conj()/16
    return (g*(abs(a)**2+abs(c)**2)+2*(z*c*a.conj()).real+
            ((16-7*g)/9)*abs(b)**2)


def channel(C,z):
    # Diagonalize the two-operator coefficient matrix independently.
    g=4-6*C
    a,b,c=maps()["pair"]
    ev,U=np.linalg.eigh([[g,np.conj(z)],[z,g]])
    assert min(ev)>-1.e-10
    return [np.sqrt(max(0.,w))*(p*a+q*c) for w,(p,q) in zip(ev,U.T)]+[
        np.sqrt(max(0.,(16-7*g)/9))*b]


def witnesses(C,z):
    t=np.angle(z)/2
    first=law(C,z,t+pi,[t]*3)[0]
    f=acos(-.25)
    opposite=np.angle(-2-np.exp(1j*f))
    last=law(C,z,opposite,[0,0,f])[0]
    assert abs(first-(4-6*C-abs(z))/128)<1.e-10
    return first,last


def main():
    rng=np.random.default_rng(5011)
    data=[]
    for C in [2/7,.3,.5,.6,2/3]:
        for f in [0.,.37,1.]:
            z=f*(4-6*C)*np.exp(1j*rng.uniform(0,2*pi))
            ops=channel(C,z)
            tp=max(abs(sum(a.conj().T@a for a in ops)-np.eye(2)).ravel())
            assert tp<1.e-10
            err=0.
            for t in rng.uniform(-pi,pi,(48,4)):
                p=law(C,z,t[0],t[1:])
                q=quantum(out(ops,t[0]),t[1:])
                err=max(err,max(abs(p-q)))
            assert err<1.e-10
            first,last=witnesses(C,z)
            data.append(dict(C=C,R=.5+C/4,Zx=z.real,Zy=z.imag,aligned=first,
                             tilted=last,prob_error=err,trace_error=tp))
    save("trineface-data",data)
    control=[]
    for C,z in [(2/7-1.e-5,0.),(2/3+1.e-5,0.),(.5,1.0001j)]:
        x,y=witnesses(C,z)
        assert min(x,y)<-1.e-10
        control.append(dict(C=C,Zx=z.real,Zy=z.imag,aligned=x,tilted=y))
    save("trineface-controls",control)
    rows=[]
    for C in np.linspace(2/7,2/3,121):
        rows.append(dict(C=C,R=.5+C/4,radius=(4-6*C)/4,central=1-7*(4-6*C)/16))
    save("trineface-axes",rows)
    print(max(v["prob_error"] for v in data),control)


if __name__=="__main__":
    main()
