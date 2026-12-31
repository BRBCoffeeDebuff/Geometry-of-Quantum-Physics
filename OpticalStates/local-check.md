# 37I · A local clock experiment and its limits

[Plain account](local.md) · [Derivation](local-proof.md) · [Comparison set before calculation](local-protocol.md) · [Simulation](local.py) · [Figure](local_plot.py)

## Proposed instrument

Start with a programmable optical or microwave analogue, two defined equal-frequency input modes and two physically isolated stores. Launch independent phase-randomized coherent pulses of mean occupations .5 each. Fix the inspection time after coupling has ceased. Use one protected reference qubit, two controlled input phase gates, two controlled local generator gates, a classical correction using the report, and one binary readout per launch. Four fresh continuous settings are required per launch. Interleave controls for blank phase, known occupation, energy calibration, bypass, crossed stores and a missing record. Isolate the qubit while the device operates. Independently vary pad energy holding the report fixed to expose an imitation gate. Independent calorimetry on separate runs is simpler if available.

Calibrate the generator and energy origin separately at each pad, against a frequency and energy reference. The phase operation must include all energy-bearing parts to which the claim applies. A dispersive rotation responding to the occupation of a single oscillator probes only that oscillator unless its energy exhausts the pad. A controlled evolution of an entire macroscopic receiver is not demonstrated here. A finite gate on a freely leaking pad measures a different history. Work and noise of the controls, variation during readout and the initial pad state must be independently audited. A phase setting is dimensionless. For a gate generated directly at angular speed $\omega_k$ the largest requested magnitude per local operation corresponds to $\pi/\omega_k$ seconds, in addition to receiver and control overhead. Parallel implementation and gate speed are hardware assumptions.

Use clock-scheduled launches and retain every shot. A missing or invalid label or missing reference measurement counts as failure. The bit is minus in the recombined reference. This is a qubit readout rather than an inference from two photon counters. The Poisson law includes multiphoton launches and blanks. Control for false minus, missed minus, qubit readout confusion, reference loss of coherence, live time, timing offsets and apparatus recovery with independent calibrations. Audit any record-dependent latency. No selection by label or receiver activity is used.

## Effect size and decision

With a complete pad swap the test fails with probability one half unless the two occupations agree. For independent Poisson means $a,b'$ this gives

$$
F_{\rm swap}=\tfrac12[1-e^{-(a+b')}I_0(2\sqrt{ab'})],
$$

by summing the equal-count terms. $I_0$ is the modified Bessel function. The [primary pair](local-test.csv) is $0$ versus $.2671201962$ for $a=b'=.5$. Reject ideal in favor of full swap above .1335600981 and reverse below, with equality inconclusive. At combined absolute bias .005 a sufficient size is **140 independent launches** by the one-sided Hoeffding bound $\exp[-2N(F_{\rm swap}/2-.005)^2]\le .01$. Calibration costs extra. The same probability is possible for a complete label swap, so a high result alone cannot diagnose the fault. These are conventional quantum predictions and simulated controls. No experiment was performed.

For an independently randomized 1% swap the excess is only .00267120. Under .005 bias the intervals overlap even at infinite sample size. At .0005 bias the same sufficient design needs 3,297,751 launches. These are alternative designs, with no second rejection route. More general inference uses the measured rate plus the bias and $\sqrt{\log(1/\alpha)/(2N)}$ as an upper confidence bound. Even with zero failures the Hoeffding upper bound at 140 shots is .13325 at 99%. The [joint binned 1% bound](local-proof.md#finite-tolerance) would require a failure probability upper bound at most $9.17\times10^{-7}$. A large swap is far easier to detect.

### Error budget

An absolute phase error $r$ in the net interference argument costs at most $|r|/2$ in failure probability. Visibility error costs half its size. Charge changes in the input probability law and reference readout by total variation, with additional allowances for altered gates, missing records, state drift and imperfect control of the generator. An uncontrolled dependence of the tested operation on clock settings invalidates the proof. A fixed .96 visibility creates a .02 failure probability even on correct capture and violates the nominal bias budget.

If each angle differs by at most $s$ from the ideal draw and $\|n-j\|_1+\|y-j\|_1\le B$ on a calibrated domain, the additional bias is bounded by $sB/2$ there, plus any probability outside the domain. This uses the same digital setting for the control and correction. Separate correction errors require additional bounds on the label sizes. No uniform small-error claim follows for an arbitrary unbounded pad from finite resolution. Verify the budget before applying a sample-size claim.

## Numerical failures and checks

* [Deterministic sums](local-data.csv) use exclusive cutoffs 3, 6, 12 and 24 per mode. At 24 the deterministic identities agree to $10^{-9}$. The held-out means .25 and .75 give .27992085 for a swap. Half the total deposited on each pad gives .18248841 on equal means. A common setting across both arms misses this and both forms of swapping. Diversion to a hidden store gives .31606028. A battery paying the correct pads gives zero. A control told the label instead of interrogating the pad also gives zero with empty pads.
* [Random interference](local-samples.csv) evolves two complex reference amplitudes, combines them at a balanced mixer and samples a binary result. NumPy seed 3709. The 48 disjoint runs cover both means, 12 mechanisms and sample sizes 4,096 and 65,536. All fall within simultaneous two-sided Hoeffding margins at family error .01. The full swap gives .2658844 at the larger equal-mean size. For an additional uniform continuous energy on the first pad between 0 and 1 step the independent integral is $(1-\operatorname{Si}(\pi)/\pi)/2=.20525506$, observed .20767212.
* [Grid test](local-angles.csv) uses $M$ equally spaced phases starting at $-\pi$, with even $M$. The matrix calculation and a cosine sum agree within $10^{-9}$. For fixed .25-step displacement the average goes from .05564 at four settings to .04984193 at 1,024, approaching .04984184. Yet a displacement of $M$ steps is invisible on each such grid, even for large $M$. This is a failure of uniform convergence. Grid nodes are deterministic, not trials.
* [Superpositions](local-rotate.csv). Rotate the two single-excitation measurement vectors by .02 radian and fill the pad named by that measurement. For a 70/30 state the first probability ranges from .68151 to .71817 as the relative phase changes. The failure probability is .000073566. The label bound .02828 and joint window bound .08958 cover the error. Conventional optics gets the same probabilities by squaring the rotated amplitudes.

Run local.py and local_plot.py as in [Replay](README.md#replay). The deterministic grid check uses a separate generator initialized with 3710 for the common circuit function. No random draws are needed on that branch.
