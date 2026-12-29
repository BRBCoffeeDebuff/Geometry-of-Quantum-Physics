# 34H · Predicting the zeros when the probe is almost dark

[Research record](README.md) · [Protocol and sources](counts-protocol.md) · [Proof](counts-proof.md)

An instrument cannot establish absolute silence. It can put a ceiling on a signal. How much does this tell us about the energy readings when we release the force?

**A guarantee at the setting tested.** Take a source with the [linear rotating force](dark.md), prepared in its unique lowest state with a nonzero vacuum component. Suppose the force is 0.5. Its ordinary oscillator prediction is a Poisson histogram with mean 0.25, including a 77.88% chance of zero. Suppose independent calibrations give

* total excitation strength for the lowering direction at most 0.0001,
* mean released energy and the response to the steady force each within 0.001 of 0.25, in free clock units.

Then the chance of zero must lie within **1.3 percentage points** of 77.88%. The same error limit holds for the chance of odd energy, of two or more units, or of any other group of readings. For this low mean there is also a version using just the mean and the strength. The force scale or some energy information matters. A perfectly dark oscillator with twice the response would give only 60.65% zeros.

Why does this work? An ordinary oscillator has a rule connecting neighboring bars in its energy histogram. The chance of one unit is the mean times the chance of zero. The chance of two units is half the mean times the chance of one. The weak probe limits the **combined error** in these rules. An established probability argument then bounds the error in the entire distribution.

## The dangerous extrapolation

![The prediction tightens as a link becomes weak. Increasing the force can still send the vacuum probability nearly to zero.](counts.png)

Allow a weak link to another set of states. Entering this set costs one energy unit, but the energy saved as the force increases is three times as large. When the force reaches about 0.707 the preferred set changes. A weaker link makes the change sharper.

At force 0.5 and link $10^{-5}$ the [simulation](counts-cross.csv) gives a bound of 0.00000304 and actual distribution error about $2.1\times10^{-11}$. Increase the force to one and the chance of zero falls almost to zero, versus a predicted 36.79% if we simply extrapolate. The largest discrepancy over groups of readings is now 72.06 percentage points. The lowering signal can be tiny **at both settings**. The second response and mean have changed. At every positive link strength the lowest state is unique and still contains some vacuum.

This is why [exact silence](dark.md) and silence within instrumental resolution have different consequences. Even a very good check at one amplitude can miss a change of state at another.

## A prospective check with finite errors

Fix the force and the vacuum test in advance. Use independent preparations for the [spectral scan](dark.md), the mean released energy, a force-response measurement and the final binary vacancy test. For the response, take minus half the derivative of equilibrium energy with respect to log force magnitude. Calibrate the time and action scales, the force at the sample and the spectral acceptance independently. Verify the release is rapid and the readout precedes relaxation.

The following [illustrative design](counts-test.csv) gives a joint error probability below 1% under the noise assumptions in the [proof](counts-proof.md). The first three error allowances are for the respective estimators. They do not guarantee that the instrument will return the required bounds.

| Measurement | Independent estimates | Total error allowance | Direction |
|---|---:|---:|---|
| Lowering strength | 1,873 complete scans | 0.0001 | Upper |
| Mean released energy | 2,089 calibrated estimates | 0.001 | Both |
| Response | 2,089 calibrated estimates | 0.001 | Both |
| Fraction in the vacuum | 9,247 releases | 0.020 | Upper |

Use the actual confidence endpoints. If they satisfy the example above, reject the combined calibrated source and readout assumptions on the low side when **even the upper limit** on the vacuum fraction falls below $e^{-0.25}-0.013$. With the stated final allowance that means an observed fraction below about 0.74580, counting unresolved releases as possible zeros. If spectral coverage or energy tails are unbounded, or the noise budgets cannot be demonstrated, this design gives no verdict. A raw unbounded energy reading has no automatic Gaussian error bound.

## Assessment

Standard quantum theory predicts a Poisson law immediately for an assumed coherent state. The new calculation bounds errors without assuming that state or the usual creation and annihilation algebra. Its margin is conservative. For [the repeated ladder](ladder.md) at 0.5 it permits an error of 0.174 while the true error is only 0.00578. At force one the bound there becomes vacuous. A classical spring alone gives a continuous released energy. Neither calculation explains why a detector makes one irreversible report. Energy bins and clicks remain different observables.
