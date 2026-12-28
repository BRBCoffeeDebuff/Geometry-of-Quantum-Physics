"""Can one continuously fed store keep up with a long coherent pulse?"""
import math
import numpy as np
from scipy.stats import poisson, binom
from scipy.special import gammaln
from scipy.integrate import quad
from gaps import cumulative, random_times, inv_gate, flux
from join import save

# Explicit random streams for the fixed-number sampler and other operations.
import gaps
RNG, gaps.RNG = [np.random.default_rng(s) for s in np.random.SeedSequence(270900).spawn(2)]
M,N,K,H=12000,21600,12,128
WL=.4/M
R=.01
EPS=.002
EFF=.92


def guard(m):
    # Retained Poisson triggers on the trimmed part of a slot. Require exactly
    # four in that interval and more than R between each successive pair.
    peak=N*WL
    rate=.95*.9*peak*flux(.2)
    length=1-2*EPS-R
    p=poisson.pmf(4,rate*length)*(1-3*R/length)**4
    p2=math.exp(-rate*length)*rate**4*quad(lambda s:(length-3*R-s)**3/6,
                                          0,length-3*R)[0]
    assert abs(p-p2)<1e-10
    q=binom.sf(K-1,m,p)
    q2=1-sum(math.comb(m,j)*p**j*(1-p)**(m-j) for j in range(K))
    assert abs(q2-q)<1e-10
    return p,q


def design():
    cap=(np.sqrt(1.004*WL*21700)+np.sqrt(2*.10/K))**2/2+.02
    p,q=guard(M)
    shortage=poisson.sf(N,.95*N)
    floor=q-.02-shortage
    rad=np.sqrt(np.log(100)/(2*H))
    need=math.floor((np.sqrt(np.log(100))+np.sqrt(np.log(20)))**2/(2*(floor-cap)**2))+1
    print("upper, lower, size, guard, coupling",cap,floor,need,p,shortage)
    save('clusters-design',[dict(slots=M,n=N,guard=p,chance=q,shortage=shortage,store_upper=cap,
                               lower=floor,launches=H,threshold=cap+rad,sufficient=need)])
    save('clusters-duration',[dict(slots=m,milliseconds=m/1000,mean=m*1.8,
                              width_hz=4e5/m,chance=guard(m)[1])
                        for m in [500,1000,2000,4000,6000,8000,10000,12000,16000,24000]])
    # Keep conditional trigger rate and resolution fractions. More required
    # marks rapidly increase even a sufficient duration. These are log estimates.
    rows=[]
    for k in (3,4,5,6,8,10,15,20):
        r=.95*.9*N*WL*flux(.2)
        logp=-r*(1-2*EPS-R)+k*math.log(r*(1-2*EPS-k*R))-gammaln(k+1)
        rows.append(dict(capacity=k-2,k=k,log10_probability=logp/math.log(10),
                         log10_slots_for_30_expected=math.log10(30)-logp/math.log(10)))
    save('clusters-scale',rows)
    return cap+rad


def generate(model):
    if model in ('coherent','slow'):
        t=RNG.random(RNG.poisson(N*WL*M))*M
        return t[RNG.random(len(t))<flux((t-M/2)*WL)]
    if model=='fixed':
        y=random_times(N)
        return y[np.abs(y)<.2]/WL+M/2
    if model=='powered':
        # Independent semiclassical construction in cumulative fluence.
        low,high=cumulative(-.2),cumulative(.2)
        u=RNG.uniform(low,high,RNG.poisson(N*(high-low)))
        return inv_gate(u)/WL+M/2
    if model=='wheel':
        # Build a comb in fluence, then use interpolation to locate the crossings.
        u=(np.arange(1,N+1)-RNG.random())/N
        u=u[(u>=profile[0])&(u<profile[-1])]
        return np.interp(u,profile,mesh)
    raise ValueError(model)


def count_bins(t):
    return np.bincount(t[(t>=0)&(t<M)].astype(int),minlength=M)


mesh=np.linspace(0,M,8*M+1)
profile=cumulative(WL*(mesh-M/2))


def attempt(model,launch):
    t=generate(model)
    active=t[RNG.random(len(t))<EFF]
    before=count_bins(active)
    dark=RNG.uniform(0,M,RNG.poisson(.005))
    tries=np.sort(np.r_[active,dark])
    spacing=.3 if model=='slow' else R
    last=-np.inf
    accepted=[]
    for time in tries:
        if time-last>=spacing:
            accepted.append(time)
            last=time
    signals=np.array(accepted)+RNG.uniform(-EPS,EPS,len(accepted))
    after=count_bins(signals)
    hot=np.count_nonzero(after>=4)
    return dict(model=model,launch=launch,incident=len(t),missed=len(t)-len(active),
                before=int(np.sum(before>=4)),dark=len(dark),dead=len(tries)-len(accepted),
                outside=len(accepted)-after.sum(),records=after.sum(),blank=(after==0).sum(),
                one=(after==1).sum(),two=(after==2).sum(),three=(after==3).sum(),four_up=hot,
                max_count=after.max(),flag=int(hot>=K))


def run():
    threshold=design()
    edge=cumulative((np.arange(M+1)-M/2)*WL)
    p=EFF*np.diff(edge)
    nominal=poisson.sf(3,N*p).sum()
    exact=binom.sf(3,N,p).sum()
    raw,summary=[],[]
    for model in ('coherent','fixed','wheel','powered','slow'):
        group=[attempt(model,j+1) for j in range(H)]
        raw.extend(group)
        avg=lambda field:np.mean([r[field] for r in group])
        sd=lambda field:np.std([r[field] for r in group],ddof=1)
        for row in group:
            assert row["blank"]+row["one"]+row["two"]+row["three"]+row["four_up"]==M
            assert row["incident"]-row["missed"]+row["dark"]==row["records"]+row["outside"]+row["dead"]
        expected=exact if model=='fixed' else (0. if model=='wheel' else nominal)
        rec=dict(model=model,launches=H,expected_before=expected,before=avg("before"),
                 before_se=sd("before")/np.sqrt(H),after=avg("four_up"),after_se=sd("four_up")/np.sqrt(H),
                 successes=sum(r["flag"] for r in group),probability=avg("flag"),
                 above_cutoff=int(avg("flag")>threshold))
        print(rec)
        summary.append(rec)
    save("clusters-gates",raw)
    save("clusters-summary",summary)


if __name__=="__main__":
    run()
