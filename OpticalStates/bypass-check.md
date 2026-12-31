# 36G · A finite test of a clock relationship

[Reader note](bypass.md) · [Derivation](bypass-proof.md) · [Protocol](bypass-protocol.md) · [Replay](README.md#replay)

## Set up the three alternatives

On [the three-state subspace](bypass-proof.md#a-common-time-shift-permits-a-cheaper-example), prepare an excitation at frequency 3 on the bypass. Apply a balanced splitter at that frequency followed by a half conversion of the signal alternative into the pair at frequencies 1 and 2, routing frequency 1 to the bypass. Compensate known phases. The three squared amplitudes in the stated order are $1/2,1/4,1/4$. The energy is three on **every** launch. Apply the unknown spectral phases to the signal and then reverse the preparation circuit. Passing means returning to the initial port and pattern. Resolve the other outputs and keep failures, no detections and multiple reports in the raw records.

Randomize either the common time origin or the three harmonic phases independently over a full turn in the prepared input. The common shift multiplies all three terms by the same phase. In the other experiment the middle term rotates relative to the other two by $\delta_1+\delta_2-\delta_3$. Averaging its cross terms to zero gives
$$
 f_{\rm independent}=1-\left|\tfrac12+\tfrac14 e^{i\phi_3}\right|^2-\tfrac1{16}.
$$
At $\phi_3=0$ this is .375 for **every** $\phi_2$. The unchanged readout already fails at that rate on identity. This deliberately dephased input and fixed measurement no longer meet the perfect-pass assumption. Switching to an identity-perfect measurement cannot restore sensitivity to $\phi_2$, since the density operator itself is unchanged by that phase after this averaging.

With $\phi_2=\pi,\phi_3=0$ and the common time shift only, failure is .75, against zero on identity. The main contrast is the fixed reversal under the two kinds of phase randomization. Both are ordinary quantum predictions. A test of the full all-frequency optimum would be a different task.

## Design and uncertainty

Randomize the two input settings independently of the device and use equally many independent launches per setting. Classify each failure fraction relative to midpoint .5625, predicting above for common time, below for independent phases. Keep the identity checks as separate calibration. With at most .002 adverse absolute bias per setting, 77 launches per setting suffice by the union bound $2\exp[-2L(.1875-.002)^2]\le.01$ for these two specified classifications. As a separate exploratory contrast against equal rates, a difference above .1875 rejects equality, and 137 per setting suffice with the same adverse biases and directional risk by the two-sample bound. [Sample calculations](bypass-test.csv). These are alternative analyses, with only the midpoint design primary. Misclassification rejects the corresponding calibrated rates within the declared risk. It does not isolate the physical cause.

Verify the relative phase combinations with independent probes, number conversion and leakage by driving each input separately, and resonant frequency matching, pulse timing, mode overlap, transmission, stray excitations, dark counts, missing gates and detector recovery independently. Unknown phase references leaking through a pump or a record of the randomizer invalidate an uncontrolled symmetry assumption. Include the measured intervals, including the unconverted fraction and phase drift, before applying a bound. The bias here is a design target, not a claim of achievable current accuracy. No laboratory data were collected.

## Reproduction

[Code](bypass.py) evolves the three-component column with two orthogonal mixers and separate phases, inverts the mixers and sums both rejected outputs. This effective subspace model tests the interference law. It does not model conversion efficiency of a particular nonlinear material. The [phase tables](bypass-twirl.csv) include the held-out phase pair. Two or more equally spaced samples per independent angle exactly cancel the relevant first Fourier coefficient. A single angle fails to do so. [Joint phase grids](bypass-grid.csv) test the simultaneous protection inequality. The lowest sampled ratio falls from .692 at 12 steps toward .666672 at 768, above the proved $2/3$. No trial interpretation is attached to those samples.

[Enumerating physical subsets](bypass-subsets.csv) through 12 harmonics independently reproduces the product failure rate. [Energy and idle probability](bypass-data.csv) use direct sums with a Hurwitz zeta tail check, including cutoff 37. Truncation omits the high-frequency tests entirely. When higher harmonics remain possible, a reversal there is undetectable by that finite probe. All converged finite tests use absolute tolerance $10^{-9}$.
