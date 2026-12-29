"""Does subdividing a path change a mean interference test?"""
from math import ceil, comb, log, sqrt
from itertools import product
import numpy as np
from scipy.optimize import linprog
from common import save


def grid(n):
    return np.asarray([(i, j, n-i-j) for i in range(n+1) for j in range(n+1-i)])


def weights(n,p):
    return np.array([comb(n,i)*comb(n-i,j)*p[0]**i*p[1]**j*p[2]**k for i,j,k in grid(n)])


def score(r, waves):
    a,b = sqrt(r),sqrt(1-r)
    combine = np.array([[a,b,0],[-b,a,0],[0,0,1]])
    final = np.array([[1,0,1],[0,sqrt(2),0],[1,0,-1]])/sqrt(2)
    out = waves@(final@combine).T
    assert np.max(abs(np.sum(abs(out)**2,axis=1)-1)) < 1e-12
    return abs(out[:,0])**2+.5*abs(out[:,1])**2


def trial(n,x,r):
    p = [x*r,x*(1-r),1-x]
    if n:
        w = weights(n,p)
        amp = np.sqrt(grid(n)/n)
    else:
        w,amp = np.ones(1),np.sqrt([p])
    assert abs(w.sum()-1)<1e-12
    fine = w@score(r,amp)
    avg = np.mean([w@score(r,amp*np.array(mask)) for mask in product((-1,1),repeat=3)])
    assert abs(avg-.5)<1e-12
    # Compute the loss by conditioning on the number of hits in the whole first arm.
    coarse, defect = .5,0.
    for m in range(1,n):
        f = comb(n,m)*x**m*(1-x)**(n-m)*sqrt(m*(n-m))/n
        coarse += f
        for i in range(m+1):
            prob = comb(m,i)*r**i*(1-r)**(m-i)
            d2 = (sqrt(i/m)-sqrt(r))**2+(sqrt(1-i/m)-sqrt(1-r))**2
            defect += .5*f*prob*d2
    if n==0:
        coarse += sqrt(x*(1-x))
    assert abs(coarse-fine-defect)<1e-11
    return dict(draws=n,first_share=x,split=r,unsplit=coarse,split_score=fine,
                deficit=defect,random_sign_score=avg)


def search(n,eps,group,witness):
    # Withhold the expected support from the optimization.
    p = np.array([.25,.25,.5])
    y = grid(n)/n
    outside = (.5*np.sum(abs(y-p),axis=1)>=.2-1e-13)&(1-y.max(axis=1)>=.2-1e-13)
    def features(a):
        pairs = np.sqrt(a*np.roll(a,1,axis=-1))
        other = np.sqrt(a*(1-a))
        return np.hstack([pairs,other]) if group else pairs
    f = features(y).T
    target = .5*features(p)
    result = linprog(-outside.astype(float), A_ub=np.vstack([f,-f]),
                     b_ub=np.r_[target+eps, -target+eps],
                     A_eq=np.vstack([np.ones(len(y)), y[:,:2].T]), b_eq=np.r_[1.,p[:2]],
                     options={"primal_feasibility_tolerance":1e-9,"dual_feasibility_tolerance":1e-9})
    assert result.success and max(abs(f@result.x-target))<=eps+2e-8
    if group and eps==0:
        assert abs(result.fun)<1e-8
    for j in np.where(result.x>1e-8)[0]:
        witness.append(dict(mesh=n,grouped_moments=int(group),tolerance=eps,
                            a=y[j,0],b=y[j,1],c=y[j,2],mass=result.x[j],
                            intermediate=int(outside[j])))
    return dict(mesh=n,grouped_moments=int(group),tolerance=eps,
                max_intermediate=max(0.,-result.fun),support=int(sum(result.x>1e-8)))


def main():
    rows = [trial(n,x,r) for n in (0,1,2,3,5,10,20,50) for x in (.05,.3,.5,.75,1.)
            for r in (0.,.1,.25,.5,.8,1.)]
    save("jumps-data",rows)
    save("jumps-curve",[trial(n,.5,float(r)) for n in (1,2,3,10,50)
                        for r in np.linspace(0,1,101)])
    witness = []
    save("jumps-search",[search(n,eps,group,witness) for n in (8,20,40,80)
                         for group in (False,True) for eps in (0.,1e-5,.0001,.001,.003,.01)])
    save("jumps-witness",witness)
    gap = trial(2,.5,.5)['deficit']
    save("jumps-test",[dict(contrast=gap,midpoint=gap/2,bias=.003,risk=.01,
                             per_arm=ceil(log(100)/(gap/2-.003)**2))])


if __name__=="__main__":
    main()
