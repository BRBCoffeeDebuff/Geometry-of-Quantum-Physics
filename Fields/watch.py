"""QND confidence clocks. Time unit is one off-diagonal decay time."""
from math import asin, atanh, ceil, cosh, erf, exp, floor, log, pi, sqrt, tanh
import numpy as np
from scipy.integrate import quad
from scipy.linalg import expm, solve_banded, block_diag
from scipy.special import ndtr
from regions import save

CASES = ((.75,.1,.5),(.5,.01,1.),(.7,.05,.2))
SEED, LAUNCHES = 261500, 80000


def coordinate(p):
    return atanh(2*p-1)


def first(p,eps,t,terms=100):
    """Cumulative lower and upper exits and survival, no sampling."""
    assert 0 < eps < p < 1-eps < 1
    a,x = coordinate(1-eps),coordinate(p)
    u = (p-eps)/(1-2*eps)
    mean = (a*tanh(a)-x*tanh(x))/2
    if t<=0:
        return np.array([0.,0.,1.]), mean
    n = np.arange(1,terms+1)
    k = pi*n/(2*a)
    y = (cosh(a)/(a*cosh(x)))*np.sin(k*(x+a))*k/(1+k*k)*np.exp(-t*(1+k*k))
    lo = 1-u-y.sum()
    hi = u-(y[::2].sum()-y[1::2].sum())
    live = 2*y[::2].sum()
    assert abs(lo+hi+live-1)<1.e-10 and min(lo,hi,live)>-1.e-10
    return np.array([lo,hi,live]),mean


def shifted(p,low,high,t):
    """Continuum diagnostic at the actual, possibly asymmetric lattice endpoints."""
    x = coordinate(p)
    length = high-low
    n = np.arange(1,201)
    k = pi*n/length
    y = (2/(length*cosh(x)))*np.sin(k*(x-low))*k/(1+k*k)*np.exp(-t*(1+k*k))
    u = (2*p-1-tanh(low))/(tanh(high)-tanh(low))
    bottom = 1-u-cosh(low)*y.sum()
    top = u-cosh(high)*(y[::2].sum()-y[1::2].sum())
    mean = ((1-u)*low*tanh(low)+u*high*tanh(high)-x*tanh(x))/2
    return np.array([bottom,top,1-top-bottom]),mean


def probe(h):
    """System controls two real rotations on a fresh probe in its first basis state."""
    phi = .5*asin(tanh(h))
    j = np.array([[0.,-1.],[1.,0.]])
    gate = expm(block_diag((pi/4-phi)*j,(pi/4+phi)*j))
    w = gate[:,[0,2]].reshape(2,2,2)  # path, probe, input
    gain = sum(m[0,0]*np.conj(m[1,1]) for m in w.transpose(1,0,2))
    y = np.array([[1.,-1j],[1.,1j]])/sqrt(2)
    erase = np.einsum("ab,ibk->aik",y,w)
    flat_err = np.max(abs(abs(erase[:,[0,1],[0,1]])**2-.5))
    gain_alt = sum(m[0,0]*m[1,1].conj() for m in erase)
    assert max(abs(gain-1/cosh(h)),flat_err,abs(gain_alt-gain))<1.e-12
    return w.transpose(1,0,2),float(gain),float(flat_err)


