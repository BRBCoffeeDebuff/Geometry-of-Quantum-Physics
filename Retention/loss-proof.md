# 31W · A chord bound for unequal returns

[Reader example](loss.md) · [Literature and frozen comparison](loss-protocol.md) · [Cumulative record](README.md)

## Measured probabilities

Take the fixed dilation and trusted matched analyzer of [31V](tail-proof.md). A successful output is a quiet early flag and one photon in the accessible late register. The analyzer can choose its basis. This assumes the same instrument before the analyzer, calibrated single-excitation modes with a common norm, and no setting leakage. Every probability uses every launch in its preparation. The apparatus may keep an arbitrary environment. Let $d\ge2$.

For each basis launch $j$, measure correct-slot probability $l_j^2$ and wrong-slot probability $h_j$ summed over all other successful slots. The remainder $1-l_j^2-h_j$ includes loss and disqualifying flags. First take $h_j=0$. Then the successful part of the linear map sends $|j\rangle$ to $|j\rangle v_j$ with $\|v_j\|=l_j$. Every choice of such vectors is physically completable as a quantum isometry. Attach mutually orthogonal failure labels of lengths $\sqrt{1-l_j^2}$ outside the successful space. Pure scalar tags need only attenuators, phase plates and loss ports.

For any normalized late input with a retained reference, write $|\Psi\rangle=\sum_j|j\rangle|a_j\rangle$ and $w_j=\|a_j\|^2$. The unconditional probability of the successful projection back onto $\Psi$ is $\|\sum_j w_jv_j\|^2$. Every simplex weight is also possible without a reference. Thus the minimum is $r^2$, the squared distance of the convex hull of the vectors from the origin. The balanced input with equal amplitudes measures $\|\sum v_j\|^2/d^2$. Let $G$ be a **lower bound** on that measurement. Realize the Hilbert space as a real inner product space by taking real parts.

## Sharp solution

Sort lengths and write $a=l_1\le b=l_2\le\cdots\le l_d$. Put

$$
t=d\sqrt G-\sum_{j=3}^d l_j.
$$

Require $0\le G\le(\sum l_j/d)^2$ and all lengths in $[0,1]$. If $a=0$ the guarantee is zero. Otherwise the best all-input lower bound is

$$
P(a,b,t)=
\begin{cases}
0 & t\le b-a,\\
a^2 & t^2\ge b^2+3a^2\ \text{and}\ t>b-a,\\
\displaystyle\frac{((a+b)^2-t^2)(t^2-(b-a)^2)}{4(2a^2+2b^2-t^2)} &\text{otherwise}.
\end{cases}
$$

It is the squared distance to the segment joining the tips of two vectors of lengths $a,b$ whose sum has length $\max(t,b-a)$. For two vectors this follows by minimizing the squared length along the segment. Their inner product is $(\max(t,b-a)^2-a^2-b^2)/2$. If it is at least $a^2$ the closest point is the first endpoint. Otherwise the perpendicular meets the segment. At $a=b$ and $t=2a$ use the endpoint case. Equal lengths throughout reproduce the scaled [31V bound](tail-proof.md).

### Why two vectors suffice even with arbitrary environmental records

The distance is at most $a$. If $r=a$ there is nothing to prove. Otherwise let $u$ be the closest point and express it as a convex combination of vertices of positive weight, on an index set $S$. Differentiating toward each vertex gives $u\cdot v_j\ge r^2$, with equality on $S$. Thus the displacements $v_j-u$ on $S$ are perpendicular to $u$, with positive lengths $s_j=\sqrt{l_j^2-r^2}$. Their unit directions $e_j$ admit a convex combination summing to zero, by multiplying the original weights by $s_j$ and renormalizing. Write those new weights as $\lambda_j$. The triangle inequality against the others gives $\lambda_j\le1/2$.

Let $i,k$ be the two shortest members of $S$, in that order. Since each $s_j-2s_i\lambda_j\ge0$,

$$
\left\|\sum_{S}s_j e_j\right\|
=\left\|\sum_{S}(s_j-2s_i\lambda_j)e_j\right\|
\le\sum_{S}s_j-2s_i .
$$

Using the perpendicular components of the sum and then the planar triangle inequality to remove all members except $i,k$ gives

