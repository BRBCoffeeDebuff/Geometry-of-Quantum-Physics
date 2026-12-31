"""32E. Three basis calorimetry with a common pulsed field and free redistribution."""
from itertools import product
from functools import lru_cache
from math import comb, sqrt
import numpy as np
from scipy.optimize import minimize,linprog
from scipy.stats import binom
from common import save

SIGMA=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])
AXES=np.eye(3)
S=np.array([.99,np.sqrt(1-.99**2),0.])
PN=np.array([.1171,.8748,.0081])
C=(1+1/np.sqrt(3))/2


def f(k):
    return (k-np.sqrt(k))/6


def interpolate(x):
    j=min(2,int(max(0,x)))
    return f(j)+(x-j)*(f(j+1)-f(j))


def beam(r):
    return np.tensordot(r,SIGMA,axes=1)


def state(r):
    return np.linalg.eigh(beam(r))[1][:,1]


def operators(axes):
    return [np.linalg.eigh(beam(r))[1][:,::-1].conj().T for r in axes]


def matrix_law(n,s,axes):
    # Physical n-fold tensor and passive path rotation, with all number outcomes retained.
    psi=np.array([1.])
    for _ in range(n):
        psi=np.kron(psi,state(s))
    out=[]
    for axis,U in zip(axes,operators(axes)):
        R=np.array([[1.]])
        for _ in range(n):
            R=np.kron(R,U)
        v=R@psi
        p=np.zeros(n+1)
        for j,z in enumerate(v):
            p[n-j.bit_count()]+=abs(z)**2
        t=(1+s@axis)/2
        assert np.max(np.abs(p-[comb(n,k)*t**k*(1-t)**(n-k) for k in range(n+1)]))<1e-9
        out.append(p)
    return np.array(out)


@lru_cache(None)
def continuous_cost(target):
    # L1 projection onto the real ball via an epigraph; no transfer formula used.
    d=np.array(target)
    ident=np.eye(3)
    A=np.block([[ident,ident],[-ident,ident]])
    b=np.r_[d,-d]
    sol=minimize(lambda v:sum(v[3:]),np.r_[.25*d,np.ones(3)],
                 jac=lambda v:np.r_[np.zeros(3),np.ones(3)],
                 constraints=[dict(type="ineq",fun=lambda v:A@v-b,jac=lambda v:A),
                              dict(type="ineq",fun=lambda v:1-v[:3]@v[:3],
                                   jac=lambda v:np.r_[-2*v[:3],np.zeros(3)])],
                 method="SLSQP",options={"ftol":1e-12,"maxiter":1500})
    assert sol.success and abs(np.linalg.norm(sol.x[:3],ord=2))<1+1e-8, (d,sol.message,sol.x,sol.fun)
    assert abs(sol.fun-sum(abs(sol.x[:3]-d)))<1e-7
    return max(0.,sol.fun/6)


def independent(law):
    n=law.shape[1]-1
    vectors=np.array(list(product(range(n+1),repeat=3)))
    cost=[n*continuous_cost(tuple(2*x/n-1)) for x in vectors]
    A=np.array([vectors[:,i]==j for i in range(3) for j in range(n+1)],float)
    sol=linprog(cost,A_eq=A,b_eq=law.ravel(),method="highs")
    assert sol.success
    return sol.fun


