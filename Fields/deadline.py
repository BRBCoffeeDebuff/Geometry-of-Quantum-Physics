"""Unobserved schedules and restart experiments, in launch decay times."""
from math import exp, log, gamma, sqrt, floor
import numpy as np
from scipy.integrate import quad
from scipy.special import gammainc, gammaincc, exp1
from regions import save

ALPHAS = (1.,.5,.125)
CAPS = (4.,16.,64.,256.)
TIMES = ((1.,1.),(.25,.2),(.5,1.5),(2.,.5))
SEED,N = 261600,100000
H = np.array([[1.,1.],[1.,-1.]])/sqrt(2)


def clock(d,t,a,cap):
    start = max(0.,d-a/cap)
    return a*log(d/(d-min(start,t)))+cap*max(0.,min(t,d)-start)


def single(d,s,h,a,cap=None):
    if d<=s:
        return 1.
    if cap is None:
        return max(0.,1-h/(d-s))**a
    return exp(-clock(d,s+h,a,cap)+clock(d,s,a,cap))


def mix(s,h,a,cap=None,tol=1.e-12):
    # Split intervals where a cutoff or the deadline moves past a measurement.
    nodes = [0.,s,s+h]
    if cap is not None:
        nodes.extend([u+a/cap for u in nodes])
    nodes = sorted(set(nodes+[np.inf]))
    y,err = 0.,0.
    def density(d):
        return single(d,s,h,a,cap)*(d**a)*exp(-d)/gamma(a+1)
    for l,r in zip(nodes,nodes[1:]):
        v,e = quad(density,l,r,epsabs=tol,epsrel=tol,limit=250)
        y += v
        err += e
    return y,err


def reset_formula(s,h):
    return 1-(1+s)*exp(-s)+exp(-s)*((1+s)*exp(-h)-s*h*exp1(h))


def smooth(s,h):
    c = lambda v:.8*(1-exp(-v))
    avg = sum((1+i*c(s+h))/(1+i*c(s)) for i in (-1,1))/2
    return exp(-h)*avg


def matrix_port(v):
    # Two possible paths write probe states of overlap v. Trace the probe out.
    probe = np.array([[1.,0.],[v,sqrt(max(0.,1-v*v))]])/sqrt(2)
    rho = probe@probe.T
    read = H@rho@H.T
    assert abs(read.trace()-1)<1.e-12 and abs(read[0,0]-(1+v)/2)<1.e-12
    return read[0,0]


def controls():
    rows = []
    for s,h in TIMES:
        for a in ALPHAS:
            for cap in (None,)+CAPS:
                y,_ = mix(s,h,a,cap,tol=1.e-8)
                r,err = mix(s,h,a,cap)
                fresh,_ = mix(0.,h,a,cap)
                full,_ = mix(0.,s+h,a,cap)
                bound = 0. if cap is None else exp(-a)*(a/cap)**a/gamma(1+a)
                assert -1.e-9<fresh-exp(-h)<bound+1.e-9
                assert -1.e-9<full-exp(-s-h)<bound+1.e-9
                exact = reset_formula(s,h) if a==1 and cap is None else None
                if exact is not None:
                    assert abs(r-exact)<1.e-9
                rows.append(dict(s=s,h=h,power=a,cap=cap,from_launch=full,fresh=fresh,
                        restart=r,closed=exact,port_fresh=matrix_port(fresh),
                        port_restart=matrix_port(r),port_gap=matrix_port(r)-matrix_port(fresh),
                        launch_gap=full-exp(-s-h),launch_error_limit=bound,
                        quadrature_change=abs(y-r),quadrature_error_estimate=err,
                        smooth_restart=smooth(s,h),smooth_fresh=smooth(0.,h)))
    return rows


def grid_test():
    data = []
    for cells in (1,2,4,16,64):
        h = 1/cells
        for a in ALPHAS+(.01,.0001):
            survival = gammaincc(1+a,h)**cells
            z = mix(0,h,a)[0]**cells
            assert abs(z-exp(-1))<1.e-9
            assert 1-survival <= 1-z+1.e-9
            data.append(dict(cells=cells,power=a,grid_coherence=z,
                             certain_probability=1-survival,
                             bound=1-exp(-1),restart_midcell=mix(h/2,h/2,a)[0],
                             ordinary_midcell=exp(-h/2)))
    return data


def draw(s,h,rng):
    # Two independent exponential waiting times generate the primary random deadline.
    d = rng.exponential(size=N)+rng.exponential(size=N)
    z = np.ones(N)
    idx = d>s
    z[idx] = np.maximum(0.,(d[idx]-s-h)/(d[idx]-s))
    # Construct outgoing port probabilities from two amplitudes and tracing the probe.
    plus = ((1+z)**2+(1-z*z))/4
    y = rng.random(N)<plus
    return dict(wait=s,duration=h,seed=SEED,launches=N,hits=int(y.sum()),rate=y.mean(),
                conditional_average=plus.mean(),prediction=matrix_port(reset_formula(s,h)),
                expired_at_start=int((d<=s).sum()),expired_during=int(((d>s)&(d<=s+h)).sum()))


def design():
    rng = np.random.default_rng(SEED)
    fresh = draw(0.,1.,rng)
    old = draw(1.,1.,rng)
    save("deadline-rates",[fresh,old])
    g = old["prediction"]-fresh["prediction"]
    data = old["rate"]-fresh["rate"]
    bias = .002
    width = 2*(sqrt(log(400)/(2*N))+bias)
    return [dict(prediction=g,estimate=data,radius=width,lower=data-width,upper=data+width,
                 sufficient_n=floor(log(400)/(2*(g/4-bias)**2))+1)]


def calibration():
    # All restart intervals on the grid have exactly the nominal coherence.
    rows = []
    for cells in (4,16,64,256,1024,4096):
        for allowance in (0.,.00001):
            step=1/cells
            k=4*step
            cost = cells*k/(-np.expm1(-k))*(-np.expm1(-step)+allowance)
            defect = cost-1+exp(1)*allowance
            for gap in (.25,.5):
                rows.append(dict(cap=4.,cells=cells,per_read_error=allowance,
                             budget_upper=cost,absolute_gap=gap,
                             tail_bound=min(1.,defect/(gap+np.expm1(-gap)))))
    return rows


if __name__=="__main__":
    rows = controls()
    save("deadline-controls",rows)
    save("deadline-grid",grid_test())
    save("deadline-calibration",calibration())
    result = design()
    save("deadline-test",result)
    print("primary",rows[0],result)
    print("Quadrature refinement and error",max(r["quadrature_change"] for r in rows),
          max(r["quadrature_error_estimate"] for r in rows))
