# 44E · When the amount and the destination follow from the same comparison

[Research plan](../RESEARCH_PLAN.md) · [Prior work](divider-protocol.md) · [Technical proof](divider-proof.md) · [Checks and experiment](divider-check.md)

Send fresh pulses into one input of an adjustable splitter. Leave the other input empty. Measure both outputs in the same units of action, including every blank. Start with a dial that sends everything to the right. Turn it gradually until everything goes left.

Two questions about the data give estimates of an action scale.

* **How quickly does the whole histogram change as the dial turns?** Compare neighboring histograms by taking the square root of each probability and measuring how far that vector travels. Divide the average amount by the average squared angular speed.
* **How far from the expected division does each pulse land?** If the dial sends 70% of wave intensity left, subtract 70% of that trial's total from the actual left reading. Square, divide by $.7\times.3$ and repeat across the sweep. Divide the average by the average total.

Use the splitter angle for speed and average both costs uniformly in the calibrated intensity fraction. The first scale can never exceed the second under the regularity and endpoint conditions in the [proof](divider-proof.md).

**If the scales agree exactly and changing the splitter preserves the entire distribution of the total, a unit and its allocation follow together.** Both readings must be whole multiples of that scale. For a total of two units at 70/30 the possibilities are

| Left | Right | Probability |
|---:|---:|---:|
| 0 | 2 | 9% |
| 1 | 1 | 42% |
| 2 | 0 | 49% |

The logic starts with arbitrary nonnegative readings. At equality changing the dial multiplies the weight of each possible reading by a simple power. Within each fixed total all these weights must still add to one. A fractional number of units would need a fractional power that cannot be the transform of a reading bounded by that total. This is the step that rules out fractions.

![Two independently computed action scales and the bias hidden by subtracting a measured mean](divider.png)

## A simple way to get the wrong answer

A device could send all the action one way or the other with the correct average. It **also** reaches equality for fixed input amount. It gives the entire pulse as its unit. Repeat with different amounts and demand agreement on the same scale. Another device could quietly move the effective dial. Centering each histogram on its own average would then hide exactly the bias that reveals the failure.

## What this buys

The [time history of light](../ActionScale/boundary.md) supplies two geometric lengths through a least-energy filling of the boundary signal. They describe a change of splitting angle and a relative phase turn. The leap from those lengths to equality for the meter still needs a physical explanation. An ordinary wave that divides smoothly and exactly every time falls outside this statistical model.

Conventional quantum mechanics starts with a number state and rotates its occupied input mode. Expanding the resulting power gives the table immediately. This conditional argument runs that inference backwards from the meter. It does not determine the source, the absolute value of Planck's constant, what causes an individual result, or why a detector should be optimal.
