# 39S · Controls, replay and a test with the light off

[Reader](replycost.md) · [Proof](replycost-proof.md) · [Lower bounds](replycost-bounds.md) · [Predeclared checks](replycost-protocol.md)

## A checkable difference

Use the apparatus of [39R](effort-check.md) and the 18-upper [time weight](replycost-trial.csv), zero outside one pulse duration. Sample the outgoing position at the deadline. Calibrate the mean response per unit amplitude with signed known pulses, the zero offset with the coupling disabled, the independent pointer and field variances with the input blocked, and the impulse response by a separate time scan. Confirm the added mean outgoing energy on a blank against $10.5\,\hbar/\tau$. The unit-amplitude energy of the incident signal bank is $18\pi\hbar/(\tau\log2)$. Resolution, timing, losses, recovery and residual shear must enter this calibration. Normalize by the measured slope. With actual calibrated strength $S_{\rm actual}\ge10.65$, add independent Gaussian noise of variance $(1/10.65-1/S_{\rm actual})/4$ before applying the thresholds. If the strength is too small the proposed comparison is inapplicable.

On fresh independent vacuum launches count the fraction of all attempts yielding code 15 or 16. Under the revised decoder this is $2\Phi(2\sqrt{10.65}\cdot0.05775)-1=0.293772$. The old table has width 0.070 per central bin and predicts 0.352243. This is a response to vacuum fluctuations and pointer uncertainty. These codes are controller records, with no interpretation as photon events.

For a prospective single comparison, preassign at most 0.003 absolute rate error in either prediction, including offsets, gain drift, non-Gaussian tails, missed and dead-time events. Keep the scheduled launches as denominator. If the recorded evidence cannot bound those errors, declare the check inconclusive. Set $r$ to half the rate difference minus 0.003. Use **3,849 independent launches**, the ceiling of $\log(200)/(2r^2)$. A frequency above the midpoint 0.323008 rejects the revised setting in favor of the old one under the two simple hypotheses. A lower frequency rejects the old one against the revised one. Use the [unrounded midpoint](replycost-test.csv) and call equality inconclusive. The two-sided Hoeffding bound at radius $r$ is at most 0.01 for either model. Outside both allowed intervals neither model fits. No error rate is assigned to further diagnostic scans.

A classical noise source with the same calibrated law predicts the same rates. This checks the threshold implementation. Testing the uniform reply guarantee would require far greater accuracy. Even an extra root mean squared waveform error of about $5.4\,10^{-7}$ in the $A$ norm uses up the certified slack by the triangle inequality. No experiment has been run.

## Failed variants and independent checks

* At $S=10.65$ a raw report equal to the reading has risk $1/42.6$. Even ideal scaled replies would then exceed the target. At $t=0.24825$ the original staircase with the stored template also fails. Use the same CDF bounds as for the upper calculation, $b>0.00466379$ from $2q-b$ and $|b-q|$, a nonnegative template loss and cross term at least $-4\,10^{-9}$. The certified excess exceeds 0.0001002176.
* Exploratory alternating prior and threshold adjustments on 401 strengths led to the new table. The prior weights increase at high-risk strengths. Set each level to its current posterior mean, then update each boundary toward the crossing of its adjacent conditional risks. Round after 5,000 iterations. Exploratory longer iterations near 10.63 and 10.64 did not resolve the exact threshold. A failed search never excludes another table. The [eight-strength control](replycost-check.csv) compares the two frozen rules, including the earlier operating point 10.8 where the original sampled peak risk is slightly better. The [lower bound](replycost-dp.csv) excludes 10.62 with 32 messages.
* For the frozen table, integrate by telescoping **upper tails** using SciPy at 8,001 amplitudes. Starting with $(c_0-t)^2$, add $[(c_{i+1}-t)^2-(c_i-t)^2]\Pr_t(Y>b_i)$ at every transition. At shared nodes the maximum difference from the independent Simpson calculation was below $4\,10^{-12}$ against tolerance $10^{-8}$. Intermediate midpoints were held out. The uniform proof also covers all unsampled amplitudes.
* For the lower bound, the fast and exhaustive dynamic programs agree on every report count up to 32 at 60 cells per unit. At strength 10.60, refining from 1,000 to 2,000 cells per unit improves the lower estimate of risk from 0.0214852 to 0.0214882. In the audit, independent clipping at isolated density endpoints lacked an interpolation proof. Discarding both ends of any affected interval corrected this and preserved the exclusion at 10.62. No grid point counts as a launch.
* For the general probe test we explored priors on 9, 11, 13, 15 and 17 equally spaced strengths. In the nine-point attempt a tangent in squared generator value failed away from zero. The eleven-point test has a global polynomial certificate. The result does not presume a Gaussian law for that generator. Neither witness search nor choice of control counts supplies a statistical significance claim.

## Replay

Use the [pinned environment](README.md#replay), Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. In a disposable copy from the root run

~~~sh
export OPENBLAS_NUM_THREADS=1 MPLBACKEND=Agg
python3 -B OpticalStates/pilot_cert.py
python3 -B OpticalStates/replycost.py
python3 -B OpticalStates/replycost_plot.py
~~~

The [original template](pilot-template.csv) is supplied. The first step verifies the sharper inequalities on that same template. [Solver](replycost.py), [integer and rational checks](replycost_cert.py), [scalar lower bound](replycost_dp.py) and [figure](replycost_plot.py) use no randomness. The code writes nine tables and one figure for 39S. All ten reproduced byte for byte. The [complete replay](verify.py) also regenerates the 39P input from scratch.
