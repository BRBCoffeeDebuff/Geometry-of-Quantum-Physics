# 41Y · A direct test of one missing component

[Guide](rankrow.md) · [Result](rankrow-proof.md) · [Protocol](rankrow-protocol.md) · [Refinement](rankrow-boundary.md)

## A laboratory comparison for two specified preparations

Take the orthonormal real shapes $f_0=1/\sqrt2,\ f_1=\sqrt{3/2}(x-2)$ on $1\le x\le3$, extended by zero. Compare $f_0$ to a source emitting either shape with equal probability on independent launches. Use a balanced splitter and two [ideal chambers](polescan-proof.md) of pitch 1.5 and decays .2 and .6. All three frequencies are divided by $2\tau$ in physical units. At the common deadline coherently transfer both stored modes to a lossless two-channel mixer.

If $A_{jl}=\sqrt{b_j/\pi}\,L_{f_l}(1.5-ib_j)$, program the sum-port row of the mixer to $(A_{20},-A_{10})$ divided by its norm, with chambers indexed 1 and 2. The common $i$ in the two amplitudes cancels in probabilities. This row can be completed to a unitary. It gives zero for $f_0$ and **$|\det A|^2/(4\|A_{\cdot 0}\|^2)=.00320039$** for the mixture. The factor four includes equal splitting and the mixture weight. This added coherence measurement directly tests a direction of the two-by-two Gram matrix. The scan theorem uses a different apparatus and relies on analytic continuation.

Count a launch as a match if the sum port registers. Under the promised inputs, with absolute error at most .001 in either probability, choose the mixture at 82 or more matches in 50,775 launches. At midpoint $m=.0016001947$ use the smaller binary relative entropy from $m$ to .001 and .0022003894. The one-sided Chernoff upper bound for either error is .00999944 rounded up. [Synthetic trials](rankrow-test.csv) use 100,000 batches at each indicated probability, seed 4133. Calibration must cover pulse contamination, dark counts, multiphoton events, losses, imperfect transfer, recovery time, common clock and both complex amplitudes. Log all triggers, late and missed signals and multiple records. A [phase offset](rankrow-phase.csv) of .2 radians raises the pure fraction to .00306 and breaks the budget. Independent phase calibration is required.

This is a test of the specified source and receiver. A low count cannot establish universal purity. Conventional one-excitation quantum theory predicts the same count law, and classical coherent signals the same normalized intensities.

## Scan and boundary checks

* [Gram matrices](rankrow-data.csv) use equal mixtures of the first $r$ or $r+1$ orthonormal Legendre shapes on $[1,3]$, and a deliberately indefinite input with negative weight −.1. The latter produces a negative Gram eigenvalue. At pitch 1.5 the extra component's smallest relative eigenvalue falls from .00685 to $2.03\times10^{-9}$ between $r=1$ and 4, close to resolution relative to our numerical rank threshold $10^{-10}$. At pitch 3.2 and $r=4$ it is $6.34\times10^{-10}$. These are **exact-model** inputs. A finite-error rank conclusion needs eigenvalue margins beyond perturbations.
* [Refinement](rankrow-grid.csv) compares direct complex overlaps against continuation of each analytic power function using polynomial division. At order 192 the matrix error is below $2.5\times10^{-13}$ against $10^{-8}$. This evaluates analytic input formulas. Reconstructing the continuation from noisy samples would be a separate inverse problem.
* The [jump check](rankrow-jump.csv) approaches the two sides at 121 interior frequencies, through imaginary parts $10^{-10}$. The [orthogonality check](rankrow-orthogonal.csv) integrates the upper/lower overlap on the full line at nonzero heights with numerical residual below $1.1\times10^{-15}$. Neither check is a sample of independent launches.
* [Competing sources](rankrow-cases.csv) give unknown-trace rank pairs $(r+1,r)$ for $r=1$ through 4 with scan error below $6\times10^{-15}$. Normalizing them separately breaks the match. With known trace the $.2,.8$ construction succeeds at all three tested parameters. The same attempt at $.2,.4$ gives two rank-two states instead, so fails to challenge rank-one verification. The positive and negative parts were measured via separate spectral quadrature on new nodes.

Run [rankrow.py](rankrow.py) and [rankrow_plot.py](rankrow_plot.py) under [Replay](README.md#replay). Seven tables and one figure reproduced exactly. The data are simulated.
