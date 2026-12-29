"""39K. An early integral score with a mean energy premise."""
from math import ceil, exp, log, sqrt
from itertools import product
import numpy as np
from scipy.optimize import linprog
from common import save

b=np.ones(2)/sqrt(2)
p=0.75


def cost(v,s):
    return float(v@v/s+np.sum((v-np.round(v))**2)/(1-s))


def physical(v,s,n):
    return np.array([v/s,(n-v)/(1-s)])


def energy(x,s):
    return s*x[0]@x[0]+(1-s)*x[1]@x[1]


def allocate(s,N,exact):
    # On each destination evaluate both constant intervals; enumerate n.
    a=np.linspace(-1.,1.,N+1)
    v=np.array(list(product(a,repeat=2)))
    if exact:
        v=np.vstack([v,s*b,np.zeros(2)])
    early=np.sum((v/s)**2,axis=1)*s
    full=[]
    for n in product(range(-1,2),repeat=2):
        full.append(early+np.sum(((n-v)/(1-s))**2,axis=1)*(1-s))
    e=np.min(full,axis=0)
    val=np.minimum(1,(np.sum(v*v,axis=1)/s+
                       np.sum((np.mod(v+.5,1)-.5)**2,axis=1)/(1-s))/cost(s*b,s))
    result=linprog(-val,A_ub=e[None,:],b_ub=[1.],A_eq=np.ones((1,len(e))),b_eq=[1.],
                   bounds=(0,None),method="highs")
    assert result.success and result.x@e<1.+1e-9
    return -result.fun


def record(name,prob,x,s):
    v=x[0]*s
    n=v+x[1]*(1-s)
    C=cost(s*b,s)
    return dict(case=name,weight=prob,x1=x[0,0],x2=x[0,1],late1=x[1,0],late2=x[1,1],
                turn1=n[0],turn2=n[1],energy=energy(x,s),proj=v@b,
                floor=cost(v,s),score=min(1.,cost(v,s)/C))


def main():
    data,grid,controls,perturb,profile=[],[],[],[],[]
    for s in [.5,2/3,p,.9]:
        target=cost(s*b,s)
        upper=min(1.,1/target)
        endpoint=np.rint(s*b)
        out=physical(s*b,s,endpoint)
        assert abs(energy(out,s)-target)<1e-12
        data.append(dict(s=s,reverse=-s/(1-s),target=target,turn=endpoint[0],
                         ceiling=upper,gap=1-upper))
        for N in [8,16,32,64]:
            for exact in [False,True]:
                lp=allocate(s,N,exact)
                assert lp<=upper+1e-8 and (not exact or abs(lp-upper)<1e-8)
                grid.append(dict(s=s,N=N,insert=int(exact),lp=lp,upper=upper,miss=upper-lp))
    save("finish-data",data)
    save("finish-grid",grid)
    s=p
    C=cost(s*b,s)
    r=1/C
    controls.append(record("copy",r,physical(s*b,s,np.ones(2)),s))
    controls.append(record("quiet",1-r,np.zeros((2,2)),s))
    controls.append(record("return",1.,physical(s*b,s,np.zeros(2)),s))
    # Sharp mean projection model with fluctuating energy; even perfect
    # early integrals on some runs need only be paid for on those runs.
    q=(1-s)/(2*s)
    for weight,end,name in [(q,np.zeros(2),"projection_zero"),(1-q,np.array([1.,0.]),"projection_one")]:
        v=s*end+.5*(1-s)
        controls.append(record(name,weight,physical(v,s,end),s))
    for pair in [controls[:2],controls[3:5]]:
        assert abs(sum(z["weight"]*z["energy"] for z in pair)-1)<1e-12
    assert abs(sum(z["weight"]*z["proj"] for z in controls[3:5])-(1+s)/(2*sqrt(2)))<1e-12
    controls.append(record("reset_after_deadline",1.,np.array([b,b]),s))
    # A later pulse of opposite area spread over h periods outside the gate.
    save("finish-controls",controls)
    for j in [0,1]:
        for delta in [-.03,-.01,-.005,0,.005,.01,.03]:
            v=s*b+(delta*b if j==0 else np.array([delta,0.]))
            z=cost(v,s)/C
            perturb.append(dict(case="along" if j==0 else "one_arm",error=delta,
                                x=v[0],y=v[1],actual_s=s,score=min(1.,z)))
    for delta in [-.02,-.01,-.005,0,.005,.01,.02]:
        v=(s+delta)*b if delta<0 else (s-3*delta)*b
        perturb.append(dict(case="gate",error=delta,x=v[0],y=v[1],actual_s=s+delta,
                            score=min(1.,cost(v,s)/C)))
    save("finish-error",perturb)
    for a in np.linspace(0,1.25,501):
        v=a*b
        profile.append(dict(projection=a,cost=cost(v,s),score=min(1.,cost(v,s)/C)))
    save("finish-profile",profile)
    d=(1-r)/2-.02
    N=ceil(log(200)/(2*d*d))
    save("finish-test",[dict(budget=1,ceiling=r,cut=(1+r)/2,bias=.02,margin=d,N=N,
                             risk=2*exp(-2*N*d*d),lipschitz=2/sqrt(s*C)+sqrt(2)/(C*(1-s)))])


if __name__=="__main__":
    main()
