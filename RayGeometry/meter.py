"""Calibrated prediction of the final label from a current report."""
from itertools import combinations
from math import ceil, log, sqrt
import numpy as np
from scipy.optimize import linprog
from common import save


def erase(m, reveal):
    return np.column_stack((reveal*np.eye(m), (1-reveal)*np.ones(m)))


def noisy(e):
    return np.array([[1-e,e],[e,1-e]])


def truth(W,x):
    # Sum the two losses explicitly, without using a posterior variance formula.
    joint = np.array([x,1-x])[:,None]*W
    arrivals = joint.sum(axis=0)
    r = np.divide(joint[0],arrivals,out=np.zeros_like(arrivals),where=arrivals>0)
    risk = (joint[0]@(1-r)**2 + joint[1]@r**2)/(x*(1-x))
    return risk, r, arrivals


def geom(W,h=.8):
    w = .5*W.sum(axis=0)
    d = np.divide(W[0]-W[1],2*w,out=np.zeros_like(w),where=w>0)
    g = h*h*d*d*(1-d*d)/(1-h*h*d*d)
    return w,d,g


def compare(W,h=.8):
    assert np.min(W)>=0 and np.max(abs(W.sum(axis=1)-1))<1e-12
    lo,mid,hi = [truth(W,x)[0] for x in ((1-h)/2,.5,(1+h)/2)]
    w,d,g = geom(W,h)
    K = (lo+hi)/2-mid
    assert abs(K-w@g)<1e-11 and K>-1e-11
    assert abs(1-mid-w@(d*d))<1e-11
    # Distance to the channel refining W by revealing with probability E|d|.
    reveal = w@abs(d)
    slack = w@(abs(d)*(1-abs(d)))
    assert slack<=sqrt(max(K,0))/h+1e-10
    return dict(lo=lo,balanced=mid,hi=hi,contrast=K,
                reveal_refinement=reveal,reverse_tv_bound=slack)


def shortlist(m):
    # Name a uniformly chosen pair containing the input.
    labels = list(combinations(range(m),2))
    return np.array([[float(i in z)/(m-1) for z in labels] for i in range(m)])


def probe(W):
    m = len(W)
    return [compare(np.vstack((w,(W.sum(axis=0)-w)/(m-1))))["contrast"] for w in W]


def extremize(tol, include_center):
    # Optimize the balanced weight on 0.2 <= |d| <= 0.9, with normalization and zero bias.
    d = np.linspace(-1,1,401)
    cols = [(1-d*d)/(1+t*d) for t in (-.8,0,.8)]
    f = np.stack([cols[0]-cols[2]]+([cols[1]-cols[2]] if include_center else []))
    mask = ((abs(d)>=.2-1e-10)&(abs(d)<=.9+1e-10)).astype(float)
    lp = linprog(-mask,A_eq=np.stack([np.ones_like(d),d]),b_eq=[1,0],
                 A_ub=np.vstack([f,-f]),b_ub=np.full(2*len(f),tol),bounds=(0,None))
    assert lp.success
    W = np.stack([lp.x*(1+d),lp.x*(1-d)])
    r = compare(W)
    return dict(priors=3 if include_center else 2,tolerance=tol,maximum=-lp.fun,**r)


def main():
    e = (1-1/sqrt(2))/2
    weak = noisy(e)
    # Perfect record of the bit and an independent flip. Hide the flip to mimic noise.
    tagged = np.array([[1-e,e,0,0],[0,0,1-e,e]])
    censored = tagged@np.array([[1.,0],[0,1],[0,1],[1,0]])
    assert np.allclose(censored,weak)
    devices = {"half_reveal":erase(2,.5),"noisy":weak,"asymmetric":np.array([[.4,.6],[.9,.1]]),
               "perfect":np.eye(2),"blind":np.ones((2,1)),"almost_exact":noisy(.0001),
               "almost_blind":noisy(.49),"complete_log":tagged,"flip_hidden":censored,
               "reader_ignores_noisy_symbol":weak@np.ones((2,1))}
    rows,curves,logs = [],[],[]
    for name,W in devices.items():
        rows.append(dict(meter=name,**compare(W)))
        for x in np.arange(1,100)/100:
            risk,r,w = truth(W,x)
            curves.append(dict(meter=name,x=x,risk=risk))
            if x in (.1,.5,.9):
                for j,(p,a) in enumerate(zip(w,r)):
                    logs.append(dict(meter=name,x=x,report=j,likelihood_first=W[0,j],
                                     likelihood_second=W[1,j],mass=p,forecast=a))
    save("meter-data",rows)
    save("meter-curve",curves)
    save("meter-log",logs)
    # Deliberately sorting out the two-draw law even though it has the correct covariance.
    laws = []
    for x in (.1,.5,.9):
        for name,vals,masses in (("two_draws",[0,.5,1],[(1-x)**2,2*x*(1-x),x*x]),
                                 ("half_reveal",[0,x,1],[(1-x)/2,.5,x/2])):
            assert abs(np.dot(masses,vals)-x)<1e-12
            assert abs(np.dot(masses,(np.array(vals)-x)**2)-.5*x*(1-x))<1e-12
            for v,w in zip(vals,masses):
                laws.append(dict(law=name,x=x,forecast=v,mass=w))
    save("meter-history",laws)
    multi = []
    for m in (3,4,5,8):
        for name,W in (("pair_list",shortlist(m)),("half_reveal",erase(m,.5))):
            ab = [compare(W[[i,j]])["contrast"] for i,j in combinations(range(m),2)]
            scores = probe(W)
            assert max(abs(np.array(ab)))<1e-11
            multi.append(dict(labels=m,report=name,max_pair_gap=max(ab),
                              min_one_against_rest=min(scores),max_one_against_rest=max(scores)))
    save("meter-many",multi)
    save("meter-search",[extremize(tol,center) for tol in (0,1e-5,.0001,.001,.01)
                         for center in (False,True)])
    rng = np.random.default_rng(340261)
    controls = []
    for L in (2,3,5,10,50):
        gaps = [compare(rng.dirichlet(np.full(L,a),size=2))['contrast']
                for a in (.1,1.,10.) for _ in range(100)]
        controls.append(dict(reports=L,instances=len(gaps),min_gap=min(gaps),max_gap=max(gaps)))
    save("meter-random",controls)
    gap = compare(weak)['contrast']
    cost = 2*(.5/.09)**2+4**2
    save("meter-test",[dict(contrast=gap,threshold=gap/2,bias=.01,risk=.01,
                             per_prior=ceil(log(100)*cost/(2*(gap/2-.01)**2)))])


if __name__=="__main__":
    main()
