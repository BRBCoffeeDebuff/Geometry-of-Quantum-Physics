"""Exact local decompositions with one exceptional card and direct order checks."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import csv
from scipy.optimize import linprog
from common import np,save,figure,finish,blue,orange,green,gray
with (Path(__file__).resolve().parent/"open-cells.csv").open() as fp:
    rows=list(csv.DictReader(fp))
P=list(product(range(2),repeat=3))
pairs=list(product(P,repeat=2))
def bad(u):
    return int(max(u)>u[2])
cost=np.array([max(bad(a),bad(b)) for a,b in pairs])
both=np.array([bad(a)+bad(b) for a,b in pairs])
def point(a,b):
    return [1,*a,*b,*[x*y for x in a for y in b]]
V=np.array([point(a,b) for a,b in pairs]).T
def score(v):
    return v[7]+v[8]+v[10]-v[11]-v[9]-v[13]
assert np.all(score(V)<=both) and np.all(both<=2*cost)

def table(mu):
    R={(r['A'],r['B'],r['cell']):F(r['exact']) for r in rows if r['mean']==mu}
    S="12O"
    x=[R[i,'O','10']+R[i,'O','11'] for i in S]
    y=[R['O',j,'01']+R['O',j,'11'] for j in S]
    return [F(1),*x,*y,*[R[i,j,'11'] for i in S for j in S]],R

def blocks(v):
    n=v[0]
    x,y=v[1:4],v[4:7]
    j=[v[7:10],v[10:13],v[13:16]]
    k=j[2][2]
    left=x[2]-k
    right=y[2]-k
    none=n-k-left-right
    A=[x[i]-j[i][2] for i in range(2)]
    B=[y[i]-j[2][i] for i in range(2)]
    conditions=[k,left,right,none]
    for a,b in zip(A,B):
        conditions.extend([a,b,left-a,right-b])
    # probabilities in the joint open block, unnormalized
    target={}
    corr=[]
    for i,l in product(range(2),repeat=2):
        p,r,t=j[i][l],j[i][2],j[2][l]
        for (a,b),val in zip([(0,0),(0,1),(1,0),(1,1)],[k-r-t+p,t-p,r-p,p]):
            conditions.append(val)
            target[i,l,a,b]=val
        corr.append(k-2*(r+t)+4*p)
    inequalities=[2*k-abs(sum(corr)-2*h) for h in corr]
    return min(conditions),min(inequalities),target,none,left,right,A,B

def axis(t,x):
    close=min(x)
    return [(1,1,close),(1,0,x[0]-close),(0,1,x[1]-close),(0,0,t-max(x))]

def build(v):
    w=score(v)/2
    imp=((1,1,0),(1,0,0))
    r=[p-w*g for p,g in zip(v,point(*imp))]
    lo,slack,T,none,left,right,A,B=blocks(r)
    assert w>=0 and lo>=0 and slack==0 and score(r)==0
    z=(0,0,0)
    weights={imp:w,(z,z):none}
    for i,j,p in axis(left,A): weights[(i,j,1),z]=p
    for i,j,p in axis(right,B): weights[z,(i,j,1)]=p
    for i,j,k,l in product(range(2),repeat=4):
        u,h=(i,j,1),(k,l,1)
        loss=[(a,b,u[a],h[b]) for a,b in product(range(2),repeat=2) if (u[a]^h[b])!=a*b]
        if len(loss)==1:
            weights[u,h]=T[loss[0]]
    assert sum(weights.values())==1 and min(weights.values())>=0
    assert all(sum(point(*q)[i]*p for q,p in weights.items())==v[i] for i in range(16))
    return weights

def LP(v,obj,ordered=False):
    keep=cost==0 if ordered else cost>=0
    R=linprog(obj[keep],A_eq=V[:,keep],b_eq=np.array(v,float),
              method="highs",options=dict(primal_feasibility_tolerance=1.e-10))
    if not R.success: assert R.status==2
    return R.fun if R.success else None

cert,data,checks=[],[],[]
for mu in ["0.08","0.02","0.37"]:
    v,R=table(mu)
    T=build(v)
    for (u,h),w in T.items():
        if w: cert.append(dict(mean=float(mu),A="".join(map(str,u)),B="".join(map(str,h)),
                               exceptional=max(bad(u),bad(h)),fraction=str(w),weight=float(w)))
    for (i,j,c),p in R.items():
        assert p==sum(w for (u,h),w in T.items() if
                     str(u["12O".index(i)])+str(h["12O".index(j)])==c)
    e=score(v)/2
    f=LP(v,cost)
    g=LP(v,both)
    assert abs(float(e)-f)<1.e-8 and abs(float(2*e)-g)<1.e-8
    plus=(v[7]+v[8]+v[10])/9
    minus=plus-score(v)/9
    lam=.008
    typical=float(plus)*np.log1p(lam)+float(minus)*np.log1p(-lam)
    lower=4.5*(np.expm1(typical-np.log(200)/20_000_000)/lam-1.e-5)
    data.append(dict(mean=float(mu),score=float(score(v)),min_exceptional=float(e),
                     exact=str(e),LP=f,min_bad_sides=g,example_lower=lower))
    print(mu,float(e),lower,len([w for w in T.values() if w]))
# Independent full LP and block comparison, including the zero-mass boundaries.
rng=np.random.default_rng(614618)
def check(name,columns,n):
    ok,total=0,0
    for j in range(n):
        if n==len(columns): v=V[:,columns[j]]
        else:
            weights=rng.integers(1,30,size=12)
            v=V[:,rng.choice(columns,size=len(weights))]@weights
        m,h=blocks(v)[:2]
        passed=min(m,h)>=0
        assert passed==(LP(v,cost,True) is not None)
        ok+=int(passed)
        total+=1
    checks.append(dict(test=name,n=total,passed_order=ok))
check("vertices",np.arange(64),64)
check("mixed ordered",np.flatnonzero(cost==0),200)
check("mixed arbitrary",np.arange(64),500)
# Ordinary deterministic counterexample to universal sharpness.
v=np.array(point((1,1,0),(1,0,1)))
assert score(v)==1 and LP(v,cost)==1
checks.append(dict(test="single bad side",n=1,passed_order=0))
# All block cells are nonnegative. Bob always fires when open, so any fit
# has no doubly exceptional pair. The score lower bound doubles in that case.
quad=[((1,1,0),(1,0,1)),((0,0,1),(0,0,1)),((0,1,1),(1,0,1)),((1,0,1),(1,1,1))]
v=np.mean([point(*p) for p in quad],axis=0)
assert v[6]==1 and blocks(v)[0]>=0 and score(v)==.25 and LP(v,cost)==.25
checks.append(dict(test="nonnegative blocks, Bob open always",n=1,passed_order=0))
# One score alone cannot detect the relabeled violation.
u=table("0.08")[0]
r=[u[i] for i in [0,2,1,3,4,5,6,10,11,12,7,8,9,13,14,15]]
assert score(r)<0 and min(blocks(r)[:2])<0 and LP(r,cost,True) is None
checks.append(dict(test="relabel A",n=1,passed_order=0))
save("exceptions-data",data)
save("exceptions-tests",checks)
save("exceptions-cards",cert)
fig,(a,b)=figure("exceptions","How often would opening the path have to suppress a click?",size=(9.4,3.8))
for j,w in enumerate(data):
    a.bar(j,100*w["min_exceptional"],width=.55,color=blue)
    a.text(j,100*w["min_exceptional"]+.025,f"{100*w['min_exceptional']:.3f}%",ha="center",fontsize=9)
a.set(xticks=range(3),xticklabels=[.08,.02,.37],xlabel="Mean pairs per mode",ylabel="Minimum exceptional pairs (%)",ylim=(0,1.31))
m=np.arange(1e5,2e7,100000)
for w,col in zip(data,[blue,green,orange]):
    v=table(str(w["mean"]))[0]
    plus=(v[7]+v[8]+v[10])/9
    minus=plus-score(v)/9
    typical=float(plus)*np.log1p(lam)+float(minus)*np.log1p(-lam)
    floor=4.5*(np.expm1(typical-np.log(200)/m)/lam-1.e-5)
    b.plot(m/1.e6,100*np.maximum(0,floor),label=f"Mean {w['mean']}",color=col)
b.legend(fontsize=8)
b.set(xlabel="Pumps (millions)",ylabel="Illustrative lower bound (%)",ylim=(0,1.31))
finish(fig,"exceptions")
