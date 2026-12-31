# 35K · Can four readings tell us how energy divides?

[Protocol and sources](refine-protocol.md) · [Proof and finite error](refine-proof.md) · [Data](refine-data.csv)

Suppose we are trying to explain why light arrives in equal amounts. Starting with a list of tiny particles carrying energy would already settle much of the question. Start instead with actual readings on a row of energy meters.

Compare one cell, then two, four, eight, and so on. Every cell receives the same share of the input within its row. Make two demands.

* **Interchangeable cells.** Relabeling the cells in any way leaves the full pattern of probabilities unchanged. Having the same average in each cell is much weaker.
* **Consistent sums.** Add neighboring pairs of readings. Their joint distribution must agree with that of an experiment built with half as many cells.

The readings can be any finite nonnegative amounts. They may initially look like a smooth spread. We assume neither a number of particles nor a distribution of independent arrivals.

## Two checks on four cells

Take a proposed unit of energy measured elsewhere. Add up the readings in those units.

1. Compare how often the entire signal fits in the first half and how often it fits in the first quarter, using the total from each trial. If the total is two, independent unit amounts would fit in the first half one time in four and the first quarter one time in sixteen. The [first score](refine-proof.md) tests the relation for arbitrary fluctuating totals.
2. Subtract the right half from the left half. Square the difference. Large lumps make this number bigger. The second score compares it to the total, scaling down bright trials to keep the score bounded.

**Conditional result.** Suppose the two demands hold at arbitrarily fine resolution. If both four-cell scores have exactly zero average, *every row* has the statistics of a whole number of equal units scattered independently among the cells. The number of units can fluctuate from trial to trial. Conversely that model passes both checks. The calculation also excludes a diffuse component without requiring that very small cells must usually be empty.

| Input, total two units | First mean | Second mean |
|---|---:|---:|
| Two independent units | 0 | 0 |
| Half and one and a half | 0 | .125 |
| Smooth uniform energy | .0625 | −.5 |
| One double unit | .0625 | .5 |

For these controls use [27,868 independent launches](refine-test.csv) with at most .002 adverse error per score. A first mean above .03125 or a second above .0625 challenges the specified unit model with at most 1% family risk under the stated calibration. A finite null result cannot prove either exact equality.

## Where the argument breaks

Imagine our finest array has four cells. Place two independent units. Now replace each unit by a uniform smear covering just its cell. Every reading made so far is identical, including the total, both scores and the whole pattern of coincidences. At eight cells the smears divide exactly in half, while independently placed units can go to either child.

![The same four readings refine into a discrete or a uniformly spread pattern. The two laws differ in the products of neighboring readings.](refine.png)

Multiply two child readings. Does it matter if they came from the same parent? For independent units it makes no difference. With four original cells the smears give an excess of **.125** in squared energy units. The [same failure](refine-hidden.csv) can be moved just beyond any finite instrument's resolution.

## What changed?

We can replace the independent energy-packet premise of [the two-meter comparison](portion.md) by a symmetry of observable readings at every scale. For this inference the cost of that symmetry is high. In the laboratory a measurement at four or eight cells checks only a small part of it.

The conclusion is a statistical description. A continuous light wave followed by suitable threshold electronics with fixed payouts can have the same statistics if we record the electronic payouts. A complete account needs independently calibrated energy flow out of the wave. It also needs a reason for the candidate unit and for any individual report. Standard quantum optics predicts the table directly for the corresponding number inputs and calibrated controls.
