"""43Q. Geometric shortest loops and the Fourier outputs actually read."""
from math import pi,sqrt,sin,cos,tan
import numpy as np
from scipy.stats import binom
from common import save
from phasebill import prob,charges


def circle(t,a=0.,beta=.3,mode="original"):
    z = np.exp(-1j*t)
    b = (z-a)/(1-a*z)
    s = np.stack([np.full(len(t),sqrt(1-beta)),sqrt(beta)*b],1)
    if mode=="parallel":
        # d phase equals connection minus its mean.
        s *= np.exp(-2j*beta*np.angle(1-a*z.conj()))[:,None]
    if mode=="gauge":
        s *= np.exp(.7j*np.sin(2*t))[:,None]
    return s


def loop(n,key):
    t = 2*pi*np.arange(n)/n
    if key=="warp": return circle(t,.6)
    if key=="parallel": return circle(t,.6,mode="parallel")
    if key=="gauge": return circle(t,mode="gauge")
    if key=="uniform": return circle(t)
    if key=="full": return circle(t,beta=1.)
    if key=="blank": return circle(t,beta=0.)
    if key=="held":
        x = .61+.19*np.cos(2*t)+.12*np.sin(3*t)
        return np.stack([np.cos(x),np.sin(x)*np.exp(-1j*(t+.37*np.sin(t)))],1)
    if key=="high":
        return circle(9*t,beta=.3/9)
    if key=="sharp":
        e = 1.e-6
        return np.exp(-1j*t[:,None]*[0,1,2])*np.sqrt([2*e,1-3*e,e])
    if key=="edge":
        return np.exp(-1j*t[:,None]*[0,1,2])*np.sqrt([.703,.294,.003])
    raise ValueError(key)


def align(s):
    # Equalize edge arguments, choosing a single fractional turn.
    links = np.sum(s.conj()*np.roll(s,-1,axis=0),axis=1)
    assert np.min(abs(links))>1e-12
    turns = (-np.sum(np.angle(links))/(2*pi))%1
    if turns>1-1e-12: turns = 0.
    change = -2*pi*turns/len(s)-np.angle(links)
    return s*np.exp(1j*np.r_[0,np.cumsum(change[:-1])])[:,None],turns


def ports(s):
    # Direct finite coherent analyzer, independent of the neighbor prediction.
    n = len(s)
    w = np.exp(2j*pi*np.outer(np.arange(n),np.arange(n))/n)
    return np.sum(abs((w@s)/n)**2,1)


def finite(n,key,lock):
    s = loop(n,key)
    h = pi/n
    locked,turns = align(s)
    if lock: s = locked
    z = np.mean(np.sum(s.conj()*np.roll(s,-1,axis=0),axis=1))
    angle = -np.angle(z)/(2*pi/n)
    if abs(angle-round(angle))<1e-11: angle = round(angle)
    k = int(np.floor(angle))
    f = angle-k
    if lock:
        assert abs(f-turns)<1e-9, (key,n,f,turns)
    t = (2*f-1)*h
    q = .5*(1+tan(t)/tan(h))
    gap = cos(h)-cos(3*h)
    slack = max(0.,cos(h)-abs(z)*cos(t))
    p = ports(s)
    target = np.zeros(n)
    target[k%n] = 1-q
    target[(k+1)%n] = q
    chosen = [k%n,(k+1)%n]
    loss = sum(p[i] for i in range(n) if i not in chosen)
    tv = .5*sum(abs(p-target))
    assert loss <= slack/gap+1e-10
    assert tv <= 2*slack/gap+1e-10
    return dict(mode=key,n=n,locked=int(lock),holonomy=turns,sector=k,relative_angle=f,
                expected_upper=q,observed_upper=p[chosen[1]],off_pair=loss,off_01=sum(p[2:]),
                leakage_bound=slack/gap,tv=tv,tv_bound=2*slack/gap,
                overlap_error=abs(z-p@np.exp(-2j*h*np.arange(n))))


