"""50L. Sharp projected contrast at zero mean common-axis pair product."""
from math import sqrt,pi,acos
from fractions import Fraction as Q
import numpy as np
from scipy.optimize import brentq,differential_evolution
from phaseprice import kron,I,X,Y,local,D,pairs,phases,m,pure
from twodials import S
from common import save

L=(sqrt(10)-2)/3
QM=(1+L)/3


def ratio(t):
    return (t*t+2*t-27)/(4*(t*t-10*t+27))


def residual(t):
    a=ratio(t)
    return (1+2*a)*(2-5*a)-t*a*(1-2*a)


def square(t,a):
    b=1+2*a
    return b*b*t+a*a*t*t-a*b*(t*t+18*t-27)/4


def best():
    lo,hi=Q(456648,100000),Q(456649,100000)
    assert residual(lo)>0>residual(hi)
    t=brentq(residual,float(lo),float(hi),xtol=1.e-14)
    a=ratio(t)
    return t,a,1/sqrt(square(t,a))


def projections(thetas,a):
    # Work directly in Cartesian coordinates, without the complex discriminant.
    x,y,z=np.array([np.cos(thetas),np.sin(thetas)]).T
    return x+y+z-a*(x*(y@z)+y*(z@x)+z*(x@y))


def spectrum():
    F=sum(kron(pure(t).T,local({j:m(t)})) for t in phases for j in range(3))/9
    C=sum(kron(I,local({i:h,j:h})) for i,j in pairs for h in [X,Y])/6
    rows=[]
    for l in np.r_[np.linspace(0.,1.,101),L]:
        e=np.linalg.eigvalsh(F-l*C)
        A=sqrt(3+l*l)/3-l/3
        B=(1+l)/3
        central=2*(1-l)/3
        assert abs(e[-1]-max(A,B,central))<1.e-9
        rows.append(dict(slope=l,outer=A,nonsymmetric=B,central=central,top=e[-1]))
    save("zeropair-spectrum",rows)
    # Choi mixture of a symmetric sector and a nonsymmetric sector.
    f,g=I
    r=sqrt(3)*QM
    v=(kron(f,D(0))+r*kron(g,D(1)))/sqrt(1+r*r)
    x=kron(X,X,X,X)
    h=(np.eye(8)[1]-np.eye(8)[2])/sqrt(2)
    w=(kron(f,h)-kron(g,kron(X,X,X)@h))/sqrt(2)
    def projector(v):
        return np.outer(v,v.conj())
    A=(projector(v)+projector(x@v))/2
    B=projector(w)
    def score(op,state):
        return np.trace(op@state).real
    weight=1/(1+2*r*r/(1+r*r))
    T=weight*A+(1-weight)*B
    assert np.linalg.eigvalsh(T).min()>-1.e-10
    assert abs(np.trace(T.reshape(2,8,2,8),axis1=1,axis2=3)-I/2).max()<1.e-10
    assert abs(score(F,T)-QM)<1.e-10 and abs(score(C,T))<1.e-10
    save("zeropair-states",[dict(state=name,contrast=score(F,s),pair=score(C,s))
                            for name,s in [("outer",A),("other",B),("mixture",T)]])


def main():
    t,a,R=best()
    spectrum()
    theta=acos((t-5)/4)
    direct=np.linalg.norm(projections([0,0,theta],a))
    assert abs(R*direct-1)<1.e-9 and R>QM
    vals=[]
    for seed in range(5012,5016):
        opt=differential_evolution(lambda x:-np.linalg.norm(projections([0.,*x],a)),
                                   [(-pi,pi)]*2,seed=seed,tol=1.e-11)
        assert abs(1/(-opt.fun)-R)<1.e-5
        vals.append(dict(seed=seed,first=opt.x[0],second=opt.x[1],
                         maximum=-opt.fun,contrast=-1/opt.fun))
    save("zeropair-search",vals)
    data=[]
    for h in np.linspace(0,pi,501):
        x=5+4*np.cos(h)
        q=np.linalg.norm(projections([0,0,h],a))
        assert abs(q*q-square(x,a))<1.e-9
        data.append(dict(angle=h,norm2=x,worst=(1-R*q)/8,
                         broken=(1-(R+.001)*q)/8,quantum_scale=(1-QM*q)/8))
    save("zeropair-axes",data)
    rng=np.random.default_rng(5050)
    least=1.
    for angles in rng.uniform(-pi,pi,(512,3)):
        u=rng.uniform(-pi,pi)
        p=np.array([(1+R*np.array([np.cos(u),np.sin(u)])@projections(
            angles+pi*(s<0),a))/8 for s in S])
        least=min(least,p.min())
        assert abs(sum(p)-1)<1.e-9 and p.min()>-1.e-9
        assert abs(S.T@(p[:,None]*S)-np.eye(3)).max()<1.e-9
        assert abs(S.T@p-R*np.cos(angles-u)).max()<1.e-9
    save("zeropair-data",[dict(squared_sum=t,coefficient=a,planar=R,quantum=QM,
                               gap=R-QM,angle=theta,minimum=least,broken=(1-(R+.001)*direct)/8,
                               planar_success=(1+R/(1+L))/2,quantum_success=2/3)])
    print(t,a,R,QM,R-QM)


if __name__=="__main__":
    main()
