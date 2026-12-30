# Costs, controls and one rejection rule

[Reader](latepair.md) · [Proof](latepair-proof.md) · [Literature and protocol](latepair-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B latepair.py
OPENBLAS_NUM_THREADS=1 python3 -B latepair_plot.py
~~~

[Parameter scan](latepair-data.csv) · [Independent optimizations and refinement](latepair-mesh.csv) · [Curves](latepair-curve.csv)

The dimensionless inputs are fixed in the [protocol](latepair-protocol.md). A root solve with adaptive quadrature gives the mean under the optimizing profile. Independently optimize all bin errors with SLSQP in $y=-\log(2e)$ on 8, 16 and 32 midpoint cells. An initial unscaled objective stopped with cost slack 2.02 for $B=2.3,r=0.37,n=32$, missing the required accuracy. Scaling by the initial objective restored agreement with the discrete dual to $4.4\times10^{-14}$. The separate 2048-cell midpoint bias is below $10^{-8}$. Held-out relaxed floors at $r=0.37$ are 0.00235008 and 0.00000038117. Deterministic, no seed.

A mixer acts directly on two levels with frequency difference $2B$ in delay units. The early pure-state error is $(1-|\sin B|)/2$. The late average uses independently propagated inputs and one fixed readout. The exponential spectrum of [51L](clocklaw-proof.md) gives a continuous-reading error $\arctan(1/B)/\pi$. These comparators are quantum predictions. Classical normalized intensities sampled once by the same squared-amplitude rule agree. Exact noiseless access to the full complex waveform or a separate timestamp changes the observation and can disclose the answer.

**One possible apparatus.** Prepare the same superposition repeatedly. Blindly choose the evolution time and sign, prevent time leakage through triggers, fix the readout before communicating the midpoint, and store every record including misses. Independently calibrate the generator, spectral floor, preparation and timing. Check stray populated levels, residual receiver memory, dark events, jitter and timestamp channels. Use an upper cap on $gd$ and account for any discrepancy from the ideal joint experiment. A small bias in a gate correlated with the sign can invalidate the test. A uniform continuous prior needs real random timing or an independently bounded error in the induced risk. A finite table of times alone is insufficient.

For the single primary design with a guaranteed $B\le\pi/2$, $r=1$, allow at most 0.0001 improvement from independently bounded imperfections in the complete trial law. The analytic floor then gives at least 0.0008 error. Zero errors in 3,750 independent trials has probability below 0.05. If the cap itself needs confidence, allocate a separate error budget and recompute the trial count. The zero_95 column uses the numerical relaxation with no margin. No other variants count as confirmatory. A violation challenges the energy, timing and classical-record premises together. A null result distinguishes no fundamental theories.
