"""52L. Compare Haar return, sign tails and the boundary energy."""
from math import pi
import numpy as np
from scipy.linalg import expm
from scipy.special import eval_jacobi
from scipy.stats import binom
from common import save


def matrix(n,k,t):
    # Basis ordered by increasing turned-arm population -k,...,n+k.
    d=n+2*k+1
    r=np.arange(1,d)
    A=np.diag(np.sqrt(r*(d-r))/2,1)
    rotation=expm((A-A.T)*(2*np.arccos(np.sqrt(t))))
    return rotation[:,k]


def targets(n,p):
    k=np.arange(len(p))
    d=n+2*k+1
    return np.array([np.sum(p*p/d),p@(k/d),p@((k>0)/d),n/2+p@(k*(k+1)/d)])


def integrate(n,p,L,explicit=True):
    t,w=np.polynomial.legendre.leggauss(L)
    t=(1+t)/2
    w=w/2
    ans=np.zeros(4)
    err=0.
    for x,weight in zip(t,w):
        f=x**(n/2)*eval_jacobi(np.arange(len(p)),0,n,2*x-1)
        ans[0]+=weight*(p@f)**2
        if explicit:
            for k,a in enumerate(p):
                if not a:
                    continue
                b=matrix(n,k,x)
                err=max(err,abs(b[k]-f[k]))
                q=b*b
                ans[1]+=weight*a*q[:k].sum()
                if k:
                    ans[2]+=weight*a*q[k-1]
                ans[3]+=weight*a*(q@abs(np.arange(-k,n+k+1)))
    return ans,err


def main():
    rows=[]
    for n in [0,1,2,5]:
        for label,p in [("ordinary",[1.]),("next",[0.,1.]),("ten_percent",[.9,.1]),
                        ("hidden",[.53,.17,0.,.29,.01]),("broad",np.ones(12)/12)]:
            p=np.asarray(p)
            exact=targets(n,p)
            for L in [1,3,8,24]:
                calc,error=integrate(n,p,L)
                d=max(abs(calc-exact))
                assert error<1.e-9
                if L==24:
                    assert d<1.e-9
                rows.append(dict(order=n,case=label,nodes=L,projector_return=calc[0],
                                 any_negative=calc[1],first_negative=calc[2],energy=calc[3],
                                 formula_return=exact[0],max_quad_error=d,matrix_error=error))
    save("orbitreturn-checks",rows)
    curve=[]
    for a in np.linspace(0,1,101):
        p=np.array([1-a,a])
        v=targets(2,p)
        curve.append(dict(higher=a,return_at_weight=v[0],return_null=max(v[0],.2),
                          negative_floor=v[1],cost_floor=v[3],single=v[2]))
    save("orbitreturn-data",curve)
    # Analytic integral on individual conjugate factors from the earlier test.
    old=[]
    for j in [0,1,2,3,6,10]:
        k=4**j
        r=1/(3+2*k)
        old.append(dict(k=k,actual=r,unchanged_setting=1.,one_node=.5**(2+2*k),
                        one_percent_stuck=.01+.99*r))
    save("orbitreturn-conjugate",old)
    tests=[]
    for d in [.02,.05,.1,.2,.5]:
        ceiling=max((1-d)**2/3+d*d/5,.2)
        for N in [1000,2500,5000,10000]:
            null=ceiling+.005
            k=int(binom.isf(.025,N,null))+1
            tests.append(dict(higher=d,n=N,null=null,k=k,size=binom.sf(k-1,N,null),
                              power=binom.sf(k-1,N,1/3-.005)))
    save("orbitreturn-power",tests)
    print(tests[9],max(r["max_quad_error"] for r in rows if r["nodes"]==24),
          max(r["matrix_error"] for r in rows))


if __name__=="__main__":
    main()
