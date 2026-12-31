"""29Q. Interference, agreement and the limits of pairwise calibration."""
from itertools import combinations,product
from math import sqrt,log
import numpy as np
from scipy.optimize import brentq,linprog
from common import save
from null_cost import gate
from witness import frontier

TOL=1.e-10
SEED=2912171


def envelope(k,M,C):
    """Maximum sign advantage from allowed squared vote levels."""
    x=np.arange(k%2,k+1,2,dtype=float)/k
    sq=x*x
    assert sq[0]<=M<=1 and 0<=C<=1 and k>=2
    j=max(1,int(np.searchsorted(sq,M)))
    u=(M-sq[j-1])/(sq[j]-sq[j-1])
    w=np.array([1-u,u])
    a=x[j-1:j+1]
    mass=w[a==0].sum()
    if C<=mass:
        tilt=np.sign(a)
    elif C==1:
        tilt=np.zeros(2)
    else:
        def fun(lam):
            return w@(lam/np.hypot(a,lam))-C if lam else mass-C
        lam=brentq(fun,0,2/sqrt(1-C),xtol=1.e-15)
        tilt=a/np.hypot(a,lam)
    d=w@(tilt*a)
    # Realize by symmetric distributions of counts, with no fractional vote.
    table=np.zeros((2,k+1))
    for z,t,b in zip(a,tilt,w):
        i=round(k*(1+z)/2)
        table[0,i]+=b*(1+t)/2
        table[0,k-i]+=b*(1-t)/2
    table[1]=table[0,::-1]
    signs=np.linspace(-1,1,k+1)
    assert abs(table.sum()-2)<TOL and abs(table[0]@signs-d)<TOL
    assert abs(table[0]@(signs**2)-M)<TOL
    assert np.sqrt(table.prod(axis=0)).sum()>=C-TOL
    return d


def outer(k,M,C):
    """Independent count optimization, allowing asymmetry in both input rows.
    Separate violated conic constraints using tangent planes of the unit disk.
    """
    x=np.linspace(-1,1,k+1)
    l=len(x)
    cost=np.r_[-x/2,x/2,np.zeros(l)]
    eq=np.zeros((3,3*l))
    eq[0,:l]=1
    eq[1,l:2*l]=1
    eq[2,:2*l]=np.tile(x*x,2)/2
    constraints=[np.r_[np.zeros(2*l),-np.ones(l)]]
    rhs=[-C]
    def cut(i,c,s):
        row=np.zeros(3*l)
        row[i],row[i+l],row[i+2*l]=c-1,-c-1,2*s
        constraints.append(row)
        rhs.append(0.)
    for i in range(l):
        cut(i,0.,1.)
    for step in range(100):
        r=linprog(cost,A_ub=constraints,b_ub=rhs,A_eq=eq,b_eq=[1,1,M],
                  method="highs",options=dict(primal_feasibility_tolerance=1.e-10,
                                               dual_feasibility_tolerance=1.e-10))
        assert r.success,r.message
        p,q,t=r.x.reshape(3,l)
        norm=np.hypot(p-q,2*t)
        bad=np.where(norm>p+q+2.e-10)[0]
        if not len(bad):
            return -r.fun,step
        for i in bad:
            cut(i,(p[i]-q[i])/norm[i],2*t[i]/norm[i])
    raise ValueError("cuts did not converge")


def curves():
    rows=[]
    for k in (2,3,4,5,8,9,16,31,64):
        for M in sorted({(k%2/k)**2,1/k,.37,.5625,1.}):
            for C in (0.,.25,.6,.95,1.):
                d=envelope(k,M,C)
                assert d<=sqrt(M*(1-C*C))+TOL
                A=(1+(k*M-1)/(k-1))/2
                rows.append(dict(k=k,moment=M,agreement=A,contrast=C,success=(1+d)/2,
                                 continuous=(1+sqrt(M*(1-C*C)))/2))
    save("votes-data",rows)
    checks=[]
    for k in (2,3,5,8,9,16,31,64):
        for M,C in ((.37,.6),(.5625,.25),(1/k,.95)):
            d=envelope(k,M,C)
            dual,steps=outer(k,M,C)
            assert abs(dual-d)<1.e-7,(k,M,C,d,dual)
            other=""
            if k==2:
                other=frontier(2,1-M,(1-C)/2)[0]
                assert abs(other-(1+d)/2)<1.e-7
            checks.append(dict(k=k,M=M,C=C,sign_advantage=d,outer=dual,steps=steps,
                               difference=dual-d,success=(1+d)/2,two_reader=other))
    save("votes-checks",checks)


