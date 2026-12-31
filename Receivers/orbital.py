"""Compare choices of electron orbital by direct hopping and constrained optimization."""
from collections import Counter
from itertools import permutations
from math import exp, factorial, prod, sqrt
import numpy as np
from scipy.optimize import minimize
from common import save
from ripples import basis


def cycle_type(perm):
    seen=set()
    cycles=[]
    for j in range(len(perm)):
        if j in seen:
            continue
        i,count=j,0
        while i not in seen:
            seen.add(i)
            count+=1
            i=perm[i]
        cycles.append(count)
    return tuple(sorted(cycles))


def mapping(limit=10):
    levels=basis(limit)
    weights,counts,rows=[],[],[]
    for n,states in enumerate(levels):
        orbital=tuple(range(-limit,0))+(n,)
        perms=Counter(map(cycle_type,permutations(range(n)))) if n<=8 else None
        numbers=Counter()
        for part,vec in states.items():
            a=vec.get(orbital,0.)
            expected=1/prod(k**v*factorial(v) for k,v in Counter(part).items())
            assert abs(a-sqrt(expected))<1e-12
            freq=perms[part]/factorial(n) if perms is not None else ""
            if freq!="":
                assert abs(a*a-freq)<1e-12
            numbers[len(part)]+=a*a
            rows.append(dict(n=n,partition="+".join(map(str,part)) or "empty",hops=a*a,
                             permutations=freq,prediction=expected))
        assert abs(sum(numbers.values())-1)<1e-12
        if n>0:
            boson=states[(n,)]
            weights.append(boson[orbital])
            vacancy=sum(abs(c)**2 for h,c in boson.items() if h!=orbital)
            assert abs(vacancy-1+1/n)<1e-12
        else:
            vacancy=""
        counts.append(dict(n=n,vacuum=numbers[0],one=numbers[1],many=1-numbers[0]-numbers[1],
                      mean=sum(k*p for k,p in numbers.items()),vacancy_if_one_prepared=vacancy))
    save("orbital-grades",counts)
    save("orbital-cycles",rows)
    return np.diag(weights)


def optimize(a,f,exact,rng):
    n=len(f)
    # Fix overall phase by maximizing the real overlap. Exact also kills orthogonal leakage.
    def complexv(x):
        return x[:n]+1j*x[n:]
    def amplitude(x):
        return np.vdot(f,a @ complexv(x))
    cons=[dict(type="ineq",fun=lambda x: 1-x@x,jac=lambda x:-2*x)]
    if exact:
        orth=np.linalg.qr(f[:,None],mode="complete")[0][:,1:].conj().T
        def outside(x):
            v=orth @ (a @ complexv(x))
            return np.r_[v.real,v.imag]
        jac=np.array([outside(h) for h in np.eye(2*n)]).T
        cons.append(dict(type="eq",fun=outside,jac=lambda x:jac))
    x0=rng.normal(size=2*n)
    grad=np.array([-amplitude(h).real for h in np.eye(2*n)])
    res=minimize(lambda x:-amplitude(x).real, 0.1*x0/np.linalg.norm(x0),jac=lambda x:grad,method="SLSQP",
                 constraints=cons,options={"ftol":1e-12,"maxiter":500})
    assert res.success, res.message
    return abs(amplitude(res.x))**2


def main():
    rng=np.random.default_rng(3217000)
    matrix=mapping()
    packets=[]
    for tag,coeff in (("two",[1,1]),("four",[1]*4),("eight",[1]*8),
                      ("complex",[1,2j,0,1-2j,-2])):
        n=len(coeff)
        f=np.array(coeff)/np.linalg.norm(coeff)
        a=matrix[:n,:n]
        k=np.arange(1,n+1)
        for name,x in (("exact",np.sqrt(k)*f),("overlap",f/np.sqrt(k)),("copy",f)):
            x=x/np.linalg.norm(x)
            y=a@x
            prob=np.linalg.norm(y)**2
            target=abs(np.vdot(f,y))**2
            benchmark=1/(k@abs(f)**2) if name=="exact" else (1/k)@abs(f)**2
            independent=optimize(a,f,name=="exact",rng) if name!="copy" else ""
            if name!="copy":
                assert abs(independent-benchmark)<1e-8 and abs(target-benchmark)<1e-12
            packets.append(dict(target=tag,design=name,P_one=prob,P_target=target,conditional=target/prob,
                                optimized=independent,mean_input_energy=.5+k@abs(x)**2))
    save("orbital-target",packets)
    save("orbital-data",[dict(modes=n,exact=2/(n+1),overlap=np.mean(1/np.arange(1,n+1)),
                       copy=np.mean(1/np.sqrt(np.arange(1,n+1)))**2,
                       exact_energy=.5+(2*n+1)/3) for n in range(1,65)])
    t=256
    d=.001
    eta=.8
    two=rng.random(t)<.5
    fundamental=rng.binomial(two.astype(int)*2,eta)+rng.poisson(d,t)
    # Exact probabilities of at least two in a mixture of zero and two inputs.
    quiet2=exp(-d)*((1+d)*(1-eta)**2+2*eta*(1-eta))
    p=1-.5*(quiet2+exp(-d)*(1+d))
    null=1-exp(-d)*(1+(1-eta)*d)
    save("orbital-test",[dict(n=t,true_rate=p,events=int(sum(fundamental>=2)),null_max=null,
             reject_above=.15,false_alarm=exp(-2*t*(.15-.02-null)**2),
             miss=exp(-2*t*(p-.02-.15)**2))])


if __name__=="__main__":
    main()
