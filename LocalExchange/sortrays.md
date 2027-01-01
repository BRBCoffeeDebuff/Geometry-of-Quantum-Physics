# 77R · Sorting reduces the optical control list

[Index](README.md) · [Prior work and test design](sortrays-protocol.md) · [Program](sortrays.py) · [Data](sortrays-data.csv) · [Certificate](sortrays-grid.csv) · [Independent verifier](checks/sortrays_check.py) · [Amplitudes](sortrays-checks.csv) · [Matching](sortrays-match.csv) · [Trials](sortrays-trials.csv) · [Replay](README.md#replay)

**We can shrink the combined-light menu by a factor of 64.** In [77Q](finiteaxes.md) we imitated a uniform sphere, then worried about the error of every rotation. Here we only ask what happens to the ordered list of brightnesses. The dimmest setting can change identity when we change the incoming wave. What matters is how far the dimmest **value** moves. Repeat for the second dimmest and every other position.

![The actual 2,048 axes are shown by longitude and height. Every position in the sorted list moves by less than its permitted range.](sortrays.png)

The result uses 2,048 equally likely combined settings instead of 131,072 area-weighted settings. The single-input list increases from 256 entries to 2,048, with repeated entries allowed. One eleven-bit uniform random index suffices for either list in addition to the connection choice. We keep the same detector assumptions and power margins. The hardware has to implement each choice accurately. There is no claim that this is the smallest list.

## What to build

Use [the 77Q experiment](finiteaxes.md#exactly-what-the-instrument-does). Select one connection and one independent random row of the [settings table](sortrays-data.csv). For the combined light, normalize the three integer components in the row to a unit analyzer axis and use the corresponding two-mode splitter. For either single, use the listed rational fraction in output one, its complement in output two. The integer columns define the design. The decimal fraction is just for display.

The rank printed on that row applies to the fraction list only. The combined axes are in their original spiral order. No knowledge of the incident field or experimental sorting is needed. Before every choice the two input amplitudes must already exist in the classical comparison. Nothing except the two modal intensities can tell the detector which control was used. The click chance is nondecreasing in each intensity separately, conditional on every past history.

## Why ranking works

Write $p_i(r)$ for the sorted first-output fractions for a particular combined input ray $r$ in Bloch coordinates and $q_i$ for sorted single-output fractions. Use $m$ settings on each side, uniformly weighted. With transmission ratio bound $\rho=.982$ it suffices to pair fractions so that
$$
\rho q\le p\le1-\rho+\rho q.
$$
Both endpoints of the admissible interval increase with $q$. If a smaller $q$ got a larger $p$ than a larger $q$, exchange their partners. Both constraints still hold. Repeated exchanges yield sorted matching. The same argument covers a probabilistic coupling since the scaled coupling matrix is doubly stochastic and hence contains a supported permutation. Equivalently the two one-dimensional inequalities separately force the same sorted order by counting.

For exact optics put $\ell_i=\inf_r p_i(r)$, $u_i=\sup_r p_i(r)$. A common list works for **this pairing criterion** if and only if
$$
\max_i(u_i-\ell_i)\le1-\rho .
$$
Necessity follows by subtracting the two bounds. For sufficiency take $q_i$ to be the midpoint of $[(u_i-1+\rho)/\rho,\ell_i/\rho]$ clipped to $[0,1]$. The resulting list is nondecreasing. Sorted matching pairs the correct uniform distributions even when the permutation changes with $r$. The full route dominates the stronger single and the dimmed total dominates the weaker one component by component, as [proved in 77Q](finiteaxes.md#proof-by-pairing-possible-inputs). The criterion does not characterize every conceivable intensity comparison.

### A certificate covering untested directions

Nominal fractions are $(1+v\cdot r)/2$ with $v$ a unit analyzer axis. Changing $r$ by Euclidean distance $\Delta$ changes each fraction by at most $\Delta/2$. Sorting preserves the same maximum error because at least $i$ elements remain below the former $i$th value plus the error. The complementary bound follows in reverse. Changing every analyzer axis by at most .0008 radian adds at most .0004 independently.

1. Scale any ray to a face of the cube of half-width $K$, round the two free coordinates to integers, then normalize. The path from the unrounded point stays on the face at radius at least $K$. Normalization has derivative norm at most $1/K$ there. Fraction error is at most $\sqrt2/(4K)<.354/K$.
2. Generate candidates on a golden-angle spiral. Fix the rounded integer triples $A$ as the definition of the axes. Check that their lengths differ from $T=100000$ by at most two. Replace each exact cube direction by its componentwise truncation at scale $T$ using integer square roots. Its norm is at most one after division by $T$ and its error at most $\sqrt3/T$. Thus dot products divided by $T^2$ give fraction errors below $2/T$. Integer sorting, antipodes and flooring to millionths are covered by reserving 30 millionths for this arithmetic. The largest intermediate scaled product is below $2.1\times10^{16}$, within signed 64-bit range.
3. Deduct $(\lceil354000/K\rceil+30+400)$ millionths from each sampled rank minimum, clipping at zero, giving $L_i$. Antipodes imply the upper bound $U_i=1-L_{m+1-i}$. This includes the axis errors. Set $q_i$ by the clipped midpoint formula above using $L_i,U_i$. Even if the real axis errors differ in the two total routes or violate antipodal symmetry of the list, both rank bounds still hold.
4. Require every width at most $1-\rho-.000210$. The extra reserve is more than $2\rho\times.0001$ for single-fraction errors. Where a nominal component of $q$ is positive its counterpart dominates after these errors. The code also checks the corresponding integer inequality directly.

The [resolution table](sortrays-grid.csv) separates failure of a sufficient bound from an actual obstruction.

| Spiral size | Sampled maximum width at $K=128$ | What follows |
|---:|---:|---|
| 256 | .049701 | Too wide for the criterion |
| 512 | .031694 | Too wide |
| 1,024 | .018987 | Still too wide even after subtracting .000060 for sampled arithmetic |
| 2,048 | .012336 | The first enclosing bound .018728 was inconclusive |

At $K=256$ for 2,048 settings the sampled width is .012577 and the **enclosed** width is .016203, below .017790. Failing the criterion for one spiral does not exclude better placements or different proofs at smaller sizes.

### Leaking into an intended zero

At a nominally zero component the actual single fraction might reach .0001. A failed match requires the paired total fraction to be below $.982\times.0001$. Since $p=\|v+r\|^2/4$, the nominal axis is then within $2\sqrt{.982\times.0001}+.0008<.021$ of the negative pole. Use the opposite pole for the other component. The certified separation between different axes exceeds .0682, so at most one axis lies near each pole. Each of the two comparisons can fail on at most $2/m$ of its settings. The combined success ceiling increases by at most $1/m=.00048828125$ after the four equal setting weights. This uses no continuity of detector response.

## Independent verification and physical cost

Run **python3 LocalExchange/sortrays.py** with seed 77018. Then run **python3 LocalExchange/checks/sortrays_check.py** from the repository root. The [independent verifier](checks/sortrays_check.py) reads the actual integers and rational settings without regenerating the spiral, sorting labels from the first computation or trusting the stored bounds. It uses 1,572,864 shifted cube cells and integer dot products with a different truncation scale. Signed 32-bit partial sums are bounded by $100002\times10000$ by Cauchy–Schwarz. The required fraction margin is below
$$
\sqrt2/1024+.00011+.0004+.982\times.0001<.002 .
$$
The smallest nonzero-target dot-product margin is .005429662, above the required .004. The endpoint packing test is independent. No random trials enter either enclosure.

The [direct amplitude check](sortrays-checks.csv) uses poles, inputs exactly orthogonal to each analyzer and 4,096 random fields. [Exhaustive permutations](sortrays-match.csv) on 600 small examples agree with sorted matching. Neither check substitutes for the all-input proof.

Keep [77Q's fixed gate, assumptions and controls](finiteaxes.md#quantum-comparison-and-fixed-decision). Under quantum optics the new mean squared height is .3333331713. With intrinsic efficiencies .98 and .94, transmissions .96, .98 and .50, one photon per mode and .01 dark probability, nominal success is .529023342. The .004 total error budget includes the endpoint penalty, electronic leakage, setting probabilities, other calibration biases and missed responses. Keep .01 maximum arbitrary contamination and .001 joint calibration risk. The same **15,389 successes in 30,000 gates** give [sampling risk below .001 and power above .9906](sortrays-trials.csv) under the conditional promises. This is an alternative implementation of 77Q, with one decision chosen before any observations. The 50,000 simulated batches per case are separate.

The ordering proof is constructive and easier to audit than a fit to selected pulses. The overhead remains substantial. The geometry still assumes that the electronics receive exactly two intensities and no other path information. It provides no mechanism selecting a universal action unit.
