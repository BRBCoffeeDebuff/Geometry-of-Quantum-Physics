# A test across several scales

[Reader](manyturns.md) · [Screen](manyturns-protocol.md) · [Proof](manyturns-proof.md)

Run [manyturns.py](manyturns.py) and [manyturns_plot.py](manyturns_plot.py) per [Replay](README.md#replay). Python 3.12.14, seed 4911. Four tables and the figure reproduced byte for byte.

The [main table](manyturns-data.csv) compares the strongest individual step, the sum inequality and an explicit law at up to 256 steps. A matrix product over both readers' complete response tables generates probabilities, including unrequested combinations. The maximum relative discrepancy on intended positive rates stays below $3\times10^{-15}$ against $10^{-8}$ tolerance. The central value is exactly zero. The independent channel computation is restricted to the first four steps where direct subtraction is safe. The smaller steps use the stable analytic identities of [49J](darkturn-proof.md). Numbers far below available angular precision describe a mathematical limit only.

The [shared list](manyturns-list.csv) gives the first 256 rows of the infinite law before the orientation flip. The [random check](manyturns-random.csv) challenges the sum bound with 2,500 distributions containing 14 instructions each. The [unequal-turn comparison](manyturns-check.csv) validates the matched turns and falsifies this particular shared list on all 12 unequal ordered pairs in the first four steps. These comparisons have no sampling uncertainty.

## Experimental value

The last column before entropy in the main table gives the base-10 logarithm of the number of ideal launches needed for one expected three-minus event at the smallest double turn. Already at 16 levels this exceeds four trillion. Background, timing and phase drift make the finer scales a poor test. No run is proposed. Retain [the 49I design](dialrate-check.md) for the simpler finite sensitivity claim. There is no general exclusion of unbounded local responses by the unequal-turn mismatch.
