# Testing switches without mistaking an average for a trajectory

[Guide](reversals.md) · [Theorem](reversals-proof.md) · [Frozen comparison](reversals-protocol.md) · [Solver](reversals.py) · [Plot](reversals_plot.py)

Run with the [optical environment](README.md#replay) and mpmath 1.3.0.

~~~sh
python3 -B OpticalStates/reversals.py
python3 -B OpticalStates/reversals_plot.py
~~~

## Independent checks

[Small tables](reversals-small.csv) enumerate basic feasible solutions with all possible strings for $M=2,\dots,5$. A minimum of concave entropy is attained at a vertex. Either the switch budget is slack or it is one additional linear equality. The search includes both cases and checks the zero-budget result to $10^{-8}$. With $M=4$ and a quarter of a fall on average, the cost is already 1.5 bits. The zero-fall cost is two. These small examples need not resemble the large-size limit.

[Constructed tables](reversals-data.csv) explicitly form the answer of every instruction at every setting. Equal bit strings are merged before computing entropy, and all boundaries between different positive masses are checked against the layer inequality. For each power-of-two grid with $s$ bits of resolution the [larger examples](reversals-scales.csv) optimize over the specified number of nested equal-width blocks with radix $K=2^r$. The entropy of the labeled instructions obeys $r+H_{\rm inner}/K$. For equal widths the mean fall count is exactly
$$
 D_{\rm inner}+(1-1/K)(1-1/t),\qquad t=M/K .
$$
At the last step the inner string always ends at one, so a final step cannot be a fall. Before each reset the probability of being on is $(t-1)/t$. **Correction.** The first code treated every reset as a definite fall. Explicit enumeration returned .375 instead of .5 at eight steps with two groups. The corrected recurrence above agrees on all explicit dyadic examples. The analytic upper bound in the proof allows either value.

At 1,024 steps, a single extra grouping into eight blocks uses 3.875 bits, .868164 falls on average and up to seven on a single instruction. Two nested groupings reach 2.875 bits with 1.243164 average falls. Finite constructions are upper bounds. The general limit is an analytic claim. Nothing in these finite grids estimates an experimental sampling error.

## Can the time geometry justify bounded switching?

**Specified circuit.** Repeat a variable phase $z=e^{i\theta}$ incompletely or completely along paths, at most $P$ times per path, with fixed remaining components. With one incident classical wave the output is a polynomial of degree at most $P$ in $z$. Comparing its power to a fixed threshold gives a real trigonometric polynomial of degree at most $P$ before taking the sign. Unless identically zero it has at most $2P$ roots with multiplicity on a period, by multiplication by $z^P$. A tangency at a sampled setting can give two switches, but then the root has multiplicity at least two. Use a consistent tie convention and an interval shorter than a period. With endpoints off then on there are at most $P-1$ falls. This is a bound **per frozen instruction** if each such comparator has this form.

In the [wave example](reversals-wave.csv) take $x=(1-\cos\theta)/2$ on $[0,\pi]$. The direct output power $|(1-z^P)/2|^2$ crosses half power $P$ times. A receiver comparing the sign of the nonlinear function $\cos(P\arccos(1-2x))$ after just one pass gives the same alternation. This counterexample concerns complexity of the response to a dial. It need not furnish a whole photon simulation. Neither the ordinary delay through the apparatus nor its measured mean fringe specifies an individual comparator.

**Finite temporal bandwidth.** [Kempf's interpolation](reversals-protocol.md) allows alternating signs at any finite list of distinct instants. Use frequencies in cycles per unit time between $-1/2$ and $1/2$ and the normalized sinc kernel at $j/M$ on the unit interval. Its Gram matrix $G$ is strictly positive since distinct exponentials on a frequency interval are independent. For alternating values $b_j=(-1)^j$ the minimum squared norm is $b^T G^{-1} b$, by orthogonal projection onto the sample kernels. [90-digit solves](reversals-band.csv) give $8.42\,10^{15}$ for eight alternations. At unit energy this particular waveform has margin only $1.09\,10^{-8}$. Temporal bandwidth is also a different constraint from harmonic degree in a **setting**. A threshold needs its noise margin specified before bandwidth could control stable flips.

## A controller test

For a programmable model that can repeat exactly the same preassigned internal state, compare $7/16$ then $8/16$ on separate calibrated presentations. Count an on-to-off transition. Preserve both readings and all missing, reset and timing flags. Reset the physical comparator between presentations but replay its instruction, choose independent instructions across pairs and verify no order effect with separate calibration. The [digit control](onecut-masks.csv) reverses with probability $7/16$. A monotone rule never reverses. A .001 error chance per query plus .005 aggregate drift allowance gives respective bounds .4305 from below and .007 from above without assuming independent errors within a pair.

[Thirty independent pairs](reversals-test.csv) with a threshold of seven reversals give a worst-case false alarm below $1.5\,10^{-9}$ and miss below .00726 by binomial tails. This one test challenges a specified controller. Fresh instructions instead give $(7/16)(1/2)$ for independent binary responses with the right marginals. Ordinary ideal photons on separate launches also give that value. No inference about the hidden switch budget from those fresh trials is justified.
