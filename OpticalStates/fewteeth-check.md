# Precision and the cost of the verifier

[Finding](fewteeth.md) · [Proof](fewteeth-proof.md) · [Protocol](fewteeth-protocol.md) · [Replay](README.md#replay)

## Independent numerical checks

[fewteeth.py](fewteeth.py) and [the graph](fewteeth_plot.py) use no randomness or fitted parameters. [Tolerances and sweeps](fewteeth-data.csv) vary number of inspected marks, duration and leakage separately, adding 128 and 256 pairs to display the plateau. At 24 settings the three-quarter-period result meets the preselected .03 goal. Eight settings at the same leakage give .04933, a failed **certificate**, not a device exhibiting that error.

[Direct propagation](fewteeth-check.csv) uses three delayed arms, an explicit Fourier coupler and, where indicated, two different weakly mixed delay sections totaling .50 in normalized time. The combined span is at most $4\pi/3+.50<3\pi/2$. The code differentiates amplitudes by the product rule and compares the exact intermediate power to the truncated value-and-derivative sum, separately from the slope-free bound. Refinement to 2,048 pairs gives agreement within $10^{-8}$. On 12 pairs, a .0015 offset gives .00242 halfway error and the weak cascade gives .000050. A larger offset plus stronger mixing fails the primary calibration. The [shift scan](fewteeth-shift.csv) approaches .94281 for the ratio to the square root of bad power.

The excluded full-period device fools the series at **every** truncation length. Its apparent inferred change is zero to rounding and its actual change is $-1/9$. Satisfying the sample constraints cannot certify the duration. All of these are calculations.

## Measurement before making an inference

Use the [three-port setup](teeth-check.md), a calibrated narrow source and simultaneous measurements of incident and individual energies. Shift frequencies from −11 through 12 in steps of $\Omega$ about a sufficiently high carrier, assigning port zero at zero. Establish the span as an upper limit including uncertainty in both clock and frequency step. The primary claim requires $B\le3\pi/2$. Verify phase stability, input normalization, reflections and uncollected modes. A late tail with independently bounded absolute amplitude can be allowed by the [truncation bound](lastwave-proof.md), charging its error at every mark and again in the output. Unbounded tails void this certificate. Time-gating is insufficient.

A finite probe averages the powers when all times are integrated in a stationary device. Since $|p'|\le B/2$, a spectral mean absolute detuning $d$ in units of one spacing adds at most $Bd/2$ to the reading error. Include this, drift and response calibration in the budgets. Phase coherent recombination of distinct frequencies in a finite window requires another model. A power meter needs simultaneous calibrated errors at all marks. A common gain error does not average down.

## One preselected decision with independent trials

The conventional probability comparison uses a single excitation and calibrated counting, with all missed or misdirected events counted as bad during calibration and as zero for the held-out port. No model of detector clicks is inferred. The short class has port zero at least .4355945. The specific full-period device gives $1/3$. Allow .005 aggregate bias each **at the test tone**. The midpoint rule selects the short class above .38446392. With 2,000 independent bounded measurements the Hoeffding risk is below .000202 per direction, once calibrated. Compare these two alternatives only. A low reading challenges the joint premises of the short class. A high one rejects this specific competitor, not all long devices.

Here is a conservative illustration of the **separate** calibration cost. Require zero observed bad trials at every one of 24 settings. With known absolute systematic error $u<10^{-5}$ at the marks, use
$$
 L=\left\lceil\log(.004/24)/\log(1-10^{-5}+u)\right\rceil
$$
independent repetitions per setting. A false certification at any mark costs at most .004 by a simultaneous binomial bound. This requires 20,878,752 calibration trials at $u=0$, or 26,098,440 at $u=2\times10^{-6}$. [Table](fewteeth-test.csv) includes the separate held-out budget. The risk of an erroneous declared comparison is below .004202 by a union bound under these assumptions. This does not ensure acceptance of calibration. With true leakage close to the tolerance the zero-error scheme usually gives **no decision**. There is no uniform high power for that preliminary screen. Detector inefficiency at ordinary laboratory levels could defeat it on its own. For ideal zero-error calibration and either specified design, there is no preliminary failure. Lower precision variants are illustrative only.

Time-span calibration is independent physical input. The experiment tests an ordinary wave restriction and gives no evidence for a departure from quantum theory.
