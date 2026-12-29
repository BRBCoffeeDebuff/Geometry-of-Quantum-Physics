# 39P · How to check a receiver

[Reader](pilot.md) · [Continuous amplitude proof](pilot-proof.md) · [Sign proof](pilot-sign.md) · [Precalculation screen](pilot-protocol.md) · [Interval comparison addendum](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/c55a5cb111d1d709ec806b0dd79a66c0d99ed31a)

## A two-port experiment

Use a pulsed laser split into matched independent spatial modes. A private equal-probability setting places a relative phase of 0 or $\pi$ on the signal. Scramble the common carrier phase uniformly, or verify that no other phase standard is available for the random rotation. Keep the sign setting physically separate from the receiver. A balanced mixer sends the two outputs to two gated threshold counters. Decide the gate by an independent clock before taking data. Tie the output to a classical command for the positive template, negative template or silence. Keep every gate, including empty gates and double clicks. Score a single click as the corresponding sign, both other outcomes as zero. A second laser triggered by the command can test waveform synthesis separately.

For one mean photon per input, per-counter efficiency $\eta$, common visibility $V$ and Poisson mean $\nu$ for dark events per gate, the probability of no record in the expected bright and dim ports is respectively
$$
B=e^{-\eta(1+V)-\nu},\qquad D=e^{-\eta(1-V)-\nu}.
$$
Assume stable powers and independent counters. Conditioned on the sign the coherent outputs have independent Poisson numbers. Thus empty, coincident, correct-only and wrong-only have probabilities $BD,(1-B)(1-D),(1-B)D,B(1-D)$. This includes multiphoton pulses. The expected excess with exact templates divided by $K$ is the empty probability plus coincidence probability plus four times wrong-only. This is a specified rule, not a claim of optimality for imperfect counters.

The [benchmark](pilot-bench.csv) gives empty 0.13534 and correct-only 0.86466 at perfect matching and detection. At $\eta=0.9,\ V=0.99,\ \nu=0.001$ the four probabilities in the stated order are 0.16497, 0.00829, 0.82508 and 0.00166. With no contrast both signs become indistinguishable. Coherent splitting and ordinary semiclassical Poisson counting already give these four probabilities. The total-count identity and the general quantum lower bound have different assumptions.

**Prospective rejection rule.** Calibrate power and spectral overlap by a separate tap and bright interference scan. Use independent attenuation, dark gates, timing scans and isolated detectors to bound each predicted probability including calibration drift to 0.003. Check recovery before a fresh pulse and cross talk between counters. Preassign a random order of 28,842 trials per sign for the one primary setting $(0.9,0.99,0.001)$. For each of eight sign-specific probabilities, Hoeffding plus a union bound gives joint error at most $16\exp[-2(28842)(0.01)^2]\le0.05$ assuming independent launches. With deterministic calibration bounds reject this receiver model if any absolute discrepancy exceeds 0.013. A statistical calibration must share the error budget, or else this coverage does not apply. Keep the other settings diagnostic. A failure calls for checking the visibility, detector noise, source mixture and timing first. The comparison cannot discriminate quantum theory from the identical count prediction of coherent light plus classical Poisson detection.

The eleven-copy construction would require mode-matched homodyne integration, an ideal phase standard, known vacuum variance, five bits of classical feed-forward and a calibrated waveform generator. In a direct homodyne experiment, first compare the signed reading to the predicted normal distribution using independent vacuum and reference calibrations. The conservative margin between the analytic excess bound and the goal is only $1.131\,10^{-6}$. A uniform root mean squared error under $0.000056$ in the response $A$ norm would fit that margin by the triangle inequality in mean square if the quadrature measurement is ideal. Treat losses and any extra quadrature noise separately. The two-port experiment does not test that more demanding uniform guarantee. No trials have been taken.

## Reproduction and independent checks

Use the [disposable-copy procedure](README.md#replay) with Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. From the repository root run

~~~sh
export OPENBLAS_NUM_THREADS=1 MPLBACKEND=Agg
python3 -B OpticalStates/pilot.py
python3 -B OpticalStates/pilot_plot.py
~~~

[Generator](pilot.py) and [plot](pilot_plot.py) are deterministic. On its own [pilot_cert.py](pilot_cert.py) checks the [rational response](pilot-template.csv), dual witness and [normal integral grid](pilot-grid.csv) using only Python's standard library and repository helpers. The [bounds](pilot-bounds.csv) determine the two threshold decisions. The main script independently evaluates all 1,001 grid risks via changes in loss at each threshold and SciPy's normal CDF on a tenfold finer grid, checking common nodes to $10^{-8}$. Seven tables and one figure reproduced byte for byte in a fresh directory.

**Other basis.** Construct coherent states directly in photon number from 0 to 64. With a finite reference keep each total-number block of the two-mode product separately. For a discrete prior on labels $a_j$ and subnormalized states $\psi_j$, form $\rho=\sum p_j|\psi_j\rangle\langle\psi_j|$ and $\tau=\sum p_j a_j|\psi_j\rangle\langle\psi_j|$. In the eigenbasis of $\rho$ solve $(d_i+d_j)Y_{ij}=2\tau_{ij}$ for the quadratic Bayesian observable, dropping sums at most $10^{-15}$ in this diagnostic. Minimizing the expanded squared loss gives the prior second moment weighted by state norms squared minus $\operatorname{tr}(Y\tau)$. This is the [standard Personick method](pilot-protocol.md). It uses neither the nine-state skew witness nor the exponential sign answer.

The [sign cases](pilot-sign.csv) agree within $10^{-8}$, including both held-out imbalances. Dropped finite-reference sectors have total weight given by the Poisson tail. For pure states, projecting away probability $p$ changes any bounded squared risk by at most $8\sqrt p$ by comparing the two rank-one operators in trace norm. Even for 12 mean photons the tail above 64 is below $1.3\,10^{-26}$. Floating eigenvalue cutoffs make this an independent numerical check. The analytic proof is cutoff free. The [amplitude table](pilot-data.csv) reports direct numerical Bayes risk on the nine-point prior of about 0.0218582 at ten and about 0.0199730 at eleven. A low prior risk alone would never prove the upper bound.

## What failed and why

* The van Trees bound rejects nine and leaves ten undecided. A skew witness fitted by solving $GB+BG=GD-DG$ and rounding entries removes this ambiguity. Explored evenly spaced sets of 7, 8, 9, 10, 11, 13, 15, 17, 21 and 31 points with cosine weights of several widths, then simple integer weights. Keeping just the first three nonzero diagonals of the chosen unrounded solution and rounding them to hundredths gave about 0.02124, too weak. The stored full witness is sufficient on its own. The nine weights are not a claimed least favorable prior.
* The [design trials](pilot-design.csv) alternate fitting a posterior mean on each Gaussian bin with increasing prior weight on high-loss amplitudes. At ten even 256 bins in the tested layout missed the goal. At eleven six widths were tried, the best tested width was 1.12, and its positive decoder values were rounded to thousandths. The certificate is uniform for those final 32 numbers. The numerical search and the test grid are calculations, not independent observations. The raw unbounded estimate at eleven has risk $1/44$ and fails even with perfect playback of the ideal scaled response.
* With an ideal standard and known magnitude the binary calculation might suggest a single pulse solves the problem. It uses information that is absent when the amplitude also varies. Conversely an uncertain common phase cannot be used as a free absolute reference. The number of copies, message length, photon count and time needed for access are four separate resources.
