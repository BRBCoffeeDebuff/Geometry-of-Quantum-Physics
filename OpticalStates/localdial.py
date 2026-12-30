"""49F. Finite shared randomness, a rational local model and a curved zero."""
from itertools import combinations_with_replacement as choose,product,permutations
from fractions import Fraction as F
from math import pi,sqrt,sin,cos,prod
import numpy as np
from scipy.optimize import linprog
from phaseprice import out,maps
from twodials import S,raw,quantum
from common import save


def moment(V,ids):
    if len(ids)==0:return 1
    if len(ids)==1:return .625*V[ids[0],0]
    if len(ids)==2:return .5*np.dot(V[ids[0]],V[ids[1]])
    a,b,c=V[list(ids)]
    return 3/16*(a[0]*(b@c)+b[0]*(a@c)+c[0]*(a@b))


def fit(V,restricted=True,model=False):
    n=len(V)
    plans=np.array(list(product([-1,1],repeat=n)))
    if restricted:plans=plans[(plans[:,1:]!=plans[:,:-1]).sum(1)<=1]
    choices=np.array(list(choose(range(len(plans)),3)))
    target=[];rows=[]
    for k in range(4):
        for ids in choose(range(n),k):
            target.append(moment(V,ids))
            row=sum(np.prod(plans[choices[:,p],ids],axis=1) for p in permutations(range(3),k))
            rows.append(row/[1,3,6,6][k])
    C=np.array(rows)
    # Maximum multiplier on all non-constant moments against uniform noise.
    direction=np.array(target)
    direction[0]=0
    y=np.zeros(len(target))
    y[0]=1
    ans=linprog(np.r_[np.zeros(len(choices)),-1],A_eq=np.column_stack((C,-direction)),
                b_eq=y,method="highs")
    assert ans.success
    if model:
        pos=np.flatnonzero(ans.x[:-1]>1.e-9)
        assert abs(ans.fun+1)<1.e-8
        return [(plans[choices[i]],F(float(ans.x[i])).limit_denominator(10**6)) for i in pos]
    return -ans.fun


def geometry():
    rows=[]
    # One-switch strategies are a subset of arbitrary local functions.
    for n in range(2,10):
        for shift in [0,.5]:
            phi=(np.arange(n)+shift)*np.pi/n
            for outer in [False,True]:
                scale=1/cos(pi/(2*n)) if outer else 1.
                V=scale*np.column_stack((np.cos(phi),np.sin(phi)))
                eps=np.array(list(product([1,-1],repeat=3)))
                low=1.
                for a,b,c in choose(range(n),3):
                    p=(1+eps@np.array([moment(V,[k]) for k in [a,b,c]])+
                       np.array([moment(V,[a,b]),moment(V,[b,c]),moment(V,[c,a])])@
                       (eps*np.roll(eps,-1,axis=1)).T+eps.prod(1)*moment(V,[a,b,c]))/8
                    low=min(low,min(p))
                if outer:assert low<0
                else:assert low>-1.e-10
                val=fit(V)
                full=fit(V,False) if n<=4 else ""
                rows.append(dict(axes=n,offset=shift,outer=int(outer),min_probability=low,
                                 threshold_factor=val,all_factor=full))
    save("localdial-grid",rows)


def exact():
    phi=np.arange(3)*pi/3
    V=np.column_stack([np.cos(phi),np.sin(phi)])
    rules=fit(V,True,True)
    # Check all 27 forms times eight signs, including every marginal by summation.
    assert sum(p for _,p in rules)==1 and all(p>0 for _,p in rules)
    def fmt(z):return ''.join("+" if x==1 else "-" for x in z)
    save("localdial-rules",[dict(A=fmt(k[0]),B=fmt(k[1]),C=fmt(k[2]),weight=str(p))
                           for k,p in rules])
    x=[F(1),F(1,2),F(-1,2)]
    def dot(a,b):return [F(1),F(1,2),F(-1,2)][abs(a-b)]
    state=out(maps()["pair"],0.)
    rows=[]
    for ids in product(range(3),repeat=3):
        a,b,c=ids
        angles=phi[list(ids)]
        table=quantum(state,angles)
        h={tuple(s):F(0) for s in S}
        for k,p in rules:
            for j in permutations(range(3)):
                h[tuple(k[j[i],ids[i]] for i in range(3))]+=p/6
        for (d,e,f),m in zip(S.tolist(),table):
            ref=(1+F(5,8)*(d*x[a]+e*x[b]+f*x[c])+
                 (d*e*dot(a,b)+e*f*dot(b,c)+d*f*dot(a,c))/2+
                 F(3,16)*d*e*f*(x[a]*dot(b,c)+x[b]*dot(a,c)+x[c]*dot(a,b)))/8
            assert h[d,e,f]==ref and abs(m-float(ref))<1.e-9
            rows.append(dict(a=a,b=b,c=c,signs=fmt((d,e,f)),local=str(h[d,e,f]),
                             target=str(ref),direct=m,lossy=.9**3*m))
    save("localdial-data",rows)
    return rules


def interpolate(rule,t):
    # Test a natural bounded extension via a chord, which attenuates the signal.
    k=int(np.floor(t*3/pi))
    u=t-k*pi/3
    v=np.array([*rule,*(-rule)])
    return (sin(pi/3-u)*v[k%6]+sin(u)*v[(k+1)%6])/(sin(pi/3-u)+sin(u))


def offgrid(rules):
    rows=[]
    state=out(maps()["pair"],0.)
    rng=np.random.default_rng(4906)
    for a in [np.zeros(3),np.arange(3)*pi/3,np.full(3,pi/6),*rng.uniform(0,2*pi,(20,3))]:
        local=np.zeros(8)
        for k,p in rules:
            for j in permutations(range(3)):
                u=[interpolate(k[j[i]],a[i]) for i in range(3)]
                local+=float(p)*np.prod(1+S*u,axis=1)/48
        actual=quantum(state,a)
        assert max(abs(actual-raw(0.,a)))<1.e-8
        assert abs(sum(local)-1)<1.e-9 and min(local)>-1.e-10
        assert abs(actual@S[:,0]-.625*cos(a[0]))<1.e-9
        rows.append(dict(a=a[0],b=a[1],c=a[2],error=max(abs(actual-local)),
                         loss_error=.9**3*max(abs(actual-local))))
    assert rows[2]["error"]>.01
    save("localdial-extra",rows)


def kernel(a,b):
    u=pi/3+a;v=-pi/3+b
    return (6-2*cos(u)-2*cos(v)-cos(u)*cos(v)+5*sin(u)*sin(v))/128


def curve():
    rows=[]
    for h in np.geomspace(.0001,.5,101):
        for background in [0,1.e-6,.0001,.01]:
            def k(a,b):return (1-background)*kernel(a,b)+background/8
            mixed=sum(s*t*k(s*h,t*h) for s,t in product([1,-1],repeat=2))/(4*h*h)
            slope=(k(h,h)-k(-h,h))/(2*h)
            rows.append(dict(step=h,white=background,p=k(0,h),slope=slope,mixed=mixed,
                             ratio=abs(slope/k(0,h)),scaled=h*abs(slope/k(0,h))))
            if h<.001:assert abs(mixed-(1-background)/64)<1.e-8
    save("localdial-zero",rows)


if __name__=="__main__":
    offgrid(exact())
    curve()
    geometry()
