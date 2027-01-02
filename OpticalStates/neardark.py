"""49H. An exact shared-variable certificate using locally refined sine splines."""
from fractions import Fraction as F
from itertools import combinations_with_replacement as choose, permutations, product
from collections import Counter
from math import prod, factorial, pi, cos, sin, atan
from functools import lru_cache
import numpy as np
from scipy.sparse import coo_matrix, hstack
from scipy.optimize import linprog
from common import read,save
from phaseprice import maps,out
from twodials import quantum,raw

SCALE=10**14
VIS=F(499999,500000)


def knots(level):
    # Rational points on the circle by specifying the tangent of the half angle.
    aa=list(range(0,180,15))
    for k in range(level):
        for target in [30,90,150]:
            gap=2.25*.18**k
            aa.extend([target-gap,target+gap])
    den=10**8
    return [F(round(den*np.tan(np.deg2rad(a)/2)),den) for a in sorted(aa)]


def exact_d(nodes):
    def vec(t):
        return ((1-t*t)/(1+t*t),2*t/(1+t*t))
    e=[vec(t) for t in nodes]
    turns=e+[(-x,-y) for x,y in e]
    ds=[]
    for j,(x,y) in enumerate(e):
        l=[turns[j-1],turns[j+1]]
        half=sum(abs(x*b-y*a)/(1+x*a+y*b) for a,b in l)/2
        ds.append((x*half,y*half))
    return ds


def form(d,ids):
    x=[d[i][0] for i in ids]
    y=[d[i][1] for i in ids]
    if len(ids)==0:return 0
    if len(ids)==1:return F(5,8)*x[0]
    if len(ids)==2:return (prod(x)+prod(y))/2
    return F(3,16)*(3*prod(x)+sum(x[i]*y[(i+1)%3]*y[(i+2)%3] for i in range(3)))


@lru_cache(maxsize=3)
def incidence(n):
    keys=[k for length in range(4) for k in choose(range(n),length)]
    idx={k:i for i,k in enumerate(keys)}
    cols=list(choose(range(2*n),3))
    row=[];col=[];val=[]
    for j,h in enumerate(cols):
        for t in permutations(h):
            for k in range(4):
                loc=tuple(x%n for x in t[:k])
                if tuple(sorted(loc))==loc:
                    row.append(idx[loc]);col.append(j)
                    val.append(prod(1 if x<n else -1 for x in t[:k]))
    B=coo_matrix((val,(row,col)),shape=(len(keys),len(cols))).tocsc()
    B.eliminate_zeros()
    return B,keys,cols


def fit(e,inner=False):
    n=len(e)
    B,keys,cols=incidence(n)
    A=np.stack([np.cos(e),np.sin(e)],axis=1)
    th=np.diff(np.r_[e,e[0]+np.pi])
    # Density coefficients for a continuous implementation, or exact cell
    # integrals for the finite inner probe on a uniform grid only.
    if inner:
        assert np.ptp(th)<1.e-9
        D=A*np.sin(pi/(2*n))
    else:
        D=A*((np.tan(th/2)+np.roll(np.tan(th/2),1))/2)[:,None]
    rhs=np.array([6*float(form(D,i)) for i in keys])
    r=linprog(np.r_[np.zeros(len(cols)),-1],A_eq=hstack([B,-rhs[:,None]]),
              b_eq=np.r_[6.,np.zeros(len(keys)-1)],method="highs",
              options={"primal_feasibility_tolerance":1.e-9,"dual_feasibility_tolerance":1.e-9})
    assert r.success,r.message
    return -r.fun,r.x[:-1],cols


def generate():
    rows=[]
    for n in [4,6,8,10,12]:
        e=np.arange(n)*pi/n
        v0=fit(e)[0];v1=fit(e,True)[0]
        r=1/cos(pi/(2*n))
        shrink=1/(1+(r-1)*(1+r)**2)
        assert v1*shrink<v0+1.e-8 and v0<=v1+1.e-8
        rows.append(dict(n=n,inner_grid=v1,sufficient=v0,converted=v1*shrink))
    save("neardark-grid",rows)
    data=[]
    for lev in [0,1,2]:
        knots0=knots(lev)
        e=np.array([2*atan(t) for t in knots0])
        v,p,cols=fit(e)
        data.append(dict(level=lev,n=len(e),numeric=v,gap=1-v))
    save("neardark-data",data)
    save("neardark-nodes",[dict(label=i,tangent=str(t)) for i,t in enumerate(knots0)])
    # The LP suggests a subprobability law only. Never rely on the last digits.
    saved=[]
    for (i,j,k),weight in zip(cols,p):
        charge=max(0,int(np.floor(SCALE*float(VIS)*weight/v)))
        if charge:
            saved.append(dict(i=i,j=j,k=k,charge=charge))
    save("neardark-rules",saved)


