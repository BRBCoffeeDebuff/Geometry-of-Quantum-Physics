# 35K · A unit law from two scores and consistency of additive measurements

[Explanation](refine.md) · [Prior results and plan](refine-protocol.md)

## Statement

For $M=1,2,4,\ldots$ let $X^{(M)}$ be a random vector of finite nonnegative readings in a fixed candidate unit $e_0$. At each $M$ assume invariance under *all* permutations. Adding neighboring pairs at $2M$ reproduces the law at $M$. The assumptions concern probability distributions. No individual launch has to be measured twice. There is no input point process, particle law, assumption about how the smallest nonzero readings behave, or moment bound.

At four cells let $m=\sum_i X_i$, $A=X_1+X_2$, $H=\max(1,m)^2$, and

$$
 G=1_{\{X_1=m\}}-2\,2^{-m}1_{\{A=m\}}+4^{-m},
 \qquad S=\frac{(2A-m)^2-m}{H}.
$$

The events mean all the *other* cells read zero, so both are true on a blank trial. There is no fragile equality of two separately measured analog totals in the definition.

**Theorem.** Both mean scores vanish if and only if the one-cell reading is integer almost surely and, given that total $n$, every $M$-cell row is multinomial with $n$ allocations and probabilities $1/M$. This is a conditional representation of the recorded energies. An arbitrary distribution of the total remains. The ideal monochromatic, lossless, single-input passive quantum model with energy per photon $e_0$ is an immediate example by expanding the creation operator. A source of classical unit grains gives identical energy readings.

## Proof using finite arrays

A general representation by independent uniform jump positions in a symmetric random measure is [established mathematics](refine-protocol.md). An elementary argument both proves the claim here and bounds the error of using a finite array.

Fix $M\ge4$. Conditional on the unordered list of $K$ positive entries $a_i$, the entries occupy distinct positions uniformly without replacement. This follows by averaging over the finite permutation group, even for tied sizes. Let $Q=\sum a_i^2$. The conditional probability of containing the entire signal within the first fraction $x=1/4$ or $1/2$ is

$$
 h_x(K)=\binom{xM}{K}\big/\binom{M}{K}.
$$

Use zero for an impossible selection. The half imbalance is a sum of $a_i$ with random signs sampled from equal numbers of plus and minus signs. Two distinct signs have product expectation $-1/(M-1)$ since the total sign sum is zero. The conditional means of the same four-cell scores, by grouping, are therefore

$$
 h_{1/4}(K)-2\,2^{-m}h_{1/2}(K)+4^{-m},\qquad
 \frac{(MQ-m^2)/(M-1)-m}{H}. \tag{1}
$$

These formulas require no assumption about unmeasured subcells.

**Uniform error.** Compare with independently placing the observed nonzero entries. The errors from replacing each $h_x(K)$ by $x^K$ satisfy

$$
 0\le x^K-h_x(K)\le {K\choose2}x^{K-1}/M .
$$

The first inequality follows from the decreasing success probabilities without replacement. For the second, independent placements conditioned on no collision are sampling without replacement. The excess is at most the probability of all placements in the group *and* a collision. Each pair contributes $x^{K-1}/M$ by requiring one shared location inside the group. For $K<2$ the difference vanishes. For $x=1/2,1/4$ respectively the maxima of the numerators are $3/4,1/4$ by taking the ratio of consecutive terms. Thus after averaging, with $K_M,Q_M$ denoting the measured fine count and squared sum,

$$
 \left|\mathbb E G-\mathbb E(2^{-K_M}-2^{-m})^2\right|\le\frac{3}{2M},
 \qquad
 0\le \mathbb E\frac{Q_M-m}{H}-\mathbb E S\le\frac1M . \tag{2}
$$

For the first bound the two signed errors oppose each other. For the second subtract (1) and use $m^2/M\le Q_M\le m^2$. The bounds hold at any **single** finite resolution given the stated symmetry and grouping with four cells. No uniform bound on $K_M$ is needed. These are errors for the two scores, not total variation bounds on all possible fine patterns. If coarse probabilities agree only to within total variation $\epsilon$, add $3\epsilon$ and $2\epsilon$ to the relevant errors by the score ranges. A distance $\eta$ to the symmetrized fine law likewise costs at most $3\eta$ and $2\eta$ for the grouped observation.

**Limit.** Couple the rows mathematically by consistent grouping. For any finite sequence of levels, sample the finest and add upward. These joint laws are consistent, so countable probability extension supplies a common space. This does not assert experimental noncontextuality beyond the specified distributional assumptions. The total $m$ is fixed along that construction, and $K_M$ increases weakly. Let its limit be $K_\infty$, possibly infinite. Equation (2), bounded convergence and $\mathbb E G=0$ imply

