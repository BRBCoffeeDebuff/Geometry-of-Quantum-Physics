"""49G. Simulate the noisy quantum table by switches conditioned on a finite list."""
from fractions import Fraction as F
from math import prod,pi,cos,sin,log,exp,ceil,atan
from common import save,read
from twodials import quantum,design,S
from phaseprice import out,maps
from itertools import product,permutations,combinations_with_replacement as choose
from scipy.optimize import linprog
import numpy as np


def v6(t):
    c=(1-t*t)/(1+t*t);s=2*t/(1+t*t)
    e=[(F(1),F(0)),(c,s),(s,c),(F(0),F(1)),(-s,c),(-c,s)]
    v=[]
    for i,(x,y) in enumerate(e):
       w=F(0)
       for j in (i-1,i+1):
           a,b=e[j%6]
           sg=1 if 0<=j<6 else -1
           w+=abs(x*b-y*a)/(1+sg*(x*a+y*b))/2
       v.append((x*w,y*w))
    return v


def matrix(v):
    n=len(v)
    choices=list(choose(range(2*n),3))
    A=[[6]*len(choices)]
    b=[F(6)]
    def dot(i,j):return v[i][0]*v[j][0]+v[i][1]*v[j][1]
    for k in (1,2,3):
       for ids in choose(range(n),k):
           if k==1:c=F(5,8)*v[ids[0]][0]
           if k==2:c=dot(*ids)/2
           if k==3:
               i,j,l=ids
               c=F(3,16)*(v[i][0]*dot(j,l)+v[j][0]*dot(i,l)+v[l][0]*dot(i,j))
           b.append(6*c)
           A.append([sum(prod((1 if x<n else -1) if x%n==y else 0 for x,y in zip(h,ids)) for h in permutations(q)) for q in choices])
    return A,b,choices


VIS=F(49,50)


def solve():
    A,b,choices=matrix(v6(F(1,4)))
    target=b[:1]+[VIS*x for x in b[1:]]
    r=linprog(np.zeros(len(choices)),A_eq=A,b_eq=np.array(target,float),method="highs")
    assert r.success
    ids=[int(i) for i in np.where(r.x>1.e-9)[0]]
    # Recover an exact basic solution, then check all equations from scratch.
    R=[[F(z[i]) for i in ids]+[x] for z,x in zip(A,target)]
    for j in range(len(ids)):
        k=next(l for l in range(j,len(R)) if R[l][j])
        R[k],R[j]=R[j],R[k]
        R[j]=[x/R[j][j] for x in R[j]]
        for l,row in enumerate(R):
            if j!=l and row[j]:R[l]=[x-row[j]*y for x,y in zip(row,R[j])]
    w=[row[-1] for row in R[:len(ids)]]
    assert min(w)>0 and sum(w)==1
    for row,y in zip(A,target):assert sum(row[i]*x for i,x in zip(ids,w))==y
    save("switches-rules",[dict(a=choices[i][0],b=choices[i][1],c=choices[i][2],weight=str(x)) for i,x in zip(ids,w)])


def certify():
    """Full ordered tensor check using a direct expansion of the saved mixture."""
    weights={}
    for row in read("switches-rules"):
        p=F(row["weight"])
        assert p>0
        for abc in permutations([int(row[k]) for k in 'abc']):
            weights[abc]=weights.get(abc,F(0))+p/6
    assert sum(weights.values())==1
    # Half-angle 1/4 gives node (15/17,8/17) and nodal weights 1/4 and 51/184.
    v=[(F(1,4),F(0)),(F(45,184),F(3,23)),(F(3,23),F(45,184)),
       (F(0),F(1,4)),(F(-3,23),F(45,184)),(F(-45,184),F(3,23))]
    assert v==v6(F(1,4))
    coeff={}
    for abc,p in weights.items():
        for mask in product([0,1],repeat=3):
            idx=tuple(i%6 if k else -1 for i,k in zip(abc,mask))
            sign=prod(-1 if k and i>=6 else 1 for i,k in zip(abc,mask))
            coeff[idx]=coeff.get(idx,F(0))+sign*p
    for idx in product(range(-1,6),repeat=3):
        q=[v[i] for i in idx if i>=0]
        x=[u[0] for u in q]
        y=[u[1] for u in q]
        if len(x)==0:ref=F(1)
        if len(x)==1:ref=VIS*F(5,8)*x[0]
        if len(x)==2:ref=VIS*(prod(x)+prod(y))/2
        if len(x)==3:
            ref=VIS*F(3,16)*(3*prod(x)+sum(x[j]*y[(j+1)%3]*y[(j+2)%3] for j in range(3)))
        assert coeff.get(idx,F(0))==ref
    return np.array(list(weights)),np.array([float(p) for p in weights.values()])


