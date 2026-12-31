# A stationary total checked against a clock

[Reader](averageclock.md) · [Protocol](averageclock-protocol.md) · [Proof](averageclock-proof.md)

## A prospective comparison

Supply one fresh preparation and an independent two-state reference per launch. Apply the relative evolution for $4.379400916\,b/E$ with a known zero and cancel the nominal target phase on the reference. Project it in the balanced basis. Score the dark port, any missing result after start and any loss of the reference as failures. No conditioning on the detector lamp. The source comparison is exact energy $E$ against any nonnegative distribution with mean at most $1.01 E$ and mean absolute error from $E$ at least $.2 E$.

A physical bound on total input power per trial in expectation, with independently known losses, work supply, emission rate and energy offset, is required. A finite sample of ordinary pulses by itself cannot certify such a mean bound without tail assumptions. Use calibration injections, separate phase and timing references, blocked gates, readout efficiency and visibility tests. The .0002 allowance is an absolute bound on pooled failure probability bias, conditional on this independent calibration. A phase-slope error on an unbounded spectrum can be handled by a mean bound. An angle error $\Delta q$ on $X$ alone changes probability by at most $|\Delta q|\mathbb E X/2$ by the derivative bound on the filter, plus half any absolute error of the compensating phase. Include these and all other nuisance errors within the allowance.

The worst allowed failure probabilities for the two hypotheses are .0002 and .04027822047 respectively. In **162 independent trials**, two or more failures reject exact energy. Zero or one rejects the specified large error. The [binomial tails](averageclock-test.csv) are at most .000511 and .009991. This is one two-model test. Intermediate sources need not satisfy either description. A quarter turn and a half turn would give sufficient counts of 1,567 and 301 as separate design projections. At a full turn the distributions can agree. No physical trial or new physics is reported.

## Reproduction

Run the [solver](averageclock.py) and [figure](averageclock_plot.py) from the repository root in the [replay environment](README.md#replay), Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. Deterministic, no seed.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/averageclock.py
python3 -B OpticalStates/averageclock_plot.py
~~~

* [Fixed-angle comparisons](averageclock-data.csv) and [scan](averageclock-scan.csv) use the exact mean cap one. The left panel of the figure uses the laboratory allowance .01. The right panel uses the exact cap. A derivative root and bounded scalar optimization agree in angle within $10^{-6}$ on the tested cases. An initial numerical root failure at the floating point grid value for $\pi/2$ was resolved by taking the explicit first-inflection limit within $10^{-12}$ radians.
* [Independent moment programs](averageclock-lp.csv) optimize all masses on a grid of nonnegative energies with only normalization, mean and absolute deviation constraints. No presumed contact point or special high level is supplied. Refine the low-energy spacing at fixed upper cutoff, then increase the tail cutoff and recheck both. At $D=.2$ and the best fixed delay the discrepancy is $5.43\times10^{-5}$ at cutoff 64 and spacing $1/1024$, falling to $1.44\times10^{-8}$ at cutoff 262144 with the same spacing. Maximum final discrepancy across all 24 cases including held-out .13 and .8 is below $3.82\times10^{-8}$. These discretizations check the continuum proof.
* [Constructed laws](averageclock-laws.csv) put successively smaller weights on higher exact phase aliases. Propagate both arms and project to verify the analytic filter within $10^{-9}$. The endpoint in the [test table](averageclock-test.csv) uses the relaxed mean cap. Numerical rounding of exact zero probabilities has no physical significance. Even in this exactly solved example truncating the energy spectrum can overstate a guarantee.
