# 29E · A distance that predicts a limit

[Plan](../RESEARCH_PLAN.md) · [Search and test design](reach-protocol.md) · [Proof](reach-proof.md) · [Code and replay](README.md)

Put four pictures of the same wave on a table. The first is the original. Each of the others has moved another half step. The pictures are holographic in one specific sense. They retain the signs and phases of the wave, so we can add and subtract the fields they represent.

Try to recreate the fourth wave by combining the first three. Adjust their weights to leave as little light as possible in the difference. **The light left over, as a fraction of the original power, is the largest possible surprise at the next step** in the following test.

## What counts as a surprise?

As in [29D](order.md), compare shifting the beam before and after a second operation. Correct the expected phase and look at the output that should go dark. Suppose it goes completely dark for every shift tested so far. Both operations are lossless and repeat exactly. We know the overlaps of the shifted waves with the original, including their phases. We have no other information about the apparatus.

The two orders agree on the part of the latest wave that earlier waves can reproduce. What remains is free to change sign in one arm. A full sign reversal sends exactly that remaining power to the dark port. A smaller phase change sends less. The [proof constructs both devices](reach-proof.md) and every intermediate case, with precisely the same calibration data.

Take an overlap of $\exp(-x^2/2)$ at each tested horizontal shift x. The vertical setting is one. Phase compensation is .90 times x in radians. Only the listed values are supplied to the inference.

| Shift | Overlap with the original | Compensated dark fraction |
|---:|---:|---:|
| 0 | 1 | 0 |
| .5 | .882497 | 0 |
| 1 | .606531 | 0 |
| 1.5 | .324652 | 0 |
| **2** | Unmeasured | **Anything from 0 to 4.5923%** |

For this example the best weights on the earlier pictures are approximately $.68729,-1.85770,2.10505$. The squared distance is $(1-e^{-.25})(1-e^{-.50})(1-e^{-.75})=.0459226$. It measures a mismatch in wave space. It is neither a flight time nor an instruction to a photon to pick a destination.

![The maximum dark fraction for one more step depends on spacing. In a separate example the order test almost always passes nearby and fails far away despite identical one-axis calibrations.](reach.png)

## What if the whole interval could be scanned?

Assume a perfect scan around zero in both controls, with continuous unitary groups. Add that each control's return amplitude on its own agrees with a convergent power series near zero. Then the [area theorem](order-proof.md) extends to **all** settings. The new assumption has independent content. A smooth, finite-width beam can fail it. An experiment cannot certify it merely by fitting finitely many overlap measurements.

There is also a sharp difference between perfect and almost perfect scans. Give a Gaussian beam a plate that reverses its phase ramp only beyond eight standard deviations from the center. The ideal and altered plates give **exactly the same single-axis return amplitudes everywhere**. Within one width of horizontal shift, the dark fraction stays below $2.56\times10^{-12}$ for every vertical strength. At 16 widths with a suitably reduced strength it reaches **99.05%**. As the phase reversal moves out, the failing setting moves too. The [example](reach-tails.csv) rules out a uniform guarantee over arbitrarily large controls.

## What could a real experiment reject?

An optical analogue can measure overlap by comparing a shifted wave with a reference split from the same preparation. Scan the relative phase for a complex overlap. Real parts alone suffice for the displayed weights. A detector at the output of the order comparison measures a separate power fraction. Standard linear optics and the quantum one-photon model both use the same propagated modes. For a specified device the conventional calculation is just their squared difference divided by four. Our distance bound answers what is possible across **all** compatible devices.

Here is a conservative single-photon counting design. Assume the same stable input and transformations in every run. Use a heralded photon in a defined spatial mode, a coherent order interferometer and a fixed gate triggered by the herald. Log both exits including misses, double detections and out-of-window times. A dark hit counts once even on a double detection. Score missing trials as zero. Calibrate input purity, path loss, arm balance, detector and mask response, dark and double events, timing, phase drift and recovery separately using bypasses, blank gates and a source monitor. Failure of the following independently verified budgets leaves the test inconclusive.

* For each of the three real overlaps use **97,290,301** independent heralds and the difference of the two output bits in $[-1,1]$. Ideal single-photon means equal the real overlap. Allow .0001 absolute systematic error, require the observed means within .0005 of the nominal values, and budget .0004 statistical error. Hoeffding's two-sided bound for each is $2\exp[-N(.0004)^2/2]$. Combined failure probability is at most .0025. On passing, the true errors are at most .001 up to that confidence allowance.
* At each of the three nonzero training shifts require zero registered dark hits in **78,776** independent trials. Require a hit probability at least .90 times the true dark fraction. A true rate above .0001 would evade this gate with probability at most $(1-.90\times.0001)^{78776}$ per setting. Allocate .0025 total. Background can easily make this gate impractical.
* With both calibrations passed, the [noisy upper bound](reach-bias.csv) is **.128047** rounded upward. In the held-out setting allow .005 further absolute error in hit probability. Use the [preselected ordinary projection](reach-cost.csv) and reject for **26 or more dark hits in 114** independent trials. Conditional on valid bounds the binomial size is below .00384. Including calibration failures gives size below .01. Against a true .30 rate the held-out power is at least .9553 given the calibration gate passes and the bias bound holds. A failure to reject does not imply an exact area law. A high count challenges repeatability, unitarity or the interferometer assumptions jointly.

This is a negative practical result. The illustrative design consumes **292,107,345 heralds** before separately characterizing detector systematics. This is an upper estimate for one procedure, with no claim of optimality. If the only training guarantee were .005 dark probability, the bound with the same coefficients would rise to .8863. The next experiment to consider measures the small difference field directly.

## Reproduction and simplicity

[Direct matrices](reach.py) build two finite interferometers by extending the same shift and then exponentiating independent generators at fractional times. A separate [construction](reach_precision.py) builds the pulses from the measured overlaps by orthogonalization at 70 and 110 decimal digits, then propagates in double precision. Neither uses the predicted dark rate in constructing the device. The [first run](reach-data.csv) passed 120 random complex cases and 44 of 60 Gaussian grids. Six failed the numerical tolerance and ten had a smallest computed eigenvalue too close to zero for that construction. The [second method](reach-precision.csv) resolved all 60, including all 16 difficult grids, with maximum absolute endpoint error below $4.3\times10^{-14}$. Three rank-one matrices had zero residual to roundoff. A [shared spectator](reach-spectator.csv) and [96 perturbed pulses](reach-noise.csv) checked the noise assumptions. Spatial integration split at the phase jumps used 64, 128 and 256 nodes per interval, with tails beyond 14 standard deviations contributing below $2\times10^{-44}$.

**What became simpler?** The finite calculation uses three overlaps, three order checks and one phase increment. It avoids fitting a device of unknown dimension. Conventional projection geometry already supplies the shortest calculation. This is a useful explanation for a bound on a future reading. Neither a probability law for a single event nor a universal amount of action has been derived. The boundary pictures serve as a way to combine complex amplitudes. A gravitational holographic duality is unnecessary here.
