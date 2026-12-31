# 35M · Which detector, and how much?

[Prior work and design](local-protocol.md) · [Proof and finite error](local-proof.md) · [Data](local-data.csv)

Take a pulse for which the **total** absorbed energy is known to be one candidate unit on every launch. The wave sends 70% of its action toward one detector and 30% toward the other. Can we infer that exactly one detector gets the unit and that the chances are 70/30?

**Yes, conditionally.** Here is a route that needs no competition between hidden arrivals and no symmetry between the two detectors. It does need a calibrated unit, a source with the stated total and two limits on how a small part of a wave can affect the readings.

## Break each detector into smaller ones

Give each small cell a number equal to the wave action reaching it in the calibrated units. This number can be different from cell to cell. It places two limits on a cell.

* Compare its input with a blank. The chance it receives positive energy is at most the cell's number.
* Shift its clock a little. The variance of the received energy, expressed in the proposed energy units, is also at most that number.

The [time drawing](curvature.md) gives the same coefficient for the two changes. Both limits require a rule connecting distinguishability to that drawing. The second also requires a physical link between the phase clock and measured energy.

Take a cell with number .01. If its mean reading is .01, it must get all that energy on at most 1% of launches. So when it receives anything, its average is at least one unit. Yet the variance limit leaves very little room for large amounts. Its mean squared deviation from a one-unit hit, counting blanks as zero deviation, is at most .0001.

We can even leave the separate means unspecified. If the whole beam supplies the correct mean and each physical detector agrees with the sum of its subdivisions, making every cell small forces the right means for the original detectors. At the same time it forces their individual readings to be whole numbers. No prior rule says how fractional readings should be rounded.

For the **one-unit total**, the integer alternatives are then just $(1,0)$ and $(0,1)$. Their means give their probabilities. The argument uses the action split already in the wave. It does not explain how to prepare a pulse with exactly that total or why a particular event occurs.

![A finite array can retain a small fractional total. With three units the same local tests allow two very different distributions of the number on the right.](local.png)

## Two ways this can fail to answer the bigger question

**Finite resolution.** In a row of 64 cells, choose one cell uniformly. Give it either 7/8 or 9/8 of a unit with equal chances. The two limits hold, and the total mean is one. Every single launch has a fractional total. At 256 cells the same construction works with a deviation of 1/16. These are different sources at different resolutions. A single fixed fractional law cannot keep passing as we subdivide without limit.

**Three arrivals.** Allocate the first two independently left or right with equal chances. Send the third to the right exactly when the first two disagree. Each arrival separately is fair and any two locations are independent. Even the means and variances for arbitrary regions agree with independent allocation. Yet the number on the right is always even.

| Number on right | 0 | 1 | 2 | 3 |
|---|---:|---:|---:|---:|
| Standard single-input three-photon split | 12.5% | 37.5% | 37.5% | 12.5% |
| Correlated control | 25% | 0 | 75% | 0 |

A [44-launch comparison](local-test.csv) of the frequency of odd readings separates those two ideal cases with at most 1% directional error, given a .02 total bias allowance. This tests a choice of allocation model. The alternatives already differ in some empty-region probabilities, though they both obey the same upper bounds.

[The preceding result](curvature.md) derived independent allocation using interchangeability of all equal cells. We can now say which part needed that assumption. The equal amounts and their means survive without it. Independence of several assignments does not follow from these local bounds.
