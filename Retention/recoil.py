"""31M. Recoil without a frequency law, four-wave exchange and prospective angle checks."""
import numpy as np
from numpy.linalg import norm, svd
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from scipy.stats import binom
from common import save


def event(x, deg):
    """Columns are incoming then outgoing physical momenta, in mc units."""
    t = np.deg2rad(deg)
    ray = np.array([np.cos(t), np.sin(t), 0.])
    pin = np.array([x, 0., 0.])

    def balance(y):
        return 1 + x - y - np.hypot(1., norm(pin-y*ray))

    y = brentq(balance, 0., 1+x, xtol=1e-15)
    recoil = pin-y*ray
    mat = np.array([[x, *pin], [1., 0., 0., 0.], [y, *(y*ray)],
                    [np.hypot(1., norm(recoil)), *recoil]]).T
    return mat


sign = np.array([1., 1., -1., -1.])
orth = np.linalg.qr(np.ones((4, 1)), mode="complete")[0][:, 1:]


def boost(v):
    b = np.array(v)
    gamma = (1-b@b)**(-.5)
    out = np.eye(4)
    out[0, 0] = gamma
    out[0, 1:] = out[1:, 0] = -gamma*b
    out[1:, 1:] += (gamma-1)*np.outer(b, b)/(b@b)
    return out


def infer(t, phi):
    return 1/(np.tan(t/2)*np.tan(phi))-1


def trajectories():
    rows = []
    lor = boost([.31, -.21, .17])
    eta = np.diag([1., -1., -1., -1.])
    for x in (.2, .35, .61):
        for deg in (0, 30, 60, 90, 120, 180, 73, 179.9):
            P = event(x, deg)
            A = P*sign  # synthetic matched phases in the reference calibration
            m2 = np.diag(P.T@eta@P)
            err = max(norm(P@sign), norm(m2-[0, 1, 0, 1]), norm(lor.T@eta@lor-eta))
            alt = x/(1+x*(1-np.cos(np.deg2rad(deg))))
            assert max(err, abs(alt-P[0, 2])) < 1e-9
            collinear = deg in (0, 180)
            rank = 2 if collinear else 3
            assert np.linalg.matrix_rank(A, tol=1e-10) == rank
            assert np.linalg.matrix_rank(lor@A, tol=1e-10) == rank
            gain = svd(A@orth, compute_uv=False)[-1]
            phi = inferred = ""
            if not collinear:
                phi = np.arctan2(-P[2, 3], P[1, 3])
                inferred = infer(np.deg2rad(deg), phi)
                assert abs(inferred-x) < 1e-9
                phi = np.rad2deg(phi)
                for M in (A, lor@A):
                    k = svd(M)[2][-1]
                    assert np.max(abs(k/k.mean()-1)) < 1e-9
            rows.append(dict(x=x, degrees=deg, held=int(x==.61 or deg in (73, 179.9)),
                             scattered=P[0, 2], recoil_kinetic=P[0, 3]-1,
                             energy_formula_error=abs(alt-P[0, 2]), identity_error=err,
                             phi_degrees=phi, inferred=inferred, rank=rank,
                             gain=gain, boosted_gain=svd(lor@A@orth, compute_uv=False)[-1]))
    save("recoil-data", rows)


def controls():
    rows = []
    x = .35
    one = np.ones(4)
    for case, deg, k, n in (
        ("unit", 90, one, one), ("common_gain", 90, 1.18*one, one),
        ("second_harmonic", 90, [2., 1., 1., 1.], [2., 1., 1., 1.]),
        ("uncalibrated_light", 90, [1.05, 1., 1.05, 1.], one),
        ("forward", 0, [1.7, 1., 1.7, 1.], one),
        ("backscatter_variable_clocks", 180, 1/(one+.05*np.array([1., -2*x, -1-2*x, 0.])), one),
    ):
        P = event(x, deg)
        K = P/np.array(k)
        A = K*sign
        weighted, unit = norm(A@n), norm(A@one)
        assert norm(A@k) < 1e-9
        assert (weighted > 1e-9) == (case=="uncalibrated_light")
        assert (unit > 1e-9) == (case in ("uncalibrated_light", "second_harmonic"))
        assert min(k) > 0
        rows.append(dict(case=case, degrees=deg, light_in=k[0], target_in=k[1],
                         light_out=k[2], target_out=k[3], unit_mismatch=unit,
                         weighted_mismatch=weighted, missing_momentum=0.,
                         rest_frequency_ratio=k[1]/k[3]))
    # Keep the matched K, change measured momenta, letting an outside body carry the balance.
    A = event(x, 90)*sign
    k = np.array([1.05, 1., 1.05, 1.])
    rows.append(dict(case="outside_body", degrees=90, light_in=k[0], target_in=k[1],
                     light_out=k[2], target_out=k[3], unit_mismatch=norm(A@one),
                     weighted_mismatch=norm(A@one), missing_momentum=norm(A@k),
                     rest_frequency_ratio=1.))
    assert rows[-1]["missing_momentum"] > .01
    save("recoil-controls", rows)


