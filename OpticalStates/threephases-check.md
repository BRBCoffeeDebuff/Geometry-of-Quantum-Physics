# Cross-checking the new meter against the phase reader

[Reader](threephases.md) · [Proof](threephases-proof.md) · [Literature and protocol](threephases-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B threephases.py
OPENBLAS_NUM_THREADS=1 python3 -B threephases_plot.py
~~~

[93 rows](threephases-data.csv) · [Code](threephases.py) · [Plot](threephases_plot.py) · [Expanded literature screen](threephases-scope.md)

Use a balanced input, a fixed three-mode Fourier measurement and the nine signed words. On the exact orbit check $(.37,-.81,1.16)$ radians as an independent setting. Run 41 levels of each of two perturbations, mixing every arm projector with $I/3$ or with the corresponding projector in the Fourier basis. The latter controls generally do not commute. For the first family at strength $t$ the direct formula for the error is $2[1-((1+2\cos(2\pi t/3))/3)^2]/3$. Compare to a full matrix exponential. At $t=.10$ the word error is 0.019283 and the wrong-count probability is 0.016277. At the same strength in the other family they are 0.025530 and 0.020489. The analytic bound is conservative.

For the count test independently exponentiate a full 24-dimensional controlled generator by eigendecomposition, compare to eight separate matrix exponentials, and compute all eight records. Include four skewed pure preparations, a complementary response and the two broken controls. A dephased balanced mixture is checked separately. The normalized uniform continuous simplex example uses the multiplication representation and a reader always guessing zero, so its score is intentionally uninformative. Use Gauss–Legendre orders 6, 12 and 24 in each triangle coordinate. Check the defect against $1/2$, the last two estimates of the wrong-count probability against each other (about 0.379268), and finite identities and inequalities to $10^{-8}$. No stochastic seeds. The table's fresh-setting variation measures total variation from the ideal balanced prediction. No general finite-error guarantee for that column is claimed here.

## Falsification design

Randomly interleave word and marker launches. Independently check the common response on a coherent bypass, the input distribution, the signs and magnitudes of the generator controls, branch-dependent offsets and timing and the fidelity of the binary control. Identical uncontrolled fringe data alone cannot validate the common response. For an ideal benchmark one shared excitation, three mode phase shifters and three controlled phase operations with blank registers give the predicted Fourier labels and marks without supplying any initial classical amount. A classical intensity-only apparatus needs a separate map to marks.

Assume fixed calibration and independent trials. In 10,000 word tests with no errors, including no missed labels, the upper one-sided 99.5% binomial limit on $p$ is $1-.005^{1/10000}$. Thus $q\le0.051654$. On 2,000 independent mark launches a one-sided 99.5% Hoeffding allowance is 0.036395. At least 177 known wrong counts rejects the joint model with family error at most 1% before systematic allowances. Include missing word answers as errors and unresolved count answers as possible successes when testing excess errors. For imperfect coherent implementation or setting bias enlarge the upper prediction independently before comparing. At true $q=.15$ the probability of falling at or below 176 is bounded by $\exp[-4000(.15-.088)^2]$ for the mark sample alone. This is a single prespecified relation, not an experimental result.

Rejecting it would implicate calibration, coherent implementation or the phase law. The experiment also assumes the ordinary quantum probability rule, and no action in physical units is measured by this marker alone.
