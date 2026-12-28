"""31I. Two timelike spherical absorbers in ingoing null dust, G=c=1."""
import numpy as np
from scipy.integrate import solve_ivp, cumulative_simpson
from scipy.stats import norm
from common import save

A, B, OBS = 6., 10., 14.
MI, MO, DM = .4, .9, .12


def profile(v, duration):
    x = v/duration
    return MO+DM*x*x*(3-2*x), 6*DM*x*(1-x)/duration


def fraction(v, a):
    return .5+.4*np.sin(2*np.pi*v/40.) if a == "variable" else 0.*v+float(a)


def k(m, r):
    return np.sqrt(1.-2*m/r)


def trajectory(a, duration, n):
    # Drive the evolution by matching transmitted flux as measured at B.
    # State = gap mass, gap advanced time, proper times at A, B and OBS.
    def rhs(v, y):
        m, power = profile(v, duration)
        q = k(m,B)
        wprime = q/k(y[0],B)
        transmitted = (1.-fraction(v,a))*power/q**2
        inner_power = transmitted*k(y[0],B)**2
        return [inner_power*wprime, wprime, k(y[0],A)*wprime, q, k(m,OBS)]
    v = np.linspace(0.,duration,n+1)
    sol = solve_ivp(rhs, (0.,duration), [MI,0.,0.,0.,0.], method="DOP853",
                    t_eval=v, rtol=3e-14, atol=1e-14, max_step=duration/32.)
    assert sol.success
    h, w, ta, tb, to = sol.y
    m, power = profile(v,duration)
    q, b, c = k(m,B), k(h,B), k(h,A)
    fr = fraction(v,a)
    lp = power/q**2
    lm = lp*(1-fr)
    la = lm*(b/c)**2
    E, I = B*(b-q), A*(1-c)
    pB = stress(q, b, lp, lm)
    pA = stress(c, 1., la, 0.)
    # Independent local energy integral at B and implied mass of the gap.
    absorbed = cumulative_simpson(fr*power/q, x=v, initial=0.)
    by_energy = B/2*(1-(q+(E[0]+absorbed)/B)**2)
    if a != "variable":
        closed = a*B*(q[0]-q)
        assert np.max(abs(closed-(E-E[0]))) < 1e-9
    return dict(v=v,w=w,ta=ta,tb=tb,to=to,h=h,m=m,power=power,
                q=q,b=b,c=c,lp=lp,lm=lm,la=la,E=E,I=I,pB=pB,pA=pA,
                integral_error=h-by_energy,sh=lm*b**2)


def stress(outside, inside, lp, lm):
    # Tangential pressure divided by surface energy density.
    return ((outside+1/outside-inside-1/inside)/2+lp/outside-lm/inside)/(
        2*(inside-outside))


def junction_geom(r, mass, dmass, step):
    # Independent calculation from the 4-metric in ingoing coordinates.
    # Centered derivative along v uses the local mass tangent only.
    def metric(d):
        v,rad,t,_ = d+[0.,r,np.pi/2,0.]
        return np.array([[-1+2*(mass+v*dmass)/rad,1.,0.,0.],
                         [1.,0.,0.,0.],[0.,0.,rad**2,0.],
                         [0.,0.,0.,rad**2*np.sin(t)**2]])
    g = metric(np.zeros(4))
    dg = np.array([(metric(d)-metric(-d))/(2*step) for d in step*np.eye(4)])
    # Gamma^r_{aa} at the fixed-radius worldtube
    gamma = [np.linalg.inv(g)[1]@(dg[j,:,j]-.5*dg[:,j,j]) for j in (0,2)]
    return np.array([gamma[0]/(-g[0,0])**1.5, -gamma[1]/(np.sqrt(-g[0,0])*r*r)])


def checked_ratio(radius, outer, inner, step):
    t, x = junction_geom(radius,*outer,step)-junction_geom(radius,*inner,step)
    return -(t+x)/(2*x)