$$
\left\|\sum_{S}v_j\right\|
\le\left\|(|S|r,\ \sum_S s_j-2s_i)\right\|
\le\sqrt{4r^2+(s_k-s_i)^2}+\sum_{S\setminus\{i,k\}}l_j .
$$

Vertices outside $S$ can add at most their lengths. The deficit from full alignment of this pair is

$$
D(A,B;r)=A+B-\sqrt{4r^2+(\sqrt{B^2-r^2}-\sqrt{A^2-r^2})^2},\qquad r<A\le B .
$$

It is nondecreasing in both lengths. Increasing $A$ decreases the transverse difference. For $B$, writing $z=\sqrt{B^2-r^2}$ and $y=\sqrt{A^2-r^2}$, the derivative of the square root for $r>0$ is $B(z-y)/(z\sqrt{4r^2+(z-y)^2})\le1$ since $(z-y)^2\le4z^2$. At $r=0$ the deficit is $2A$. The weakest two therefore minimize the deficit. We have proved

$$
t\le M(a,b;r)=\sqrt{4r^2+(\sqrt{b^2-r^2}-\sqrt{a^2-r^2})^2}.
$$

This increases with $r$ up to the left limit $\sqrt{b^2+3a^2}$ at $a$. For $r<a$ the configuration $(r,\sqrt{a^2-r^2})$ and $(r,-\sqrt{b^2-r^2})$ has sum of length $M$ and nearest point $(r,0)$. Inverting yields exactly the stated segment formula. Above the left limit one must have $r=a$.

**Attainment.** Use the chosen two vectors, then align all others with their sum, choosing any direction when that sum vanishes. The balanced return is at least G. The first pair alone attains the bound and the preceding proof rules out a smaller return. Thus scalar phase settings suffice, even though the proof allowed arbitrary tags. The bound concerns a lower limit on G. It need not give compatibility with an additional specified upper limit.

**Two shortcuts.** Normalize the tags to unit length when $a>0$. The possible length of their sum is at least $(d\sqrt G-\sum(l_j-a))/a$. Applying 31V and observing that each weighted sum of the original vectors is a normalized-tag average times at least $a$ gives the safe shortcut $[a-(\sum l_j-d\sqrt G)/2]_+^2$. Instead treating all losses as the mean intensity fails. At the aligned example that shortcut gives .55014 against the actual .36. With a balanced return of .45 the sharp guarantee is .2359479, the safe shortcut .1950466, and the unsafe value .3403010.

## Wrong slots and early inputs

Now allow other successful output slots. Write the success column on input $j$ as $\sum_k |k\rangle v_{kj}$ with $v_{jj}=v_j$ and $\sum_{k\ne j}\|v_{kj}\|^2=h_j$. The extra environment amplitude in a matched projection is $\sum_{k\ne j}\langle a_k|a_j\rangle v_{kj}$. By Cauchy–Schwarz and $\sum w_j^2\ge1/d$, its norm is bounded by

$$
\delta=\sqrt{(1-1/d)\sum h_j}.
$$

Use $\delta$ on the balanced test and again on the held-out state. Given slot probability intervals take $a_-$ from the smallest lower amplitude, and the remaining $b_+,l_{3,+},\ldots$ from sorted upper amplitudes. Use upper limits for $h_j$ and a lower limit on balanced success $G$. Compute

