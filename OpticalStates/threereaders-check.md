# Checking three identical readers

[Reader](threereaders.md) · [Proof](threereaders-proof.md) · [Literature and protocol](threereaders-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B threereaders.py
OPENBLAS_NUM_THREADS=1 python3 -B threereaders_plot.py
~~~

[Code](threereaders.py) · [Figure](threereaders_plot.py) · [127 rows](threereaders-data.csv)

* The first 14 rows give global finite minima including arbitrary vacuum responses. For fixed total low response $q$ and fixed high responses the remaining function is linear on a cube slice, attaining a minimum with at most one fractional low coordinate. High coordinates can first be made binary by linearity. Enumerate the binary assignments and minimize the remaining scalar quadratic on the interval. Compare the resulting score to direct probabilities of zero, one, two or three reports. The extra column lists a minimizing curve.
* Independently integrate the multinomial law on stick coordinates $(a,(1-a)b,(1-a)(1-b))$ with Jacobian $1-a$ and density two. Gauss–Legendre orders 21 and 31 resolve the polynomial through occupation 37. Compare 32 curves to the exact uniform average within absolute tolerance $10^{-8}$. No sampling interpretation is assigned to quadrature nodes.
* For the random tests use seed 55610. Normalize three independent complex Gaussians, draw the local counts by sequential binomials and then draw each local response independently. Compare 10,000 and 160,000 independent samples per case through occupation 400. The comparison column is the sampled mean, se the standard error and extra the sample size. Six standard errors are allowed as a numerical diagnostic. Controls include a designated active site, parity on two arms and a fixed balanced splitter. In the latter rows comparison is the isotropic result. For one active site extra is the balanced-split failure probability.

## Prospective measurement

Test a fixed source in one filtered mode with independently verified empty unused ports. Pick the unitary column independently on every trial. Use three separate readers with independent electronics, no common trigger decisions and characterized symmetry. Retain every pulse window, including silence and all simultaneous clicks. Bound path-dependent loss, recovery, timing leakage, false reports, unequal response and untested spectral modes independently. No one-photon efficiency is used in the theorem. Similar response on a handful of calibrations alone cannot prove the uniform matched-response premise. A bright coherent state uses the usual independent Poisson numbers conditional on its split fractions, or the equivalent Poisson input mixture. The theorem gives at least $(1-e^{-1})/10$ expected error for every coherent mixture since the one-photon mass is at most $1/e$. Independently routed classical corpuscles also obey the multinomial law.

For a single prospective decision take two million independent launches. The score lies in $[0,4]$, so the one-sided Hoeffding allowance at error probability 0.005 is below 0.004604. Reserve 0.005 for joint calibration uncertainty. At a mean of 0.003 with additional certified upward correction at most 0.001, the upper score bound is 0.008604 and the implied one-photon probability exceeds 0.9139. Reject a one-photon probability of at most 0.90 only when the corrected upper score is below 0.01. No claim that calibration at this level has been achieved.
