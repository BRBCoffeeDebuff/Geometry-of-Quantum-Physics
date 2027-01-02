# What the search can and cannot certify

[Reader](shadowmedian.md) · [Proof](shadowmedian-proof.md) · [Literature and protocol](shadowmedian-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B shadowmedian.py
OPENBLAS_NUM_THREADS=1 python3 -B shadowmedian_plot.py
~~~

[171 rows](shadowmedian-data.csv) · [Code](shadowmedian.py) · [Plot](shadowmedian_plot.py) · [Protocol](shadowmedian-protocol.md)

For random configurations choose three vectors, balance them by a fourth, and use normalized lengths as the weights. Put sites in those directions at variable positive distances and scale to unit cost. The zero vector is a geometric median by construction. This sampling deliberately explores balanced directions. It is neither uniform nor exhaustive.

* Check planar examples by direct integration with all ordering breakpoints and the polar average $\pi/4$. For noncoplanar examples independently use a second formula. Sort weights $a_1\ge\cdots\ge a_4$, subtract $r=\min(a_4,1/2-a_1)$ from each. The leftover weights have a dominant site or at most three sites, so use the corresponding star or triangle sum. The removed uniform contribution is $r$ times the mean width of the centrally symmetric polytope with vertices $\pm(z_1+z_i-z_j-z_k)$ for $i=2,3,4$ and the two remaining indices $j,k$. Indeed the four equally weighted absolute deviations in a line sum, before division by four, to the largest absolute value of those three projections. The split is additive since the ordering of every subset's mass relative to half the total does not reverse between the two terms. Use edge lengths times exterior angles divided by $4\pi$ for that width. Random directions separately evaluate medians without either formula.
* At seed 55712 all simple controls and sampled deterministic cross-checks agree within $10^{-7}$. For twelve direct tests of 200,000 directions each the means are within six standard errors. These are numerical checks, with no independent optical trials.
* Of 60,000 configurations per dimension the lowest unrefined ratios were 0.873058 in two dimensions and 0.871156 in three. Powell searches from five low starts in each dimension reached the trine bound within $10^{-8}$ in several cases. Other starts stopped higher. The second formulas agree to $10^{-7}$ on the ten refined examples. In point rows the columns value, reference, extra, other, se are the index, weight and three Cartesian coordinates. In batch rows the five quantiles in order are the minimum, 5%, median, 95% and maximum. The final family uses three points balanced by a fourth, varying its weight. None of these results closes the interval in the theorem.
* For an observable comparison use the direct six- or twelve-input inequalities in [57I](sixtrine-check.md) and [57K](fourcorners-check.md). An inferred support score from a few measurements under an unverified assumption that all inputs have affine rates is weaker evidence. The shadow criterion by itself is a model classification, with no claim about detector action, remote settings or propagation speed.
