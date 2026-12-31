"""43M. Energy controls on particle counts for a fixed external clock."""
from math import pi, exp, log, sqrt, ceil
import numpy as np
from common import save
from twodrives import rot, x, y
from foldcopies import observables
from foldbound import variance


def bound(delta, copies, folded, q=2, d=1):
    e = sqrt(2*delta/(1+sqrt(1-delta/2)))
    return (2+sqrt(2))*sqrt(12*copies*e)*sqrt(2*q)*(sqrt(folded)+d*sqrt(copies))


def probs(ev):
    p = np.array([1.])
    for t in ev:
        p = np.convolve(p,[1-t,t])
    return p


def energy(u):
    k = np.fft.fftfreq(len(u),1/len(u))
    return .5*(k**2)@np.sum(abs(np.fft.ifft(u,axis=0))**2,axis=(1,2))


def trial(a,c,n=4096,d=128,two=False,amp=2.):
    t = np.arange(n)*2*pi/n
    z = np.exp(-1j*t)
    psi = t+c*(np.sin(2*t)-2*np.sin(t))
    b = np.exp(-1j*psi)
    B = (b-a)/(1-a*b)
    k = np.fft.fftfreq(n,1/n)
    delta = -2*k[k<0] @ abs(np.fft.ifft(B)[k<0])**2
    f, g = amp*((z+a)/(1+a*z)).real, amp*((B+a)/(1+a*B)).real
    def sample(h):
        U = rot(x,h)
        if two:
            U = rot(y,-h)@U
        E = energy(U)
        if d == 0:
            return np.zeros(1), exp(-variance(h)), E, np.nan
        spec, blank, e = observables(U,d)
        return probs(spec), blank, E, abs(E-e)
    p,p0,e,ep = sample(f)
    q,q0,F,eq = sample(g)
    tv = .5*np.sum(abs(p-q)) if d else np.nan
    err = max(abs(p0-exp(-variance(f))), abs(q0-exp(-variance(g)))) if not two else np.nan
    up = bound(delta,e,F)
    return dict(a=a,c=c,grid=n,depth=d,axes=1+int(two),amplitude=amp,delta=delta,
                template_energy=e,folded_energy=F,copy=p0,folded=q0,blank_error=abs(p0-q0),
                count_tv=tv,raw_bound=up,prob_error=err,energy_error=max(ep,eq))


def main():
    rows = [trial(.9,c,d=320,two=pair) for c in (.25,-.10) for pair in (False,True)]
    save("foldenergy-data",rows)
    print("primary",rows[0], "product",rows[1])
    conv = [trial(.9,.25,n=n,d=96) for n in (192,224,256,384,512,1024,2048)]
    conv += [trial(.9,.25,d=d) for d in (16,32,64,96,128,192,256)]
    conv += [trial(.9,.25,d=256,two=True)]
    save("foldenergy-resolution",conv)
    assert max(r["prob_error"] for r in rows if r["axes"]==1) < 1e-7
    assert abs(rows[1]["count_tv"]-conv[-1]["count_tv"]) < 1e-7
    cap = [trial(a,.25,n=32768,d=0) for a in (0.,.25,.5,.75,.9,.95,.975,.99,.995,.997)]
    assert all(abs(r["copy"]-exp(-.5)) < 1e-7 for r in cap)
    save("foldenergy-collapse",cap)
    finite = [trial(0.,c,n=256,d=32,two=True,amp=.2)
              for c in np.geomspace(1e-6,.2,20)]
    assert all(r["count_tv"] <= r["raw_bound"]+1e-10 for r in finite)
    save("foldenergy-finite",finite)
    step = []
    for lam in (.25,.125,.0625,.03125,.015625,.0078125):
        # Analytic certificate at log widths too small for a uniform FFT grid.
        C = 20
        logeta = -C/lam
        L = .2*lam
        lower = lam/pi*(2*np.logaddexp(logeta,log(L))-log(4*L)-logeta)
        step.append(dict(scale=lam,log_width=logeta,A_floor=lower,blank_ceiling=exp(-lower/(8*pi)),
                         log_energy_floor=log(lam/(16*pi))-logeta))
    save("foldenergy-step",step)
    gap = rows[0]["blank_error"]
    stats = []
    for ratio in (0.,.05,.1,.2):
        h = (.5-ratio)*gap
        n = ceil(log(100)/(2*h*h))
        stats.append(dict(bias=ratio*gap,shots=n,threshold=(rows[0]["copy"]+rows[0]["folded"])/2,
                          tail=exp(-2*n*h*h)))
    save("foldenergy-sampling",stats)
    print(stats[2])


if __name__ == "__main__":
    main()
