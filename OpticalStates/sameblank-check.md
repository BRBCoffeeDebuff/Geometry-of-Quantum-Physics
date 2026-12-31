# 44H · What survives finite precision?

[Reader version](sameblank.md) · [Proof](sameblank-proof.md) · [Design](sameblank-protocol.md)

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/sameblank.py
python3 -B OpticalStates/sameblank_plot.py
~~~

[Environment](README.md#replay) · [Program](sameblank.py) · [Plot](sameblank_plot.py). Deterministic checks without trial sampling.

* For 1 through 8 units at seven wave fractions, [rational arithmetic](sameblank-data.csv) checks every Laurent coefficient by convolution of the displacement power versus the autocorrelation of a binomial. A separate matrix rotation computes the measured arm histogram. Compare a direct zero with a balanced rotation and phase at the same displacement. The [phase grid](sameblank-phase.csv) compares four sampling densities. Above twice the highest harmonic, errors are below $10^{-8}$ in these cases. Absolute precision of that order cannot resolve arbitrary high harmonics.
* [Amount inference](sameblank-levels.csv) uses $n+1$ equally spaced mean settings for two scales and holds out .7. Maximum absolute error in levels at tested low orders was below $6\times10^{-13}$. [Noise sensitivity](sameblank-noise.csv) adds a signed perturbation of prescribed Euclidean norm along the least constrained left singular direction. At 32 units the largest harmonic at balance is about $5.4\times10^{-20}$ and the mean interpolation matrix has condition number about $6.3\times10^{12}$. A $10^{-9}$ perturbation gives an unconstrained level error of order 5,650. Such a fitted level vector can be physically impossible. This tests a particular direct inversion, without using positivity or monotonicity. No lower bound for all statistical methods is claimed.
* [Controls](sameblank-controls.csv) compare a direct blank with a balanced reversal for the same wave displacement. The nonlinear and plateau controls obey that equality. Only the nonlinear example misses the mean. The sharp turn, moving shift and whole-pulse controls all fail shared blanks.

## A low-order test

On independent fresh two-unit preparations, use the same physical receiving port for direct wave fraction .64, or a balanced splitter, phase $2\arcsin(.8)$ and inverse. Measure a blank in the displaced port and full action in the other. Keep losses, unclassified records and no-response attempts as failures to certify this event. Randomize routes. Independently calibrate both settings with reference waves and both meters with blanks and known amounts. Include source impurities, phase, path losses, finite resolution, missed records, spurious readings and recovery windows in a combined absolute error at most .02 per route.

Conventional pure number optics gives .1296 each. The 44G singular response gives .36 in the direct measurement and zero after reversal. Use [235 independent attempts per route](sameblank-test.csv). Reject equal blank probabilities toward this alternative if the direct count exceeds the reversed count by at least 43, a difference in rates greater than .18. Under the null the expected difference is at most .04, under this alternative at least .32. Hoeffding bounds each error by $\exp(-235\cdot.14^2)<.01$. Exact binomial convolution at .34 and .02 gives a miss probability below .000005. Only this comparison is designated for rejection. A failure could reflect route-dependent preparation or meter memory. Passing this one check cannot verify the common phase response.
