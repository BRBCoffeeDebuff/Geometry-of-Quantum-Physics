"""31S. Passive moment bound for first-slot transmission."""
from decimal import Decimal, localcontext
from math import isqrt
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq, minimize
from scipy.stats import binom
from common import save

PI = np.pi


def average(a,b,kind):
    """Locate the corner explicitly before adaptive quadrature."""
    cut = np.arccos(np.clip((a-1)/b,-1,1)) if b else 0.
    def val(t):
        d = max(1.,a-b*np.cos(t))
        return (1/d,np.cos(t)/d,-np.log(d))[kind]
    return quad(val,0,PI,points=[cut],epsabs=2e-13,epsrel=2e-13)[0]/PI


def solve(m,u):
    if not 0<m<1 or not 0<=u<np.sin(PI*m)/PI:
        raise ValueError("Outside the nondegenerate passive range")
    def level(b):
        return brentq(lambda a:average(a,b,0)-m,1-b,2+b+1/m,xtol=1e-13)
    b = 0.
    if u:
        hi = 1.
        while average(level(hi),hi,1)<u:
            hi *= 2
        b = brentq(lambda s:average(level(s),s,1)-u,0.,hi,xtol=2e-13)
    a = level(b)
    assert abs(average(a,b,0)-m)+abs(average(a,b,1)-u)<1e-9
    return a,b,np.exp(average(a,b,2))


def samples():
    rows = []
    for m,u in ((.50,0.),(.50,.10),(.5,.20),(.5,.30),(.35,.26),(.70,.19)):
        a,b,value = solve(m,u)
        r = u/m
        t = PI*(np.arange(65536)+.5)/65536
        P = 1/np.maximum(1,a-b*np.cos(t))
        smooth = m*(1-r*r)/(1+r*r-2*r*np.cos(t))
        clip = np.minimum(1.,smooth)
        assert abs(np.exp(np.log(P).mean())-value)<1e-6
        assert value<=m*(1-r*r)+1e-9
        rows.append(dict(m=m,u=u,held=int(m!=.50),max_u=np.sin(PI*m)/PI,a=a,b=b,
                         sharp=value,burg=m*(1-r*r),peak=m*(1+r)/(1-r),
                         naive_m=clip.mean(),naive_u=(clip*np.cos(t)).mean(),
                         capped_share=np.mean(P==1.)))
    try:
        solve(.50,.33)
    except ValueError:
        pass
    else:
        raise AssertionError("Infeasible moment was accepted")
    save("pairs-data",rows)
    return rows

def grid_check(rows):
    result = []
    for desc in rows:
        m,u = desc["m"],desc["u"]
        for n in (24,48,96,192):
            t = PI*(np.arange(n)+.5)/n
            C = np.vstack([np.ones(n),np.cos(t)])/n
            r = minimize(lambda p:-np.log(p).mean(),np.full(n,m),
                         jac=lambda p:-1/(n*p),method="SLSQP",
                         bounds=[(1e-7,1.)]*n,options={"ftol":1e-12,"maxiter":1000},
                         constraints=[dict(type="eq",fun=lambda p:C@p-[m,u],jac=lambda p:C)])
            residual = max(abs(C@r.x-[m,u]))
            assert r.success and residual<1e-9
            result.append(dict(m=m,u=u,n=n,optimum=np.exp(-r.fun),residual=residual,
                               difference=np.exp(-r.fun)-desc["sharp"],iterations=r.nit))
    save("pairs-grid",result)


def factor(power,order):
    # Analytic exponential of half the log power plus its harmonic conjugate.
    cc = np.fft.ifft(np.log(power)).real
    h = np.zeros(order+1)
    h[0] = np.exp(.5*cc[0])
    weighted = np.arange(1,order+1)*cc[1:order+1]
    for i in range(1,order+1):
        h[i] = weighted[:i]@h[i-1::-1]/i
    return h


