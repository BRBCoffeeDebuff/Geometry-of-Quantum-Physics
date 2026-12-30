# Tests of the full-circle construction

[Result](allangles.md) · [Proof](allangles-proof.md) · [Frozen comparison](allangles-protocol.md)

From the repository root in the [pinned environment](README.md#replay) run the six-note replay. It regenerates the three integer card files. To skip heuristic discovery and verify the stored 49T law directly, run just the second and third commands.

~~~sh
python3 -B OpticalStates/verify_circles.py
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/allangles.py
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/allangles_plot.py
~~~

Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, mpmath 1.3.0 and Matplotlib 3.10.8. The clean replay regenerated **23 tables and 6 figures byte for byte** across Notes 49O–49T. A different optimizer can find different strings. The [committed cards](allangles-cards.csv) and integer and interval arithmetic suffice to check the finite-law claim.

## Three independent checks

* [Reserve](allangles-budget.csv). The [search](allangles_search.py) uses seed 4920. Its symmetry-reduced residual cannot certify the construction. The [independent verifier](extrasigns.py) computes the **unreduced** probabilities by integer counting and analytic signs, with interval residuals at 27 decimal digits. The floating reconstruction of these subset moments differs from the target by at most $1.01\cdot10^{-15}$ in the sign moments.
* [End-to-end probabilities](allangles-data.csv). Replace the centrally evaluated joint function of 49R by [49S's positive products](cutprice.py) with the remaining diagonal squares integrated analytically. Compare with complex matrix projections for 491 angle triples, including seed 4920, endpoints, off-grid settings and antipodes. Maximum errors were below $2.3\cdot10^{-16}$ across eight signs and $1.7\cdot10^{-16}$ across 27 records after independent erasures. Omitting the repair missed by up to .000856.
* [Actual separate local responses](allangles-direct.csv). The function responses in [allangles.py](allangles.py) receives one angle. For each ordinary and reserve instruction it computes a local conditional mean, including the actual seven rows, both markings, both reflections, all assignments and independent endpoint interpolation. Only then does direct combine three such arrays to integrate the probabilities. It has no target probabilities as inputs. We checked 37 new cases, including seed 83217, all six placements and reversals. To permit exhaustive summation, truncate at one, four and seven levels and assign unused probability to the original proper subsets. Against the separate formula with the **same cutoff**, maximum error was $2.38\cdot10^{-14}$ or less at all three depths. All comparisons pass the $10^{-9}$ tolerance.

## What the cutoff changes

Against the exact quantum prediction the largest absolute per-sign errors at these depths were .00034761, .00004612 and .00000577 or less. By [49S](cutprice-proof.md) the uniform bound after $D$ levels is
$$4\cdot(28/3)\cdot \tan^2(\pi/60)\cdot 2^{-D}/128.$$
At most one assignment matches a triple of inner requests. Independent gap mixing, outcome flips and the local denominators cannot enlarge the bound. The estimate controls the ideal infinite sum independently of the experiments with the finite lists. The plotted scan uses offsets $(t,.9t,.85t)$ around the three centers in the order $60^\circ,-60^\circ,0^\circ$.

No counts were collected. Quantum and classical predictions agree for the ideal sign experiment including independent loss. Its effect size between the two accounts is exactly zero for every statistic of these records. A calibrated failure would challenge a common source, analyzer or loss assumption. It could not select one account here. A bounded message size is an additional hypothesis.
