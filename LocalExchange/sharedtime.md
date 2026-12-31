# 70D · Can three steady clocks disagree?

[Index](README.md) · [Prior work and test design](sharedtime-protocol.md) · [Program](sharedtime.py) · [Data](sharedtime-data.csv) · [Loop](sharedtime-loops.csv) · [Steps](sharedtime-step.csv) · [Omissions](sharedtime-missing.csv) · [Trials](sharedtime-trials.csv) · [Replay](README.md#replay)

**Three clocks can each run steadily, agree in every comparison of two clocks, and still have no common law of motion.** Each clock uses two of three wave modes. The first says mode 2 runs one unit faster than mode 1. The second says 3 runs one faster than 2. The third says 1 runs one faster than 3. A return around this triangle would gain three frequency units.

The contradiction is visible even though every comparison of different clocks transmits exactly a quarter of the input, regardless of the two times chosen. The missing measurement is a phase comparison around the triangle.

![A steady pair comparison and an oscillating loop. A second example shows why simultaneous readings can miss changes at other delays](sharedtime.png)

## Three modes suffice

Take orthonormal $e_1,e_2,e_3$, with $e_4=e_1$. In units of inverse programmed angular frequency use
$$
x_a(t)=(e_a+e^{-it}e_{a+1})/\sqrt2 .
$$
Self matches are $\cos^2((t-s)/2)$ and every cross match is $1/4$. Yet
$$
B(t)=\langle x_1,x_2\rangle\langle x_2,x_3\rangle\langle x_3,x_1\rangle=e^{3it}/8.
$$
This is independent of all arbitrary phases of the three vectors. A single unitary acting on all three preserves it. Thus even a common time-dependent unitary from the starting triple fails. Ordinary quantum mechanics or classical optics allows the three differently driven preparations. The example challenges the inference of common motion from stationary distances.

## Exact test for finitely many preparations

Assume the [70C premises](clocklift.md) separately for each history and all squared cross overlaps stationary under shared shifts. Take representatives
$$
x_a(t)=\sum_i e^{-i\omega_{ai}t}v_{ai}
$$
from that result, with nonzero mutually orthogonal components for each label a and distinct frequencies within it. Use a common open time interval. Draw an edge ab if $C_{ab}(s,t)=\langle x_a(s),x_b(t)\rangle$ is nonzero for **some** times, equivalently if the two trajectory spans are not orthogonal.

**One number per edge.** Every nonzero coefficient $\langle v_{ai},v_{bj}\rangle$ on a given edge has the same difference $\delta_{ab}=\omega_{ai}-\omega_{bj}$. Indeed shifting both times by h gives a finite exponential sum in h of constant modulus. Only one frequency can occur by the outermost-difference argument of 70C. If two groups were present, their coefficients as functions of $(s,t)$ would each be nonzero analytic functions by independence of the two-time exponentials. Some open set would have both nonzero, a contradiction. In particular
$$
C_{ab}(s+h,t+h)=e^{i\delta_{ab} h}C_{ab}(s,t).
$$

**One test per independent cycle.** A common time-independent Hermitian generator exists on the joint span exactly when every oriented cycle has zero sum of $\delta_{ab}$. To see necessity, take a nonzero product of cross overlaps around the cycle. Each preparation has one time argument used at both adjacent edges. Such a choice exists because the nonvanishing sets for the finitely many analytic edges are open dense in the tuple of times. A common shift multiplies the cyclic product by the exponential of the sum. A unitary must preserve that product. For sufficiency, choose constants $c_a$ such that $c_b-c_a=\delta_{ab}$ by summing along a spanning forest. The vanishing cycle sums give consistency. Replace each frequency by $\omega_{ai}+c_a$. Only the individual overall phases change. All components with unequal new frequencies are orthogonal, so assign those frequencies on their mutually orthogonal spans. The resulting Hermitian operator generates every ray.

Thus after all nonedges have been established as zeros, $E-V+b$ loop rates suffice for E edges, V labels and b connected components. Use each extra edge with its tree path. This extends [static cycle equivalence](sharedtime-protocol.md) to a rate comparison. One fixed shift can alias a nonzero rate to zero. One may use a continuous scan, or two incommensurate shifts at exact precision. This count alone gives no finite-error control over arbitrarily high frequencies.

**Minimality.** Two labels give a forest, hence always work under all cross comparisons. In complex dimension two the Bloch representation gives $K=(1+r\cdot s)/2$. Shared shifts preserve real dot products of all the Bloch vectors. They act continuously by orthogonal maps on the finite span by the same basis argument as 70C, with identity on the complement. This one-parameter group starts at the identity, lies in $SO(3)$ and lifts to a qubit unitary. Thus three labels and dimension three are both minimal for the complete comparison.

## Ways to miss the obstruction

* A chain of verified nonzero edges is sufficient only if **all other pairs are truly orthogonal throughout**. Omitting the closing comparison leaves the ring as a false positive. For longer chordless rings, replace 3 by the length in the construction. The product has magnitude $2^{-N}$ and phase rate N. Every proper subset admits common motion. The underlying [cyclic phase construction](sharedtime-protocol.md) is established optics.
* Equal times alone can hide an edge. In four modes use normalized rows $(1,z,0,1)$, $(1,-z,1,0)$ and $(0,0,1,z)$ with $z=e^{-it}$. The first two are orthogonal simultaneously. Delaying the second by $\pi$ reveals the product $e^{it}/9$.
* With only two labels compare normalized $(1,z,z^2)$ and $(z,-z^2,1)$. Coincident-time matches stay at $1/9$. A relative delay of $\pi$ gives a match ranging from $1/9$ to one. This case violates the cross-stationarity premise.
* Changing the three programmed rates to $1,2,-3$ restores common motion. Adding arbitrary phases to each ray or making a common fixed basis change cannot repair a nonzero loop rate.

## Observation and checks

Prepare independent copies at zero or $\pi/3$, chosen randomly per block. The [controlled cycle readout](sharedtime-protocol.md) measures the real part of B as a mean sign. Reverse that sign for the second time and replace absences by independent fair signs. The expected result is zero for a common generator and .10 for the example at .8 joint efficiency. The exact difference .25 between the two ideal loop readings also bounds deterministic fit error. If each of the six input projectors is within trace norm $\epsilon$ of a common-unitary fit, telescoping the trace of three projectors bounds the difference by $6\epsilon$. Thus at least one error is at least $1/24$.

Calibrate exchange gates, timing, phase signs, preparation independence and efficiency for both time settings. With at most .01 absolute bias on mean sign, reject equal loop means at 4,725 positives in 9,000 independent blocks. [Exact binomial](sharedtime-trials.csv) risks are below .000077 for false rejection and .000068 for missing the ring. This rejects a particular common evolution. An unaccounted control on the preparations also changes the loop.

The [code](sharedtime.py) uses seed 70004. It checks cross matches at independent times to $10^{-9}$, contracts the cyclic permutation directly and separately fits $\dot P=-i[H,P]$ by least squares on Hermitian matrices. Full projector access is an independent numerical check. The ring leaves rms Frobenius residual .707107 on 13, 33 and 72 times. Balanced rates give below $1.4\times10^{-15}$. Centered finite differences approach those values quadratically. The test uses 50,000 simulated batches to check the means. There are no experimental data here.

**Decision.** Stationarity of all pair intensities across a finite collection does not force a common clock. One rate per independent cycle closes the exact test. The basic geometry still assumes pure states and the overlap readout. The signal becomes expensive for a long cycle.