def filters():
    rows,checks = [],[]
    for order in (8,32,64,256,1024):
        u = .30*(1+1/order)
        if u>=1/PI:
            rows.append(dict(order=order,required=u,feasible=0,first="",plus="",minus="",
                             complement="",early_plus="",early_dump="",max_power="",identity_error=""))
            continue
        a,b,_ = solve(.50,u)
        for n in (131072,262144,524288):
            t = 2*PI*np.arange(n)/n
            raw = 1/np.maximum(1,a-b*np.cos(t))
            moment = np.fft.ifft(raw).real
            checks.append(dict(order=order,n=n,mean_error=moment[0]-.5,lag_error=moment[1]-u))
        # Keep exactly the prescribed moments, independent of numerical integration error.
        assert max(abs(moment[:2]-[.5,u]))<1e-9
        moment[:2] = [.5,u]
        k = np.arange(1,order+1)
        cf = np.zeros(n)
        cf[0] = .5
        cf[k] = moment[k]*(1-k/(order+1))
        cf[-k] = cf[k]
        p = np.fft.fft(cf).real
        assert min(p)>0 and max(p)<1
        h = factor(p,order)
        l = factor(1-p,order)
        plus = np.convolve(h,[1,1])/np.sqrt(2)
        minus = np.convolve(h,[1,-1])/np.sqrt(2)
        dump = np.convolve(l,[1,-1])/np.sqrt(2)
        error = max(np.max(abs(abs(np.fft.fft(h,n))**2+abs(np.fft.fft(l,n))**2-1)),
                    abs(plus@plus-.8),abs(minus@minus-.2),abs(dump@dump-.8))
        assert error<1e-9
        rows.append(dict(order=order,required=u,feasible=1,first=h[0]**2,plus=plus@plus,
                         minus=minus@minus,complement=dump@dump,early_plus=plus[:16]@plus[:16],
                         early_dump=dump[:16]@dump[:16],max_power=max(p),identity_error=error))
    save("pairs-filters",rows)
    save("pairs-refine",checks)


def check_constant():
    """Enclose a monotone upper sum with integer cosines and conservative log bounds."""
    D = Decimal
    scale = 10**18
    arc = [(scale,scale),(-scale,-scale)]
    for _ in range(13):
        # cos(t/2) is monotone in cos(t) on [0,pi]. Reflect for the far quadrant.
        left = [(isqrt((scale+l)*scale//2),min(scale,isqrt((scale+h)*scale//2)+1)) for l,h in arc]
        arc = left+[(-h,-l) for l,h in left[-2::-1]]
    assert len(arc)==8193
    with localcontext() as ctx:
        ctx.prec = 45
        total = D(0)
        # h is a lower bound since we take the upper cosine. g decreases in h.
        for _,hi in arc[:-1]:
            h = D("4.795")-D("21.459")*hi/scale
            total += -h if h<=1 else -1-h.ln()
        upper = total/8192+D("4.795")/2-D("21.459")*D(".3")
        # 45-digit correctly rounded logarithms and additions, all terms < 32.
        assert upper+D("1e-20")<D(".231").ln()


def certificate():
    # Fixed rounded support; monotone left sums are upper estimates of the constant.
    a,b = 4.795,21.459
    rows = []
    for n in (1024,8192,131072):
        t = np.arange(n+1)*PI/n
        h = a-b*np.cos(t)
        level = np.maximum(1,h)
        g = -np.log(level)-h/level
        upper = np.exp(g[:-1].mean()+.5*a-.3*b)
        lower = np.exp(g[1:].mean()+.5*a-.3*b)
        rows.append(dict(n=n,upper=upper,lower=lower))
    assert upper<.231
    save("pairs-constant",rows)


def upper_bound(success,loss):
    return min(1.,.231*np.exp(8.332*(.8-success)+13.127*(.8-loss)))


def sampling(sharp):
    # Both pair readings are lower bounds on their full probabilities.
    worst = upper_bound(.799-.002,.799-.002)
    assert .31-.002>worst
    risk = 6*np.exp(-2*8_000_000*.0008**2)
    assert risk<.01
    save("pairs-design",[dict(risk=risk,worst=worst,required=.31-.002)])
    rows = []
    for seed,n in ((3119001,800_000),(3119002,8_000_000)):
        rng = np.random.default_rng(seed)
        for model,q in (("limiting",sharp),("switched",.31)):
            rates = [.799,.799,q]
            k = rng.binomial(n,rates)
            lo,hi = binom.interval(1-.01/12,n,rates)
            assert np.all((lo<=k)&(k<=hi))
            S,L,P = k/n
            upper = upper_bound(max(0.,S-.001),max(0.,L-.001))
            for label,p,i,l,h in zip(("plus","dump_minus","first"),rates,k,lo,hi):
                rows.append(dict(seed=seed,n=n,model=model,cell=label,p=p,count=i,other=n-i,
                                 rate=i/n,low=int(l),high=int(h),upper=upper,
                                 reject=int(P-.001>upper) if n==8_000_000 else ""))
    save("pairs-test",rows)


if __name__=="__main__":
    data = samples()
    grid_check(data)
    filters()
    check_constant()
    certificate()
    sampling(data[3]["sharp"])