$$
t'=d[\sqrt G-\delta]_+-\sum_{j=3}^d l_{j,+},\quad
R=\left[\sqrt{P(a_-,b_+,t')}-\delta\right]_+^2 .
$$

Use the endpoint branch of $P$ also if the artificial interval combination gives $t'>a_-+b_+$. To check the interval logic, if the true diagonal hull distance is below $a_-$ then $M$ at that distance increases when the first length decreases and when the second increases. Thus the necessary inequality still holds using these conservative endpoints. Otherwise the trivial $a_-$ bound suffices. This does not assume an ordering of the experimental labels.

Let $e$ upper-bound late success with a quiet flag on an early-only launch. For early weight $p$, the guaranteed joint quiet and matched late rate is

$$
J=\left[\sqrt{(1-p)R}-\sqrt{pe}\right]_+^2
$$

by the reverse triangle inequality. It is conservative. In [a broken control](loss-mixing.csv) $A=.6I+kH$ with $H$ the difference of swaps $(12)(34)$ and $(13)(24)$. For $k=.05$, the correct probability .36 and flat probability .36 both stay fixed. Wrong slots take .005 per input. The state $(1,-1,1,-1)/2$ returns with probability .25. Ignoring mixing gives a false guarantee. In the distinct primary example with other rates exact and $e=0$, a wrong-slot upper bound of .00122837 per slot is enough to remove the certified gap to .10625 ([sensitivity](loss-sensitivity.csv)). This is a sensitivity of the bound, not a physical phase transition.

## Counting test and numerical checks

Use a triggered one-photon source with orthogonal calibrated time slots, controllable delay, a trusted inverse preparation and a late counter. The register being tested includes any fixed loss common to the analyzer settings. Test basis-dependent efficiencies, dark counts, source impurity, wrong launch shapes, mode mixing and timing spillover with bypass and reference runs. Count all flags, missed events and coincidences. Compare early records for every later setting. A change calls the common-instrument assumption into question. A matched pulse of classical light gives the same fractional energy with scalar transfer amplitudes. The photon calculation applies a specified counting rule.

* [Direct projection and optimization](loss-data.csv) compare minimization over the whole input simplex, a retained reference and the two-arrow construction. [Random tags](loss-tags.csv) check 500 complex examples, including held-out dimensions 5 and 9, with a tangent-plane certificate $2(w^TMw-\min_j(Mw)_j)$ for squared-length minimization on a real Gram matrix M. Gap tolerance $10^{-6}$, exact identities $10^{-9}$. [Random contractions](loss-leak.csv) test 160 cases with cross talk, early leakage and a two-state external reference. [Direct controls](loss-controls.csv) include a sign reversal and fully distinguishable tag states. A negative minimum at the level of $10^{-17}$ is roundoff. A requested balanced lower bound of .60 is impossible with lengths .6,.7,.8,.9 and zero mixing. There is no quadrature here.
* [Simulated launches](loss-test.csv) use two independent sizes and simultaneous 99% binomial prediction ranges over 44 saved rates. The two slot counts share a launch denominator, with wrong counts zero in these scenarios. Remaining counts in those rows exclude both correct and wrong. In the other three cells they are ordinary complements. The main comparison uses $2^{20}$ launches per cell in seven settings. The early-only pulse never returns in this example. The ideal held-out joint rate for an early half and a balanced late pair is $(.6+.7)^2/8=.21125$. A deliberately switched recorder labels the two late times separately on held-out trials, giving $(.36+.49)/8=.10625$. It is possible if the apparatus learns the input label. It is inconsistent with one common map.
* The preregistered simultaneous coverage is at least 99%. To make the false-decision bound strictly less than .01 the [code](loss.py) uses .009 total error. Use exact two-sided Clopper–Pearson bands over the eleven rates by Bonferroni, with tail $u=.009/22$ and expand each end by .0001. Reject only when the held-out upper limit falls below $J$. No gate is discarded. In the large run the aligned upper rate .21282 exceeds its lower guarantee .15964. The switched upper rate .10793 is below .15928. The independent small run is exploratory.
* [Power check](loss-design.csv). Each binomial interval endpoint is within $h=\sqrt{-\log(u)/(2N)}$ of the observed fraction by Hoeffding inversion. At the designated nominal switch with zero true wrong-slot and early leakage rates, the zero counts have exact upper endpoint $1-u^{1/N}$ before systematic padding. Except with probability at most .009 the other rates are within h of truth. Using $2h+.0001$ for their adverse deviations and the padded zero endpoints gives $J\ge .15723$ versus at most .11021 for the switch. Thus the stated nominal miss bound holds. Nonzero background requires recomputing power. This numerical study supplies no demonstrated lab calibration.
* Reproduce with [loss.py](loss.py) and [loss_plot.py](loss_plot.py) in the [pinned environment](README.md). Seeds 3123000 for tags, 3123100 for leakage, 3123001–2 for launch counts. The positive result is a guarantee for measured output states. It does not locate lost energy inside a device or derive one photon per launch.
