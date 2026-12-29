# 35Y · From quiet records to coefficients of a sharp test

[Physical explanation](receiver.md) · [Sources and protocol](receiver-protocol.md) · [Replay](README.md#replay)

## An extra direction

Use the real Gram geometry of [35X, §3](labels-proof.md#3-what-the-shared-map-adds). Write $F(z)$ for a unit wave representative, $A(t)$ for its phase average at $t=|z|^2$ and $e_n$ for the orthonormal directions of that average. Their existence follows from the measured Gaussian comparison by expanding the phase integral. In particular
$$
 \langle F(z),e_n\rangle=\pi_n(t)=e^{-t}t^n/n!,\qquad A(t)=\sum_n\pi_n(t)e_n .
$$
The $e_n$ initially have no status as physical preparations. Brightness is wave action in units of the calibration $a$. All powers, splitting fractions and probabilities below are dimensionless.

Add a unit direction $h$ perpendicular to the entire wave span. Replace $e_1,e_2$ by
$$
 R_\pm=(e_1+e_2)/2\ \pm h/\sqrt2 .
$$
The records still have unit norm and zero pairwise inner products. Both new responses equal $(\pi_1+\pi_2)/2$. The whole table on waves and these records has valid probabilities, a positive Gram matrix and normalized phase-blind wave responses. Record agreement falls by $(\pi_1-\pi_2)^2/2$. Give both new inputs an equal mixture of the one-mark and two-mark splitter experiments below. This respects even the reciprocal test. It specifies a restricted operational table, without claiming a full physical theory. A conventional quantum superposition of number states 1 and 2 would show phase dependence on coherent probes.

Even **distinct** wave responses do not suffice. Replace the average by the two rows of $C=((u,1-u),(1-u,u))$, interpreted as a matrix, with $1/2<u<1$, and the two hidden components by $\pm\sqrt{2u(1-u)}h$. The same checks work. Finite discrimination of probability curves using many preparations is weaker than single-launch discrimination. A genuine two-level change **inside** the phase-averaged span cannot do this. In a block of $L$ changed coordinates with all other labels fixed, normalized responses imply that the remaining orthonormal rows sum to the all-ones vector on the block, by coefficient matching. Its squared norm is $L$, hence there are $L$ rows, giving saturation and [35X](labels-proof.md). This argument alone does not settle arbitrary infinite changes.

## Two measurements in opposite directions

Let $p_j(t)$ be the probability of record $j$ on a phase-randomized wave. Assume a common, finite or countable, normalized alphabet. Require continuity in brightness or accept almost-everywhere conclusions. For each symbol there is also an independently preparable input matched to it. Split that input into cells with calibrated power fractions. Count all launches. Let $B_j(s)$ denote the probability **no reports lie outside** a group of total fraction $s$. Assume this depends only on $s$ across arbitrarily fine finite divisions and $B_j(1-)=1$. The grouping theorem of [35I](divide-proof.md) then gives
$$
 B_j(s)=\sum_{n\ge0}c_{jn}s^n,\quad c_{jn}\ge0,\quad\sum_n c_{jn}=1. \tag{1}
$$
The whole law of the subset of occupied cells is the law of allocating $n$ independent marks with the specified fractions, mixed over $c_{jn}$. This representation of the data is prior mathematics. It says nothing about photon ontology.

The extra receiver comparison is
$$
 B_j(s)=\frac1{1-s}\int_0^\infty e^{-u}p_j\left(\frac{s u}{1-s}\right)\,du,\qquad 0<s<1 . \tag{2}
$$
The right apparatus needs only randomized waves. The left apparatus needs a sharp input and a calibrated splitter with quiet tests. In quantum optics the quiet effect is diagonal with entries $s^n$ and the phase-averaged thermal mixture has diagonal $(1-s)s^n$. Taking the same expectation on a pure matched preparation proves (2). In classical statistics define a wave sampler by $p_j(t)=\sum_n \pi_n(t)c_{jn}$ with column sums one. A source emitting the corresponding row mixture also obeys (2). Both constructions assume the needed coefficients. Here we ask for the converse.

**Operational conclusion.** Equations (1) and (2) force
$$
 p_j(t)=\sum_n c_{jn}\pi_n(t),\qquad \sum_j c_{jn}=1. \tag{3}
$$
Substitution of each $\pi_n$ gives $s^n$ by the gamma integral. Tonelli applies to the mixture. With $t=su/(1-s)$, the right side of (2) is $1/s$ times the Laplace transform at $(1-s)/s$. Uniqueness here follows by taking positive integer transform arguments, substituting $y=e^{-t}$ and using density of polynomials on $[0,1]$ against the bounded difference function. Continuity removes the null set. Sum (3) over labels by positivity, multiply by $e^t$ and compare coefficients. The alphabet is exhaustive. There is no interchange of a signed infinite label sum with derivatives.

If each pair of distinct preparations can be distinguished with arbitrarily small equal-prior error using **one** such split and its pattern, their rows have disjoint supports. For any fixed $n$, a common mass $\min(c_{in},c_{jn})$ uses exactly the same pattern kernel and contributes at least half that mass to the error. Each column must therefore contain just one 1. Row sums then force a bijection. Conversely distinct finite counts can be told apart in this limit. With $m$ balanced cells the chance of a collision given $n$ is at most $\binom n2/m$. Under (1) continuity at one is used here to exclude a label that always fills every positive cell. Without continuity the same proof gives subprobability rows at finite counts and permits unused labels.

## The alternative geometric condition

In the [shared Gram representation](gram-proof.md) let $R_j$ be a sharp unit vector. Then $p_j(t)=\sum_n r_{jn}\pi_n(t)$ with $r_{jn}=\langle R_j,e_n\rangle$. The coefficients are bounded and square summable. Comparing (3) gives $r_{jn}=c_{jn}$. Suppose $R_j$ lies in the closed linear span of **all** the waves and its responses are unchanged by rotating their phases. Subtracting its projection onto the $e_n$ then gives a vector in the wave span orthogonal to every wave, hence zero. This is a statement about the span of calibrated tests, stronger than distinct signatures. It implies
$$
 1=\|R_j\|^2=\sum_n c_{jn}^2\ \le\ (\sum_n c_{jn})^2\le1 .
$$
Thus every label is a single $e_n$. Normalization supplies all $n$. Even the continuity requirement at one can be dropped for this version. Conversely the operational conclusion with perfect discrimination plus the shared Gram geometry gives $\langle R_j,e_n\rangle=1$ on the selected pair and hence $R_j=e_n$, with no phase-blindness assumption. This implies [35X's agreement condition](labels-proof.md) and the fixed-phase probabilities. With independent local labels and a common calibrated wave map one can use the optical transition argument there. No derivation of joint detector composition is assumed here.

The closed-span assumption has a finite test in one direction. Measure $b_i=P(z_i,R_j)$ and $G_{ik}=P(z_i,z_k)$ on a list of waves. Then $b^TG^+b$ is the squared projection length by least squares. Its supremum over finite lists must be one. A finite lower bound near one bounds hidden squared length from above. A low value on a short list cannot establish a hidden direction. Near-linear dependence requires interval control of the inverse. The bounds below avoid matrix inversion.

**Why check physical subdivisions?** A unit test with first coefficients $(0,2/3,-1/3,2/3)$ and zeros thereafter gives
$$
 p(t)=e^{-t}(2t/3-t^2/6+t^3/9),\qquad B(s)=(2s-s^2+2s^3)/3 .
$$
The quadratic after factoring out $t$ has negative discriminant and positive leading coefficient. The upper bound follows by comparing each coefficient with 1 in the Poisson series. The second function is increasing from 0 to 1. Yet two small cells of fraction $h$ each with the rest quiet would have joint probability $B(2h)-2B(h)+B(0)=4h^2(h-1/6)$, negative at $h=1/8$. This breaks an attempted proof based on a single positive response curve. It is **one test**, not a completed sharp alphabet. Whether normalized phase-blind accessible infinite families alone suffice is left open here.

## What a finite instrument can say

Assume only the mixture structure (1)–(3), without assuming the labeling conclusion. A single brightness gives a bound without a cutoff. Put $t_n=\sqrt{n(n+1)}$. Then $\pi_n$ is maximal there and the largest rival is $\pi_{n+1}$, tied with $\pi_{n-1}$ when $n>0$, by the consecutive ratios. If the symbol's probability is within $\epsilon$ of the peak, then
$$
 c_{jn}\ge 1-\epsilon/(\pi_n(t_n)-\pi_{n+1}(t_n)).
$$
Alternatively only (1) is needed if the group probabilities at $q,q^2$ differ from $q^n,q^{2n}$ by at most $\epsilon$. Average the nonnegative square $(q^N-q^n)^2$ over the row. Outside $N=n$ it is at least $q^{2n}(1-q)^2$ for $0<q<1$. Its mean is at most $(1+2q^n)\epsilon$. These [two bounds](receiver-bounds.csv) give respectively 98.01% and 93.6% minimum mass on the first level at .002 total error and $q=.5$. These are conditional statements. Finitely many successful comparisons do not prove the all-settings premises.

**Proposed experiment.** Fix the designation of the first symbol independently. Test the ideal row against the equal hidden mixture at a 50/50 splitter with an ideal calibrated outside-arm vacuum test. Below a quiet fraction of .4375 reject the ideal prediction, otherwise reject the specified mixture, for this binary comparison. With independent launches and at most .002 absolute adverse systematic error in each model, Hoeffding gives $e^{-2L(.0625-.002)^2}\le.01$ at **630** launches. A separate mean-one thermal-wave design uses threshold .21875 and **2,692** launches at the same risks. [Calculations](receiver-test.csv). Only the first is primary. To use both at family risk .01 replace $\log 100$ by $\log 200$ in the sample sizes. An intermediate law need not be either model. No laboratory data exist.

For outside-arm efficiency $\eta$ and independent dark probability $d$, the quantum or grain prediction becomes $(1-d)B_j(1-\eta(1-s))$. Measure the splitter fractions and the pulsed efficiency separately with a reference source, dark and recovery effects with blank and paired gates, and the input impurity with independent analysis. Include drift, any herald failures in the declared population, window and dead-time losses, thermal intensity errors and mode mismatch. The numerical budget is a target after calibration. If it cannot be reached, use measured intervals and recompute separation. Loss without calibration can invalidate the classification. Record the joint flags including blank and double responses. The alternative thermal design uses every launch and tests a wave response, with no need for the maker's source. Ordinary quantum theory predicts the ideal case under its stated preparation. A discrepancy constrains this receiver model.

**Independent checks.** [Code](receiver.py) exponentiates a truncated optical displacement and integrates over random brightness by Gauss–Laguerre quadrature. It separately enumerates labeled physical allocations before testing which cells reported. The signed row is formal algebra in that enumeration. [Wave and cutoff](receiver-wave.csv), [thermal versus allocation](receiver-data.csv), [independent refinements](receiver-refine.csv), [negative event](receiver-signed.csv), [finite cells](receiver-cells.csv). At $s=.75$ the eight-node error is .0196. At 128 nodes the 12-level cutoff error is .00161. The combined 128-node, 160-level calculation across all settings passes $10^{-9}$, including .37. No random seeds, fitted data or independent-trial interpretation of quadrature points.
