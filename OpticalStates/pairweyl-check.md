# 42R · A finite uncertainty comparison

[Reader's explanation](pairweyl.md) · [Proof](pairweyl-proof.md) · [Frozen comparison](pairweyl-protocol.md) · [Simulation](pairweyl.py) · [Plot](pairweyl_plot.py)

## What to measure

Prepare one repeatable traveling mode or a periodic channel on each trigger. For each launch choose independently and uniformly one of two calibrated quadrature weightings proportional to cosine or sine. The intended linear observables have $[j(h),j(g)]=i\pi I$ in these units. A balanced phase-sensitive receiver should output the selected integrated field quadrature. Record the cosine of the dimensionless reading, with no conditioning on a large signal or detected energy. The score lies in $[-1,1]$. A pair generator meant literally as a real field can drive a classical receiver or be simulated. This alternative describes a proposed law of actual calibrated outputs. The auxiliary construction alone makes no such identification.

Do not measure the two settings simultaneously on two split copies without recalibrating. A vacuum input at a balanced splitter adds the missing fluctuations. Under the same pair forecast this gives an effective efficiency .5 and a score .5717, below the bound. Reusing an ideal noiseless classical copy would assume exactly the extra resource being tested.

## Decision and limits

Use the sole [frozen point](pairweyl-test.csv) at unit commutator scale, jump size six, .96 power efficiency and .01 radian maximum error in the **half** Weyl phase. The reference Gaussian gives .45594. The quantum upper bound for all states is .7106335 before systematic bias. The literal paired measurement model gives .7728915. On **13,491 independent launches** reject the canonical reading model above a mean of .7417624781 and otherwise reject this specific paired alternative in the binary comparison. With .005 allowed shift either way the worst margin is .0261290. Hoeffding gives directional error no larger than $\exp[-n\,\mathrm{margin}^2/2]\le.01$ using the unrounded calculation. All other comparisons are diagnostic. An intermediate result can warrant testing both calibrations. The bound never identifies a state from a low score.

Independently verify both weightings, gain and phase using known coherent drives and the device response, and the commutator or action scale by a specified independent physical standard. If that scale is uncertain the single-mode numerical decision is conditional. The general impossibility proof tests different profiles for different scales. Include spare-port noise, timing, input changes with the setting, electronic offsets, bandwidth and saturation. Record all triggers. If a fraction $p$ has arbitrary corrupted scores, the mean can shift by $2p$. For example .0005 corruption consumes .001 of the budget. [Finite gates](pairweyl-gate.csv) of half-length 2048 in Cayley time units with $R=1024$ cost at most .00246 in the mean under the model and less than $10^{-9}$ in phase. This leaves about .00154 for all other mean biases. A mean absolute error of the dimensionless readings no larger than .001 suffices for .001 in cosine. Certifying such calibration is separate from the launch count, and its failure probability must be added if uncertain. Changing the actual profile changes both the predicted alternative and the incompatibility. None of these checks has been performed on hardware.

The first diagnostic failure is loss. At .80 efficiency the [example](pairweyl-loss.csv) gives .69564 with no exclusion by this inequality. At .85 it clears the ideal limit but misses the bias margin. The second failure is weak jumps. Even at perfect efficiency size four gives .70052. The general [two-turn bound](pairweyl-cap.csv) for size one at $\kappa=1$ takes $\log_{10}R$ over $10^{11}$ in this sufficient construction. The proof of incompatibility at that size has little practical value as an experimental design.

## Independent checks

* [Grid](pairweyl-data.csv). Use the ordered double integral on the circle with the second grid shifted by half a cell. The kernel is $[4\sin^2((\theta-\varphi)/2)]^{-1}$. Compare with angular Fourier coefficients from Bessel functions. At 256 nodes the largest absolute discrepancy is below $10^{-14}$ including the two held-out sizes. The general proof's single-turn cost also agrees with adaptive integration by writing its two terms as a sine integral and an integrated cosine deficit.
* [Shot simulation](pairweyl-sampling.csv). In the compact chart set $u=|\cot((\theta-\varphi)/2)|$. Integrate over the uniform mean angle. This gives a Poisson intensity $du/a^2$ with independent uniform angle $\alpha$ and signed contribution $2ab\cos\alpha/\sqrt{1+u^2}$, using a shifted angle for the other quadrature. Draw the truncated point process directly and add independent Gaussian vacuum on the loss port. Compare to the logarithm of the characteristic function from integrating $[J_0(2ab\sqrt\eta/\sqrt{1+u^2})-1]/a^2$. Tail error after $U$ is at most $\eta b^2\arctan(1/U)$ by bounding the cosine deficit. At 100 the bound .0048 uses most of the bias allowance. At 4000 it is .00012. The seed 4213 simulations at 13,491 and 150,000 launches per case have maximum absolute discrepancy 1.46 estimated standard errors, comparing to their *truncated* forecasts.
* These tests use the already established quantum uncertainty condition and a different stochastic measurement law. A violation on simulated classical data is expected. An instrumental violation would first challenge the identification and calibration of the two readings, including the absence of setting dependence. Standard light has no predicted discrepancy here.

## Replay

In a disposable copy under the [study versions](README.md#replay) run from the repository root

~~~bash
export OPENBLAS_NUM_THREADS=1
python3 -B OpticalStates/pairweyl.py
python3 -B OpticalStates/pairweyl_plot.py
~~~

Six tables and one figure reproduced byte for byte.
