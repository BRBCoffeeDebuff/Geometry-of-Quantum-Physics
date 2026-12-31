"""45W. Return geometry of a binary filter and three failures."""
import numpy as np
from math import exp,sqrt,pi
from common import save


def bound(x,y):
    return (sqrt(x*y)+sqrt((1-x)*(1-y)))**2


def vector(w,t):
    return np.r_[w,sqrt(1-np.dot(w,w))*np.array([np.cos(t),np.sin(t)])]


def failure():
    p,q=.99,.5
    e=np.eye(5)[:3]
    P=np.diag([1.,1.,0.,0.,0.])
    Q=np.diag([0.,0.,1.,0.,0.])
    R=np.eye(5)-P-Q
    x=vector([.891,.099,.01],0.)
    data=[]
    for t in np.linspace(0,2*pi,129):
        y=vector([.5,0.,.5],t)
        a=np.vstack([e,x,y])
        G=a@a.T
        assert G.min()>-1.e-10 and G.max()<1+1.e-10
        assert np.linalg.eigvalsh(G).min()>-1.e-10
        assert abs(sum((P@x)[:3])-p)<1.e-12 and abs(sum((P@y)[:3])-q)<1.e-12
        dx=np.array([x@W@x for W in (P,Q,R)])
        dy=np.array([y@W@y for W in (P,Q,R)])
        assert abs(sum(dx)-1)<1.e-10 and x@y<=np.sqrt(dx)@np.sqrt(dy)+1.e-10
        data.append(dict(angle=t,return_pair=x@y,ideal=bound(p,q),
                         upper=np.sqrt(dx)@np.sqrt(dy),branch_x=dx[0],branch_y=dy[0]))
    assert data[0]["return_pair"]>.76
    save("branchreturn-data",data)
    b=np.array([[.5,.3],[.3,.0198]])
    saved=[]
    for case,prob,hit,limit,eig in [
        ("mixed_branch",p,x@vector([.5,0.,.5],0.),bound(p,q),0.),
        ("oblique",1.,.9,0.,.1),
        ("indefinite",p,.8,bound(p,q),np.linalg.eigvalsh(b).min()),
        ("classical",1.,0.,0.,1.)]:
        saved.append(dict(case=case,p=prob,overlap=hit,ideal=limit,diagnostic_eigenvalue=eig))
    save("branchreturn-controls",saved)


def quantum():
    rng=np.random.default_rng(4523)
    data=[]
    for n,k in [(2,1),(3,2),(7,3),(12,9)]:
        def sample(s):
            z=rng.normal(size=s)+1j*rng.normal(size=s)
            return z/np.linalg.norm(z)
        I=np.eye(n)
        gap=1.
        worst=0.
        for _ in range(300):
            a,b=sample(n),sample(n)
            A,B=[np.outer(x,x.conj()) for x in (a,b)]
            U=np.linalg.qr(sample((n,k)))[0]
            P=U@U.conj().T
            Q=I-P
            p,q=[np.trace(P@z).real for z in (A,B)]
            gap=min(gap,bound(p,q)-np.trace(A@B).real)
            def residual(z,p):
                y,w=P@z@P,Q@z@Q
                h=z-y-w
                return max(abs(np.trace(z@y)-p*p),abs(np.trace(z@w)-(1-p)**2),
                           abs(np.trace(h@h)-2*p*(1-p)),abs(np.trace(y@w)))
            worst=max(worst,residual(A,p),residual(B,q))
        assert worst<1.e-10 and gap>-1.e-10
        data.append(dict(n=n,k=k,trials=300,min_slack=gap,max_error=worst))
    save("branchreturn-quantum",data)


def optical():
    rows=[]
    for p in (0.,.2,.5,.79,.8,.81,1.):
        x=np.sqrt([p/2,p/2,1-p])
        # Routing of three input modes to two disjoint triples and independent analyzers.
        V=np.zeros((6,3))
        V[[0,1,5],[0,1,2]]=1.
        assert np.allclose(V.T@V,np.eye(3))
        for t in (0,pi/3,pi/2,pi):
            y=x*np.exp(1j*np.array([0,t,0]))
            A=V@y
            B=np.outer(A,A.conj())
            for case,Z in [("group",B),("resolved",np.diag(np.diag(B)))]:
                flags=[np.trace(Z[j:j+3,j:j+3]).real for j in (0,3)]
                ret=[(x@Z[j:j+3,j:j+3]@x).real for j in (0,3)]
                target=(1-p)**2+p*p*((1+np.cos(t))/2 if case=="group" else .5)
                assert abs(sum(ret)-target)<1.e-10 and abs(flags[0]-p)<1.e-10
                rows.append(dict(p=p,phase=t,case=case,first=flags[0],second=flags[1],
                                 first_return=ret[0],second_return=ret[1],total=sum(ret)))
    save("branchreturn-rail",rows)
    save("branchreturn-test",[dict(n=n,total=2*n,threshold=.12,
                 false=exp(-n*(.12-.02)**2),miss=exp(-n*(.8*.79**2/2-.02-.12)**2))
                 for n in (300,450,500,600)])


if __name__=="__main__":
    failure()
    quantum()
    optical()
