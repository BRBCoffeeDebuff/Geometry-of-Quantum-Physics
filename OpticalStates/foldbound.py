"""43L. Measure the cost gap and a count without constructing the repair."""
from math import pi, exp, log, sqrt, ceil
import numpy as np
from common import save
from foldcopies import observables
from twodrives import x, y, rot


def variance(trace):
    p = np.fft.fftfreq(len(trace),1/len(trace))
    return .5*p[p>0] @ abs(np.fft.ifft(trace)[p>0])**2


def experiment(d,m,c,n=4096,depth=0,two=False):
    t = np.arange(n)*2*pi/n
    phase = d*t+c/m*np.sin(2*d*m*t)
    b = np.exp(-1j*phase)
    k = np.fft.fftfreq(n, 1/n)
    excess = -2*k[k<0] @ abs(np.fft.ifft(b)[k<0])**2
    amp = 2/sqrt(d*m)
    template, folded = amp*np.cos(m*t), amp*np.cos(m*phase)
    rate = amp*m/sqrt(2)*(2 if two else 1)
    copy_prob, prob = exp(-d*variance(template)),exp(-variance(folded))
    numeric, error, copy_check = np.nan, np.nan, np.nan
    if depth:
        def blank(f):
            U = rot(x,f)
            if two:
                U = rot(y,-f)@U
            return observables(U,depth)[1]
        numeric, copy_check = blank(folded), blank(template)**d
        if two:
            prob, copy_prob = numeric, copy_check
        else:
            error = max(abs(prob-numeric),abs(copy_prob-copy_check))
    gap = abs(copy_prob-prob)
    bound = min(1.,rate*sqrt(excess/(1+sqrt(1-excess/2))))
    return dict(degree=d, harmonic=m, warp=c, grid=n, depth=depth, axes=1+int(two),
                cost_gap=excess, lipschitz=rate, copy_blank=copy_prob, folded_blank=prob,
                direct=numeric, direct_copies=copy_check, discrepancy=gap, bound=bound,
                false_bound=sqrt(excess), err=error)


def main():
    tests = [experiment(d,m,c,depth=12*d*m,two=flag)
             for d,m,c in [(2,1,.35),(2,8,.35),(3,2,-.22)] for flag in (False,True)]
    save("foldbound-data",tests)
    assert all(r["discrepancy"] <= r["bound"]+1e-10 for r in tests)
    assert max(r["err"] for r in tests if r["axes"]==1) < 1e-8
    fixed = [experiment(2,1,c,n=1024,depth=32) for c in np.geomspace(.0001,.4,31)]
    assert max(r["err"] for r in fixed) < 1e-8
    save("foldbound-fixed",fixed)
    fast = [experiment(2,m,.35,n=max(2048,128*m)) for m in (1,2,4,8,16,32,64,128,256,512,1024)]
    assert fast[-1]["discrepancy"] > fast[-1]["false_bound"]
    save("foldbound-fast",fast)
    conv = [experiment(2,8,.35,n=n,depth=128) for n in (256,272,304,384,512,1024,2048)]
    conv += [experiment(2,8,.35,n=2048,depth=d) for d in (12,24,48,96,128,192,256)]
    assert conv[-1]["err"] < 1e-8
    save("foldbound-resolution",conv)
    more = [experiment(2,8,.35,n=2048,depth=d,two=True) for d in (64,128,192,256)]
    assert abs(more[-1]["folded_blank"]-more[-2]["folded_blank"])<1e-8
    save("foldbound-product",more)
    primary = tests[2]
    gap = primary["discrepancy"]
    budget=[]
    for frac in (0.,.05,.1,.2):
        delta = gap*(.5-frac)
        size = ceil(log(100)/(2*delta**2))
        budget.append(dict(bias=gap*frac, samples=size, tail=exp(-2*size*delta**2),
                           threshold=(primary["folded_blank"]+primary["copy_blank"])/2))
    save("foldbound-sampling",budget)
    print(primary, budget[2], fast[-1])


if __name__ == "__main__":
    main()
