"""49X. Compatibility with all 27 sign and missing patterns."""
from itertools import product
from math import pi,cos
import numpy as np
from scipy.optimize import linprog
from common import save
from sixrays import effective,vectors
from splitvote import critical
from twodials import S

# Unanimous triple, matching pair, one sign, split vote, no information.
V=np.array([39/40,5/6,5/8,1/8,0.])


def rates(e,coarse=False):
    x=1-e
    r=np.array([5*e**3/8,9*e*e*x/4,3*e*x*x,3*e**3/8,x**3+3*e*e*x/4])
    if coarse:
        r[-1]+=sum(r[1:3])
        r[1:3]=0.
    return r


def threshold(r,m):
    # Variables symmetric probability p_ij, nonnegative projection x_ij, visibility.
    I=np.eye(51)
    size=5
    p=I[:25].reshape(size,size,-1)
    x=I[25:50].reshape(size,size,-1)
    eq=np.vstack([p.sum(axis=1),x.sum(axis=1)-(r*V)[:,None]*I[-1],
                  np.array([p[i,j]-p[j,i] for i in range(size) for j in range(i)])])
    rhs=np.r_[r,np.zeros(15)]
    mid=(np.arange(m)+.5)*pi/(2*m)
    f=cos(pi/(4*m))
    rows=np.vstack([np.cos(mid)[:,None]*x[i,j]+np.sin(mid)[:,None]*x[j,i]-f*p[i,j]
                    for i in range(size) for j in range(i+1)])
    q=linprog(-I[-1],A_ub=rows,b_ub=np.zeros(len(rows)),A_eq=eq,b_eq=rhs,bounds=[(0.,1.)]*51,
              options={"primal_feasibility_tolerance":1.e-10,"dual_feasibility_tolerance":1.e-10})
    assert q.success,q.message
    a=p@q.x
    w=x@q.x
    assert (np.hypot(w,w.T)-a).max()<1.e-8
    assert max(abs(a.sum(1)-r))<1.e-8 and max(abs(w.sum(1)+q.fun*r*V))<1.e-8
    return min(1,-q.fun),min(1,-q.fun/f),q.eqlin.marginals[5:10]


def label(s):
    k=sum(t!=0 for t in s)
    n=sum(s)
    if n==0:return 4,0
    return {1:2,2:1,3:0 if abs(n)==3 else 3}[k],np.sign(n)


def outcomes(e,a):
    # Keep all missing positions and minority placements.
    E=effective([a]*3)
    rows=[]
    for s in product([1,-1,0],repeat=3):
        t=np.array(s)
        k=sum(t!=0)
        w=e**k*(1-e)**(3-k)
        op=w*E[np.all((S==t)|(t==0),axis=1)].sum(0)
        i,b=label(s)
        ref=w*{0:1,1:.5,2:(.375 if b else .125),3:(5/16 if i==0 else 1/16)}[k]
        d=np.r_[1,b*V[i]*vectors(a),0]*ref
        rows.append(dict(eff=e,angle=a,pattern="".join({1:"+",-1:"-",0:"."}[z] for z in s),
                         flag=i,sign=b,mass=op[0],error=max(abs(d-op))))
    assert max(f["error"] for f in rows)<1.e-10
    assert max(abs(np.bincount([f["flag"] for f in rows],weights=[f["mass"] for f in rows])-rates(e)))<1.e-10
    return rows


def main():
    rows=[]
    rng=np.random.default_rng(4924)
    tests=[0.,.6,.8,.85,.9,.95,.98,1.]
    for e in tests:
        for a in [0.,pi/2,*rng.uniform(-pi,pi,2)]:
            rows.extend(outcomes(e,a))
    save("partialsigns-events",rows)
    rows=[]
    for e in tests:
        for m in [8,32,128,512]:
            lo,hi,d=threshold(rates(e),m)
            print(e,m,lo,hi,d) if m==512 else None
            if e==1:assert lo-1.e-9<=critical()<=hi+1.e-9
            rows.append(dict(eff=e,segments=m,low=lo,high=hi))
    save("partialsigns-refine",rows)
    rows=[]
    for e in np.linspace(0,1,101):
        a,b,_=threshold(rates(e),64)
        c,d,_=threshold(rates(e,True),64)
        assert b>a-1.e-9 and a<d+1.e-9
        rows.append(dict(eff=e,all_low=a,all_high=b,complete_low=c,complete_high=d))
    save("partialsigns-data",rows)


if __name__=="__main__":
    main()