KNOT=np.array([0,2*atan(.25),pi/2-2*atan(.25),pi/2,pi/2+2*atan(.25),pi-2*atan(.25)])
KNOT=np.r_[KNOT,KNOT+pi]


def response(i,angle):
    # Exact integration of the sign over both sides of the sine hat.
    l=KNOT[i-1] if i else KNOT[-1]-2*pi
    c=KNOT[i];r=KNOT[(i+1)%12]+(2*pi if i==11 else 0)
    total=0.;value=0.
    for a,b,up in [(l,c,True),(c,r,False)]:
        nodes=[a]+[angle+pi/2+j*pi for j in range(-10,11) if a<angle+pi/2+j*pi<b]+[b]
        for x,y in zip(nodes,nodes[1:]):
            mass=(cos(x-a)-cos(y-a) if up else cos(b-y)-cos(b-x))/sin(b-a)
            value+=np.sign(cos((x+y)/2-angle))*mass
            total+=mass
    assert total>0 and abs(value/total)<=1+1.e-10
    return value/total


def check():
    ids,w=certify()
    ref=float(VIS)*out(maps()["pair"],0.)+(1-float(VIS))*np.eye(8)/8
    rng=np.random.default_rng(4906)
    rows=[];alignment=[]
    for a in [[0,0,0],[pi/2]*3,[pi/3,-pi/3,0],[pi/3+.0001,-pi/3+.0002,0],
              [pi/6]*3, *rng.uniform(-pi,pi,(30,3))]:
        T=np.array([[response(i,t) for i in range(12)] for t in a])
        means=T[np.arange(3),ids]
        classical=np.array([np.dot(w,np.prod((1+means*s)/2,axis=1)) for s in S])
        exact=quantum(ref,a)
        allerr=[]
        for record in product([1,-1,0],repeat=3):
            valid=np.array(record)!=0
            which=np.all(S[:,valid]==np.array(record)[valid],axis=1)
            scale=.9**valid.sum()*.1**(3-valid.sum())
            allerr.append(abs(np.sum(exact[which]-classical[which])*scale))
        err=max(abs(exact-classical))
        assert max(err,*allerr,abs(sum(classical)-1))<1.e-8
        rows.append(dict(a=a[0],b=a[1],c=a[2],worst=err,lossy=max(allerr),minus=classical[-1]))
        if len(rows)<=2:alignment.append(classical)
    save("switches-data",rows)
    save("switches-response",[dict(angle=t,local=response(0,t),arrow=cos(t))
                              for t in np.linspace(-pi,pi,181)])
    q,s,b=design("common")
    gap=q@np.sum(s*np.array(alignment),axis=1)-b
    assert abs(gap-(float(VIS)*(10/9+5/48)-10/9)/(22/9))<1.e-9
    d=.9**3*gap
    g=d/2-.005
    n=ceil(2*log(100)/g**2)
    save("switches-test",[dict(visibility=float(VIS),arrow=b,local=b+d,quantum=b+d,cut=b+d/2,
                              launches=n,risk=exp(-n*g*g/2))])


def screen():
    # Necessary total mass for the prescribed signed marginals on unoriented lines.
    rows=[]
    for n in [32,64,128,256,512,1024]:
        u=(np.arange(n)+.5)*pi/n
        a=u[:,None];b=u[None,:]
        t=pi/2
        single=5/8*t*np.abs(np.cos(u))
        pair=.5*t*t*np.abs(np.cos(a-b))
        triple=3/16*t*t*np.hypot(2*np.cos(a)*np.cos(b)+np.cos(a-b),np.sin(a+b))
        joint=np.maximum(single,np.mean(np.maximum(pair,triple),axis=0))
        rows.append(dict(nodes=n,single=single.mean(),pair=pair.mean(),triple=triple.mean(),lower=joint.mean()))
    save("switches-mass",rows)
    rows=[]
    for t in [F(1,4),F(4,15),F(3,11),F(7,26),F(11,41)]:
        A,b,choices=matrix(v6(t))
        d=np.array(b,float);d[0]=0.
        s=linprog(np.r_[np.zeros(len(choices)),-1],A_eq=np.column_stack((A,-d)),b_eq=np.array(b,float)-d,method="highs")
        assert s.success
        rows.append(dict(tangent=str(t),angle=2*atan(float(t)),finite_ceiling=-s.fun))
    save("switches-scan",rows)


if __name__=="__main__":
    solve()
    check()
    screen()
