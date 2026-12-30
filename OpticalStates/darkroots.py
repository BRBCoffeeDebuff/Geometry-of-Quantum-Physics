"""49O. Detect all dark product outcomes by the three unnormalized Kraus amplitudes."""
from itertools import permutations,product
from math import pi,sin,cos,atan
import numpy as np
from common import save
from phaseprice import I,X,Y,Z,out,maps,kron
from twodials import S,quantum


def record(az,pol,s,phase):
    # Coefficients of the product of the three overlap polynomials.
    a=np.array([1.])
    for u,p,h in zip(az,pol,s):
        l,m=(cos(p/2),sin(p/2)) if h==1 else (sin(p/2),-cos(p/2))
        a=np.convolve(a,[l,m*np.exp(1j*(phase-u))])
    return (abs(2*a[0]+a[1])**2+3*abs(a[1]+a[2])**2+abs(a[2]+2*a[3])**2)/32


def direct(state,az,pol,s):
    def effect(t,p,h):
        return (I+h*(cos(p)*Z+sin(p)*(cos(t)*X+sin(t)*Y)))/2
    return np.trace(state@kron(*[effect(*args) for args in zip(az,pol,s)])).real


def check():
    rows=[];zeros=[]
    rng=np.random.default_rng(4915)
    for phase in [0.,.21,1.9,4.7]:
        state=out(maps()["pair"],phase)
        for a in permutations([0,pi/3,-pi/3]):
            for s in S:
                az=phase+np.array(a)+pi*(s>0)
                pol=np.full(3,pi/2)
                v=direct(state,az,pol,s)
                p=record(az,pol,s,phase)
                assert abs(v)<1.e-12 and p<1.e-28
                zeros.append(dict(phase=phase,a=az[0],b=az[1],c=az[2],signs="".join("+" if k==1 else "-" for k in s),
                                  product=p,direct=v))
        for j in range(82):
            az=rng.uniform(-pi,pi,3)
            pol=rng.uniform(0,pi,3) if j<80 else np.array([0,pi,pi/2]) if j==80 else np.zeros(3)
            prop=[record(az,pol,s,phase) for s in S]
            obs=[direct(state,az,pol,s) for s in S]
            err=max(abs(np.array(prop)-obs))
            assert max(err,abs(sum(prop)-1))<1.e-10 and min(prop)>0
            rows.append(dict(phase=phase,sample=j,lowest=min(prop),err=err))
    save("darkroots-data",rows);save("darkroots-zeros",zeros)
    control=[]
    for label in ["pair","central"]:
        state=out(maps()[label],0.)
        for t in [pi/3,2*pi/3]:
            p=quantum(state,[0,t,-t])[-1]
            assert abs(p)<1.e-12 if label=="central" or t==pi/3 else p>.01
            control.append(dict(channel=label,angle=t,minus=p))
    save("darkroots-control",control)


def extrapolate():
    rows=[]
    state=out(maps()["pair"],0.)
    for h in 2.**(-np.arange(1,18)):
        T=[pi/3,-pi/3,0.]
        fake=[]
        for u,k in zip(T,[h,-h,0.]):
            fake.append((I-(cos(u)-k*sin(u))*X-(sin(u)+k*cos(u))*Y)/2)
        outside=np.trace(state@kron(*fake)).real
        physical=quantum(state,[pi/3+atan(h),-pi/3-atan(h),0])[-1]
        assert abs(outside+h*h/64)<1.e-14 and physical>0 and outside<0
        rows.append(dict(h=h,angle=atan(h),physical=physical,formal=outside,
                         target=-h*h/64,lowest_eigenvalue=np.linalg.eigvalsh(fake[0])[0]))
    save("darkroots-tangent",rows)


if __name__=="__main__":
    check()
    extrapolate()