def pair_cap(k,z):
    return sqrt((1-z*z)/(1+(k-1)*z*z))


def lattice(k,s):
    d=sqrt((s*s-k)/(k*(k-1)))
    q=(1+k*d/s)/2
    c=2*sqrt(max(0.,q*(1-q)))
    assert abs(d-pair_cap(k,c))<TOL
    return d,q,c


def binary(k):
    signs=np.array(list(product((-1,1),repeat=k)))
    x=signs.sum(axis=1)
    rows=[]
    for s in range(k%2,k+1,2):
        if s*s<k or s==k:
            continue
        d,q,c=lattice(k,s)
        mask=(x==s)
        v=(q*mask+(1-q)*(x==-s))/sum(mask)
        h=((1+d*signs)/2).prod(axis=1)
        copy=((1+d)*(x==k)+(1-d)*(x==-k))/2
        for name,y in (("split",v),("product",h),("copy",copy)):
            J=np.stack((y,y[::-1]))
            assert max(abs(J.sum(axis=1)-1))<TOL
            pair_error=0.
            agreements=[]
            for i,j in combinations(range(k),2):
                agreements.append(np.mean(J@(signs[:,i]==signs[:,j])))
                for a,b in product((-1,1),repeat=2):
                    prob=J@((signs[:,i]==a)&(signs[:,j]==b))
                    goal=np.array([(1+a*d)*(1+b*d),(1-a*d)*(1-b*d)])/4
                    pair_error=max(pair_error,max(abs(prob-goal)))
            if name!="copy":
                assert pair_error<TOL
            # Named input + or -, and orthogonal retained signal modes.
            V=np.zeros((2,2,len(y)))
            V[0,0],V[1,1]=np.sqrt(J)
            bright=[]
            erased=[]
            for phase in (1.,-1.,1j,-1j):
                psi=np.array([1.,phase])/sqrt(2)
                out=np.einsum("i,imr->mr",psi,V)
                bright.append(np.linalg.norm(psi.conj()@out)**2)
                erased.append(np.sum(abs(psi[:,None].conj()*out)**2))
            C=2*np.mean(bright)-1
            assert abs(C-dict(split=c,product=(1-d*d)**(k/2),copy=sqrt(1-d*d))[name])<TOL
            assert abs(np.mean(erased)-.5)<TOL
            A=np.mean(agreements)
            mixed=J.mean(axis=0)
            cov=mixed@(signs[:,0]*signs[:,1])-(mixed@signs[:,0])*(mixed@signs[:,1])
            assert abs(cov-(2*A-1))<TOL
            assert d<=envelope(k,(1+(k-1)*(2*A-1))/k,C)+TOL
            rows.append(dict(k=k,s=s,model=name,success=(1+d)/2,agreement=A,
                             pair_product_error=pair_error,pooled_covariance=cov,contrast=C,bright=np.mean(bright),
                             dephased=np.mean(erased),vote_probability=q if name=="split" else ""))
    return rows

