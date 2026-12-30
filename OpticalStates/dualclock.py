"""53Q. An exact four-level exclusion and a five-level construction."""
from fractions import Fraction as F
from math import sqrt,log,ceil
import numpy as np
from common import save,read
from gateclock import pair_parts,triple_parts,assemble


def det(A):
    if len(A)==1:
        return A[0][0]
    return sum((-1)**j*x*det([z[:j]+z[j+1:] for z in A[1:]]) for j,x in enumerate(A[0]))


def test():
    assert __debug__
    z=read("gateclock-target")
    v=[[int(r[t]) for r in z] for t in ("straight","side")]
    s=v[1]
    Z=sum(a*a for r in v for a in r)
    w=[2,6,33,10,1,10,33,6,2]
    M=[[w[i] if i==j else (2*abs(i-j) if abs(i-j)<=2 else 0)
        for j in range(9)] for i in range(9)]
    minors=[]
    for i in range(6):
        r=dict(start=i)
        for k in range(1,5):
            r[f"minor{k}"]=det([a[i:i+k] for a in M[i:i+k]])
            assert r[f"minor{k}"]>0
        minors.append(r)
    save("dualclock-minors",minors)
    def C(k):
        return sum(a*b for a,b in zip(s,s[k:]))
    value=sum(a*b*b for a,b in zip(w,s))+4*C(1)+8*C(2)
    gap=F(-value,24*Z)
    assert gap>F(1437,10**6)
    print("gap",gap,float(gap))
    a,b,c=map(abs,s[2:5])
    assert s==s[::-1]
    u=F(b*b-C(2),2*a*c)
    t=F(-C(1),2*b)/(c-a*u)
    assert 0<u<1 and 0<t<1
    save("dualclock-parameters",[dict(name=n,numerator=y.numerator,denominator=y.denominator,
                                      approximate=float(y)) for n,y in [("gate_gap",gap),("outer",u),("inner",t)]])
    probs=[0]*9
    R=[0]*4
    parts=[]
    for i in (-1,1):
        for j in (-1,1):
            weight=(1+i*u)*(1+j*t)/4
            x=[0,0,-i*a,-j*b,c,-j*b,-i*a,0,0]
            for k in range(9):
                probs[k]+=weight*x[k]**2
            for k in range(4):
                R[k]+=weight*sum(y*h for y,h in zip(x,x[k:]))
            parts.append((2,np.array([[0.]*5,x[2:7]])*sqrt(float(weight)/Z)))
    X=np.array(v)/sqrt(Z)
    for j in range(9):
        h=X[:,j:j+1].copy()
        if 2<=j<=6:
            h[1]=0.
        else:
            probs[j]+=s[j]**2
            R[0]+=s[j]**2
        parts.append((j,h))
    assert probs==[x*x for x in s]
    assert R[:3]==[C(k) for k in range(3)] and R[3]!=C(3)
    return X,w,parts,R[3]/Z


def simulate(X,w,name,d,parts):
    if d>1:
        direct=assemble(X,d,parts)
    else:
        direct=np.r_[X[1]@X[1],0.,0.]
    A=np.zeros((9,len(parts)))
    for ell,(j,v) in enumerate(parts):
        A[j:j+v.shape[1],ell]=v[1]
    rho=A@A.T
    p=np.diag(rho)
    C=np.array([np.trace(rho,offset=j) for j in range(4)])
    assert np.max(abs(p-X[1]**2))<1e-10 and np.max(abs(C[:3]-direct))<1e-10
    delta=0.
    for N in (32,128):
        th=2*np.pi*np.arange(N)/N
        q=np.sum(abs(np.exp(-1j*np.outer(th,np.arange(9)))@A)**2,axis=1)
        readings=q@np.cos(np.outer(th,np.arange(4)))/N
        delta=max(delta,np.max(abs(C-readings)))
        g=(1-(np.cos(th)+2*np.cos(2*th))/3)/2
        assert abs(q@g/N-(3*C[0]-C[1]-2*C[2])/6)<1e-10
    assert delta<1e-10
    gate=(3*C[0]-C[1]-2*C[2])/6
    freq=p@(np.array(w)+12)/24
    return dict(name=name,width=d,first=(C[0]-C[1])/2,second=(C[0]-C[2])/2,
                third=(C[0]-C[3])/2,combined=gate,frequency=freq,gap=gate-freq,error=delta)


def run():
    X,w,parts,r=test()
    z=[simulate(X,w,"pure",9,[(0,X)]),
       simulate(X,w,"stationary",1,[(j,X[:,j:j+1]) for j in range(9)]),
       simulate(X,w,"paired",2,pair_parts(X)),
       simulate(X,w,"first matched",3,triple_parts(X)),
       simulate(X,w,"both matched",5,parts)]
    assert abs((X[1]@X[1]-float(r))/2-z[-1]["third"])<1e-10
    assert min(z[0]["gap"],z[-1]["gap"])>.001437 and max(row["gap"] for row in z[1:-1])<=0
    for bias in (0,.0001,.0002,.0004,.0006):
        n=ceil((1+(45/24)**2)*log(100)/(2*(.000718-bias)**2))
        print("bias, n per setting",bias,n)
    save("dualclock-data",z)


if __name__=="__main__":
    run()
