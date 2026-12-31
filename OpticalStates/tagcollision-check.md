# How a fourth port detects a bad coupling

[Reader](tagcollision.md) · [Proof](tagcollision-proof.md) · [Literature and protocol](tagcollision-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B tagcollision.py
OPENBLAS_NUM_THREADS=1 python3 -B tagcollision_plot.py
~~~

[502 rows](tagcollision-data.csv) · [Code](tagcollision.py) · [Plot](tagcollision_plot.py)

For complex bases in dimensions 3, 4, 5 and 8, seed 55722, the program propagates two fermions with orthogonal internal tags through the same spatial unitary and computes the squared two-by-two minors. It compares the resulting full table with the product of marginal intensities. The largest discrepancy is below $4\times10^{-16}$. Unitarity and all four probabilities of ordered tag pairs at the first two outputs are rechecked after a random complex remix of the other ports. A real-array conversion initially discarded imaginary parts of that extra remix for real starting mixers. This was corrected before the final replay by using complex arrays and explicitly checking orthogonality and the recomputed minors. The three-mode alternative passes nonnegativity, sum and zero-collision checks. The probability tolerance is $10^{-9}$. These are calculations, with no independent experimental launches.

### Broken control

On four outputs, in the plus and minus input coordinates use the two columns with rows $(1/2,0),(1/2,0),(0,1),(1/\sqrt2,0)$. Rotate only the last two rows. A linear program forbids collisions and at each setting maximizes the probability of A in 1 and B in 2 subject to the two given marginals. With no rotation the third detector must always be used, so the first two cannot both be used. At 45 degrees the maximum is 1/8. Both of the first two rows are unchanged. The product rule yields 1/64 throughout. This tests one deliberately chosen coupling. The proof excluding all such couplings requires the full setting family.

### Prospective test and resolution

If the two positive deposits are $u\ne v$, the minimum separation among $0,u,v,u+v$ is $g=\min(u,v,|u-v|)$. A linear meter with absolute error strictly below $g/2$ resolves all four local totals on that trial. Verify this with separate injections and double injections, accounting for thermal variation, recovery time, overlap of gates, losses, missing inputs, false counts and saturation. A thresholded click lacks this calibration. If $g$ falls below resolution, the argument cannot be used as an exclusion of unequal amounts.

Choose two aligned input modes among four, the others empty, then a balanced splitter on just the first two. Each start is scored one for a calibrated, valid double receipt in one exit and zero otherwise. Misses and ambiguous records stay in the denominator. Compare the tagged prediction .5 with strict exclusion 0. With an independently established .05 total bias budget per prediction, use 100 independent launches and classify as tagged above .25. The conditional error under either hypothesis is at most $\exp(-2\cdot100\cdot.20^2)<.00034$. This is a single primary contrast. It does not establish consistency across all other bases or resolve a third model. When applied to the amount hypothesis, a deficiency of collisions challenges the joint package of exact tags, intact transfer, aligned calibration and stable marginals. Treat all purported action scales as supplied, and any choice of a physical generator or energy conversion as needing separate checks.
