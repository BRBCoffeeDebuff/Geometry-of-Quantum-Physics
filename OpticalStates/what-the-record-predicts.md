# What can an earlier wave tell us about later answers?

[Research plan](../RESEARCH_PLAN.md) · [One pulse](../ONE_PULSE.md) · [Previous guide](what-the-probe-moves.md) · [Reproduce this chapter](#replay)

**A wave can carry a very accurate picture of a changing estimate at finite cost.** What matters is where the errors enter and who knows the meter's noise. These distinctions change what we can infer about a physical detector from the same sequence of clicks or signs.

## Try the short test first

Prepare equal paths. Take one reading, then seal the number that a separate recording line claims to give for the share in the second path. Take two more readings. The meter says yes with probability 0.2 on empty and 0.8 on full. Write $M$ for the sealed number between zero and one.

|Next two readings|Score|
|---|---:|
|Both alike|0|
|No, then yes|$2M-1$|
|Yes, then no|$1-2M$|

Fresh identical probes have equal chances of the two orders even if the recorded number reveals something about the occupied path. Their mean score is zero. A controller that uses a prepared list of answers can do something subtler. While choosing its present amount it ignores the very next answer to pass calibration, but uses the one after. In this example that gives a mean score of 0.1412. With a noisy hint it gives 0.0751.

![A signed comparison of the next two probes](twosigns.png)

[The proposed 5,000-launch comparison](twosigns-check.md) would distinguish the specified full list from fresh probes given the required controls. Nothing has been measured in a laboratory here. Ordinary drift or electronic cross talk can imitate a positive result. A [symmetric plan](twosigns-proof.md) can hide in the agreement rate and give zero. This is a test of one way to share information. It cannot establish full independence.

## Why worry about a hidden list?

[The time surface](../ActionScale/boundary.md) gives the action of a traveling wave by minimizing squared slope over a sheet. Its edge is the running integral of a signed field. Suppose we require another wave to write a changing estimated share as the average height of each time slice. Keep the physical height scale fixed. An exact recording of the ideal estimates costs more action as the slices get finer. Could finite precision remove that cost?

|What is allowed to change?|What survives?|
|---|---|
|The recorder can blur its writing.|[A simple causal ramp](softrecording.md) gives bounded action and energy at any fixed positive root mean square tolerance. The leading cost counts the logarithm of the smaller of the bin count and the reciprocal of the mean square error.|
|The fringe is imperfect. The actual shares are written exactly and each probe draws fresh noise even given prior amounts.|[Two weighted measurements](freshnoise.md) still force the cost to grow if the correlations stay close enough and nonzero contrast remains.|
|The controller knows some of the meter's noise through a hidden plan.|[Blurry hints](softlook.md) allow bounded action at every fixed positive dark-output tolerance, with the exact label law and calibration against the current amount and all earlier reports. The same hint must evolve consistently in this construction.|

The physical distinction is simple. Yesterday's hidden amount can contain information about today's noise even when yesterday's **reported answer** does not reveal that information. A prewritten list needs no backward influence.

## A way to find that extra information

A signed measurement of the recording field gives a stronger test. Compare changes of its height with changes in the probability inferred from the reports alone. A cheap recording at high resolution must [anticipate some of those changes](signedhistory.md). Otherwise it would have to pay the growing action cost itself. The comparison is linear in the measured field. It tolerates independent zero-mean readout noise but fails if the electronics import the sign sequence.

An earlier meter might legitimately know which path carries the excitation. [Ordinary complementarity](pathforecast.md) puts a limit on that explanation when future probes access only the path. Divide the signed score by the score for writing the ideal estimate. The result must be at least the square of the appropriately weighted relative interference contrast. In the 64-bin example the complete-list controller scores 0.154 against a required 0.297. At eight bins the same test misses the problem.

## End-to-end assessment

The time surface continues to earn its place as a way of calculating optical costs. Its use for a **second recording field** requires a real device, a height scale, a choice of time bins and an independent signed readout. Ordinary quantum theory for the repeated probe uses two amplitudes and diagonal likelihoods. It makes the basic predictions without any extra writing field. A preloaded controller adds a hidden sequence and memory with no improvement in those predictions.

The reader can check what has and has not been explained. The geometry prices a specified wave history. It has yet to explain why a source supplies a universal action step, how a single permanent receipt forms, or why a detector must use that particular history. These calculations give no evidence of additional spacetime directions or a discrepancy with quantum mechanics.

The next question returns to the [abrupt choice under path splitting](../RayGeometry/jumps.md). For the same dephasing history, does minimizing physical recording cost actually select a sudden whole-path result? The comparison must vary what the recorder writes. An outcome that changes with the recorder's coordinates would leave the proposed law incomplete.

## Replay

From the project root in the [recorded environment](README.md#replay) run

~~~sh
python3 -B OpticalStates/verify_predictive.py
~~~

The verifier regenerates eight tables and six figures in a temporary directory. It checks every byte against the stored outputs, including the seeded simulation. Each study links its prior-work screen, derivation, numerical checks, data and experimental limitations.
