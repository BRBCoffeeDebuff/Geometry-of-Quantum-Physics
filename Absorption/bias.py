"""Temporal transport with additive local costs. No labels discarded."""
from itertools import product
from math import exp,log,sqrt
import numpy as np
from scipy.integrate import quad
from common import save
from routes import two

LABELS = ("AA","AB","BA","BB")
PICKS = np.array([[1.,1.],[1.,0.],[0.,1.],[0.,0.]])
SEED = 3002001


def costs(p,q,d):
    return np.array(list(two(p,q,d).values()))


def polygon(c,k):
    # Clip the whole offset square by each other word's cost comparison.
    vertices = [np.array(x,dtype=float) for x in [(-1,-1),(1,-1),(1,1),(-1,1)]]
    for j in range(4):
        if j==k:
            continue
        out = []
        for u,v in zip(vertices,vertices[1:]+vertices[:1]):
            a = c[k]-c[j]+(PICKS[k]-PICKS[j])@u
            b = c[k]-c[j]+(PICKS[k]-PICKS[j])@v
            if a<=0:
                out.append(u)
            if (a>0)!=(b>0):
                out.append(u+a/(a-b)*(v-u))
        vertices = out
    return abs(sum(u[0]*v[1]-u[1]*v[0] for u,v in zip(vertices,vertices[1:]+vertices[:1])))/8


def slices(c):
    # Fix first cost x. Compare the best first decision for each second label.
    def probs(x):
        a,b,h,j = c
        y = min(b+x,j)-min(a+x,h)
        p = min(1,max(0,(1+y)/2))
        return np.array([p*(a+x<=h),(1-p)*(b+x<=j),p*(a+x>h),(1-p)*(b+x>j)])
    a,b,h,j = c
    knots = [h-a,j-b]
    for z in (-1,1):
        knots.extend((z+h-b,j-a-z))
    pts = sorted(set(t for t in knots if -1<t<1))
    return np.array([quad(lambda x:probs(x)[i]/2,-1,1,points=pts,epsabs=1e-11)[0]
                     for i in range(4)])


def sweep():
    rows = []
    tests = [(.55,j/100,.25) for j in range(101)]+[(.43,q,.17) for q in (.18,.82)]
    tests += [(.5,.5,d) for d in (0.,.25,.5,1.,1.5)]
    tests += [(p,p,1.5) for p in (.15,.85)]
    rng = np.random.default_rng(SEED)
    n = 65536
    allowance = sqrt(log(8*len(tests)/.01)/(2*n))
    for p,q,d in tests:
        c = costs(p,q,d)
        y = np.array([polygon(c,k) for k in range(4)])
        err = max(abs(y-slices(c)))
        assert err<1e-8 and abs(sum(y)-1)<1e-8
        assert max(abs(y-slices(costs(q,p,d))[[0,2,1,3]]))<1e-8
        assert max(abs(y-slices(costs(1-p,1-q,d))[::-1]))<1e-8
        if p==q==.5:
            assert abs(y[0]+y[3]-min(1,d)**2/2)<1e-8
        if d>=1:
            assert max(abs(y-[p*q,p*(1-q),(1-p)*q,(1-p)*(1-q)]))<1e-8
        b = rng.uniform(-1,1,(n,2))
        choices = np.argmin(c+b@PICKS.T,axis=1)
        sample = np.bincount(choices,minlength=4)/n
        assert max(abs(sample-y))<allowance
        rows.append(dict(p=p,q=q,gap=d,**dict(zip(LABELS,y)),first_A=y[0]+y[1],
                         same=y[0]+y[3],quadrature_error=err,n=n,
                         sample_max_error=max(abs(sample-y)),joint_radius=allowance))
    save("bias-data",rows)


def adversarial():
    # At a short tie allow any minimizer. At long settings count only forced outcomes.
    z = [-10,-2,-1,-.75,-.72,-.70,-.3,0,.3,.7,.72,.75,1,2,10]
    offsets = np.array(list(product(z,repeat=2)))
    extra = offsets@PICKS.T
    rows = []
    for eps in (0.,1.):
        for label,target in ((0,.15),(3,.85)):
            may = np.zeros(len(offsets),bool)
            must = np.ones(len(offsets),bool)
            for i,j,k in product((-eps,eps),repeat=3):
                small = costs(.5+i*.002,.5+j*.002,.25+k*.005)+extra
                large = costs(target+i*.002,target+j*.002,1.5+k*.005)+extra
                may |= small[:,label]<=small.min(axis=1)+1e-10
                must &= large[:,label]<np.delete(large,label,axis=1).min(axis=1)-1e-10
            assert not any(may&~must)
            rows.append(dict(event=LABELS[label],full_box=eps,atoms=len(may),
                             may_short=int(may.sum()),must_long=int(must.sum()),
                             violations=int(sum(may&~must))))
    save("bias-atoms",rows)
    # Broken control. Use a different law on each block type.
    # With balanced shorts, independent +/-3 overrides the transport completely.
    first = np.argmin(costs(.5,.5,.25)+np.array(list(product([-3,3],repeat=2)))@PICKS.T,axis=1)
    assert set(first)==set(range(4))


def instrument():
    rows = []
    eta,dark = .997,.0001
    def G(t):
        return .00075+.999*t+.00025*t*t
    for setting,p in (("short",.50),("low",.15),("high",.85)):
        z = (1-dark)**2*G(1-eta)
        a,b = (1-dark)*G(1-p*eta),(1-dark)*G(1-(1-p)*eta)
        ps = dict(zip(("00","10","01","11"),(z,b-z,a-z,1-a-b+z)))
        for u,v in product(ps,repeat=2):
            bits = u[0]+v[0]
            score = int(bits[0]==bits[1]) if setting=="short" else -int(
                bits==("11" if setting=="low" else "00"))
            rows.append(dict(setting=setting,p=p,flags_1=u,flags_2=v,score=score,
                             probability=ps[u]*ps[v]))
    save("bias-flags",rows)
    mean = sum(r["score"]*r["probability"] for r in rows)/3
    ideal = (.5-2*.15**2)/3
    n,k = 8192,614
    p,q = .02,min(mean,ideal)-.02
    assert p*n<k<q*n
    size,miss = exp(-(k-n*p)**2/(2*n)),exp(-(n*q-k+1)**2/(2*n))
    assert size<.005 and miss<.05
    save("bias-test",[dict(ideal=ideal,with_flags=mean,n=n,threshold=k,
                           size_upper=size,power_lower=1-miss)])


if __name__=="__main__":
    sweep()
    adversarial()
    instrument()
