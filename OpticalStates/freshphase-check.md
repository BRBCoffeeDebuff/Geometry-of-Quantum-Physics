# Experiments that challenge the four-label model

[Reader](freshphase.md) · [Proof](freshphase-proof.md) · [Literature and protocol](freshphase-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B freshphase.py
OPENBLAS_NUM_THREADS=1 python3 -B freshphase_plot.py
~~~

[Scores](freshphase-data.csv) · [Independent calculations](freshphase-checks.csv) · [Output curves](freshphase-curve.csv) · [Random launches](freshphase-trials.csv). Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8. Seed 53026. The nominal alphabet in the table refers to the full per-link message, including a distinguishable silence if it is available.

## Independent checks

* Propagate joint probabilities of the running sum and the message directly. Compare with the first complex Fourier coefficient across 30 unrelated stochastic strategies at each of nine designs. Differences stayed below $2\,10^{-16}$. The explicit rounding strategies reach the bound within $10^{-10}$ including mixed alphabet sizes. For four labels and twelve settings the factor per link is $(1+\sqrt3)/3$. The reference is $23\pi/12$.
* Enumerate **all** encoders in four one-link examples, choosing each final sign optimally after summing its coefficient. For $(K,d)=(4,2),(6,3),(8,4)$ equality holds. For $(8,3)$ at $\phi=\pi/2$, the best of $3^8$ encoders scores 0.515165 against the upper bound 0.545179. Randomization cannot beat the best deterministic strategy. So the upper bound alone need not identify a realizable score. The sharp flag marks the proved divisible family.
* At 262,144 random launches the four-label score was 0.27502 (standard error 0.00127), compared with 0.27743. The ideal field gave 0.49972 (0.00069). Giving the terminal reader the full sum and reporting its sign gave 0.64363 (0.00057), exceeding the four-label cap as intended. These are simulations. No trials enter the bound.

## Primary prospective test

Prepare coherent balanced paths. At each of ten stations apply a local, independent uniform relative phase in 30-degree increments. Fix the final reference at 345 degrees. Recombine and measure the bounded difference of output energies per incident energy on **every** launch. Retain the settings separately for scoring after the last output is recorded. Missing energy contributes zero. Verify no gain and report saturation or missing controls. With a single excitation an ideal click sign has the same expectation, but a real counter model would also need efficiencies, dark events, recovery and multiple-excitation accounting. Use the field version first.

Exclude timing leaks, shared setting controllers that communicate values, feedback and extra paths. Allow shared randomness independent of the settings. Validate phase response, loss, calibration of the difference and the generators of the random settings independently. A sufficient deterministic score budget is 0.005 total variation of the joint settings and pre-shared variables from their required product law (cost 0.010), plus 0.010 mean readout error. Hidden side information cannot be certified away by the score. If independent calibration has statistical uncertainty, include it in the error budget before using this rule.

With 4,096 independent resets, one prespecified score and a one-sided 1% error budget, reject the four-label chain above $0.277435+0.020+0.047420=0.344855$ by Hoeffding for $[-1,1]$. With setting-independent transmission $\eta$ and visibility $V$ including phase noise, the idealized mean becomes $\eta V/2$. A conservative 99% power condition with adverse bias is $\eta V\ge0.825$. For example $\eta V=0.90$ gives 0.45 before protected bias. A null may simply reflect loss. This is an alternative to the repeated-delay tests. Running all three as confirmatory experiments requires allocating the error budget across them. A positive result excludes the stated information cap and remains compatible with ordinary optics.