def latent(law):
    # Stratified selection of the one-sided axes, then the conditional signs.
    n=law.shape[1]-1
    q=law[:,0]+law[:,n]
    Q=np.r_[0,np.cumsum(q)]
    cuts=np.unique(np.r_[0,1,Q%1])
    accum=np.zeros_like(law)
    expense=0.
    for lo,hi in zip(cuts,cuts[1:]):
        if hi-lo<1e-12:
            continue
        marks=(lo+hi)/2+np.arange(3)
        active=np.array([np.any((Q[i]<=marks)&(marks<Q[i+1])) for i in range(3)])
        for signs in product((-1.,1.),repeat=3):
            signs=np.array(signs)
            if np.any((~active)&(signs<0)):
                continue
            idx=np.where(active,(signs>0)*n,n//2)
            prob=(hi-lo)*np.prod(law[np.where(active)[0],idx[active]]/q[active])
            r=active*signs/np.sqrt(max(1,active.sum()))
            if active.sum():
                initial=np.array([abs((U@state(r))[0])**2 for U in operators(AXES)])*n
            else:
                initial=np.full(3,n/2)
            expense+=prob*np.mean(abs(initial-idx))
            accum[np.arange(3),idx]+=prob
    assert np.max(abs(law-accum))<1e-9
    return expense


def laws():
    rng=np.random.default_rng(3205000)
    data,checks=[],[]
    for name,r,axes in (("reference",S,AXES),("pole",np.array([0.,0.,1.]),AXES),
                         ("diagonal",np.ones(3)/np.sqrt(3),AXES),
                         ("rotated",S,np.linalg.qr(rng.normal(size=(3,3)))[0])):
        for n in (1,2):
            law=matrix_law(n,r,axes)
            for i,row in enumerate(law):
                for j,w in enumerate(row):
                    data.append(dict(state=name,n=n,basis=i,first=j,second=n-j,
                                     conditional=w,unconditional=w*PN[n]))
            check(name,law,checks)
    for i in range(35):
        n=1+i%2
        law=rng.dirichlet(np.ones(n+1),3)
        check("arbitrary_"+str(i),law,checks)
    for q in (0,.1,.25,.5,.62,.7,.91,1.):
        check("symmetric_"+str(q),np.tile([q/2,1-q,q/2],(3,1)),checks)
    save("axes-data",data)
    save("axes-lp",checks)
    rows=[]
    for h in (1,2,6,3):
        for i in range(48):
            field=rng.normal(size=(2,h))+1j*rng.normal(size=(2,h))
            field*=rng.lognormal()/np.linalg.norm(field)
            T=np.linalg.norm(field)**2
            r=np.array([np.vdot(field,z@field).real/T for z in SIGMA])
            assert np.linalg.norm(r)<=1+1e-9
            p=np.array([np.linalg.norm((R@field)[0])**2/T for R in operators(AXES)])
            assert np.max(abs(2*p-1-r))<1e-9
            mx=np.maximum(p,1-p).mean()
            assert mx<=C+1e-9
            rows.append(dict(modes=h,draw=i,total=T,length=np.linalg.norm(r),larger=mx,limit=C))
    save("axes-fields",rows)
    points=[]
    for q in np.linspace(0,1,301):
        points.append(dict(q=q,sharp=2*interpolate(3*q),coarse=max(0.,q-1/np.sqrt(3))))
    save("axes-curve",points)
    sums=[]
    for eta in (0,.25,.5,.75,.9,.99,1.):
        p1=.97*eta+.02*eta*(1-eta)
        p2=.01*eta**2
        sums.append(dict(survival=eta,empty=1-p1-p2,one=p1,pairs=p2,mean=p1+2*p2,
                         sharp=p1*f(3)+2*p2*f(2),aggregate=(p1+2*p2)*(.5-C)+p1*.5+p2*2/3,
                         clipped=p1*(1-C)+p2*(5/6-C)))
    save("axes-model",sums)
    rows=[]
    for k in (1,2,3):
        draw=np.ones(k)/np.sqrt(k)
        for j in range(4):
            A=rng.normal(size=(32,3))
            A/=np.linalg.norm(A,axis=1)[:,None]
            costs=.5*(1-np.abs(A[:,:k]).mean(axis=1))
            limit=(1-1/np.sqrt(k))/2
            assert min(costs)>=limit-1e-9
            rows.append(dict(experiment="orthogonal",axes=k,mesh=j,value=.5*(1-draw.mean()),
                             limit=limit,min_observed=costs.min()))
    direction=np.array([.4,.8,1.])
    direction/=np.linalg.norm(direction)
    for size in (12,48,192,768):
        z=((np.arange(size)+.5)*2/size-1)[:,None]
        phi=np.pi*(np.arange(2*size)+.5)/size
        inner=direction[2]*z+np.sqrt(1-z**2)*(direction[0]*np.cos(phi)+direction[1]*np.sin(phi))
        val=.5*(1-np.abs(inner).mean())
        rows.append(dict(experiment="uniform",axes=2*size*size,mesh=size,value=val,
                         limit=.25,min_observed=""))
    assert abs(val-.25)<1e-6
    save("axes-mesh",rows)


def check(name,law,rows):
    n=law.shape[1]-1
    s=law[:,0].sum()+law[:,-1].sum()
    sharp=n*interpolate(s)
    cost=independent(law)
    built=latent(law)
    assert max(abs(cost-sharp),abs(sharp-built))<1e-7
    rows.append(dict(case=name,n=n,sum_active=s,sharp=sharp,lp=cost,
                     constructed=built,mean_only=n*max(0.,s/6-1/(2*sqrt(3)))))


def scoring(a,b):
    total=a+b
    return (np.maximum(a,b)-C*total)/np.maximum(1.,total)


def trials():
    N=8192
    rng=np.random.default_rng(3205001)
    cases,raw,counts=[],[],[]
    for name in ("quantum","diagonal_wave","assisted","discard","informed"):
        axis=rng.integers(0,3,N)
        n=rng.binomial(rng.choice([0,1,2],size=N,p=[.02,.97,.01]),.90)
        prob=(1+S[axis])/2
        if name=="quantum":
            a=rng.binomial(n,prob)
            b=n-a
        elif name=="assisted":
            # Generate a single setting-independent vector for each launch.
            missing=rng.choice(3,N,p=(1-S**2)/2)
            p=(1+S)/2
            signs=np.where(rng.random((N,3))<p,1.,-1.)
            double=n==2
            positive=p**2/(p**2+(1-p)**2)
            signs[double]=np.where(rng.random((sum(double),3))<positive,1.,-1.)
            signs[double,missing[double]]=0.
            r=signs/np.maximum(1.,np.linalg.norm(signs,axis=1))[:,None]
            z=signs[np.arange(N),axis]
            initial=n*(1+r[np.arange(N),axis])/2
            a=n*(1+z)/2
            b=n-a
            assert np.max(abs(abs(a-initial)-np.where(z==0,0.,
                    n*(1-1/np.sqrt(np.where(double,2,3)))/2)))<1e-9
        elif name=="diagonal_wave":
            a,b=C*n,(1-C)*n
        elif name=="discard":
            # Launch extra energy, throw away the weaker share after the switch.
            a,b=n,np.zeros(N)
        else:
            # The source knows the setting. Send an eigenmode directly.
            a,b=n,np.zeros(N)
        ideal=scoring(a,b)
        x,y=np.maximum(0.,np.stack([a,b])+rng.uniform(-.005,.005,size=(2,N)))
        observed=scoring(x,y)
        assert np.max(abs(ideal-observed))<=.01000001
        target=PN[1]*(1-C)+PN[2]*(5/6-C) if name in ("quantum","assisted") else (
               0 if name=="diagonal_wave" else (1-PN[0])*(1-C))
        tol=.5*np.sqrt(np.log(2*5/.01)/(2*N))
        assert abs(ideal.mean()-target)<=tol
        cases.append(dict(case=name,n=N,ideal=target,actual=ideal.mean(),observed=observed.mean(),
                          allowance=tol,decision=int(observed.mean()>.14) if name=="quantum" else "",
                          discarded=n.mean()*(1/C-1) if name=="discard" else 0))
        if name in ("assisted","quantum"):
            for j in range(3):
                m=axis==j
                for k in range(3):
                    p=matrix_law(k,S,AXES)[j] if k else [1.]
                    for l,v in enumerate(p):
                        f=PN[k]*v
                        idx=m&(n==k)&(a==l)
                        low,high=binom.interval(1-.01/36,m.sum(),f)
                        assert low<=idx.sum()<=high
                        counts.append(dict(case=name,basis=j,n=k,left=l,right=k-l,
                                           size=m.sum(),p=f,count=idx.sum(),low=int(low),high=int(high)))
        for j in range(N):
            raw.append(dict(case=name,trial=j,axis=int(axis[j]),true_a=a[j],true_b=b[j],
                            meter_a=x[j],meter_b=y[j],score=observed[j]))
    save("axes-trials",raw)
    save("axes-cells",counts)
    save("axes-test",cases)
    mu=cases[0]["ideal"]
    size=np.exp(-8*N*(.14-.08-.01-.02)**2)
    miss=np.exp(-8*N*(mu-.02-.14)**2)
    assert size<.01 and miss<.05
    save("axes-design",[dict(n=N,size=size,miss=miss,
        lower99=cases[0]["observed"]-.03-.5*np.sqrt(np.log(100)/(2*N)))])


if __name__=="__main__":
    laws()
    trials()