def probe_tree(p,h,depth):
    # Explicit two-component wave states on every branch, no posterior updates.
    operators,gain,flat_err = probe(h)
    psi0 = np.array([sqrt(p),sqrt(1-p)])
    paths = psi0[:,None]
    for _ in range(depth):
        paths = np.hstack([op@paths for op in operators])
    prob = np.sum(abs(paths)**2,axis=0)
    rho = paths@paths.T
    posterior = paths[0]**2/prob
    d = depth-2*np.array([i.bit_count() for i in range(2**depth)])
    check = .5+.5*np.tanh(coordinate(p)+d*h)
    independent = p*(operators[0,0,0]**2)**((depth+d)//2)*(operators[1,0,0]**2)**((depth-d)//2)
    independent += (1-p)*(operators[0,1,1]**2)**((depth+d)//2)*(operators[1,1,1]**2)**((depth-d)//2)
    worst = max(abs(prob.sum()-1),abs(rho[0,0]-p),abs(rho[0,1]/np.prod(psi0)-gain**depth),
                np.max(abs(posterior-check)),np.max(abs(prob-independent)))
    assert worst<1.e-10
    return dict(prior=p,step=h,depth=depth,total_norm=prob.sum(),reduced_p=rho[0,0],
                unread_coherence=rho[0,1]/np.prod(psi0),phase_readout_bias=flat_err,
                max_error=worst,fair_record_mean_p=posterior.mean())


def chain(p,eps,t,j,sample=False):
    """Two independent path occupation masses. With sampling, propagate integer counts."""
    a,x = coordinate(1-eps),coordinate(p)
    h = a/j
    op,gain,_ = probe(h)
    dt = -log(gain)
    # The first lattice point outside each confidence boundary is absorbing.
    left = ceil((a+x)/h-1e-10)
    right = ceil((a-x)/h-1e-10)
    n = left+right-1
    ntime = floor(t/dt)
    steps = np.arange(-left+1,right)
    inc = np.diag(op[0])**2
    dec = np.diag(op[1])**2
    inc /= inc+dec
    down = 1-inc
    rng = np.random.default_rng(SEED)
    mass = np.zeros((2,n),dtype=int if sample else float)
    first_count = int(rng.binomial(LAUNCHES,p)) if sample else p
    total = LAUNCHES if sample else 1.
    mass[:,left-1] = (first_count,total-first_count)
    done = np.zeros((2,2),dtype=mass.dtype)
    for _ in range(ntime):
        up = rng.binomial(mass,inc[:,None]) if sample else mass*inc[:,None]
        low = mass-up
        done[0] += low[:,0]
        done[1] += up[:,-1]
        mass.fill(0)
        mass[:,1:] = up[:,:-1]
        mass[:,:-1] += low[:,1:]
    outcomes = np.r_[done.sum(axis=1),mass.sum()]/total
    assert abs(sum(outcomes)-1)<1.e-10
    # Separate backward equations for exact mean stopping time and eventual upper hit.
    m,win = 0.,0.
    for w,q in zip((p,1-p),inc):
        band = np.array([-q*np.ones(n),np.ones(n),-(1-q)*np.ones(n)])
        rhs = np.zeros((n,2))
        rhs[:,0] = dt
        rhs[-1,1] = q
        time,high = solve_banded((1,1),band,rhs)[left-1]
        m += w*time
        win += w*high
    xl,xu = x-h*left,x+h*right
    pl,pu = .5+.5*tanh(xl),.5+.5*tanh(xu)
    assert abs(win-(p-pl)/(pu-pl))<1.e-10
    ref,mean = first(p,eps,t)
    adjusted,_ = first(p,eps,ntime*dt)
    shifted_cdf,shifted_mean = shifted(p,xl,xu,ntime*dt)
    assert np.max(abs(ref-first(p,eps,t,200)[0]))<1.e-10
    return dict(p=p,epsilon=eps,t=t,half_steps=j,dt=dt,end=ntime*dt,low_at=pl,high_at=pu,
                low=outcomes[0],high=outcomes[1],unfinished=outcomes[2],
                incorrect_so_far=(done[0,0]+done[1,1])/total,
                upper_eventually=win,mean_t=m,ref_low=ref[0],ref_high=ref[1],ref_open=ref[2],
                ref_mean=mean,grid_shift=max(abs(ref-adjusted)),max_cdf_error=max(abs(ref-outcomes)),
                mean_error=abs(mean-m),boundary_shift=max(abs(shifted_cdf-adjusted)),
                cdf_at_actual_grid_error=max(abs(shifted_cdf-outcomes)),
                mean_at_actual_grid_error=abs(shifted_mean-m),draws=LAUNCHES if sample else 0)


def alternative(p,eps,t):
    # The same exp(-t) off-diagonal decay for all four unread channels.
    q = erf(sqrt(t))
    probe_gap = sqrt(1-exp(-2*t))
    jump = 1-exp(-t)
    for x in (q,probe_gap,jump):
        assert 0<x<1
    return dict(p=p,epsilon=eps,t=t,coherence=exp(-t),optimal_diffusive=q,
                single_probe=probe_gap,projective_jump=jump,phase_only=0.,
                upper_if_stopped=(p-eps)/(1-2*eps),limit_monitor=p,
                angle_diffusion=2*asin(sqrt(p))/pi,fair_signal_limit_in_law=.5,
                probability_of_change_from_first_choice=eps)


def audit():
    rows = []
    for p,eps,t in CASES:
        ref,mean = first(p,eps,t)
        # Integrate the survival probability. The omitted 0<t<cutoff range contributes
        # cutoff to within the Brownian reflection bound for these priors and limits.
        cutoff = .001
        a,x = coordinate(1-eps),coordinate(p)
        early = 4*ndtr(-(a-abs(x)-2*cutoff)/sqrt(2*cutoff))
        value,err = quad(lambda u:first(p,eps,u,400)[0][2],cutoff,np.inf,
                         epsabs=2e-12,epsrel=2e-12)
        assert early<1.e-10 and abs(cutoff+value-mean)<1.e-10
        rows.append(dict(p=p,epsilon=eps,mean=mean,integrated= cutoff+value,
                         integration_est=err,early_exit_bound=early))
    return rows


if __name__=="__main__":
    trees = [probe_tree(p,h,depth) for p,_,_ in CASES
             for h,depth in ((.5,5),(.15,12))]
    save("watch-tree",trees)
    data = [chain(*case,j) for case in CASES for j in (8,16,32,64,128)]
    save("watch-chain",data)
    saves = [alternative(*case) for case in CASES]
    save("watch-control",saves)
    save("watch-quadrature",audit())
    run = chain(*CASES[0],32,sample=True)
    trial = [dict(event=tag,seed=SEED,draws=LAUNCHES,count=round(LAUNCHES*run[tag]),
             estimate=run[tag],chain=data[2][tag],standard_error=sqrt(data[2][tag]*(1-data[2][tag])/LAUNCHES))
             for tag in ("low","high","unfinished","incorrect_so_far")]
    save("watch-sample",trial)
    for k in (4,9,14):
        print(data[k])
    print("Sufficient N for 5 point gap",floor(log(400)/(2*(.05/4-.002)**2))+1)
    assert max(max(row["max_cdf_error"],row["mean_error"]) for row in (data[4],data[9]))<.001
