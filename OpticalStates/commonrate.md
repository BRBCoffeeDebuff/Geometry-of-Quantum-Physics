# 44A · What changes if the arrows have to fit together?

[Program](../RESEARCH_PLAN.md) · [Previous nine studies](winding-and-selection.md) · [Prior work](commonrate-protocol.md) · [Proof](commonrate-proof.md) · [Checks](commonrate-check.md)

Imagine that every preparation and its matched binary test share a single unit arrow. The arrows may need many dimensions. All that matters is that the dot product of **the same arrows** gives twice each measured yes rate minus one, for every pair of settings.

Previously we allowed a different drawing for each group of four settings. Requiring one consistent drawing everywhere changes how a calibration error spreads. We can now bound the error in one probability by a constant times the error in the other. This is a much stronger physical assumption. It is possible to disprove it on a finite table by finding a negative eigenvalue beyond calibration errors.

## A worked comparison

Rotate the source and analyzer together at random. Suppose their mean match rate at 120° is 25.5%, half a percentage point above the qubit value. What can the average be at the 70/30 setting?

| What is assumed | Allowed mean |
|---|---:|
| Three local sum inequalities from [43Z](seventyrate.md) | 52.45% to 86.75% |
| One consistent drawing for all settings | 68.784% to 70.200% |
| Also require reversing the analyzer to swap yes and no | 69.177% to 69.842% |

The first row is an outer allowance from the sum inequalities. The last two rows have attainable endpoints in their respective mathematical models. The extra reversal rule means that **70% is a ceiling** at this setting, even if we do not know the 120° rate. Exact attainment then forces the usual binary rule on the entire sphere. Each statement about a rate here uses the average over rotations. The geometry need not give the same probability at every absolute orientation.

![Sharp probability bands and the number of calibrations in three conservative designs](commonrate.png)

## Why this can work

A classical result about spheres says that rotation averaging a common drawing breaks its contrast into a mixture of simple angular patterns. Each pattern has a nonnegative weight. Only the first pattern reproduces the qubit value at 120°. At the other angle, every allowed pattern under the reversal rule lies below the first one. There is no cancellation capable of hiding an excess.

The large savings in the figure concern the same two-sided precision task. They do not include the cost of establishing that **one** geometry works. That is a reason to look for a physical mechanism for it, or to reduce the premise. For a single qubit the conventional trace rule already predicts both rates in a line. The geometric result explains a restriction on alternative probability tables. It does not supply an action unit or a reason a particular detector clicked.