def proof():
    """No optimizer: read the integer tickets, compute exact residuals and bound cost."""
    nodes=[F(a["tangent"]) for a in read("neardark-nodes")]
    n=len(nodes)
    assert nodes[0]==0 and all(x<y for x,y in zip(nodes,nodes[1:]))
    d=exact_d(nodes)
    coeff=Counter()
    atoms=[]
    for row in read("neardark-rules"):
        ids=[int(row[k]) for k in "ijk"]
        mass=int(row["charge"])
        assert mass>0 and 0<=min(ids) and max(ids)<2*n
        for q in permutations(ids):
            atoms.append((q,mass/(6*SCALE)))
            # Count sorted observed label tuples. Use a different symmetrization
            # from the search by counting all orders, then dividing below.
            for k in range(4):
                z=tuple(sorted(j%n for j in q[:k]))
                coeff[z]+=mass*prod(1 if j<n else -1 for j in q[:k])
    rest=F(1)-F(coeff[()],6*SCALE)
    charge=0
    patches={}
    for k in [1,2,3]:
        for ids in choose(range(n),k):
            mult=prod(factorial(i) for i in Counter(ids).values())
            same=factorial(k)//mult
            c=F(coeff[ids],6*SCALE*same)
            error=VIS*form(d,ids)-c
            paid=abs(error)*F(6,mult*factorial(3-k))
            patches[ids]=float(error)
            charge+=-((-paid.numerator*SCALE)//paid.denominator)
    assert rest>0 and charge<F(SCALE)*rest
    return dict(records=len(atoms)//6,constraints=len(patches),remaining=int(rest*SCALE),
                paid_bound=charge,spare=int(rest*SCALE)-charge,denominator=SCALE),atoms,patches,d,nodes


def check():
    counts,atoms,patches,d,nodes=proof()
    save("neardark-budget",[counts])
    print(counts)
    n=len(nodes)
    angles=np.array([2*atan(t) for t in nodes])
    knots2=np.r_[angles,angles+pi]
    labels=np.array([q for q,_ in atoms])
    weights=np.array([x for _,x in atoms])
    def means(phi):
        # Compute the mean sign of each local instruction directly by elementary
        # integrals on each arc, without Fourier evaluation of the state.
        ans=[]
        for i,t in enumerate(angles):
            a=knots2[i-1] if i else knots2[-1]-2*pi
            b=knots2[i+1]
            h=0.;tot=0.
            for u,v,inc in [(a,t,True),(t,b,False)]:
                points=[u]+[phi+(k+.5)*pi for k in range(-8,9) if u<phi+(k+.5)*pi<v]+[v]
                for x,y in zip(points,points[1:]):
                    p=(cos(x-u)-cos(y-u) if inc else cos(v-y)-cos(v-x))/sin(v-u)
                    h+=np.sign(cos(phi-(x+y)/2))*p
                    tot+=p
            ans.append(h/tot)
        assert np.max(abs(np.array(ans)@np.array(d,float)-[cos(phi),sin(phi)]))<1.e-8
        return np.r_[ans,-np.array(ans)]
    dense=[]
    for k in [1,2,3]:
        dense.append(np.array([patches[tuple(sorted(idx))] for idx in product(range(n),repeat=k)]).reshape([n]*k))
    rng=np.random.default_rng(4908)
    R=float(VIS)*out(maps()["pair"],0.)+(1-float(VIS))*np.eye(8)/8
    rows=[]
    for u in [[0,0,0],[pi/3,-pi/3,0],[pi/3+.001,-pi/3-.001,0],*rng.uniform(-pi,pi,(12,3))]:
        V=np.array([means(a) for a in u])
        z=V[np.arange(3),labels]
        corr={}
        for bits in product([0,1],repeat=3):
            loc=np.flatnonzero(bits)
            if not len(loc):corr[bits]=1.;continue
            delta=dense[len(loc)-1]
            for i in loc:delta=V[i,:n]@delta
            corr[bits]=np.dot(weights,np.prod(z[:,loc],axis=1))+delta
        fitlaw=np.array([sum(x*prod(s**np.array(k)) for k,x in corr.items())/8
                         for s in map(np.array,product([1,-1],repeat=3))])
        oracle=quantum(R,u)
        err=np.max(abs(fitlaw-oracle))
        assert max(err,abs(sum(fitlaw)-1),-min(fitlaw))<1.e-8
        rows.append(dict(a=u[0],b=u[1],c=u[2],minus=fitlaw[-1],err=err))
    save("neardark-test",rows)


if __name__=="__main__":
    generate()
    check()
