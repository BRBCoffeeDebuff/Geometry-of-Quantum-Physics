"""31X. Distinct time locations, random windows, and a conditional restart test."""
from fractions import Fraction as Q
import numpy as np
from scipy.stats import binom
from common import save


def arc(x,t):
    """Averaging over start positions analytically from the cyclic gaps."""
    x = np.unique(np.remainder(x,1.))
    if len(x)==0:
        return 1.
    return np.maximum(0.,np.diff(np.r_[x,x[0]+1])-1+t).sum()


def direct(x,t,n):
    """Literal membership test at deterministic midpoint origins."""
    origin = (np.arange(n)+.5)/n
    ok = np.ones(n,bool)
    for a in x:
        ok &= (a-origin)%1<t
    return ok.mean()


def fixed():
    rows = []
    examples = {"empty":[],"one":[.14],"double":[.14,.14],
                "three":[.12,.64,.86],"wrapped":[.99,.005,.023],
                "uneven":[.13,.135,.144,.998]}
    for sep in (.25,.125,1/64,1/2000):
        examples[str(sep)] = [.027,.027+sep]
    for label,x in examples.items():
        for t in (0.,.03125,.125,.25,.5,.75,.875,.9375,1-1/19,1.):
            exact = arc(x,t)
            for n in (128,8192,524288):
                q = direct(x,t,n)
                if n==524288:
                    assert abs(q-exact)<1e-5
                rows.append(dict(case=label,t=t,n=n,distinct=len(set(x)),
                                 exact=exact,evaluated=q,error=q-exact))
    save("void-origins",rows)


def dyad(level,t):
    """Oriented separations uniformly distributed at odd dyadic steps."""
    n = 2**level
    m = np.floor(n*t+.5)
    return 2*m/n*t-(m/n)**2


def mix(t,alpha=.5,levels=44):
    return sum((1-alpha)*alpha**j*dyad(j,t) for j in range(levels))


def correlated():
    rows = []
    for k in range(11):
        n = 2**k
        gaps = (np.arange(n)+.5)/n
        for t in (1/19,.25,.4,.5,.75,.92,1.):
            value = np.mean([arc([0.,u],t) for u in gaps])
            expect = dyad(k,t)
            assert abs(value-expect)<1e-9
            target = dyad(k-1,t)/4 if k else 0.
            assert abs(dyad(k,t/2)-target)<1e-9
            rows.append(dict(level=k,components=n,t=t,direct=value,formula=expect,
                             half=dyad(k,t/2),target=target,weight=.5**(k+1)))
    save("void-dyadic",rows)


def families():
    rows = []
    t = np.linspace(0.,1.,401)
    models = dict(one=lambda x:x,two=lambda x:x*x,three=lambda x:x**3,
                  dyadic=mix,poisson=lambda x:np.exp(x-1),
                  inefficient=lambda x:.2+.8*x,
                  mixed=lambda x:.04+.90*x+.06*(np.maximum(0.,x-.125)+np.maximum(0.,x-.875)),
                  close=lambda x:np.maximum(0.,x-1/2000)+np.maximum(0.,x-1+1/2000))
    for name,f in models.items():
        v = f(t)
        joint = f(t/2)
        s = f(.5)
        error = joint-s*v
        if name in ("one","two","three","dyadic"):
            assert max(abs(error))<1e-9
        for a,b,c,d in zip(t,v,joint,error):
            rows.append(dict(model=name,t=a,inside=b,half=s,joint=c,residual=d))
    save("void-data",rows)


def resolutions():
    rows = []
    for sep in (0.,.25,.125,1/64,.0005):
        for w in (.25,.125,.0625,.03125,1/19):
            hit = 1-arc([.12,.12+sep],1-w)
            score = 2-hit/w
            assert abs(score-max(0.,1-sep/w))<1e-9
            rows.append(dict(separation=sep,width=w,hit=hit,mean_score=score,
                             distinct=1+int(sep>0)))
    save("void-resolution",rows)


def sampling():
    events = []
    for seed,n in ((3124001,65536),(3124002,524288)):
        rng = np.random.default_rng(seed)
        for name in ("target","too_close","saturated","coincident","independent","poisson"):
            start = rng.random(n)
            point = rng.random(n)
            if name=="target":
                number = rng.choice([0,1,2],size=n,p=[.04,.9,.06])
                second = (point+.125)%1
            elif name=="poisson":
                number = rng.poisson(1.,n)
                second = rng.random(n)
            else:
                number = np.full(n,2)
                if name=="too_close":
                    second = (point+.0005)%1
                elif name=="coincident":
                    second = point
                else:
                    second = rng.random(n)
                if name=="saturated":
                    number = np.ones(n,dtype=int)
            pos = (point-start)%1
            flag = number>0
            hit = flag&(pos<1/16)
            covered = ~flag|(pos<.5)
            for i in range(2,number.max()+1):
                z = ((second if i==2 else rng.random(n))-start)%1
                hit |= (number>=i)&(z<1/16)
                covered &= (number<i)|(z<.5)
            w = 1/16
            expected = dict(target=[.96,1.02*w,.04+.90/2+.06*.375],
                            too_close=[1,w+.0005,.4995],saturated=[1,w,.5],
                            coincident=[1,w,.5],independent=[1,1-(1-w)**2,.25],
                            poisson=[1-np.exp(-1),1-np.exp(-w),np.exp(-.5)])[name]
            counts = np.array([flag.sum(),hit.sum(),covered.sum()])
            lo,hi = binom.interval(1-.01/36,n,expected)
            assert np.all((counts>=lo)&(counts<=hi))
            score = 2*flag.mean()-16*hit.mean()
            for cell,p,k,l,h in zip(("any","window","quiet_half"),expected,counts,lo,hi):
                events.append(dict(n=n,seed=seed,model=name,cell=cell,prob=p,
                                   count=k,other=n-k,lo=int(l),hi=int(h),score=score,
                                   reject=int(score>=.85) if name=="target" and n==524288 else ""))
    save("void-test",events)
    risk = np.exp(-2*524288*.045**2/16**2)
    assert risk<.01
    save("void-design",[dict(n=524288,null=.8,truth=.9,systematic=.005,
                             critical=.85,risk=risk)])


# Additional fixed-origin and resolution diagnostics.
def origin_control():
    rows = []
    n = 131072
    u = (np.arange(n)+.5)/n
    v = (1+u)/2
    for t in (1/19,.125,.25,.50,.75,1.):
        vals = []
        for x in (t,t/2):
            fixed = np.mean((u>=1-x)&(v>=1-x))
            gaps = v-u
            cyclic = np.mean(np.maximum(0.,x-gaps)+np.maximum(0.,x-1+gaps))
            vals.extend([fixed,cyclic])
        assert abs(vals[0]-t)<1e-5 and abs(vals[2]-t/2)<1e-5
        rows.append(dict(t=t,fixed=vals[0],half_fixed=vals[2],cyclic=vals[1],
                         half_cyclic=vals[3],residual=vals[3]-.25*vals[1]))
    save("void-fixed",rows)


if __name__=="__main__":
    fixed()
    correlated()
    families()
    resolutions()
    sampling()
    origin_control()
