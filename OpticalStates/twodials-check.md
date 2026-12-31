# A source-independent comparison with every launch retained

[Reader](twodials.md) · [Proof](twodials-proof.md) · [Initial screen](twodials-protocol.md) · [Frozen normalization](twodials-design.md)

## Apparatus

For the optical forecast use the [three-output map of 49C](phaseprice-proof.md) with source phase zero. Encode qubits in two modes with one occupied quantum per carrier, two blank carriers and a discarded three-level environment. A deterministic implementation is assumed, with no postselection on the Kraus index. Use a phase shifter followed by a balanced mixer and two counters at each receiver. A registered sign is the occupied exit. Randomize configurations after preparation. Log every output, local time, gate miss and invalid count. Ideal local doubles vanish. Different receivers can click together. Under independent erasure at efficiency $\eta$, each specified subset of $k$ working receivers has probability $\eta^k(1-\eta)^{3-k}$, with the sign law marginalized onto that subset.

The **arrow bound** needs no source model. It requires conditional independence, an instruction distribution independent of the setting and a common bound of one on the sum of squared local mean responses for the two axes. For the separate-axis test only the last two receivers need that bound. A common validity flag for a launch may depend arbitrarily on the instructions. Its conditional chance must be independent of setting and of sign generation. If a registered three-sign table is multiplied by a setting-dependent selection probability, the bound need not hold.

## How to score

For the common test choose $XXX$ with probability $8/11$ and $YYY$ otherwise. Assign these scores to complete records, grouping by the number of plus signs.

| Number of plus signs | 0 | 1 | 2 | 3 |
|---|---:|---:|---:|---:|
| $XXX$ | −1 | 11/12 | 1/12 | 1 |
| $YYY$ | 1 | −1 | −1 | 1 |

Give every incomplete or invalid record $13/22$. The arrow mean is at most $13/22$. Indeed the normalization in the [design](twodials-design.md) makes the excess conditional on a complete launch equal the raw witness excess divided by $D=22/9$. At fixed instructions, multiplying that excess by a common nonnegative validity probability preserves its sign. For the reference optic the mean becomes $13/22+\eta^3(5/48)/(22/9)$.

For the separate test choose $XXX$ or $XYY$ equally. If all signs are valid and the first is plus, score the product of the last two. Otherwise score $1/2$. The bound is $1/2$ and the prediction is $1/2+\eta^3/32$.

## Predeclared decision

At .90 efficiency and .005 absolute mean systematic allowance under each forecast, use the following [designs](twodials-test.csv). They compare the specified optical channel against the indicated restricted response rule.

| Configuration | Arrow ceiling | Optical mean | Threshold | Independent launches |
|---|---:|---:|---:|---:|
| Common | .590909 | .621974 | .60644176136 | 95,520 |
| Separate | .500000 | .522781 | .511390625 | 259,467 |

Above the exact midpoint reject the arrow model. At or below it reject the calibrated optical forecast in this comparison. The range of either score is two. For mean gap $\Delta$ and $N$ launches the one-sided risk is bounded by $\exp[-N(\Delta/2-.005)^2/2]$. Use .005 per design, hence at most .01 by a union bound. These are sufficient conservative counts. With the stated bias budget, the common comparison requires efficiency above .61681 approximately. No physical data have been collected.

Independently check the temporal and spatial mode preparation, ancillary carriers, reference phase and absolute phase drift, detector rates, unequal port efficiencies, dark events, false heralds, dead time, cross-talk and timing cuts. Bound total score bias, including any excess response beyond the disk and any biased sign loss. Under the ideal target law a reference phase error $\delta$ alone changes the common mean by $\eta^3(9/16+35/72)(1-\cos\delta)/(22/9)$. A small finite-angle calibration of a known optical analyzer does not certify the response of an arbitrary hidden mechanism. Unconditional local signs, misses and times should not change when only a remote analyzer moves. Use separately randomized analyzer controls to check this. If the combined bias cap cannot be justified, do not use the thresholds.

## Numerical record

Python 3.12.14, seed 4905. Run [twodials.py](twodials.py) and [twodials_plot.py](twodials_plot.py) per [Replay](README.md#replay). Six tables and a figure reproduced byte for byte in an isolated directory.

* [Ordered probabilities and scores](twodials-data.csv) use complex Kraus propagation and tensor effects. [Held-out phases](twodials-full.csv) and independent analyzer settings check the three-point formula to $10^{-8}$.
* [Controls](twodials-controls.csv) cover the target, the central Dicke isometry, [49D's fully separable channel](wholephase-proof.md), the diagonal imitation and a setting leak. The last one picks its instructions after learning the setting and defeats both tests. The common test on 49D is close to equality while still on the allowed side.
* [Grid search](twodials-grid.csv) refines the earlier finite separation calculation. For each orientation it optimizes over bounded linear coefficients and finitely many symmetrized triples of angles. A grid gap is an upper bound on achievable separation under that coefficient constraint. It can be spurious. The [rotation table](twodials-rotation.csv) and analytic counterexample check the diagonal design. Neither search is an experimental sample.

A positive score supports failure of the specified arrow response and independence conditions. Without the local response bound arbitrary shared tables for two common settings can be preassigned. These data alone cannot establish Bell nonlocality or a new quantum effect.
