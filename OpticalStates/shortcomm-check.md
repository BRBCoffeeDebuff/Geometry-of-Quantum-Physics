# 42Z · A finite fermion check and a blank with hidden gain

[Explanation](shortcomm.md) · [Proof](shortcomm-proof.md) · [Protocol](shortcomm-protocol.md) · [Script](shortcomm.py) · [Plot](shortcomm_plot.py)

## An independent microscopic calculation

Fill levels $-m,\ldots,-1$ on a periodic fermion ladder from $-m$ through $m-1$. Compress the multiplication operator of a real trigonometric pulse to this ladder **before** exponentiating. Use $X_{ij}=f_{j-i}$ with $f_k$ the coefficient of $e^{ik\theta}$. The Fermi sea expectation at argument $t$ is the determinant of the occupied block of $e^{itX}$ by the exterior product rule. The diagonal of $X$ is zero in these cases. The determinant uses no probability target. The centered comparison is the conventional chiral Gaussian
$$
 \exp\left(-t^2\sum_{k>0} k|f_k|^2/2\right).
$$
Use $f=\cos\theta$ and $f=\cos\theta+.7\cos(2\theta+.31)+.4\cos(5\theta+1.02)$, with $t=1.5$. These fix the edge normalization and orientation. A compact circle and a finite ladder do not literally satisfy the hypotheses of the line theorem.

* [Cutoff study](shortcomm-data.csv). For the three-harmonic example the limiting variance is .695 and the mean cosine .4575473053. At six occupied levels the variance has already reached the target, while the cosine is off by .00481. The error still exceeds $10^{-8}$ at 16 levels. Both tests pass at 32 and 64. At sizes two through four [direct occupation-space evolution](shortcomm-direct.csv) rebuilds the pulse by numerical Fourier integration, applies creation and annihilation operators with signs on bit masks and exponentiates on the full fixed-number sector. Maximum disagreement with the determinant is below $5\times10^{-16}$.
* [Order of projection](shortcomm-control.csv). Exponentiating the unrestricted multiplication operator first counts transitions into empty levels below the filled interval as well. This physical preparation has **two** edges. The three-harmonic expectation approaches .20934954, the square of the one-edge value, as expected from the strong Szegő limit for smooth symbols. At 64 occupied levels and only 64 angle samples the second calculation falsely gives 1 by aliasing. Refining to 256 and 1024 resolves this. This is a cutoff diagnostic, with no universality claim for finite microscopic realizations.
* [Central term](shortcomm-central.csv). For cosine and sine at harmonic $k$, the expectation of the commutator divided by $i$ is the occupied trace of $(XY-YX)/i$. It reaches $k/2$ for $m\ge k$. The full one-particle trace is zero at every size. For $k=5,m=64$ a particle-hole move across the Fermi level leaves 2.5, but moving a particle from the very bottom gives 2.0. Convergence on fixed low-energy excitations is different from an identity on every state of a finite ladder.

## A measurement that could reject one particular blank

Calibrate one real quadrature of a repeated source to unit reference variance with a phase-sensitive receiver. Compare an ordinary vacuum input with a source producing a randomly chosen variance .1 or 1.9, equally often, independent between preparations. One realization uses pure squeezers with that quadrature variance and reciprocal conjugate variance. This implementation emulates only the stated single reading. The exact direct-sum counterexample in the proof changes the commutator scale between sectors. A fluctuating classical receiver gain before the added noise can give the same numbers. Neither control identifies a second physical vacuum.

At measured power efficiency .9 use an independent unit vacuum at the loss port. The variances are 1 in the reference and .19 or 1.81 in the mixture. Both give overall variance one. Keep $\cos(2X)$ on every trigger. Its [predicted means](shortcomm-score.csv) are .13533528 and .35532204. For **836 independent launches** a mean above .24532866 rejects the flat reference, below rejects this particular mixture in the two-model comparison. The directional error is bounded by .01 from Hoeffding with range two and margin .10499338 after .005 mean bias. All other arguments and efficiencies are diagnostics. A single frozen hidden sector shared by the entire experiment would violate independent sampling.

Independently measure gain, phase, loss, squeezing, selector frequency, thermal occupation and saturation. A mean absolute quadrature error of .0015 costs at most .003 in score and .001 arbitrary missing or corrupted fraction can exhaust the remaining .002. No postselection. Include uncertainty of any separate calibration certificate before claiming a rejection. [Simulation](shortcomm-sampling.csv) draws the two independent Gaussian contributions with seed 42126. Over the six diagnostic rows the largest normalized error is 2.28 standard errors or less. These samples are a numerical check, not experimental evidence.

This bounded comparison tests one consequence of a vacuum model. It cannot measure (1) from [the proof](shortcomm-proof.md). That norm involves products in both orders and requires its own coherent protocol or independently justified dynamics. It is useful to ask whether an assumption on two-point data could replace it.

Run `python3 -B OpticalStates/shortcomm.py` and `python3 -B OpticalStates/shortcomm_plot.py` from the root with [Replay](README.md#replay). All other tables are deterministic.