$$
 2^{-K_\infty}=2^{-m}\quad\text{almost surely},\qquad 2^{-\infty}=0 .
$$

The right side is positive since $m$ is finite. Thus $K_\infty=m$ is an integer, and the count eventually stops changing on almost every coupled history. A positive cell can then have just one positive child, retaining its entire amount. The list of positive values stabilizes. This excludes a diffuse remainder and infinitely many arbitrarily small distinct parts.

Now $Q_M$ converges to the squared sum of that finite list. Since $|(Q_M-m)/H|\le1$, (2) gives

$$
 \mathbb E S=\mathbb E\frac{\sum_{i=1}^{m}(a_i-1)^2}{H}.
$$

Zero forces every eventual entry to equal one. Conditional on any possible total $n$, the probability that the fine row consists of $n$ ones and zeros therefore tends to one. Conditional on that event, the $n$ locations are uniform without replacement. Their grouped law at any fixed lower resolution differs from independent placements by at most $\binom n2/M$ via the collision coupling. Let $M$ increase. By consistency the lower law is fixed and is exactly the multinomial claimed. Conversely a multinomial family aggregates correctly and direct substitution of independent placements gives zero means. This completes the proof.

## Finite checks, failure cases and decision

* [Direct enumeration](refine-data.csv) constructs all placements with and without replacement for several lists at 4, 8 and held-out 16 cells. It forms the two measured scores before averaging and compares to (1) and the independent counterpart to $10^{-9}$. [Resolution table](refine-depth.csv) checks every $K$ for powers of two through 131,072 via probability recursion. For two unit amounts always placed in distinct cells the first mean is $-1/[16(M-1)]$ and second $-1/[2(M-1)]$. Independent placement includes a collision with probability $1/M$, precisely restoring zero. Avoiding every collision at finite resolution would bias the test.
* A deterministic smooth spread of total 2 obeys grouping and symmetry, but has $(\mathbb E G,\mathbb E S)=(.0625,-.5)$. Thus geometry of grouping alone allows a continuous signal. Counting noise provides extra information. Saturated outputs or a false zero can break the conditions. Nonnegative readings are essential to monotone occupied counts.
* [Hidden fine structure](refine-hidden.csv). Independently send two unit grains to $M$ parents. Then split each parent's reading equally between two children. The coarser laws are all unchanged. For different children of one parent the mean product is $(2/M+2/M^2)/4$. For children of different parents it is $1/(2M^2)$. In the ordinary independent refinement both products equal $1/(2M^2)$. The discrepancy $1/(2M)$ violates exchangeability at $2M$ while exactly preserving grouping. Instead switching to uniform smooth readings at $2M$ keeps exchangeability and violates grouping. These alternatives separate the two assumptions.
* [Fixed controls](refine-controls.csv) and [trial design](refine-test.csv). With independent clocked launches and the same blank, gain, spectral, loss, energy-balance and false-zero requirements as [35J](portion-proof.md), reject the ideal count model if the empirical first mean exceeds .03125 or the second exceeds .0625. The alternatives are respectively total 2 spread smoothly and independently placed amounts .5 and 1.5. Their nominated means are .0625 and .125. Ranges are bounded by 3 and 2. With absolute error .002 per mean, Hoeffding gives $\lceil R^2\log(200)/(2(d/2-.002)^2)\rceil$ launches for each gap $d$ and range $R$. Use the larger 27,868 on both, size at most .01 across the two tests and miss risk at most .005 per nominated control. This design does not cover a search across energy units or competing setups.
* In a proposed instrument, feed one narrow-band input and empty ancillary ports into an independently calibrated balanced four-way divider. Measure the **absorbed** energies in the same clocked interval, with an independent gain calibration, and preserve every launch including losses and ambiguous zeros. For a separate test of grouping physically switch between four and eight channels on an unchanged source, permute identical calibrated cells and compare joint laws. The latter test is exploratory. A mismatch may be due to unequal gains, thermal coupling between neighboring cells or a change in the input. No experimental data are presented.

The shorter conventional calculation starts from oscillator quanta and uses the multinomial expansion. The converse here instead starts from a hierarchy of additive energy measurements and two precise fluctuation equalities. It trades a microscopic premise for a demanding observational one. It gives no physical reason for the equalities, the unit $e_0$, the relation $e_0/\omega=\hbar$ across colors, or a single irreversible record.
