# 36Z · A two-mode test with a noisy control

[Claim](multi.md) · [Proof](multi-proof.md) · [Frozen tests](multi-protocol.md) · [Code](multi.py) · [Plot](multi_plot.py)

## What to measure

Prepare both modes empty. Independently calibrate the device with known displacements on both quadratures of both input modes. Use the passive input and output bases of its displacement map, with diagonal gains 2 and 1.4 and their reciprocals. Confirm relative phases, losses and residual cross coupling with additional superpositions. Use a quarter turn on each intermediate mode between passes. The primary datum is whether **both** final detectors stayed quiet in a fixed gate. Include every launch, flag missing or censored gates and count them as failures of joint silence in the test. Check recovery time, launch timing, background, drive stability, gate length and spectral leakage independently. A clean result says little about what the device does to other preparations unless the full displacement and substitution assumptions hold.

The ideal quantum comparator transforms vacuum by the given symplectic map, rotates and repeats before attenuation. Its final state is vacuum. The ordinary noiseless zero waveform also returns to zero. For the broken control add a fresh centered Gaussian displacement after each pass with standard deviation .2 per real **measured** coordinate. At transmission .5 this corresponds to a pre-loss standard deviation $.2/\sqrt{.5}$. Calibrate the added reference independently by quadrature scans. These kicks preserve every waveform mean and the response to added shifts. They spoil the blank return.

## Primary size and power

Write $D=\mathrm{diag}(2,1/2,1.4,1/1.4)$. The end displacement $z=DJ\xi_1+\xi_2$ has covariance $\Sigma=.2^2(DD^T+I)$. The calibrated blank stays quiet with probability $e^{-|z|^2}$. Ordinary Gaussian integration gives

$$
q=\det(I+2\Sigma)^{-1/2}=0.68441998 .
$$

The effect is 31.56 percentage points of additional nonquiet returns. With independent launches and total baseline nonquiet probability at most .005, reject that baseline at **two or more nonquiet launches out of 14**. The exact binomial size is .002186. Even after subtracting .005 from the noisy failure probability, power is .95996. [Design table](multi-test.csv). The count of 14 is for one frozen contrast with known bounds. It excludes calibration runs, which can dominate. For example, 919 clean independent baseline trials without a failure give a one-sided 99% upper limit below .005 under a stationary binomial law. Loss of sensitivity, drifts and correlations require a separate calibration budget. A nonquiet excess rejects only the stipulated baseline, without identifying the noise source. Agreement cannot establish exact zero. The other angles and gains are diagnostics.

## Reproducible checks

Use multi.py and multi_plot.py as in [Replay](README.md#replay). The calculation uses exact formulas evaluated in double precision. Only the noise integration samples random inputs.

* [Circuits](multi-data.csv) use passive mixers at fixed angles .32 and −.42 radians and their specified multiples in the code. Diagonalizing by those known controls restores the programmed gains. One solver propagates the covariance before a final optical loss, the other propagates measured scan matrices at each device. Compare with the composite matrix on blank. The extra unit-gain mode and repeated gain 1.6 pass, including exact return and removal of unused outputs. Tolerance $10^{-9}$ absolute. These tests exercise the covariance rules, while the proof covers arbitrary available scans.
* [Loop](multi-loop.csv) uses two rotations from a real singular-value decomposition to obtain the same target gain 1.5 from gains 2 and 1.4. Compare forward using the first drive with inverse using the second. Independent discarded arms can be replaced with blanks or restored by the quarter turn. A hypothetical pair of scalar laws .25 and .75 gives a peak above one by loop five and negative variance at eight. Reversing the assignments already gives a peak above one on the first loop. Positive scan covariance only checks matrix positivity. Other admissibility checks can fail earlier. These inconsistent assignments are deliberately broken rules.
* [Independent integration](multi-noise.csv) uses fresh Gaussian draws with NumPy seed 360626 at 1,000, 20,000 and 400,000 samples. The last estimate is .684588 with Monte Carlo standard error .000294. It averages the conditional probabilities. Its sampling uncertainty differs from actual binary counting noise. No data here are laboratory outcomes.

## Negative result on precision

After each use introduce a kick with probability $\delta$, otherwise none. Conditional on occurring, the kick has independent Gaussian coordinates of standard deviation $1/\delta$. The single-echo probability of silence is at least $(1-\delta)^2$. The mean squared displacement is $\operatorname{tr}(I+DD^T)/\delta$. It is unbounded as the failure probability tends to zero. A measured energy bound would exclude this example.

After $n$ successive echoes, intervening net rotations preserve the size of accumulated noise. Conditional on any kick, the final covariance dominates $I/\delta^2$, so the conditional silence probability is at most $(1+2/\delta^2)^{-2}$. At $n=\lfloor1/\delta\rfloor$ total silence therefore tends to the no-kick probability $e^{-2}$, even though one echo approaches certainty. [Rare-error table](multi-rare.csv). This refutes uniform extrapolation to arbitrary lengths. Stability for a fixed number of stages under a stated energy budget is a separate question.
