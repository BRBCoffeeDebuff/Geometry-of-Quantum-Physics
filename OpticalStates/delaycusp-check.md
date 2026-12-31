# Surface, spectrum and a finite-angle test

[Reader](delaycusp.md) · [Proof](delaycusp-proof.md) · [Protocol and literature](delaycusp-protocol.md) · [1,158 rows](delaycusp-data.csv) · [Code](delaycusp.py) · [Plot](delaycusp_plot.py)

Run from OpticalStates with Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8 under the [recorded environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B delaycusp.py
OPENBLAS_NUM_THREADS=1 python3 -B delaycusp_plot.py
~~~

## Numerics

For $N$ angular samples the discrete Fourier coefficients give $B_N=\sum |k|\|F_k\|^2$ and $J_N=\sum k^2\|F_k\|^2$ with frequencies folded at Nyquist. The finite double sum with the equal-point term omitted equals $B_N-J_N/N$. For each Fourier mode this follows by summing the squared geometric series on the roots of unity, then removing the coincident term. The code sums all angular differences directly through 512 points and uses circular autocorrelation above that. The latter is a numerical identity check, not an independent transform. The two finest estimates are within 1%. Quadrature agreement does not bound the continuum tail by itself. Convergence at the cusp follows from the local integral in the proof.

| Grid | Pair surface | Pair squared derivative | Two-outcome surface |
|---:|---:|---:|---:|
| 64 | 0.193674 | 0.834100 | 0.012607 |
| 65,536 | 0.178081 | 1.484283 | 0.008488 |
| 131,072 | 0.178070 | 1.547982 | 0.008486 |

The spectral tests integrate the exponential spectrum numerically and compare with its analytic shift formula. A second integral in delay recovers energy from this formula, compared with an independent spectral energy integral. For the infinite-energy control the weighted cosine integral is checked for shifts at least 0.005, with smaller values computed analytically. The time scales 0.35 and 2.7 are held out from the unit-scale picture. Maximum recorded discrepancy below $4.84\times10^{-12}$ at tolerance $10^{-7}$. These calculations are deterministic. At scale one over the interval from $0.25/2^{24}$ to $0.25$ the integrated requirement for $t=0.10$ is 0.30534 in energy units. The finite pulse supplies 0.15596 in that interval. The heavy-tail control supplies 10.5141. The comparison uses $\Gamma=\kappa=1$ in the selected inverse-action and time units.

## One finite test, conditional on the calibrations

Fix the exponential action spectrum of total one and $u=1$ in pulse time units. Encode $\theta=0.01$ rad by a delay of 0.01 time units. Independently randomize the ordered pair uniformly over twelve choices on every launch. Predeclare their mean as the only primary outcome. Read all ports and score either rotated meter receiving both units. A dark input subtraction, a click threshold or a postselected coincidence fraction would change the observable.

The hypothesis of calibrated squared-distance sensitivity with $\Gamma=1$ gives $p\le0.000199981$. In contrast the conditional lower requirement of [58B](fouronly-proof.md) at $t\ge0.10$ is $q\ge0.00057731$. These are competing conditional constraints. No alternative satisfying every four-mode assumption with nonzero $t$ has been built. Conventional ideal filled-pair counting predicts zero. Direct 45-degree testing is easier for the variance alone. This short turn tests the proposed relation to delay.

Use a separate calibrated template, spectral power and delay meter. Check that the setting sends no other control cue, confirm the baseline histogram and calibrate double resolution, recovery, losses, timing jitter and electronics. Require an overall probability error allowance $2.5\times10^{-5}$ and double sensitivity at least 0.95 with joint calibration failure at most 0.005. Include missed launches in the efficiency bound, and invalidate the design if this cannot be justified. The apparatus conditions and exact initial law are theoretical premises throughout.

On 200,000 independent launches, at least 72 positives rejects the upper model and fewer than 72 rejects the specified lower model, subject to these premises. The wrong-side binomial probabilities at the two limits are approximately 0.000127 and 0.000306. This is a discriminator between those regions only. Neither one need hold. Recalculate from the repository root with

~~~sh
python3 -B - <<'PY'
from math import sin, sqrt
from scipy.stats import binom
h = .01
upper = 2*h*h/(1+h*h) + .000025
lower = .95*.10*sin(2*h)/(2*sqrt(3)) - .000025
print(binom.sf(71, 200000, upper), binom.cdf(71, 200000, lower))
PY
~~~

The sensitivity bound itself needs a physical explanation or independent tests over a continuum for an asymptotic claim. No detector data were collected.
