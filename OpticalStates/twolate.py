"""Two binary meters. Optimize the second meter's physical and label changes."""
import numpy as np
from scipy.optimize import linprog
from common import save

rng=np.random.default_rng(5815)
tol=1.e-8


def response(x,a,c):
    return np.array([1-a-c*x,a+c*x])


def occupation(p,a,c,b,d):
    V=np.sqrt([1-p,p])*np.array([1.,1j])
    first=np.sqrt(np.array([response(i,a,c) for i in (0,1)]).T)
    second=np.sqrt(np.array([response(i,b,d) for i in (0,1)]).T)
    return np.array([[np.linalg.norm(G*H*V)**2 for H in second] for G in first])


def simulate(x,P,a,c,b,d,t,s):
    table=np.zeros((2,2))
    work=memory=0.
    for z,w in zip(x,P):
        for i,pi in enumerate(response(z,a,c)):
            r=z*response(1.,a,c)[i]/pi
            moved=z+t*(r-z)
            second=response(moved,b,d)
            second[1]+=s*d*(r-z)
            second[0]-=s*d*(r-z)
            assert second.min()>=-tol
            table[i]+=w*pi*second
            work+=w*pi*abs(moved-z)
            memory+=w*pi*abs(second[1]-b-d*moved)
    return table,work,memory

def optimize(x,P,a,c,b,d,Q,cap,leak):
    # Variables by initial share and first label are final mean amount,
    # actual conditional yes rate, and two absolute-value bounds.
    n=2*len(x)
    dim=4*n+2
    I=np.eye(dim)
    Z,Y,M,E=(I[i*n:(i+1)*n] for i in range(4))
    q=np.repeat(x,2)
    w=np.array([w*v for w,z in zip(P,x) for v in response(z,a,c)])
    mat=[Z-M,-Z-M,Y-d*Z-E,d*Z-Y-E,w@M,w@E]
    rhs=[q,-q,b*np.ones(n),-b*np.ones(n),cap,leak]
    for i in range(2):
        yes=w[i::2]@Y[i::2]
        mat.extend((yes-I[4*n+i],-yes-I[4*n+i]))
        rhs.extend((Q[i,1],-Q[i,1]))
    result=linprog(I[-1]+I[-2],A_ub=np.vstack(mat),b_ub=np.hstack(rhs),bounds=(0,1),
                   method="highs",options={"primal_feasibility_tolerance":1.e-10,
                                           "dual_feasibility_tolerance":1.e-10})
    assert result.success
    return result.fun

rows=[]
cases=[("half",[.5],[1.],.2,.6,.2,.6),("offset",[.37],[1.],.12,.8,.3,.49),
       ("mixed",[.09,.39,.54,.8],[.1,.3,.15,.45],.19,.45,.08,.85),
       ("binary",[0.,1.],[.37,.63],.2,.6,.2,.6),
       ("blind",[.5],[1.],.2,.0,.2,.6)]
for k in range(8):
    a,c,_=rng.dirichlet([2,3,2])
    b,d,_=rng.dirichlet([2,3,2])
    cases.append(("random"+str(k),rng.random(6),rng.dirichlet(np.ones(6)),a,c,b,d))
for name,x,P,a,c,b,d in cases:
    x,P=np.array(x),np.array(P)
    p=x@P
    F=(x*(1-x))@P
    Q=occupation(p,a,c,b,d)
    for i in range(11):
        for j in range(11-i):
            t,s=i/10,j/10
            W,A,B=simulate(x,P,a,c,b,d,t,s)
            error=abs(W-Q).sum()/2
            best=optimize(x,P,a,c,b,d,Q,A,B)
            assert max(abs(error-2*c*d*F*(1-t-s)),abs(error-best),
                       abs(A-2*c*F*t),abs(B-2*c*d*F*s))<tol
            rows.append(dict(case=name,p=p,first_empty=a,first_slope=c,second_empty=b,second_slope=d,
                             fractional=F,move_share=t,side_share=s,moved=A,side=B,
                             agreement=np.trace(W),target=np.trace(Q),tv=error,optimum=best))
save("twolate-data",rows)
# Nonlinear response saturating at 1 below full action. A fractional input
# can then yield the full conditional probe law already at 0.8.
def clipped(z):
    return response(np.clip((z-.2)/.6,0,1),.2,.6)


W=sum(.5*np.outer(clipped(z),clipped(z)) for z in (.2,.8))
assert np.max(abs(W-occupation(.5,.2,.6,.2,.6)))<tol
print(len(rows),max(abs(r["tv"]-r["optimum"]) for r in rows),rows[0],rows[65])
