# 35B · Same distances through time, opposite answers about recovery

[Prior work and frozen comparison](delays-protocol.md) · [Derivation](delays-proof.md) · [Four-path receiver](silence.md) · [Research record](README.md)

**Draw a wave and slide it by a third of a period.** Slide it by a third again. We now have three versions of the same wave. Add an empty fourth possibility. For every pair of drawings, take the running total of their difference and calculate the [minimum stretching cost of the sheet](../RayGeometry/route.md). There are six numbers.

Can those numbers tell us what the meter can do? In our earlier example we also used a phase around the triangle. Perhaps using genuine time shifts of one wave already builds in that phase.

Here are two different periodic waves. A clock sets the frequency unit. The columns give the fraction of wave action in each tone.

| Wave | 1 | 2 | 4 | 5 |
|---|---:|---:|---:|---:|
| I | 1/3 | 0 | 2/3 | 0 |
| II | 1/6 | 1/3 | 1/3 | 1/6 |

Both have a quarter unit of action, the same mean energy and the same variance of measured energy. For each the distance squared from the empty wave is **.25**, and between any two marked times it is **.75**. All six costs agree.

![Two clock spectra, identical squared distances at one and two thirds of a period, and a different interference result in each direction. The dotted line at a quarter of a period reveals that the distance curves differ.](delays.png)

In a third of a period, tones 1 and 4 point the same way around their phase circles. Tones 2 and 5 appear to turn the other way when we sample only those instants. A chord has the same length either way. In wave I the signed turns add. In wave II they cancel.

## What changes at the instrument?

Use each clock in turn to mark the paths of a single excitation. For path 0 there is no light. The other paths set the starting time of the light to zero, two thirds and one third of a period, respectively. This order fixes the sign of our analyzer. An auxiliary drive supplies the light. We use ideal periodic modes and a fixed phase reference.

| At the same six distances | Wave I | Wave II |
|---|---:|---:|
| Plus output when a cyclic pair is compared a quarter turn apart | 57.38% | 50% |
| Best certain path answer rate with equal efficiency | 0.182% | 1.135% |
| Can the original wave always be restored by phase instructions when the reader stays silent? | No, even if it never answers | Yes, even at the best answer rate |

The meter has access to its light and sends classical messages to the path apparatus. A device that can coherently undo the entire interaction has different powers. This is all ordinary quantum mechanics.

## The simplest test and the simplest repair

Pick one of the three cyclic pairs at random, send a balanced path excitation and use the same quarter-turn analyzer in both experiments. Average plus readings over **every** launch. Randomize the two spectra independently of the path selection. Calibrate energy, all six distances, source purity, timing, mode overlap, phase reference, path disturbance, detector response and leakage. Interfering each path separately with the empty alternative checks the phases set by the controller. The reversed order is a sign check. A stray path phase can mimic the effect.

Use [3,779 independent attempts per wave](delays-test.csv) with total difference bias at most .002. Reject the equal-score rule if the lower possible difference I minus II is above .03691067. Reject this specific coherent calculation if the upper possible difference is below it. Use the unrounded table threshold and include missed, ambiguous or multiple readings as unresolved in the range zero to one. This bounds directional risk by .01 for each prediction, conditional on calibration. The diagnostic settings are separate. No experiment was performed.

**One more distance suffices for these two designs.** Try a quarter-period shift, the dotted line in the plot. The squared costs are 1/6 and 1/2. For this calibrated family that extra number even predicts the missing phase. For general positive-frequency waves the complete curve of squared distances at all delays determines the complex overlaps of translated copies. The [proof](delays-proof.md) explains why.

The result rules out relying on just the distances between the four available labels. It keeps alive a more interesting idea about time. A richer record of distances along a history can supply phase information that is invisible in any one chord. We still supply the positive-frequency rule, the coherent source, the coupling to the meter, the unit of action and the law for reading the path. No light travels a shorter physical route in this calculation.