def approach():
    rows=[]
    # s in this loop counts excess votes, as distinct from the number of graph edges.
    for c in (.125,1/3,.65,.875,15/16,1.):
        limit=sqrt(1-c*c)/c
        for k in (8,9,16,31,64,256,1024,4096,65536,1048576):
            s=int(k/sqrt(1+(k-1)*c*c))
            s-=(s-k)%2
            if s*s>=k:
                d,q,actual=lattice(k,s)
                assert actual>=c-TOL
            else:
                d,actual=0.,1.
            assert d<=pair_cap(k,c)+TOL
            upper=pair_cap(k,c)
            # Optional tighter attainable point. Symmetry fixes both conditional second moments.
            def gap(u):
                return envelope(k,(1+(k-1)*u*u)/k,c)-u
            two=upper if gap(upper)>=-1.e-14 else brentq(gap,0.,upper,xtol=1.e-15)
            assert gap(two)>=-TOL
            rows.append(dict(k=k,need=c,two_levels=two,imbalance=s if s*s>=k else "",
                             contrast=actual,advantage=d,upper=upper,scaled=d*sqrt(k),
                             limit=limit,product_limit=sqrt(-2*log(c))))
    save("votes-asymptotic",rows)
    # Eight times, two disjoint edges. At z>=7/8 both limiting functions are concave.
    out=[]
    for r in rows:
        if r["need"]!=15/16:
            continue
        k=r["k"]
        t=sqrt(8/(k+8))  # pair_cap(k,t)=1/3
        lower=.75+.25*max(r["advantage"],r["two_levels"])
        a=.9375-3*t
        upper=.75+.25*pair_cap(k,a) if .875-6*t>=.83 else ""
        if upper!="":
            assert lower<=upper+TOL
        out.append(dict(k=k,edges=2,contrast=15/64,achieved=lower,
                        pairwise_upper=upper,scaled=(lower-.75)*sqrt(k),
                        pairwise_limit=.25*r["limit"],product_limit=.25*r["product_limit"]))
    save("votes-clock",out)


def examples():
    rows=[]
    rng=np.random.default_rng(SEED)
    for k in (3,4,6,8,9):
        signs=np.array(list(product((-1,1),repeat=k)))
        x=signs.mean(axis=1)
        for run in range(64):
            J=rng.exponential(size=(2,len(signs)))
            J*=np.exp(rng.uniform(-2,4)*(np.array([1,-1])[:,None]*x))
            J/=J.sum(axis=1)[:,None]
            q=np.mean(J,axis=0)
            z=np.sqrt(J.prod(axis=0)).sum()
            d=(J[0]-J[1])@x/2
            M=q@(x*x)
            cap=envelope(k,M,z)
            assert abs(d)<=cap+TOL
            # Select the signs of the optimal binary tests with data from the given table.
            v=J@signs
            tests=signs@np.sign(v[0]-v[1])
            means=J@tests
            var=J@(tests*tests)-means**2
            tv=np.mean(abs(v[0]-v[1]))/2
            budget=sqrt(np.mean(var))/k*sqrt(1-z*z)/z
            assert tv<=budget+TOL
            rows.append(dict(k=k,run=run,contrast=z,M=M,advantage=d,cap=cap,
                             mean_tv=tv,variance_bound=budget))
    save("votes-stress",rows)


def instrument():
    d=.64
    tests=[gate("named",(1+d)/2+.002,(1+sqrt(.5))/2-.002,.01,.975,.002),
           gate("probe",(1+(1-d*d)**4)/2+.002,2/3-.002,.01,.975,.002)]
    save("votes-cost",tests)
    rng=np.random.default_rng(SEED+1)
    rows=[]
    for label,v,c in (("split",sqrt(.5),1/3),("product",sqrt(.5),1/16),
                      ("copy",sqrt(.5),sqrt(.5)),("dephased",sqrt(.5),0.),
                      ("cut_product",d,(1-d*d)**4)):
        p=(1+v)/2
        q=(1+c)/2
        N=50000
        pass1,pass2=[rng.binomial(u["launches"],r,size=N)>=u["cutoff"]
                      for u,r in zip(tests,[p,q])]
        rows.append(dict(model=label,batches=N,success=p,bright=q,
                         named_pass=np.mean(pass1),probe_pass=np.mean(pass2),
                         reject=np.mean(pass1&pass2)))
    save("votes-trials",rows)


if __name__=="__main__":
    curves()
    save("votes-pairs",[v for k in (3,4,5,6,7,8,9,10) for v in binary(k)])
    examples()
    approach()
    instrument()
