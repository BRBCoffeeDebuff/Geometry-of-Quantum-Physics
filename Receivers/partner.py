"""32C. Partner-dependent inputs, two selected bits and a double-click penalty."""
from itertools import product,combinations,permutations
import numpy as np
from scipy.optimize import minimize_scalar
from scipy.stats import binom
from common import save

edges=list(combinations(range(4),2))


def sharp(d,a):
    f=max(d,2*d-(2+a)*d*d)
    g=max(-a,d-a*(1-d),2*(1-d)-(2+a)*(1-d)**2)
    scores=[(t*(4-t)+t*(t-1)*g/2+(4-t)*(3-t)*f/2)/6 for t in range(5)]
    return max(scores),int(np.argmax(scores))


def exhaustive(d):
    # Full four-station strategies. One type and a separate endpoint bit for every neighbor.
    # The two ordered directions can be optimized separately given the same station intervals.
    types=np.array(list(product([0.,1.],repeat=4)))
    decisions=np.array(list(product([0.,1.],repeat=12))).reshape(-1,6,2)
    base=types[:,np.array(edges)]*(1-d)
    p=base[:,None,:,:]+d*decisions[None,:,:,:]
    joint=p[:,:,:,0]*p[:,:,:,1]
    c=joint.mean(axis=2)
    s=(p.sum(axis=3)-2*joint).mean(axis=2)
    # Brute force exact agreement with the arm-only bound if the neighbor bit is forbidden.
    v=np.array(list(product([0.,1.],repeat=8))).reshape(-1,4,2)
    roles=types[:,None,:,None]*(1-d)+d*v[None,:,:,:]
    single=np.zeros(roles.shape[:2])
    for i,j in permutations(range(4),2):
        x,y=roles[:,:,i,0],roles[:,:,j,1]
        single+=x+y-2*x*y
    arm=single.max()/12
    assert abs(arm-(4+max(0.,d*(4*d-2)))/6)<1e-9
    return s,c,arm


def optical(weight=.01,mean=None):
    # Direct number probabilities, independent quadrature of both randomized transmissions.
    x,w=np.polynomial.legendre.leggauss(20)
    a=.4*np.exp(-.06*(x+1))
    k=1-.0001
    def g(t):
        return .02+(.98-weight)*t+weight*t*t if mean is None else np.exp(mean*(t-1))
    z=k*k*(w@g(1-a[:,None]-a[None,:])@w)/4
    v=k*(w@g(1-a))/2
    return np.array([z,v-z,v-z,1-2*v+z])


def grid():
    rows=[]
    for d in (0.,.05,.2,.33,.5,.75,1.,.27):
        s,c,arm=exhaustive(d)
        for a in (0.,.5,1.,2.,3.,1.25):
            y,t=sharp(d,a)
            direct=(s-a*c).max()
            assert abs(y-direct)<1e-9
            if a==1:
                old=.5+d-d**2 if d<=1/3 else (.5+5*d/6-d**2/2 if d<=2/3 else (1+d)/2)
                assert abs(y-old)<1e-9
            rows.append(dict(d=d,penalty=a,hold=int(d==.27 or a==1.25),high=t,ceiling=y,
                             exhaustive=direct,arm_only_singles=arm,strategies=s.size))
    save("partner-data",rows)
    q=optical()
    s=q[1]+q[2]
    def gap(a):
        return (s-a*q[3]-sharp(.2,a)[0])/(1+a)
    sol=minimize_scalar(lambda a:-gap(a),bounds=(0,4),method="bounded",options={"xatol":1e-13})
    assert sol.success and abs(sol.x-17/14)<1e-6
    save("partner-opt",[dict(s=s,c=q[3],exact=17/14,numeric=sol.x,
                             best=gap(17/14),frozen=gap(1.),original=gap(0.))])
    scan=[]
    for a in np.linspace(0.,3.5,351):
        y,t=sharp(.2,a)
        scan.append(dict(a=a,upper=y,high=t,source=s-a*q[3],gap=gap(a)))
    save("partner-curve",scan)
    stress=[]
    for d in np.linspace(0,1,101):
        for fraction in (.01,.05,.1,.2,.5):
            q=optical(fraction)
            stress.append(dict(d=d,pairs=fraction,unpenalized=sharp(d,0)[0],
                               penalized=sharp(d,1)[0],one=q[1]+q[2],both=q[3],score=1-q[0]-2*q[3]))
    save("partner-stress",stress)


