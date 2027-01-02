# What a dark return tells us

[Follow one pulse](../ONE_PULSE.md) · [Research plan](../RESEARCH_PLAN.md) · [Research record and replay](README.md)

Send a wave out from a central oscillator to two branches. Give the left contribution a quarter turn forward and the right one a quarter turn back. Now bring them home. **What would you guess happened if almost nothing came back to the center?**

There are at least two possibilities. Nearly equal signals might have cancelled. Or the apparatus might have lost most of the signal.

Try the same experiment on another group of randomly chosen launches, leaving out both turns. If the wave now comes back almost perfectly, the loss explanation is in trouble. Comparing these two averages can tell us how often both branches carried a substantial fraction of the original wave. We can do it without knowing which branch the distance rule favored.

![The guarantee from opposite turns depends on the return with no turn. With strong damping neither setting returns much signal.](zeroreturn.png)

## One picture explains the ideal case

Imagine three arrows on graph paper. The portion left in the center points right. The portions in the two branches point up and down. In the ideal reversal their lengths are the three fractions of the original action. Together the lengths add to one.

* If the tip of the sum is close to the origin, the arrow pointing right must be short. The vertical arrows cannot cancel it.
* The vertical arrows must nearly cancel **each other**. Each must therefore have length close to one half.

Here is a worked example. Suppose one branch got only .20. The best way to hide that imbalance is to leave .30 in the center and send .50 to the other side. The sum points .30 right and .30 up. Its squared length, the returned fraction, is .18. Sending even less to the smaller branch only increases this minimum.

In a [simulation of the original 70/30 sweep](quarterreturn.md) at duration 8, the average returned fraction was about .00589. Each failure to get over .20 on both sides would cost at least .18 in return. At most .00589 divided by .18 of the grid can fail. **At least 96.7% of the grid must have shared substantially.** Reading all three stored fractions confirms 100%. The separate [continuous-input proof](../PhaseRouting/FollowUp/deposits.md) uses more information about the generator.

## How much reversal do we really need?

In the ideal experiment we could omit the zero-offset group. In a real one, keep it. If the two prepared waves differ only by the specified turns, the same passive apparatus cannot reliably separate them unless they point in sufficiently different directions. The geometry of that separation gives a [sharp bound including loss](zeroreturn.md). This argument uses a [known theorem about two states and one measurement](zeroreturn-protocol.md).

| What changed in the simulation | What the two mean returns guarantee |
|---|---|
| Duration 8 with the intended reset | Both branches above .20 in at least 96.7% of the grid |
| Same preparation with 11% weaker reset links | At least 72.38% |
| Duration 32 at a tie with damping on one branch | No positive guarantee. The smaller branch held only .136 |

If the reset can tell which setting was chosen, the argument breaks. It can simply block the second group. Even a wave that never left the center then looks like a perfect split.

There is a second distinction. A rotor records how much action passed through its coupling, while a branch reading tells us what was still there at the turn. In the damped example the second rotor gained .619, with .483 leaking out of the branch and .136 left in it. This accounting assumes a particular signed force on the rotor. An externally programmed optical device can reproduce the returns with no rotor at all.

## Can we tell whether a pulse stayed whole?

Some instruments cannot reverse the intermediate wave. We also tried attaching phase references to stored deposits. A useful shortcut is to choose at random whether to measure the left amount, the right amount or their sum. If the only positive value ever seen is one common amount, both sides cannot be positive together. Their sum would be too large.

| Question | What the comparison exposed |
|---|---|
| [Does a second color give the same amount?](colorbalance.md) | Changing the sensitivity can hide a different amount at every setting. An independent energy ratio helps under a whole-delivery assumption. |
| [Can two phase pointers fix an unknown amount?](twochords.md) | Two circles can meet only at the blank and one active point under the exact conditions in the proof. At finite accuracy extra turns can hide a split. |
| [Can we remove the invisible full turns?](randomdial.md) | A continuous random dial can reveal different positive amounts. A finite digital grid still needs a range check. |
| [Can one probe do the job?](oneprobe.md) | Two rival sources agree at 7.5% and 11.25% on the first two tests. A third yields 13.125% versus 13.8%. Very high sensitivity can wash out the difference. |
| [What if we remember which port we tagged?](portproduct.md) | Comparing independent turns on both ports with a turn on one random port restores sensitivity to a large split in that example. |

For the original reversible wave, the two return settings require less apparatus. For stored deposits the last comparison asks directly about the meters. Neither route explains why an active amount should be universal.

## Where this leaves the larger theory

Classical wave optics and ordinary single-excitation quantum mechanics both calculate the central return by applying the same linear map to the same three complex components and squaring the resulting amplitude. In the quantum experiment the branch fractions describe possible occupation measurements for each preparation. This experiment does not predict two clicks on a single launch. The three-arrow picture simplifies an inference about the waves. It leaves the problem of an individual irreversible record open.

A distance between [wave histories in time](../OpticalStates/one-signal.md) helps predict interference. Choosing just the shortest arm [before recombination](../TemporalPaths/minimum.md) loses information needed for that prediction. The two returns use geometry in the space of amplitudes. They establish neither a shorter path through spacetime nor an extra time direction. The [holography program](../RESEARCH_PLAN.md#holography-as-a-core-geometric-question) asks what boundary information can fix about the interior. This example shows both the power and the limit of a boundary observation. The same returns can constrain the internal wave and leave the mechanism that paid the detector undetermined.

**Next test.** Bound how much the reset or the prepared wave can change with the setting. Find a calibration that checks this independently before interpreting a dark return as evidence of sharing.
