# Four settings and two independent counters

[Explanation](darkpair.md) · [Protocol](darkpair-protocol.md) · [Proof](darkpair-proof.md) · [Solver](darkpair.py) · [Plot](darkpair_plot.py)

From the repository root with the [optical environment](README.md#replay) run

~~~sh
python3 -B OpticalStates/darkpair.py
python3 -B OpticalStates/darkpair_plot.py
~~~

## What failed and what was verified

* [First harmonic](darkpair-data.csv). Independently sum two complex amplitudes for each extremal response. To check the convex lower curve, minimize the mean balanced product minus a supporting line, varying both phase offsets by differential evolution, seed 451501. The numerical minima at six slopes are within $10^{-8}$ of zero. Also test 50,000 asymmetric mixtures with constant effects. The algebra proves the bound. A numerical minimum alone cannot.
* [Aliasing](darkpair-alias.csv). For degrees 1 through 8 compare multiplication of path factors against expansion in coefficients. A grid of $2n$ aligned roots hides every double. The $2n+1$ sample mean agrees with 8,192-point quadrature within $10^{-10}$. For degree four the example has bright endpoints one but average doubles about .000156. The general lower bound is only .00001526.
* [Smooth alternative](darkpair-smooth.csv) and [one conditional pair](darkpair-curves.csv). Quadrature resolves the smoothed boundaries explicitly. Check all compatible pairs on a 401-point power grid per arm, including a dump. Across the four efficiencies, maximum error on either marginal and on coincidences is below $10^{-8}$. The cells narrow as efficiency increases. The steepest conditional slope per unit fraction is $N\eta$. At .99 the construction uses 101 common labels and slope 99.99.
* [Unbounded degree control](darkpair-high.csv). Directly average over intervals of the common threshold and separately convolve two binomial distributions. They agree within $10^{-10}$. At .8 efficiency and balance, degree 1 gives .15 doubles, degree 8 gives .01565 and degree 64 just .00004523. These represent increasingly complex countermodels. They do not estimate detector noise or real photon numbers.

## Primary design

Use a balanced two-path interferometer with calibrated phase $\psi=0,\pi/2,\pi,3\pi/2$. Interleave the four settings independently of a common input and any advance records. Match timing, spectra and phase reference. Independently test dark counts and efficiency in the same externally set gate. Keep all timestamps, both threshold bits and missed trials. Require recovered counters, independent launches and no shared veto. Bound all residual calibration and preparation effects by .002 per probability. This includes imperfect overlap and phase errors. An unknown switch-dependent response invalidates an instrument-specific interpretation.

The [full table](darkpair-record.csv) uses a one-photon input with at most .01 contamination by pairs in the same mode, .8 efficiency and .0002 independent dark probability per gate. Use the [45K formula](quietshare-check.md) at $x=(1+\cos\psi)/2$. The coherent comparison has mean one. The other rows are alternative **observed-response laws** with their own calibrations. The smooth construction even matches the ideal one-photon table, so identical postprocessing or background flags would preserve that equality. The phase-sensitive projection row saturates the first inequality using the bright rates alone, while failing dark calibration.

For measured means and coincidence fractions compute one score
$$
 W=(L_0-R_0)+(R_\pi-L_\pi)-2(C_{\pi/2}+C_{3\pi/2})-1 .
$$
The second [four-setting inequality](darkpair-proof.md#sharper-for-one-harmonic) says $W\le0$ in expectation before biases under the degree-one conditional model. The [ordinary reference](darkpair-score.csv) gives at least .589440608 at either extreme of the affine contamination interval. At each setting the individual score has range length two. Thus for $n$ independent trials per setting the one-sided Hoeffding tail at gap $g$ is at most $\exp(-2ng^2/16)$. Bias shifts the score at most $8(.002)=.016$.

[Take 500 launches per setting](darkpair-test.csv) and reject the conditional degree-one class for $W>.2947203$. The two risk bounds are each below .00779. With 400 per setting the bound misses .01. The other mathematical inequalities are diagnostics, with no additional rejection decisions. A power-only conditional model makes the two balanced readings identical in distribution but this design also permits a sine term.

**Physical scope.** One phase traversal followed by a linear power-to-probability conversion can support the degree assumption. Two coherent paths feeding a nonlinear threshold counter need not. A familiar mean fringe cannot validate the hidden law. The test does not challenge quantum optics, prove a particular ontology of a photon, or measure the action of a click.

## Supplementary screen for the high-degree control

30 December 2026 UTC after the fixed-degree calculations, before adding the approximation. Queries supplemented the [original log](darkpair-protocol.md). The publisher abstract covers Bernstein approximation of copulas. The direct binomial argument in the [proof](darkpair-proof.md) requires no approximation theorem.


~~~text
23 Bernstein approximation copulas mixtures binomial smooth uniform margins Lorentz Bernstein polynomials preserve linear functions copula approximation theorem 2004 Sancetta Satchell DOI
24 site:arxiv.org Bernstein polynomials nonnegative approximate monotone CDF uniform margins copula continuous Lipschitz Bernstein Chebyshev inequalities
~~~