def trials():
    n=16384
    r=np.random.default_rng(3203001)
    d=.2
    joint=((1-d)**2+d**2)/6
    # At d=.2 the same two-high strategy attains both frozen maxima.
    strategies={"source":optical(),"coherent":optical(mean=.99),
                "two_high":np.array([joint,.5-joint,.5-joint,joint]),
                "one_high":np.array([.5*(1-d)**2,.25+.5*d*(1-d),.25+.5*d*(1-d),.5*d*d])}
    counts,local,station=[],[],[]
    for name,truth in strategies.items():
        i=r.integers(4,size=n)
        j=r.integers(3,size=n)
        j+=(j>=i)
        u,v=r.random((2,n))*.12
        a=np.arange(n)
        readings=r.random((n,4))<.0001
        if name in ("source","coherent"):
            total=r.choice(3,n,p=[.02,.97,.01]) if name=="source" else r.poisson(.99,n)
            l=r.binomial(total,.5)
            readings[a,i]|=r.binomial(l,.8*np.exp(-u))>0
            readings[a,j]|=r.binomial(total-l,.8*np.exp(-v))>0
        else:
            # The optimal selected responses already include all local noise.
            # Unselected sites are assigned independent background for this control.
            high=r.random((n,4)).argsort(axis=1)<(2 if name=="two_high" else 1)
            same=high[a,i]==high[a,j]
            # Local receiver sees only its own loss relative to a fixed reference.
            readings[a,i]=high[a,i]^((u+.024*same)>.12)
            readings[a,j]=high[a,j]^((v+.024*same)>.12)
        x,y=readings[a,i],readings[a,j]
        event=2*x+y
        freq=np.bincount(event,minlength=4)
        # 16 total, 192 local (including inactive) and 192 route outcome cells.
        lo,hi=binom.interval(1-.01/400,n,truth)
        assert np.all((freq>=lo)&(freq<=hi))
        raw=(freq[1]+freq[2])/n
        score=raw-freq[3]/n
        for k,key in enumerate(("neither","right","left","both")):
            counts.append(dict(model=name,key=key,n=n,count=freq[k],truth=truth[k],
                               low=int(lo[k]),high=int(hi[k]),raw=raw,score=score,
                               reject=int(score>.70) if name=="source" else ""))
        for h,k in permutations(range(4),2):
            sel=(i==h)&(j==k)
            size=sel.sum()
            g=np.bincount(event[sel],minlength=4)
            llim,ulim=binom.interval(1-.01/400,size,truth)
            assert np.all((g>=llim)&(g<=ulim))
            local.append(dict(model=name,i=h,j=k,n=size,zero=g[0],first=g[2],
                              second=g[1],both=g[3],inactive_hits=readings[sel][:,[s for s in
                              range(4) if s not in (h,k)]].sum()))
            for t in range(4):
                p=truth[1]+truth[3] if t in (h,k) else .0001
                val=readings[sel,t].sum()
                low,high=binom.interval(1-.01/400,size,p)
                assert low<=val<=high
                station.append(dict(model=name,i=h,j=k,address=t,n=size,observed=val,
                                    missed=size-val,expected=p,low=int(low),high=int(high)))
    save("partner-test",counts)
    save("partner-routes",local)
    save("partner-local",station)
    q=strategies["source"]
    mu=q[1]+q[2]-q[3]
    size=np.exp(-n*(.70-.010-.66)**2/2)
    miss=np.exp(-n*(mu-.70-.010)**2/2)
    assert mu>.71 and size<.01 and miss<.05
    save("partner-design",[dict(n=n,seed=3203001,source=mu,size=size,miss=miss,
                                arm=2/3,relaxed=sharp(d,0.)[0],penalized=sharp(d,1.)[0])])


if __name__=="__main__":
    grid()
    trials()
