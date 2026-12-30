"""45X. One signed attenuation and a scalar overlap bound."""
from math import sqrt,exp
import numpy as np
from scipy.optimize import linprog
from common import save


def cap(q,m,t):
    return min(1.,t*q+(1+t*m)/(1+t))


def lp(q,m,t):
    # Unknown p,A,B. Impose reverse branch ceilings and both bounds on signed return.
    a,b=min(1,t),min(1,1/t)
    h=a*a+a*b
    g=b*b+a*b
    K=1-m
    M=[[-1,1,0],[1,0,1],[0,-h,-g],[b*b-a*a,h,g],[0,h,g]]
    rhs=[0,1,-a*b*K,b*b+a*b*K,a*a*q+b*b*(1-q)+a*b*K]
    ans=linprog([-1,0,0],A_ub=M,b_ub=rhs,bounds=[(0,1),(0,q),(0,1-q)],method="highs")
    assert ans.success
    return ans.x


def run():
    rows=[]
    for t in (.4,1.,2.,2.5,3.,4.,7.25,10.):
        for q,m in [(0.,0.),(0.,.19),(.00336,.19174),(.2,.3),(.5,.01),(.95,.05),(1.,1.)]:
            p,A,B=lp(q,m,t)
            assert abs(p-cap(q,m,t))<1.e-9
            rows.append(dict(ratio=t,q=q,m=m,p=p,first=A,second=B,formula=cap(q,m,t)))
    save("onesign-data",rows)
    rng=np.random.default_rng(4524)
    out=[]
    for n,k in [(2,1),(3,1),(6,4),(11,8)]:
        high=bad=0.
        slack=1.
        for _ in range(180):
            def rand(m):
                z=rng.normal(size=m)+1j*rng.normal(size=m)
                return z/np.linalg.norm(z)
            x,y=rand(n),rand(n)
            V=np.linalg.qr(rand((n,k)))[0]
            P=V@V.conj().T
            Q=np.eye(n)-P
            p,q=[np.linalg.norm(P@z)**2 for z in (x,y)]
            A,B=[abs(np.vdot(y,Z@x))**2 for Z in (P,Q)]
            back=abs(np.vdot(x,P@y))**2
            K=abs(np.vdot(y,x))**2
            for t in (.4,1.,3.,7.25):
                a,b=min(1.,t),min(1.,1/t)
                direct=abs(np.vdot(y,(a*P-b*Q)@x))**2
                formula=a*a*A+b*b*B-a*b*(K-A-B)
                high=max(high,abs(direct-formula),abs(back-A))
                slack=min(slack,cap(q,1-K,t)-p)
                wrong=a*a*A+b*b*B+a*b*(K-A-B)
                bad=max(bad,abs(direct-wrong))
        assert high<1.e-10 and slack>-1.e-10
        out.append(dict(n=n,k=k,draws=180,error=high,slack=slack,wrong_sign_error=bad))
    save("onesign-matrix",out)
    rows=[]
    # Use branch three as yes, since it is the weaker contribution in the counterexample.
    for case,A,B,K in [("mixed",.005,.4455,.4505+sqrt((1-.803782)*.5)),
                       ("indefinite",.005,.495,.8),("qubit",.0625,.5625,1.)]:
        for t in (1.,2.,3.,4.,8.):
            z=A+B/t**2-(K-A-B)/t
            rows.append(dict(case=case,ratio=t,first=A,second=B,K=K,required=z))
    save("onesign-failure",rows)


def trial():
    rules=[]
    for t in (1.,2.,2.5,3.,4.,5.,6.):
        d=t/2
        e=t/(2*(1+t))
        m0=1-e
        m1=.80004-d*.00336-e*.19174
        bias=.002*(1+d+e)
        g=(m1-m0)/2-bias
        rules.append(dict(ratio=t,limit=m0,reference=m1,bias=bias,
                          risk4000=exp(-8000*g*g/(.5+d*d+e*e)) if g>0 else 1.))
    save("onesign-ratios",rules)
    save("onesign-test",[dict(n=n,total=4*n,cut=.674,
           risk=exp(-2*n*(.674-.625-.00575-.002)**2/2.890625),
           miss=exp(-2*n*(.723-.00575-.674)**2/2.890625))
           for n in (3500,3800,4000,4200)])
    rows=[]
    for p in (.25,.6,.8,1.):
        for t in (1.,3.,7.25):
            x=np.sqrt([p,1-p])
            D=np.diag([1.,-1/t])
            transmitted=np.linalg.norm(D@x)**2
            ret=abs(x@D@x)**2
            rows.append(dict(p=p,ratio=t,returned=ret,other=transmitted-ret,lost=1-transmitted,
                             wrong=abs(x@abs(D)@x)**2))
    save("onesign-rail",rows)


if __name__=="__main__":
    run()
    trial()