def refinement(a):
    out = []
    for n, step in ((128,.04),(512,.01),(2048,.0025),(8192,.000625)):
        d = trajectory(a,40.,n)
        def diff(what, time):
            return np.gradient(d[what], d[time], edge_order=2)
        e1 = np.max(abs(diff("E","tb")-(d["lp"]-d["lm"])))
        e2 = np.max(abs(diff("I","ta")-d["la"]))
        e3 = np.max(abs(diff("w","v")-d["q"]/d["b"]))
        e4 = np.max(abs(d["integral_error"]))
        err = []
        for j in range(0,n+1,n//32):
            o = d["m"][j], d["power"][j]
            i = d["h"][j], d["sh"][j]
            err += [abs(checked_ratio(B,o,i,step)-d["pB"][j]),
                    abs(checked_ratio(A,i,(0.,0.),step)-d["pA"][j])]
        if n == 8192:
            assert max(e1,e2,e3,max(err)) < 1e-6 and e4 < 1e-9
        out.append(dict(fraction=a, intervals=n, metric_step=step, outer_balance=e1,
                        inner_balance=e2, time_match=e3, gap_mass=e4, stress=max(err)))
    return out

def forecast():
    summaries, scans, checks, outcomes = [], [], [], {}
    for dur in (40.,80.,.1):
        for a in (0.,.25,.5,.73,.97,1.,"variable"):
            if a == "variable" and dur != 40.:
                continue
            d = trajectory(a,dur,2048)
            maxB, maxA = max(abs(d["pB"])), max(abs(d["pA"]))
            dec = max(maxB,maxA) <= 1.
            assert dec == (dur >= 40.)
            ratio = d["c"][-1]/d["b"][-1]
            dh = d["h"][-1]-MI
            outer = d["E"][-1]-d["E"][0]
            inner = d["I"][-1]-d["I"][0]
            # Exact reverse inference from the central-to-outer rate.
            inferred = (1-ratio**2)/(2*(1/A-ratio**2/B))
            assert abs(inferred-d["h"][-1]) < 1e-9
            summaries.append(dict(duration=dur, outer_fraction=a, final_gap=d["h"][-1],
                gain_outer=outer, gain_inner=inner, naive_excess=outer+inner-DM,
                outer_mass_jump_change=DM-dh, max_pressure_ratio_outer=maxB,
                max_pressure_ratio_inner=maxA, admissible=int(dec),
                rate_core_to_outer=ratio, gap_inferred=inferred,
                held_B_jump_same_v=max(abs(d["q"]-d["b"]))))
            if dur != 40.:
                continue
            outcomes[a] = ratio
            for j in range(0,2049,8):
                scans.append(dict(outer_fraction=a, **{key:val[j] for key,val in d.items()
                         if key not in ("integral_error","sh")},
                         outside_curvature=48*d["m"][j]**2/OBS**6,
                         probe_rate=k(d["m"][j],OBS)))
            checks.extend(refinement(a))
    save("shell-data",summaries)
    save("shell-scan",scans)
    save("shell-refine",checks)
    return outcomes[1.]-outcomes[0.]


def trials(signal):
    rows = []
    sigma, bias, threshold = .008, .001, .005
    for n, seed in ((128,3109001),(512,3109002)):
        rng = np.random.default_rng(seed)
        se = sigma*np.sqrt(2/n)
        for name, mean in (("null",bias),("shift",signal-bias)):
            errors = rng.normal(0., sigma, (2,n))
            obs = mean+errors[0].mean()-errors[1].mean()
            prob = norm.sf(abs(mean-threshold)/se)
            assert (mean > threshold) == (name == "shift")
            assert prob < (.01 if name == "null" else .05)
            assert abs(obs-mean) <= norm.isf(.01/8)*se
            rows.append(dict(n=n, seed=seed, case=name, geometric_signal=signal,
                             adverse_mean=mean, se=se, contrast=obs, error_prob=prob))
    save("shell-test",rows)


if __name__ == "__main__":
    trials(forecast())