def rhs(t, z):
    a, b, c, d = z
    return -1j*np.array([b.conjugate()*c*d, a.conjugate()*c*d,
                         a*b*d.conjugate(), a*b*c.conjugate()])


def rk4(z, t, n):
    h = t/n
    for _ in range(n):
        k = rhs(0, z)
        l = rhs(0, z+k*h/2)
        m = rhs(0, z+l*h/2)
        r = rhs(0, z+h*m)
        z = z+h*(k+2*l+2*m+r)/6
    return z


def modes():
    rows = []
    K = event(.35, 90)
    t = 1.4
    for u in np.linspace(0, 1, 101):
        z = np.array([np.sqrt(1-u)]*2+[np.sqrt(u), -1j*np.sqrt(u)])
        I = abs(z)**2
        a = solve_ivp(rhs, (0, t), z, method="DOP853", rtol=1e-12, atol=1e-14)
        assert a.success
        shift = abs(a.y[:, -1])**2-I
        analytic = u/(u+(1-u)*np.exp(-2*t))-u
        assert norm(shift+analytic*sign) < 1e-9
        assert norm(K@shift) < 1e-9
        errors = [norm(abs(rk4(z, t, n))**2-I-shift) for n in (8, 16, 32, 64)]
        assert errors[-1] < 1e-6
        rows.append(dict(seed=u, transfer=shift[2], analytic=analytic,
                         vector_error=norm(K@shift), exact_error=abs(shift[2]-analytic),
                         **{f"rk{n}":e for n,e in zip((8,16,32,64), errors)}))
    save("recoil-modes", rows)

def design():
    ref = .35
    nstar = 8192
    fpr = binom.sf(24, nstar, .001)
    miss = binom.cdf(24, nstar, .01)
    assert fpr < .01 and miss < .05
    # True accepted or reported angle is in [60,120], allow errors on both sides.
    width = .0005
    philo = np.arctan(1/np.tan(np.pi/3+width/2)/(1+ref*1.05))-width
    phihi = np.arctan(1/np.tan(np.pi/6-width/2)/(1+ref))+width
    dlog = 1/np.sin(np.pi/3-width)+max(2/np.sin(2*philo), 2/np.sin(2*phihi))
    dx = (1+ref*1.05)*np.expm1(dlog*width)
    assert dx < .0028
    null_max = (dx/ref+.002)/.998
    alt_min = (.05-dx/ref-.002)/1.002
    assert null_max < .025 < alt_min
    save("recoil-design", [dict(false_reject=fpr, miss=miss, angle_dx=dx,
                                 max_null=null_max, min_alternative=alt_min)])
    rows = []
    # Two independent runs. Pair null and alternative readouts within each run.
    for n, seed in [(nstar, 3113001), (4*nstar, 3113002)]:
        rng = np.random.default_rng(seed)
        clean = rng.random(n) < .012
        count = int(clean.sum())
        bounds = binom.interval(1-.01/2, n, .012)
        assert bounds[0] <= count <= bounds[1]
        t0 = rng.uniform(65., 115., count)
        e = rng.uniform(-width, width, size=(2, count))
        for factor in (1., 1.05):
            kicks = np.stack([event(ref*factor, deg)[:, 3] for deg in t0])
            phi = np.arctan2(-kicks[:, 2], kicks[:, 1])+e[1]
            theta = np.deg2rad(t0)+e[0]
            detected = ((theta>=np.pi/3)&(theta<=2*np.pi/3)&(phi>0)&(phi<np.pi/2))
            measured = infer(theta, phi)
            assert np.max(abs(measured-ref*factor)) <= dx
            for kind, reference in ([("null", ref)] if factor==1 else
                                     [("shift", ref), ("shared_error", ref*factor)]):
                flags = int((detected & (abs(measured/reference-1)>.025)).sum())
                assert flags == (count if kind=="shift" else 0)
                rows.append(dict(seed=seed, n=n, case=kind, reference=reference, missing=n-count,
                                 ambiguous=0, rejected_geometry=count-int(detected.sum()),
                                 complete=count, flags=flags, rate=flags/n,
                                 clean_low=int(bounds[0]), clean_high=int(bounds[1]),
                                 mean_inferred=np.mean(measured)))
    save("recoil-test", rows)


if __name__=="__main__":
    trajectories()
    controls()
    modes()
    design()