def continuous(n,key):
    s = loop(n,key)
    k = charges(n)
    d = np.fft.fft(-1j*k[:,None]*np.fft.ifft(s,axis=0),axis=0)
    con = -np.sum(s.conj()*d,axis=1).imag
    velocity = d+1j*con[:,None]*s
    v2 = np.sum(abs(velocity)**2,axis=1)
    p = prob(s)
    mu = con.mean()
    m = int(np.floor(mu+1e-12))
    t = mu-m
    delta = v2.mean()+con.var()-t*(1-t)
    ideal = np.zeros(n)
    ideal[m%n] = 1-t
    ideal[(m+1)%n] = t
    mask = (k!=m)&(k!=m+1)
    assert abs(delta-((k-m)*(k-m-1))@p)<1e-10
    return dict(mode=key,n=n,mean=mu,connection_var=con.var(),metric=v2.mean(),
                length=2*pi*np.sqrt(v2).mean(),D=abs(k)@p,off_pair=p[mask].sum(),
                tv=.5*sum(abs(p-ideal)),excess=delta,off_01=p[2:].sum(),p0=p[0],p1=p[1])


def main():
    keys = ["uniform","warp","parallel","gauge","high","full","blank","edge","held","sharp"]
    data = [finite(n,name,lock) for name in keys for lock in [False,True]
            for n in [3,4,5,8,12,16,32,64,128]]
    assert max(x["overlap_error"] for x in data)<1e-11
    for x in data:
        if x["mode"]=="sharp":
            assert abs(x["tv"]/x["off_pair"]-2) < 4e-6
    save("phaseedge-data",data)
    rows = [continuous(n,key) for key in keys for n in [16,32,64,128,256,512,1024]]
    save("phaseedge-speed",rows)
    for x in rows:
        if x["n"]<128:
            continue
        assert x["off_pair"] <= x["excess"]/2+1e-10
        assert x["tv"] <= x["excess"]+1e-10
        if x["mode"] in ("uniform","warp","parallel","gauge"):
            assert abs(x["length"]-2*pi*sqrt(.21)) < 1e-8
        if x["mode"]=="warp":
            assert abs(x["D"]-.3)+abs(x["metric"]-.44625) < 1e-8
        if x["mode"]=="parallel":
            assert x["connection_var"] < 1e-8
    for x in rows:
        if x["n"]==1024 and x["mode"] in ("uniform","warp","parallel","gauge"):
            print(x)
    result = []
    for a in np.linspace(0.,.90,46):
        t = np.arange(2048)*2*pi/2048
        s = circle(t,a)
        v = circle(t,a,mode="parallel")
        p,q = prob(s),prob(v)
        w = abs(charges(len(t)))
        analytic = .3*(1-a*a)*a*a
        assert abs(p[2:].sum()-analytic)<1e-12
        result.append(dict(a=a,original=p[2:].sum(),predicted=analytic,constant=q[2:].sum(),
                           cost_raw=w@p,cost_constant=w@q,
                           raw_bound=.3*a*a/(1-a*a),constant_bound=.21*a*a/(1-a*a)))
    save("phaseedge-warp",result)
    integ = []
    for n in [3,5,9,15,25,40,64,96,128]:
        x,w = np.polynomial.legendre.leggauss(n)
        speed = .64/(1.36-1.2*np.cos(pi*x))
        integ.append(dict(nodes=n,length=pi*sqrt(.21)*(w@speed),metric=.105*w@(speed**2),
                          length_error=abs(pi*sqrt(.21)*(w@speed)-2*pi*sqrt(.21)),
                          metric_error=abs(.105*w@(speed**2)-.21*1.36/.64)))
    save("phaseedge-quadrature",integ)
    assert max(integ[-1][k] for k in ("length_error","metric_error"))<1e-8
    gap = next(x["off_01"] for x in data if x["mode"]=="warp" and not x["locked"] and x["n"]==8)
    stats = []
    for frac in [0.,.05,.1,.2]:
        b = frac*gap
        for n in range(1,5000):
            k = int(binom.ppf(.99,n,b))+1
            alpha = binom.sf(k-1,n,b)
            miss = binom.cdf(k-1,n,gap-b)
            if max(alpha,miss)<=.01:
                stats.append(dict(bias=b,contrast=gap,trials=n,select_warp_at=k,size=alpha,miss=miss))
                break
    print(stats[2])
    save("phaseedge-sampling",stats)


if __name__=="__main__":
    main()
