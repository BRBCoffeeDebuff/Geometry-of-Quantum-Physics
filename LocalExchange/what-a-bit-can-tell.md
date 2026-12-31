# How much energy did the detector keep?

[One pulse](../ONE_PULSE.md) · [How to leave a mark](what-stays-behind.md) · [Proofs and replay](README.md) · [Research plan](../RESEARCH_PLAN.md)

A passing wave flips a little switch. You can read the switch and watch the entire wave come and go. Is that enough to work out how much energy was stored in the switch?

**Even perfect observations can miss the answer.** Here are two possible devices. Measure energy in units of the coupling between neighboring sites on a line. Crossing the first link changes two things at once.

| Device | Stored by the switch | Change in the wave's potential energy | Total step |
|---|---:|---:|---:|
| A | 0.25 | +0.25 | 0.50 |
| B | 1.25 | −0.75 | 0.50 |

On the far side, the switch is always up. On the near side, it is always down. Whenever one energy changes, the other changes with it. The wave encounters the same total step in the two devices. Even turning the phase of the raised switch by a prescribed angle gives [exactly the same response](offset.md). At the sample half turn both have a 45.41% return probability.

![The two prescribed-phase responses coincide. Free precession of a separately prepared switch separates them](offset.png)

## Let the switch choose the angle

Use a fresh device. Pause the link. Prepare the switch in an equal superposition of down and up with the wave still on the near side. That combination was unavailable on an ordinary launch. Now the switch's own energy difference turns the relative phase. The angle is the angular frequency times the wait.

In the example we set $\hbar=1$ and choose a wait of $\pi$. Switch A turns by a quarter of $\pi$, switch B by five quarters. The difference is half a cycle. An analyzer aligned to the first answer gives **yes with certainty on A and no with certainty on B**. Wait twice as long and the difference is a whole cycle. The contrast disappears.

Conventional quantum mechanics needs just the overlap of two rotating arrows. For a reference angle $\theta$ the yes probability is $(1+\cos(\omega T-\theta))/2$. A classical pair of coherent waves gives the same formula for a power fraction. Here the extra information came from allowing the wave and switch to disagree. A separately calibrated frequency can tell us the cost of raising this switch if we already know how frequency converts to energy.

## What if we cannot turn off the link?

If the contact is quiet enough, [ordinary unpulsed runs](after.md) can certify a useful approximation to a free wait. Finding the source empty on two occasions is insufficient. A reflected wave can visit the contact in between.

If the link always flips about a known direction, [one component of the spin](slope.md) measures the turn even while the wave is trapped. The derivative of that component is the frequency times another component. But with an orientation error of 0.4 radian the inferred 0.25 became **0.72**. [Using several preparations](axis.md) helps with an unknown fixed direction, at a precision cost and with some unresolved full turns.

So suppose instead that the interaction can turn in any transverse direction and can change during the wait. We must still know its maximum strength. An unknown extra rotation about the frequency axis itself could imitate the frequency exactly.

## The picture that helps

Plot the two observable horizontal spin components in a disk. Start at the rim. In a frame rotating with the switch's own frequency, [the maximum speed across the disk](disk.md) is proportional to the square root of one minus the squared radius. Right at the rim the sideways disturbance has no immediate effect on this projection. The wanted turn, in contrast, begins at once. A little wait helps. A long wait gives the disturbance time to disguise the answer.

There is a second way to start. Choose randomly among east, north, west and south. Keep your choice and turn the final analyzer with it. Each apparatus has to process whatever arrives, without a separate tag saying which preparation you picked. Averaging the results isolates how the switch carries phase from input to output. The [square root of that response](private.md) travels on the same disk at **half the speed limit**.

![With a private preparation choice, the two devices need longer before they can agree on every input](private.png)

Here the frequency difference and maximum transverse interaction strength are both 1 in matching units.

| At a wait of 0.5 | Smallest guaranteed difference in yes probabilities |
|---|---:|
| Repeatedly send the same announced equatorial state | 0 |
| Choose privately among four states | 0.07726 |
| Allow any state and an isolated entangled partner | 0.07726 |

The [proof](product.md) finds a pair of allowable devices so similar that no final measurement on the switch and partner can do better in one use. The first wait at which complete imitation is possible in this example moves from [0.3696](frame.md) to [0.7392](private.md). Give the device advance warning of the preparation and the four-state advantage can disappear.

For a proposed laboratory test, use the one wait of 0.5 and one yes-or-no reading per launch. A majority of **1,727** independent readings suffices to choose between the two specified frequencies with error below one in a thousand under either model, provided total bias in the mean of the signed readings is at most 0.003. This assumes the stated interaction bound, no extra frequency shift, fresh preparations, independent trials and no lost results silently discarded. [The calculation and controls](product.md#comparison-and-falsification) are proposals. No laboratory data were taken.

## Does this get us closer to an end-to-end explanation?

* **What geometry simplified.** Two coordinates, a speed bound and one angle settle a worst-case experiment even with many inaccessible degrees of freedom. Ordinary free rotation is still simpler when isolation is available.
* **What a boundary can tell us.** The ordinary launch encodes the total energy step exactly and loses the split. Even a perfect reconstruction of that boundary response cannot recover the missing number. A holographic account needs to specify which boundary operations carry that information.
* **What time means here.** The disk measures accessible changes of a detector response. The [geometry of light histories](../OpticalStates/distance-and-delay.md) measures differences between pulses. Neither distance identifies a shortcut for light through spacetime.
* **What remains assumed.** We supplied the bit, coupling, input, clock and quantum probability rule. The conversion $E=\hbar\omega$ still supplies an action scale. The proof gives a way to test a frequency. It leaves unexplained why a particular detector registers a single outcome.

A smaller next question is whether a passive probe can learn the split from the **existing mark**, leave it readable and account for all energy used in the measurement.
