# One conditional experiment and its controls

[Reader](clocktest.md) · [Proof](clocktest-proof.md) · [Literature and protocol](clocktest-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B clocktest.py
OPENBLAS_NUM_THREADS=1 python3 -B clocktest_plot.py
~~~

[Certificate outputs](clocktest-data.csv) · [Grid sizes](clocktest-grid.csv) · [Power](clocktest-power.csv)

Run the complete mathematical certificate independently with **python3 -B clockcertificate.py**. No third-party libraries, random draws or numerical optimization are needed. Leave assertions enabled. Both a single constant and a reversed coefficient list fail the required checks. The binary CDF was summed using exact integer ratios, then compared to SciPy at 140 alternative error rates within $10^{-11}$.

## Apparatus and calibration

Use a local clock with a fixed initial state, a time-independent Hamiltonian bounded below and a single detection instrument. A two-level calibration source is the equal superposition at angular frequencies 0 and $\omega$ relative to the floor. Compare a fixed sum/difference readout to a rotating measurement chosen after receiving the offset. The first gives about 18.17% mistakes for a uniform offset. The second is an early-question control with zero ideal error. A multi-level implementation can approximate the [51P](clockarc-check.md) trial using the displayed harmonic weights and a phase measurement. Classical normalized waves with one squared-intensity sample give the same distribution. An exactly measured analog vector carries more information and is outside the test.

Choose a hidden cycle among 4096, one midpoint among 16384 in a half-turn and one fair sign independently. Evolve for the resulting angle in radians divided by $\omega$. Bind a classical record before disclosing the half-turn offset. Use independent trials, score every launch, and replace missing answers by independent fair guesses. Do not allow a start or release signal to disclose the answer. An implementation could hold a common readout time and vary the preparation time inside a shielded source. All environmental records available to the receiver are part of the apparatus.

Measure frequencies and populations separately to upper-bound $\langle H-E_{\min}\rangle/(\hbar\omega)$ including unobserved levels. An arbitrary energy tail cannot be excluded by a small sample of low levels. Require a physical bound or separately warranted tail guarantee. Test for sign-correlated trigger times, drive leakage, label-dependent preparation, hidden reference motion, jitter and coherent storage. Use trace distance or total variation bounds on the joint experiment to justify a combined advantage of at most 0.008 with simultaneous calibration failure probability at most 0.025 including the energy cap. This is a design requirement, unverified in any instrument. Blind swaps and blank inputs are diagnostics, insufficient alone to certify the bound.

## Decision

Count errors in exactly 300 independent equal-law launches under the preset protocol. Reject the combined model at 14 or fewer. The exact null tail at 8% is 0.016287 to six decimals. The next cutoff exceeds 0.025. Even after adding the separate calibration failure allowance the false rejection probability is below 0.05. Power at an actual 4% error is 0.77576. Only one confirmatory comparison is specified. Varying the grid or energy on the same data requires a new inference plan. A passing result supplies no evidence that the timing mechanism is unique. A violation would challenge the joint assumptions before any fundamental conclusion.
