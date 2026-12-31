# What does a 70/30 result actually tell us?

[One pulse](../ONE_PULSE.md) · [Plan](../RESEARCH_PLAN.md) · [Research record and replay](README.md) · [The energy that escapes](what-leaves.md)

Give a splitter 100 pulses. Whenever exactly one detector lights, put a tally next to its name. If A has 70% of the tallies, does that show each pulse chose one destination?

**No. An ordinary laser and two linked attenuators can give the exact fraction at every splitter angle and every brightness.** Here is what distinguishes the explanations in the calculation. Every result below is mathematical or simulated.

| Input at 70/30 | No lamp | A alone | B alone | Both lamps | A among sole marks |
|---|---:|---:|---:|---:|---:|
| One photon | 50.00% | 35.00% | 15.00% | 0.00% | 70% |
| Coherent pulse, mean one photon | 61.06% | 25.34% | 10.86% | 2.75% | 70% |

Rounding affects the row sum. Use the same local devices in both rows. Draw a uniform number $u$ between zero and one before each pulse. Give A transmission $u$ and B transmission $1-u$. Put an ideal binary counter behind each attenuator. The mean efficiency on either side is one half.

![Two identical lines for the fraction among sole marks separate when both lamps are counted](simplexloss.png)

## Why the triangle returns

For a laser, suppose the two arms carry means $x,y$. At fixed transmission the chance of no click on A is $e^{-ux}$. The chance of a click there is the area under a curve,

$$
 1-e^{-ux}=x\int_0^u e^{-vx}\,dv.
$$

To count A alone, multiply by B's blank probability and average over $u$. The integral now fills the triangle with corners $(0,0),(1,0),(0,1)$. To count B alone the same triangle fills up in the other direction. What remains outside the integral is $x$ for A and $y$ for B. That is why the relative frequencies match.

[The proof and converse](simplexloss.md) work with any number of ports. In this loss model, demanding exact agreement over independently varying inputs forces a uniform division of a common total efficiency. That total can vary, but cannot exceed one. Thus the mean efficiency of any one of three such ports cannot exceed a third. Testing calibration can be easier than measuring a tiny change in the conditional fraction.

In the [original comparison](../PRIOR_ART.md), the random shares helped pick one winner. Here the shares control sensitivity. Every lamp can respond. One geometry has two meanings and two different experimental records. Neither calculation explains why matter should store a fixed unit of action.

## The shortest check needs just a shutter

Keep the dim arm fixed. Open the other shutter until it carries eight times as much power. If the 8:1 rule holds among sole marks, at most one ninth of those marks go to the dim arm. Suppose that lamp still lights on one fifth of all trials. Even if every launch lights at least one lamp, a tenth of launches must light **both**. Of 100 launches the limiting example has 80 bright-only, 10 dim-only and 10 coincidences.

![Sharp limit for the dim lamp and a model with constant dim rate](dimarm.png)

[The four-outcome proof](dimarm.md) permits arbitrary shared fluctuations and includes an error allowance. Measure the dim lamp's total rate first, including coincidences. Changes in the field, electronics or gate timing can break the comparison. A global selection rule that simply renormalizes the two powers fails that check. For a single photon, blocking one path can cause a missed event. Renormalizing only the surviving events loses that information.

## Which assumptions mattered?

| Change one assumption | What we found |
|---|---|
| Let a material receiver store one step or many | [Every one-photon test agrees](tallmark.md), yet two photons can write twice in one version. |
| Let the second crossing be physically blocked | [A simultaneous pair](blockedpair.md) gives 32.55% blanks where two reset launches give 29.20%. At an earlier time the sign reverses. |
| Remove the need to prepare the pair | [Two half pulses](blankcurve.md) give a small test using coherent light. An intensity-dependent classical efficiency can also explain its sign. |
| Use identical independent detectors | [One unbalanced ratio](splitodds.md) cannot be exact over a brightness interval. The primary noisy simulation missed its rejection threshold. |
| Keep only one brightness | [A tailored response](onebrightness.md) can mimic every angle. It must sometimes respond less often to more photons. |
| Add a third port | [An angular scan](threepowers.md) closes that loophole. At a single setting, a proven discrepancy can still be too small to measure. |
| Let both detectors drift together | [Even arbitrary common drift](samegain.md) fails over an open range of input pairs when the responses match on each trial. Different transmissions on the same trial change the answer. |

## What this explains, and what it costs

A normalized two-arm amplitude needs a power fraction and a relative phase after removing the overall phase. The power fraction alone suffices for this direct count comparison. The relative phase matters again at a recombiner. The standard one-photon calculation uses two path amplitudes, a prepared excitation and the detector efficiencies. It immediately gives the first row. The coherent construction adds the brightness, one shared transmission coordinate and a specified Poisson response. It predicts all four outcomes for its own apparatus. It gives no improvement over standard optics for that calculation.

The triangle does simplify the **inverse** question of which apparatus can mimic the fraction. It also predicts an efficiency ceiling. It is a geometry of possible detector settings. The [time-history distance](what-sliding-loses.md) and [boundary representation](what-a-boundary-predicts.md) describe different aspects of the wave. We have no derivation linking them to a unique detector response, an energy spacing, or a shortest route in spacetime.

## Evidence and the next experiment

Each study links to its prior-work search, comparison committed before computation, code, table and failure cases. [Replay instructions](README.md#replay) give the environment. The nine numerical studies use seeds 66014 through 66022. Adding the stated bounds for all registered primary false rejections across 66N–66V gives less than $5\,10^{-7}$ conditional on the respective calibration budgets and independent launches. This does not include the probability of calibration failures, exploratory variants or other studies in the repository. No laboratory observations or claims of priority follow from these numbers.

Start with the shutter and log every record, including empty gates. Then reconnect the surviving paths coherently and vary their relative phase. Test whether a proposed fixed-action source and local readout can predict the joint record in both configurations with the same calibration. A successful phase calculation alone would leave the amount of action unexplained.
