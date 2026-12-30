# A proposed local discrimination test with all gates included

[Reader](triplet.md) · [Proof](triplet-proof.md) · [Literature and protocol](triplet-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B triplet.py
OPENBLAS_NUM_THREADS=1 python3 -B triplet_plot.py
~~~

[Predictions by efficiency](triplet-data.csv) · [Finite prior](triplet-grid.csv) · [Power](triplet-power.csv)

### Source and receiver

Use a trusted preparation trigger independent of downstream detections. Choose an offset uniformly from the $2^{20}$ half-circle midpoint cells and one fair sign. Vary the phase of one optical supermode as in the [proof](triplet-proof.md). Use a calibrated three-frequency Fourier mixer with an independent phase reference. Register three threshold outputs in one predetermined gate per launch. Lock one of the three symbols before the offset is disclosed. One firing identifies the symbol. For none or multiple use a fresh uniform symbol independent of the setting. Keep the actual raw masks for audit, inaccessible to the decoder. No acceptance filter, no remote choices.

The sensitivity model assumes the three photon numbers and common scramble probability of the [protocol](triplet-protocol.md). Use equal total efficiency $\eta$ including insertion loss. Recovery time must be shorter than the launch separation and gate width must capture the temporal mode. Calibrate the gate, response tail, jitter, recovery and afterpulsing on independent data. All multiple firings in one gate count as a coincidence. A photon pair occupying the same output can cause just one threshold firing.

### Standard prediction

For $n$ photons in the same wave mode the output counts have the multinomial law with probabilities $p_j$ from the proof. For a subset $S$ of detectors the probability that the set of firings lies inside $S$ is
$$
(1-d)^{3-|S|}\sum_n w_n\left(1-\eta\sum_{j\notin S}p_j\right)^n ,
$$
where $d=10^{-5}$ is the dark probability per gate and $w_n$ the input number probabilities. Subset inversion gives every exact mask probability. Mix the whole conditional distribution with its uniform phase average at weight 0.005, so the two photons of a scrambled pair see the same random phase. Classical independently sampled particles at a given number and the same intensities also give this distribution. The number mixture itself is an input in either description.

At 95% efficiency, probabilities for zero, one, two and three firing detectors are 0.05370339, 0.94556792, 0.00072868 and about $7.19\times10^{-9}$. The predicted mean error is 0.13308617. Enumerating every loss, routing and dark mask separately agrees with subset inversion within $10^{-12}$. Split quadrature at every change of decoder. The final finite-grid sum differs from the continuous prediction by less than $2\times10^{-14}$, well inside $10^{-8}$. These are deterministic calculations. No seed and no observed trials.

### Single decision and its limits

For 10000 independent equal-law trials reject the **bounded-order, single shift-covariant angle followed by three-symbol compression** if the total is **1429 mistakes or fewer**. Exact integer recursion at 0.15 gives size 0.02362221 or less. Allocate 0.025 additionally to simultaneous calibration failure, keeping total below 0.05. With the specified alternative at 95% efficiency, power is about 99.80%. At 85% it is below $10^{-12}$, and at 98% above 99.99%. These are design sensitivities, not multiple independent tests. The predeclared comparison here and the general free-clock test of 51R are different experiments. Joint confirmatory use would need a shared error budget.

Calibrate spectral weights, multiphoton tails, phase order, mixing phases and leakage to unused modes independently. Bound any advantage from nonuniform phase settings, ancillary labels, gate timing, uncontrolled memory and departure from the stated null orbit within the 0.003 allowance. Record losses even when comparing resolutions. A hidden phase reference correlated with the setting or keeping more than three symbols can break the comparison. The efficiency, accuracy and coverage assumptions are unverified engineering requirements. A violation under those controls rejects this intermediate model alone. A null result cannot prove that the receiver used it.
