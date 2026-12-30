"""47E. Cost of writing local Gaussian records at a visibility constraint."""
from math import pi,sqrt,log,exp,atanh,tanh
import numpy as np
from scipy.linalg import expm,svdvals
from scipy.optimize import linprog
from scipy.stats import binom
from common import save


def unit(y):
    return sqrt(y)*atanh(1/sqrt(y))/2


def allocations():
    rows=[]
    # Variables are difference displacement powers, not overlaps.
    for req,limit in [([1.,1.],4.),([.7,1.2,2.1],5.2),([.2,2.3],10.5)]:
        r=sum(req)
        exact=r*unit(limit/r)
        for n in (15,61,181,721):
            a=np.linspace(.06,3.,n)
            num=len(req)
            # maximize local distinction subject to stated cost through direct LP.
            A=np.vstack((-np.kron(np.eye(num),np.tanh(a)),np.tile(1/np.tanh(a),num)))
            b=np.r_[-np.array(req),limit]
            result=linprog(np.tile(a/2,num),A_ub=A,b_ub=b,bounds=(0,None),
                           method="highs",options=dict(primal_feasibility_tolerance=1.e-9,
                                                       dual_feasibility_tolerance=1.e-9))
            assert result.success and result.fun>=exact-1.e-8
            g=result.x.reshape(num,n)
            loc=g@np.tanh(a)
            D=sum(g@(1/np.tanh(a)))
            assert min(loc-req)>-1.e-8 and D<=limit+1.e-8
            rows.append(dict(requirements="/".join(map(str,req)),limit=limit,n=n,
                             exact=exact,linear=result.fun,excess=result.fun-exact,
                             active=int((g.sum(0)>1.e-8).sum()),
                             frequency=atanh(sqrt(r/limit))))
    save("copyheat-data",rows)


def thermal(n,mean):
    if mean==0.:
        return np.eye(n)[0]
    s=(mean/(mean+1))**np.arange(n)
    return s/s.sum()


def trace(n,mean,alpha):
    A=np.diag(np.sqrt(np.arange(1,n,dtype=float)),1)
    U=expm(alpha*(A.T-A))
    p=thermal(n,mean)
    return p@np.diag(U),svdvals(np.sqrt(p[:,None]*p[None,:])*U).sum()


def correlated():
    # Plus and minus collective modes of a passive 50/50 mixer.
    # Local quadrature covariance is read from that mixer independently.
    M=np.array([[1.,1.],[1.,-1.]])/sqrt(2)
    alpha=np.ones(2)*sqrt(2)
    rows=[]
    for name,occ in [('ordinary',[.5,.5]),('shared',[0.,1.])]:
        V=M@np.diag(np.array(occ)+.5)@M.T
        assert np.max(abs(np.diag(V)-1))<1.e-12
        for sign in (1.,-1.):
            disp=M.T@(alpha*[1.,sign])
            ideal=exp(-sum((np.array(occ)+.5)*disp**2))
            for n in (8,16,32,64):
                actual=np.prod([trace(n,x,b)[0] for x,b in zip(occ,disp)])
                root=trace(n,V[0,0]-.5,sqrt(2))[1]
                rows.append(dict(model=name,sign=sign,n=n,correlation=V[0,1],
                             local_root=root,expected=exp(-.5),visibility=actual,
                             ideal=ideal,error=abs(actual-ideal),
                             worst_tail=max((x/(x+1))**n for x in occ)))
            assert abs(actual-ideal)+abs(root-exp(-.5))<1.e-8
    save("copyheat-modes",rows)
    def entropy(x):
        return (1+x)*log(1+x)-x*log(x) if x else 0.
    seed=2*entropy(.5)-entropy(1.)
    price=2*atanh(.5)
    return seed,price


def main():
    allocations()
    seed,price=correlated()
    low=(1-exp(-2))/2
    high=(1-exp(-4))/2
    for n in range(1,20000):
        k=int(binom.ppf(.99,n,low+.002))+1
        alpha=binom.sf(k-1,n,low+.002)
        beta=binom.cdf(k-1,n,high-.002)
        if max(alpha,beta)<=.01:
            break
    assert max(alpha,beta)<=.01
    save('copyheat-test',[dict(shared=low,independent=high,price=price,seed=seed,
                               total=price+seed,product_opt=2*unit(2),cut=k,n=n,
                               alpha=alpha,beta=beta)])
    rows=[]
    for r in (1.,2.,3.):
        for D in np.linspace(r+.001,10,301):
            y=D/r
            x=atanh(1/sqrt(y))
            W=r*unit(y)
            assert abs(2*W*tanh(x)/x-r)+abs(2*W/(x*tanh(x))-D)<1.e-8
            rows.append(dict(copies=r,D=D,remaining=exp(-D/2),price=W,scaled=x))
    save('copyheat-scan',rows)


if __name__=="__main__":
    main()
