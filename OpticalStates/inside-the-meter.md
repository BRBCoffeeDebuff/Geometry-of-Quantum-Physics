# What can returning light tell us about the inside of a detector?

[Research plan](../RESEARCH_PLAN.md) · [One pulse](../ONE_PULSE.md) · [Proofs, programs and replay](README.md#replay)

Imagine an optical memory that stores a pulse and gives it back. Halfway through storage, energy may have moved into a support or a neighboring receiver. If the light looks exactly right on its return, can we tell where the energy was?

**With only the light and a lamp reporting absorption, sometimes nothing distinguishes two very different answers. With a calibrated way to delay individual receivers, the geometry of two arcs can constrain the entire storage interval.** Getting from the first statement to the second requires a physical intervention.

## An experiment that cannot work

Start with 100 identical single excitations. Suppose on average 30 come out again and the lamp reports 70 absorptions. In one device the absorber keeps 14 excitations and its support takes 56. In a second device those two amounts are reversed. Both devices give the same lamp and outgoing optical statistics, even if the experimenter changes the input and makes every available optical measurement. [The construction](splitloss.md) rotates just the hidden outputs. A calorimeter on the absorber can tell the devices apart.

The shortest conventional argument is that a unitary on discarded outputs vanishes under a partial trace. Conservation tells us how much energy is missing from the light. Where it went needs another measurement.

## Give each possible destination two delays

For a different experiment, keep the light coherent during storage. Use a reference that retains a copy of the path label in an entangled state. Test whether the full returned optical state including that reference has its expected form. Measure one pass or failure per launch.

1. With no added delay, check that the light returns correctly.
2. Arrange the possible receivers along the round edge of a quarter disk. The horizontal coordinate tells us how much of a quarter turn of phase to apply for a full deposit at each receiver. Check the predicted return on fresh launches.
3. Repeat using the vertical coordinate. An unmonitored exit receives zero in both tests.

![A split between two receivers lies inside the circle and the gap shrinks as the number of receivers grows.](arcaddress.png)

If energy stays put, the phases from a split give a weighted average of the two locations. It lies inside the circle. Whole deposits are the only points on the arc. The [technical argument](arcaddress-proof.md) also shows why an unknown retrieval device cannot restore perfect optical agreement by changing the unobserved output. It must be the same retrieval device across settings, with no second way of learning the choice.

## The unexpected connection with shortest paths

Let energy move during storage. Its motion can change when a delay is applied. It is generally wrong to calculate its average location and then apply a phase there.

Imagine delaying the start of the perturbation while keeping its end fixed. For each of the two patterns, the final amplitude traces a curve, including all hidden components and the phase relative to the unchanged device. The speed of a curve depends on the energy present when the perturbation starts. A common budget bounds the sum of the two squared speeds. The ideal results demand two arcs whose squared lengths already use that entire budget.

**The curves must follow those shortest arcs.** The [proof](during-proof.md) then pins the energy of a definite input path to the named receiver at almost every intermediate time in the unperturbed experiment. No measurement of all those times is required. The inference concerns the energy distribution at each time separately. It does not give every pulse a classical trajectory.

![An early exchange, a late exchange and a steady split can give identical results. Reversing noncommuting controls changes the results in another device.](during.png)

Even small imperfections matter. A short complete visit to a neighbor can look identical to a continuous partial deposit. A finite error bar on the end measurements bounds the **time average** of misplaced energy. A claim about one moment needs more information, such as a known speed bound or a separate short probe.

## Three different meanings of distance

| Geometry | What varies | What the minimum explains | What it takes as given |
|---|---|---|---|
| [Light history](route.md) | A mathematical surface spanning a recorded time signal | Least integrated squared slope gives the energy of each difference divided by its angular frequency, summed over bands | Boundary waveform, mode calibration and an overall action scale for probabilities |
| [Path selection](../PhaseRouting/README.md) | The adjustment of a hidden complex residual | The least squared adjustment gives the candidate winning label | Gains and residual ensemble. The classical total action can be rescaled |
| [Storage curves](during.md) | The instant a local phase perturbation begins | Perfect phase responses can leave no room for a detour | A sharp energy budget, a calibrated generator, coherent control and quantum probabilities |

The last minimum is an inference from a measured response. The first is a way to compare wave histories. Neither gives a rule for light to select the earliest of several spatial routes. In an interferometer a later arrival can change the result.

## What nine investigations added

| Note | What was removed or tested | Result |
|---|---|---|
| [46I](splitloss.md) | Read out only the optical instrument | Identical visible behavior can conceal fourfold different mean local gains. |
| [46J](oneclock.md) | Allow continuous local energies | One full clock turn for a whole deposit detects every strictly partial value with positive probability under a sharp cap. |
| [46K](twoecho.md) | Use two preparations with a trusted reversal | A bright and a dark return force opposite whole assignments but leave their orientation ambiguous. |
| [46L](threechecks.md) | Remove the trusted reversal | Three ideal optical checks fix the orientation. A tilt can hide a large error at finite precision. |
| [46M](bothways.md) | Change the direction of the relative shift | A fourth optical test restores square-root sensitivity. Delaying the complement realizes it only with a closed two-body budget. |
| [46N](arcaddress.md) | Add many paths and allow spill | Two active patterns suffice with exact probabilities. Rounding their settings can erase the distinction. |
| [46O](crowding.md) | Hold total launches fixed | Two patterns have a fifth-power worst-case trial cost for path errors. Extra on or off patterns can reduce it to linear growth under ideal calibration. |
| [46P](coherentfault.md) | Test a coherent input spread over many paths | Even a complete exchange can hide from path calibration. Balanced patterns bound every input in the frozen model. The constants are large. |
| [46Q](during.md) | Allow motion during the delay | Two shortest arcs constrain the unperturbed assignment in time. A brief excursion defeats pointwise guarantees at finite precision. |

## Simplicity and experimental priorities

For a known apparatus the forward prediction is simpler in standard quantum mechanics. Apply capture, the ordered phase evolution and retrieval, then project onto the expected output. The geometric argument helps with the inverse problem when capture and retrieval are unknown. Both descriptions use the same $d$ complex path amplitudes, the same reference and an unspecified environment. Two active profiles plus baseline still require $d$ addressable bodies and calibrated local shifts. The optical observable is a probability. None of these comparisons predicts a violation of quantum mechanics.

* **For a specified hidden split**, [106 launches with a direct energy sensor](splitloss-check.md) distinguish the two 30% transmission examples under the stated calibration limits.
* **For a reversible optical analogue**, [38 launches](coherentfault-check.md) distinguish a particular coherent exchange at 16 paths. The same study gives a sufficient bound requiring billions for a worst-case guarantee. Those are very different objectives.
* **For the timing question**, [271 launches](during-check.md) distinguish no exchange from a complete exchange lasting a tenth of the controlled interval. Locating that visit needs a different temporal weighting.

These are separate proposed tests, each with model-specific errors and no combined significance claim. They are simulations and proofs. There is no observed detector anomaly.

## What this says about holography

A surface can record light well enough to determine a [pure optical state under quantum assumptions](from-silence.md). Even complete outgoing optical information can fail to specify energy inside a detector. The local delay adds access to the interior through a known physical coupling. It changes which questions the boundary can answer. Neither the surface representation nor the shortest arcs supply a gravitational dual, an action quantum, or the formation of an irreversible record.

The next economical question is whether the same clock, with an independently known **mean** energy, can justify the sharp budget used in the argument. The [live plan](../RESEARCH_PLAN.md) starts with the case of one stationary total and an explicit phase reference.
