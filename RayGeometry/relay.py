"""Two weakly specified systems, a sector bound, and a trusted mediator."""
from math import pi,sqrt,cos,exp,log,ceil,sin
import numpy as np
from scipy.linalg import expm
from scipy.integrate import solve_ivp
from common import save


def links(r,lam):
    U,V=np.zeros((2,5,5))
    # Vacuum, low, high, ordinary pair, extra pair.
    U[0,1]=U[2,3]=1.
    V[0,2]=V[1,3]=sqrt(r)
    U[2,4]=lam*sqrt(r)
    V[1,4]=-lam
    return U,V


def product(r,left,right):
    U,V=links(r,left)
    A,B=links(r,right)
    return np.kron(U,A.T),np.kron(V,B.T)/r


def blocks(r):
    # Orthogonal low-first and high-first histories (not measurements).
    z=np.eye(25)
    S,H,M,J=z[15],z[20],z[3],z[4]
    v=np.array([(S+sqrt(r)*H)/sqrt(1+r),z[11],(sqrt(r)*M-J)/sqrt(1+r)]).T
    w=np.array([(sqrt(r)*S-H)/sqrt(1+r),z[7],(M+sqrt(r)*J)/sqrt(1+r)]).T
    return v,w


def check(r):
    X,Y=product(r,1.,1.)
    v,w=blocks(r)
    rows=[]
    for label,B in (("low_first",v),("high_first",w)):
        P=B@B.T
        comm=max(np.linalg.norm(P@a-a@P) for a in (X,Y))
        assert comm<1e-12 and np.linalg.norm(P@P-P)<1e-12
        rows.append(dict(r=r,block=label,initial=P[15,15],target=P[3,3],comm=comm))
    assert np.linalg.norm(v.T@w)<1e-12
    return rows


def schedule(t,r,kind):
    if kind=="pair":
        return 1.,sqrt(r)
    if kind=="flat":
        return 1.,1.
    if kind=="sheet":
        c=cos(t)
        return 1.,r*c**(r-1)/sqrt(sum(c**(2*i) for i in range(r)))
    # Phase and amplitude are both allowed to vary.
    return np.exp(.8j*sin(3*t)),(.6+.2*cos(6*t))*np.exp(-2j*t)*r


def duration(r,kind):
    return pi/sqrt(2*(1+r)) if kind=="pair" else pi/2


def run(r,kind,left,right,init=None,sub=1):
    X,Y=product(r,left,right)
    if init is None:
        init=np.eye(25)[:,15]
    T=duration(r,kind)
    def rhs(t,x):
        u,v=schedule(t,r,kind)
        H=u*X+v*Y
        return -1j*(H+H.conj().T)@x
    out=solve_ivp(rhs,(0,T),init.astype(complex),rtol=2e-12,atol=2e-14,
                  method="DOP853",max_step=T/sub)
    assert out.success
    return out.y[:,-1]


def metric(z,r):
    m=abs(z.reshape((5,5)))**2
    d=np.array([0.,1.,r,1+r,1+r])
    E=m.sum(axis=0)@d
    S=m.sum(axis=1)@d
    assert abs(E+S-1-r)<1e-9 and abs(m.sum()-1)<1e-10
    return dict(target=m[0,3],hidden=m[0,4],full=m[0,3]+m[0,4],
                memory=E,remaining=S)


def bridge(r):
    # A and C are extended. B is an ordinary two-mode bank.
    # Propagate only the active A,B states for a one-of-each input.
    P=np.eye(25)[:,[0,5,1,10,2,15,20,3,11,7]]
    X,Y=product(r,1.,0.)
    for op in (X,Y,X.T,Y.T):
        assert np.linalg.norm((np.eye(25)-P@P.T)@op@P)<1e-12
    X=P.T@X@P
    Y=P.T@Y@P
    def rhs(t,x):
        u,v=schedule(t,r,"sheet")
        H=u*X+v*Y
        return -1j*(H+H.T)@x.reshape((10,10)).astype(complex)
    out=solve_ivp(lambda t,x:rhs(t,x).ravel(),(0,pi/2),np.eye(10,dtype=complex).ravel(),
                  method="DOP853",rtol=1e-12,atol=1e-14)
    assert out.success
    U=P@out.y[:,-1].reshape((10,10))@P.T
    z=np.zeros((5,5,5),complex)
    z[3,0,0]=1.
    z=(U@z.reshape((25,5))).reshape((5,5,5))
    stage1=abs(z[0,3,0])**2
    z=z.transpose(2,1,0)
    z=(U.conj().T@z.reshape((25,5))).reshape((5,5,5))
    assert abs(abs(z[3,0,0])**2-1)<1e-9
    return dict(r=r,first=stage1,last=abs(z[3,0,0])**2,
                test_target=abs(U[3,15])**2,test_hidden=abs(U[3,20])**2)


def main():
    rows=[]
    checks=[]
    steps=[]
    response=[]
    control=[]
    for r in (1,2,3,5):
        checks.extend(check(r))
        control.append(bridge(r))
        bound=4*r/(1+r)**2
        for kind in ("sheet","flat","pair","phase"):
            for left,right in ((0.,0.),(1.,0.),(0.,1.),(1.,1.)):
                z=run(r,kind,left,right)
                d=metric(z,r)
                rows.append(dict(r=r,kind=kind,left=left,right=right,**d))
                if left==right==1:
                    assert d["target"]<=bound+1e-9
                    if kind=="pair":
                        assert abs(d["target"]-bound)<1e-9 and abs(d["full"]-1)<1e-9
            X,Y=product(r,1.,1.)
            T=duration(r,kind)
            for n in (1,4,16,64):
                other=run(r,kind,1.,1.,sub=n)
                # Independent block integration and closed constant generators.
                ref=np.zeros(25,complex)
                for B in blocks(r):
                    A,C=B.T@X@B,B.T@Y@B
                    def h(t):
                        a,b=schedule(t,r,kind)
                        M=a*A+b*C
                        return M+M.conj().T
                    if kind in ("pair","flat"):
                        out=expm(-1j*T*h(0.))@B[15]
                    else:
                        out=solve_ivp(lambda t,x:-1j*h(t)@x,(0.,T),B[15].astype(complex),
                          method="RK45",rtol=1e-11,atol=1e-13).y[:,-1]
                    ref+=B@out
                err=np.max(abs(other-ref))
                assert err<1e-8
                steps.append(dict(r=r,kind=kind,max_step=T/n,error=err,
                              target=abs(other[3])**2,energy_stored=metric(other,r)["memory"]))
            if r==3:
                for i in (1,2):
                    u=run(r,kind,1.,1.,np.eye(25)[:,5*i])
                    v=run(r,kind,0.,0.,np.eye(25)[:,5*i])
                    assert np.max(abs(u-v))<1e-10
                    response.append(dict(r=r,kind=kind,input=i,received=abs(u[i])**2))
    save("relay-data",rows)
    save("relay-invariants",checks)
    save("relay-check",steps)
    save("relay-bank",control)
    save("relay-single",response)
    rate=[]
    for r in np.linspace(1,10,181):
        p=4*r/(1+r)**2
        rate.append(dict(r=r,pair=p,coherent=(1-exp(-2)*(1-sqrt(p)))**2,duration=pi/sqrt(2*(1+r))))
    save("relay-ratio",rate)
    margin=.125-.01
    n=ceil(log(100)/(2*margin**2))
    save("relay-test",[dict(cut=.875,bias=.01,n=n,risk=exp(-2*n*margin**2))])


if __name__=="__main__":
    main()
